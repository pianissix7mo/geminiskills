#!/usr/bin/env node
/**
 * Automated validation suite for skills/math_lesson_analysis (MLA-v1.0).
 * Checks:
 *  1. BUNDLE.md synchronization & size/token efficiency
 *  2. SKILL.md frontmatter & RUBRIC_VERSION consistency across all modules
 *  3. GitHub Raw URL manifest integrity (every referenced raw URL maps to a real repo file)
 *  4. Core taxonomy & rubric code coverage across references
 *  5. math-classroom technical compatibility coverage (cross-checked against local repo if present)
 *  6. Sample report schema compliance, analytical Chinese character budget (60-min: 1200-2000), and token stats
 *  7. Scoring examples coverage & privacy/PII hygiene
 */
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { compileBundle, MODULE_ORDER, RUBRIC_VERSION } from './build_bundle.mjs';

const scriptDir = path.dirname(fileURLToPath(import.meta.url));
const skillDir = path.resolve(scriptDir, '..');
const repoRoot = path.resolve(skillDir, '..', '..');

const RAW_PREFIX = 'https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/';

let passed = 0;
let failed = 0;

function runCheck(name, fn) {
  try {
    const info = fn();
    passed++;
    console.log(`PASS  ${name}${info ? ` — ${info}` : ''}`);
  } catch (err) {
    failed++;
    console.error(`FAIL  ${name} — ${err.message}`);
  }
}

/** Count analytical Chinese characters in a report (excluding verbatim problem blockquotes and LaTeX math). */
function measureSampleReport(md) {
  const withoutQuotes = md
    .split(/\r?\n/)
    .filter(line => !/^\s*>/.test(line))
    .join('\n');
  const withoutDisplayMath = withoutQuotes.replace(/\$\$[\s\S]*?\$\$/g, '');
  const withoutInlineMath = withoutDisplayMath.replace(/\$[^$\n]+\$/g, '');
  const withoutCodeTicks = withoutInlineMath.replace(/`[^`\n]+`/g, '');
  const cjkMatches = withoutCodeTicks.match(/[\u4e00-\u9fff]/g) || [];
  const totalBytes = Buffer.byteLength(md, 'utf8');
  const allCjk = (md.match(/[\u4e00-\u9fff]/g) || []).length;
  const nonCjk = md.length - allCjk;
  // Conservative Gemini token estimate (~1.0 token/CJK char + ~0.28 token/ASCII char)
  const estTokens = Math.round(allCjk * 1.0 + nonCjk * 0.28);
  return {
    analyticalChineseChars: cjkMatches.length,
    totalBytes,
    estTokens,
  };
}

runCheck('1. BUNDLE.md exists, is byte-for-byte in sync, and stays compact', () => {
  const bundlePath = path.join(skillDir, 'BUNDLE.md');
  assert.ok(fs.existsSync(bundlePath), 'BUNDLE.md missing');
  const existing = fs.readFileSync(bundlePath, 'utf8').replace(/\r\n/g, '\n');
  const compiled = compileBundle();
  assert.equal(existing, compiled.content, 'BUNDLE.md is out of sync; run build_bundle.mjs');
  const bytes = Buffer.byteLength(existing, 'utf8');
  const cjk = (existing.match(/[\u4e00-\u9fff]/g) || []).length;
  const nonCjk = existing.length - cjk;
  // Conservative Gemini token estimate (~1.0 token/CJK char + ~0.28 token/ASCII char)
  const estTokens = Math.round(cjk * 1.0 + nonCjk * 0.28);
  assert.ok(bytes <= 85000 && estTokens <= 24000, `BUNDLE.md too large (${bytes} bytes, ~${estTokens} tokens)`);
  return `${bytes} bytes, ${cjk} CJK (~${estTokens} est. tokens), sha256:${compiled.digest}`;
});

runCheck('2. SKILL.md YAML frontmatter and MLA-v1.0 version consistency', () => {
  const skillMd = fs.readFileSync(path.join(skillDir, 'SKILL.md'), 'utf8');
  const fmMatch = skillMd.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  assert.ok(fmMatch, 'Missing YAML frontmatter in SKILL.md');
  assert.match(fmMatch[1], /^name:\s*math-lesson-analysis$/m, 'Invalid skill name in frontmatter');
  assert.match(fmMatch[1], new RegExp(`^version:\\s*${RUBRIC_VERSION}$`, 'm'), 'Version mismatch in frontmatter');
  assert.match(fmMatch[1], /^description:\s*.{20,}$/m, 'Description missing or too short');

  const filesToCheck = [
    'SKILL.md',
    'BUNDLE.md',
    ...MODULE_ORDER,
    'examples/sample_report.md',
    'examples/scoring_examples.md',
  ];
  for (const rel of filesToCheck) {
    const content = fs.readFileSync(path.join(skillDir, rel), 'utf8');
    assert.ok(content.includes(RUBRIC_VERSION), `${rel} does not reference ${RUBRIC_VERSION}`);
  }
  return `${filesToCheck.length} files verified on ${RUBRIC_VERSION}`;
});

runCheck('3. Every GitHub Raw URL in SKILL.md, BUNDLE.md, and README.md resolves to a real repo file', () => {
  const targets = [
    path.join(skillDir, 'SKILL.md'),
    path.join(skillDir, 'BUNDLE.md'),
    path.join(repoRoot, 'README.md'),
  ];
  const rawUrlRe = /https:\/\/raw\.githubusercontent\.com\/pianissix7mo\/geminiskills\/main\/[^\s)`"'<>]+/g;
  const checked = new Set();
  for (const file of targets) {
    const text = fs.readFileSync(file, 'utf8');
    const urls = text.match(rawUrlRe) || [];
    for (const rawUrl of urls) {
      const cleanUrl = rawUrl.replace(/[.,;，。；]+$/, '');
      const relRepoPath = cleanUrl.slice(RAW_PREFIX.length);
      const absPath = path.join(repoRoot, relRepoPath);
      assert.ok(fs.existsSync(absPath), `Broken raw URL in ${path.relative(repoRoot, file)}: ${cleanUrl}`);
      checked.add(relRepoPath);
    }
  }
  // Ensure SKILL.md lists BUNDLE.md and all 7 modules as raw URLs
  for (const mod of MODULE_ORDER) {
    assert.ok(
      checked.has(`skills/math_lesson_analysis/${mod}`),
      `Missing raw URL reference for ${mod}`
    );
  }
  assert.ok(checked.has('skills/math_lesson_analysis/BUNDLE.md'), 'Missing raw URL for BUNDLE.md');
  return `${checked.size} unique raw URLs verified`;
});

runCheck('4. Canonical scoring & diagnostic taxonomy completeness', () => {
  const bundle = fs.readFileSync(path.join(skillDir, 'BUNDLE.md'), 'utf8');
  const requiredTokens = [
    'D1.0–D10.0', 'Fermat', 'CSMC', 'Euclid', 'AMC 10', 'AMC 12', 'AIME', 'COMC', 'CMO',
    'H0', 'H1', 'H2', 'H3', 'H4', 'H5', 'E+', 'E~', 'E-',
    'U0', 'U1', 'U2', 'U3', 'U4',
    'M0', 'M1', 'M2', 'M3', 'M4',
    'C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8',
    'E-READ', 'E-MODEL', 'E-CONCEPT', 'E-STRAT', 'E-CALC', 'E-LOGIC', 'E-ENCODE',
    'LF-CASE', 'LF-BOUND', 'LF-DOMAIN', 'LF-SUFF', 'LF-COUNTER', 'LF-QUANT', 'LF-RIGOR',
    'N/A', '偶发失误', '理解错觉', '观测上限',
  ];
  for (const tok of requiredTokens) {
    assert.ok(bundle.includes(tok), `Missing canonical taxonomy token in BUNDLE.md: ${tok}`);
  }
  return `${requiredTokens.length} canonical codes & constructs verified`;
});

runCheck('5. math-classroom actual export compatibility & edge-case coverage', () => {
  const ingest = fs.readFileSync(path.join(skillDir, 'references/math_classroom_ingest.md'), 'utf8');
  const requiredSpecs = [
    '_timemap.txt', '_timemap.json', 'speakers.txt', 'speakers.json', 'activity.json',
    'lesson.webm', 'teacher.webm', 'student-1.webm', '_part1.mp4', '_part2.mp4',
    '10x', '1 FPS', 'Student writing: locked', 'Return to PDF', '0.6s', '-34 dB', 'Analysis/',
  ];
  for (const spec of requiredSpecs) {
    assert.ok(ingest.includes(spec), `math_classroom_ingest.md missing spec: ${spec}`);
  }

  // Optional live cross-check against sibling math-classroom repo if mounted
  const mcRepo = path.resolve(repoRoot, '..', 'math-classroom');
  if (fs.existsSync(path.join(mcRepo, 'lib/video-planner.mjs'))) {
    const vp = fs.readFileSync(path.join(mcRepo, 'lib/video-planner.mjs'), 'utf8');
    const rt = fs.readFileSync(path.join(mcRepo, 'public/recording-tracker.js'), 'utf8');
    const html = fs.readFileSync(path.join(mcRepo, 'public/index.html'), 'utf8');
    assert.ok(vp.includes('speedupFactor: 10'), 'math-classroom speedupFactor changed from 10');
    assert.ok(vp.includes('idleThresholdSec: 5.0'), 'math-classroom idleThresholdSec changed from 5.0');
    assert.ok(rt.includes('hangoverSec: 0.6'), 'math-classroom hangoverSec changed from 0.6');
    assert.ok(html.includes('Student writing: locked'), 'math-classroom UI writing lock string changed');
    assert.ok(html.includes('Return to PDF'), 'math-classroom Return to PDF button text changed');
    return `${requiredSpecs.length} specs verified + live cross-checked with math-classroom source`;
  }
  return `${requiredSpecs.length} specs verified`;
});

runCheck('6. Sample report schema compliance & 60-minute length budget (1200–2000 analytical Chinese chars)', () => {
  const samplePath = path.join(skillDir, 'examples/sample_report.md');
  const md = fs.readFileSync(samplePath, 'utf8');

  // Filename recommendation & required sections
  assert.match(md, /建议保存文件名：`[^`]+_\d{4}-\d{2}-\d{2}_课堂分析\.md`/);
  assert.ok(md.includes('My Drive/Math Student Analysis/Evan'), 'Sample report missing student-specific Google Drive archive destination');
  const requiredSections = [
    '## 一、本课速览',
    '## 二、逐题诊断',
    '## 三、知识与能力画像',
    '### 3.1 知识点掌握表',
    '### 3.2 八维数学能力评分',
    '## 四、学生综合诊断与下节课建议',
    '## 五、数据完整性与分析局限',
  ];
  for (const sec of requiredSections) {
    assert.ok(md.includes(sec), `Sample report missing section: ${sec}`);
  }
  for (const dim of ['C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8']) {
    assert.ok(md.includes(`**${dim} `), `Sample report missing competency row: ${dim}`);
  }
  // Every problem Q1..Q4 has full required sub-bullets
  const problemBlocks = md.split(/^### Q\d+｜/m).slice(1);
  assert.ok(problemBlocks.length >= 4, `Expected >=4 problems in sample_report.md, got ${problemBlocks.length}`);
  const requiredProblemFields = [
    '完整题干与图形条件',
    '题目属性',
    '原始时间与阶段耗时',
    '正解与核心思路',
    '学生过程与思路来源',
    '错误、潜在漏洞与多模态证据',
    '独立性、提示与理解',
  ];
  problemBlocks.forEach((blk, idx) => {
    for (const f of requiredProblemFields) {
      assert.ok(blk.includes(`**${f}**`), `Q${idx + 1} missing field: ${f}`);
    }
    assert.match(blk, /\[\d{2}:\d{2}:\d{2}/, `Q${idx + 1} missing HH:MM:SS original timestamp`);
  });

  // The archived report must not include teacher-only coaching; the chat template retains it.
  assert.ok(!md.includes('教师教学反馈') && !md.includes('可替换做法'), 'Teacher-only coaching leaked into student report');
  const template = fs.readFileSync(path.join(skillDir, 'references/report_template.md'), 'utf8');
  const chatSection = template.split('## 4. 聊天中的教师反馈（不归档）')[1];
  assert.ok(chatSection && chatSection.includes('可替换做法') && chatSection.includes('[HH:MM:SS]'), 'Separate chat coaching template missing concrete evidence or replacement move');

  // Check analytical Chinese character budget for 60-minute class (1200 - 2000)
  const stats = measureSampleReport(md);
  assert.ok(
    stats.analyticalChineseChars >= 1200 && stats.analyticalChineseChars <= 2000,
    `60-min sample report analytical Chinese chars = ${stats.analyticalChineseChars}, expected 1200–2000`
  );
  return `${problemBlocks.length} problems, ${stats.analyticalChineseChars} analytical Chinese chars, ~${stats.estTokens} est. tokens`;
});

runCheck('7. Scoring examples calibration coverage & privacy/PII hygiene', () => {
  const scoring = fs.readFileSync(path.join(skillDir, 'examples/scoring_examples.md'), 'utf8');
  for (let i = 1; i <= 6; i++) {
    assert.ok(scoring.includes(`## 案例 ${i}：`), `Missing calibration case ${i}`);
  }

  // Recursively verify no media binaries or accidental private files in skillDir
  const forbiddenExts = new Set(['.mp4', '.webm', '.m4a', '.wav', '.mp3', '.zip', '.pdf']);
  function walk(dir) {
    for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
      const full = path.join(dir, entry.name);
      if (entry.isDirectory()) {
        walk(full);
      } else {
        const ext = path.extname(entry.name).toLowerCase();
        assert.ok(!forbiddenExts.has(ext), `Forbidden media/archive file in public skill repo: ${entry.name}`);
        assert.ok(entry.name !== 'settings.json' && entry.name !== 'classroom.json', `Private classroom file found: ${entry.name}`);
        const text = fs.readFileSync(full, 'utf8');
        assert.ok(!/[A-Z]:\\Users\\/i.test(text), `Personal Windows path leaked in ${entry.name}`);
      }
    }
  }
  walk(skillDir);
  return '6 calibration cases present; zero media/PII artifacts';
});

console.log(`\nSummary: ${passed} passed, ${failed} failed.`);
if (failed > 0) process.exit(1);

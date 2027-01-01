#!/usr/bin/env node
/**
 * Automated validation suite for skills/math-lesson-analysis (MLA-v1.3 Lean).
 * Checks:
 *  1. BUNDLE.md, Gemini export SKILL.md & ZIP synchronization + 18,000-24,000 char budget
 *  2. SKILL.md frontmatter, RUBRIC_VERSION consistency & exclusion of removed features
 *  3. GitHub Raw URL manifest integrity
 *  4. Core MLA-v1.3 taxonomy, competition table, 18 difficulty anchors & Adaptive Homework coverage
 *  5. math-classroom technical compatibility (cross-checked against local repo if present)
 *  6. Sample report schema compliance, concise length & absence of teacher feedback / next-lesson plan
 *  7. JSON historical compatibility (both template schema & sample_data.json), enums, time closure & ceilings
 *  8. Scoring examples calibration coverage & privacy/PII hygiene
 */
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { compileBundle, MODULE_ORDER, RELEASE, RUBRIC_VERSION } from './build_bundle.mjs';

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
  const estTokens = Math.round(allCjk * 1.0 + nonCjk * 0.28);
  return {
    analyticalChineseChars: cjkMatches.length,
    totalBytes,
    estTokens,
  };
}

function parseHms(hms) {
  const [h, m, s] = hms.split(':').map(Number);
  return h * 3600 + m * 60 + s;
}

const VALID_ENUMS = {
  role: new Set(['assessment', 'worked_example', 'assessment_to_instruction', 'variant_check']),
  completion_status: new Set(['COMPLETED', 'TEACHER-STOP', 'TIME-LIMIT', 'HOMEWORK', 'NOT-OBSERVED']),
  diagnostic_status: new Set([
    'MASTERED', 'SLIP-ONLY', 'NOT-TAUGHT', 'KNOWLEDGE-GAP', 'APPLICATION-GAP', 'REASONING-GAP', 'NOT-APPLICABLE',
  ]),
  mastery_note: new Set(['tested', 'not_taught', 'unverified_lecture']),
  error_severity: new Set(['Critical', 'Major', 'Minor']),
  flaw_severity: new Set(['Major', 'Minor']),
  hw_purpose: new Set(['foundation', 'consolidation', 'mastery_verification', 'transfer']),
  hw_source_type: new Set(['original', 'official', 'external', 'adapted']),
  hw_verification: new Set(['verified']),
};

const REQUIRED_LESSON_KEYS = [
  'student_name', 'lesson_date', 'session_suffix', 'raw_duration_sec', 'compressed_duration_sec',
  'video_parts', 'topics', 'domains_tested', 'teacher_talk_ratio', 'student_talk_ratio',
  'talk_ratio_source', 'data_integrity', 'assessment_confidence', 'student_writing_visible',
];

const REQUIRED_SUMMARY_KEYS = [
  'total_items', 'evaluated_items', 'worked_examples', 'not_taught_items', 'homework_or_unobserved_items',
  'difficulty_min', 'difficulty_max', 'evaluated_difficulty_avg', 'evaluated_score_avg',
  'comfort_zone', 'stretch_zone', 'defer_zone_min',
];

const REQUIRED_ITEM_KEYS = [
  'item_id', 'parent_id', 'title', 'role', 'completion_status', 'diagnostic_status', 'domain', 'kps',
  'difficulty', 'benchmark', 'start_time', 'end_time', 'duration_sec', 'phase_sec', 'ten_x_sec',
  'score_p', 'provisional', 'attempt_p_ref', 'include_in_ability_calc', 'max_hint', 'hint_counts',
  'hint_ladder_unprobed', 'hint_effectiveness', 'understanding_u', 'understanding_conf',
  'idea_source', 'errors', 'latent_flaws',
];

const REQUIRED_KP_KEYS = [
  'kp', 'item_ids', 'mastery', 'mastery_note', 'understanding', 'confidence', 'reduce_drill_eligible',
];

const REQUIRED_COMP_KEYS = ['score', 'd_verified', 'confidence', 'ceiling_applied', 'domains'];

const REQUIRED_HW_KEYS = [
  'homework_id', 'source_item_ids', 'target_kps', 'target_step', 'difficulty',
  'purpose', 'source_type', 'source_reference', 'source_url', 'verification_status',
];

function validateJsonPayload(data, label) {
  assert.equal(data.schema_version, RUBRIC_VERSION, `${label}: schema_version mismatch`);
  assert.equal('next_lesson_actions' in data, false, `${label}: forbidden key next_lesson_actions present`);

  for (const k of REQUIRED_LESSON_KEYS) assert.ok(k in data.lesson, `${label}: missing lesson.${k}`);
  for (const k of REQUIRED_SUMMARY_KEYS) assert.ok(k in data.summary, `${label}: missing summary.${k}`);
  assert.ok(Array.isArray(data.items) && data.items.length > 0, `${label}: items missing`);
  assert.equal(data.items.length, data.summary.total_items, `${label}: total_items mismatch`);

  const evaluated = data.items.filter(it => it.include_in_ability_calc);
  assert.equal(evaluated.length, data.summary.evaluated_items, `${label}: evaluated_items count mismatch`);
  const avgD = Number((evaluated.reduce((a, b) => a + b.difficulty, 0) / evaluated.length).toFixed(2));
  const avgP = Number((evaluated.reduce((a, b) => a + b.score_p, 0) / evaluated.length).toFixed(2));
  assert.equal(avgD, data.summary.evaluated_difficulty_avg, `${label}: evaluated_difficulty_avg mismatch (${avgD} vs ${data.summary.evaluated_difficulty_avg})`);
  assert.equal(avgP, data.summary.evaluated_score_avg, `${label}: evaluated_score_avg mismatch (${avgP} vs ${data.summary.evaluated_score_avg})`);

  const itemIds = new Set();
  for (const item of data.items) {
    for (const k of REQUIRED_ITEM_KEYS) assert.ok(k in item, `${label}: item ${item.item_id} missing ${k}`);
    itemIds.add(item.item_id);
    assert.ok(VALID_ENUMS.role.has(item.role), `${label}: invalid role ${item.role}`);
    assert.ok(VALID_ENUMS.completion_status.has(item.completion_status), `${label}: invalid completion_status ${item.completion_status}`);
    assert.ok(VALID_ENUMS.diagnostic_status.has(item.diagnostic_status), `${label}: invalid diagnostic_status ${item.diagnostic_status}`);
    for (const pk of ['read', 'plan', 'execute', 'verify', 'instruction']) {
      assert.ok(pk in item.phase_sec, `${label}: item ${item.item_id} missing phase_sec.${pk}`);
    }
    const phaseSum = Object.values(item.phase_sec).reduce((a, b) => a + b, 0);
    assert.equal(phaseSum, item.duration_sec, `${label}: ${item.item_id} phase_sec sum (${phaseSum}) != duration_sec (${item.duration_sec})`);
    if (item.start_time && item.end_time) {
      const diff = parseHms(item.end_time) - parseHms(item.start_time);
      assert.equal(diff, item.duration_sec, `${label}: ${item.item_id} end-start (${diff}s) != duration_sec (${item.duration_sec}s)`);
    }
    for (const err of item.errors) {
      assert.ok(VALID_ENUMS.error_severity.has(err.severity), `${label}: invalid error severity ${err.severity}`);
      assert.equal(typeof err.slip, 'boolean', `${label}: error.slip must be boolean`);
    }
    for (const fl of item.latent_flaws) {
      assert.ok(VALID_ENUMS.flaw_severity.has(fl.severity), `${label}: invalid latent_flaw severity ${fl.severity}`);
    }
  }

  for (const kp of data.knowledge_points) {
    for (const k of REQUIRED_KP_KEYS) assert.ok(k in kp, `${label}: kp ${kp.kp} missing ${k}`);
    assert.ok(VALID_ENUMS.mastery_note.has(kp.mastery_note), `${label}: invalid mastery_note ${kp.mastery_note}`);
    if (kp.reduce_drill_eligible) {
      assert.equal(kp.understanding, 'U4', `${label}: KP ${kp.kp} reduce_drill_eligible without U4`);
      assert.equal(kp.confidence, 'H', `${label}: KP ${kp.kp} reduce_drill_eligible without H confidence`);
    }
  }

  const strictDims = new Set(['C1', 'C2', 'C3', 'C6']);
  const maxFor = (d, isStrict) => {
    if (d <= 2.5) return isStrict ? 2.5 : 3.0;
    if (d <= 3.5) return isStrict ? 3.0 : 3.5;
    if (d <= 4.5) return isStrict ? 3.5 : 4.0;
    if (d <= 5.5) return isStrict ? 4.0 : 4.5;
    if (d <= 6.5) return 4.5;
    return 5.0;
  };
  for (const dim of ['C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8']) {
    const obj = data.competencies[dim];
    assert.ok(obj, `${label}: missing competencies.${dim}`);
    for (const k of REQUIRED_COMP_KEYS) assert.ok(k in obj, `${label}: competencies.${dim} missing ${k}`);
    if (obj.score !== null) {
      const cap = maxFor(obj.d_verified, strictDims.has(dim));
      assert.ok(obj.score <= cap, `${label}: ${dim} score ${obj.score} exceeds D_verified=${obj.d_verified} ceiling ${cap}`);
    }
  }

  assert.ok(Array.isArray(data.error_summary), `${label}: error_summary must be array`);
  assert.ok(Array.isArray(data.latent_flaw_summary), `${label}: latent_flaw_summary must be array`);
  assert.ok(Array.isArray(data.adaptive_homework), `${label}: adaptive_homework must be array`);

  const hwIds = new Set();
  const bankIds = new Set();
  for (const hw of data.adaptive_homework) {
    if ('estimated_minutes' in hw) assert.ok(Number.isFinite(hw.estimated_minutes) && hw.estimated_minutes > 0);
    const id = hw.bank_question_id;
    if (id != null) {
      assert.ok(typeof id === 'string' && /^QB[0-9]+$/.test(id) && !bankIds.has(id), label + ': invalid or duplicate bank ID');
      assert.ok(['external', 'adapted'].includes(hw.source_type) && hw.source_reference?.includes(id));
      bankIds.add(id);
    }
    for (const k of REQUIRED_HW_KEYS) assert.ok(k in hw, `${label}: homework ${hw.homework_id} missing ${k}`);
    assert.ok(!hwIds.has(hw.homework_id), `${label}: duplicate homework_id ${hw.homework_id}`);
    hwIds.add(hw.homework_id);
    for (const sid of hw.source_item_ids) {
      assert.ok(itemIds.has(sid), `${label}: homework ${hw.homework_id} references unknown item_id ${sid}`);
    }
    assert.ok(VALID_ENUMS.hw_purpose.has(hw.purpose), `${label}: invalid hw purpose ${hw.purpose}`);
    assert.ok(VALID_ENUMS.hw_source_type.has(hw.source_type), `${label}: invalid hw source_type ${hw.source_type}`);
    assert.ok(VALID_ENUMS.hw_verification.has(hw.verification_status), `${label}: invalid hw verification_status ${hw.verification_status}`);
    if (hw.source_type === 'original') {
      assert.equal(hw.source_reference, null, `${label}: original homework must have null source_reference`);
      assert.equal(hw.source_url, null, `${label}: original homework must have null source_url`);
    } else {
      assert.ok(hw.source_reference && hw.source_url, `${label}: non-original homework must include verified source_reference and source_url`);
    }
  }
}

runCheck('1. BUNDLE.md, Gemini export SKILL.md & ZIP exist, stay in sync, and meet 18k–24k char target', () => {
  const bundlePath = path.join(skillDir, 'BUNDLE.md');
  const exportSkillPath = path.join(repoRoot, 'exports', 'math-lesson-analysis', 'SKILL.md');
  const exportZipPath = path.join(repoRoot, 'exports', 'math-lesson-analysis-gemini.zip');
  assert.ok(fs.existsSync(bundlePath), 'BUNDLE.md missing');
  assert.ok(fs.existsSync(exportSkillPath), 'exports/math-lesson-analysis/SKILL.md missing');
  assert.ok(fs.existsSync(exportZipPath), 'exports/math-lesson-analysis-gemini.zip missing');

  const existingBundle = fs.readFileSync(bundlePath, 'utf8').replace(/\r\n/g, '\n');
  const existingExport = fs.readFileSync(exportSkillPath, 'utf8').replace(/\r\n/g, '\n');
  const existingZip = fs.readFileSync(exportZipPath);
  const compiled = compileBundle();

  assert.equal(existingBundle, compiled.content, 'BUNDLE.md is out of sync; run build_bundle.mjs');
  assert.equal(existingExport, compiled.exportContent, 'exports/math-lesson-analysis/SKILL.md is out of sync; run build_bundle.mjs');
  assert.ok(existingZip.equals(compiled.zipBuffer), 'exports/math-lesson-analysis-gemini.zip is out of sync; run build_bundle.mjs');

  assert.ok(
    existingExport.length >= 18000 && existingExport.length <= 24000,
    `Export SKILL.md length ${existingExport.length} chars outside 18,000–24,000 target`
  );
  assert.ok(
    existingBundle.length >= 18000 && existingBundle.length <= 24000,
    `BUNDLE.md length ${existingBundle.length} chars outside 18,000–24,000 target`
  );
  return `Export=${existingExport.length} chars (${Buffer.byteLength(existingExport, 'utf8')} B), BUNDLE=${existingBundle.length} chars, ZIP=${existingZip.length} B, sha256:${compiled.digest}`;
});

runCheck('2. SKILL.md YAML frontmatter, MLA-v1.3 consistency & removed-feature hygiene', () => {
  const skillMd = fs.readFileSync(path.join(skillDir, 'SKILL.md'), 'utf8');
  const fmMatch = skillMd.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  assert.ok(fmMatch, 'Missing YAML frontmatter in SKILL.md');
  assert.match(fmMatch[1], /^name:\s*math-lesson-analysis$/m, 'Invalid skill name in frontmatter');
  assert.equal(path.basename(skillDir), 'math-lesson-analysis');
  assert.ok(fmMatch[1].includes('metadata:\n  version: ' + RELEASE));
  assert.doesNotMatch(fmMatch[1], /^version:/m);
  assert.match(fmMatch[1], /^compatibility: .+/m);
  assert.ok(skillMd.trim().split('\n').length <= 60);
  assert.match(fmMatch[1], /^description:\s*.{20,}$/m, 'Description missing or too short');

  const filesToCheck = [
    'SKILL.md',
    'BUNDLE.md',
    ...MODULE_ORDER,
    'examples/sample_report.md',
    'examples/sample_data.json',
    'examples/scoring_examples.md',
  ];
  for (const rel of filesToCheck) {
    const content = fs.readFileSync(path.join(skillDir, rel), 'utf8');
    assert.ok(content.includes(RUBRIC_VERSION), `${rel} does not reference ${RUBRIC_VERSION}`);
  }
  const readme = fs.readFileSync(path.join(repoRoot, 'README.md'), 'utf8');
  assert.ok(readme.includes(RUBRIC_VERSION), `README.md does not reference ${RUBRIC_VERSION}`);

  const exportSkill = fs.readFileSync(path.join(repoRoot, 'exports', 'math-lesson-analysis', 'SKILL.md'), 'utf8');
  assert.ok(exportSkill.startsWith(fmMatch[0]), 'Export SKILL.md frontmatter version mismatch');
  for (const forbidden of ['教师教学反馈', '可替换做法', '教师教学质量客观评估', '下节课针对性训练建议', 'AI 题库', '_Homework_Solutions.pdf', '替代两卷']) {
    assert.ok(!exportSkill.includes(forbidden), `Forbidden legacy phrase leaked into export SKILL.md: ${forbidden}`);
  }
  return `${filesToCheck.length + 2} files verified on ${RUBRIC_VERSION}; zero legacy teacher-eval/plan phrases`;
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
  const entry = fs.readFileSync(targets[0], 'utf8');
  const pin = entry.match(/geminiskills\/([a-f0-9]{40})\/skills\/math-lesson-analysis\/BUNDLE\.md/);
  assert.ok(pin && !/^0+$/.test(pin[1]), 'Expected pinned snapshot');
  const { content, exportContent } = compileBundle();
  for (const doc of [content, exportContent]) {
    assert.ok(doc.trimEnd().endsWith('<!-- ' + RELEASE + ' EOF -->'));
    assert.equal(doc.split('<!-- MODULE ').length - 1, MODULE_ORDER.length);
    let offset = 0;
    MODULE_ORDER.forEach((mod, i) => {
      const src = fs.readFileSync(path.join(skillDir, mod), 'utf8').replace(/\r\n/g, '\n').trim();
      assert.ok(src.split('\n')[0].includes('`' + RELEASE + '`'));
      const filename = path.basename(mod);
      assert.ok(src.endsWith('<!-- ' + RELEASE + ' EOF ' + filename + ' -->'));
      const index = doc.indexOf('<!-- MODULE ' + (i+1) + '/7: ' + filename + ' -->\n\n' + src, offset);
      assert.ok(index >= 0, 'Missing or reordered ' + mod);
      offset = index + src.length;
    });
  }
  assert.ok(content.startsWith('<!-- ' + RELEASE + ' |'));
  return checked.size + ' main paths, pinned URL and seven complete modules';
});

runCheck('4. Canonical MLA-v1.3 scoring, 18 difficulty anchors & Adaptive Homework coverage', () => {
  const exportSkill = fs.readFileSync(path.join(repoRoot, 'exports', 'math-lesson-analysis', 'SKILL.md'), 'utf8');
  for (const token of ['上传文件', 'Create document', '原始字节', 'application/vnd.google-apps.*', '.gdoc', '未归档/未核验', '首次上传起', '强制 MIME `text/plain`', '禁止 `text/markdown`', '不再重试另建']) {
    assert.ok(exportSkill.includes(token), 'Missing ordinary-file delivery guard: ' + token);
  }
  const entryMd = fs.readFileSync(path.join(skillDir, 'SKILL.md'), 'utf8');
  assert.ok(entryMd.includes('首次及每次上传') && entryMd.includes('强制 MIME `text/plain`') && entryMd.includes('禁用 `text/markdown`'), 'Missing first-upload Markdown MIME guard in canonical entry');
  const requiredTokens = [
    'D1.0–D10.0', 'Fermat', 'CSMC', 'Euclid', 'AMC 10', 'AMC 12', 'AIME', 'COMC', 'CMO', 'IMO',
    'P0–P10', 'H0', 'H1', 'H2', 'H3', 'H4', 'H5', 'E+', 'E~', 'E-',
    'U0', 'U1', 'U2', 'U3', 'U4',
    'M0(未学)', 'M0(缺失)', 'M1', 'M2', 'M3', 'M4',
    'C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8',
    'E-READ', 'E-MODEL', 'E-CONCEPT', 'E-STRAT', 'E-CALC', 'E-LOGIC', 'E-ENCODE',
    'LF-CASE', 'LF-BOUND', 'LF-DOMAIN', 'LF-SUFF', 'LF-COUNTER', 'LF-QUANT', 'LF-RIGOR',
    'NOT-TAUGHT', 'KNOWLEDGE-GAP', 'APPLICATION-GAP', 'REASONING-GAP',
    'Critical', 'Major', 'Minor', 'Optional',
    'TEACHER-STOP', 'TIME-LIMIT', 'HOMEWORK', 'NOT-OBSERVED',
    'D_verified', '课堂数据.json', 'Google Doc', 'N/A', '偶发失误', '未测 H1–H3',
    'bank_question_id', 'estimated_minutes', 'MathQA_Final_14642.sqlite', 'MathQA_Final_14642.csv', '120–180', 'Cayley Q20', '20–30', 'adaptive_homework', '_Homework.pdf', '不生成教师解答', 'homework/', '一题一页',
  ];
  for (const tok of requiredTokens) {
    assert.ok(exportSkill.includes(tok), `Missing canonical token in export SKILL.md: ${tok}`);
  }

  const diffRubric = fs.readFileSync(path.join(skillDir, 'references/difficulty_rubric.md'), 'utf8');
  const anchorSection = diffRubric.split('## 4. 跨领域客观难度校准锚点')[1] || '';
  const anchorRows = anchorSection
    .split('\n')
    .filter(line => /^\|\d+\.\d\|/.test(line.trim()));
  assert.equal(anchorRows.length, 18, `Expected 18 difficulty calibration anchors, found ${anchorRows.length}`);

  return `${requiredTokens.length} canonical tokens + ${anchorRows.length} difficulty anchors verified`;
});

runCheck('5. math-classroom actual export compatibility & edge-case coverage', () => {
  const ingest = fs.readFileSync(path.join(skillDir, 'references/math_classroom_ingest.md'), 'utf8');
  const requiredSpecs = [
    '_timemap.txt', '_timemap.json', 'speakers.txt', 'speakers.json', 'activity.json',
    'lesson.webm', 'teacher.webm', 'student-1.webm', '_part1.mp4', '_part2.mp4',
    '<=59', '10x', '1 FPS', 'Student writing: locked', 'Return to original', 'Return to PDF', '0.6s', '-34 dB', 'Analysis/',
  ];
  for (const spec of requiredSpecs) {
    assert.ok(ingest.includes(spec), `math_classroom_ingest.md missing spec: ${spec}`);
  }

  const mcRepo = path.resolve(repoRoot, '..', 'math-classroom');
  if (fs.existsSync(path.join(mcRepo, 'lib/video-planner.mjs'))) {
    const vp = fs.readFileSync(path.join(mcRepo, 'lib/video-planner.mjs'), 'utf8');
    const rt = fs.readFileSync(path.join(mcRepo, 'public/recording-tracker.js'), 'utf8');
    const html = fs.readFileSync(path.join(mcRepo, 'public/index.html'), 'utf8');
    assert.ok(vp.includes('speedupFactor: 10'), 'math-classroom speedupFactor changed from 10');
    assert.ok(vp.includes('idleThresholdSec: 5.0'), 'math-classroom idleThresholdSec changed from 5.0');
    assert.ok(rt.includes('hangoverSec: 0.6'), 'math-classroom hangoverSec changed from 0.6');
    assert.ok(html.includes('Student writing: locked'), 'math-classroom UI writing lock string changed');
    assert.ok(html.includes('Return to original') || html.includes('Return to PDF'), 'math-classroom return-to-document button text changed');
    return `${requiredSpecs.length} specs verified + live cross-checked with math-classroom source`;
  }
  return `${requiredSpecs.length} specs verified`;
});

runCheck('6. Sample report schema compliance, concise length & no teacher-eval/next-lesson plan', () => {
  const samplePath = path.join(skillDir, 'examples/sample_report.md');
  const md = fs.readFileSync(samplePath, 'utf8');

  assert.ok(md.includes('课堂分析.md') && md.includes('课堂数据.json'), 'Sample report missing paired filenames');
  assert.ok(md.includes('完整度/置信度'), 'Sample report missing dual integrity/confidence field');

  const requiredSections = [
    '## 一、本课速览',
    '## 二、逐题诊断',
    '## 三、知识与能力观察画像',
    '### 3.1 知识点掌握表',
    '### 3.2 本课八维观察表现',
    '## 四、综合诊断与作业关联',
    '## 五、数据完整性与分析局限',
  ];
  for (const sec of requiredSections) {
    assert.ok(md.includes(sec), `Sample report missing section: ${sec}`);
  }
  for (const dim of ['C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8']) {
    assert.ok(md.includes(`**${dim} `), `Sample report missing competency row: ${dim}`);
  }
  assert.ok(md.includes('#### Q2a') && md.includes('#### Q2b') && md.includes('#### Q4a') && md.includes('#### Q4b'), 'Sample report missing atomic sub-item headers');
  for (const forbidden of ['教师教学反馈', '可替换做法', '下节课针对性训练建议']) {
    assert.ok(!md.includes(forbidden), `Forbidden section leaked into sample report: ${forbidden}`);
  }

  const stats = measureSampleReport(md);
  assert.ok(
    stats.analyticalChineseChars >= 900 && stats.analyticalChineseChars <= 1800,
    `60-min sample report analytical Chinese chars = ${stats.analyticalChineseChars}, expected 900–1800`
  );
  return `6 atomic items, ${stats.analyticalChineseChars} analytical Chinese chars, ~${stats.estTokens} est. tokens`;
});

runCheck('7. JSON historical compatibility (template schema & sample_data.json), enums, time closure & ceilings', () => {
  const sampleData = JSON.parse(fs.readFileSync(path.join(skillDir, 'examples/sample_data.json'), 'utf8'));
  validateJsonPayload(sampleData, 'sample_data.json');

  const tplText = fs.readFileSync(path.join(skillDir, 'references/report_template.md'), 'utf8');
  const jsonMatch = tplText.match(/```json\n([\s\S]*?)\n```/);
  assert.ok(jsonMatch, 'Missing JSON schema block in report_template.md');
  const templateData = JSON.parse(jsonMatch[1]);
  validateJsonPayload(templateData, 'report_template.md');

  return `sample_data.json (${sampleData.items.length} items, ${sampleData.adaptive_homework.length} HW) & report_template.md schema 100% compatible`;
});

runCheck('8. Scoring examples calibration coverage & privacy/PII hygiene', () => {
  const scoring = fs.readFileSync(path.join(skillDir, 'examples/scoring_examples.md'), 'utf8');
  for (let i = 1; i <= 8; i++) {
    assert.ok(scoring.includes(`## 案例 ${i}：`), `Missing calibration case ${i}`);
  }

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
  return '8 calibration cases present; zero media/PII artifacts';
});

console.log(`\nSummary: ${passed} passed, ${failed} failed.`);
if (failed > 0) process.exit(1);

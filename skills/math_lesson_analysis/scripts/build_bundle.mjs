#!/usr/bin/env node
/**
 * Compiles skills/math_lesson_analysis/SKILL.md + references/*.md into a single
 * self-contained BUNDLE.md for reliable single-URL remote loading in Gemini.
 *
 * Usage:
 *   node skills/math_lesson_analysis/scripts/build_bundle.mjs          # write BUNDLE.md
 *   node skills/math_lesson_analysis/scripts/build_bundle.mjs --check  # verify BUNDLE.md is up to date
 */
import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const scriptDir = path.dirname(fileURLToPath(import.meta.url));
const skillDir = path.resolve(scriptDir, '..');
const bundlePath = path.join(skillDir, 'BUNDLE.md');

export const RUBRIC_VERSION = 'MLA-v1.0';

export const MODULE_ORDER = [
  'references/math_classroom_ingest.md',
  'references/difficulty_rubric.md',
  'references/hint_levels.md',
  'references/competency_rubric.md',
  'references/evidence_standards.md',
  'references/analysis_methodology.md',
  'references/report_template.md',
];

function stripFrontmatter(markdown) {
  return markdown.replace(/^---\r?\n[\s\S]*?\r?\n---\r?\n+/, '');
}

export function compileBundle() {
  const skillFile = path.join(skillDir, 'SKILL.md');
  const skillRaw = fs.readFileSync(skillFile, 'utf8').replace(/\r\n/g, '\n').trim();
  const modules = MODULE_ORDER.map(relPath => {
    const fullPath = path.join(skillDir, relPath);
    if (!fs.existsSync(fullPath)) {
      throw new Error(`Missing required module: ${relPath}`);
    }
    const content = fs.readFileSync(fullPath, 'utf8').replace(/\r\n/g, '\n').trim();
    return { relPath, content };
  });

  const hash = crypto.createHash('sha256');
  hash.update(skillRaw);
  for (const mod of modules) {
    hash.update('\n---MODULE---\n');
    hash.update(mod.relPath);
    hash.update('\n');
    hash.update(mod.content);
  }
  const digest = hash.digest('hex').slice(0, 16);

  const lines = [
    `<!-- AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY. Run: node skills/math_lesson_analysis/scripts/build_bundle.mjs -->`,
    `<!-- RUBRIC_VERSION: ${RUBRIC_VERSION} | MODULES: ${modules.length} | SHA256_16: ${digest} -->`,
    '',
    `# 数学课堂多模态分析 Skill 完整编译包（\`${RUBRIC_VERSION}\`）`,
    '',
    '> **单链接完整加载声明**：本文件已完整整合 `SKILL.md` 及全部 7 份评分标准、解析规范、方法论与报告模板（校验指纹 `' + digest + '`）。读取本文件后即具备全部执行依据，无需再次抓取子文件链接；请务必在最终报告元数据中标明 `评分体系版本：MLA-v1.0`。',
    '',
    '## 目录清单（已全部内嵌于下文）',
    '0. 核心执行指令（`SKILL.md`）',
    ...modules.map((m, idx) => `${idx + 1}. \`${m.relPath}\``),
    '',
    '---',
    '',
    stripFrontmatter(skillRaw),
    '',
  ];

  for (let i = 0; i < modules.length; i++) {
    const mod = modules[i];
    lines.push(
      '---',
      '',
      `<!-- MODULE ${i + 1}/${modules.length}: ${mod.relPath} -->`,
      '',
      mod.content,
      ''
    );
  }

  return {
    content: lines.join('\n'),
    digest,
    moduleCount: modules.length,
  };
}

const isMain = process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url);
if (isMain) {
  const checkOnly = process.argv.includes('--check');
  const { content, digest, moduleCount } = compileBundle();

  if (checkOnly) {
    if (!fs.existsSync(bundlePath)) {
      console.error('FAIL: BUNDLE.md does not exist. Run build_bundle.mjs to generate it.');
      process.exit(1);
    }
    const existing = fs.readFileSync(bundlePath, 'utf8').replace(/\r\n/g, '\n');
    if (existing !== content) {
      console.error('FAIL: BUNDLE.md is out of sync with SKILL.md / references/*.md. Run build_bundle.mjs.');
      process.exit(1);
    }
    console.log(`OK: BUNDLE.md is in sync (${moduleCount} modules, ${Buffer.byteLength(content, 'utf8')} bytes, sha256:${digest}).`);
    process.exit(0);
  }

  fs.writeFileSync(bundlePath, content, 'utf8');
  console.log(`Built BUNDLE.md (${moduleCount} modules, ${Buffer.byteLength(content, 'utf8')} bytes, sha256:${digest}).`);
}

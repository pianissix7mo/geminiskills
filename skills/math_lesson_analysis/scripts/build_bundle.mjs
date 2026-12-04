#!/usr/bin/env node
/**
 * Compiles skills/math_lesson_analysis/SKILL.md + references/*.md into:
 *  1. skills/math_lesson_analysis/BUNDLE.md           (single-URL GitHub Raw bundle)
 *  2. exports/math-lesson-analysis/SKILL.md           (self-contained Gemini Web import SKILL.md)
 *  3. exports/math-lesson-analysis-gemini.zip         (Gemini Web Skill ZIP containing SKILL.md)
 *
 * Usage:
 *   node skills/math_lesson_analysis/scripts/build_bundle.mjs          # write all artifacts
 *   node skills/math_lesson_analysis/scripts/build_bundle.mjs --check  # verify BUNDLE.md & export SKILL.md are in sync
 */
import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import zlib from 'node:zlib';

const scriptDir = path.dirname(fileURLToPath(import.meta.url));
const skillDir = path.resolve(scriptDir, '..');
const repoRoot = path.resolve(skillDir, '..', '..');
const bundlePath = path.join(skillDir, 'BUNDLE.md');
const exportSkillPath = path.join(repoRoot, 'exports', 'math-lesson-analysis', 'SKILL.md');
const exportZipPath = path.join(repoRoot, 'exports', 'math-lesson-analysis-gemini.zip');

export const RUBRIC_VERSION = 'MLA-v1.1';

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

function extractDescription(markdown) {
  const fmMatch = markdown.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!fmMatch) return '';
  const descMatch = fmMatch[1].match(/^description:\s*(.+)$/m);
  return descMatch ? descMatch[1].trim().replace(/^["']|["']$/g, '') : '';
}

function makeGeminiStandaloneSkillBody(skillBody) {
  return skillBody.replace(
    /## 二、强制完整加载协议（防漏读评分标准与模板）[\s\S]*?(?=\n---\n)/,
    [
      '## 二、强制完整加载协议（Gemini 单文件导入版）',
      '',
      `执行课堂分析前，必须完整读取本 SKILL.md 内嵌的全部 7 份规范模块（${RUBRIC_VERSION}），严格执行文末评分标准、方法论、双文件模板（\`课堂分析.md\` + \`课堂数据.json\`）与 12 项自检门。所有模块已内嵌，不需要重新联网下载。若任一模块缺失或不可读，停止分析并明确指出缺失模块，不得自造评分标准或报告格式。`,
      '',
    ].join('\n')
  );
}

/** Minimal deterministic single-file ZIP builder (DEFLATE, zero external deps). */
function createSingleFileZip(filename, contentUtf8) {
  const nameBuf = Buffer.from(filename, 'utf8');
  const dataBuf = Buffer.from(contentUtf8, 'utf8');
  const compressedBuf = zlib.deflateRawSync(dataBuf, { level: 9 });
  const crc = crc32(dataBuf);

  // Fixed DOS timestamp for deterministic builds (2026-12-03 00:00:00)
  const dosTime = 0;
  const dosDate = ((2026 - 1980) << 9) | (12 << 5) | 3;

  const localHeader = Buffer.alloc(30);
  localHeader.writeUInt32LE(0x04034b50, 0);
  localHeader.writeUInt16LE(20, 4); // version needed
  localHeader.writeUInt16LE(0x0800, 6); // UTF-8 flag
  localHeader.writeUInt16LE(8, 8); // deflate
  localHeader.writeUInt16LE(dosTime, 10);
  localHeader.writeUInt16LE(dosDate, 12);
  localHeader.writeUInt32LE(crc, 14);
  localHeader.writeUInt32LE(compressedBuf.length, 18);
  localHeader.writeUInt32LE(dataBuf.length, 22);
  localHeader.writeUInt16LE(nameBuf.length, 26);
  localHeader.writeUInt16LE(0, 28);

  const centralOffset = localHeader.length + nameBuf.length + compressedBuf.length;

  const centralHeader = Buffer.alloc(46);
  centralHeader.writeUInt32LE(0x02014b50, 0);
  centralHeader.writeUInt16LE(20, 4);
  centralHeader.writeUInt16LE(20, 6);
  centralHeader.writeUInt16LE(0x0800, 8);
  centralHeader.writeUInt16LE(8, 10);
  centralHeader.writeUInt16LE(dosTime, 12);
  centralHeader.writeUInt16LE(dosDate, 14);
  centralHeader.writeUInt32LE(crc, 16);
  centralHeader.writeUInt32LE(compressedBuf.length, 20);
  centralHeader.writeUInt32LE(dataBuf.length, 24);
  centralHeader.writeUInt16LE(nameBuf.length, 28);
  centralHeader.writeUInt16LE(0, 30);
  centralHeader.writeUInt16LE(0, 32);
  centralHeader.writeUInt16LE(0, 34);
  centralHeader.writeUInt16LE(0, 36);
  centralHeader.writeUInt32LE(0, 38);
  centralHeader.writeUInt32LE(0, 42);

  const centralSize = centralHeader.length + nameBuf.length;
  const endRecord = Buffer.alloc(22);
  endRecord.writeUInt32LE(0x06054b50, 0);
  endRecord.writeUInt16LE(0, 4);
  endRecord.writeUInt16LE(0, 6);
  endRecord.writeUInt16LE(1, 8);
  endRecord.writeUInt16LE(1, 10);
  endRecord.writeUInt32LE(centralSize, 12);
  endRecord.writeUInt32LE(centralOffset, 16);
  endRecord.writeUInt16LE(0, 20);

  return Buffer.concat([localHeader, nameBuf, compressedBuf, centralHeader, nameBuf, endRecord]);
}

function crc32(buf) {
  let crc = 0xffffffff;
  for (let i = 0; i < buf.length; i++) {
    crc ^= buf[i];
    for (let j = 0; j < 8; j++) {
      crc = (crc >>> 1) ^ (0xedb88320 & -(crc & 1));
    }
  }
  return (crc ^ 0xffffffff) >>> 0;
}

export function compileBundle() {
  const skillFile = path.join(skillDir, 'SKILL.md');
  const skillRaw = fs.readFileSync(skillFile, 'utf8').replace(/\r\n/g, '\n').trim();
  const description = extractDescription(skillRaw);
  const skillBody = stripFrontmatter(skillRaw);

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

  const moduleLines = [];
  for (let i = 0; i < modules.length; i++) {
    const mod = modules[i];
    moduleLines.push(
      '---',
      '',
      `<!-- MODULE ${i + 1}/${modules.length}: ${mod.relPath} -->`,
      '',
      mod.content,
      ''
    );
  }

  const bundleLines = [
    `<!-- AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY. Run: node skills/math_lesson_analysis/scripts/build_bundle.mjs -->`,
    `<!-- RUBRIC_VERSION: ${RUBRIC_VERSION} | MODULES: ${modules.length} | SHA256_16: ${digest} -->`,
    '',
    `# 数学课堂多模态分析 Skill 完整编译包（\`${RUBRIC_VERSION}\`）`,
    '',
    `> **单链接完整加载声明**：本文件已完整整合 \`SKILL.md\` 及全部 ${modules.length} 份评分标准、解析规范、方法论与双文件模板（校验指纹 \`${digest}\`）。读取本文件后即具备全部执行依据，无需再次抓取子文件链接；请务必在最终报告与 JSON 中标明 \`${RUBRIC_VERSION}\`，且**严禁生成或转换为 Google Doc**。`,
    '',
    '## 目录清单（已全部内嵌于下文）',
    '0. 核心执行指令（`SKILL.md`）',
    ...modules.map((m, idx) => `${idx + 1}. \`${m.relPath}\``),
    '',
    '---',
    '',
    skillBody,
    '',
    ...moduleLines,
  ];

  const exportLines = [
    '---',
    'name: math-lesson-analysis',
    `version: ${RUBRIC_VERSION}`,
    `description: "${description.replace(/"/g, '\\"')}"`,
    '---',
    '',
    `# 数学课堂多模态分析 Skill 完整编译包（\`${RUBRIC_VERSION}\`）`,
    '',
    `> **完整内嵌规范**：此 Gemini Web 导入版已整合核心指令和全部 ${modules.length} 份规范模块（校验指纹 \`${digest}\`），直接读取本文件即可；报告与 JSON 均使用 \`${RUBRIC_VERSION}\`，且**严禁生成或转换为 Google Doc**。`,
    '',
    '## 目录清单（已全部内嵌于下文）',
    '0. 核心执行指令（`SKILL.md`）',
    ...modules.map((m, idx) => `${idx + 1}. \`${m.relPath}\``),
    '',
    '---',
    '',
    makeGeminiStandaloneSkillBody(skillBody),
    '',
    ...moduleLines,
  ];

  return {
    content: bundleLines.join('\n'),
    exportContent: exportLines.join('\n'),
    digest,
    moduleCount: modules.length,
  };
}

const isMain = process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url);
if (isMain) {
  const checkOnly = process.argv.includes('--check');
  const { content, exportContent, digest, moduleCount } = compileBundle();

  if (checkOnly) {
    if (!fs.existsSync(bundlePath) || !fs.existsSync(exportSkillPath) || !fs.existsSync(exportZipPath)) {
      console.error('FAIL: Missing compiled artifacts. Run build_bundle.mjs to generate them.');
      process.exit(1);
    }
    const existingBundle = fs.readFileSync(bundlePath, 'utf8').replace(/\r\n/g, '\n');
    const existingExport = fs.readFileSync(exportSkillPath, 'utf8').replace(/\r\n/g, '\n');
    if (existingBundle !== content || existingExport !== exportContent) {
      console.error('FAIL: BUNDLE.md or exports/math-lesson-analysis/SKILL.md is out of sync. Run build_bundle.mjs.');
      process.exit(1);
    }
    console.log(`OK: BUNDLE.md & Gemini export are in sync (${moduleCount} modules, ${Buffer.byteLength(content, 'utf8')} bytes, sha256:${digest}).`);
    process.exit(0);
  }

  fs.writeFileSync(bundlePath, content, 'utf8');
  fs.mkdirSync(path.dirname(exportSkillPath), { recursive: true });
  fs.writeFileSync(exportSkillPath, exportContent, 'utf8');
  const zipBuf = createSingleFileZip('SKILL.md', exportContent);
  fs.writeFileSync(exportZipPath, zipBuf);
  console.log(
    `Built ${RUBRIC_VERSION} artifacts (${moduleCount} modules, sha256:${digest}):\n` +
    `  - BUNDLE.md (${Buffer.byteLength(content, 'utf8')} bytes)\n` +
    `  - exports/math-lesson-analysis/SKILL.md (${Buffer.byteLength(exportContent, 'utf8')} bytes)\n` +
    `  - exports/math-lesson-analysis-gemini.zip (${zipBuf.length} bytes)`
  );
}

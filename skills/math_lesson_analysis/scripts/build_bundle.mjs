#!/usr/bin/env node
/**
 * Compiles skills/math_lesson_analysis/SKILL.md + references/*.md into:
 *  1. skills/math_lesson_analysis/BUNDLE.md           (single-URL GitHub Raw bundle)
 *  2. exports/math-lesson-analysis/SKILL.md           (self-contained Gemini Web import SKILL.md)
 *  3. exports/math-lesson-analysis-gemini.zip         (Gemini Web Skill ZIP containing SKILL.md)
 *
 * Usage:
 *   node skills/math_lesson_analysis/scripts/build_bundle.mjs          # write all artifacts
 *   node skills/math_lesson_analysis/scripts/build_bundle.mjs --check  # verify all compiled artifacts are in sync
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

export const RUBRIC_VERSION = 'MLA-v1.3';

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

function makeEmbeddedSkillBody(skillBody, label) {
  const pattern = /## 二、规范加载协议[\s\S]*?(?=\n---\n)/;
  if (!pattern.test(skillBody)) {
    throw new Error('Could not locate "## 二、规范加载协议" section in SKILL.md');
  }
  return skillBody.replace(
    pattern,
    [
      `## 二、规范加载协议（${label}）`,
      '',
      `本文件已完整内嵌 ${RUBRIC_VERSION} 全部 ${MODULE_ORDER.length} 份规范模块，无需联网重抓子文件；执行前须通读全文并严格按文末模板、JSON Schema、自适应作业规范与 4 项自检交付。`,
      '',
    ].join('\n')
  );
}

/** Minimal deterministic single-file ZIP builder (DEFLATE, zero external deps). */
export function createSingleFileZip(filename, contentUtf8) {
  const nameBuf = Buffer.from(filename, 'utf8');
  const dataBuf = Buffer.from(contentUtf8, 'utf8');
  const compressedBuf = zlib.deflateRawSync(dataBuf, { level: 9 });
  const crc = crc32(dataBuf);

  // Fixed DOS timestamp for deterministic builds (2026-12-05 00:00:00)
  const dosTime = 0;
  const dosDate = ((2026 - 1980) << 9) | (12 << 5) | 5;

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
    `> **单链接完整规范（\`${RUBRIC_VERSION} Lean\`｜\`sha256:${digest}\`）**：已整合 \`SKILL.md\` 与全部 ${modules.length} 份规范模块，无需重抓子文件；报告与 JSON 均标 \`${RUBRIC_VERSION}\`，严禁生成或转换为 Google Doc。`,
    '',
    makeEmbeddedSkillBody(skillBody, '单链接完整编译包'),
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
    `> **Gemini 单文件导入版（\`${RUBRIC_VERSION} Lean\`｜\`sha256:${digest}\`）**：已整合核心指令与全部 ${modules.length} 份规范模块；报告与 JSON 均标 \`${RUBRIC_VERSION}\`，严禁生成或转换为 Google Doc。`,
    '',
    makeEmbeddedSkillBody(skillBody, 'Gemini 单文件导入版'),
    '',
    ...moduleLines,
  ];

  const content = bundleLines.join('\n');
  const exportContent = exportLines.join('\n');
  const zipBuffer = createSingleFileZip('SKILL.md', exportContent);

  return {
    content,
    exportContent,
    zipBuffer,
    digest,
    moduleCount: modules.length,
  };
}

const isMain = process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url);
if (isMain) {
  const checkOnly = process.argv.includes('--check');
  const { content, exportContent, zipBuffer, digest, moduleCount } = compileBundle();

  if (checkOnly) {
    if (!fs.existsSync(bundlePath) || !fs.existsSync(exportSkillPath) || !fs.existsSync(exportZipPath)) {
      console.error('FAIL: Missing compiled artifacts. Run build_bundle.mjs to generate them.');
      process.exit(1);
    }
    const existingBundle = fs.readFileSync(bundlePath, 'utf8').replace(/\r\n/g, '\n');
    const existingExport = fs.readFileSync(exportSkillPath, 'utf8').replace(/\r\n/g, '\n');
    const existingZip = fs.readFileSync(exportZipPath);
    if (existingBundle !== content || existingExport !== exportContent || !existingZip.equals(zipBuffer)) {
      console.error('FAIL: BUNDLE.md, exports/math-lesson-analysis/SKILL.md, or ZIP is out of sync. Run build_bundle.mjs.');
      process.exit(1);
    }
    console.log(
      `OK: All ${RUBRIC_VERSION} compiled artifacts are in sync ` +
      `(${moduleCount} modules, BUNDLE=${content.length} chars, Export=${exportContent.length} chars, ZIP=${zipBuffer.length} bytes, sha256:${digest}).`
    );
    process.exit(0);
  }

  fs.writeFileSync(bundlePath, content, 'utf8');
  fs.mkdirSync(path.dirname(exportSkillPath), { recursive: true });
  fs.writeFileSync(exportSkillPath, exportContent, 'utf8');
  fs.writeFileSync(exportZipPath, zipBuffer);
  console.log(
    `Built ${RUBRIC_VERSION} artifacts (${moduleCount} modules, sha256:${digest}):\n` +
    `  - BUNDLE.md (${content.length} chars, ${Buffer.byteLength(content, 'utf8')} bytes)\n` +
    `  - exports/math-lesson-analysis/SKILL.md (${exportContent.length} chars, ${Buffer.byteLength(exportContent, 'utf8')} bytes)\n` +
    `  - exports/math-lesson-analysis-gemini.zip (${zipBuffer.length} bytes)`
  );
}

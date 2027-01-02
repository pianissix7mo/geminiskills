#!/usr/bin/env node
/**
 * Automated validation suite for skills/math-lesson-analysis (MLA-v1.4.1).
 * Checks:
 *  1. BUNDLE.md, Gemini export SKILL.md, legacy BUNDLE & ZIP synchronization + 28,000-36,000 char budget
 *  2. SKILL.md frontmatter, RUBRIC_VERSION consistency & exclusion of removed features
 *  3. GitHub Raw URL manifest integrity, pinned SHA & 8 complete modules
 *  4. Canonical MLA-v1.4.1 scoring, 4-domain/50-topic MathQA taxonomy, 18 difficulty anchors & 4-stage homework coverage
 *  5. math-classroom technical compatibility (cross-checked against local repo if present)
 *  6. Sample report schema compliance (incl. Proactivity 3.3), concise length & no teacher-eval/next-lesson plan
 *  7. JSON MLA-v1.3 backward-compatible + MLA-v1.4.1 additive schema (template & sample_data.json), 50-topic check, enums, time closure & ceilings
 *  8. Scoring examples calibration coverage (13 cases) & privacy/PII hygiene
 */
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { compileBundle, MODULE_ORDER, RELEASE, RUBRIC_VERSION } from './build_bundle.mjs';

const scriptDir = path.dirname(fileURLToPath(import.meta.url));
const skillDir = path.resolve(scriptDir, '..');
const repoRoot = path.resolve(skillDir, '..', '..');

const SCHEMA_VERSION = "MLA-v1.4";
const RAW_PREFIX = 'https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/';

const TAXONOMY = {
  ALG: [
    '不等式与最值', '多项式与根', '函数方程与函数不等式', '数列、递推与级数', '方程与方程组',
    '三角函数与恒等式', '复数与单位根', '线性代数与代数结构', '代数式、指数与对数', '函数性质与迭代',
    '积分与积分不等式', '实分析、测度与拓扑', '微分、最值与微分方程', '极限、数列与级数',
  ],
  GEO: [
    '圆与共圆', '三角形的心与特殊线', '立体几何', '四边形、多边形与凸几何', '三角形、角度与长度',
    '切线、相切与圆幂', '几何变换与构造', '几何不等式与最值', '坐标、向量与圆锥曲线', '共线、共点与轨迹',
    '面积与割补', '相似、全等与比例',
  ],
  NT: [
    '整除、最大公因数与赋值', '同余、剩余与阶', '整数方程', '数列、多项式与数论构造', '数论函数与因数',
    '数位与进制', '质数与因数分解', '取整、有理数与逼近', '完全幂与整数表示',
  ],
  COMB: [
    '图论与网络', '棋盘、网格与铺砌', '计数、容斥与双计数', '组合几何', '极值与构造',
    '不变量与操作过程', '博弈、策略与公平分配', '离散、条件与组合概率', '染色与抽屉原理', '集合、逻辑与离散结构',
    '排列、分组与分配', '期望、方差与随机变量', '递推、生成函数与恒等式', '几何概率与连续分布', '随机游走与随机过程',
  ],
};
const DOMAIN_TOPIC_SETS = Object.fromEntries(Object.entries(TAXONOMY).map(([d, list]) => [d, new Set(list)]));
const ALL_TOPICS = new Set(Object.values(TAXONOMY).flat());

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

function assertTaxonomy(domain, mainTopic, auxTopics, ctx) {
  assert.ok(domain in DOMAIN_TOPIC_SETS, `${ctx}: invalid domain ${domain}`);
  assert.ok(DOMAIN_TOPIC_SETS[domain].has(mainTopic), `${ctx}: main_topic "${mainTopic}" does not belong to domain ${domain}`);
  assert.ok(Array.isArray(auxTopics), `${ctx}: aux_topics must be array`);
  for (const t of auxTopics) {
    assert.ok(ALL_TOPICS.has(t), `${ctx}: unknown aux_topic "${t}"`);
  }
}

const VALID_ENUMS = {
  track: new Set(['G7_10_CONTEST', 'HS_UNI_FOUNDATION', 'EUCLID_TOP25', 'EUCLID_HONOUR_ROLL', 'HIGH_OLYMPIAD']),
  domain: new Set(['ALG', 'GEO', 'NT', 'COMB']),
  response_format: new Set(['short_answer', 'full_solution', 'formal_proof']),
  bottleneck: new Set(['K', 'S', 'L', 'C']),
  hint_qualifier: new Set([null, 'CALC-RESCUE', 'CRUX']),
  role: new Set(['assessment', 'worked_example', 'assessment_to_instruction', 'variant_check']),
  completion_status: new Set(['COMPLETED', 'TEACHER-STOP', 'TIME-LIMIT', 'HOMEWORK', 'NOT-OBSERVED']),
  diagnostic_status: new Set([
    'MASTERED', 'SLIP-ONLY', 'NOT-TAUGHT', 'KNOWLEDGE-GAP', 'APPLICATION-GAP', 'REASONING-GAP', 'NOT-APPLICABLE',
  ]),
  mastery_note: new Set(['tested', 'not_taught', 'unverified_lecture']),
  error_severity: new Set(['Critical', 'Major', 'Minor']),
  flaw_severity: new Set(['Major', 'Minor']),
  confidence: new Set(['H', 'M', 'L', 'N/A']),
  cold_start_initiative: new Set(['high', 'moderate', 'low', 'unobserved']),
  help_seeking_style: new Set(['adaptive', 'passive', 'mostly_independent', 'unobserved']),
  hw_purpose: new Set(['foundation', 'consolidation', 'mastery_verification', 'transfer']),
  hw_design_role: new Set(['diagnostic_contrast', 'variation_chain', 'full_solution_core', 'interleaved_mixed', 'listki_stretch']),
  hw_source_type: new Set(['original', 'official', 'external', 'adapted']),
  hw_verification: new Set(['verified']),
};

const REQUIRED_LESSON_KEYS = [
  'student_name', 'lesson_date', 'session_suffix', 'track', 'domain', 'main_topic', 'aux_topics',
  'raw_duration_sec', 'compressed_duration_sec', 'video_parts', 'topics', 'domains_tested',
  'teacher_talk_ratio', 'student_talk_ratio', 'talk_ratio_source', 'data_integrity',
  'assessment_confidence', 'student_writing_visible',
];

const REQUIRED_SUMMARY_KEYS = [
  'total_items', 'evaluated_items', 'worked_examples', 'not_taught_items', 'homework_or_unobserved_items',
  'difficulty_min', 'difficulty_max', 'evaluated_difficulty_avg', 'evaluated_score_avg',
  'comfort_zone', 'stretch_zone', 'defer_zone_min', 'base_zone_leakage',
];

const REQUIRED_ITEM_KEYS = [
  'item_id', 'parent_id', 'title', 'role', 'completion_status', 'diagnostic_status',
  'domain', 'main_topic', 'aux_topics', 'kps', 'response_format', 'difficulty', 'difficulty_bottleneck',
  'benchmark', 'start_time', 'end_time', 'duration_sec', 'phase_sec', 'ten_x_sec',
  'score_p', 'quality_q', 'provisional', 'attempt_p_ref', 'include_in_ability_calc',
  'max_hint', 'hint_qualifier', 'crux_hint_given', 'hint_counts', 'hint_ladder_unprobed',
  'hint_effectiveness', 'understanding_u', 'understanding_conf', 'cued_mimicry',
  'idea_source', 'errors', 'latent_flaws',
];

const REQUIRED_KP_KEYS = [
  'kp', 'item_ids', 'mastery', 'mastery_note', 'understanding', 'confidence', 'reduce_drill_eligible',
];

const REQUIRED_COMP_KEYS = ['score', 'd_verified', 'confidence', 'ceiling_applied', 'domains'];

const REQUIRED_PROACTIVITY_KEYS = [
  'score', 'confidence', 'opportunity_constrained', 'constraint_reason',
  'cold_start_initiative', 'inquiry_count', 'help_seeking_style', 'extension_signals', 'evidence',
];

const REQUIRED_HW_KEYS = [
  'homework_id', 'source_item_ids', 'domain', 'main_topic', 'aux_topics',
  'target_kps', 'target_step', 'difficulty', 'purpose', 'design_role', 'response_format',
  'source_type', 'source_reference', 'source_url', 'anti_cheese_checked', 'verification_status',
];

function validateJsonPayload(data, label) {
  assert.equal(data.schema_version, SCHEMA_VERSION, `${label}: schema_version mismatch`);
  assert.equal(data.rubric_version, RUBRIC_VERSION, label + ': rubric_version mismatch');
  assert.equal('next_lesson_actions' in data, false, `${label}: forbidden key next_lesson_actions present`);

  for (const k of REQUIRED_LESSON_KEYS) assert.ok(k in data.lesson, `${label}: missing lesson.${k}`);
  assert.ok(VALID_ENUMS.track.has(data.lesson.track), `${label}: invalid lesson.track ${data.lesson.track}`);
  assertTaxonomy(data.lesson.domain, data.lesson.main_topic, data.lesson.aux_topics, `${label}: lesson`);
  for (const d of data.lesson.domains_tested) {
    assert.ok(VALID_ENUMS.domain.has(d), `${label}: invalid lesson.domains_tested entry ${d}`);
  }

  for (const k of REQUIRED_SUMMARY_KEYS) assert.ok(k in data.summary, `${label}: missing summary.${k}`);
  assert.equal(typeof data.summary.base_zone_leakage, 'boolean', `${label}: base_zone_leakage must be boolean`);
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
    assertTaxonomy(item.domain, item.main_topic, item.aux_topics, `${label}: item ${item.item_id}`);
    assert.ok(VALID_ENUMS.response_format.has(item.response_format), `${label}: invalid response_format ${item.response_format}`);
    assert.ok(Array.isArray(item.difficulty_bottleneck) && item.difficulty_bottleneck.length >= 1 && item.difficulty_bottleneck.length <= 2, `${label}: ${item.item_id} difficulty_bottleneck must have 1-2 items`);
    for (const b of item.difficulty_bottleneck) assert.ok(VALID_ENUMS.bottleneck.has(b), `${label}: invalid bottleneck ${b}`);
    assert.ok(VALID_ENUMS.hint_qualifier.has(item.hint_qualifier), `${label}: invalid hint_qualifier ${item.hint_qualifier}`);
    assert.equal(typeof item.crux_hint_given, 'boolean', `${label}: ${item.item_id} crux_hint_given must be boolean`);
    assert.equal(typeof item.cued_mimicry, 'boolean', `${label}: ${item.item_id} cued_mimicry must be boolean`);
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
      assert.equal(typeof err.resolved, 'boolean', label + ': observed error resolution must be explicit');
      assert.ok(VALID_ENUMS.error_severity.has(err.severity), `${label}: invalid error severity ${err.severity}`);
      assert.equal(typeof err.slip, 'boolean', `${label}: error.slip must be boolean`);
    }
    if (item.score_p === null) assert.equal(item.quality_q, null);
    else {
      assert.ok(Number.isInteger(item.quality_q) && item.quality_q >= 0 && item.quality_q <= 10);
      assert.ok(item.score_p <= item.quality_q, label + ': hint adjusted score exceeds final Q');
      if (item.max_hint === 'H0') assert.equal(item.score_p, item.quality_q);
      if (item.errors.some(e => e.severity === 'Critical' && !e.resolved)) assert.ok(item.quality_q <= 6, label + ': unresolved critical error inflated Q');
      if (item.max_hint === 'H1') assert.ok(item.score_p <= Math.min(9, item.quality_q));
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

  const hasC3Eligible = evaluated.some(it => it.response_format === 'full_solution' || it.response_format === 'formal_proof');
  if (hasC3Eligible) {
    assert.notEqual(data.competencies.C3.score, null, `${label}: C3 must be scored when evaluated items contain full_solution or formal_proof`);
  }

  assert.ok(data.proactivity && typeof data.proactivity === 'object', `${label}: missing proactivity block`);
  for (const k of REQUIRED_PROACTIVITY_KEYS) assert.ok(k in data.proactivity, `${label}: proactivity missing ${k}`);
  assert.ok(data.proactivity.score === null || (data.proactivity.score >= 1.0 && data.proactivity.score <= 5.0), `${label}: invalid proactivity.score`);
  assert.ok(VALID_ENUMS.confidence.has(data.proactivity.confidence), `${label}: invalid proactivity.confidence`);
  assert.equal(typeof data.proactivity.opportunity_constrained, 'boolean', `${label}: proactivity.opportunity_constrained must be boolean`);
  assert.ok(VALID_ENUMS.cold_start_initiative.has(data.proactivity.cold_start_initiative), `${label}: invalid cold_start_initiative`);
  assert.ok(VALID_ENUMS.help_seeking_style.has(data.proactivity.help_seeking_style), `${label}: invalid help_seeking_style`);
  assert.ok(Number.isInteger(data.proactivity.inquiry_count) && data.proactivity.inquiry_count >= 0, `${label}: invalid inquiry_count`);
  assert.ok(Array.isArray(data.proactivity.extension_signals) && Array.isArray(data.proactivity.evidence), `${label}: proactivity arrays invalid`);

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
    assertTaxonomy(hw.domain, hw.main_topic, hw.aux_topics, `${label}: homework ${hw.homework_id}`);
    assert.ok(VALID_ENUMS.hw_design_role.has(hw.design_role), `${label}: invalid hw design_role ${hw.design_role}`);
    assert.ok(VALID_ENUMS.response_format.has(hw.response_format), `${label}: invalid hw response_format ${hw.response_format}`);
    assert.equal(hw.anti_cheese_checked, true, `${label}: homework ${hw.homework_id} must have anti_cheese_checked=true`);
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

runCheck('1. BUNDLE.md, Gemini export SKILL.md & ZIP exist, stay in sync, and meet 28k–36k char target', () => {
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
    existingExport.length >= 28000 && existingExport.length <= 36000,
    `Export SKILL.md length ${existingExport.length} chars outside 28,000–36,000 target`
  );
  assert.ok(
    existingBundle.length >= 28000 && existingBundle.length <= 36000,
    `BUNDLE.md length ${existingBundle.length} chars outside 28,000–36,000 target`
  );
  return `Export=${existingExport.length} chars (${Buffer.byteLength(existingExport, 'utf8')} B), BUNDLE=${existingBundle.length} chars, ZIP=${existingZip.length} B, sha256:${compiled.digest}`;
});

runCheck('2. SKILL.md YAML frontmatter, MLA-v1.4.1 consistency & removed-feature hygiene', () => {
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
      const index = doc.indexOf(`<!-- MODULE ${i + 1}/${MODULE_ORDER.length}: ${filename} -->\n\n${src}`, offset);
      assert.ok(index >= 0, 'Missing or reordered ' + mod);
      offset = index + src.length;
    });
  }
  assert.ok(content.startsWith('<!-- ' + RELEASE + ' |'));
  return `${checked.size} main paths, pinned URL and ${MODULE_ORDER.length} complete modules`;
});

runCheck('4. Canonical MLA-v1.4.1 scoring, 50-topic taxonomy, 18 difficulty anchors & 4-stage homework coverage', () => {
  const exportSkill = fs.readFileSync(path.join(repoRoot, 'exports', 'math-lesson-analysis', 'SKILL.md'), 'utf8');
  for (const token of ['上传文件', 'Create document', '原始字节', 'application/vnd.google-apps.*', '.gdoc', '未归档/未核验', '首次上传起', '强制 MIME `text/plain`', '禁止 `text/markdown`', '不再重试另建']) {
    assert.ok(exportSkill.includes(token), 'Missing ordinary-file delivery guard: ' + token);
  }
  const entryMd = fs.readFileSync(path.join(skillDir, 'SKILL.md'), 'utf8');
  assert.ok(entryMd.includes('首次及每次上传') && entryMd.includes('强制 MIME `text/plain`') && entryMd.includes('禁用 `text/markdown`'), 'Missing first-upload Markdown MIME guard in canonical entry');

  const requiredTokens = [
    'D1.0–D10.0', 'Gauss', 'Pascal', 'Cayley', 'AMC 8', 'CIMC', 'Fermat', 'CSMC', 'Euclid', 'AMC 10', 'AMC 12', 'AIME', 'COMC', 'CMO', 'IMO',
    'P0–P10', 'H0', 'H1', 'H2', 'H3', 'H4', 'H5', 'E+', 'E~', 'E-', 'CALC-RESCUE', 'CRUX',
    'U0', 'U1', 'U2', 'U3', 'U4', 'cued_mimicry',
    'M0(未学)', 'M0(缺失)', 'M1', 'M2', 'M3', 'M4',
    'C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8', 'Proactivity', 'opportunity_constrained',
    'short_answer', 'full_solution', 'formal_proof',
    'E-READ', 'E-MODEL', 'E-CONCEPT', 'E-STRAT', 'E-CALC', 'E-LOGIC', 'E-ENCODE',
    'LF-CASE', 'LF-BOUND', 'LF-DOMAIN', 'LF-SUFF', 'LF-COUNTER', 'LF-QUANT', 'LF-RIGOR',
    'NOT-TAUGHT', 'KNOWLEDGE-GAP', 'APPLICATION-GAP', 'REASONING-GAP',
    'Critical', 'Major', 'Minor', 'Optional',
    'TEACHER-STOP', 'TIME-LIMIT', 'HOMEWORK', 'NOT-OBSERVED',
    'D_verified', 'Base-Zone Leakage', 'Anti-Cheese', '课堂数据.json', 'Google Doc', 'N/A', '偶发失误', '未测 H1–H3',
    'bank_question_id', 'estimated_minutes', 'MathQA_Final_14642.sqlite', 'MathQA_Final_14642.csv', 'question_topics', 'student_question_view', '4.5–8.5',
    '120–180', 'Cayley Q20', '20–30', '10–14', 'diagnostic_contrast', 'interleaved_mixed', 'listki_stretch',
    'adaptive_homework', '_Homework.pdf', '不生成教师解答', 'homework/', '一题一页',
  ];
  for (const tok of requiredTokens) {
    assert.ok(exportSkill.includes(tok), `Missing canonical token in export SKILL.md: ${tok}`);
  }

  const taxonomyMd = fs.readFileSync(path.join(skillDir, 'references/topic_taxonomy.md'), 'utf8');
  assert.equal(ALL_TOPICS.size, 50, 'Expected 50 unique taxonomy topics');
  for (const topic of ALL_TOPICS) {
    assert.ok(taxonomyMd.includes('`' + topic + '`'), `topic_taxonomy.md missing exact topic: ${topic}`);
  }

  const diffRubric = fs.readFileSync(path.join(skillDir, 'references/difficulty_rubric.md'), 'utf8');
  const anchorSection = diffRubric.split('## 4. 跨领域客观难度校准锚点')[1] || '';
  const anchorRows = anchorSection
    .split('\n')
    .filter(line => /^\|\d+\.\d\|/.test(line.trim()));
  assert.equal(anchorRows.length, 18, `Expected 18 difficulty calibration anchors, found ${anchorRows.length}`);

  return `${requiredTokens.length} canonical tokens + 50 exact topics + ${anchorRows.length} difficulty anchors verified`;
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
    '### 3.3 本课学习主动性观察',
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

runCheck('7. JSON MLA-v1.4.1 additive compatibility (template & sample_data.json), 50-topic check, enums, time closure & ceilings', () => {
  const sampleData = JSON.parse(fs.readFileSync(path.join(skillDir, 'examples/sample_data.json'), 'utf8'));
  validateJsonPayload(sampleData, 'sample_data.json');

  const tplText = fs.readFileSync(path.join(skillDir, 'references/report_template.md'), 'utf8');
  const jsonMatch = tplText.match(/```json\n([\s\S]*?)\n```/);
  assert.ok(jsonMatch, 'Missing JSON schema block in report_template.md');
  const templateData = JSON.parse(jsonMatch[1]);
  validateJsonPayload(templateData, 'report_template.md');

  return `sample_data.json (${sampleData.items.length} items, ${sampleData.adaptive_homework.length} HW) & report_template.md schema 100% compatible`;
});

runCheck('8. Scoring examples calibration coverage (13 cases) & privacy/PII hygiene', () => {
  const scoring = fs.readFileSync(path.join(skillDir, 'examples/scoring_examples.md'), 'utf8');
  for (let i = 1; i <= 13; i++) {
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
  return '13 calibration cases present; zero media/PII artifacts';
});

runCheck('9. Regression: per-item formats, actual hints, and corrected P', () => {
  const s = JSON.parse(fs.readFileSync(path.join(skillDir, 'examples/sample_data.json'), 'utf8'));
  const jsonMatch = fs.readFileSync(path.join(skillDir, 'references/report_template.md'), 'utf8').match(/```json\n([\s\S]*?)\n```/);
  const t = JSON.parse(jsonMatch[1]);
  const byId = Object.fromEntries(s.items.map(x => [x.item_id,x]));
  assert.equal(byId.Q3.response_format,'short_answer'); assert.equal(byId.Q3.max_hint,'H0');
  assert.equal(byId.Q3.score_p,10); assert.equal(byId.Q3.latent_flaws.length,0);
  assert.equal(byId.Q2a.response_format,'full_solution'); assert.equal(byId.Q4a.response_format,'formal_proof');
  for (const it of [byId.Q2a,t.items[0]]) {
    assert.equal(it.quality_q,10); assert.equal(it.max_hint,'H1');
    assert.equal(it.score_p,9); assert.equal(it.errors[0].severity,'Critical');
    assert.equal(it.errors[0].resolved,true); assert.equal(it.latent_flaws.length,0);
  }
  const bad = structuredClone(t); bad.items[0].errors[0].resolved = false;
  assert.throws(() => validateJsonPayload(bad,'unresolved omission'), /unresolved critical error/);
  assert.equal(t.schema_version,SCHEMA_VERSION); assert.equal(t.rubric_version,RUBRIC_VERSION);
  return 'short-answer no full-solution penalty; corrected Critical Q10→P9; reject unresolved omission at Q10; schema v1.4 retained';
});

console.log(`\nSummary: ${passed} passed, ${failed} failed.`);
if (failed > 0) process.exit(1);

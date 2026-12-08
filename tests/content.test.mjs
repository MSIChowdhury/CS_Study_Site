// Content and saved-progress checks for the static site, run with Node's built-in test runner:
//   node --test tests/
// The site's own scripts are loaded into a sandbox with just the browser globals they touch at load time.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import vm from 'node:vm';
import path from 'node:path';

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const html = readFileSync(path.join(root, 'site', 'index.html'), 'utf8');
// Load the scripts in the order index.html does, except app.js (it builds the UI) and py-worker.js.
const scripts = [...html.matchAll(/<script src="([^"?]+)/g)].map((m) => m[1]).filter((s) => !s.endsWith('app.js'));

const sandbox = { location: { hostname: 'example.test', search: '' }, console };
sandbox.window = sandbox;
vm.createContext(sandbox);
for (const s of scripts) vm.runInContext(readFileSync(path.join(root, 'site', s), 'utf8'), sandbox, { filename: s });
const CS = sandbox.CS;
// app.js defines this one helper the exam builders call; same behaviour: n random questions from a unit.
CS.pickFromUnit = (u, n) => CS.shuffle(u.quiz).slice(0, n).map((q) => Object.assign({}, q, { unit: u.id }));

const fixture = JSON.parse(readFileSync(path.join(root, 'tests', 'fixtures', 'progress-contract.json'), 'utf8'));

test('index.html loads every script it references', () => {
  assert.ok(scripts.length >= 15, `only ${scripts.length} scripts found`);
  assert.equal(CS.units.length, 10);
});

test('every quiz question is a valid multiple-choice question', () => {
  for (const u of CS.units) {
    assert.ok(u.quiz.length >= 12, `unit ${u.id} has ${u.quiz.length} questions; quizzes draw 12`);
    for (const q of u.quiz) {
      assert.equal(q.type, 'mcq');
      assert.equal(q.options.length, 4, `unit ${u.id} ${q.tag}: needs 4 options`);
      assert.equal(new Set(q.options).size, 4, `unit ${u.id} ${q.tag}: options must differ`);
      assert.ok(Number.isInteger(q.answer) && q.answer >= 0 && q.answer < 4, `unit ${u.id} ${q.tag}: bad answer index`);
    }
  }
});

test('exams build the documented number of questions', () => {
  assert.equal(CS.exams.cp1.build().length, 20);
  assert.equal(CS.exams.cp2.build().length, 16);
  for (const k of ['mock1', 'mock2']) assert.equal(CS.exams[k].build().length, 32, k);
  for (const k of ['style1', 'style2']) {
    const qs = CS.exams[k].build();
    assert.equal(qs.length, 32, k);
    assert.equal(qs.reduce((t, q) => t + (q.points || 1), 0), 100, `${k} must total 100 points`);
  }
});

test('mock finals 1 and 2 never share a question', () => {
  const ids = (k) => new Set(CS.exams[k].build().map((q) => q.code));
  const a = ids('mock1');
  for (let i = 0; i < 20; i++) for (const c of ids('mock2')) assert.ok(!a.has(c), 'a question appears in both mocks');
});

test('analytical problems are complete and worth 20 points each', () => {
  const { problems, papers } = CS.analytical;
  const ids = new Set(problems.map((p) => p.id));
  assert.equal(ids.size, problems.length, 'problem ids must be unique');
  for (const p of problems) {
    assert.equal(p.points, 20, p.id);
    assert.ok(p.parts.length && p.answer.length && p.marks.length, `${p.id} is missing parts, answer or marks`);
  }
  for (const paper of papers) {
    assert.equal(paper.ids.length, 3, `paper ${paper.n}`);
    for (const id of paper.ids) assert.ok(ids.has(id), `paper ${paper.n}: unknown problem ${id}`);
  }
});

test('cheat sheet downloads point at files that exist', () => {
  assert.equal(CS.downloads.length, 2);
  for (const d of CS.downloads) readFileSync(path.join(root, 'site', 'downloads', d.file));
});

// Students' progress is saved in their browsers under these keys (see blank() and sectionKey() in app.js).
// Renaming a unit id, reordering lessons, or renaming an exam or analytical id would orphan saved progress.
test('saved-progress keys are unchanged', () => {
  const now = {
    units: Object.fromEntries(CS.units.map((u) => [u.id, u.sections.length])),
    exams: Object.keys(CS.exams).sort(),
    analytical: CS.analytical.problems.map((p) => p.id).sort(),
    papers: CS.analytical.papers.map((p) => `paper-${p.n}`),
  };
  assert.deepEqual(JSON.parse(JSON.stringify(now)), fixture);   // plain objects: sandbox values have their own prototypes
});

(function () {
// Every quiz, checkpoint and exam is multiple choice, using the questions in tools/examstyle.py
// (generated into examstyle.js as CS.examStyle). Each question joins its unit's quiz pool here.
const styleQs = CS.examStyle || [];
for (const q of styleQs) {
  const u = CS.units.find((x) => x.id === q.unit);
  if (u) u.quiz.push(q);
}
const unitsIn = (ids) => CS.units.filter((u) => ids.includes(u.id));
const byChapter = (qs) => qs.map((q, i) => [q, i]).sort((a, b) => a[0].ch - b[0].ch || a[1] - b[1]).map(([q]) => q);

// Checkpoints: 4 questions from each unit, with feedback after each answer.
function checkpoint(ids) {
  return () => byChapter(unitsIn(ids).flatMap((u) => CS.pickFromUnit(u, 4)));
}

// Mock finals: 32 questions from Units 1–9 in chapter order, like the course exams.
// Mock 1 uses every other question of each unit and Mock 2 the rest, so the two never overlap.
const MOCK_LAYOUT = { 1: 3, 2: 3, 3: 6, 4: 4, 5: 4, 6: 3, 7: 4, 8: 2, 9: 3 };
function mock(half) {
  return () => {
    const qs = [];
    for (const [id, n] of Object.entries(MOCK_LAYOUT)) {
      const u = CS.units.find((x) => x.id === Number(id));
      const pool = u.quiz.filter((_, i) => i % 2 === half);
      CS.shuffle(pool).slice(0, n).forEach((q) => qs.push(Object.assign({}, q, { unit: u.id, unitTitle: `Unit ${u.id}` })));
    }
    return byChapter(qs);
  };
}

const CHAPTER_TAGS = { 1: 'Ch 01 Introduction to Python', 2: 'Ch 02 Strings', 3: 'Ch 03 Lists and Tuples', 4: 'Ch 04 Dictionaries and Sets', 5: 'Ch 05 Control Flow', 6: 'Ch 06 Functions' };
// [section, how many questions, points for each]; 31 questions + 1 free = 100 points.
const STYLE_LAYOUT = [
  ['ch1', [4, 4]], ['strings', [3, 3, 3]], ['lists', [3, 3, 3]], ['tuples', [3, 3]], ['dicts', [3, 3, 3]], ['sets', [3, 3]],
  ['match', [3, 3]], ['cond', [3, 3]], ['for', [3, 3, 3]], ['while', [3, 3, 3]], ['functions', [4, 4, 4, 3, 3, 3]],
];
const freebie = { type: 'mcq', style: true, lines: true, tag: 'Misc', q: '', points: 2, answer: 0, options: ['Good luck :)'],
  code: '"""\nMisc\n\nQuestion 1:\nThat was the last question. Good luck on the final!\n"""', explain: 'Free points.' };
function styleTest(half) {
  return () => {
    const qs = [];
    for (const [slot, points] of STYLE_LAYOUT) {
      // Test 1 draws from every other question of each section and test 2 from the rest, so they never overlap.
      const pool = styleQs.filter((q) => q.slot === slot).filter((_, i) => i % 2 === half);
      CS.shuffle(pool).slice(0, points.length).forEach((q, i) => qs.push(Object.assign({}, q, { tag: CHAPTER_TAGS[q.ch], points: points[i] })));
    }
    return qs.concat(freebie);
  };
}
const styleIntro = '<p>32 multiple-choice questions on Chapters 1–6, laid out like the course exams: every question is a short code scenario with numbered lines, and the question is in the docstring at the top or bottom. It is scored out of <b>100 points</b> and marked when you submit, with a breakdown by chapter.</p><ul><li>Read the whole snippet before the options. Many wrong options are near-misses: the wrong slice end, <code>//</code> instead of <code>%</code>, a missing space.</li><li>"Which statement is accurate?" questions can refer to line numbers.</li><li>Each retake picks new questions from the same half of the question bank.</li></ul>';

CS.exams = {
  cp1: { kind: 'Checkpoint 1', title: 'Checkpoint 1: Day 1 review', blurb: 'Mixed questions from Units 1–5, with feedback.', mode: 'practice',
    intro: '<p>20 multiple-choice questions, 4 from each of Units 1–5, laid out like the course exams. You get feedback after each answer. Score <b>80%+</b> before starting Day 2.</p>',
    build: checkpoint([1, 2, 3, 4, 5]) },
  cp2: { kind: 'Checkpoint 2', title: 'Checkpoint 2: Day 2 review', blurb: 'Mixed questions from Units 6–9, with feedback.', mode: 'practice',
    intro: '<p>16 multiple-choice questions, 4 from each of Units 6–9. Feedback after each answer. Score <b>80%+</b> before the exam-style tests.</p>',
    build: checkpoint([6, 7, 8, 9]) },
  style1: { kind: 'Exam-style test 1', title: 'Exam-style test 1', blurb: '32 multiple-choice code questions, Chapters 1–6, out of 100.', mode: 'exam', breakdown: 'tag', points: true,
    intro: styleIntro, passNext: 'Now take Exam-style test 2.', build: styleTest(0) },
  style2: { kind: 'Exam-style test 2', title: 'Exam-style test 2', blurb: 'Different questions, same layout, out of 100.', mode: 'exam', breakdown: 'tag', points: true,
    intro: styleIntro, passNext: 'Now take the mock finals.', build: styleTest(1) },
  mock1: { kind: 'Mock final 1', title: 'Mock final exam 1', blurb: '75 minutes, all units, marked at the end.', mode: 'exam', minutes: 75,
    intro: '<p>A full practice final: 32 multiple-choice questions from every unit, in chapter order, laid out like the course exams. You have <b>75 minutes</b>. Answers are only marked when you submit.</p><ul><li>Answer the ones you are sure about first, then come back to the rest.</li><li>Jump between questions with the numbered buttons.</li><li>Trace the code line by line on paper: most wrong options are near-misses.</li></ul>',
    passNext: 'Now take Mock final 2.', build: mock(0) },
  mock2: { kind: 'Mock final 2', title: 'Mock final exam 2', blurb: '75 minutes, all units, different questions.', mode: 'exam', minutes: 75,
    intro: '<p>A second full practice final: 32 different multiple-choice questions from every unit. <b>75 minutes</b>, marked when you submit.</p><ul><li>Answer the ones you are sure about first, then come back to the rest.</li><li>Jump between questions with the numbered buttons.</li><li>Trace the code line by line on paper: most wrong options are near-misses.</li></ul>',
    passNext: 'You are ready. Skim the cheat sheets before the exam.', build: mock(1) },
};

CS.examTips = [
  { h: 'The 2-day plan' },
  { table: [['When', 'What', 'Time'],
    ['Day 1 morning', 'Units 1–3: basics, strings & input, decisions & loops', '~3 h'],
    ['Day 1 afternoon', 'Units 4–5: lists & tuples, dictionaries & sets → Checkpoint 1', '~3.5 h'],
    ['Day 2 morning', 'Units 6–7: regular expressions, functions', '~3 h'],
    ['Day 2 afternoon', 'Units 8–9: errors & modules, files & libraries → Checkpoint 2', '~2.5 h'],
    ['Day 2 evening', 'Mock final 1 → fix weak topics → Mock final 2 → cheat sheets', '~3 h']] },
  { tip: 'Take a 10-minute break every hour. Short, active practice (predicting what code prints, answering quizzes) beats re-reading.' },
  { h: 'During the exam' },
  { list: [
    'Read the whole program and the question in its docstring (at the top or the bottom) before looking at the options.',
    'Trace the code on paper: write down each variable\'s value line by line, especially inside loops.',
    'Wrong options are near-misses: an off-by-one slice, <code>//</code> instead of <code>%</code>, a missing space, the wrong error name. Compare spaces and quotes exactly.',
    '"Which statement is accurate?" questions point at line numbers. Check every statement, not just the first one that looks right.',
    'If an option names an error, ask whether Python would stop before printing anything. Pick "None of the above" only after ruling out every other option.',
    'Do the questions you are sure about first. Come back to hard ones.',
  ] },
  { h: 'The ten traps the options are built around' },
  { steps: [
    'Forgetting <code>input()</code> returns a string → convert with <code>int()</code> / <code>float()</code>.',
    'Strings are immutable: <code>s.upper()</code> on its own line changes nothing.',
    '<code>:.2f</code> always shows two decimals; <code>/</code> always gives a float, <code>//</code> rounds down.',
    '<code>=</code> instead of <code>==</code> in conditions.',
    'Off-by-one in <code>range()</code> and slices — the stop value is <b>not included</b>.',
    '<code>numbers = numbers.append(x)</code> — <code>append</code> returns None.',
    '<code>KeyError</code>: check <code>key in d</code> (or use <code>.get</code>) before <code>d[key]</code>.',
    'A <code>while</code> loop whose index is never increased (endless loop), especially after <code>continue</code>.',
    'A function that <b>prints</b> instead of <b>returning</b> a value.',
    'Regex: <code>"PAID"</code> also matches inside <code>"UNPAID"</code> — include the surrounding <code>| </code> or use word boundaries.',
  ] },
  { exam: 'The course exams are multiple choice: each question is a short program with numbered lines, a docstring saying the chapter and the question, and four options. Every quiz, checkpoint, exam-style test and mock final on this site uses the same layout.' },
];
})();

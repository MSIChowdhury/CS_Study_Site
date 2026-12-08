/* App: login, router, dashboard, lessons, quizzes, exams, settings. */
(function () {
  const { el, esc } = CS;
  const view = document.getElementById('view');
  const topbar = document.getElementById('topbar');
  const CORE = () => CS.units.filter((u) => !u.optional);
  let progress = {};
  let user = null;
  let activeQuiz = null;

  // ---------- progress ----------
  const blank = () => ({ sections: {}, quizzes: {}, best: {}, exams: {}, examBest: {}, analytical: {} });
  let saveTimer = null;
  function save() {
    clearTimeout(saveTimer);
    saveTimer = setTimeout(() => {
      if (!CS.store.set(progressKey(user), progress)) CS.toast('Progress was not saved: this browser is blocking site data.');
    }, 300);
  }
  const sectionKey = (u, i) => `${u.id}-${i}`;
  const sectionsDone = (u) => u.sections.filter((_, i) => progress.sections[sectionKey(u, i)]).length;
  const best = (u) => progress.best[u.id];
  function status(u) {
    const b = best(u);
    if (b >= 80) return ['done', 'Mastered'];
    if (b != null) return ['weak', 'Needs work'];
    if (sectionsDone(u) > 0) return ['doing', 'In progress'];
    return ['todo', 'Not started'];
  }
  function unitScore(u) {
    const read = sectionsDone(u) / u.sections.length;
    return 0.3 * read * 100 + 0.7 * (best(u) || 0);
  }
  function readiness() {
    const units = CORE();
    const unitPart = units.reduce((s, u) => s + unitScore(u), 0) / units.length;
    const mocks = ['mock1', 'mock2'].map((k) => progress.examBest[k] || 0);
    return Math.round(0.8 * unitPart + 0.2 * (mocks.reduce((a, b) => a + b, 0) / 2));
  }
  function nextStep() {
    for (const u of CORE()) {
      if (best(u) >= 80) continue;
      const i = u.sections.findIndex((_, k) => !progress.sections[sectionKey(u, k)]);
      if (i >= 0) return { href: `#/unit/${u.id}/${i}`, label: u.sections[i].title, sub: `Lesson ${i + 1} of ${u.sections.length} in Unit ${u.id}, ${u.title}.`, cta: i ? 'Continue reading' : 'Start the unit' };
      return { href: `#/quiz/${u.id}`, label: `Unit ${u.id} quiz: ${u.title}`, sub: 'Score 80% or more to master this unit.', cta: 'Start the quiz' };
    }
    for (const k of ['cp1', 'cp2', 'style1', 'style2', 'mock1', 'mock2']) {
      if ((progress.examBest[k] || 0) < 80) return { href: `#/exam/${k}`, label: CS.exams[k].title, sub: CS.exams[k].blurb, cta: 'Open' };
    }
    return { href: '#/cheatsheets', label: 'You are ready for the final', sub: 'Download the cheat sheets, and retake a mock exam the morning of the final to warm up.', cta: 'Open cheat sheets' };
  }

  // ---------- profiles (saved in this browser) ----------
  const PROFILES = 'cs1342_profiles', CURRENT = 'cs1342_user';
  const progressKey = (name) => `cs1342_progress:${name}`;
  const profiles = () => CS.store.get(PROFILES, []);
  function signIn(name) {
    user = name;
    progress = Object.assign(blank(), CS.store.get(progressKey(name), {}));
    CS.store.set(CURRENT, name);
  }
  function signOut() {
    CS.store.remove(CURRENT);
    user = null;
    location.hash = '#/login';
  }
  function boot() {
    const name = CS.store.get(CURRENT, null);
    if (!name || !profiles().includes(name)) return false;
    signIn(name);
    return true;
  }

  function loginView() {
    topbar.hidden = true;
    const list = profiles();
    const card = el('div', { class: 'card login-card' });
    const nameIn = el('input', { type: 'text', id: 'name', autocomplete: 'off', autocapitalize: 'off', spellcheck: 'false', maxlength: 24 });
    const err = el('div', { class: 'error', role: 'alert' });
    const form = el('form', {},
      el('label', { for: 'name' }, list.length ? 'New profile name' : 'Your name'), nameIn, err,
      el('button', { class: 'btn primary', type: 'submit', style: 'width:100%;margin-top:8px' }, 'Create profile'));
    form.onsubmit = (e) => {
      e.preventDefault();
      const name = nameIn.value.trim().replace(/\s+/g, ' ');
      if (!/^[A-Za-z0-9 _.-]{1,24}$/.test(name)) { err.textContent = 'Use 1 to 24 letters, numbers, spaces, dots, dashes or underscores.'; return; }
      const all = profiles();
      if (all.some((p) => p.toLowerCase() === name.toLowerCase())) { err.textContent = `There is already a profile called ${name}. Pick it above, or choose another name.`; return; }
      if (!CS.store.set(PROFILES, all.concat(name))) { err.textContent = 'This browser is blocking saved data, so progress cannot be kept. Allow site data, or use a normal (not private) window.'; return; }
      signIn(name);
      location.hash = '#/';
      route();
    };
    const pick = list.length ? el('div', { class: 'profiles', style: 'margin:16px 0 4px' },
      el('span', { class: 'small muted', style: 'width:100%' }, 'Continue as'),
      list.map((p) => el('button', { class: 'btn', type: 'button', onclick: () => { signIn(p); location.hash = '#/'; route(); } }, p))) : null;
    card.append(
      el('div', { class: 'lc-head' },
        el('div', { class: 'muted' }, 'CS 1342 final revision'),
        el('h1', {}, 'Two days to the final'),
        el('p', {}, 'Short lessons, diagrams, code you can run and a quiz for every topic. Your progress is saved in this browser on this computer.')),
      el('div', { class: 'lc-body' }, pick, form));
    view.innerHTML = '';
    view.append(el('div', { class: 'login-wrap' }, card));
    if (!list.length) nameIn.focus();
  }

  // ---------- dashboard ----------
  function unitRow(u) {
    const [cls, label] = status(u);
    const done = sectionsDone(u), b = best(u);
    return el('li', {}, el('a', { class: 'reg-row', href: `#/unit/${u.id}` },
      el('span', { class: 'no' }, String(u.id)),
      el('span', { class: 'name' }, el('b', {}, u.title), el('span', {}, u.short)),
      el('span', { class: 'num' }, `${done} of ${u.sections.length} lessons`),
      el('span', { class: 'num' }, b != null ? `Best quiz ${b}%` : `About ${u.minutes} min`),
      el('span', { class: `st ${cls}` }, label)));
  }
  function examRow(k, i) {
    const e = CS.exams[k], b = progress.examBest[k];
    const [cls, label] = b >= 80 ? ['done', 'Passed'] : b != null ? ['weak', 'Retake'] : ['todo', 'Not taken'];
    return el('li', { class: i === 0 ? 'exam-first' : '' }, el('a', { class: 'reg-row', href: `#/exam/${k}` },
      el('span', { class: 'no' }, ''),
      el('span', { class: 'name' }, el('b', {}, e.title), el('span', {}, e.blurb)),
      el('span', { class: 'num both' }, b != null ? `Best ${b}%` : e.minutes ? `${e.minutes} min, timed` : e.mode === 'exam' ? 'Marked at the end' : 'Instant feedback'),
      el('span', { class: 'num' }, ''),
      el('span', { class: `st ${cls}` }, label)));
  }
  function dashboard() {
    const ns = nextStep();
    const pct = readiness();
    const weakTags = {};
    Object.values(progress.quizzes).concat(Object.values(progress.exams)).forEach((list) => {
      const last = list[list.length - 1];
      (last && last.wrongTags || []).forEach((t) => { weakTags[t] = (weakTags[t] || 0) + 1; });
    });
    const days = [
      { n: 1, title: 'Day 1: foundations and data', units: CORE().filter((u) => u.day === 1), exams: ['cp1'] },
      { n: 2, title: 'Day 2: control flow, functions, files and the mock exams', units: CORE().filter((u) => u.day === 2), exams: ['cp2', 'style1', 'style2', 'mock1', 'mock2'] },
    ];
    const mastered = CORE().filter((u) => best(u) >= 80).length;
    view.innerHTML = '';
    view.append(el('section', { class: 'hero' },
      el('p', { class: 'hello' }, `Hi ${user}. Up next:`),
      el('h1', {}, ns.label),
      el('p', { class: 'sub' }, ns.sub),
      el('a', { class: 'btn primary big', href: ns.href }, ns.cta),
      el('div', { class: 'ready' },
        el('div', { class: 'strip', role: 'img', 'aria-label': `${mastered} of ${CORE().length} units mastered` },
          CORE().map((u, i) => { const [cls, label] = status(u); return el('span', { class: cls, style: `--i:${i}`, title: `Unit ${u.id}, ${u.title}: ${label}` }); })),
        el('p', {}, el('b', {}, `${pct}% ready.`), ` ${mastered} of ${CORE().length} units mastered. Read every lesson, pass each unit quiz with 80%, then take both mock finals.`))));
    const tags = Object.keys(weakTags);
    if (tags.length) {
      view.append(el('section', { class: 'revisit' }, el('h2', {}, 'Topics to revisit'),
        el('p', { class: 'small muted' }, 'You missed these in your latest attempts. Re-read them, then retake the quiz.'),
        el('div', { class: 'profiles', style: 'margin:0' }, tags.map((t) => el('span', { class: 'chip' }, t)))));
    }
    for (const d of days) {
      const hours = Math.round(d.units.reduce((s, u) => s + u.minutes, 0) / 60 + (d.n === 1 ? 1.5 : 3));
      view.append(el('section', { class: 'register' },
        el('div', { class: 'reg-head' }, el('h2', {}, d.title), el('span', {}, `About ${hours} hours with quizzes`)),
        el('ol', { class: 'reg' }, d.units.map(unitRow), d.exams.map(examRow))));
    }
    if (CS.analytical) {
      const bank = CS.analytical.problems.filter((p) => !p.paper);
      const n = bank.filter((p) => progress.analytical[p.id]).length;
      const row = (href, title, sub, num, isDone) => el('li', {}, el('a', { class: 'reg-row', href },
        el('span', { class: 'no' }, ''), el('span', { class: 'name' }, el('b', {}, title), el('span', {}, sub)),
        el('span', { class: 'num both' }, num), el('span', { class: 'num' }, ''),
        el('span', { class: `st ${isDone ? 'done' : 'todo'}` }, isDone ? 'Done' : 'Not done')));
      view.append(el('section', { class: 'register' },
        el('div', { class: 'reg-head' }, el('h2', {}, 'Analytical practice: 40% of the final'), el('span', {}, 'Open-ended, on paper: answer 2 of 3')),
        el('ol', { class: 'reg' },
          row('#/analytical', 'Analytical questions', `${bank.length} problems in 6 styles, with model answers`, `${n} of ${bank.length} done`, n === bank.length),
          CS.analytical.papers.map((pa) => row(`#/analytical/paper/${pa.n}`, pa.title, pa.note, '40 min, answer 2 of 3', progress.analytical[`paper-${pa.n}`])))));
    }
    const opt = CS.units.filter((u) => u.optional);
    if (opt.length) {
      view.append(el('section', { class: 'register' },
        el('div', { class: 'reg-head' }, el('h2', {}, 'Bonus unit'), el('span', {}, 'Only if you have time left')),
        el('ol', { class: 'reg' }, opt.map(unitRow))));
    }
  }

  // ---------- unit lesson ----------
  // Title block, laid out like the corner of an engineering drawing.
  function titleBlock(u, title, sheet) {
    return el('div', { class: 'tblock' },
      el('div', { class: 'tb-title' }, el('h1', {}, title)),
      el('div', {}, el('span', { class: 'tb-lbl' }, 'Unit'), el('b', {}, String(u.id))),
      el('div', {}, el('span', { class: 'tb-lbl' }, 'Sheet'), el('b', {}, sheet)),
      el('div', { class: 'tb-subject' }, el('span', { class: 'tb-lbl' }, u.lectures), el('span', {}, u.title)));
  }
  function unitView(id, idx) {
    const u = CS.units.find((x) => String(x.id) === id);
    if (!u) return notFound();
    idx = idx == null ? Math.max(0, u.sections.findIndex((_, i) => !progress.sections[sectionKey(u, i)])) : Number(idx);
    if (idx === -1 || isNaN(idx)) idx = 0;
    if (idx >= u.sections.length) idx = u.sections.length - 1;   // old links to the removed per-unit cheat sheet
    const side = el('aside', { class: 'side' },
      el('p', { class: 'unit-name' }, `Unit ${u.id}: ${u.title}`),
      el('p', { class: 'lec' }, u.lectures),
      el('ol', {}, u.sections.map((s, i) => el('li', {}, el('a', { href: `#/unit/${u.id}/${i}`, class: i === idx ? 'on' : '', 'aria-current': i === idx ? 'page' : null },
        el('span', { class: 'tick' + (progress.sections[sectionKey(u, i)] ? ' on' : ''), 'aria-label': progress.sections[sectionKey(u, i)] ? 'read' : null }, progress.sections[sectionKey(u, i)] ? '✓' : ''), el('span', {}, s.title)))),
        el('li', {}, el('a', { href: `#/quiz/${u.id}` }, el('span', { class: 'tick' + (best(u) >= 80 ? ' on' : '') }, best(u) >= 80 ? '✓' : ''), el('span', {}, `Unit quiz${best(u) != null ? `, best ${best(u)}%` : ''}`)))));
    const card = el('article', { class: 'card' });
    const prose = el('div', { class: 'prose' });
    const s = u.sections[idx];
    card.append(titleBlock(u, s.title, `${idx + 1} of ${u.sections.length}`));
    if (idx === 0 && u.intro) prose.append(el('div', { class: 'callout exam', html: `<span class="lbl">Why this matters</span>${u.intro}` }));
    prose.append(CS.renderBlocks(s.blocks));
    const key = sectionKey(u, idx);
    const last = idx === u.sections.length - 1;
    const nextHref = last ? `#/quiz/${u.id}` : `#/unit/${u.id}/${idx + 1}`;
    prose.append(el('div', { class: 'pager' },
      idx > 0 ? el('a', { class: 'btn', href: `#/unit/${u.id}/${idx - 1}` }, 'Previous lesson') : el('a', { class: 'btn', href: '#/' }, 'Back to the plan'),
      el('button', { class: 'btn primary', type: 'button', onclick: () => { progress.sections[key] = true; save(); location.hash = nextHref; } },
        last ? 'Mark as read, take the unit quiz' : 'Mark as read, next lesson')));
    card.append(prose);
    view.innerHTML = '';
    view.append(el('div', { class: 'lesson' }, side, el('div', { class: 'content' }, card)));
    window.scrollTo({ top: 0 });
  }

  // ---------- quizzes ----------
  function prepare(q, u) { return Object.assign({}, q, { unit: u.id, unitTitle: `Unit ${u.id}` }); }
  CS.pickFromUnit = (u, n) => CS.shuffle(u.quiz).slice(0, n).map((q) => prepare(q, u));
  function quizView(id) {
    const u = CS.units.find((x) => String(x.id) === id);
    if (!u) return notFound();
    const start = () => {
      activeQuiz = CS.Quiz.start(view, {
        title: `Unit ${u.id} quiz: ${u.title}`, crumb: 'Practice. You see the answer after each question.',
        questions: CS.pickFromUnit(u, 12), mode: 'practice',
        passMsg: 'Unit mastered!', passNext: 'Move on to the next unit.',
        onFinish: (r) => {
          (progress.quizzes[u.id] = progress.quizzes[u.id] || []).push(r);
          progress.best[u.id] = Math.max(progress.best[u.id] || 0, r.pct);
          save();
        },
        retry: start,
        actions: [{ label: 'Back to the lessons', href: `#/unit/${u.id}/0` }, { label: 'Back to the plan', href: '#/', primary: true }],
      });
    };
    start();
  }
  function examView(k) {
    const e = CS.exams[k];
    if (!e) return notFound();
    view.innerHTML = '';
    const b = progress.examBest[k];
    view.append(el('div', { class: 'narrow' }, el('div', { class: 'card' },
      el('h1', {}, e.title), el('div', { class: 'prose', html: e.intro }),
      b != null ? el('p', { class: 'muted' }, `Your best so far: ${b}%`) : null,
      el('div', { class: 'row', style: 'margin-top:16px' },
        el('a', { class: 'btn', href: '#/' }, 'Back to the plan'),
        el('button', { class: 'btn primary', type: 'button', onclick: run }, e.minutes ? 'Start the timer' : 'Start')))));
    function run() {
      activeQuiz = CS.Quiz.start(view, {
        title: e.title, crumb: e.mode !== 'exam' ? 'Practice. You see the answer after each question.' : e.minutes ? 'Timed. Answers are marked when you submit.' : 'Answers are marked when you submit.',
        questions: e.build(), mode: e.mode, minutes: e.minutes, breakdown: e.breakdown || 'unit', points: e.points,
        passMsg: 'Great result!', passNext: e.passNext || '',
        onFinish: (r) => {
          (progress.exams[k] = progress.exams[k] || []).push(r);
          progress.examBest[k] = Math.max(progress.examBest[k] || 0, r.pct);
          save();
        },
        retry: run,
        actions: [{ label: 'Back to the plan', href: '#/', primary: true }],
      });
    }
  }

  // ---------- other pages ----------
  function cheatsheets() {
    view.innerHTML = '';
    const fmt = (iso) => new Date(`${iso}T12:00:00`).toLocaleDateString(undefined, { year: 'numeric', month: 'long', day: 'numeric' });
    const wrap = el('div', { class: 'narrow' }, el('div', { class: 'page-head' }, el('h1', {}, 'Cheat sheets')),
      el('p', { class: 'muted' }, 'Two printable PDFs (US Letter). Print at "Actual size" (100%), double-sided, flipping on the long edge. When a sheet is updated, the same button gives you the new version; check the date below.'));
    for (const d of CS.downloads || []) {
      const href = `downloads/${d.file}?v=${d.updated}`;   // the date makes browsers fetch a new copy after an update
      wrap.append(el('div', { class: 'card dl-card' },
        el('span', { class: 'dl-use' }, d.use),
        el('h2', {}, d.title),
        el('p', {}, d.about),
        el('p', { class: 'small muted' }, `Last updated ${fmt(d.updated)} · PDF, ${d.kb} KB`),
        el('div', { class: 'row' },
          el('a', { class: 'btn primary', href, download: d.file }, 'Download PDF'),
          el('a', { class: 'btn', href, target: '_blank', rel: 'noopener' }, 'Open in a new tab'))));
    }
    wrap.append(el('p', { class: 'small muted' }, 'The announcement says "a cheat sheet is allowed". If only one sheet is allowed in the final, take the 1-sheet version and use the 10-side one to study.'));
    view.append(wrap);
  }
  function examTips() {
    view.innerHTML = '';
    view.append(el('div', { class: 'narrow' }, el('div', { class: 'page-head' }, el('h1', {}, 'Exam strategy')), el('div', { class: 'prose' }, CS.renderBlocks(CS.examTips))));
  }
  function settings() {
    view.innerHTML = '';
    const keep = (msg) => { CS.store.set(progressKey(user), progress) ? CS.toast(msg) : CS.toast('Progress was not saved: this browser is blocking site data.'); };
    const fileIn = el('input', { type: 'file', accept: '.json,application/json', hidden: true });
    fileIn.onchange = async () => {
      const f = fileIn.files[0];
      if (!f) return;
      try {
        const data = JSON.parse(await f.text());
        if (!data || typeof data !== 'object' || !data.sections) throw new Error('This is not a progress file from this guide.');
        if (!confirm('Replace your current progress with this file?')) return;
        progress = Object.assign(blank(), data);
        keep('Progress imported.');
        settings();
      } catch (e) { CS.toast(e.message); }
    };
    view.append(el('div', { class: 'narrow' },
      el('div', { class: 'page-head' }, el('h1', {}, `Profile: ${user}`)),
      el('div', { class: 'card', style: 'margin-top:16px' }, el('h3', {}, 'Your progress'),
        el('p', { class: 'muted small' }, 'Progress is saved in this browser. Clearing browsing data erases it, so export a copy if you want a backup. Import it on another computer or browser to carry on there.'),
        el('div', { class: 'row' },
          el('button', { class: 'btn', type: 'button', onclick: () => {
            const a = el('a', { href: URL.createObjectURL(new Blob([JSON.stringify(progress, null, 2)], { type: 'application/json' })), download: `cs1342-progress-${user}.json` });
            a.click(); URL.revokeObjectURL(a.href);
          } }, 'Export progress'),
          el('button', { class: 'btn', type: 'button', onclick: () => fileIn.click() }, 'Import progress'), fileIn,
          el('button', { class: 'btn', type: 'button', onclick: () => {
            if (!confirm('Reset all your progress? This cannot be undone.')) return;
            progress = blank(); keep('Progress reset.');
          } }, 'Reset progress'))),
      el('div', { class: 'card', style: 'margin-top:16px' }, el('h3', {}, 'Profiles'),
        el('p', { class: 'muted small' }, 'Sharing this computer? Each person can have their own profile.'),
        el('div', { class: 'row' },
          el('button', { class: 'btn', type: 'button', onclick: signOut }, 'Switch profile'),
          el('button', { class: 'btn', type: 'button', onclick: () => {
            if (!confirm(`Delete the profile ${user} and all its progress? This cannot be undone.`)) return;
            CS.store.set(PROFILES, profiles().filter((p) => p !== user));
            CS.store.remove(progressKey(user));
            signOut();
          } }, 'Delete this profile')))));
  }
  // ---------- analytical practice (open-ended questions, answers revealed on request) ----------
  let anTimer = null;
  let anFilter = { kind: '', lec: '' };
  const stopTimer = () => { clearInterval(anTimer); anTimer = null; };
  function answerBlocks(blocks) {
    const frag = document.createDocumentFragment();
    for (const b of blocks) {
      if (b.out != null) {
        frag.append(CS.codeBlock(b.code));
        if (b.stdin) frag.append(el('p', { class: 'small muted', style: 'margin:4px 0' }, `Typed input: ${b.stdin.trim().replace(/\n/g, ' ⏎ ')}`));
        frag.append(el('div', { class: 'out-label' }, 'Output'), el('pre', { class: 'out-static' }, b.out));
      } else frag.append(CS.renderBlocks([b]));
    }
    return frag;
  }
  function doneButton(key) {
    const btn = el('button', { class: 'btn', type: 'button' });
    const draw = () => { btn.textContent = progress.analytical[key] ? 'Done ✓ (click to undo)' : 'Mark as done'; };
    btn.onclick = () => { if (progress.analytical[key]) delete progress.analytical[key]; else progress.analytical[key] = true; save(); draw(); };
    draw();
    return btn;
  }
  function problemCard(pb, number, withReveal) {
    const an = CS.analytical;
    const card = el('article', { class: 'card an-card' });
    card.append(el('div', { class: 'q-tag' }, number ? el('span', { class: 'n' }, `Question ${number}`) : null,
      el('span', { class: 'tag' }, an.kinds[pb.kind]), el('span', { class: 'tag' }, pb.lec.map((l) => `L0${l}`).join(', ')),
      el('span', { class: 'tag' }, `about ${pb.mins} min`), el('span', { class: 'tag' }, `${pb.points} pts`)));
    card.append(el('h2', { class: 'an-title' }, pb.title));
    const prose = el('div', { class: 'prose' });
    pb.intro.forEach((t) => prose.append(el('p', { html: t })));
    if (pb.code) prose.append(CS.codeBlock(pb.code, { lines: true }));
    prose.append(el('ul', { class: 'an-parts' }, pb.parts.map((t) => el('li', { html: t }))));
    card.append(prose);
    const ans = el('div', { class: 'an-answer prose', hidden: true });
    ans.append(el('h3', {}, 'Model answer'), answerBlocks(pb.answer),
      el('h3', {}, 'Marking guide'),
      CS.renderBlocks([{ table: [['What earns points', 'Points']].concat(pb.marks.map(([t, n]) => [t, String(n)]), [['<b>Total</b>', `<b>${pb.points}</b>`]]) }]));
    if (pb.mistakes.length) ans.append(el('h3', {}, 'Common mistakes'), CS.renderBlocks([{ list: pb.mistakes }]));
    card.append(ans);
    card.reveal = () => { ans.hidden = false; };
    if (withReveal) {
      const btn = el('button', { class: 'btn primary', type: 'button' }, 'Reveal the model answer');
      btn.onclick = () => {
        ans.hidden = !ans.hidden;
        btn.textContent = ans.hidden ? 'Reveal the model answer' : 'Hide the model answer';
        if (!ans.hidden) ans.scrollIntoView({ behavior: 'smooth', block: 'start' });
      };
      card.append(el('div', { class: 'row an-actions' }, btn, doneButton(pb.id)));
    }
    return card;
  }
  function analyticalList() {
    const an = CS.analytical;
    const bank = an.problems.filter((p) => !p.paper);
    view.innerHTML = '';
    const wrap = el('div', { class: 'narrow wide' });
    wrap.append(el('div', { class: 'page-head' }, el('h1', {}, 'Analytical questions')),
      el('div', { class: 'prose' }, CS.renderBlocks([
        { exam: 'The final has an <b>analytical section worth 40%</b>: 3 open-ended questions, and you answer exactly <b>2</b>. It is on paper, so there is no computer to run your code.' },
        'These are educated guesses at that section, based on the course labs and lectures. <b>Work each one on paper first</b> (write the output, the trace table, the fixed code), then reveal the model answer to check yourself with the marking guide. Every program in the answers was run with real Python, so the outputs are exact.',
      ])));
    const papers = el('section', { class: 'register' },
      el('div', { class: 'reg-head' }, el('h2', {}, 'Practice papers'), el('span', {}, 'Like the final: answer 2 of 3 in 40 minutes')),
      el('ol', { class: 'reg' }, an.papers.map((pa) => el('li', {}, el('a', { class: 'reg-row', href: `#/analytical/paper/${pa.n}` },
        el('span', { class: 'no' }, String(pa.n)), el('span', { class: 'name' }, el('b', {}, pa.title), el('span', {}, pa.note)),
        el('span', { class: 'num both' }, '3 questions'), el('span', { class: 'num' }, ''),
        el('span', { class: `st ${progress.analytical[`paper-${pa.n}`] ? 'done' : 'todo'}` }, progress.analytical[`paper-${pa.n}`] ? 'Done' : 'Not done'))))));
    const list = el('ol', { class: 'reg' });
    const count = el('span', {});
    const drawList = () => {
      const shown = bank.filter((p) => (!anFilter.kind || p.kind === anFilter.kind) && (!anFilter.lec || p.lec.includes(Number(anFilter.lec))));
      count.textContent = `${shown.length} shown · ${bank.filter((p) => progress.analytical[p.id]).length} of ${bank.length} done`;
      list.innerHTML = '';
      shown.forEach((p) => list.append(el('li', {}, el('a', { class: 'reg-row', href: `#/analytical/p/${p.id}` },
        el('span', { class: 'no' }, String(bank.indexOf(p) + 1)),
        el('span', { class: 'name' }, el('b', {}, p.title), el('span', {}, an.kinds[p.kind])),
        el('span', { class: 'num' }, p.lec.map((l) => `L0${l}`).join(', ')),
        el('span', { class: 'num' }, `${p.mins} min`),
        el('span', { class: `st ${progress.analytical[p.id] ? 'done' : 'todo'}` }, progress.analytical[p.id] ? 'Done' : 'Not done')))));
      if (!shown.length) list.append(el('li', { class: 'small muted', style: 'padding:14px' }, 'No problems match these filters.'));
    };
    const kindChips = el('div', { class: 'profiles', style: 'margin:0' });
    const drawChips = () => {
      kindChips.innerHTML = '';
      [['', 'All types']].concat(Object.entries(an.kinds)).forEach(([k, label]) => kindChips.append(
        el('button', { class: 'chip' + (anFilter.kind === k ? ' on' : ''), type: 'button', 'aria-pressed': anFilter.kind === k ? 'true' : 'false',
          onclick: () => { anFilter.kind = k; drawChips(); drawList(); } }, label)));
    };
    const lecSel = el('select', { 'aria-label': 'Filter by lecture', onchange: () => { anFilter.lec = lecSel.value; drawList(); } },
      el('option', { value: '' }, 'All lectures'), Object.entries(an.lectures).map(([k, v]) => el('option', { value: k }, v)));
    lecSel.value = anFilter.lec;
    drawChips(); drawList();
    wrap.append(papers, el('section', { class: 'register' },
      el('div', { class: 'reg-head' }, el('h2', {}, 'All problems'), count),
      el('div', { class: 'an-filters' }, kindChips, lecSel), list));
    view.append(wrap);
  }
  function analyticalProblem(id) {
    const an = CS.analytical;
    const bank = an.problems.filter((p) => !p.paper);
    const i = bank.findIndex((p) => p.id === id);
    if (i < 0) return notFound();
    view.innerHTML = '';
    const wrap = el('div', { class: 'narrow wide' });
    wrap.append(el('div', { class: 'crumb no-print' }, el('a', { href: '#/analytical' }, 'Analytical questions'), ` · Problem ${i + 1} of ${bank.length}`),
      el('p', { class: 'small muted no-print' }, 'Answer on paper first, then reveal the model answer at the bottom.'),
      problemCard(bank[i], null, true),
      el('div', { class: 'pager no-print' },
        i > 0 ? el('a', { class: 'btn', href: `#/analytical/p/${bank[i - 1].id}` }, 'Previous problem') : el('a', { class: 'btn', href: '#/analytical' }, 'All problems'),
        el('button', { class: 'btn', type: 'button', onclick: () => window.print() }, 'Print (without answers)'),
        i < bank.length - 1 ? el('a', { class: 'btn primary', href: `#/analytical/p/${bank[i + 1].id}` }, 'Next problem') : el('a', { class: 'btn primary', href: '#/analytical' }, 'All problems')));
    view.append(wrap);
    window.scrollTo({ top: 0 });
  }
  function analyticalPaper(n) {
    const an = CS.analytical;
    const pa = an.papers.find((x) => String(x.n) === String(n));
    if (!pa) return notFound();
    view.innerHTML = '';
    const timerEl = el('span', { class: 'timer', hidden: true });
    const startBtn = el('button', { class: 'btn', type: 'button' }, 'Start the 40-minute timer');
    startBtn.onclick = () => {
      stopTimer();
      const deadline = Date.now() + 40 * 60000;
      const tick = () => {
        const left = Math.max(0, deadline - Date.now());
        timerEl.textContent = `⏱ ${Math.floor(left / 60000)}:${String(Math.floor((left % 60000) / 1000)).padStart(2, '0')}`;
        timerEl.classList.toggle('low', left < 5 * 60000);
        if (left <= 0) { stopTimer(); CS.toast('Time is up. Finish your sentence, then reveal the answers.'); }
      };
      timerEl.hidden = false; startBtn.textContent = 'Restart the timer'; tick(); anTimer = setInterval(tick, 1000);
    };
    const cards = pa.ids.map((id, k) => problemCard(an.problems.find((p) => p.id === id), k + 1, false));
    const reveal = el('button', { class: 'btn primary', type: 'button' }, 'Reveal all model answers');
    reveal.onclick = () => {
      stopTimer();
      cards.forEach((c) => c.reveal());
      progress.analytical[`paper-${pa.n}`] = true; save();
      reveal.remove();
      cards[0].scrollIntoView({ behavior: 'smooth', block: 'start' });
    };
    view.append(el('div', { class: 'narrow wide' },
      el('div', { class: 'crumb no-print' }, el('a', { href: '#/analytical' }, 'Analytical questions'), ' · Practice paper'),
      el('div', { class: 'page-head' }, el('h1', {}, pa.title), el('span', { class: 'spacer' }), timerEl),
      el('div', { class: 'prose' }, CS.renderBlocks([{ exam: `Answer <b>any 2</b> of the 3 questions on paper, in 40 minutes, like the analytical section of the final. Each question is worth 20 points. Topics: ${pa.note}` }])),
      el('div', { class: 'row no-print', style: 'margin:12px 0 20px' }, startBtn, el('button', { class: 'btn', type: 'button', onclick: () => window.print() }, 'Print the paper')),
      cards,
      el('div', { class: 'pager no-print' }, el('a', { class: 'btn', href: '#/analytical' }, 'Back to the list'), reveal)));
    window.scrollTo({ top: 0 });
  }
  function analyticalView(sub, id) {
    if (!CS.analytical) return notFound();
    if (sub === 'p') return analyticalProblem(id);
    if (sub === 'paper') return analyticalPaper(id);
    return analyticalList();
  }

  function notFound() { view.innerHTML = '<div class="card"><h1>There is no page here</h1><p><a href="#/">Go back to the plan</a></p></div>'; }

  // Developer self-test: runs every example and checks every auto-graded answer.
  async function selftest() {
    view.innerHTML = '';
    const log = el('div', { class: 'card' }, el('h1', {}, 'Self-test'));
    const status = el('p', {}, 'Running…');
    log.append(status);
    view.append(log);
    let fails = 0, count = 0;
    const report = (ok, label, extra) => { count++; if (!ok) { fails++; log.append(el('div', { class: 'feedback no' }, el('b', {}, label), extra ? el('pre', { class: 'code' }, extra) : null)); } };
    const all = CS.units.flatMap((u) => u.quiz.map((q) => [u, q]));
    for (const u of CS.units) {
      for (const [si, s] of u.sections.entries()) for (const b of s.blocks) if (b.run != null) {
        const r = await CS.run(b.run, b.stdin || '');
        report(b.error ? !!r.stderr : (!r.stderr && !r.timeout), `Unit ${u.id} lesson ${si + 1}: example ${b.error ? 'should raise an error' : 'failed'}`, r.stderr + '\n' + b.run.slice(0, 300));
      }
    }
    for (const [u, q] of all) {
      report(Number.isInteger(q.answer) && q.answer >= 0 && q.answer < q.options.length && new Set(q.options).size === q.options.length,
        `Unit ${u.id} question (${q.tag}): bad options or answer`);
      if (q.prints == null) continue;   // NumPy/theory questions are checked by hand
      // The snippet must print the same here as it did in real Python when the bank was built.
      const r = await CS.run(q.code, q.stdin || '');
      report(CS.normOut(r.stdout) === CS.normOut(q.prints) && !!r.stderr === !!q.fails && !r.timeout, `Unit ${u.id} question (${q.tag})`, `expected:\n${q.prints}\ngot:\n${r.stdout}${r.stderr}`);
    }
    for (const v of (CS.analytical ? CS.analytical.verify : [])) {
      const r = await CS.run(v.code, v.stdin || '');
      report(CS.normOut(r.stdout) === CS.normOut(v.out) && !!r.stderr === !!v.fails && !r.timeout, 'Analytical program', `expected:\n${v.out}\ngot:\n${r.stdout}${r.stderr}\n---\n${v.code.slice(0, 300)}`);
    }
    status.textContent = `${count} checks, ${fails} failed.`;
    status.id = 'selftest-done';
  }

  // ---------- router ----------
  async function route() {
    if (activeQuiz) { activeQuiz.stop(); activeQuiz = null; }
    stopTimer();
    const parts = location.hash.replace(/^#\/?/, '').split('/');
    if (!user && !boot()) { loginView(); return; }
    if (['unit', 'selftest'].includes(parts[0])) CS.warmPython();   // only lessons run code now
    if (parts[0] === 'login') { location.hash = '#/'; return; }
    topbar.hidden = false;
    document.getElementById('who').textContent = user;
    document.querySelectorAll('.topnav a').forEach((a) => a.classList.toggle('active', a.getAttribute('href') === '#/' + parts[0] || (parts[0] === '' && a.getAttribute('href') === '#/')));
    switch (parts[0]) {
      case '': dashboard(); break;
      case 'unit': unitView(parts[1], parts[2]); break;
      case 'quiz': quizView(parts[1]); break;
      case 'exam': examView(parts[1]); break;
      case 'cheatsheets': cheatsheets(); break;
      case 'exam-tips': examTips(); break;
      case 'analytical': analyticalView(parts[1], parts[2]); break;
      case 'settings': settings(); break;
      case 'selftest': selftest(); break;
      default: notFound();
    }
    view.focus({ preventScroll: true });
  }
  window.addEventListener('hashchange', route);
  route();
})();

/* Quiz engine: practice mode (instant feedback) and exam mode (timed, graded at the end). */
(function () {
  const { el, esc } = CS;

  const normOut = (s) => String(s ?? '').replace(/\r/g, '').split('\n').map((l) => l.replace(/\s+$/, '')).join('\n').replace(/^\n+|\n+$/g, '');
  CS.normOut = normOut;

  // Grade one question. Every question is multiple choice. Returns {correct}.
  CS.grade = function (q, answer) {
    return { correct: answer === q.answer };
  };

  function answerText(q) {
    return q.style ? `<span class="keep-space">${q.options[q.answer]}</span>` : q.options[q.answer];
  }

  function feedbackBox(q, g) {
    const box = el('div', { class: `feedback ${g.correct ? 'ok' : 'no'}` });
    box.append(el('h4', {}, g.correct ? 'Correct' : 'Not quite'));
    if (!g.correct) box.append(el('div', { html: `<b>Answer:</b> ${answerText(q)}` }));
    if (q.explain) box.append(el('p', { html: q.explain }));
    return box;
  }

  // Build the answer buttons. getAnswer() returns the chosen option's index.
  function answerWidget(q, saved, locked, onChange) {
    const wrap = el('div');
    let sel = saved;
    const opts = el('div', { class: 'options', role: 'radiogroup' });
    q.options.forEach((o, i) => {
      const b = el('button', { class: 'opt' + (sel === i ? ' sel' : ''), type: 'button', role: 'radio', 'aria-checked': sel === i ? 'true' : 'false', disabled: locked },
        el('span', { class: 'key' }, 'ABCDEFG'[i]), el('span', { class: q.style ? 'keep-space' : null, html: o }));
      b.onclick = () => {
        sel = i;
        [...opts.children].forEach((c, j) => { c.classList.toggle('sel', j === i); c.setAttribute('aria-checked', j === i); });
        onChange && onChange(i);
      };
      opts.append(b);
    });
    wrap.append(opts);
    wrap.getAnswer = () => sel;
    wrap.markResult = () => {
      [...opts.children].forEach((c, j) => {
        if (j === q.answer) c.classList.add('right');
        else if (j === sel) c.classList.add('wrong');
      });
    };
    return wrap;
  }

  // ---------- quiz runner ----------
  CS.Quiz = {
    start(root, cfg) {
      const qs = cfg.questions;
      const state = qs.map(() => ({ answer: undefined, graded: null }));
      const exam = cfg.mode === 'exam';
      let cur = 0;
      let timerId = null;
      let deadline = exam && cfg.minutes ? Date.now() + cfg.minutes * 60000 : null;
      let finished = false;

      const head = el('div', { class: 'quiz-head' });
      const dots = el('div', { class: 'qdots', 'aria-label': 'Questions' });
      const body = el('div');
      root.innerHTML = '';
      root.append(head, dots, body);

      const timerEl = el('span', { class: 'timer' });
      head.append(el('div', {}, el('div', { class: 'crumb' }, cfg.crumb || ''), el('h1', { style: 'margin:.2em 0' }, cfg.title)),
        el('div', { class: 'row' }, deadline ? timerEl : null,
          el('button', { class: 'btn', type: 'button', onclick: () => finish() }, exam ? 'Submit exam' : 'Finish quiz')));

      function tick() {
        const left = Math.max(0, deadline - Date.now());
        const m = Math.floor(left / 60000), s = Math.floor((left % 60000) / 1000);
        timerEl.textContent = `⏱ ${m}:${String(s).padStart(2, '0')}`;
        timerEl.classList.toggle('low', left < 5 * 60000);
        if (left <= 0) { CS.toast('Time is up. Your exam was submitted.'); finish(true); }
      }
      if (deadline) { tick(); timerId = setInterval(tick, 1000); }

      function drawDots() {
        dots.innerHTML = '';
        qs.forEach((q, i) => {
          const s = state[i];
          const cls = [i === cur ? 'cur' : '', s.graded ? (s.graded.correct ? 'right' : 'wrong') : (s.answer != null && s.answer !== '' ? 'ans' : '')].join(' ');
          dots.append(el('button', { class: cls, type: 'button', title: `Question ${i + 1}`, onclick: () => { cur = i; draw(); } }, String(i + 1)));
        });
      }

      function draw() {
        drawDots();
        const q = qs[cur], s = state[cur];
        const locked = !exam && !!s.graded;
        const card = el('div', { class: 'card q-card' });
        card.append(el('div', { class: 'q-tag' }, el('span', { class: 'n' }, `Question ${cur + 1} of ${qs.length}`),
          cfg.breakdown === 'unit' && q.unitTitle ? el('span', { class: 'tag' }, q.unitTitle) : null, q.tag ? el('span', { class: 'tag' }, q.tag) : null,
          q.style && !q.points ? el('span', { class: 'tag' }, 'Exam style') : null, q.points ? el('span', { class: 'tag' }, `${q.points} pts`) : null));
        // Exam-style questions carry the question inside the code's docstring.
        if (q.q) card.append(el('div', { class: 'q-text', html: `<p><b>${q.q}</b></p>` }));
        if (q.code) card.append(CS.codeBlock(q.code, { lines: q.lines }));
        const w = answerWidget(q, s.answer, locked, (v) => { s.answer = v; if (exam) drawDots(); });
        card.append(w);
        const nav = el('div', { class: 'pager' });
        const prev = el('button', { class: 'btn', type: 'button', disabled: cur === 0, onclick: () => { s.answer = w.getAnswer(); cur--; draw(); } }, 'Previous');
        const next = el('button', { class: 'btn', type: 'button', onclick: () => { s.answer = w.getAnswer(); if (cur < qs.length - 1) { cur++; draw(); } else finish(); } }, cur < qs.length - 1 ? 'Next question' : (exam ? 'Submit exam' : 'See results'));
        if (!exam && !s.graded) {
          const check = el('button', { class: 'btn primary', type: 'button' }, 'Check answer');
          check.onclick = () => {
            const a = w.getAnswer();
            if (a == null) { CS.toast('Choose an answer first.'); return; }
            s.answer = a;
            s.graded = CS.grade(q, a);
            draw();
          };
          nav.append(prev, check, next);
        } else nav.append(prev, next);
        if (s.graded && !exam) {
          w.markResult();
          card.append(feedbackBox(q, s.graded));
        }
        card.append(nav);
        body.innerHTML = '';
        body.append(card);
        const focusable = card.querySelector('.opt');
        if (focusable) focusable.focus({ preventScroll: true });
      }

      function finish(force) {
        if (finished) return;
        const unanswered = state.filter((s) => s.answer == null).length;
        if (!force && unanswered && !confirm(`${unanswered} question(s) unanswered. ${exam ? 'Submit' : 'Finish'} anyway? Unanswered questions count as wrong.`)) return;
        finished = true;
        clearInterval(timerId);
        dots.innerHTML = '';
        state.forEach((s, i) => { if (!s.graded) s.graded = CS.grade(qs[i], s.answer); });
        // Questions count 1 each unless they carry points (the exam-style tests are out of 100).
        const pts = (q) => q.points || 1;
        const total = qs.reduce((t, q) => t + pts(q), 0);
        const score = qs.reduce((t, q, i) => t + (state[i].graded.correct ? pts(q) : 0), 0);
        const result = {
          score, total, pct: Math.round((100 * score) / total), date: new Date().toISOString(),
          byUnit: {}, byTag: {},
        };
        qs.forEach((q, i) => {
          const ok = state[i].graded.correct;
          for (const [key, name] of [['byUnit', q.unit], ['byTag', q.tag || 'general']]) {
            if (name == null) continue;
            const r = (result[key][name] = result[key][name] || { right: 0, total: 0 });
            r.total++; if (ok) r.right++;
          }
        });
        result.wrongTags = Object.entries(result.byTag).filter(([, r]) => r.right < r.total).map(([t]) => t);
        cfg.onFinish && cfg.onFinish(result);
        showResults(result);
      }

      function showResults(result) {
        head.querySelector('.row').innerHTML = '';
        const pass = result.pct >= (cfg.passMark || 80);
        const card = el('div', { class: 'card' });
        card.append(el('div', { class: 'row' },
          el('div', {}, el('p', { class: 'score-big', style: `color:var(${pass ? '--good' : '--warn'})` }, `${result.pct}%`),
            el('div', { class: 'muted' }, cfg.points ? `${result.score} of ${result.total} points` : `${result.score} of ${result.total} correct`)),
          el('div', { class: 'spacer' }),
          el('div', { style: 'max-width:420px', html: pass
            ? `<b>${cfg.passMsg || 'Mastered!'}</b> ${cfg.passNext || ''}`
            : `<b>Not there yet.</b> Aim for 80%+. Check the breakdown below, re-read those lessons, then retry with a fresh set of questions.` })));
        const weak = Object.entries(cfg.breakdown === 'unit' ? result.byUnit : result.byTag);
        if (weak.length) {
          const tbl = [[cfg.breakdown === 'unit' ? 'Unit' : 'Topic', 'Score']];
          weak.sort((a, b) => a[1].right / a[1].total - b[1].right / b[1].total).forEach(([k, r]) => {
            const name = cfg.breakdown === 'unit' ? (CS.units.find((u) => String(u.id) === String(k)) || {}).title || k : k;
            tbl.push([esc(name), `${r.right} of ${r.total}`]);
          });
          card.append(el('h3', {}, 'Breakdown'), CS.renderBlocks([{ table: tbl }]));
        }
        const actions = el('div', { class: 'row', style: 'margin-top:14px' });
        (cfg.actions || []).forEach((a) => actions.append(el('a', { class: 'btn' + (a.primary ? ' primary' : ''), href: a.href }, a.label)));
        actions.append(el('button', { class: 'btn', type: 'button', onclick: () => cfg.retry && cfg.retry() }, 'Retry with new questions'));
        card.append(actions);
        const review = el('div', { class: 'card', style: 'margin-top:16px' }, el('h2', { style: 'margin-top:0' }, 'Review your answers'));
        qs.forEach((q, i) => {
          const g = state[i].graded;
          const item = el('div', { class: 'review-item' });
          item.append(el('div', { class: 'q-tag' }, el('span', { class: g.correct ? 'mark-ok' : 'mark-no' }, g.correct ? '✓' : '✗'), el('span', { class: 'n' }, `Question ${i + 1}`),
            q.tag ? el('span', { class: 'tag' }, q.tag) : null, q.points ? el('span', { class: 'tag' }, `${g.correct ? q.points : 0} / ${q.points} pts`) : null));
          if (q.q) item.append(el('div', { class: 'q-text', html: `<p><b>${q.q}</b></p>` }));
          if (q.code) item.append(CS.codeBlock(q.code, { lines: q.lines }));
          const a = state[i].answer;
          if (a != null) item.append(el('div', { class: 'small', html: `Your answer: <span class="${q.style ? 'keep-space' : ''}">${q.options[a]}</span>` }));
          item.append(feedbackBox(q, g));
          review.append(item);
        });
        body.innerHTML = '';
        body.append(card, review);
        window.scrollTo({ top: 0 });
      }

      draw();
      return { stop: () => clearInterval(timerId) };
    },
  };
})();

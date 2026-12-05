/* Quiz engine: practice mode (instant feedback) and exam mode (timed, graded at the end). */
(function () {
  const { el, esc } = CS;

  const normOut = (s) => String(s ?? '').replace(/\r/g, '').split('\n').map((l) => l.replace(/\s+$/, '')).join('\n').replace(/^\n+|\n+$/g, '');
  const normFill = (s) => String(s ?? '').replace(/\s+/g, '').replace(/'/g, '"');
  CS.normOut = normOut;

  // Grade one question. Returns {correct, detail}.
  CS.grade = async function (q, answer) {
    if (q.type === 'mcq') return { correct: answer === q.answer };
    if (q.type === 'output') return { correct: answer != null && normOut(answer) === normOut(q.answer) };
    if (q.type === 'fill') {
      const ok = answer != null && q.answers.some((a) => normFill(a) === normFill(answer));
      return { correct: ok };
    }
    if (q.type === 'code') {
      const code = answer ?? q.starter ?? '';
      const results = [];
      for (const t of q.tests) {
        const program = code + (t.append ? '\n' + t.append : '');
        let r;
        try { r = await CS.run(program, t.stdin || ''); } catch (e) { r = { stdout: '', stderr: e.message, timeout: false, ok: false }; }
        const pass = !r.timeout && normOut(r.stdout) === normOut(t.expected);
        results.push({ t, r, pass });
      }
      return { correct: results.every((x) => x.pass), detail: results };
    }
    return { correct: false };
  };

  function answerText(q) {
    if (q.type === 'mcq') return q.style ? `<span class="keep-space">${q.options[q.answer]}</span>` : q.options[q.answer];
    if (q.type === 'output') return `<pre class="code">${esc(q.answer)}</pre>`;
    if (q.type === 'fill') return `<code>${esc(q.answers[0])}</code>`;
    return '';
  }

  function testReport(detail, showHidden) {
    const wrap = el('div');
    const list = el('ul', { class: 'test-list' });
    detail.forEach((d, i) => {
      const name = d.t.label || (d.t.stdin ? `input ${JSON.stringify(d.t.stdin.replace(/\n$/, ''))}` : `test ${i + 1}`);
      list.append(el('li', { class: d.pass ? 'pass' : 'fail' }, `${d.pass ? '✓' : '✗'} ${name}`));
    });
    wrap.append(list);
    const firstFail = detail.find((d) => !d.pass);
    if (firstFail) {
      const got = firstFail.r.timeout ? '(stopped: took longer than 5 seconds)' : (firstFail.r.stdout || '') + (firstFail.r.stderr ? '\n' + firstFail.r.stderr.trim() : '');
      wrap.append(el('div', { class: 'diff' },
        el('div', {}, el('div', { class: 'small muted' }, 'Expected output'), el('pre', {}, firstFail.t.expected)),
        el('div', {}, el('div', { class: 'small muted' }, 'Your output'), el('pre', {}, got || '(nothing)'))));
    }
    return wrap;
  }

  function feedbackBox(q, g) {
    const box = el('div', { class: `feedback ${g.correct ? 'ok' : 'no'}` });
    box.append(el('h4', {}, g.correct ? 'Correct' : 'Not quite'));
    if (!g.correct && q.type !== 'code') box.append(el('div', { html: `<b>Answer:</b> ${answerText(q)}` }));
    if (q.type === 'code' && g.detail) box.append(testReport(g.detail));
    if (q.explain) box.append(el('p', { html: q.explain }));
    if (q.type === 'code' && q.solution) {
      const btn = el('button', { class: 'btn small', type: 'button' }, 'Show a model solution');
      const sol = CS.codeBlock(q.solution);
      sol.hidden = true;
      btn.onclick = () => { sol.hidden = !sol.hidden; btn.textContent = sol.hidden ? 'Show a model solution' : 'Hide solution'; };
      box.append(btn, sol);
    }
    return box;
  }

  // Build the answer widget. getAnswer() returns the current answer.
  function answerWidget(q, saved, locked, onChange) {
    const wrap = el('div');
    let get;
    if (q.type === 'mcq') {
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
      get = () => sel;
      wrap.markResult = () => {
        [...opts.children].forEach((c, j) => {
          if (j === q.answer) c.classList.add('right');
          else if (j === sel) c.classList.add('wrong');
        });
      };
    } else if (q.type === 'output') {
      const ta = el('textarea', { class: 'answer', rows: Math.max(2, normOut(q.answer).split('\n').length + 1), placeholder: 'Type exactly what the program prints', disabled: locked, spellcheck: 'false' });
      ta.value = saved ?? '';
      ta.oninput = () => onChange && onChange(ta.value);
      wrap.append(el('label', {}, 'What does it print?'), ta);
      get = () => ta.value;
    } else if (q.type === 'fill') {
      const inp = el('input', { type: 'text', class: 'answer', placeholder: 'Fill in the blank', disabled: locked, spellcheck: 'false', style: 'font-family:var(--mono)' });
      inp.value = saved ?? '';
      inp.oninput = () => onChange && onChange(inp.value);
      wrap.append(el('label', {}, 'Your answer for ____'), inp);
      get = () => inp.value;
    } else if (q.type === 'code') {
      const ed = CS.editor(saved ?? q.starter ?? '', Math.max(8, (q.starter || '').split('\n').length + 3));
      ed.readOnly = locked;
      ed.oninput = () => onChange && onChange(ed.value);
      const out = el('pre', { class: 'out', hidden: true });
      const first = q.tests[0];
      const stdin = el('textarea', { rows: Math.max(1, (first.stdin || '').split('\n').length) });
      stdin.value = first.stdin || '';
      const runBtn = el('button', { class: 'btn small', type: 'button' }, 'Run my code');
      runBtn.onclick = async () => {
        out.hidden = false; out.textContent = CS.runningText();
        try {
          const program = ed.value + (first.append ? '\n' + first.append : '');
          CS.formatResult(out, await CS.run(program, stdin.value));
        } catch (e) { out.textContent = e.message; }
      };
      wrap.append(el('div', { class: 'runner' },
        el('div', { class: 'bar-top' }, el('span', {}, 'Your code'), el('span', { class: 'spacer' }), runBtn),
        ed,
        (first.stdin || /input\(/.test(q.starter || '')) ? el('div', { class: 'stdin' }, el('span', {}, 'Input:'), stdin) : null,
        out));
      if (q.showExample !== false) {
        const ex = el('div', { class: 'small' });
        ex.innerHTML = first.stdin
          ? `<b>Example.</b> With the input <code>${esc(first.stdin.trim().replace(/\n/g, ' ⏎ '))}</code> it should print:`
          : '<b>Expected output:</b>';
        wrap.append(ex, el('pre', { class: 'code' }, first.expected));
      }
      get = () => ed.value;
    }
    wrap.getAnswer = get;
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
        if (q.code && q.type !== 'code') card.append(CS.codeBlock(q.code, { lines: q.lines }));
        const w = answerWidget(q, s.answer, locked, (v) => { s.answer = v; if (exam) drawDots(); });
        card.append(w);
        const nav = el('div', { class: 'pager' });
        const prev = el('button', { class: 'btn', type: 'button', disabled: cur === 0, onclick: () => { s.answer = w.getAnswer(); cur--; draw(); } }, 'Previous');
        const next = el('button', { class: 'btn', type: 'button', onclick: () => { s.answer = w.getAnswer(); if (cur < qs.length - 1) { cur++; draw(); } else finish(); } }, cur < qs.length - 1 ? 'Next question' : (exam ? 'Submit exam' : 'See results'));
        if (!exam && !s.graded) {
          const check = el('button', { class: 'btn primary', type: 'button' }, q.type === 'code' ? 'Submit & test' : 'Check answer');
          check.onclick = async () => {
            const a = w.getAnswer();
            if (a == null || a === '') { CS.toast('Choose or type an answer first.'); return; }
            s.answer = a;
            check.disabled = true; check.textContent = 'Checking…';
            s.graded = await CS.grade(q, a);
            draw();
          };
          nav.append(prev, check, next);
        } else nav.append(prev, next);
        if (s.graded && !exam) {
          if (q.type === 'mcq') w.markResult();
          card.append(feedbackBox(q, s.graded));
        }
        card.append(nav);
        body.innerHTML = '';
        body.append(card);
        const focusable = card.querySelector('textarea, input, .opt');
        if (focusable && q.type !== 'code') focusable.focus({ preventScroll: true });
      }

      async function finish(force) {
        if (finished) return;
        const unanswered = state.filter((s) => s.answer == null || s.answer === '').length;
        if (!force && unanswered && !confirm(`${unanswered} question(s) unanswered. ${exam ? 'Submit' : 'Finish'} anyway? Unanswered questions count as wrong.`)) return;
        finished = true;
        clearInterval(timerId);
        body.innerHTML = '<div class="card center"><p>Grading your answers…</p></div>';
        dots.innerHTML = '';
        for (let i = 0; i < qs.length; i++) {
          const s = state[i];
          if (!s.graded) s.graded = (s.answer == null || s.answer === '') && qs[i].type !== 'code' ? { correct: false } : await CS.grade(qs[i], s.answer);
        }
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
          if (q.code && q.type !== 'code') item.append(CS.codeBlock(q.code, { lines: q.lines }));
          const a = state[i].answer;
          if (q.type === 'mcq' && a != null) item.append(el('div', { class: 'small', html: `Your answer: <span class="${q.style ? 'keep-space' : ''}">${q.options[a]}</span>` }));
          else if (q.type !== 'mcq' && a) item.append(el('div', { class: 'small muted' }, 'Your answer:'), el('pre', { class: 'code' }, a));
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

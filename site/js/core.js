/* Shared helpers: content registry, API calls, code highlighting, runnable code boxes. */
(function () {
  const CS = (window.CS = {
    units: [],
    exams: {},
    unit(def) { this.units.push(def); this.units.sort((a, b) => a.id - b.id); },
  });

  // ---------- small DOM helpers ----------
  CS.esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  CS.el = (tag, attrs = {}, ...kids) => {
    const n = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) {
      if (k === 'html') n.innerHTML = v;
      else if (k.startsWith('on')) n.addEventListener(k.slice(2), v);
      else if (v === true) n.setAttribute(k, '');
      else if (v !== false && v != null) n.setAttribute(k, v);
    }
    for (const kid of kids.flat()) if (kid != null) n.append(kid.nodeType ? kid : document.createTextNode(kid));
    return n;
  };
  CS.toast = (msg) => {
    const t = CS.el('div', { class: 'toast', role: 'status' }, msg);
    document.body.append(t);
    setTimeout(() => t.remove(), 2200);
  };
  CS.shuffle = (arr) => {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
    return a;
  };

  // ---------- browser storage (profiles and progress live on this computer) ----------
  CS.store = {
    get(key, fallback) {
      try { const v = localStorage.getItem(key); return v == null ? fallback : JSON.parse(v); } catch { return fallback; }
    },
    set(key, value) {
      try { localStorage.setItem(key, JSON.stringify(value)); return true; } catch { return false; }
    },
    remove(key) { try { localStorage.removeItem(key); } catch { /* nothing to remove */ } },
  };

  // ---------- running Python ----------
  // Opened with start.py: the local server runs code with the computer's own Python (works offline).
  // Opened from the website: Pyodide runs it in the browser. Add ?engine=browser to force Pyodide.
  const RUN_SECONDS = 5;
  let useServer = ['127.0.0.1', 'localhost'].includes(location.hostname) && !/[?&]engine=browser/.test(location.search);
  let worker = null, browserReady = false, seq = 0;
  const pending = new Map();
  function startWorker() {
    worker = new Worker('js/py-worker.js');
    worker.onmessage = ({ data }) => {
      const job = pending.get(data.id);
      if (!job) return;
      if (data.started) { browserReady = true; job.started(); return; }
      pending.delete(data.id);
      job.done(data.failed
        ? { stdout: '', stderr: 'Python could not load. The first run needs an internet connection; check it and try again.', timeout: false, ok: false }
        : data);
    };
  }
  function runInBrowser(code, stdin) {
    if (!worker) startWorker();
    return new Promise((resolve) => {
      const id = ++seq;
      let timer = null;
      pending.set(id, {
        // The time limit starts when the program starts, not while Python is still loading.
        started: () => {
          timer = setTimeout(() => {
            worker.terminate(); worker = null; browserReady = false;
            for (const [k, job] of pending) if (k !== id) job.done({ stdout: '', stderr: 'Stopped because another program ran too long. Run it again.', timeout: false, ok: false });
            pending.clear();
            resolve({ stdout: '', stderr: '', timeout: true, ok: false });
          }, RUN_SECONDS * 1000);
        },
        done: (r) => { clearTimeout(timer); resolve(r); },
      });
      worker.postMessage({ id, code, stdin });
    });
  }
  CS.run = async (code, stdin = '') => {
    if (useServer) {
      try {
        const res = await fetch('api/run', { method: 'POST', headers: { 'X-CS1342': '1', 'Content-Type': 'application/json' }, body: JSON.stringify({ code, stdin }) });
        if (res.ok) return await res.json();
      } catch { /* the local server is gone; fall back to the browser */ }
      useServer = false;
    }
    return runInBrowser(code, stdin);
  };
  // Load Python in the background so the first Run is quick.
  CS.warmPython = () => { if (!useServer && !worker) runInBrowser('', ''); };
  CS.runningText = () => (!useServer && !browserReady ? 'Starting Python in your browser. The first run takes a few seconds…' : 'Running…');

  // ---------- Python syntax highlighting ----------
  const KW = new Set('False None True and as assert break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield match case'.split(' '));
  const BI = new Set('print input len range int float str bool list dict set tuple sum max min sorted abs round type open enumerate zip map filter isinstance any all reversed id'.split(' '));
  const TOK = /(#[^\n]*)|([rRfFbB]{0,2}"""[\s\S]*?"""|[rRfFbB]{0,2}'''[\s\S]*?'''|[rRfFbB]{0,2}"(?:\\.|[^"\\\n])*"|[rRfFbB]{0,2}'(?:\\.|[^'\\\n])*')|(\b\d+(?:\.\d+)?(?:[eE][+-]?\d+)?j?\b)|(\b[A-Za-z_]\w*\b)/g;
  CS.highlight = (src) => {
    let out = '', last = 0, m;
    TOK.lastIndex = 0;
    while ((m = TOK.exec(src))) {
      out += CS.esc(src.slice(last, m.index));
      const t = CS.esc(m[0]);
      if (m[1]) out += `<span class="tok-com">${t}</span>`;
      else if (m[2]) out += `<span class="tok-str">${t}</span>`;
      else if (m[3]) out += `<span class="tok-num">${t}</span>`;
      else if (KW.has(m[0])) out += `<span class="tok-kw">${t}</span>`;
      else if (BI.has(m[0])) out += `<span class="tok-fn">${t}</span>`;
      else out += t;
      last = TOK.lastIndex;
    }
    return out + CS.esc(src.slice(last));
  };
  CS.codeBlock = (src, opts = {}) => {
    const clean = src.replace(/^\n/, '').replace(/\s+$/, '');
    const pre = CS.el('pre', { class: 'code', html: CS.highlight(clean) });
    if (!opts.lines) return pre;
    // Numbered lines, like the exam's code boxes ("Line 9 extracts …").
    const nums = clean.split('\n').map((_, i) => i + 1).join('\n');
    return CS.el('div', { class: 'code-lines' }, CS.el('pre', { class: 'gutter', 'aria-hidden': 'true' }, nums), pre);
  };

  // ---------- code editor (textarea with Python-friendly keys) ----------
  CS.editor = (value, rows) => {
    const ta = CS.el('textarea', { class: 'ed', spellcheck: 'false', autocapitalize: 'off', autocomplete: 'off', 'aria-label': 'Python code' });
    ta.value = value;
    ta.rows = rows || Math.min(Math.max(value.split('\n').length + 1, 4), 22);
    ta.addEventListener('keydown', (e) => {
      const s = ta.selectionStart, end = ta.selectionEnd, v = ta.value;
      if (e.key === 'Tab' && !e.shiftKey) {
        e.preventDefault();
        ta.setRangeText('    ', s, end, 'end');
      } else if (e.key === 'Enter' && !e.ctrlKey && !e.metaKey) {
        e.preventDefault();
        const lineStart = v.lastIndexOf('\n', s - 1) + 1;
        const line = v.slice(lineStart, s);
        let indent = line.match(/^\s*/)[0];
        if (/:\s*(#.*)?$/.test(line)) indent += '    ';
        ta.setRangeText('\n' + indent, s, end, 'end');
      } else if (e.key === 'Backspace' && s === end) {
        const lineStart = v.lastIndexOf('\n', s - 1) + 1;
        const before = v.slice(lineStart, s);
        if (before.length && /^ +$/.test(before) && before.length % 4 === 0) {
          e.preventDefault();
          ta.setRangeText('', s - 4, s, 'end');
        }
      }
    });
    return ta;
  };

  // ---------- runnable code box ----------
  CS.formatResult = (outEl, r) => {
    outEl.innerHTML = '';
    if (r.stdout) outEl.append(r.stdout);
    if (r.stderr) outEl.append(CS.el('span', { class: 'err' }, (r.stdout ? '\n' : '') + r.stderr.trim()));
    if (r.timeout) outEl.append(CS.el('span', { class: 'err' }, '\n⏱ Stopped after 5 seconds. Is there an endless loop?'));
    if (!r.stdout && !r.stderr && !r.timeout) outEl.append(CS.el('span', { class: 'info' }, '(no output)'));
  };
  CS.runner = (code, opts = {}) => {
    const original = code.replace(/^\n/, '').replace(/\s+$/, '');
    const ed = CS.editor(original, opts.rows);
    const out = CS.el('pre', { class: 'out', hidden: true, 'aria-live': 'polite' });
    const stdinBox = CS.el('textarea', { rows: Math.max(1, (opts.stdin || '').split('\n').length), 'aria-label': 'Program input', placeholder: 'Typed input for input(), one per line' });
    stdinBox.value = opts.stdin || '';
    const runBtn = CS.el('button', { class: 'btn small primary', type: 'button' }, 'Run');
    const resetBtn = CS.el('button', { class: 'btn small ghost', type: 'button' }, 'Reset');
    runBtn.onclick = async () => {
      out.hidden = false;
      out.innerHTML = '';
      out.append(CS.el('span', { class: 'info' }, CS.runningText()));
      runBtn.disabled = true;
      try { CS.formatResult(out, await CS.run(ed.value, stdinBox.value)); }
      catch (e) { out.innerHTML = ''; out.append(CS.el('span', { class: 'err' }, e.message)); }
      runBtn.disabled = false;
    };
    resetBtn.onclick = () => { ed.value = original; out.hidden = true; };
    ed.addEventListener('keydown', (e) => { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); runBtn.click(); } });
    const showInput = opts.stdin != null || /input\(/.test(original);
    return CS.el('div', { class: 'runner' },
      CS.el('div', { class: 'bar-top' }, CS.el('span', {}, opts.label || 'Edit and run this code (Ctrl+Enter)'), CS.el('span', { class: 'spacer' }), resetBtn, runBtn),
      ed,
      showInput ? CS.el('div', { class: 'stdin' }, CS.el('span', {}, 'Input:'), stdinBox) : null,
      out);
  };

  // ---------- lesson blocks ----------
  const CALLOUT = { analogy: 'Everyday example', tip: 'Remember', trap: 'Common trap', exam: 'Exam focus', note: 'Note' };
  CS.renderBlocks = (blocks) => {
    const frag = document.createDocumentFragment();
    for (const b of blocks) {
      if (typeof b === 'string') { frag.append(CS.el('p', { html: b })); continue; }
      if (b.h) frag.append(CS.el('h3', { html: b.h }));
      else if (b.p) frag.append(CS.el('p', { html: b.p }));
      else if (b.code != null) frag.append(CS.codeBlock(b.code));
      else if (b.run != null) frag.append(CS.runner(b.run, { stdin: b.stdin }));
      else if (b.list) frag.append(CS.el('ul', {}, b.list.map((x) => CS.el('li', { html: x }))));
      else if (b.steps) frag.append(CS.el('ol', {}, b.steps.map((x) => CS.el('li', { html: x }))));
      else if (b.table) {
        const [head, ...rows] = b.table;
        frag.append(CS.el('div', { class: 'table-wrap' }, CS.el('table', { class: 't' },
          CS.el('thead', {}, CS.el('tr', {}, head.map((c) => CS.el('th', { html: c })))),
          CS.el('tbody', {}, rows.map((r) => CS.el('tr', {}, r.map((c) => CS.el('td', { html: c }))))))));
      } else if (b.svg) frag.append(CS.el('figure', { class: 'figure', html: b.svg + (b.caption ? `<figcaption>${b.caption}</figcaption>` : '') }));
      else {
        const kind = Object.keys(CALLOUT).find((k) => b[k]);
        if (kind) frag.append(CS.el('div', { class: `callout ${kind}`, html: `<span class="lbl">${CALLOUT[kind]}</span>${b[kind]}` }));
      }
    }
    return frag;
  };
})();

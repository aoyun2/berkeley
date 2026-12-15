/* Exercise page runner. Reads its exercises from #exercise-config.
   Python runs in Pyodide, SQL in sql.js; Gleam answers are checked by hand. */
(function () {
  const CONFIG = JSON.parse(document.getElementById('exercise-config').textContent);
  const EX = CONFIG.exercises;
  const KEYS = Object.keys(EX);
  const PY_KEYS = KEYS.filter(k => EX[k].lang === 'python');
  const SQL_KEYS = KEYS.filter(k => EX[k].lang === 'sql');
  const R_KEYS = KEYS.filter(k => EX[k].lang === 'r');
  const LIVE_KEYS = [...PY_KEYS, ...SQL_KEYS, ...R_KEYS];
  const GRADED_KEYS = LIVE_KEYS.filter(k => EX[k].lang !== 'r' || EX[k].graded);
  const SEGMENTS = {};
  KEYS.forEach(k => { SEGMENTS[k] = BlankEditor.parseSegments(EX[k].template); });

  const editors = {};
  const passed = {};
  let pyodide = null;
  let SQL = null;
  let webR = null;
  let rEnvs = {};
  let busy = false;

  function escapeHtml(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }
  function store(k, v) { try { localStorage.setItem(CONFIG.storagePrefix + k, v); } catch (e) {} }
  function load(k) { try { return localStorage.getItem(CONFIG.storagePrefix + k); } catch (e) { return null; } }
  function forget(k) { try { localStorage.removeItem(CONFIG.storagePrefix + k); } catch (e) {} }

  const R_FREEFORM = {};
  KEYS.forEach(k => {
    const ex = EX[k];
    R_FREEFORM[k] = ex.lang === 'r' && (!!ex.freeform || ex.template === '{{1}}');
  });

  function isFreeform(k) { return !!R_FREEFORM[k]; }
  function emptyText(k) {
    if (isFreeform(k)) return EX[k].initial != null ? EX[k].initial : '';
    return BlankEditor.compose(SEGMENTS[k], null, 'empty');
  }
  function solutionText(k) {
    if (isFreeform(k)) return EX[k].solution != null ? EX[k].solution : ((EX[k].parts && EX[k].parts[0]) || '');
    return BlankEditor.compose(SEGMENTS[k], EX[k].parts, 'solution');
  }
  function codeOf(k) { return editors[k] ? editors[k].getValue() : document.getElementById('code-' + k).value; }
  function ready(k) {
    if (isFreeform(k)) return codeOf(k).trim().length > 0;
    return BlankEditor.blanksReady(codeOf(k), SEGMENTS[k]);
  }

  function setCode(k, text) {
    if (editors[k]) {
      if (isFreeform(k)) {
        editors[k].setValue(text);
        editors[k].refresh();
      } else {
        BlankEditor.show(editors[k], SEGMENTS[k], text);
      }
    } else {
      document.getElementById('code-' + k).value = text;
    }
  }

  function setStatus(k, cls, text) {
    const st = document.getElementById('status-' + k);
    if (!st) return;
    st.className = 'exercise-status' + (cls ? ' ' + cls : '');
    st.textContent = text;
  }

  function showOutput(k, htmlText) {
    const out = document.getElementById('output-' + k);
    if (!out) return;
    out.hidden = !htmlText;
    out.innerHTML = htmlText || '';
  }

  function invalidate(k) {
    if (passed[k]) { passed[k] = false; updateScore(); }
    setStatus(k, '', '');
    showOutput(k, '');
  }

  function updateScore() {
    const n = GRADED_KEYS.filter(k => passed[k]).length;
    document.getElementById('score').textContent = n + ' / ' + GRADED_KEYS.length + ' passed';
  }

  function updateButtons() {
    const up = { python: !!pyodide && !busy, sql: !!SQL && !busy, r: !!webR && !busy };
    LIVE_KEYS.forEach(k => {
      const btn = document.querySelector('.btn-run[data-target="' + k + '"]');
      if (!btn) return;
      const filled = ready(k);
      btn.disabled = !(up[EX[k].lang] && filled);
      btn.title = filled ? '' : 'Every blank needs code first';
    });
    const enginesUp = (!PY_KEYS.length || pyodide) && (!SQL_KEYS.length || SQL) && (!R_KEYS.length || webR);
    document.getElementById('btn-run-all').disabled = !(enginesUp && !busy && LIVE_KEYS.some(ready));
    const restartBtn = document.getElementById('btn-restart-r');
    if (restartBtn) restartBtn.disabled = !webR || busy;
    const st = document.getElementById('engine-status');
    if (enginesUp) st.textContent = R_KEYS.length && !PY_KEYS.length && !SQL_KEYS.length ? 'R ready' : '';
  }

  function modeFor(lang) {
    if (lang === 'python') return 'python';
    if (lang === 'sql') return 'text/x-sql';
    if (lang === 'r') return 'r';
    return 'gleam';
  }

  function registerGleam() {
    if (!window.CodeMirror || CodeMirror.modes.gleam) return;
    const keywords = new Set(['pub', 'fn', 'let', 'case', 'if', 'type', 'import', 'as', 'use', 'assert', 'todo', 'panic', 'const', 'opaque']);
    const atoms = new Set(['True', 'False', 'Ok', 'Error', 'Nil']);
    CodeMirror.defineMode('gleam', function () {
      return {
        startState: () => ({ inString: false, indent: 0, hang: false }),
        indent: function (state, textAfter) {
          let n = state.indent;
          const closers = /^\s*([}\])]+)/.exec(textAfter);
          if (closers) n = Math.max(0, n - closers[1].length);
          else if (state.hang) n += 1;
          return n * 2;
        },
        token: function (stream, state) {
          if (state.inString) {
            while (!stream.eol()) {
              const ch = stream.next();
              if (ch === '\\') { stream.next(); continue; }
              if (ch === '"') { state.inString = false; break; }
            }
            return 'string';
          }
          if (stream.sol()) state.hang = false;
          if (stream.eatSpace()) return null;
          if (stream.match('//')) { stream.skipToEnd(); return 'comment'; }
          if (stream.eat('"')) { state.inString = true; return 'string'; }
          if (stream.match(/^[0-9]+/)) return 'number';
          if (stream.match(/^(?:\|>|->|<-|\.\.|<>|==|!=|<=|>=|&&|\|\||[+\-*/%<>=])/)) {
            if (stream.current() === '->' && stream.match(/^[\t ]*(?:\/\/.*)?$/, false)) state.hang = true;
            return 'operator';
          }
          if (stream.match(/^[A-Z][A-Za-z0-9_]*/)) return atoms.has(stream.current()) ? 'atom' : 'variable-2';
          if (stream.match(/^[a-z_][a-zA-Z0-9_]*/)) return keywords.has(stream.current()) ? 'keyword' : 'variable';
          const ch = stream.next();
          if (ch === '{' || ch === '(' || ch === '[') state.indent++;
          else if (ch === '}' || ch === ')' || ch === ']') state.indent = Math.max(0, state.indent - 1);
          return null;
        }
      };
    });
    if (window.hljs && !hljs.getLanguage('gleam')) {
      hljs.registerLanguage('gleam', () => ({
        name: 'Gleam',
        keywords: {
          keyword: 'pub fn let case if type import as use assert todo panic const opaque',
          literal: 'True False Ok Error Nil',
          type: (CONFIG.gleamTypes || []).join(' ')
        },
        contains: [hljs.C_LINE_COMMENT_MODE, hljs.QUOTE_STRING_MODE, hljs.NUMBER_MODE]
      }));
    }
  }

  function makeEditors() {
    KEYS.forEach(k => {
      const el = document.getElementById('code-' + k);
      if (!el) return;
      const saved = load(k);
      const lang = EX[k].lang;
      if (isFreeform(k)) {
        const initial = saved != null ? saved : emptyText(k);
        el.value = initial;
        if (!window.CodeMirror) {
          el.addEventListener('input', () => { invalidate(k); store(k, el.value); updateButtons(); });
          return;
        }
        const cm = CodeMirror.fromTextArea(el, {
          mode: modeFor(lang),
          lineNumbers: true,
          viewportMargin: Infinity,
          indentUnit: 2,
          tabSize: 2,
          smartIndent: true,
          electricChars: false,
          lineWrapping: true,
          matchBrackets: true,
          autoCloseBrackets: true,
          extraKeys: {
            Tab: c => c.somethingSelected() ? c.execCommand('indentMore') : c.replaceSelection('  ', 'end'),
            'Shift-Tab': c => c.execCommand('indentLess'),
            Enter: 'newlineAndIndent',
            'Ctrl-Enter': () => run(k),
            'Cmd-Enter': () => run(k)
          }
        });
        if (window.BlankEditor && BlankEditor.ensureOverlay) BlankEditor.ensureOverlay();
        if (lang === 'r' && CodeMirror.modes && CodeMirror.modes['r-course']) cm.setOption('mode', 'r-course');
        editors[k] = cm;
        cm.on('change', (c, change) => {
          if (change.origin === 'setValue') return;
          invalidate(k);
          store(k, c.getValue());
          updateButtons();
        });
        return;
      }
      const initial = saved != null && BlankEditor.locateHoles(saved, SEGMENTS[k]) ? saved : emptyText(k);
      el.value = initial;
      if (!window.CodeMirror) {
        el.addEventListener('input', () => { invalidate(k); store(k, el.value); updateButtons(); });
        return;
      }
      const unit = lang === 'python' || lang === 'r' ? 4 : 2;
      const cm = CodeMirror.fromTextArea(el, {
        mode: modeFor(lang),
        lineNumbers: true,
        viewportMargin: Infinity,
        indentUnit: unit,
        tabSize: unit,
        smartIndent: true,
        electricChars: false,
        lineWrapping: false,
        extraKeys: {
          Tab: c => c.execCommand('indentMore'),
          'Shift-Tab': c => c.execCommand('indentLess'),
          Enter: 'newlineAndIndent',
          'Ctrl-Enter': () => run(k),
          'Cmd-Enter': () => run(k)
        }
      });
      editors[k] = cm;
      BlankEditor.bind(cm, () => SEGMENTS[k]);
      BlankEditor.show(cm, SEGMENTS[k], initial);
      cm.on('change', (c, change) => {
        if (change.origin === 'setValue') return;
        invalidate(k);
        store(k, c.getValue());
        updateButtons();
      });
    });
  }

  async function runPython(k) {
    busy = true;
    updateButtons();
    setStatus(k, '', 'running\u2026');
    try {
      pyodide.globals.set('_code', codeOf(k));
      pyodide.globals.set('_extra', EX[k].extra || '');
      const proxy = await pyodide.runPythonAsync('grade(_code, _extra)');
      const res = proxy.toJs({ dict_converter: Object.fromEntries });
      proxy.destroy();
      const printed = res.stdout ? '\n\nPrinted:\n' + escapeHtml(res.stdout) : '';
      passed[k] = res.status === 'pass';
      if (passed[k]) {
        setStatus(k, 'pass', 'passed');
        showOutput(k, '<span class="pass-text">' + escapeHtml(res.detail) + '</span>' + printed);
      } else {
        setStatus(k, 'fail', res.status === 'error' ? 'error' : 'failed');
        showOutput(k, '<span class="fail-text">' + escapeHtml(res.detail) + '</span>' + printed);
      }
    } catch (e) {
      passed[k] = false;
      setStatus(k, 'fail', 'error');
      showOutput(k, '<span class="fail-text">' + escapeHtml(e.message || String(e)) + '</span>');
    } finally {
      busy = false;
      updateScore();
      updateButtons();
    }
  }

  function table(cols, rows) {
    if (!rows.length) return '<p class="sub">(no rows)</p>';
    let h = '<div class="tablewrap"><table><thead><tr>';
    cols.forEach(c => { h += '<th>' + escapeHtml(c) + '</th>'; });
    h += '</tr></thead><tbody>';
    rows.forEach(r => {
      h += '<tr>';
      r.forEach(v => { h += '<td>' + escapeHtml(v === null ? 'NULL' : String(v)) + '</td>'; });
      h += '</tr>';
    });
    return h + '</tbody></table></div>';
  }

  function rowKey(r) { return JSON.stringify(r.map(v => v === null ? null : String(v))); }
  function sameBag(a, b) {
    if (a.length !== b.length) return false;
    const x = a.map(rowKey).sort();
    const y = b.map(rowKey).sort();
    return x.every((v, i) => v === y[i]);
  }
  function rowsMatch(ex, got) {
    if (ex.order === 'any') return sameBag(got, ex.rows);
    if (ex.order === 'exact') return got.length === ex.rows.length && got.every((r, i) => rowKey(r) === rowKey(ex.rows[i]));
    let i = 0;
    for (const group of ex.rows) {
      if (!sameBag(got.slice(i, i + group.length), group)) return false;
      i += group.length;
    }
    return i === got.length;
  }
  function expectedRows(ex) { return ex.order === 'groups' ? ex.rows.flat() : ex.rows; }

  function runSql(k) {
    const ex = EX[k];
    let db = null;
    try {
      db = new SQL.Database();
      db.run(ex.setup);
      db.run(codeOf(k));
      const res = db.exec('SELECT * FROM ' + ex.result);
      const cols = res.length ? res[0].columns : [];
      const rows = res.length ? res[0].values : [];
      const colsOk = !ex.columns || JSON.stringify(cols.map(c => c.toLowerCase())) === JSON.stringify(ex.columns);
      passed[k] = colsOk && rowsMatch(ex, rows);
      const shown = table(cols, rows);
      if (passed[k]) {
        setStatus(k, 'pass', 'passed');
        showOutput(k, '<span class="pass-text">The table matches.</span>' + shown);
      } else {
        setStatus(k, 'fail', 'failed');
        const why = !colsOk ? 'The columns should be ' + ex.columns.join(', ') + '.'
          : 'The rows should be' + (ex.order === 'exact' ? ', in this order:' : ex.order === 'groups' ? ', in this order (rows that tie may come in any order):' : ':');
        const want = table(ex.columns || cols, expectedRows(ex));
        showOutput(k, '<span class="fail-text">' + escapeHtml(why) + '</span>' + want + '<p class="sub">Your table:</p>' + shown);
      }
    } catch (e) {
      passed[k] = false;
      setStatus(k, 'fail', 'error');
      showOutput(k, '<span class="fail-text">' + escapeHtml(e.message || String(e)) + '</span>');
    } finally {
      if (db) db.close();
      updateScore();
      updateButtons();
    }
  }

  function normalizeOutput(text) {
    return String(text).replace(/\r/g, '').split('\n').map(l => l.replace(/\s+$/, ''))
      .filter(l => l !== '').join('\n').replace(/×/g, 'x');
  }

  async function rEnv(name) {
    if (rEnvs[name]) return rEnvs[name];
    const env = name === 'global' ? await webR.objs.globalEnv : await new webR.REnvironment({});
    for (const code of (CONFIG.rSetup || {})[name] || []) {
      await webR.evalRVoid(code.replace(/library\(tidyverse\)/g, 'library(dplyr); library(ggplot2); library(tidyr)'), { env });
    }
    rEnvs[name] = env;
    return env;
  }

  async function runR(k) {
    busy = true;
    updateButtons();
    setStatus(k, '', 'running…');
    const out = document.getElementById('output-' + k);
    const shelter = await new webR.Shelter();
    try {
      const env = await rEnv(EX[k].envir || 'global');
      const res = await shelter.captureR(codeOf(k), {
        env, withAutoprint: true, captureStreams: true, captureConditions: false,
        captureGraphics: { width: 600, height: 400 }
      });
      const printed = res.output.filter(o => o.type === 'stdout' || o.type === 'stderr').map(o => o.data).join('\n');
      out.hidden = false;
      out.innerHTML = '';
      if (printed || !res.images.length) {
        const pre = document.createElement('pre');
        pre.className = 'plain';
        pre.textContent = printed || '(nothing printed)';
        out.appendChild(pre);
      }
      res.images.forEach(img => {
        const c = document.createElement('canvas');
        c.width = img.width;
        c.height = img.height;
        c.className = 'r-plot';
        c.getContext('2d').drawImage(img, 0, 0);
        out.appendChild(c);
      });
      if (EX[k].graded) {
        passed[k] = normalizeOutput(printed) === normalizeOutput(EX[k].expected);
        setStatus(k, passed[k] ? 'pass' : 'fail', passed[k] ? 'matches the expected output' : 'differs from the expected output');
      } else {
        setStatus(k, '', 'ran');
      }
    } catch (e) {
      passed[k] = false;
      setStatus(k, 'fail', 'error');
      showOutput(k, '<span class="fail-text">' + escapeHtml(e.message || String(e)) + '</span>');
    } finally {
      await shelter.purge();
      busy = false;
      updateScore();
      updateButtons();
    }
  }

  async function run(k) {
    if (busy || !ready(k)) return;
    if (EX[k].lang === 'python' && pyodide) await runPython(k);
    else if (EX[k].lang === 'sql' && SQL) runSql(k);
    else if (EX[k].lang === 'r' && webR) await runR(k);
  }


  async function runAll() {
    for (const k of LIVE_KEYS) if (ready(k)) await run(k);
  }

  async function startR() {
    const st = document.getElementById('engine-status');
    webR = null;
    rEnvs = {};
    st.textContent = 'loading R…';
    updateButtons();
    try {
      const { WebR } = await import('https://webr.r-wasm.org/v0.4.2/webr.mjs');
      const w = new WebR();
      await w.init();
      st.textContent = 'installing R packages…';
      await w.installPackages(['dplyr', 'ggplot2', 'broom', 'patchwork', 'tidyr'], { quiet: true });
      await w.evalRVoid('suppressPackageStartupMessages({library(dplyr); library(ggplot2); library(broom); library(patchwork); library(tidyr)}); options(width = 80)');
      webR = w;
    } catch (e) {
      st.textContent = 'R failed to load';
      console.error(e);
    }
    updateButtons();
  }

  async function startEngines() {
    if (R_KEYS.length) await startR();
    if (!PY_KEYS.length && !SQL_KEYS.length) return;
    const py = (async () => {
      if (!PY_KEYS.length) return;

      try {
        pyodide = await loadPyodide();
        await pyodide.runPythonAsync(CONFIG.harness);
      } catch (e) {
        pyodide = null;
        document.getElementById('engine-status').textContent = 'Python failed to load';
        console.error(e);
      }
      updateButtons();
    })();
    const sql = (async () => {
      if (!SQL_KEYS.length) return;
      try {
        SQL = await initSqlJs({ locateFile: f => 'https://cdnjs.cloudflare.com/ajax/libs/sql.js/1.12.0/' + f });
      } catch (e) {
        SQL = null;
        document.getElementById('engine-status').textContent = 'SQLite failed to load';
        console.error(e);
      }
      updateButtons();
    })();
    await Promise.all([py, sql]);
  }

  document.addEventListener('toggle', event => {
    const det = event.target;
    if (!det || !det.open || !det.querySelectorAll) return;
    requestAnimationFrame(() => {
      det.querySelectorAll('.CodeMirror').forEach(wrap => {
        if (wrap.CodeMirror) wrap.CodeMirror.refresh();
      });
    });
  }, true);

  document.addEventListener('click', event => {
    const toggleBtn = event.target.closest && event.target.closest('button.btn-toggle-answers');
    if (toggleBtn) {
      const scope = toggleBtn.closest('section.extra') || document;
      const answers = Array.from(scope.querySelectorAll('details.answer'));
      const open = answers.some(d => !d.open);
      answers.forEach(d => { d.open = open; });
      toggleBtn.textContent = open ? 'Collapse all solutions' : 'Expand all solutions';
      return;
    }
    const collapseBtn = event.target.closest && event.target.closest('button.collapse-section');
    if (collapseBtn) {
      const targetId = collapseBtn.getAttribute('aria-controls');
      const section = (targetId && document.getElementById(targetId)) || collapseBtn.closest('details.group, details');
      if (section) {
        const summary = section.querySelector(':scope > summary');
        section.open = false;
        if (summary) {
          summary.focus({ preventScroll: true });
          summary.scrollIntoView({ block: 'start' });
        }
      }
      return;
    }
    const b = event.target.closest && event.target.closest('button[data-target]');
    if (!b) return;
    const k = b.dataset.target;
    if (b.classList.contains('btn-run')) run(k);
    else if (b.classList.contains('btn-reset')) {
      forget(k);
      setCode(k, emptyText(k));
      invalidate(k);
      updateButtons();
    } else if (b.classList.contains('btn-load')) {
      setCode(k, solutionText(k));
      store(k, codeOf(k));
      invalidate(k);
      updateButtons();
    }
  });

  const restartRBtn = document.getElementById('btn-restart-r');
  if (restartRBtn) {
    restartRBtn.addEventListener('click', async () => {
      if (busy) return;
      if (webR) { try { webR.close(); } catch (e) {} }
      KEYS.forEach(k => invalidate(k));
      await startR();
    });
  }
  document.getElementById('btn-run-all').addEventListener('click', runAll);
  document.getElementById('btn-reset-all').addEventListener('click', () => {
    if (!confirm('Clear every answer on this page?')) return;
    KEYS.forEach(k => { forget(k); setCode(k, emptyText(k)); invalidate(k); });
    updateButtons();
  });

  registerGleam();
  makeEditors();
  if (window.hljs) hljs.highlightAll();
  function renderMath() {
    if (!window.renderMathInElement) return;
    renderMathInElement(document.body, {
      delimiters: [{ left: '\\[', right: '\\]', display: true }, { left: '\\(', right: '\\)', display: false },
                   { left: '$$', right: '$$', display: true }],
      throwOnError: false
    });
  }
  if (document.readyState === 'complete') renderMath();
  else window.addEventListener('load', renderMath);

  updateScore();
  updateButtons();
  startEngines();
})();

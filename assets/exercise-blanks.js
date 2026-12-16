/* One code task is one editor. Fixed lines are locked. Empty regions are the blanks. */
(function (root) {
  function parseSegments(template) {
    const raw = [];
    const re = /\{\{(\d+)\}\}/g;
    let last = 0;
    let m;
    while ((m = re.exec(template))) {
      raw.push({ type: 'fixed', text: template.slice(last, m.index) });
      raw.push({ type: 'hole', ids: [Number(m[1])], seps: [] });
      last = m.index + m[0].length;
    }
    raw.push({ type: 'fixed', text: template.slice(last) });

    const merged = [];
    for (let i = 0; i < raw.length; i++) {
      const seg = raw[i];
      if (seg.type === 'fixed') {
        merged.push(seg);
        continue;
      }
      const ids = seg.ids.slice();
      const seps = [];
      while (
        i + 2 < raw.length &&
        raw[i + 1].type === 'fixed' &&
        /^\s*$/.test(raw[i + 1].text) &&
        raw[i + 2].type === 'hole'
      ) {
        seps.push(raw[i + 1].text);
        ids.push(...raw[i + 2].ids);
        i += 2;
      }
      merged.push({ type: 'hole', ids, seps, lead: '', tail: '' });
    }

    for (let i = 0; i < merged.length; i++) {
      const seg = merged[i];
      if (seg.type !== 'hole') continue;
      const prev = merged[i - 1];
      const next = merged[i + 1];
      const prevHasText = !!(prev && prev.type === 'fixed' && prev.text.length > 0 && !/(?:^|\n)[ \t]*$/.test(prev.text));
      const nextHasText = !!(next && next.type === 'fixed' && next.text.length > 0 && !next.text.startsWith('\n'));
      seg.inline = prevHasText || nextHasText;
      if (seg.inline) continue;
      if (prev && prev.type === 'fixed') {
        const lead = prev.text.match(/[ \t]+$/);
        if (lead) {
          seg.lead = lead[0];
          prev.text = prev.text.slice(0, -lead[0].length);
        }
      }
      if (next && next.type === 'fixed') {
        const gap = next.text.match(/^(\n+)/);
        if (gap) {
          seg.tail = gap[1];
          next.text = next.text.slice(gap[1].length);
        }
      }
    }
    const end = merged[merged.length - 1];
    if (end && end.type === 'fixed') end.text = end.text.replace(/\n$/, '');
    return merged.filter(seg => seg.type === 'hole' || seg.text);
  }

  function holeSolution(seg, parts) {
    let s = seg.lead || '';
    seg.ids.forEach((id, i) => {
      if (i) s += seg.seps[i - 1];
      s += String(parts[id - 1]).replace(/\s+$/, '');
    });
    s += seg.tail || '';
    return s;
  }

  function compose(segs, parts, mode) {
    let text = '';
    segs.forEach((seg, i) => {
      if (seg.type === 'fixed') {
        text += seg.text;
        return;
      }
      if (mode === 'solution') {
        text += holeSolution(seg, parts || []);
        return;
      }
      if (seg.inline) return;
      const last = i === segs.length - 1;
      if (!last || (seg.tail && seg.tail.indexOf('\n') !== -1)) text += '\n';
    });
    return text;
  }

  function locateHoles(text, segs) {
    function walk(segIndex, pos, holes) {
      if (segIndex >= segs.length) return pos === text.length ? holes : null;
      const seg = segs[segIndex];
      if (seg.type === 'fixed') {
        if (!seg.text) return walk(segIndex + 1, pos, holes);
        if (text.slice(pos, pos + seg.text.length) !== seg.text) return null;
        return walk(segIndex + 1, pos + seg.text.length, holes);
      }
      let nextI = segIndex + 1;
      while (nextI < segs.length && !(segs[nextI].type === 'fixed' && segs[nextI].text)) nextI++;
      if (nextI >= segs.length) {
        return walk(segs.length, text.length, holes.concat([{ start: pos, end: text.length }]));
      }
      const needle = segs[nextI].text;
      let idx = text.indexOf(needle, pos);
      while (idx >= 0) {
        const rest = walk(nextI, idx, holes.concat([{ start: pos, end: idx }]));
        if (rest) return rest;
        idx = text.indexOf(needle, idx + 1);
      }
      return null;
    }
    return walk(0, 0, []);
  }

  function boundaryIsCaret(idx, h, text) {
    if (!text || idx !== h.end || h.end === h.start) return false;
    if (idx >= text.length) return true;
    return text[idx - 1] !== '\n';
  }

  function caretInHole(idx, holes, text) {
    return holes.find(h => {
      if (h.start === h.end) return idx === h.start;
      if (idx >= h.start && idx < h.end) return true;
      return boundaryIsCaret(idx, h, text);
    }) || null;
  }

  function rangeInOneHole(a, b, holes, text) {
    const lo = Math.min(a, b);
    const hi = Math.max(a, b);
    return holes.find(h => {
      if (h.start === h.end) return lo === h.start && hi === h.start;
      if (lo === hi) return !!caretInHole(lo, [h], text);
      if (!(lo >= h.start && lo < h.end)) return false;
      return hi < h.end || hi === h.end;
    }) || null;
  }

  function placeIndex(idx, fromIdx, holes, text) {
    if (caretInHole(idx, holes, text)) return idx;
    const atEnd = holes.find(h => h.end === idx && h.end > h.start);
    if (atEnd) return atEnd.end - 1;
    const forward = idx >= fromIdx;
    let candidate = null;
    for (const h of holes) {
      const endEdge = h.start === h.end ? h.start : (boundaryIsCaret(h.end, h, text) ? h.end : h.end - 1);
      const edge = forward ? h.start : endEdge;
      const ok = forward ? edge >= idx : edge <= idx;
      if (!ok) continue;
      if (candidate === null || (forward ? edge < candidate : edge > candidate)) candidate = edge;
    }
    if (candidate !== null) return candidate;
    let best = holes[0].start;
    let bestDist = Infinity;
    for (const h of holes) {
      const endEdge = h.start === h.end ? h.start : (boundaryIsCaret(h.end, h, text) ? h.end : h.end - 1);
      const edges = h.start === h.end ? [h.start] : [h.start, endEdge];
      for (const edge of edges) {
        const d = Math.abs(idx - edge);
        if (d < bestDist) {
          bestDist = d;
          best = edge;
        }
      }
    }
    return best;
  }

  const PAD_LEVELS = [2, 4, 6, 8, 10, 12, 16, 20, 24];

  function clearPads(cm, line) {
    for (const n of PAD_LEVELS) cm.removeLineClass(line, 'background', 'cm-pad-' + n);
  }

  function lineInsideHole(cm, lineNo, holes) {
    const start = cm.indexFromPos({ line: lineNo, ch: 0 });
    const end = start + cm.getLine(lineNo).length;
    return holes.some(h => start >= h.start && end <= h.end);
  }

  function seedBlankLines(cm, segs) {
    if (!smartIndentMode(cm)) return locateHoles(cm.getValue(), segs) || cm._holes || [];
    let holes = locateHoles(cm.getValue(), segs) || cm._holes || [];
    const edits = [];
    for (let n = 0; n <= cm.lastLine(); n++) {
      const line = cm.getLine(n);
      if (line.trim() !== '') continue;
      if (!lineInsideHole(cm, n, holes)) continue;
      const want = indentCols(cm, n, '');
      if (want > 0 && line.length < want) edits.push([n, ' '.repeat(want), line.length]);
    }
    if (!edits.length) return holes;
    cm._snapping = true;
    cm.operation(() => {
      for (let i = edits.length - 1; i >= 0; i--) {
        const [n, spaces, len] = edits[i];
        cm.replaceRange(spaces, { line: n, ch: 0 }, { line: n, ch: len }, '+indent');
      }
    });
    cm._snapping = false;
    holes = locateHoles(cm.getValue(), segs) || holes;
    cm._holes = holes;
    return holes;
  }

  function restIndex(cm, holes) {
    const cur = cm.getCursor();
    const line = cm.getLine(cur.line);
    if (!line || line.trim() !== '' || cur.ch >= line.length) return null;
    if (!lineInsideHole(cm, cur.line, holes)) return null;
    const at = cm.indexFromPos({ line: cur.line, ch: line.length });
    return caretInHole(at, holes, cm.getValue()) ? at : null;
  }

  function syncCue(cm, holes, segs) {
    const activeSegs = segs || cm._segs || [];
    const holeSegs = activeSegs.filter(s => s.type === 'hole');
    if (cm._inlineMarks) {
      cm._inlineMarks.forEach(m => m.clear());
    }
    cm._inlineMarks = [];
    const text = cm.getValue();
    cm.eachLine((line, i) => {
      cm.removeLineClass(line, 'background', 'cm-answer');
      cm.removeLineClass(line, 'background', 'cm-answer-empty');
      cm.removeLineClass(line, 'background', 'cm-blank-bad');
      clearPads(cm, line);
    });
    (holes || []).forEach((h, hi) => {
      const seg = holeSegs[hi];
      if (seg && seg.inline) {
        if (h.start === h.end) {
          const span = document.createElement('span');
          span.className = 'cm-inline-empty';
          span.textContent = '\u00b7\u00b7\u00b7';
          span.setAttribute('aria-hidden', 'true');
          const at = h.start;
          span.addEventListener('mousedown', e => {
            e.preventDefault();
            e.stopPropagation();
            cm.focus();
            cm.setCursor(cm.posFromIndex(at));
          });
          cm._inlineMarks.push(cm.setBookmark(cm.posFromIndex(h.start), {
            widget: span,
            insertLeft: false,
            handleMouseEvents: true
          }));
        } else {
          cm._inlineMarks.push(cm.markText(cm.posFromIndex(h.start), cm.posFromIndex(h.end), {
            className: 'cm-answer-inline'
          }));
        }
        return;
      }
      const from = cm.posFromIndex(h.start).line;
      const endIdx = h.end > h.start ? h.end - 1 : h.start;
      const to = cm.posFromIndex(endIdx).line;
      const empty = !text.slice(h.start, h.end).trim();
      for (let n = from; n <= to; n++) {
        cm.addLineClass(n, 'background', 'cm-answer');
        const line = cm.getLine(n);
        if (empty && line.trim() === '') {
          cm.addLineClass(n, 'background', 'cm-answer-empty');
          if (PAD_LEVELS.indexOf(line.length) >= 0) cm.addLineClass(n, 'background', 'cm-pad-' + line.length);
        }
      }
    });
  }

  function paint(cm, holes, segs) {
    cm.getAllMarks().forEach(mark => mark.clear());
    cm._inlineMarks = [];
    cm._holes = holes || [];
    if (segs) cm._segs = segs;
    const text = cm.getValue();
    let cursor = 0;
    const lock = (a, b) => {
      if (b <= a) return;
      cm.markText(cm.posFromIndex(a), cm.posFromIndex(b), {
        readOnly: true,
        atomic: true,
        inclusiveLeft: false,
        inclusiveRight: false,
        className: 'cm-locked'
      });
    };
    for (const h of cm._holes) {
      lock(cursor, h.start);
      cursor = h.end;
    }
    lock(cursor, text.length);
    syncCue(cm, cm._holes, segs);
  }

  function show(cm, segs, text) {
    cm._segs = segs;
    cm._snapping = true;
    cm.setValue(text);
    let holes = locateHoles(text, segs) || [];
    cm._holes = holes;
    paint(cm, holes, segs);
    cm._snapping = false;
    holes = seedBlankLines(cm, segs);
    paint(cm, holes, segs);
    if (holes.length) {
      const start = cm.posFromIndex(holes[0].start);
      const line = cm.getLine(start.line);
      const holeSegs = (segs || []).filter(s => s.type === 'hole');
      const at = (!holeSegs[0] || !holeSegs[0].inline) && line.trim() === ''
        ? { line: start.line, ch: line.length }
        : cm.posFromIndex(holes[0].start);
      cm.setCursor(at);
    }
    cm.refresh();
  }

  function wantsIndent(prev) {
    return /[{:]\s*$/.test(prev) || /\|>\s*$/.test(prev);
  }

  function modeName(cm) {
    const current = cm.getOption('mode');
    return typeof current === 'string' ? current : (current && current.name) || '';
  }

  function smartIndentMode(cm) {
    const name = modeName(cm);
    return name === 'python' || name === 'python-course' || name === 'text/x-python' || name === 'gleam';
  }

  function electricLine(line) {
    return /^\s*(?:else:|elif\b|except\b|finally:|[}\]\)])/.test(line);
  }

  function indentCols(cm, lineNo, textAfter) {
    const mode = cm.getMode();
    if (!mode || !mode.indent) return 0;
    const tok = cm.getTokenAt({ line: lineNo, ch: 0 });
    if (!tok || !tok.state) return 0;
    let n = 0;
    try { n = mode.indent(tok.state, textAfter, textAfter); } catch (e) { return 0; }
    if (typeof n !== 'number' || n <= 0 || n > 80) return 0;
    return n;
  }

  function protectsNewline(text, hole, from, to) {
    if (!(hole.end > hole.start && text[hole.end - 1] === '\n')) return false;
    return from <= hole.end - 1 && to > hole.end - 1;
  }

  function ensureOverlay() {
    const CM = root.CodeMirror;
    if (!CM || CM.overlayModesReady) return;
    if (!CM.overlayMode) {
      CM.overlayMode = function (base, overlay) {
        return {
          startState: function () {
            return {
              base: CM.startState(base),
              overlay: CM.startState(overlay),
              basePos: 0,
              baseCur: null,
              overlayPos: 0,
              overlayCur: null,
              streamSeen: null
            };
          },
          copyState: function (state) {
            return {
              base: CM.copyState(base, state.base),
              overlay: CM.copyState(overlay, state.overlay),
              basePos: state.basePos,
              baseCur: null,
              overlayPos: state.overlayPos,
              overlayCur: null
            };
          },
          token: function (stream, state) {
            if (stream !== state.streamSeen || Math.min(state.basePos, state.overlayPos) < stream.start) {
              state.streamSeen = stream;
              state.basePos = state.overlayPos = stream.start;
            }
            if (stream.start === state.basePos) {
              state.baseCur = base.token(stream, state.base);
              state.basePos = stream.pos;
            }
            if (stream.start === state.overlayPos) {
              stream.pos = stream.start;
              state.overlayCur = overlay.token(stream, state.overlay);
              state.overlayPos = stream.pos;
            }
            stream.pos = Math.min(state.basePos, state.overlayPos);
            if (stream.eol()) state.basePos = state.overlayPos = 0;
            if (state.overlayCur == null) return state.baseCur;
            return state.overlayCur;
          },
          indent: base.indent && function (state, textAfter, line) {
            return base.indent(state.base, textAfter, line);
          },
          electricChars: base.electricChars,
          innerMode: function (state) { return { state: state.base, mode: base }; }
        };
      };
    }
    if (!CM.modes['course-calls']) {
      CM.defineMode('course-calls', function () {
        return {
          token: function (stream) {
            if (stream.match(/[A-Za-z.][\w.]*(?=\s*\()/)) return 'builtin';
            if (stream.match('|>') || stream.match('<-') || stream.match('->')) return 'operator';
            stream.next();
            return null;
          }
        };
      });
    }
    ['r', 'python'].forEach(name => {
      const id = name + '-course';
      if (CM.modes[id] || !CM.getMode) return;
      const probe = CM.getMode({ indentUnit: 2 }, name);
      if (!probe || probe.name === 'null' || probe.name === 'text/plain') return;
      CM.defineMode(id, function (config) {
        return CM.overlayMode(CM.getMode(config, name), CM.getMode(config, 'course-calls'));
      });
    });
    CM.overlayModesReady = true;
  }

  function useCourseMode(cm) {
    ensureOverlay();
    const CM = root.CodeMirror;
    if (!CM) return;
    const current = cm.getOption('mode');
    const name = typeof current === 'string' ? current : (current && current.name);
    const base = name === 'r' ? 'r' : (name === 'python' || name === 'text/x-python' ? 'python' : '');
    if (base && CM.modes[base + '-course']) cm.setOption('mode', base + '-course');
    cm.setOption('electricChars', false);
  }

  function bind(cm, getSegs) {
    cm._segs = getSegs();
    useCourseMode(cm);

    function holesNow() {
      const fresh = locateHoles(cm.getValue(), getSegs());
      if (fresh) cm._holes = fresh;
      return cm._holes || [];
    }

    function deletionStays(dir) {
      const holes = cm._holes || [];
      const text = cm.getValue();
      return cm.listSelections().every(range => {
        let from = cm.indexFromPos(range.anchor);
        let to = cm.indexFromPos(range.head);
        if (from === to) {
          if (dir < 0) from = Math.max(0, from - 1);
          else to = Math.min(text.length, to + 1);
        } else if (from > to) {
          const swap = from;
          from = to;
          to = swap;
        }
        const hole = holes.find(h => {
          if (h.start === h.end) return false;
          return from >= h.start && to <= h.end && from < h.end;
        });
        if (!hole) return false;
        if (protectsNewline(text, hole, from, to)) return false;
        return true;
      });
    }

    cm.addKeyMap({
      Backspace: function (cm) {
        if (!deletionStays(-1)) return;
        cm.execCommand('delCharBefore');
      },
      Delete: function (cm) {
        if (!deletionStays(1)) return;
        cm.execCommand('delCharAfter');
      }
    });

    cm.on('mousedown', (cm, event) => {
      if (event.button !== 0) return;
      const holes = cm._holes || [];
      if (!holes.length) return;
      const pos = cm.coordsChar({ left: event.clientX, top: event.clientY }, 'window');
      if (!pos) return;
      const idx = cm.indexFromPos(pos);
      const doc = cm.getValue();
      if (caretInHole(idx, holes, doc)) return;
      event.preventDefault();
      const spot = placeIndex(idx, idx, holes, doc);
      cm.focus();
      cm.setCursor(cm.posFromIndex(spot));
    });

    cm.on('beforeSelectionChange', (cm, sel) => {
      if (cm._snapping) return;
      const holes = holesNow();
      if (!holes.length) return;
      const origin = cm.indexFromPos(cm.getCursor());
      const doc = cm.getValue();
      const ranges = [];
      let moved = false;
      for (const range of sel.ranges) {
        const anchor = cm.indexFromPos(range.anchor);
        const head = cm.indexFromPos(range.head);
        if (rangeInOneHole(anchor, head, holes, doc)) {
          ranges.push(range);
          continue;
        }
        moved = true;
        const hole = caretInHole(anchor, holes, doc);
        let nextA;
        let nextH;
        if (hole && anchor !== head) {
          const lo = hole.start;
          const hi = hole.start === hole.end ? hole.start : hole.end;
          const maxEnd = (hole.start === hole.end || boundaryIsCaret(hole.end, hole, doc)) ? hole.end : hole.end - 1;
          nextA = Math.min(hi, Math.max(lo, anchor));
          nextH = Math.min(hi, Math.max(lo, head));
          if (nextA > maxEnd) nextA = maxEnd;
          if (nextH > maxEnd) nextH = maxEnd;
          if (!rangeInOneHole(nextA, nextH, holes, doc)) {
            const spot = placeIndex(head, origin, holes, doc);
            nextA = spot;
            nextH = spot;
          }
        } else {
          const spot = placeIndex(head, origin, holes, doc);
          nextA = spot;
          nextH = spot;
        }
        ranges.push({ anchor: cm.posFromIndex(nextA), head: cm.posFromIndex(nextH) });
      }
      if (!moved) return;
      cm._snapping = true;
      sel.update(ranges);
      cm._snapping = false;
    });

    cm.on('cursorActivity', (cm) => {
      if (cm._snapping) return;
      const holes = holesNow();
      if (!holes.length) return;
      const rest = restIndex(cm, holes);
      if (rest !== null && !cm.somethingSelected()) {
        cm._snapping = true;
        cm.setCursor(cm.posFromIndex(rest));
        cm._snapping = false;
        return;
      }
      const bad = cm.listSelections().some(range => {
        const a = cm.indexFromPos(range.anchor);
        const h = cm.indexFromPos(range.head);
        return !rangeInOneHole(a, h, holes, cm.getValue());
      });
      if (!bad) return;
      const idx = cm.indexFromPos(cm.getCursor());
      const spot = placeIndex(idx, idx, holes, cm.getValue());
      cm._snapping = true;
      cm.setSelection(cm.posFromIndex(spot), cm.posFromIndex(spot));
      cm._snapping = false;
    });

    cm.on('beforeChange', (cm, change) => {
      if (change.origin === 'setValue' || cm._snapping) return;
      const holes = holesNow();
      const text = cm.getValue();
      const from = cm.indexFromPos(change.from);
      const to = cm.indexFromPos(change.to);
      const hole = holes.find(h => {
        if (h.start === h.end) return from === h.start && to === h.start;
        if (from >= h.start && to <= h.end && from < h.end) return true;
        return from === h.end && to === h.end && boundaryIsCaret(h.end, h, text);
      });
      if (!hole) {
        change.cancel();
        return;
      }
      if (change.origin === '+delete' && change.from.line === change.to.line && smartIndentMode(cm)) {
        const line = cm.getLine(change.from.line);
        const want = line.trim() === '' ? indentCols(cm, change.from.line, '') : 0;
        if (want && change.from.ch < want) {
          change.cancel();
          return;
        }
      }
      if (hole.start !== hole.end && protectsNewline(text, hole, from, to)) {
        const nl = hole.end - 1;
        if (from >= nl) change.cancel();
        else change.update(change.from, cm.posFromIndex(nl), change.text);
      }
      if (cm._snapping || !smartIndentMode(cm)) return;
      if (change.origin !== '+input' && change.origin !== 'paste') return;
      if (!change.text || change.text.length !== 1 || change.from.line !== change.to.line) return;
      if (change.from.ch !== 0 || !/^\S/.test(change.text[0])) return;
      const rest = cm.getLine(change.from.line).slice(change.to.ch).replace(/^\s*/, '');
      const n = indentCols(cm, change.from.line, change.text[0] + rest);
      if (n > 0) change.update(change.from, change.to, [' '.repeat(n) + change.text[0]]);
    });

    cm.on('change', (cm, change) => {
      if (change.origin === 'setValue') return;
      if (!cm._snapping && (change.origin === '+input' || change.origin === 'paste') && change.text && change.text.length === 1 && change.from.line > 0) {
        const lineNo = change.from.line;
        const line = cm.getLine(lineNo);
        const prev = cm.getLine(lineNo - 1) || '';
        const start = cm.indexFromPos({ line: lineNo, ch: 0 });
        const holes = cm._holes || [];
        const inside = holes.some(h => (h.start === h.end && start === h.start) || (start >= h.start && start < h.end));
        if (inside && line && smartIndentMode(cm) && electricLine(line)) {
          cm._snapping = true;
          cm.operation(() => { cm.indentLine(lineNo, 'smart', true); });
          cm._snapping = false;
        } else if (inside && line && /^\S/.test(line) && wantsIndent(prev)) {
          const pad = ' '.repeat(cm.getOption('indentUnit') || 2);
          const before = cm.getCursor();
          cm._snapping = true;
          cm.operation(() => {
            cm.replaceRange(pad, { line: lineNo, ch: 0 }, { line: lineNo, ch: 0 }, '+indent');
            const after = cm.getCursor();
            if (before.line === lineNo && after.line === lineNo && after.ch === before.ch) {
              cm.setCursor({ line: lineNo, ch: before.ch + pad.length });
            }
          });
          cm._snapping = false;
        }
      }
      if (cm._snapping) return;
      const segsNow = getSegs();
      cm._segs = segsNow;
      if (smartIndentMode(cm) && change.origin !== '+indent') seedBlankLines(cm, segsNow);
      const fresh = locateHoles(cm.getValue(), segsNow);
      if (fresh) {
        cm._holes = fresh;
        syncCue(cm, fresh, segsNow);
      }
    });
  }

  function blanksReady(text, segs) {
    const holes = locateHoles(text, segs) || [];
    return holes.length > 0 && holes.every(h => text.slice(h.start, h.end).trim().length > 0);
  }

  root.BlankEditor = {
    parseSegments: parseSegments,
    locateHoles: locateHoles,
    holeSolution: holeSolution,
    compose: compose,
    paint: paint,
    show: show,
    bind: bind,
    blanksReady: blanksReady,
    caretInHole: caretInHole,
    placeIndex: placeIndex,
    ensureOverlay: ensureOverlay
  };
})(typeof window !== 'undefined' ? window : globalThis);

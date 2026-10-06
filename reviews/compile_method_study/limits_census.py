#!/usr/bin/env python3
"""THE LIMITS CENSUS — Part B, sitting 6 of the compile-method study (2026-10-04): WHAT THE METHOD CANNOT DO — listed, not hidden.

A listing, read-only, no runner run. Eight lists:
  A. THE CELLS THE METHOD COULD NOT DERIVE — the hypothesis cells (class H: a reading of ours with no teacher, kept and labeled, never counted as
     compiled), the cells whose verdict is OPEN (the tradition's own undecided question carried as the cell's answer), the runners with no cell on
     the verse alone, and the plan's phrase "Leviticus 26's seventy" checked against the record.
  B. THE DISPUTES LEFT AS DATA — the disputed Mishnah units graded with the DATA class (sitting 3's reading), and the ledgers' rows graded DISPUTE.
  C. THE LAYERS SET ASIDE — the ledgers' rows graded CONTEXT, OUTSIDE, EXCLUDED, NOT-BEARING, QUOTE or ROUTED, by shelf; the scribal layer the
     tractate Niddah itself labels.
  D. THE UNREAD — the Mishnah's units never read and tractates barely touched; the rows every ledger enumerated and declared outside its scope;
     the lean pass's chapters without a Talmud docket.
  E. THE REGISTRY'S OPEN EDGES — OWED, hypothesis, FALSE (a token match that is no link), and the unclassed.
  F. THE CHECKLIST'S OPEN BOXES — COMPILE_DEBT.md's unchecked lines, checked against the spans compiled since.
  G. THE ENGINE'S OPEN OBLIGATIONS — the effect vocabulary's debits (what the tape leaves owed).
  H. THE DEBTS THE STUDY ITSELF OPENED — listed in the report from sittings 1-5.
"""
import os, re, sys, glob, json, ast, yaml
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, HERE)
import moves_census as MC, circularity_census as CC, answer_sheet_census as AS
DATE = '2026-10-04'; OUT_TABLES = os.path.join(HERE, 'LIMITS_TABLES_%s.md' % DATE)
PRINTS = os.path.join(HERE, 'prints', 'runners_2026-10-03'); REG = os.path.join(ROOT, 'World', 'step9', 'dependency_dispositions.yaml')
DEBT = os.path.join(ROOT, 'World', 'step9', 'COMPILE_DEBT.md'); FX = os.path.join(ROOT, 'World', 'step9', 'effect_vocabulary.yaml')
SPINE = CC.SHELF2 - {'Jerusalem Talmud', 'Talmud folio', 'Mishnah', 'Tosefta', 'Mishnah (bare tractate c:m)', 'Talmud folio (the tractate implied)'}
def shelf_of(key):
    for t, k in CC.passages(key.replace('M ', 'Mishnah ', 1) if key.startswith('M ') else (key.replace('T ', 'Tosefta ', 1) if key.startswith('T ') else key)):
        if t.startswith('Talmud'): return 'the Talmud'
        if t.startswith('Mishnah'): return 'the Mishnah'
        if t == 'Tosefta': return 'the Tosefta'
        if t in SPINE: return 'the spines (Sifra, Sifrei, Mekhilta, Onkelos, the midrash collections)'
    return 'other'
def hypothesis_cells(runners):
    out = []
    for r in runners:
        src = open(os.path.join(MC.S9, 'cold_run_%s.py' % r), encoding='utf-8').read(); tree = ast.parse(src); S = MC.Strs(tree); cls = MC.class_names(tree)
        hn = {k for k, v in cls.items() if v == 'HYPOTHESIS'}
        for n in ast.walk(tree):
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
                if n.func.id == 'cell' and len(n.args) >= 3 and isinstance(n.args[1], ast.Name) and n.args[1].id in hn: out.append((r, 'cell(H)', n.lineno, S.val(n.args[2])))
                elif n.func.id == 'hyp' and n.args: out.append((r, 'hyp()', n.lineno, S.val(n.args[0])))
    return out
def open_cells():
    out = []
    for p in sorted(glob.glob(os.path.join(PRINTS, '*.out'))):
        r = os.path.basename(p)[:-4]
        for l in open(p, encoding='utf-8', errors='ignore'):
            if re.match(r'^(OK|\s*PASS)\b', l) and re.search(r'\bOPEN\b', l): out.append((r, ' '.join(l.split())))
    return out
def remainders():
    tot = Counter(); files = Counter(); rows = []
    for f in sorted(glob.glob(os.path.join(CC.ORAL, '*.md'))):
        fs = CC.file_span(f)
        if not fs: continue
        head = ''.join(open(f, encoding='utf-8', errors='ignore').readlines()[:30])
        m = (re.search(r'remainder \(?([\d,]+)\)?', head) or re.search(r'([\d,]+)\s+(?:rows|sources|segments)[^.]{0,60}?outside (?:the )?declared scope', head)
             or re.search(r'outside (?:the )?declared scope[^.]{0,40}?([\d,]{3,})', head))
        if m:
            n = int(m.group(1).replace(',', '')); tot[fs[0]] += n; files[fs[0]] += 1; rows.append((os.path.basename(f)[:-3], fs[0], n))
    return tot, files, rows
def main():
    P = print
    ink = MC.ink_rows(); runners = sorted(ink, key=lambda r: (CC.BOOK_ORDER.index(CC.main_book(ink[r]['span'])), ink[r]['span'])); MC.RUNNER_NAMES.update(runners)
    extra = CC.ink_extra()
    P('THE LIMITS CENSUS — Part B, sitting 6 of the compile-method study (%s): WHAT THE METHOD CANNOT DO' % DATE)
    P('read-only over the 78 runners\' source and prints, the ledgers, the registry, the checklist, the effect vocabulary, the Mishnah export')
    P()
    # A
    H = hypothesis_cells(runners); O = open_cells()
    zero_ink = [r for r in runners if ink[r]['ink'] == 0]; low_ink = [r for r in runners if 0 < ink[r]['ink'] * 10 < ink[r]['cells']]
    P('== A. THE CELLS THE METHOD COULD NOT DERIVE')
    P('  hypothesis cells (class H, a reading of ours with no teacher — kept, labeled, never counted as compiled): %d in %s' % (len(H), ', '.join('%s %d' % kv for kv in Counter(x[0] for x in H).most_common())))
    for x in H: P('    %-18s %-8s line %4d  %s' % (x[0], x[1], x[2], MC.cut(x[3], 170)))
    P('  cells whose verdict is OPEN (the tradition\'s own undecided question carried as the answer): %d in %s' % (len(O), ', '.join('%s %d' % kv for kv in Counter(x[0] for x in O).most_common())))
    for x in O: P('    %-18s %s' % (x[0], x[1][:170]))
    P('  runners with NO cell on the verse alone (pure ink 0): %d — %s' % (len(zero_ink), ', '.join('%s 0/%d' % (r, ink[r]['cells']) for r in zero_ink)))
    P('  runners under one cell in ten on the verse alone: %d — %s' % (len(low_ink), ', '.join('%s %d/%d' % (r, ink[r]['ink'], ink[r]['cells']) for r in low_ink)))
    t = ink['tochacha']; P('  the plan\'s "Leviticus 26\'s seventy": the Leviticus 26 runner (tochacha) has %d cells, %d on the verse alone, %d by a recorded argument, every one matched; no cell is open. The record\'s "seventy" there is the exile\'s seventy years from the ruins, a timer in years — not an open-cell count.' % (t['cells'], t['ink'], t['moves']))
    P()
    # B
    units, order = AS.load_mishnah(); cases = AS.graded_cases(); idx, spans, rows_total = CC.index_ledgers()
    D_all = {k for k in units if AS.disputed(units[k][0])}
    graded = defaultdict(list)
    for (r, T, c, mi, cls, text) in cases: graded[(T, c, mi)].append((r, cls, text))
    data_disp = [(k, r, cls, text) for k in sorted(D_all) if k in graded for (r, cls, text) in graded[k] if cls == 'DATA']
    verd_rows = defaultdict(set)   # verdict -> set of (shelf, address)
    for k, hs in idx.items():
        for stem, v, w in hs:
            if w == 'own' and v and v != '-': verd_rows[v].add((shelf_of(k), k))
    P('== B. THE DISPUTES LEFT AS DATA')
    P('  disputed Mishnah units graded with the DATA class (the two opinions carried as a table, not decided): %d lines in %s' % (len(data_disp), ', '.join('%s %d' % kv for kv in Counter(x[1] for x in data_disp).most_common())))
    dsp = Counter(s for s, k in verd_rows['DISPUTE']); P('  ledger rows graded DISPUTE at the reading (the dual track kept): %d distinct passages — %s' % (len(verd_rows['DISPUTE']), ', '.join('%s %d' % kv for kv in dsp.most_common())))
    P()
    # C
    P('== C. THE LAYERS SET ASIDE AT THE READING (distinct passages by the verdict the ledger gave them)')
    for v in ('CONTEXT', 'ROUTED', 'OUTSIDE', 'EXCLUDED', 'NOT-BEARING', 'QUOTE', 'OPEN'):
        c = Counter(s for s, k in verd_rows[v]); P('  %-12s %6d — %s' % (v, len(verd_rows[v]), ', '.join('%s %d' % kv for kv in c.most_common()) or '-'))
    scribal = sum(1 for f in glob.glob(os.path.join(CC.ORAL, '*.md')) for l in open(f, encoding='utf-8', errors='ignore') if l.startswith('- ') and 'scribal' in l.lower())
    P('  the scribal layer the tractate Niddah itself labels: %d ledger rows carry the word; the plan\'s example (Mishnah Niddah 1:3) graded CONTEXT' % scribal)
    P()
    # D
    read_u = set()
    for k, hs in idx.items():
        m = re.match(r'M (.+) (\d{1,2}):(\d{1,2})$', k)
        if m and any(w == 'own' for s, v, w in hs): read_u.add((AS.tract_key(m.group(1)), int(m.group(2)), int(m.group(3))))
    read_u &= set(units); graded_u = set(graded) & set(units)
    by = {T: (sum(1 for k in units if k[0] == T), sum(1 for k in read_u if k[0] == T), sum(1 for k in graded_u if k[0] == T)) for T, he in order}
    never = [T for T, (u, r, g) in by.items() if r == 0]; under10 = [T for T, (u, r, g) in by.items() if 0 < g * 10 < u or (g == 0 and r > 0)]
    tot, files, rrows = remainders()
    lean_exam = [s for s in spans if re.match(r'deu_(1[6-9]|2\d|3\d).*_exam$', s)]
    lean_rows = Counter()
    for k, hs in idx.items():
        for stem, v, w in hs:
            if stem in lean_exam and w == 'own': lean_rows[shelf_of(k)] += 1
    P('== D. THE UNREAD')
    P('  the Mishnah: %d of %d units never a ledger row (%.1f%%); tractates never read: %s; tractates graded under one unit in ten: %d — %s' % (len(units) - len(read_u), len(units), 100.0 * (len(units) - len(read_u)) / len(units), ', '.join(never), len(under10), ', '.join(under10)))
    P('  the ledgers\' declared remainders (rows the link scan enumerated and the reading left outside its declared scope, by the core-shelf rule): %d files — %d rows: %s' % (sum(files.values()), sum(tot.values()), ', '.join('%s %d (%d files)' % (b, tot[b], files[b]) for b in CC.BOOK_ORDER if tot[b])))
    P('  the lean pass (Deuteronomy 16-34, ruled 2026-09-23): %d exam files holding %s — no Talmud docket by the ruling; the full process owed' % (len(lean_exam), ', '.join('%s %d' % kv for kv in lean_rows.most_common()) or 'no rows'))
    P()
    # E
    reg = yaml.safe_load(open(REG, encoding='utf-8')); E = reg['edges']
    owed = [e for e in E if e.get('disposition') == 'OWED']; hyp = [e for e in E if e.get('link') == 'hypothesis']; false = [e for e in E if e.get('disposition') is False]; none = [e for e in E if e.get('link') == 'none']
    P('== E. THE REGISTRY\'S OPEN EDGES (%d edges)' % len(E))
    P('  OWED (an edge declared, the callee not yet compiled or the call not yet made): %d — %s' % (len(owed), '; '.join('%s -> %s' % (e['from'], e['to']) for e in owed)))
    P('  hypothesis (a link of ours with no teacher, kept and labeled): %d — %s' % (len(hyp), '; '.join('%s -> %s' % (e['from'], e['to']) for e in hyp)))
    P('  FALSE (a token the census matched that is no link — a homograph or the general word): %d' % len(false))
    P('  link class none: %d (of which %d carry the FALSE disposition; the rest are registration, PARAMETER or VIA edges, and the 36 backward edges sitting 4 named)' % (len(none), sum(1 for e in none if e.get('disposition') is False)))
    P()
    # F
    debt = open(DEBT, encoding='utf-8').read().split('\n'); boxes = [(i + 1, l) for i, l in enumerate(debt) if l.startswith('- [ ]')]
    P('== F. THE CHECKLIST\'S OPEN BOXES (World/step9/COMPILE_DEBT.md): %d' % len(boxes))
    for i, l in boxes: P('    line %d: %s' % (i, l[:150]))
    P('  Deuteronomy 25:5-10 (the levirate) lies inside the span of cold_run_persons_poor_court.py (%s), compiled in the lean pass on 2026-09-26: the box is STALE, the span compiled lean, the full process owed with the rest of 16-34' % ink['persons_poor_court']['span'])
    P('  the other box, THE LOOP, is the running world\'s own program (owner-ruled permanent), not a debt of the compile method')
    P()
    # G
    fx = yaml.safe_load(open(FX, encoding='utf-8')); effects = fx.get('effects', {}); first = next(iter(effects.values())) if isinstance(effects, dict) else {}
    fields = list(first.keys()) if isinstance(first, dict) else []
    kindfield = next((f for f in ('kind', 'class', 'ledger_kind', 'type') if f in fields), None)
    kinds = Counter(str(v.get(kindfield)) for v in effects.values() if isinstance(v, dict)) if kindfield else Counter()
    ops = Counter(str(v.get('ledger_op')) for v in effects.values() if isinstance(v, dict))
    debits = [k for k, v in effects.items() if isinstance(v, dict) and (str(v.get('ledger_op', '')).lower().startswith('debit') or 'owed' in k or 'debit' in k)]
    P('== G. THE ENGINE\'S OPEN OBLIGATIONS (effect_vocabulary.yaml: %d effects; fields %s)' % (len(effects), ', '.join(fields[:8])))
    P('  by ledger_op (what the effect does to the ledger): ' + ', '.join('%s %d' % kv for kv in ops.most_common(12)))
    P('  debits — obligations a line writes on a party for a later line to discharge: %d — e.g. %s' % (len(debits), ', '.join(debits[:12])))
    write_tables(H, O, data_disp, verd_rows, rrows, owed, hyp, boxes, debits, units)
    P()
    P('tables written: %s' % os.path.relpath(OUT_TABLES, ROOT))
def write_tables(H, O, data_disp, verd_rows, rrows, owed, hyp, boxes, debits, units):
    L = []; A = L.append; cut = lambda t, n: MC.quote_hebrew(' '.join(t.split()))
    A('# LIMITS TABLES — Part B, sitting 6 of the compile-method study: what the method cannot do, listed (%s)' % DATE); A('')
    A('Written by `limits_census.py` (read-only). Every list exact.'); A('')
    A('## A1. The hypothesis cells (%d)' % len(H)); A(''); A('| runner | form | line | the cell\'s source |'); A('|---|---|---|---|')
    for x in H: A('| %s | %s | %d | %s |' % (x[0], x[1], x[2], cut(x[3], 0).replace('|', '/')))
    A(''); A('## A2. The cells whose verdict is OPEN (%d)' % len(O)); A(''); A('| runner | the graded line |'); A('|---|---|')
    for x in O: A('| %s | %s |' % (x[0], cut(x[1], 0).replace('|', '/')))
    A(''); A('## B. The disputed Mishnah units graded as DATA (%d)' % len(data_disp)); A(''); A('| unit | the Mishnah (Hebrew, cut) | runner | the case line |'); A('|---|---|---|---|')
    for k, r, cls, text in data_disp:
        h, e = units[k]; hh = ' '.join(h.split()); hh = (hh[:80].rsplit(' ', 1)[0] + ' …') if len(hh) > 80 else hh
        A('| %s %d:%d | %s | %s | %s |' % (k[0], k[1], k[2], MC.quote_hebrew(hh), r, cut(text, 0).replace('|', '/')))
    for v in ('DISPUTE', 'OUTSIDE', 'EXCLUDED', 'NOT-BEARING', 'QUOTE', 'OPEN'):
        A(''); A('## C. Passages graded %s at the reading (%d)' % (v, len(verd_rows[v]))); A(''); A('| shelf | passage |'); A('|---|---|')
        for s, k in sorted(verd_rows[v]): A('| %s | %s |' % (s, k))
    A(''); A('## C2. Passages graded CONTEXT or ROUTED at the reading — counts by shelf (the lists are the ledgers themselves)'); A('')
    for v in ('CONTEXT', 'ROUTED'):
        c = Counter(s for s, k in verd_rows[v]); A('- %s: %d — %s' % (v, len(verd_rows[v]), ', '.join('%s %d' % kv for kv in c.most_common())))
    A(''); A('## D. The ledgers\' declared remainders (%d files)' % len(rrows)); A(''); A('| ledger | book | rows enumerated and left outside the declared scope |'); A('|---|---|---|')
    for f, b, n in rrows: A('| %s | %s | %d |' % (f, b, n))
    A(''); A('## E. The registry\'s OWED and hypothesis edges'); A(''); A('| from | to | disposition | link | the registry\'s words |'); A('|---|---|---|---|---|')
    for e in owed + hyp: A('| %s | %s | %s | %s | %s |' % (e['from'], e['to'], e.get('disposition'), e.get('link'), cut(e.get('why') or '', 0)[:300].replace('|', '/')))
    A(''); A('## F. The checklist\'s open boxes'); A('')
    for i, l in boxes: A('- line %d: %s' % (i, l))
    A(''); A('## G. The engine\'s debits (%d)' % len(debits)); A(''); A(', '.join(debits))
    open(OUT_TABLES, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
if __name__ == '__main__':
    main()

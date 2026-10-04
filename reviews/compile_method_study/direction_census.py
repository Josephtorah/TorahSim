#!/usr/bin/env python3
"""THE DIRECTION CENSUS — Part B, sitting 4 of the compile-method study (2026-10-04): WHICH WAY DOES THE TEACHING RUN?

The plan's question: cases where a later chapter's run fixes an earlier chapter's spec (Leviticus 9's "as prescribed" giving the burnt offering its
hand-laying); how often; whether consistent with "the Talmud holds the compile rules". Three layers, all read-only, no runner run:
  A. THE TEACHING'S ANCHORS — for every shelf passage a recorded move cites (sitting 2's moves, sitting 5's passage reading), where that passage is
     anchored in the Torah by the ledgers' own rows (the '[LINK — Deut 9:21]' bracket, the spine rows' 'On 32:1', the arrow '⇐ Exod 13:13', the verse
     in an Onkelos or Mekhilta address; a spine row without one is anchored to its file's chapter), against the chapter being compiled:
     LOCAL (an anchor inside the runner's chapters), EARLIER (every anchor before them), LATER (every anchor after them), BOTH, TOPIC-ROUTED (a row
     routed by tractate, no verse), NOT IN A LEDGER.
  B. THE CODE'S EDGES — the dependency registry's 1,002 edges and the 1,596 calls recorded in moves: does the later runner call the earlier (a
     definition reused) or the earlier call the later (the earlier law needing the later chapter's code)?
  C. THE CATALOG'S DIRECTION MOVES — M-22 the run read back into the spec, M-23 the second seat's delta, M-24 the repetition test, M-07 the import,
     M-10 the pointer fetch: their chapters, runners and citations from sitting 2.
  D. THE NAMED EXAMPLE — Leviticus 9:16 in the code.
THE HAND READINGS ARE DATA: the spine types anchored by their file (SPINE_TYPES); the book order (BOOKPOS).
"""
import os, re, sys, glob, yaml
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, HERE)
import moves_census as MC, circularity_census as CC
DATE = '2026-10-04'; OUT_TABLES = os.path.join(HERE, 'DIRECTION_TABLES_%s.md' % DATE)
REG = os.path.join(ROOT, 'World', 'step9', 'dependency_dispositions.yaml')
BOOKPOS = {'Genesis': 0, 'Exodus': 1, 'Leviticus': 2, 'Numbers': 3, 'Deuteronomy': 4}
BOOKS = CC.BOOKS
SPINE_TYPES = {'Sifra', 'Sifra (the section cited, the word Sifra implied)', 'Sifrei', 'Sifrei (piska by position)', 'Mekhilta', 'Onkelos', 'Onkelos (book implied)', 'Bereshit Rabbah', 'Tanchuma', 'the other midrash (homiletic) collections'}
VERSE_RX = re.compile(r'\b(Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Gen|Exod|Lev|Num|Deut)\.? (\d{1,3}):(\d{1,3})')
ON_RX = re.compile(r'\bOn (\d{1,3}):(\d{1,3})')
def pos(book, ch): return BOOKPOS[book] * 1000 + ch
# ---------------- A. the anchor index ----------------
def anchor_index():
    """address -> {'explicit': set((book, ch)), 'implied': set((book, ch)), 'topic': bool}"""
    idx = defaultdict(lambda: {'explicit': set(), 'heading': set(), 'implied': set(), 'topic': False}); rows = 0
    for path in sorted(glob.glob(os.path.join(CC.ORAL, '*.md'))):
        fs = CC.file_span(path)
        if not fs: continue
        book, chapters, stem = fs; heading_anchors = set(); topic_file = ('topic_docket' in stem) or ('exam_mishnah' in stem) or ('_docket' in stem and 'exam' not in stem)
        for line in open(path, encoding='utf-8', errors='ignore'):
            if line.startswith('#'):   # a section heading carrying a verse anchors the rows beneath it (the block ledgers' form)
                heading_anchors = {(BOOKS[m.group(1)], int(m.group(2))) for m in VERSE_RX.finditer(line)}
                if not heading_anchors and book in BOOKPOS:
                    for m in re.finditer(r'(?<![\d:])(\d{1,3}):(\d{1,3})', line):
                        if chapters and int(m.group(1)) in chapters: heading_anchors.add((book, int(m.group(1))))
                continue
            if not line.startswith('- '): continue
            rows += 1
            bracket = re.search(r'\[(LINK|TOPIC)[^\]]*\]', line)
            head = re.sub(r'\[[^\]]*\]', '', line).partition(' — ')[0]
            body = re.sub(r'\[[^\]]*\]', '', line).partition(' — ')[2]
            addrs = [k for t, k in CC.passages(head, book)]
            if not addrs: continue
            explicit = set()
            scope = (bracket.group(0) if bracket and bracket.group(1) == 'LINK' else '') + ' ' + head + ' ' + (re.search(r'⇐[^)]*', line).group(0) if '⇐' in line else '')
            for m in VERSE_RX.finditer(scope): explicit.add((BOOKS[m.group(1)], int(m.group(2))))
            m = ON_RX.search(body[:200])
            if m and book in BOOKPOS: explicit.add((book, int(m.group(1))))
            is_topic = bool(bracket and bracket.group(1) == 'TOPIC')
            types = {t for t, k in CC.passages(head, book)}
            for k in addrs:
                e = idx[k]
                if explicit: e['explicit'] |= explicit
                elif heading_anchors: e['heading'] |= heading_anchors
                elif (types & SPINE_TYPES) and chapters and book in BOOKPOS: e['implied'] |= {(book, c) for c in chapters}
                elif topic_file and not (types & SPINE_TYPES): e['topic'] = True
                if is_topic: e['topic'] = True
    # the page / piska / section index for an address the ledgers never list exactly (sitting 5's 'unit opened')
    pre = defaultdict(lambda: {'explicit': set(), 'heading': set(), 'implied': set(), 'topic': False})
    for k, e in idx.items():
        pk = CC.prefix_of(k)
        if pk != k:
            for f in ('explicit', 'heading', 'implied'): pre[pk][f] |= e[f]
            pre[pk]['topic'] = pre[pk]['topic'] or e['topic']
    return idx, rows, pre
def anchors_of(e):
    """the best anchors an index entry offers, and their kind"""
    for kind in ('explicit', 'heading', 'implied'):
        if e[kind]: return e[kind], kind
    return set(), ('topic' if e['topic'] else 'none')
def classify(anchors, chapters, lo, hi):
    if any(a in chapters for a in anchors): return 'LOCAL'
    ps = [pos(b, c) for b, c in anchors if b in BOOKPOS]
    if not ps: return 'NO VERSE'
    if all(p < lo for p in ps): return 'EARLIER'
    if all(p > hi for p in ps): return 'LATER'
    return 'BOTH'
def main():
    P = print
    ink = MC.ink_rows(); runners = sorted(ink, key=lambda r: (BOOKPOS.get(CC.main_book(ink[r]['span']), 9), ink[r]['span'])); MC.RUNNER_NAMES.update(runners)
    idx, rows, pre = anchor_index()
    reg = yaml.safe_load(open(REG, encoding='utf-8')); spans = reg['spans']; edges = reg['edges']; pointers = reg['pointers']
    def rrange(r):
        chs = CC.runner_chapters(ink[r]['span']) if r in ink else {(BOOKS.get(s[0], s[0]), s[1]) for s in spans.get(r, []) if s and s[0] in BOOKS}
        ps = [pos(b, c) for b, c in chs if b in BOOKPOS]
        return chs, (min(ps) if ps else None), (max(ps) if ps else None)
    P('THE DIRECTION CENSUS — Part B, sitting 4 of the compile-method study (%s): WHICH WAY DOES THE TEACHING RUN?' % DATE)
    P('read-only: sitting 2\'s 4,455 recorded moves and their passages; the ledgers\' %d rows as the anchor index (%d addresses anchored); the registry\'s %d edges and %d pointers; the 78 runners\' spans' % (rows, len(idx), len(edges), len(pointers)))
    P()
    # ---- A
    cls_c = Counter(); by_book = defaultdict(Counter); by_type = defaultdict(Counter); later_rows = []; earlier_rows = []; per_runner = {}; expl_c = Counter()
    for r in runners:
        cites, _ = MC.extract(r); book = CC.main_book(ink[r]['span']); chs, lo, hi = rrange(r); tc = Counter()
        for c in cites:
            if c[0] != 'MOVE': continue
            for t, k in CC.passages(c[2], book):
                if t == 'the commentators' or t.startswith('the tape'): continue
                e = idx.get(k); via = 'the address'
                if e is None:
                    pk = CC.prefix_of(k)
                    if pk != k and pk in pre: e = pre[pk]; via = 'its page or section'
                    elif k in pre: e = pre[k]; via = 'its page or section'
                if e is None: cls = 'NOT IN A LEDGER'; anch = []
                else:
                    anch_set, kind = anchors_of(e)
                    if anch_set: cls = classify(anch_set, chs, lo, hi); expl_c[kind + (' (by the page)' if via != 'the address' else '')] += 1
                    elif kind == 'topic': cls = 'TOPIC-ROUTED'
                    else: cls = 'NO VERSE'
                    anch = sorted(anch_set, key=lambda a: pos(*a))
                tc[cls] += 1; cls_c[cls] += 1; by_book[book][cls] += 1; by_type['spine' if t in SPINE_TYPES else ('Mishnah/Tosefta' if t.startswith(('Mishnah', 'Tosefta')) else 'Talmud')][cls] += 1
                if cls == 'LATER': later_rows.append((r, book, t, k, ', '.join('%s %d' % a for a in anch), c[2]))
                elif cls == 'EARLIER': earlier_rows.append((r, book, t, k, ', '.join('%s %d' % a for a in anch[:6]), c[2]))
        per_runner[r] = tc
    total = sum(cls_c.values())
    P('== A. THE TEACHING\'S ANCHORS — where the passage a move cites is anchored, against the chapter compiled (%d passages)' % total)
    for k in ('LOCAL', 'EARLIER', 'LATER', 'BOTH', 'TOPIC-ROUTED', 'NO VERSE', 'NOT IN A LEDGER'): P('  %-16s %5d (%.1f%%)' % (k, cls_c[k], 100.0 * cls_c[k] / total))
    P('  how the anchor was read: ' + ' · '.join('%s %d' % kv for kv in expl_c.most_common()) + '   (explicit = a link bracket, an "On", an arrow or a verse in the address; heading = the ledger section\'s verse; implied = the spine file\'s chapters)')
    P('  by book: ' + ' | '.join('%s L %d E %d LATER %d B %d T %d' % (b, by_book[b]['LOCAL'], by_book[b]['EARLIER'], by_book[b]['LATER'], by_book[b]['BOTH'], by_book[b]['TOPIC-ROUTED']) for b in BOOKPOS))
    P('  by shelf: ' + ' | '.join('%s L %d E %d LATER %d B %d T %d' % (t, c['LOCAL'], c['EARLIER'], c['LATER'], c['BOTH'], c['TOPIC-ROUTED']) for t, c in by_type.items()))
    P('  LATER by runner (top 15): ' + ', '.join('%s %d' % kv for kv in Counter(x[0] for x in later_rows).most_common(15)))
    P('  LATER by the anchor\'s book: ' + ', '.join('%s %d' % kv for kv in Counter(x[4].split(',')[0].rsplit(' ', 1)[0] for x in later_rows).most_common()))
    P('  EARLIER by the anchor\'s book: ' + ', '.join('%s %d' % kv for kv in Counter(x[4].split(',')[0].rsplit(' ', 1)[0] for x in earlier_rows if x[4]).most_common()))
    P('  %-24s %-12s %6s %6s %6s %6s %6s %6s' % ('runner', 'book', 'local', 'earlr', 'later', 'both', 'topic', 'unled'))
    for r in runners:
        tc = per_runner[r]; P('  %-24s %-12s %6d %6d %6d %6d %6d %6d' % (r, CC.main_book(ink[r]['span']), tc['LOCAL'], tc['EARLIER'], tc['LATER'], tc['BOTH'], tc['TOPIC-ROUTED'], tc['NOT IN A LEDGER'] + tc['NO VERSE']))
    P()
    # ---- B. the edges
    def direction(a, b):
        ca, la, ha = rrange(a); cb, lb, hb = rrange(b)
        if la is None or lb is None: return 'unplaced'
        if hb < la: return 'later calls earlier'
        if lb > ha: return 'earlier calls later'
        return 'overlapping spans'
    ed = Counter(); ed_disp = defaultdict(Counter); back = []
    for e in edges:
        a, b = (e['to'], e['from']) if e.get('disposition') == 'REVERSE' else (e['from'], e['to'])   # a REVERSE edge is written backwards to avoid a cycle: the 'to' runner is the caller
        d = direction(a, b); ed[d] += 1; ed_disp[e.get('disposition')][d] += 1
        if d == 'earlier calls later': back.append((a, b, e.get('disposition'), e.get('link'), e.get('carries'), (e.get('why') or '')))
    P('== B. THE CODE\'S EDGES — the registry\'s %d edges by the direction of text order' % len(edges))
    P('  ' + ' · '.join('%s %d' % kv for kv in ed.most_common()))
    for disp, c in sorted(ed_disp.items(), key=lambda kv: -sum(kv[1].values())): P('  %-10s %s' % (str(disp), ', '.join('%s %d' % kv for kv in c.most_common())))
    P('  EARLIER CALLS LATER (%d; a REVERSE edge read as the registry\'s note says, the "to" runner the caller): ' % len(back) + '; '.join('%s->%s [%s/%s]' % (b[0], b[1], b[2], b[3]) for b in back[:40]))
    bl = Counter(b[3] for b in back); P('  their link classes: ' + ', '.join('%s %d' % kv for kv in bl.most_common()))
    bb = Counter('%s -> %s' % (CC.main_book(ink[a]['span']) if a in ink else a, CC.main_book(ink[b]['span']) if b in ink else b) for a, b, *_ in back); P('  by book pair (caller -> callee): ' + ', '.join('%s %d' % kv for kv in bb.most_common()))
    P('  the LATER passages by (runner -> the anchor\'s chapters), top 20: ' + '; '.join('%s <- %s: %d' % (k[0], k[1], v) for k, v in Counter((x[0], x[4].split(', ')[0]) for x in later_rows).most_common(20)))
    # the calls recorded in moves
    callc = Counter(); callback = Counter()
    for r in runners:
        cites, _ = MC.extract(r); book = CC.main_book(ink[r]['span'])
        for c in cites:
            if c[0] != 'MOVE': continue
            for t, k in MC.rows_in(c[2], MC.ALIASES.get(r)):
                if t != 'the tape by CALL' or k not in ink: continue
                d = direction(r, k); callc[d] += 1
                if d == 'earlier calls later': callback[(r, k)] += 1
    P('  the %d calls recorded in moves: ' % sum(callc.values()) + ' · '.join('%s %d' % kv for kv in callc.most_common()))
    P('  earlier runner calling a later one, in moves (%d pairs): ' % len(callback) + ', '.join('%s->%s %d' % (k[0], k[1], v) for k, v in callback.most_common(30)))
    # the pointers
    pc = Counter()
    for p in pointers:
        m = VERSE_RX.search(p.get('verse', '')); r = p.get('runner'); 
        if not m or r not in ink: pc['unplaced'] += 1; continue
        chs, lo, hi = rrange(r)
        tgt = VERSE_RX.findall(p.get('why', '') or '')
        tps = [pos(BOOKS[b], int(c)) for b, c, v in tgt if BOOKS.get(b) in BOOKPOS]
        if not tps: pc['no target verse named'] += 1
        elif all(t < lo for t in tps): pc['points earlier'] += 1
        elif all(t > hi for t in tps): pc['points later'] += 1
        elif any((BOOKS[b], int(c)) in chs for b, c, v in tgt): pc['points within the chapter'] += 1
        else: pc['mixed'] += 1
    P('  the %d formula pointers (AS_WHEN, ...): the sister study resolved their targets by hand (172 of 179 backward); this census\'s mechanical read of the registry\'s own words finds a target verse in only %d — %s — and is not relied on' % (len(pointers), len(pointers) - pc['no target verse named'] - pc['unplaced'], ', '.join('%s %d' % kv for kv in pc.most_common() if kv[0] not in ('no target verse named', 'unplaced'))))
    P()
    # ---- C. the catalog
    runner_src = {r: MC.extract(r)[1] for r in runners}; forms = {f['id']: f for f in MC.catalog(runner_src)}
    P('== C. THE CATALOG\'S DIRECTION MOVES (sitting 2\'s parse of logic/MOVE_CATALOG.md)')
    for mid in ('M-22', 'M-23', 'M-24', 'M-07', 'M-10'):
        f = forms[mid]; P('  %s %s — chapters cited %d (%s); runners citing the id %d; rows %d' % (mid, f['title'][:70], len(f['chapters']), ', '.join('%s %d' % c for c in f['chapters'])[:160], len(f['runners']), f['distinct_rows']))
    P()
    # ---- D. the named example
    P('== D. THE NAMED EXAMPLE — Leviticus 9:16 "as prescribed" and the burnt offering\'s hand-laying')
    sd = open(os.path.join(MC.S9, 'cold_run_shemini_day.py'), encoding='utf-8').read().split('\n')
    for i, l in enumerate(sd):
        if '9:16' in l and 'AS PRESCRIBED' in l: P('  cold_run_shemini_day.py line %d: %s' % (i + 1, l.strip()[:230]))
    P('  the docstring: ' + ' '.join(sd[15:18]).strip()[:260])
    of = open(os.path.join(MC.S9, 'cold_run_offerings.py'), encoding='utf-8').read()
    P('  cold_run_offerings.py (Leviticus 1-3) mentions "Menachot 93b" %d times, "hand-laying" %d times, "shemini_day" %d times' % (of.count('Menachot 93b'), of.lower().count('hand-laying'), of.count('shemini_day')))
    for e in edges:
        if 'shemini_day' in (e['from'], e['to']): P('  edge %s -> %s [%s, %s, %s] %s' % (e['from'], e['to'], e.get('disposition'), e.get('link'), e.get('carries'), (e.get('why') or '')[:120]))
    write_tables(runners, ink, per_runner, later_rows, earlier_rows, edges, back, callback, forms, rrange)
    P()
    P('tables written: %s' % os.path.relpath(OUT_TABLES, ROOT))
def write_tables(runners, ink, per_runner, later_rows, earlier_rows, edges, back, callback, forms, rrange):
    L = []; A = L.append; cut = lambda t, n: MC.quote_hebrew(' '.join(t.split()))[:n] if not MC.HEB.search(t) else MC.quote_hebrew(' '.join(t.split()))
    A('# DIRECTION TABLES — Part B, sitting 4 of the compile-method study: where the teaching anchors, which way the code calls (%s)' % DATE); A('')
    A('Written by `direction_census.py` (read-only). LOCAL = an anchor inside the runner\'s chapters; EARLIER / LATER = every anchor before / after them in Torah order; BOTH = anchors on both sides; TOPIC-ROUTED = a row routed by tractate with no verse; the spine rows without an explicit anchor are anchored to their ledger file\'s chapters.'); A('')
    A('## A. Every runner: the anchors of the passages its moves cite'); A('')
    A('| runner | span | local | earlier | later | both | topic-routed | no verse / not in a ledger |'); A('|---|---|---|---|---|---|---|---|')
    for r in runners:
        tc = per_runner[r]; A('| %s | %s | %d | %d | %d | %d | %d | %d |' % (r, ink[r]['span'], tc['LOCAL'], tc['EARLIER'], tc['LATER'], tc['BOTH'], tc['TOPIC-ROUTED'], tc['NO VERSE'] + tc['NOT IN A LEDGER']))
    A(''); A('## B. Every passage anchored LATER than the chapter it taught (%d) — the later text teaching the earlier' % len(later_rows)); A('')
    A('| runner | book | type | passage | the passage\'s anchors | the citation |'); A('|---|---|---|---|---|---|')
    for x in later_rows: A('| %s | %s | %s | %s | %s | %s |' % (x[0], x[1], x[2], x[3], x[4], cut(x[5], 240).replace('|', '/')))
    A(''); A('## B2. Every passage anchored EARLIER than the chapter it taught (%d)' % len(earlier_rows)); A('')
    A('| runner | book | type | passage | the passage\'s anchors (first six) | the citation |'); A('|---|---|---|---|---|---|')
    for x in earlier_rows: A('| %s | %s | %s | %s | %s | %s |' % (x[0], x[1], x[2], x[3], x[4], cut(x[5], 160).replace('|', '/')))
    A(''); A('## C. The registry\'s edges where an EARLIER runner depends on a LATER one (%d)' % len(back)); A('')
    A('| from | to | disposition | link | carries | the registry\'s words |'); A('|---|---|---|---|---|---|')
    for b in back: A('| %s | %s | %s | %s | %s | %s |' % (b[0], b[1], b[2], b[3], b[4], cut(b[5], 300).replace('|', '/')))
    A(''); A('## C2. All 1,002 edges with their direction'); A('')
    A('| from | to | disposition | link | direction |'); A('|---|---|---|---|---|')
    def direction(a, b):
        ca, la, ha = rrange(a); cb, lb, hb = rrange(b)
        if la is None or lb is None: return 'unplaced'
        if hb < la: return 'later calls earlier'
        if lb > ha: return 'earlier calls later'
        return 'overlapping spans'
    for e in edges:
        a, b = (e['to'], e['from']) if e.get('disposition') == 'REVERSE' else (e['from'], e['to'])
        A('| %s | %s | %s | %s | %s |' % (e['from'], e['to'], e.get('disposition'), e.get('link'), direction(a, b) + (' (reverse edge read as the call)' if e.get('disposition') == 'REVERSE' else '')))
    A(''); A('## D. The calls recorded in moves where an earlier runner calls a later one (%d pairs)' % len(callback)); A('')
    A('| caller | callee | calls |'); A('|---|---|---|')
    for (a, b), v in callback.most_common(): A('| %s | %s | %d |' % (a, b, v))
    A(''); A('## E. The catalog\'s direction moves'); A('')
    A('| id | title | chapters its exemplars cite | runners citing the id | rows |'); A('|---|---|---|---|---|')
    for mid in ('M-22', 'M-23', 'M-24', 'M-07', 'M-10'):
        f = forms[mid]; A('| %s | %s | %s | %s | %d |' % (mid, f['title'].replace('|', '/'), ', '.join('%s %d' % c for c in f['chapters']), ', '.join(f['runners']) or '-', f['distinct_rows']))
    open(OUT_TABLES, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
if __name__ == '__main__':
    main()

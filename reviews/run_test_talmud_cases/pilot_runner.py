#!/usr/bin/env python3
"""pilot_runner.py — THE RUN TEST's five-case PILOT (2026-10-09; the plan PLAN_run_test_talmud_cases_2026-10-09.md section 6; the owner:
"lets create and run the five case pilot").

What it does, in plain words. The engine's input is typed events, not text. Each case file under cases/ holds the events a reader
typed from the Hebrew of a later book (what happened, never the verdict). For each case this runner (1) replays the Torah's tape to
its last verse and forks the live world there — the laws attached, the one database untouched; (2) submits the shared preface (the
entry into the land, Joshua 4:19); (3) submits the case's events through the scenario mark and performs the case's closes (a closing
act the text records); (4) writes everything the laws did after the fork — the daemons that fired, the daemons that skipped and why,
the ledger writes with the law and the verse each cites, the timers set, the closes — to prints/<case>.json and prints/<case>.txt,
and the appended journal segment under prints/journal/<case>/ (its chain continuing from the base's). The engine's verdict is on disk
BEFORE any Talmud verdict is typed into the case file.

THE INK CHECK: every `witness` line of an event or close names a verse and Hebrew words; the runner refuses a line whose words are not
all in that verse's Hebrew (Data/tanakh.sqlite, the text store) — a typed name or verb the ink does not carry is a typing error.

--grade reads the prints and each case's sealed `expect` list (filled after the run from Talmud rows read whole) and grades every
expectation HIT / MISS / SILENCE: HIT when the effect stands on the entity as expected (and the value matches when given); SILENCE when
no law wrote anything at all on that entity in the case; MISS otherwise. Writes the text did not report are listed UNGRADED. The
table goes to prints/grades_<date>.txt.

Run from the repo root (one engine at a time; nothing else live):
    python3 reviews/run_test_talmud_cases/pilot_runner.py --run
    python3 reviews/run_test_talmud_cases/pilot_runner.py --grade
"""
import os, sys, io, re, json, glob, time, sqlite3, contextlib, collections
HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(_ROOT, 'World', 'step9')); sys.path.insert(0, os.path.join(_ROOT, 'World', 'journal')); sys.path.insert(0, _ROOT)
import yaml

CASES = os.path.join(HERE, 'cases'); PRINTS = os.path.join(HERE, 'prints')
FORK_VERSE = 'Deut 34:12'          # the Torah's last verse: a cursor at or beyond the tape's last line is the whole tape (cursor probe K3)
DAY = time.strftime('%Y-%m-%d')
# THE SET (2026-10-10): `--set blind` runs cases_blind/ (the blind candidates — no teacher names them; the check is the book's own report) and
# writes under prints/blind/; the default set is the pilot (cases/, prints/). The preface is shared by every set.
SET = sys.argv[sys.argv.index('--set') + 1] if '--set' in sys.argv else 'pilot'
if SET != 'pilot':
    CASES = os.path.join(HERE, 'cases_' + SET); PRINTS = os.path.join(PRINTS, SET)
_MARKS = re.compile(r'[֑-ׇ/^~\-]')   # accents, vowels, dots, the tape's own markers; the maqaf split below


def verse_consonants(book, ch, vs):
    con = sqlite3.connect('file:%s?mode=ro' % os.path.join(_ROOT, 'Data', 'tanakh.sqlite'), uri=True)
    r = con.execute("select id from verses where book=? and chapter=? and verse=?", (book, ch, vs)).fetchone()
    if r is None:
        raise SystemExit('INK: no verse %s %d:%d in the text store' % (book, ch, vs))
    words = []
    for (w,) in con.execute("select he from words where verse_id=? order by idx", (r[0],)):
        for part in w.replace('־', ' ').split():
            words.append(_MARKS.sub('', part))
    con.close()
    return words


def ink_check(witness_lines):
    """every witness line 'Book ch:vs | hebrew words (english)' — each Hebrew word must be a word of that verse; returns the report lines, raises on a miss"""
    out = []
    for line in witness_lines:
        ref, rest = [x.strip() for x in line.split('|', 1)]
        heb = rest.split('(')[0].strip()
        m = re.match(r'^(\S+)\s+(\d+):(\d+)$', ref)
        if not m:
            raise SystemExit('INK: witness reference %r is not Book ch:vs' % ref)
        book, ch, vs = m.group(1), int(m.group(2)), int(m.group(3))
        have = set(verse_consonants(book, ch, vs))
        words = heb.split()
        missing = [w for w in words if w not in have]
        if missing:
            raise SystemExit('INK REFUSED %s: %s not in the verse — the verse has %s' % (ref, ' '.join(missing), ' '.join(sorted(have))))
        out.append('INK OK %s: %d words all in the verse' % (ref, len(words)))
    return out


def load_cases():
    pre = yaml.safe_load(open(os.path.join(HERE, 'cases', '_preface_joshua_4_entry.yaml'), encoding='utf-8'))['preface']
    cases = []
    for p in sorted(glob.glob(os.path.join(CASES, '*.yaml'))):
        if os.path.basename(p).startswith('_'):
            continue
        cases.append(yaml.safe_load(open(p, encoding='utf-8')))
    return pre, cases


def _strip(ev):
    """the event as the engine takes it: the record fields (he, witness, label) kept out of the submit"""
    return {k: v for k, v in ev.items() if k not in ('he', 'witness', 'label')}


def run():
    import world_engine as WE
    import world_journal as WJ
    with contextlib.redirect_stdout(io.StringIO()):
        import cold_run_sequence as CS
    pre, cases = load_cases()
    os.makedirs(PRINTS, exist_ok=True)
    summary = []
    for case in cases:
        name = case['case']
        t0 = time.time()
        inks = []
        for ev in pre + case['events'] + case.get('closes', []):
            inks += ink_check(ev.get('witness', []))
        with contextlib.redirect_stdout(io.StringIO()):
            w, M, fork = CS.run_to(FORK_VERSE)
        reg = w._registry
        day0 = w.clock.day
        # the preface — the entry into the land
        for ev in pre:
            WJ.scenario(w, _strip(ev), ev['label'])
        pre_end = len(w.log)
        for ev in case['events']:
            WJ.scenario(w, _strip(ev), ev['label'])
        for c in case.get('closes', []):
            w.close(c['entity'], c['effect'], c['note'])
        lines = w.log[fork:]
        n_pre = pre_end - fork
        def rec(i, l):
            d = dict(l[2]); d['_class'] = l[0]; d['_day'] = l[1]
            d['_preface'] = i < n_pre      # the preface's own lines (the entry and what the land's laws wrote on it) are marked: listed once, never as the case's ungraded writes
            return d
        events = [rec(i, l) for i, l in enumerate(lines) if l[0] == 'EVENT']
        writes = [rec(i, l) for i, l in enumerate(lines) if l[0] in ('WRITE', 'RETRO-WRITE')]
        timers = [rec(i, l) for i, l in enumerate(lines) if l[0] == 'TIMER-SET']
        closes = [rec(i, l) for i, l in enumerate(lines) if l[0] == 'CLOSE']
        skips = collections.OrderedDict()
        for l in lines:
            if l[0] == 'SKIP':
                k = l[2]['daemon']
                s = skips.setdefault(k, {'why': l[2]['why'], 'needs': l[2]['needs'], 'n': 0, 'kinds': []})
                s['n'] += 1
                if l[2]['kind'] not in s['kinds']:
                    s['kinds'].append(l[2]['kind'])
        # the appended segment — the fork's own journal, beside the prints, never in the one database's folder
        jdir = os.path.join(PRINTS, 'journal', name)
        os.makedirs(jdir, exist_ok=True)
        seg_path, n_app = WJ.cursor_segment(w, fork, FORK_VERSE, out_dir=jdir)
        # the ledgers of every entity the case touched, after the fork
        touched = sorted({e.get('subject') for e in events} | {wr['subject'] for wr in writes} | {c['entity'] for c in case.get('closes', [])})
        ledgers = {}
        for tok in touched:
            ent = w.entities.get(reg.get(tok, tok))
            ledgers[tok] = [{k: e.get(k) for k in ('effect', 'value', 'open', 'written_by', 'day', 'seq', 'closed_by')} | {'case_source': str(e.get('case_source', ''))[:90]} for e in (ent.ledger if ent is not None else [])]
        out = {'case': name, 'set': SET, 'title': case['title'], 'date': DAY, 'fork_verse': FORK_VERSE, 'fork_lines': fork, 'clock_day_at_fork': day0,
               'ink_checks': inks, 'preface_lines': pre_end - fork, 'events': events, 'writes': writes, 'timers': timers, 'closes': closes, 'skips': skips,
               'ledgers_after': ledgers, 'segment': os.path.relpath(seg_path, _ROOT), 'segment_lines': n_app, 'seconds': round(time.time() - t0, 1)}
        with open(os.path.join(PRINTS, name + '.json'), 'w', encoding='utf-8') as f:
            json.dump(out, f, ensure_ascii=False, indent=1, default=str)
        with open(os.path.join(PRINTS, name + '.txt'), 'w', encoding='utf-8') as f:
            f.write(readable(out))
        summary.append('%s: %d event(s) after the preface, %d write(s), %d timer(s), %d close(s), %d daemon(s) skipping; %.0f s' % (
            name, len(case['events']), len(writes), len(timers), len(closes), len(skips), out['seconds']))
    print('THE %s RUN (%s) — the world forked at %s; the prints under %s' % (SET.upper(), DAY, FORK_VERSE, os.path.relpath(PRINTS, _ROOT)))
    for s in summary:
        print('  ' + s)


def readable(out):
    L = ['THE %s — %s (%s)' % (out.get('set', 'pilot').upper(), out['title'], out['date']), 'forked at %s after %d tape lines; the clock at day %d' % (out['fork_verse'], out['fork_lines'], out['clock_day_at_fork']), '']
    L += out['ink_checks'] + ['']
    L.append('EVENTS (the preface first, %d line(s)):' % out['preface_lines'])
    for e in out['events']:
        L.append('  %-28s subject %-28s fired_by %s  [%s]' % (e['kind'], e.get('subject'), ', '.join(e.get('fired_by') or []) or '(no daemon fired)', str(e.get('case_source', ''))[:70]))
    L.append('')
    pre_w = [wr for wr in out['writes'] if wr.get('_preface')]; case_w = [wr for wr in out['writes'] if not wr.get('_preface')]
    L.append("THE PREFACE'S WRITES (%d — the entry into the land, Joshua 4:19, and what the land's laws wrote on it; the same in every case):" % len(pre_w))
    for wr in pre_w:
        L.append('  %-24s on %-28s = %s   by %s' % (wr['effect'], wr['subject'], str(wr.get('value'))[:80], wr.get('written_by')))
    L.append('')
    L.append("THE CASE'S WRITES (%d):" % len(case_w))
    for wr in case_w:
        L.append('  %-24s on %-28s = %s' % (wr['effect'], wr['subject'], str(wr.get('value'))[:110]))
        L.append('      by %s — %s' % (wr.get('written_by'), str(wr.get('source_law', ''))[:230]))
    L.append('')
    L.append('TIMERS SET (%d):' % len(out['timers']))
    for t in out['timers']:
        L.append('  %-24s on %-28s due day %s = %s' % (t['effect'], t['subject'], t.get('due'), str(t.get('value'))[:90]))
    L.append('')
    L.append('CLOSES (%d):' % len(out['closes']))
    for c in out['closes']:
        L.append('  %s on %s (entry seq %s, written day %s by %s) closed by: %s' % (c['effect'], c['subject'], c.get('entry_seq'), c.get('written_day'), c.get('written_by'), str(c.get('note'))[:120]))
    L.append('')
    L.append('DAEMONS THAT SKIPPED (not in force at the fork — the `standing` setting asks only for the institution):')
    for d, s in out['skips'].items():
        L.append('  %-26s %s needs %-24s %d time(s) on %s' % (d, s['why'], s['needs'], s['n'], ', '.join(s['kinds'])))
    L.append('')
    L.append('THE LEDGERS AFTER THE CASE (every entity the case touched; the Torah\'s own entries first):')
    for tok, led in out['ledgers_after'].items():
        L.append('  %s (%d entries):' % (tok, len(led)))
        for e in led:
            L.append('     %s%-24s = %-60s by %-24s day %s%s' % ('OPEN ' if e.get('open') else '     ', e['effect'], str(e.get('value'))[:60], e.get('written_by'), e.get('day'), ('  CLOSED BY ' + str(e.get('closed_by'))[:60]) if e.get('closed_by') else ''))
    L.append('')
    L.append('the appended segment: %s (%d lines; its chain continues from the base\'s at the fork)' % (out['segment'], out['segment_lines']))
    return '\n'.join(L) + '\n'


def grade():
    with contextlib.redirect_stdout(io.StringIO()):
        import cold_run_sequence as CS
    reg = CS.registry_map()
    pre, cases = load_cases()
    rows = []; totals = collections.Counter(); hyps = collections.Counter(); texts = collections.Counter(); preds = collections.Counter()
    for case in cases:
        name = case['case']
        p = os.path.join(PRINTS, name + '.json')
        if not os.path.exists(p):
            raise SystemExit('GRADE: no print for %s — run first' % name)
        out = json.load(open(p, encoding='utf-8'))
        writes = [wr for wr in out['writes'] if not wr.get('_preface')]     # the preface's writes (the entry into the land) are the same in every case and are not the case's
        def on(entity):
            ids = {entity, reg.get(entity, entity)}
            return [wr for wr in writes if wr['subject'] in ids or reg.get(wr['subject'], wr['subject']) in ids]
        rows.append('CASE %s — %s' % (name, case['title'][:110]))
        sv = case.get('sealed_verdict') or {}
        tr = case.get('text_report') or {}
        if tr:   # a BLIND case (2026-10-10): no teacher names the episode; the book's own report, typed after the print existed, is the check
            rows.append('  no teacher — a blind case; the book\'s own report: %s' % (tr.get('report') or '(NOT FILLED — the expectations below are empty)'))
        else:
            rows.append('  the sealed verdict: %s' % (sv.get('verdict') or '(NOT SEALED — the expectations below are empty)'))
            rows.append('  teacher rows: %s' % (', '.join(sv.get('teacher_rows') or []) or '(none)'))
        covered = set()
        leds = out.get('ledgers_after') or {}
        for e in case.get('expect') or []:
            mine = on(e['entity'])
            led = leds.get(e['entity']) or leds.get(reg.get(e['entity'], e['entity'])) or []
            hits = [wr for wr in mine if wr['effect'] == e['effect'] and (e.get('value') is None or str(wr.get('value')) == str(e['value']) or str(e['value']) in str(wr.get('value')))]
            for wr in hits:
                covered.add(id(wr))
            # the four shapes of an expectation (2026-10-09): a WRITE present or absent; a ledger entry CLOSED by the case (the receipt of a debit the
            # Torah left open); the count of OPEN entries of an effect after the case; a COVERAGE GAP — the text's act has no registered kind, so the
            # engine could not be asked: SILENCE by construction, counted as silence, never as a miss
            if e.get('coverage_gap'):
                g = 'SILENCE'; shape = 'no registered kind for the act'
            elif 'closed' in e:
                entries = [x for x in led if x.get('effect') == e['effect']]
                closed = [x for x in entries if x.get('closed_by')]
                g = 'HIT' if bool(closed) == bool(e['closed']) else ('MISS' if entries else 'SILENCE'); shape = 'CLOSED' if e['closed'] else 'NOT CLOSED'
            elif 'open_count' in e:
                n_open = sum(1 for x in led if x.get('effect') == e['effect'] and x.get('open'))
                g = 'HIT' if n_open == e['open_count'] else 'MISS'; shape = 'OPEN x%d (the engine: x%d)' % (e['open_count'], n_open)
            elif e.get('present'):
                g = 'HIT' if hits else ('SILENCE' if not mine else 'MISS'); shape = 'PRESENT'
            else:
                g = 'HIT' if not hits else 'MISS'; shape = 'ABSENT'
            if e.get('hypothesis'):
                hyps[g] += 1; tag = 'HYPOTHESIS %s' % g        # OUR pairing, no teacher (the link law): reported apart, never in the totals
            elif e.get('text_reported'):
                texts[g] += 1; tag = 'TEXT %s' % g             # a blind case: the book itself reports the outcome — graded apart from the teacher-named totals
            elif e.get('prediction'):
                preds[g] += 1; tag = 'PREDICTION %s' % g       # the engine's write where the book reports nothing: listed, never graded
            else:
                totals[g] += 1; tag = g
            rows.append('  %-16s %s %s on %s%s — %s' % (tag, e['effect'], shape, e['entity'], (' = %s' % e['value']) if e.get('value') is not None else '', e.get('note', '')))
            if g != 'HIT':
                rows.append('           the engine wrote on %s: %s' % (e['entity'], [(wr['effect'], str(wr.get('value'))[:50], wr.get('written_by')) for wr in mine] or 'nothing'))
        extra = [wr for wr in writes if id(wr) not in covered]
        if extra:
            rows.append('  UNGRADED writes (the text reports neither way, or no expectation named them):')
            for wr in extra:
                rows.append('           %s on %s = %s by %s' % (wr['effect'], wr['subject'], str(wr.get('value'))[:70], wr.get('written_by')))
        rows.append('')
    rows.append('TOTALS (teacher-named expectations): %s' % ', '.join('%s %d' % (k, totals[k]) for k in ('HIT', 'MISS', 'SILENCE')))
    rows.append('HYPOTHESES (our own pairings, no teacher — apart from the totals): %s' % ', '.join('%s %d' % (k, hyps[k]) for k in ('HIT', 'MISS', 'SILENCE')))
    rows.append('TEXT-REPORTED (blind cases — the book\'s own report is the check, no teacher): %s' % ', '.join('%s %d' % (k, texts[k]) for k in ('HIT', 'MISS', 'SILENCE')))
    rows.append('PREDICTIONS (the engine wrote where the book reports nothing — listed, not graded): %d' % sum(preds.values()))
    text = 'THE %s GRADED (%s) — HIT / MISS / SILENCE per expectation; a miss is evidence, never a retype\n\n' % (SET.upper(), DAY) + '\n'.join(rows) + '\n'
    path = os.path.join(PRINTS, 'grades_%s%s.txt' % ('' if SET == 'pilot' else SET + '_', DAY))
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    print(text)
    print('written: %s' % os.path.relpath(path, _ROOT))


if __name__ == '__main__':
    if '--run' in sys.argv:
        run()
    elif '--grade' in sys.argv:
        grade()
    else:
        print(__doc__)

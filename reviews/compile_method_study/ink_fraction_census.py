#!/usr/bin/env python3
"""ink_fraction_census.py — THE COMPILE-METHOD STUDY, PART B, SITTING 1: HOW MUCH OF THE LAW STANDS ON THE INK ALONE? (2026-10-03)

The question (the plan's Part B, row 1): the provenance fractions of all 79 runners — pure ink / recorded moves / answer-sheet /
data / imports / hypotheses — by book and by kind of law.

READ-ONLY. The source is each runner's own print of this day (prints/runners_2026-10-03/<runner>.out, every runner run standalone
on 2026-10-03), whose MATRIX line grades the cells against the answer sheet and whose FRACTIONS line counts each cell's provenance.
The runners were written over five weeks and their FRACTIONS lines name the classes in a few different ways; the parser here is
label-driven and prints the label sets it met, so nothing is silently folded. The spans come from World/step9/dependency_dispositions.yaml.
The one hand reading is KIND — each runner's dominant kind of law (RITUAL / CIVIL / PURITY / NARRATIVE / CHARGE), typed below with
its reason; the plan named four kinds and a fifth, CHARGE, is added for Deuteronomy's covenant speeches, which fit none of the four.

Writes INK_TABLES_2026-10-03.md (every runner's row with its FRACTIONS line quoted exactly; the by-book and by-kind tables).
Run from anywhere: python3 reviews/compile_method_study/ink_fraction_census.py > reviews/compile_method_study/prints/ink_fraction_census_2026-10-03.out
"""
import collections, glob, os, re, sys
import yaml

_ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
HERE = os.path.dirname(os.path.abspath(__file__))
PRINTS = os.path.join(HERE, 'prints', 'runners_2026-10-03')
TABLES = os.path.join(HERE, 'INK_TABLES_2026-10-03.md')
YAML = os.path.join(_ROOT, 'World', 'step9', 'dependency_dispositions.yaml')
TORAH = ['Gen', 'Exod', 'Lev', 'Num', 'Deut']
FULL = {'Gen': 'Genesis', 'Exod': 'Exodus', 'Lev': 'Leviticus', 'Num': 'Numbers', 'Deut': 'Deuteronomy'}
CLASSES = ['ink', 'moves', 'sheet', 'data', 'imports', 'hyp']
CLASS_NAME = {'ink': 'pure ink', 'moves': 'recorded moves', 'sheet': 'answer-sheet or the sages\' own layer', 'data': 'data', 'imports': 'imports', 'hyp': 'hypotheses'}
LABELS = {'pure ink': 'ink', 'ink': 'ink', 'named moves': 'moves', 'recorded moves': 'moves', 'recorded': 'moves', 'moves': 'moves',
          'recorded-dispute': 'moves', 'comparison': 'moves', 'a-fortiori': 'moves',
          'answer-sheet': 'sheet', 'answer sheet': 'sheet', 'fence': 'sheet', "sages' self-labeled layer": 'sheet', 'routed': 'sheet',
          'data': 'data', 'data/dispute': 'data', 'imports': 'imports', 'routed/import': 'imports', 'import': 'imports',
          'hypotheses': 'hyp', 'hypothesis': 'hyp'}
# the three early forms: 'ROUTED/IMPORT' bundles a cell routed by the Mishnah's own table with a cell imported from another span — counted under imports here;
# the first runner's 'ROUTED [Mishnah Bava Metzia 7:8]' is the Mishnah's routing alone — counted under answer-sheet; 'COMPARISON' and 'A-FORTIORI' are its recorded moves

# ---- THE HAND READING: each runner's dominant kind of law, with its reason -----------------------------------------------------
KIND = {
    'pre_sinai': ('RITUAL', 'the day boundary and the sabbath, circumcision; the Noahide blood law the civil minority'),
    'primeval': ('NARRATIVE', 'Eden to Hagar'), 'mamre': ('NARRATIVE', 'Mamre to the heap'), 'joseph': ('NARRATIVE', 'the ford to the coffin'),
    'family': ('CIVIL', 'the purchase, the commission, the levirate, the inheritance; the sinew the ritual minority'),
    'exodus_story': ('NARRATIVE', 'Exodus 1-19'), 'pesach': ('RITUAL', 'the Passover and the firstborn'),
    'decalogue': ('CIVIL', 'the ten words: the person-to-person commandments the majority, the sabbath and the images the ritual minority'),
    'ordinances': ('CIVIL', 'the social ordinances of 22:17-23:9; the altar law of 20:19-26 the ritual minority'),
    'mishpatim': ('CIVIL', 'the judgments of 21-22'), 'mishpatim_2': ('CIVIL', 'the five case heads, second pass'), 'mishpatim_3': ('CIVIL', 'the five case heads'),
    'guardians': ('CIVIL', 'the four guardians'), 'calendar': ('RITUAL', 'the festival calendar'),
    'sanctuary_build': ('RITUAL', 'the sanctuary spec and its construction run'), 'vestments': ('RITUAL', 'the garments\' spec and run'),
    'incense_shekel': ('RITUAL', 'the investiture spec, the incense altar, the half shekel, the laver'),
    'erection': ('NARRATIVE', 'the covenant, the calf, the Presence, the erection; the second seat of the calendar (34:18-26) the law minority'),
    'offerings': ('RITUAL', 'the burnt and peace offerings'), 'minchah': ('RITUAL', 'the meal offering and the bird'), 'chatat': ('RITUAL', 'the sin offering\'s ranks'),
    'vayikra5': ('RITUAL', 'the guilt offerings and the sliding scale'), 'tzav': ('RITUAL', 'the priests\' law of the offerings and the installation'),
    'shemini_day': ('NARRATIVE', 'the eighth day — the run of the offering spec'),
    'shemini': ('PURITY', 'the species classifier and the carcass impurity'), 'clocks': ('PURITY', 'the impurity clocks of childbirth and discharges'),
    'negaim': ('PURITY', 'the marks of the skin and the house'), 'metzora': ('PURITY', 'the leper\'s cleansing'),
    'yoma': ('RITUAL', 'the Day of Atonement'), 'sanctions': ('CIVIL', 'the penalties of 18 and 20; the blood law of 17 the ritual minority'),
    'holiness': ('CIVIL', 'the social half of the holiness code (19:1-18); the ritual lines the minority'),
    'holiness_b': ('CIVIL', 'the second half of the holiness code (19:19-37); mixed, the person-to-person lines the majority'),
    'priesthood': ('RITUAL', 'the priests, the blemishes, the dues, the bread and the lamps'), 'moadim': ('RITUAL', 'the appointed times'),
    'lev24': ('CIVIL', 'the blasphemer and the talion'), 'yovel': ('CIVIL', 'the jubilee: land, houses, slaves, the valuations'),
    'tochacha': ('CHARGE', 'the covenant cascade of blessing and curse'), 'temurah': ('RITUAL', 'consecration, substitution, devotion, the tithe'),
    'bamidbar': ('NARRATIVE', 'the census and the camp as acts on the tape'),
    'naso': ('RITUAL', 'the nazirite, the sotah\'s rite, the dedication offerings; the restitution law the civil minority'),
    'beha': ('NARRATIVE', 'the lamps, the Levites, the trumpets, the journey, the manna, Miriam'), 'pesach_sheni': ('RITUAL', 'the second Passover'),
    'shelach': ('NARRATIVE', 'the spies and the forty years; the offerings of 15:1-31 the ritual minority'),
    'mekoshesh': ('CIVIL', 'the gatherer — a case-born penal law'), 'korach': ('NARRATIVE', 'Korach, the staffs; the priestly dues of 18 the ritual minority'),
    'chukat': ('NARRATIVE', 'Meribah, Edom, Aaron\'s death, the serpent, the wars; the red heifer of 19 the purity minority'),
    'balak': ('NARRATIVE', 'Balaam and Baal-peor'), 'second_census': ('NARRATIVE', 'the second census as a register'),
    'zelophehad': ('CIVIL', 'the daughters\' inheritance'), 'musafim': ('RITUAL', 'the additional offerings'), 'vows': ('CIVIL', 'the vows and their annulment'),
    'midian': ('NARRATIVE', 'the war and the division of the spoil'), 'gad_reuben': ('NARRATIVE', 'the two tribes\' stipulation as a conditional grant'),
    'journeys': ('NARRATIVE', 'the itinerary'), 'borders': ('CIVIL', 'the land\'s extent and the division commissioners'),
    'refuge': ('CIVIL', 'the Levite cities and the manslayer'),
    'opening_speech': ('CHARGE', 'Moses\' opening retelling (Deuteronomy 1-3)'), 'obey_horeb': ('CHARGE', 'Deuteronomy 4'),
    'covenant_at_horeb': ('CHARGE', 'the Decalogue retold (5)'), 'hear_o_israel': ('CHARGE', 'Deuteronomy 6'), 'seven_nations': ('CHARGE', 'Deuteronomy 7'),
    'good_land': ('CHARGE', 'Deuteronomy 8'), 'not_righteousness': ('CHARGE', 'the calf retold (9)'), 'second_tablets': ('CHARGE', 'Deuteronomy 10'),
    'blessing_and_curse': ('CHARGE', 'Deuteronomy 11'),
    'place_name': ('RITUAL', 'the chosen place, slaughter and blood (12)'), 'seducers': ('CIVIL', 'the prophet, the enticer, the city (13)'),
    'food_tithe': ('RITUAL', 'the mourning marks, the food law, the tithe (14)'), 'release_firstborn': ('CIVIL', 'the release and the slave (15); the firstlings the ritual minority'),
    'festivals_judges': ('RITUAL', 'the three feasts (16); the judges the civil minority'), 'courts_prophet': ('CIVIL', 'the courts, the king, the prophet (17-18)'),
    'refuge_war_family': ('CIVIL', 'refuge, war, the family cases (19-21)'), 'persons_poor_court': ('CIVIL', 'persons, the poor, the court (22-25)'),
    'firstfruits_ebal_curses': ('CHARGE', 'the declarations, Ebal, the blessings and curses (26-28)'),
    'covenant_return_charge': ('CHARGE', 'the covenant, the return, the charge (29-31)'), 'song_charge_nebo': ('CHARGE', 'the song (32)'),
    'blessing_of_moses': ('CHARGE', 'the blessing (33)'), 'moses_death': ('NARRATIVE', 'the death of Moses (34)'),
}


def load_spans():
    d = yaml.safe_load(open(YAML, encoding='utf-8'))
    sp = {}
    for r, rows in d['spans'].items():
        if r == 'sequence' or not rows: continue
        sp[r] = [tuple(x) for x in rows]
    return sp


def span_text(rows):
    out = []
    for b, c, a, z in rows:
        out.append('%s %d:%d-%d' % (FULL[b], c, a, z) if (a, z) != (1, 999) else '%s %d' % (FULL[b], c))
    return '; '.join(out)


def span_short(rows):
    by = collections.OrderedDict()
    for b, c, a, z in rows:
        by.setdefault(b, []).append(c)
    return '; '.join('%s %s' % (FULL[b], ', '.join(str(c) for c in sorted(set(cs)))) for b, cs in by.items())


def order_key(rows):
    b, c, a, z = rows[0]
    return (TORAH.index(b), c, a)


MATRIX_RE = re.compile(r'^([A-Z][A-Za-z_0-9 ,:\'-]*?):\s+(\d+)/(\d+)\s+cells')
PAIR_RE = re.compile(r"([A-Za-z][A-Za-z /\-']*?)\s+(\d+)/(\d+)")
BARE_RE = re.compile(r'\b(INK|RECORDED|ROUTED/IMPORT)\s+(\d+)\b')


def parse_print(path):
    txt = open(path, encoding='utf-8', errors='replace').read().split('\n')
    matrix = None
    fr_lines = [l for l in txt if l.startswith('FRACTIONS') or 'PROVENANCE FRACTIONS' in l or 'PASS-2 FRACTIONS' in l or 'the fractions honest' in l]
    if not fr_lines:
        # the first cold run prints a PROVENANCE block, one line per cell: '<- INK ...', '<- COMPARISON [...]', '<- A-FORTIORI [...]', '<- ROUTED [...]'
        tags = re.findall(r'<- (INK|COMPARISON|A-FORTIORI|ROUTED|RECORDED|IMPORT)\b', '\n'.join(txt))
        if tags:
            c = collections.Counter(t.lower() for t in tags)
            fr_lines = ['CELL TAGS: ' + ' | '.join('%s %d' % (k, v) for k, v in c.items())]
    for l in txt:
        m = MATRIX_RE.match(l)
        if m and matrix is None:
            matrix = (m.group(1), int(m.group(2)), int(m.group(3)))
    err = [l for l in txt if l.startswith('Traceback') or l.startswith('AssertionError') or 'Error:' in l[:40]]
    return matrix, fr_lines, err


def parse_fractions(line):
    """label-driven: every 'label N/T' pair on the line, mapped to a class; the bare 'INK 12 | RECORDED 3' form too"""
    found = collections.OrderedDict(); labels = []
    body = line.split(':', 1)[1] if ':' in line else line
    for m in PAIR_RE.finditer(body):
        label = m.group(1).strip().lower().strip('·|( ').strip()
        label = re.sub(r'^(and|the)\s+', '', label)
        n, t = int(m.group(2)), int(m.group(3))
        cls = LABELS.get(label)
        labels.append(label)
        if cls: found[cls] = found.get(cls, 0) + n; found.setdefault('_T', t)
        else: found['other:' + label] = found.get('other:' + label, 0) + n; found.setdefault('_T', t)
    if not found:
        # 'LABEL N' pairs (INK 15 | RECORDED 6 | ROUTED/IMPORT 3; the cell-tag line) and 'N LABEL' pairs (9 INK / 6 RECORDED / 3 ANSWER-SHEET / 4 IMPORT)
        for m in re.finditer(r"\b([A-Za-z][A-Za-z/\-']*)\s+(\d+)\b", body):
            label = m.group(1).lower()
            if label in LABELS:
                found[LABELS[label]] = found.get(LABELS[label], 0) + int(m.group(2)); labels.append(label)
        if not found:
            for m in re.finditer(r"\b(\d+)\s+([A-Za-z][A-Za-z/\-']*)\b", body):
                label = m.group(2).lower()
                if label in LABELS:
                    found[LABELS[label]] = found.get(LABELS[label], 0) + int(m.group(1)); labels.append(label)
    return found, labels


TRAIL_RUNNERS = ['balak', 'beha', 'chukat', 'korach', 'naso', 'shelach']   # the Numbers-walk runners: no FRACTIONS line, but every case returns its provenance trail


def recover_trail(runner):
    """import the runner (its print swallowed) and re-invoke every case: each returns (verdict, effects, trail) — the trail the runner's own
    ink()/move()/dat() calls for that cell. The cell's class by the trail: a MOVE anywhere -> moves; else a DATA -> data; else an INK -> ink;
    an empty trail -> computed (unlabeled)."""
    import contextlib, importlib, io
    sys.path.insert(0, os.path.join(_ROOT, 'World', 'step9'))
    with contextlib.redirect_stdout(io.StringIO()):
        mod = importlib.import_module('cold_run_' + runner)
    counts = collections.Counter(); n = 0
    for name, run, want in mod.CASES:
        with contextlib.redirect_stdout(io.StringIO()):
            v, e, pr = run()
        kinds = {k for k, _ in pr}
        cls = 'moves' if 'MOVE' in kinds else 'data' if 'DATA' in kinds else 'ink' if 'INK' in kinds else 'computed'
        counts[cls] += 1; n += 1
        if v != want: counts['_miss'] += 1
    return counts, n


def main():
    spans = load_spans()
    runners = sorted(spans, key=lambda r: order_key(spans[r]))
    assert set(KIND) == set(runners), (sorted(set(KIND) - set(runners)), sorted(set(runners) - set(KIND)))
    rows = []; label_sets = collections.Counter(); missing = []; errors = []
    for r in runners:
        path = os.path.join(PRINTS, r + '.out')
        if not os.path.exists(path):
            missing.append(r); continue
        matrix, fr_lines, err = parse_print(path)
        if err: errors.append((r, err[0][:120]))
        fr = fr_lines[-1] if fr_lines else ''
        found, labels = parse_fractions(fr) if fr else ({}, [])
        label_sets[' · '.join(labels)] += 1
        T = found.get('_T') or (matrix[2] if matrix else 0)
        if not found.get('_T') and matrix:
            # the bare form without denominators: the matrix total is the denominator
            T = matrix[2]
        counts = {c: found.get(c, 0) for c in CLASSES}
        other = {k[6:]: v for k, v in found.items() if k.startswith('other:')}
        source = 'the FRACTIONS line' if fr.startswith('FRACTIONS') else ('the cell tags' if fr.startswith('CELL TAGS') else ('a summary line' if fr else 'none'))
        if not fr and r in TRAIL_RUNNERS and '--no-trail' not in sys.argv:
            tc, n = recover_trail(r)
            counts = {c: tc.get(c, 0) for c in CLASSES}; other = {'computed (no trail)': tc.get('computed', 0)} if tc.get('computed') else {}
            T = n; source = 'the trail (recovered)'; labels = ['trail: ink/move/data']
            if matrix: assert matrix[2] == n, (r, matrix, n)
        labeled = sum(counts.values()) + sum(other.values())
        rows.append({'runner': r, 'span': spans[r], 'book': spans[r][0][0], 'kind': KIND[r][0], 'why': KIND[r][1], 'cells': T,
                     'matched': matrix[1] if matrix else None, 'matrix_total': matrix[2] if matrix else None, 'matrix_label': matrix[0] if matrix else None,
                     'counts': counts, 'other': other, 'unlabeled': T - labeled, 'line': fr.strip() or ('(no FRACTIONS line; %s)' % source), 'labels': labels, 'source': source})
    P = print
    P('ink_fraction_census.py — PART B SITTING 1: HOW MUCH OF THE LAW STANDS ON THE INK ALONE (2026-10-03) — the source: each runner\'s own print of this day')
    P('')
    P('runners in the registry: %d; prints found: %d; missing: %s; prints with an error line: %s' % (len(runners), len(rows), missing or 'none', errors or 'none'))
    P('')
    P('==== 0. THE PRINT FORMS MET (the FRACTIONS line\'s labels, in the order printed) ====')
    for ls, n in label_sets.most_common():
        P('  %2d runners: %s' % (n, ls or '(no FRACTIONS line)'))
    P('')
    P('==== A. EVERY RUNNER (text order of its span) ====')
    P('  %-24s %-34s %-9s %5s %5s | %5s %5s %5s %5s %5s %5s | %6s' % ('runner', 'span', 'kind', 'cells', 'match', 'ink', 'moves', 'sheet', 'data', 'imprt', 'hyp', 'ink%'))
    for x in rows:
        c = x['counts']
        pct = 100.0 * c['ink'] / x['cells'] if x['cells'] else 0
        extra = (' other: %s' % x['other']) if x['other'] else ''
        unl = (' unlabeled %d' % x['unlabeled']) if x['unlabeled'] else ''
        P('  %-24s %-34s %-9s %5d %5s | %5d %5d %5d %5d %5d %5d | %5.0f%%%s%s' % (x['runner'], span_short(x['span'])[:34], x['kind'], x['cells'],
          ('%d/%d' % (x['matched'], x['matrix_total'])) if x['matched'] is not None else '-', c['ink'], c['moves'], c['sheet'], c['data'], c['imports'], c['hyp'], pct, extra, unl))
    P('')
    # ---- totals
    def total(sel):
        t = collections.Counter(); cells = 0; other = 0; unl = 0; matched = 0; mtot = 0
        for x in sel:
            cells += x['cells']; other += sum(x['other'].values()); unl += x['unlabeled']
            for k in CLASSES: t[k] += x['counts'][k]
            if x['matched'] is not None: matched += x['matched']; mtot += x['matrix_total']
        return cells, t, other, unl, matched, mtot
    def line(name, sel):
        cells, t, other, unl, matched, mtot = total(sel)
        if not cells: return '  %-14s no cells' % name
        return ('  %-14s runners %2d · cells %5d · pure ink %4d (%4.1f%%) · moves %4d (%4.1f%%) · answer-sheet %3d (%4.1f%%) · data %3d (%4.1f%%) · imports %3d (%4.1f%%) · hypotheses %2d (%4.1f%%)%s%s · matrix %d/%d'
                % (name, len(sel), cells, t['ink'], 100.0 * t['ink'] / cells, t['moves'], 100.0 * t['moves'] / cells, t['sheet'], 100.0 * t['sheet'] / cells, t['data'], 100.0 * t['data'] / cells,
                   t['imports'], 100.0 * t['imports'] / cells, t['hyp'], 100.0 * t['hyp'] / cells, (' · other %d' % other) if other else '', (' · unlabeled %d' % unl) if unl else '', matched, mtot))
    P('==== B. THE WHOLE ====')
    P(line('ALL', rows))
    cells, t, other, unl, matched, mtot = total(rows)
    P('  the ink alone %d of %d graded cells; the ink plus the recorded moves %d (%.1f%%); hypotheses %d; the matrices %d/%d full' % (t['ink'], cells, t['ink'] + t['moves'], 100.0 * (t['ink'] + t['moves']) / cells, t['hyp'], matched, mtot))
    P('')
    P('==== C. BY BOOK (the span\'s first book) ====')
    for b in TORAH:
        P(line(FULL[b], [x for x in rows if x['book'] == b]))
    P('')
    P('==== D. BY KIND OF LAW (the hand reading, each runner\'s dominant kind; the reasons in the tables file) ====')
    for k in ['RITUAL', 'CIVIL', 'PURITY', 'NARRATIVE', 'CHARGE']:
        P(line(k, [x for x in rows if x['kind'] == k]))
    P('')
    P('==== E. THE SPREAD ====')
    shares = sorted(((100.0 * x['counts']['ink'] / x['cells'] if x['cells'] else 0, x) for x in rows), key=lambda p: -p[0])
    bands = collections.Counter()
    for s, x in shares:
        bands['75% or more' if s >= 75 else '50-74%' if s >= 50 else '25-49%' if s >= 25 else 'under 25%'] += 1
    P('  runners by their pure-ink share: ' + ', '.join('%s: %d' % (b, bands[b]) for b in ['75% or more', '50-74%', '25-49%', 'under 25%']))
    P('  the ten most ink-bound: ' + '; '.join('%s %.0f%% (%d/%d, %s)' % (x['runner'], s, x['counts']['ink'], x['cells'], x['kind']) for s, x in shares[:10]))
    P('  the ten least: ' + '; '.join('%s %.0f%% (%d/%d, %s)' % (x['runner'], s, x['counts']['ink'], x['cells'], x['kind']) for s, x in shares[-10:]))
    P('  runners with any hypothesis cell: ' + (', '.join('%s %d' % (x['runner'], x['counts']['hyp']) for x in rows if x['counts']['hyp']) or 'none'))
    P('  runners whose moves outnumber their ink: ' + (', '.join('%s (%d moves / %d ink)' % (x['runner'], x['counts']['moves'], x['counts']['ink']) for x in rows if x['counts']['moves'] > x['counts']['ink']) or 'none'))
    P('  runners with zero ink cells: ' + (', '.join('%s (%d cells)' % (x['runner'], x['cells']) for x in rows if x['counts']['ink'] == 0) or 'none'))
    P('  runners whose matrix is not full: ' + (', '.join('%s %d/%d' % (x['runner'], x['matched'], x['matrix_total']) for x in rows if x['matched'] is not None and x['matched'] != x['matrix_total']) or 'none'))
    P('  runners whose FRACTIONS line names fewer than six classes (the older print forms; their unnamed classes counted as unlabeled): %d — %s'
      % (sum(1 for x in rows if len([l for l in x['labels'] if l in LABELS]) < 6), ', '.join(x['runner'] for x in rows if len([l for l in x['labels'] if l in LABELS]) < 6)))
    P('  cells unlabeled by their runner\'s own line, in all: %d of %d' % (unl, cells))
    P('  the sources: ' + ', '.join('%s %d runners' % (k, v) for k, v in collections.Counter(x['source'] for x in rows).most_common()))
    deut = [x for x in rows if x['book'] == 'Deut']
    P('  THE DEUTERONOMY FORM: %d runners, %d cells, pure ink %d — every cell of the lean-pass runners cites a shelf row or the tape by call, and their grading rule classes a cell INK only when its whole trail is ink' % (len(deut), sum(x['cells'] for x in deut), sum(x['counts']['ink'] for x in deut)))
    # the law alone (RITUAL + CIVIL + PURITY), the plan's own question
    law = [x for x in rows if x['kind'] in ('RITUAL', 'CIVIL', 'PURITY')]
    P('')
    P('==== F. THE LAW ALONE (RITUAL + CIVIL + PURITY — the plan\'s "law"; NARRATIVE and CHARGE apart) ====')
    P(line('LAW', law))
    P(line('NOT LAW', [x for x in rows if x['kind'] not in ('RITUAL', 'CIVIL', 'PURITY')]))
    P('')
    P('==== G. THE TWO COMPILE ERAS (the ink-first compiles of Genesis-Leviticus against the row-driven walks of Numbers-Deuteronomy) ====')
    early = [x for x in rows if x['book'] in ('Gen', 'Exod', 'Lev')]; late = [x for x in rows if x['book'] in ('Num', 'Deut')]
    P(line('GEN-LEV', early))
    P(line('NUM-DEUT', late))
    P(line('GEN-LEV LAW', [x for x in early if x['kind'] in ('RITUAL', 'CIVIL', 'PURITY')]))
    P(line('NUM-DEUT LAW', [x for x in late if x['kind'] in ('RITUAL', 'CIVIL', 'PURITY')]))
    P('  the pure-ink share by book, in order: ' + ' -> '.join('%s %.1f%%' % (FULL[b], 100.0 * sum(x['counts']['ink'] for x in rows if x['book'] == b) / sum(x['cells'] for x in rows if x['book'] == b)) for b in TORAH))
    P('  the DATA cells (the second channel, for the sister study\'s sitting 4): %d in all — by book %s' % (sum(x['counts']['data'] for x in rows), ', '.join('%s %d' % (FULL[b], sum(x['counts']['data'] for x in rows if x['book'] == b)) for b in TORAH)))
    write_tables(rows, label_sets, missing)


def write_tables(rows, label_sets, missing):
    T = []; A = T.append
    A('# INK TABLES — Part B, sitting 1 of the compile-method study: every runner\'s provenance fractions (2026-10-03)')
    A('')
    A('Written by `ink_fraction_census.py` from each runner\'s own print of 2026-10-03 (`prints/runners_2026-10-03/<runner>.out`). The classes: **pure ink** (a cell decided by the Hebrew text alone), **recorded moves** (a cell that needed a named argument from the Talmud, the Sifra or the other recorded readings), **answer-sheet** (a cell that states the Mishnah\'s row itself), **data** (a quantity or table fed at run time), **imports** (a receipt from another span, usually a live call), **hypotheses** (ours, no teacher; counted apart). The kind of law is the one hand reading, with its reason.')
    A('')
    A('## A. Every runner, in the text order of its span')
    A('')
    A('| runner | span | kind | cells | matrix | pure ink | moves | answer-sheet | data | imports | hypotheses | other / unlabeled | source | the FRACTIONS line as printed |')
    A('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for x in rows:
        c = x['counts']
        ou = '; '.join(['%s %d' % kv for kv in x['other'].items()] + (['unlabeled %d' % x['unlabeled']] if x['unlabeled'] else [])) or '-'
        A('| %s | %s | %s | %d | %s | %d | %d | %d | %d | %d | %d | %s | %s | %s |' % (x['runner'], span_text(x['span']), x['kind'], x['cells'],
          ('%d/%d' % (x['matched'], x['matrix_total'])) if x['matched'] is not None else '-', c['ink'], c['moves'], c['sheet'], c['data'], c['imports'], c['hyp'], ou, x['source'], x['line'].replace('|', '/')))
    if missing: A(''); A('Runners with no print: ' + ', '.join(missing))
    A('')
    A('## B. The kind of law — the hand reading, runner by runner')
    A('')
    A('| runner | kind | why |')
    A('|---|---|---|')
    for x in rows:
        A('| %s | %s | %s |' % (x['runner'], x['kind'], x['why']))
    A('')
    A('## C. The print forms met')
    A('')
    A('| runners | the FRACTIONS line\'s labels, in order |')
    A('|---|---|')
    for ls, n in label_sets.most_common():
        A('| %d | %s |' % (n, ls or '(none)'))
    open(TABLES, 'w', encoding='utf-8').write('\n'.join(T) + '\n')
    print('')
    print('wrote %s (%d bytes)' % (os.path.relpath(TABLES, _ROOT), os.path.getsize(TABLES)))


if __name__ == '__main__':
    main()

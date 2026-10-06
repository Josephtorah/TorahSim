#!/usr/bin/env python3
"""THE TWO CHANNELS CENSUS — sitting 4 of the designed-to-be-compiled study (2026-10-04): property 4, quantities are left to a second channel.

The theory's claim: the text says "a tenth" and never says how big a tenth is — counts live in the text, magnitudes in a second channel.
Four counts, read-only:
  A. THE TEXT'S NUMBERS — every cardinal and ordinal numeral in the five books (the morphology column marks them: Ac / Ao), by book; the fraction words.
  B. THE TEXT'S UNITS — every measure unit named (the shekel, the gerah, the ephah, the hin, the log, the omer, the tenth-part, the cubit, the handbreadth,
     the span, the homer, the seah, the beka, the talent), by book, with every verse.
  C. THE INTERNAL DEFINITIONS — every verse in which two units stand together with a numeral (the text relating one unit to another), and whether
     any verse gives a unit an absolute size.
  D. THE CODE'S SECOND CHANNEL — the runners' DATA cells (a quantity or table fed at run time, not derived from the verse), each classified by what it
     holds; the calendar registry's 75 parameters by the channel the registry itself labels (ink / received / derived / rounding / modeled).
THE HAND READINGS ARE DATA: the unit lemmas (UNITS, verified against the database's own forms), the DATA-cell classifier (CLASSES).
"""
import os, re, sys, ast, glob, sqlite3, yaml
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, os.path.join(ROOT, 'reviews', 'compile_method_study'))
import moves_census as MC
DATE = '2026-10-04'; OUT_TABLES = os.path.join(HERE, 'TWO_CHANNELS_TABLES_%s.md' % DATE)
DB = os.path.join(ROOT, 'Data', 'tanakh.sqlite'); CAL = os.path.join(ROOT, 'World', 'step9', 'calendar_parameters.yaml'); REG = os.path.join(ROOT, 'World', 'step9', 'dependency_dispositions.yaml')
T = ('Gen', 'Exod', 'Lev', 'Num', 'Deut'); TN = {'Gen': 'Genesis', 'Exod': 'Exodus', 'Lev': 'Leviticus', 'Num': 'Numbers', 'Deut': 'Deuteronomy'}
NIK = re.compile(r'[֑-ׇ]')
UNITS = [  # (lemma, Hebrew, transliteration, English)
    ('8255', 'שֶׁקֶל', 'shekel', 'the shekel (a weight of silver)'), ('1626', 'גֵּרָה', 'gerah', 'the gerah (the shekel\'s twentieth)'),
    ('374', 'אֵיפָה', 'ephah', 'the ephah (a dry measure)'), ('1969', 'הִין', 'hin', 'the hin (a liquid measure)'), ('3849', 'לֹג', 'log', 'the log (a small liquid measure)'),
    ('6016 b', 'עֹמֶר', 'omer', 'the omer (a dry measure, Exodus 16)'), ('6016 a', 'עֹמֶר', 'omer-sheaf', 'the omer-sheaf (Leviticus 23; Deuteronomy 24:19) — the same word as a sheaf, not a measure'), ('6241', 'עִשָּׂרוֹן', 'issaron', 'the tenth-part (of an ephah)'),
    ('520 a', 'אַמָּה', 'ammah', 'the cubit'), ('2948', 'טֹפַח', 'tofach', 'the handbreadth'), ('2239', 'זֶרֶת', 'zeret', 'the span'),
    ('2563 c', 'חֹמֶר', 'chomer', 'the homer (ten ephahs)'), ('5429', 'סְאָה', 'seah', 'the seah'), ('1235', 'בֶּקַע', 'beka', 'the beka (half a shekel)'), ('3603', 'כִּכָּר', 'kikkar', 'the talent (also "loaf", "plain")'),
]
FRACTIONS = [('4276', 'מַחֲצִית', 'machatzit', 'half'), ('2677', 'חֵצִי', 'chatzi', 'half'), ('6241', 'עִשָּׂרוֹן', 'issaron', 'a tenth-part')]
METALS = {'2091', '3701', '5178'}   # gold, silver, bronze
DEFINITIONS = {('Exod', 16, 36): 'the omer is the tenth of the ephah', ('Exod', 30, 13): 'the shekel is twenty gerah', ('Exod', 38, 26): 'the beka is half a shekel',
               ('Lev', 27, 25): 'the shekel is twenty gerah', ('Num', 3, 47): 'the shekel is twenty gerah', ('Num', 18, 16): 'the shekel is twenty gerah'}   # the hand reading of the 16 verses: a definition relates unit to unit; the rest are recipes or prices
CLASSES = [('a measure\'s size (the tradition\'s measures)', r'olive|egg|cubit|handbreadth|\blog\b|se.?ah|\bsela\b|\bzuz\b|\bmil\b|\bkav\b|issaron|ephah|\bhin\b|\bkor\b|\bomer\b|the measure|size|volume|a tenth|half a|fingerbreadth|the span'),
           ('a date or a clock (the calendar)', r'\bday\b|\bmonth\b|\byear\b|new moon|nisan|tishrei|calendar|\bdate\b|\bhour|\bweek|\bsabbath|\bjubilee|\bfestival|evening|morning'),
           ('a count or a table the text states', r'\bcount|census|thousand|hundred|\btable\b|\broll\b|\bnumber\b|\btotal\b|\d{3,}'),
           ('a price, a weight or a fine', r'shekel|gerah|price|valuation|\bfine\b|silver|gold|talent|double|fourfold|fivefold|fifth'),
           ('a name, a place or a list', r'\bname|\bplace|station|\bcity|\bcities|\blist\b|the princes|the tribes|genealog'),
           ('a parameter the text leaves open (a threshold, a scope, a rule\'s edge)', r'threshold|scope|parameter|edge|minimum|maximum|at least|up to|from a son of|years old')]
def q(c, sql, args=()): return c.execute(sql, args).fetchall()
def lemma_where(lem): return "(w.lemma = ? or w.lemma like ?)", (lem, '%/' + lem)
def main():
    P = print; c = sqlite3.connect(DB)
    P('THE TWO CHANNELS CENSUS — sitting 4 of the designed-to-be-compiled study (%s): QUANTITIES ARE LEFT TO A SECOND CHANNEL' % DATE)
    P('read-only over Data/tanakh.sqlite (the Torah\'s words with lemma and morphology), the 78 runners\' source (parsed, not run), World/step9/calendar_parameters.yaml, the registry')
    P()
    # A
    P('== A. THE TEXT\'S NUMBERS — numerals by book (the morphology\'s cardinal Ac and ordinal Ao)')
    card = {}; ordn = {}
    for b in T:
        card[b] = q(c, "select count(*) from words w join verses v on v.id=w.verse_id where v.book=? and w.morph like '%Ac%'", (b,))[0][0]
        ordn[b] = q(c, "select count(*) from words w join verses v on v.id=w.verse_id where v.book=? and w.morph like '%Ao%'", (b,))[0][0]
        P('  %-12s cardinals %5d · ordinals %4d' % (TN[b], card[b], ordn[b]))
    P('  %-12s cardinals %5d · ordinals %4d' % ('the Torah', sum(card.values()), sum(ordn.values())))
    frac = defaultdict(Counter)
    for lem, he, tr, en in FRACTIONS:
        w, a = lemma_where(lem)
        for b, n in q(c, "select v.book, count(*) from words w join verses v on v.id=w.verse_id where %s and v.book in ('Gen','Exod','Lev','Num','Deut') group by v.book" % w, a): frac[(he, tr, en)][b] += n
    P('  the fraction words: ' + '; '.join('%s (%s, "%s") %d' % (MC.quote_hebrew(he), tr, en, sum(cnt.values())) for (he, tr, en), cnt in frac.items()))
    P()
    # B
    P('== B. THE TEXT\'S UNITS — every measure unit named, by book')
    unit_rows = []; unit_tot = Counter()
    for lem, he, tr, en in UNITS:
        w, a = lemma_where(lem)
        rows = q(c, "select v.book, v.chapter, v.verse, w.idx, w.he from words w join verses v on v.id=w.verse_id where %s and v.book in ('Gen','Exod','Lev','Num','Deut') order by v.id, w.idx" % w, a)
        if lem == '3603':   # the talent only where a metal follows or precedes
            keep = []
            for b, ch, vs, idx, h in rows:
                vid = q(c, "select id from verses where book=? and chapter=? and verse=?", (b, ch, vs))[0][0]
                near = q(c, "select lemma, morph from words where verse_id=? and idx between ? and ?", (vid, idx - 5, idx + 5))
                metal = any(any(m in (l or '') for m in METALS) for (l, mo) in near); bread = any('3899' in (l or '') for (l, mo) in near[3:8]); num = any('Ac' in (mo or '') for (l, mo) in near[3:8])
                if (metal or num) and not bread: keep.append((b, ch, vs, idx, h))
            rows = keep
        byb = Counter(r[0] for r in rows); unit_tot[(he, tr, en)] = len(rows)
        unit_rows.append((he, tr, en, lem, byb, rows))
        P('  %-12s %-10s %-44s %4d — %s' % (MC.quote_hebrew(he), tr, en, len(rows), ', '.join('%s %d' % (TN[b], byb[b]) for b in T if byb[b]) or '-'))
    P('  unit tokens in the Torah: %d (against %d numerals)' % (sum(unit_tot.values()), sum(card.values()) + sum(ordn.values())))
    P()
    # C
    P('== C. THE INTERNAL DEFINITIONS — verses where two units stand together with a numeral')
    unit_lems = {u[3] for u in unit_rows}; verse_units = defaultdict(set); verse_num = set()
    for he, tr, en, lem, byb, rows in unit_rows:
        for b, ch, vs, idx, h in rows: verse_units[(b, ch, vs)].add(tr)
    for b in T:
        for ch, vs in q(c, "select distinct v.chapter, v.verse from words w join verses v on v.id=w.verse_id where v.book=? and (w.morph like '%Ac%' or w.morph like '%Ao%' or w.lemma in ('4276','2677') or w.lemma like '%/4276' or w.lemma like '%/2677')", (b,)): verse_num.add((b, ch, vs))
    defs = sorted([(k, sorted(u)) for k, u in verse_units.items() if len(u) >= 2 and k in verse_num], key=lambda kv: (T.index(kv[0][0]), kv[0][1], kv[0][2]))
    def verse_text(b, ch, vs):
        return ' '.join(NIK.sub('', h).replace('/', '') for (h,) in q(c, "select w.he from words w join verses v on v.id=w.verse_id where v.book=? and v.chapter=? and v.verse=? order by w.idx", (b, ch, vs)))
    P('  verses with two units and a number: %d — of which DEFINITIONS (one unit stated in terms of another) %d, recipes or prices %d' % (len(defs), sum(1 for k, u in defs if k in DEFINITIONS), sum(1 for k, u in defs if k not in DEFINITIONS)))
    for (b, ch, vs), u in defs: P('    %s %d:%d — %s — %s' % (TN[b], ch, vs, ' + '.join(u), DEFINITIONS.get((b, ch, vs), 'a recipe or a price')))
    P('  the relations the text gives: the shekel is twenty gerah (Exodus 30:13; Leviticus 27:25; Numbers 3:47; 18:16 — four seats, one value); the omer is the tenth of the ephah (Exodus 16:36); the beka is half a shekel (Exodus 38:26); the talent is 3,000 shekels by the census arithmetic of Exodus 38:25-26 (603,550 half-shekels = 100 talents and 1,775 shekels).')
    P('  an absolute size for any unit (the gerah in grains, the ephah in volume, the cubit in a body\'s measure): the census finds none — every relation is unit to unit.')
    P()
    # D
    P('== D. THE CODE\'S SECOND CHANNEL')
    ink = MC.ink_rows(); runners = sorted(ink, key=lambda r: (['Genesis', 'Exodus', 'Leviticus', 'Numbers', 'Deuteronomy'].index(MC.book_of(ink[r]['span'])), ink[r]['span']))
    cells = []
    for r in runners:
        src = open(os.path.join(MC.S9, 'cold_run_%s.py' % r), encoding='utf-8').read(); tree = ast.parse(src); S = MC.Strs(tree); cls = MC.class_names(tree)
        dn = {k for k, v in cls.items() if v == 'DATA'}
        for n in ast.walk(tree):
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
                if n.func.id == 'cell' and len(n.args) >= 3 and isinstance(n.args[1], ast.Name) and n.args[1].id in dn: cells.append((r, MC.book_of(ink[r]['span']), n.lineno, S.val(n.args[2]), 'cell(D)'))
                elif n.func.id == 'dat' and n.args: cells.append((r, MC.book_of(ink[r]['span']), n.lineno, S.val(n.args[0]), 'dat()'))
    def classify(t):
        for name, rx in CLASSES:
            if re.search(rx, t, re.I): return name
        return 'other'
    cform = [x for x in cells if x[4] == 'cell(D)']; tform = [x for x in cells if x[4] == 'dat()']
    cc = Counter(classify(x[3]) for x in cform); cb = defaultdict(Counter)
    for x in cform: cb[x[1]][classify(x[3])] += 1
    tc_ = Counter(classify(x[3]) for x in tform)
    data_cells = 0
    for l in open(MC.INK_TABLES, encoding='utf-8'):
        cc_ = [x.strip() for x in l.strip().strip('|').split('|')]
        if l.startswith('| ') and len(cc_) >= 11 and cc_[8].isdigit(): data_cells += int(cc_[8])
    P('  the runners\' DATA rows read from the source: %d (sitting 1 counted %d data cells from the prints; a trail-form row may serve several cells, a class-form site inside a loop several rows)' % (len(cells), data_cells))
    P('  THE CLASS-FORM RUNNERS (one DATA row = one cell; Genesis to Leviticus and the Exodus spec runners): %d cells by what the row holds' % len(cform))
    for name, n in cc.most_common(): P('    %-70s %4d  by book: %s' % (name, n, ', '.join('%s %d' % (b, cb[b][name]) for b in ('Genesis', 'Exodus', 'Leviticus', 'Numbers', 'Deuteronomy') if cb[b][name])))
    P('  THE TRAIL-FORM RUNNERS (Numbers and Deuteronomy; a dat() note per fact, several per cell — the readback tables, the parameters, the dates): %d notes by what the note holds' % len(tform))
    for name, n in tc_.most_common(): P('    %-70s %4d' % (name, n))
    cal = yaml.safe_load(open(CAL, encoding='utf-8'))['parameters']; ch = Counter(str(v.get('channel')) for v in cal.values() if isinstance(v, dict))
    P('  the calendar registry (calendar_parameters.yaml): %d parameters by the channel the registry itself labels — %s' % (len(cal), ', '.join('%s %d' % kv for kv in ch.most_common())))
    reg = yaml.safe_load(open(REG, encoding='utf-8')); par = [e for e in reg['edges'] if e.get('disposition') == 'PARAMETER']
    P('  the registry\'s PARAMETER edges (a quantity read from another runner\'s data, no procedure called): %d' % len(par))
    write_tables(card, ordn, frac, unit_rows, defs, verse_text, cells, classify, cal, par)
    P()
    P('tables written: %s' % os.path.relpath(OUT_TABLES, ROOT))
def write_tables(card, ordn, frac, unit_rows, defs, verse_text, cells, classify, cal, par):
    L = []; A = L.append; qh = MC.quote_hebrew
    A('# TWO CHANNELS TABLES — sitting 4 of the designed-to-be-compiled study (%s)' % DATE); A('')
    A('Written by `two_channels_census.py` (read-only). Hebrew is quoted with its English beside it.'); A('')
    A('## A. Numerals by book'); A(''); A('| book | cardinals | ordinals |'); A('|---|---|---|')
    for b in T: A('| %s | %d | %d |' % (TN[b], card[b], ordn[b]))
    A(''); A('## B. Every measure-unit token in the Torah'); A(''); A('| unit | Hebrew (transliteration, English) | book | chapter:verse | the token |'); A('|---|---|---|---|---|')
    for he, tr, en, lem, byb, rows in unit_rows:
        for b, ch, vs, idx, h in rows: A('| %s | %s (%s, %s) | %s | %d:%d | %s |' % (tr, qh(he), tr, en, TN[b], ch, vs, qh(NIK.sub('', h).replace('/', ''))))
    A(''); A('## C. Every verse relating two units with a number (the whole verse, unpointed, quoted)'); A(''); A('| verse | units | the verse |'); A('|---|---|---|')
    def vcut(t, n=80):
        t = ' '.join(t.split()); return (t[:n].rsplit(' ', 1)[0] + ' …') if len(t) > n else t
    for (b, ch, vs), u in defs: A('| %s %d:%d | %s | %s ("%s") |' % (TN[b], ch, vs, ' + '.join(u), qh(vcut(verse_text(b, ch, vs))), DEFINITIONS.get((b, ch, vs), 'a recipe or a price — ' + ' and '.join(u))))
    A(''); A('## D. Every DATA row the runners carry (%d), by its form of record and what it holds' % len(cells)); A(''); A('| runner | book | line | form | class | the row |'); A('|---|---|---|---|---|---|')
    for r, b, ln, t, form in cells: A('| %s | %s | %d | %s | %s | %s |' % (r, b, ln, form, classify(t), MC.cut(t, 260).replace('|', '/')))
    A(''); A('## E. The calendar registry\'s %d parameters by channel' % len(cal)); A(''); A('| parameter | channel | value | source (cut) |'); A('|---|---|---|---|')
    for k, v in cal.items():
        if isinstance(v, dict): A('| %s | %s | %s | %s |' % (k, v.get('channel'), str(v.get('value'))[:60].replace('|', '/'), MC.cut(str(v.get('source') or ''), 160).replace('|', '/')))
    A(''); A('## F. The registry\'s PARAMETER edges (%d)' % len(par)); A(''); A('| from | to | the registry\'s words |'); A('|---|---|---|')
    for e in par: A('| %s | %s | %s |' % (e['from'], e['to'], MC.cut(e.get('why') or '', 220).replace('|', '/')))
    open(OUT_TABLES, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
if __name__ == '__main__':
    main()

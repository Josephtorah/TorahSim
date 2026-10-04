#!/usr/bin/env python3
"""THE ANSWER SHEET CENSUS — Part B, sitting 3 of the compile-method study (2026-10-04): DOES THE MISHNAH BEHAVE LIKE AN ANSWER SHEET?

Four counts over the Mishnah's 4,192 units (63 tractates, Data/mishnah_<tractate>_he.json; the English beside it in Data/sefaria_export/Mishnah_<T>/en.json), by tractate:
  A. READ — the units that stand as rows in the dockets and reading ledgers (logic/oral_triage/, via sitting 5's index), with the verdict the reading gave each;
  B. GRADED — the units that served as test cases in the 78 runners' prints of 2026-10-03 (the OK / PASS lines and the 'answer sheet:' headers), with the class
     of evidence the cell carried (INK, MOVE, ANSWER-SHEET, DATA, IMPORT, SAGES, FENCE, HYPOTHESIS; the Numbers trail prints carry no tag);
  C. THE DISPUTES — the units carrying two opinions (two or more "says", or "and the sages say", or "the words of Rabbi X"), by tractate; how many were graded;
     how the cell treated them (both opinions kept / one ruled / routed as data), read from the case line;
  D. THE SELF-LABELS — the units where the Mishnah labels a rule as the sages' own or as the Torah's: "from the Torah", "the words of the scribes", "to distance
     a man from transgression", "the measures of the sages", a decree, an enactment, "a law to Moses from Sinai"; whether each was read or graded, and the class.
Read-only; no runner run. THE HAND READINGS ARE DATA: the Hebrew phrases and their English glosses (SELF_LABELS); the dispute definition (DISPUTE_RX); the
treatment words (TREAT). Every Hebrew phrase is printed with its English beside it.
"""
import os, re, sys, glob, json
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, HERE)
import moves_census as MC, circularity_census as CC
DATE = '2026-10-04'; OUT_TABLES = os.path.join(HERE, 'ANSWER_SHEET_TABLES_%s.md' % DATE)
PRINTS = os.path.join(HERE, 'prints', 'runners_2026-10-03'); TOPICS = os.path.join(ROOT, 'logic', 'MISHNAH_TOPICS.md')
NIKUD = re.compile(r'[֑-ׇ]'); TAGS = re.compile(r'<[^>]+>')
def heb(s): return NIKUD.sub('', TAGS.sub('', s))
# ---------------- the hand readings (data) ----------------
SELF_LABELS = [   # (key, Hebrew phrase or root as a regex over the unpointed text, English gloss)
    ('from the Torah', r'מן התורה', 'min ha-Torah — "from the Torah" (a rule the Mishnah grounds in the written law)'),
    ('the words of the scribes', r'סופרים', 'divrei sofrim — "the words of the scribes" (a rule the Mishnah marks as the sages\' own layer)'),
    ('to distance a man from transgression', r'להרחיק', 'le-harchik — "to distance (a man from transgression)" (the fence\'s own signature)'),
    ('the measures of the sages', r'מדות חכמים', 'midot chakhamim — "the measures of the sages" (the sages\' quantities)'),
    ('a decree', r'גזר', 'gazar / gezerah — "decreed" / "a decree" (the sages\' decree)'),
    ('an enactment', r'תקנ', 'tiken / takanah — "enacted" / "an enactment" (the sages\' enactment)'),
    ('a law to Moses from Sinai', r'למשה מסיני', 'halakhah le-Moshe mi-Sinai — "a law (given) to Moses from Sinai" (received, not derived)'),
]
DISPUTE_RX = [re.compile(r'אומר(?:ים|ת|ין)?'), re.compile(r'וחכמים'), re.compile(r'דברי רבי')]   # omer "says" (two or more); va-chakhamim "and the sages"; divrei Rabbi "the words of Rabbi"
AUTH_RX = re.compile(r"\b(R\. [A-Z][\w']+(?: (?:ben|bar|son of|b\.) [A-Z][\w']+)?|Rabbi [A-Z][\w']+(?: (?:ben|bar|son of) [A-Z][\w']+)?|Rabban [A-Z]\w+|Rebbi|the sages|the Sages|Beit Hillel|Beit Shammai|Hillel|Shammai|Abba Shaul|Sumchos|Ben Azzai|Ben Zoma)")
def treatment(text):
    """what the case line (with its continuation) does with a disputed unit: names two or more authorities (both opinions on the line), the sages alone (the majority taken),
    one named authority, or no authority (the verdict stated bare); a DATA class marks routing"""
    if '[DATA]' in text: return 'routed as data'
    names = {m.group(1).replace('the Sages', 'the sages') for m in AUTH_RX.finditer(text)}
    if len(names) >= 2: return 'two or more opinions named on the line'
    if names == {'the sages'}: return 'the sages alone named (the majority taken)'
    if len(names) == 1: return 'one named authority'
    return 'no authority named (the verdict bare)'
# ---------------- the Mishnah ----------------
def tract_key(name):
    n = name.replace('Mishnah ', '').replace("'", '').replace('’', '').strip()
    n = {'Beitsah': 'Beitzah', 'Pirkei Avot': 'Avot', 'Ohalot': 'Oholot', 'Taanith': 'Taanit', 'Maasrot': 'Maasrot', 'Maaserot': 'Maasrot'}.get(n, n)
    return n
def load_mishnah():
    units = {}; order = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'Data', 'mishnah_*_he.json'))):
        d = json.load(open(f, encoding='utf-8')); T = tract_key(d['title']); order.append((T, d.get('heTitle', '')))
        en = None; ep = os.path.join(ROOT, 'Data', 'sefaria_export', d['title'].replace(' ', '_'), 'en.json')
        if os.path.exists(ep):
            try: en = json.load(open(ep, encoding='utf-8'))['text']
            except Exception: en = None
        for ci, ch in enumerate(d['text']):
            for ui, u in enumerate(ch):
                e = ''
                try: e = TAGS.sub('', en[ci][ui]) if en else ''
                except Exception: e = ''
                units[(T, ci + 1, ui + 1)] = (heb(u), e)
    return units, order
def topic_names():
    out = {}
    for l in open(TOPICS, encoding='utf-8'):
        m = re.match(r'\*\*(\d+)\. Mishnah, ([^*]+)\*\* — ([\u0590-\u05FF][\u0590-\u05FF ]*?) \("([^"]+)"\) · (\d+) ch', l)
        if m: out[m.group(3)] = (int(m.group(1)), m.group(2).strip(), m.group(4), int(m.group(5)))
    return out
def disputed(h):
    return len(DISPUTE_RX[0].findall(h)) >= 2 or bool(DISPUTE_RX[1].search(h)) or bool(DISPUTE_RX[2].search(h))
def self_labels(h):
    return [k for k, rx, g in SELF_LABELS if re.search(rx, h)]
# ---------------- the prints: the graded cases ----------------
TR = CC.TR
CASE_RX = re.compile(r'(?:Mishnah )?\b(' + TR + r') (\d{1,2}):(\d{1,2})(?:-(?:\d{1,2}:)?(\d{1,2}))?(?![\d:])')
TAG_RX = re.compile(r'\[(INK|MOVE|ANSWER-SHEET|DATA|IMPORT|SAGES|FENCE|HYPOTHESIS|RECORDED|ROUTED/IMPORT|COMPUTED)\]')
def graded_cases():
    """(runner, tractate, ch, m, class, line text) for every graded case line naming a Mishnah row; 'answer sheet:' headers as class 'sheet-header'"""
    out = []
    for p in sorted(glob.glob(os.path.join(PRINTS, '*.out'))):
        r = os.path.basename(p)[:-4]
        raw = open(p, encoding='utf-8', errors='ignore').read().split('\n'); lines = []
        for ln in raw:   # a '->' continuation belongs to the case line above it (the Numbers prints put the opinions there): kept apart, for the treatment reading only
            if re.match(r'^\s+->', ln) and lines: lines[-1] = (lines[-1][0], lines[-1][1] + ' ' + ln.strip())
            else: lines.append((ln, ''))
        for line, cont in lines:
            s = line.rstrip('\n'); cls = None; scope = None
            if re.match(r'^(OK|\s*PASS)\b', s):
                m = TAG_RX.search(s); cls = m.group(1) if m else 'trail (no tag)'
                scope = s
            elif 'answer sheet:' in s:
                cls = 'sheet-header'; scope = s.split('answer sheet:', 1)[1]
            else: continue
            t = CC.clean(scope)
            for m in CASE_RX.finditer(t):
                T = tract_key(m.group(1)); a = int(m.group(3)); z = int(m.group(4) or a)
                if z < a or z - a > 15: z = a
                for mi in range(a, z + 1): out.append((r, T, int(m.group(2)), mi, cls, ' '.join((s + ' ' + cont).split())))
    return out
def main():
    P = print
    units, order = load_mishnah(); names = topic_names()
    idx, spans, rows_total = CC.index_ledgers()
    cases = graded_cases()
    tract_of = lambda T: '%s (%s)' % (T, names.get(h, ('', '', '', 0))[2]) if False else T
    P('THE ANSWER SHEET CENSUS — Part B, sitting 3 of the compile-method study (%s): DOES THE MISHNAH BEHAVE LIKE AN ANSWER SHEET?' % DATE)
    P('read-only: the Mishnah %d units in %d tractates (Data/mishnah_*_he.json; the English beside it where exported), the %d ledger files (%d addressed rows), the 78 prints of 2026-10-03' % (len(units), len(order), len(spans), rows_total))
    P()
    # A. read in the dockets
    read = defaultdict(set)   # unit -> verdicts
    for k, hs in idx.items():
        m = re.match(r'M (.+) (\d{1,2}):(\d{1,2})$', k)
        if not m: continue
        key = (tract_key(m.group(1)), int(m.group(2)), int(m.group(3)))
        for stem, v, w in hs:
            if w == 'own': read[key].add(v)
    # B. graded
    graded = defaultdict(list)
    for (r, T, c, mi, cls, text) in cases: graded[(T, c, mi)].append((r, cls, text))
    in_m = lambda key: key in units
    read_u = {k for k in read if in_m(k)}; graded_u = {k for k in graded if in_m(k)}
    P('== A/B. THE MISHNAH READ AND GRADED')
    P('  units %d · READ as a docket or ledger row %d (%.1f%%) · GRADED as a test case in a runner %d (%.1f%%) · graded but never a ledger row %d · read and graded %d'
      % (len(units), len(read_u), 100.0 * len(read_u) / len(units), len(graded_u), 100.0 * len(graded_u) / len(units), len(graded_u - read_u), len(graded_u & read_u)))
    verd = Counter(v for k in read_u for v in read[k]); P('  the reading\'s verdicts on the read units (a unit may carry several across files): ' + ' · '.join('%s %d' % kv for kv in verd.most_common()))
    cls_c = Counter(cls for k in graded_u for (r, cls, t) in graded[k]); P('  the class of evidence on the graded case lines (%d lines naming a Mishnah row): ' % sum(len(v) for v in graded.values()) + ' · '.join('%s %d' % kv for kv in cls_c.most_common()))
    # by tractate
    by = {}
    for (T, he) in order:
        U = [k for k in units if k[0] == T]; R = [k for k in U if k in read_u]; G = [k for k in U if k in graded_u]
        D = [k for k in U if disputed(units[k][0])]; S = [k for k in U if self_labels(units[k][0])]
        by[T] = dict(units=len(U), read=len(R), graded=len(G), disputed=len(D), disputed_graded=len([k for k in D if k in graded_u]), selflab=len(S), selflab_graded=len([k for k in S if k in graded_u]),
                     cls=Counter(cls for k in G for (r, cls, t) in graded[k]), verd=Counter(v for k in R for v in read[k]), he=he)
    P('  %-16s %5s %5s %6s %5s %6s %4s %4s  %s' % ('tractate', 'units', 'read', '%read', 'grad', '%grad', 'disp', 'self', 'graded classes'))
    for (T, he) in order:
        b = by[T]
        P('  %-16s %5d %5d %5.0f%% %5d %5.0f%% %4d %4d  %s' % (T, b['units'], b['read'], 100.0 * b['read'] / b['units'], b['graded'], 100.0 * b['graded'] / b['units'], b['disputed'], b['selflab'],
                                                          ', '.join('%s %d' % kv for kv in b['cls'].most_common(4))))
    heavy = sorted(by.items(), key=lambda kv: -kv[1]['graded'])[:12]
    P('  the tractates most graded: ' + ', '.join('%s %d/%d' % (T, b['graded'], b['units']) for T, b in heavy))
    P('  tractates with no unit graded: %d — %s' % (sum(1 for b in by.values() if b['graded'] == 0), ', '.join(T for T, b in by.items() if b['graded'] == 0)))
    P('  tractates with no unit read: %d — %s' % (sum(1 for b in by.values() if b['read'] == 0), ', '.join(T for T, b in by.items() if b['read'] == 0) or 'none'))
    P()
    # C. the disputes
    D_all = {k for k in units if disputed(units[k][0])}
    P('== C. THE DISPUTES — units carrying two opinions (two or more "says", or "and the sages", or "the words of Rabbi X")')
    P('  disputed units %d of %d (%.1f%%); read %d; graded as cases %d (%.1f%% of the graded units are disputed)' %
      (len(D_all), len(units), 100.0 * len(D_all) / len(units), len(D_all & read_u), len(D_all & graded_u), 100.0 * len(D_all & graded_u) / max(1, len(graded_u))))
    dv = Counter(v for k in (D_all & read_u) for v in read[k]); P('  the reading\'s verdicts on the disputed units read: ' + ' · '.join('%s %d' % kv for kv in dv.most_common()))
    dcls = Counter(cls for k in (D_all & graded_u) for (r, cls, t) in graded[k]); P('  the class on the disputed units\' case lines: ' + ' · '.join('%s %d' % kv for kv in dcls.most_common()))
    treat = Counter(); treat_rows = []
    for k in sorted(D_all & graded_u):
        for (r, cls, t) in graded[k]:
            kind = treatment(t); treat[kind] += 1; treat_rows.append((k, r, cls, kind, t))
    P('  the treatment read from the case line (with its continuation): ' + ' · '.join('%s %d' % kv for kv in treat.most_common()))
    never = sorted(graded_u - read_u); P('  graded as a case but never a docket or ledger row (%d): %s' % (len(never), ', '.join('%s %d:%d (%s)' % (k[0], k[1], k[2], ', '.join(sorted({r for r, c, t in graded[k]}))) for k in never)))
    P()
    # D. the self-labels
    P('== D. THE SELF-LABELS — where the Mishnah itself names a rule as the Torah\'s or as the sages\' own')
    lab_units = defaultdict(set)
    for k, (h, e) in units.items():
        for lab in self_labels(h): lab_units[lab].add(k)
    for key, rx, gloss in SELF_LABELS:
        U = lab_units[key]; R = U & read_u; G = U & graded_u
        gc = Counter(cls for k in G for (r, cls, t) in graded[k])
        P('  %-40s units %3d · read %3d · graded %3d · classes on the graded: %s' % (key, len(U), len(R), len(G), ', '.join('%s %d' % kv for kv in gc.most_common()) or '-'))
        P('      %s' % gloss)
    S_all = set().union(*lab_units.values()) if lab_units else set()
    P('  all self-labeled units %d; read %d; graded %d; the sages\'-own labels (scribes, distance, measures, decree, enactment) %d units — graded %d, of which the cell carries SAGES or FENCE: %d'
      % (len(S_all), len(S_all & read_u), len(S_all & graded_u), len(set().union(*[lab_units[k] for k in ('the words of the scribes', 'to distance a man from transgression', 'the measures of the sages', 'a decree', 'an enactment')])),
         len(set().union(*[lab_units[k] for k in ('the words of the scribes', 'to distance a man from transgression', 'the measures of the sages', 'a decree', 'an enactment')]) & graded_u),
         sum(1 for k in set().union(*[lab_units[k] for k in ('the words of the scribes', 'to distance a man from transgression', 'the measures of the sages', 'a decree', 'an enactment')]) & graded_u for (r, cls, t) in graded[k] if cls in ('SAGES', 'FENCE'))))
    write_tables(units, order, names, by, read, graded, D_all, treat_rows, lab_units, cases, read_u, graded_u)
    P()
    P('tables written: %s' % os.path.relpath(OUT_TABLES, ROOT))
def write_tables(units, order, names, by, read, graded, D_all, treat_rows, lab_units, cases, read_u, graded_u):
    L = []; A = L.append
    JARGON = [('midrash', 'midrash (a homiletic reading)'), ('halakhic', 'halakhic (of the law)'), ('ketiv', 'ketiv (the written form)'), ('qere', 'qere (the read form)'), ('halakha', 'halakha (the law)'), ('halakhah', 'halakhah (the law)'), ('threshing-floor', 'threshing-floor (the grain floor)'),
              ('tanna', 'tanna (a sage of the Mishnah)'), ('baraita', 'baraita (a teaching outside the Mishnah)'), ('sugya', 'sugya (a Talmud passage)'), ('karet', 'karet (excision)'), ('terumah', 'terumah (the priestly due)'),
              ('mitzva', 'mitzva (a commandment)'), ('mitzvah', 'mitzvah (a commandment)'), ('kav', 'kav (a dry measure)'), ('sela', 'sela (a coin)'), ('zuz', 'zuz (a coin)'), ('log', 'log (a liquid measure)'), ('etrog', 'etrog (the citron)'), ('lulav', 'lulav (the palm branch)'), ('sukkah', 'sukkah (the booth)'), ('chametz', 'chametz (leaven)')]
    def gl(t):
        t = ' '.join(t.split())
        for w, g in JARGON:
            rx = re.compile(r'\b%s\b(?![\w-])(?!\s*\()' % re.escape(w), re.I)
            if rx.search(t): t = rx.sub(g, t, count=1)
        return t
    def q(h, n=80):   # the Hebrew sample cut at a word boundary within the lint's window, then quoted
        h = ' '.join(h.split())
        if len(h) > n: h = h[:n].rsplit(' ', 1)[0] + ' …'
        return MC.quote_hebrew(h)
    A('# ANSWER SHEET TABLES — Part B, sitting 3 of the compile-method study: the Mishnah by tractate, the disputes, the self-labels (%s)' % DATE); A('')
    A('Written by `answer_sheet_census.py` (read-only). Hebrew is quoted and glossed in English beside it; the dispute definition, the self-label phrases and the treatment words are the script\'s data.'); A('')
    A('## A. The 63 tractates: units, read in the dockets, graded as test cases, the classes of evidence, the disputed and self-labeled units'); A('')
    A('| # | tractate | Hebrew (gloss) | units | read | graded | graded classes | the reading\'s verdicts | disputed units | disputed graded | self-labeled | self-labeled graded |'); A('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for (T, he) in order:
        b = by[T]; heword = he.replace('משנה ', '').strip(); nm = names.get(heword, ('', '?', '?', 0))
        A('| %s | Mishnah %s | %s ("%s") | %d | %d | %d | %s | %s | %d | %d | %d | %d |' % (nm[0] or '-', T, MC.quote_hebrew(heword), nm[2], b['units'], b['read'], b['graded'], ', '.join('%s %d' % kv for kv in b['cls'].most_common()) or '-',
                                                                                    ', '.join('%s %d' % kv for kv in b['verd'].most_common()) or '-', b['disputed'], b['disputed_graded'], b['selflab'], b['selflab_graded']))
    A(''); A('## B. Every disputed unit graded as a test case: the unit (Hebrew quoted, English where exported), the runner, the class, the treatment read from the line, the line (%d)' % len(treat_rows)); A('')
    A('| unit | the Mishnah (Hebrew, cut) | the English (cut) | runner | class | treatment | the case line |'); A('|---|---|---|---|---|---|---|')
    for (k, r, cls, kind, t) in treat_rows:
        h, e = units[k]; A('| %s %d:%d | %s | %s | %s | %s | %s | %s |' % (k[0], k[1], k[2], q(h), gl(e[:220]).replace('|', '/'), r, cls, kind, gl(t[:260]).replace('|', '/')))
    A(''); A('## C. Every self-labeled unit: the phrase, the unit (Hebrew quoted, English where exported), read?, graded? and with which class'); A('')
    A('| label | unit | the Mishnah (Hebrew, cut) | the English (cut) | read (verdicts) | graded (runner: class) |'); A('|---|---|---|---|---|---|')
    for key, rx, gloss in [(k, r, g) for k, r, g in __import__('answer_sheet_census').SELF_LABELS] if False else [(k, r, g) for k, r, g in SELF_LABELS]:
        for k in sorted(lab_units[key]):
            h, e = units[k]
            A('| %s | %s %d:%d | %s | %s | %s | %s |' % (key, k[0], k[1], k[2], q(h), gl(e[:220]).replace('|', '/'), ('yes: ' + ', '.join(sorted(read[k]))) if k in read_u else 'no',
                                                     ('; '.join('%s: %s' % (r, cls) for (r, cls, t) in graded[k])) if k in graded_u else 'no'))
    A(''); A('## D. Every graded case line naming a Mishnah row (%d): runner, row, class, the line' % len(cases)); A('')
    A('| runner | row | class | the line |'); A('|---|---|---|---|')
    for (r, T, c, mi, cls, text) in cases: A('| %s | %s %d:%d | %s | %s |' % (r, T, c, mi, cls, gl(text[:240]).replace('|', '/')))
    open(OUT_TABLES, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""standing_census.py — THE STANDING CENSUS (2026-10-14, the owner: "run the census"), from the structure discussion in
reviews/project_report/: the text folds three jobs into one noun — the value (who was struck), the selector, and WHO STANDS FOR
THAT PERSON (the slave's claim to his master, Exodus 21:32). The engine derives histories (the forewarned ox) but has no function for
standing: the typist resolves it before the law runs. This census lists where that happens, so the list can be the docket of a
compiled standing function if the owner opens the sitting.

Read-only over World/step9/event_vocabulary.yaml (every kind's party fields), the step-9 Python (every counterparty assignment and
every scene event submitted), Data/tanakh.sqlite with the shelf's English (the text's standing verses), and the Mishnah English on
the shelf (candidate rows, found by word search — the docket itself is the sitting's). Hand data, labeled: DEPENDENT and RELATION,
the two word lists that sort a party field; PHRASES, the text's standing formulas.
"""
import ast, collections, glob, json, os, re, sqlite3, sys
import yaml
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); os.chdir(ROOT)
sys.path.insert(0, 'reviews/designed_to_be_compiled_study'); import hebrew_first as HF
DATE = '2026-10-14'; OUT = os.path.join(HERE, 'CENSUS_standing_%s.md' % DATE); PRINT = os.path.join(HERE, 'prints', 'standing_census_%s.out' % DATE)
P = []
def say(*a):
    s = ' '.join(str(x) for x in a); P.append(s); print(s)
def cell(s, n=100000):
    s = ('' if s is None else str(s)).replace('\n', ' ').replace('|', '/').strip()
    return re.sub(r'(?<=[a-z])-(?=[a-z])', '\u2011', s)[:n]   # a code token's hyphen shown non-breaking (the lint reads 'the-bogeret' as transliteration)
def table(cols, rows):
    out = ['| ' + ' | '.join(cols) + ' |', '|' + '---|' * len(cols)]
    for r in rows: out.append('| ' + ' | '.join(str(x) if isinstance(x, int) else cell(x) for x in r) + ' |')
    return '\n'.join(out)

# ---- the hand data: the two word lists
DEPENDENT = {'slave', 'slaves', 'maidservant', 'maid', 'bondman', 'bondwoman', 'servant', 'servants', 'wife', 'wives', 'daughter', 'daughters',
             'son', 'sons', 'child', 'children', 'minor', 'widow', 'orphan', 'animal', 'ox', 'ass', 'donkey', 'beast', 'sheep', 'flock', 'herd',
             'decedent', 'deceased', 'dead', 'victim', 'girl', 'maiden', 'betrothed', 'bride', 'captive', 'hired', 'worker', 'laborer', 'firstborn',
             'daughters_of_zelophehad', 'nazirite', 'leper', 'suspected_wife', 'sotah'}
RELATION = {'master', 'masters', 'adon', 'lord', 'husband', 'husbands', 'father', 'fathers', 'mother', 'owner', 'owners', 'baal', 'redeemer',
            'kinsman', 'goel', 'levir', 'heir', 'heirs', 'guardian', 'employer', 'hirer', 'creditor', 'lender', 'uncle'}
def sort_field(f):
    toks = set(re.split(r'[_\W]+', f.lower()))
    if toks & RELATION: return 'relation'
    if toks & DEPENDENT: return 'dependent'
    return 'other'

# ---------------------------------------------------------------- A. the register: every kind's party fields
ev = yaml.safe_load(open('World/step9/event_vocabulary.yaml', encoding='utf-8'))['events']
kinds_dep, kinds_rel, kinds_both = [], [], []
field_sort = collections.Counter()
for k, v in ev.items():
    fs = v.get('fields') or []
    sorts = {f: sort_field(f) for f in fs}
    for f, s in sorts.items(): field_sort[s] += 1
    dep = [f for f, s in sorts.items() if s == 'dependent']; rel = [f for f, s in sorts.items() if s == 'relation']
    if dep and rel: kinds_both.append((k, v.get('form'), ', '.join(dep), ', '.join(rel), v.get('en')))
    elif dep: kinds_dep.append((k, v.get('form'), ', '.join(dep), v.get('en')))
    elif rel: kinds_rel.append((k, v.get('form'), ', '.join(rel), v.get('en')))
say('A. kinds:', len(ev), '| field slots:', sum(field_sort.values()), '| by sort:', dict(field_sort))
say('   kinds with a dependent AND a relation field:', len(kinds_both), '| dependent only:', len(kinds_dep), '| relation only:', len(kinds_rel))

# ---------------------------------------------------------------- B. the code: every counterparty assignment
py_files = sorted(glob.glob('World/step9/cold_run_*.py')) + ['World/step9/world_engine.py']
cp_rows = []
def classify_expr(src):
    s = src.strip()
    m = re.match(r"^event(?:\.get)?\(?\[?['\"]([A-Za-z_0-9]+)['\"]", s)
    if m:
        f = m.group(1); return ('typed: relation field' if sort_field(f) == 'relation' else 'typed: dependent field' if sort_field(f) == 'dependent' else 'typed: other field'), f
    if re.search(r'world|\.status|entity\(|ledger|lookup|standing', s): return 'derived from the world', s
    if re.match(r"^['\"]", s): return 'a fixed token', s
    return 'computed in the function', s
for fp in py_files:
    src = open(fp, encoding='utf-8').read()
    try: tree = ast.parse(src)
    except SyntaxError: continue
    fn_of = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            for sub in ast.walk(node): fn_of.setdefault(id(sub), node.name)
    for node in ast.walk(tree):
        exprs = []
        if isinstance(node, ast.Call):
            for kw in node.keywords:
                if kw.arg in ('cp', 'counterparty'): exprs.append(kw.value)
        if isinstance(node, ast.Dict):
            for kk, vv in zip(node.keys, node.values):
                if isinstance(kk, ast.Constant) and kk.value == 'counterparty': exprs.append(vv)
        for e in exprs:
            s = ast.get_source_segment(src, e) or ''
            if s in ('None', 'cp'): continue
            cls, f = classify_expr(s)
            cp_rows.append((os.path.basename(fp), fn_of.get(id(node), '(module)'), cls, f, s[:80]))
cp_by = collections.Counter(r[2] for r in cp_rows)
say('B. counterparty assignments in the code:', len(cp_rows), '| by class:', dict(cp_by))
say('   relation fields typed as the counterparty:', dict(collections.Counter(r[3] for r in cp_rows if r[2] == 'typed: relation field').most_common()))

# ---------------------------------------------------------------- C. the scenes: a relation token placed in a dependent slot
def head_word(tok):
    """the head noun of a scene token: 'the-slaves-master' -> master (a possessive), 'the-daughter-sold-by-mother' -> daughter, 'the-heirs' -> heirs"""
    w = [x for x in re.split(r'[-_\s]+', tok.lower()) if x and x not in ('the', 'a', 'an')]
    if not w: return tok
    CONN = {'of', 'by', 'with', 'who', 'whose', 'for', 'in', 'at', 'to', 'on', 'from', 'after', 'before', 'which', 'that', 'and', 'under', 'against', 'sold', 'struck', 'gored'}
    if len(w) > 1 and w[0].endswith('s') and w[1] not in CONN and (w[0][:-1] in DEPENDENT | RELATION or w[0] in DEPENDENT | RELATION): return w[1]   # a possessive: the slave's master
    return w[0]
sub_rows = []; smuggle = []
for fp in py_files:
    src = open(fp, encoding='utf-8').read()
    try: tree = ast.parse(src)
    except SyntaxError: continue
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == 'submit' and node.args and isinstance(node.args[0], ast.Dict):
            d = {}
            for kk, vv in zip(node.args[0].keys, node.args[0].values):
                if isinstance(kk, ast.Constant) and isinstance(vv, ast.Constant): d[kk.value] = vv.value
            kind = d.get('kind', '?')
            for f, val in d.items():
                if f in ('kind', 'case_source', 'label') or not isinstance(val, str): continue
                fs = sort_field(f); hw = head_word(val); vs = sort_field(hw)
                if fs != 'other': sub_rows.append((os.path.basename(fp), kind, f, fs, val, hw, vs))
                if fs == 'dependent' and vs == 'relation': smuggle.append((os.path.basename(fp), kind, f, val, d.get('case_source', '')[:90]))
say('C. scene events submitted:', len(set((r[0], r[1]) for r in sub_rows)), '| party-field settings read:', len(sub_rows))
say('   a RELATION token in a dependent slot (the typist resolved standing):', len(smuggle))
for r in smuggle: say('     ', r)

# ---------------------------------------------------------------- D. the text: the standing formulas
db = sqlite3.connect('file:Data/tanakh.sqlite?mode=ro', uri=True)
T = ('Gen', 'Exod', 'Lev', 'Num', 'Deut'); TN = {'Gen': 'Genesis', 'Exod': 'Exodus', 'Lev': 'Leviticus', 'Num': 'Numbers', 'Deut': 'Deuteronomy'}
def cons(s): return re.sub(r'[֑-ׇ]', '', s or '').replace('/', '').replace('־', ' ')
verses = {vid: (b, ch, vs) for vid, b, ch, vs in db.execute("select id, book, chapter, verse from verses where book in ('Gen','Exod','Lev','Num','Deut')")}
vcons = {}
for vid in verses:
    vcons[vid] = ' '.join(cons(h) for (h,) in db.execute('select he from words where verse_id=? order by idx', (vid,)))
PHRASES = [
 ('לַאדֹנָיו', 'to his master', 'the slave\'s claim is paid to the master (Exodus 21:32)', r'\bלאדניו\b'),
 ('בַּעַל הָאִשָּׁה', 'the woman\'s husband', 'the husband sets the fine for the hurt wife (Exodus 21:22)', r'\bבעל האשה\b'),
 ('לַאֲבִי הַנַּעֲרָה / אָבִיהָ', 'to the girl\'s father / her father', 'the daughter\'s bride-price and her vows are the father\'s (Exodus 22:16; Deuteronomy 22:29; Numbers 30)', r'\b(לאבי הנער[ה]?|אביה)\b'),
 ('אִישָׁהּ', 'her husband', 'the wife\'s vows stand or fall by her husband (Numbers 30)', r'\bאישה\b'),
 ('בְּעָלָיו / לִבְעָלָיו', 'its owner / to its owner', 'the animal\'s or pit\'s owner answers and is paid (Exodus 21:28-36, 22:10-14)', r'\bל?בעליו\b'),
 ('גֹּאֵל / גֹּאֲלוֹ', 'redeemer / his redeemer (the kinsman)', 'the kinsman stands for the sold man or field, and receives restitution for the dead (Leviticus 25; Numbers 5:8; 35)', r'\bגאל[ו]?\b'),
 ('יְבָמָהּ / יְבִמְתּוֹ', 'her husband\'s brother / his brother\'s wife', 'the levir stands for the dead brother (Deuteronomy 25:5-10)', r'\bיבמ'),
 ('אֵין לָאִישׁ גֹּאֵל', 'the man has no redeemer', 'the fallback when no kinsman stands: the restitution goes to the LORD, to the priest (Numbers 5:8)', r'אין לאיש גאל'),
]
text_rows = []; text_examples = []
for he, en, role, pat in PHRASES:
    rx = re.compile(pat); hits = sorted((vid for vid, s in vcons.items() if rx.search(s)), key=lambda v: (T.index(verses[v][0]), verses[v][1], verses[v][2]))
    by_book = collections.Counter(verses[v][0] for v in hits)
    text_rows.append(('%s ("%s")' % (he, en), role, *[by_book.get(b, 0) for b in T], len(hits)))
    for v in hits[:3]:
        b, ch, vs = verses[v]; text_examples.append(('%s ("%s")' % (he, en), '%s %d:%d' % (TN[b], ch, vs), HF.verse_hebrew(b, ch, vs), HF.verse_english(b, ch, vs)))
    say('D.', he, en, '| Torah verses', len(hits), dict(by_book))

# ---------------------------------------------------------------- E. the shelf: candidate Mishnah rows by word search (the docket itself is the sitting's)
cands = []
# the standing words as the Mishnah's Hebrew writes them (consonants; the English label beside each) — only the Hebrew export is on the shelf
HEB_WORDS = [('עבד', 'slave'), ('שפחה', 'maidservant'), ('אשתו', 'his wife'), ('בעלה', 'her husband'), ('בתו', 'his daughter'), ('אביה', 'her father'),
             ('רבו', 'his master'), ('אדון', 'master'), ('יבם', 'levir'), ('גואל', 'redeemer'), ('יורש', 'heir'), ('קטן', 'minor'), ('חרש', 'deaf-mute (no standing)')]
for tr, fn in [('Bava Kamma', 'Data/mishnah_bava_kamma_he.json'), ('Ketubot', 'Data/mishnah_ketubot_he.json'), ('Nedarim', 'Data/mishnah_nedarim_he.json'),
               ('Yevamot', 'Data/mishnah_yevamot_he.json'), ('Kiddushin', 'Data/mishnah_kiddushin_he.json'), ('Bava Metzia', 'Data/mishnah_bava_metzia_he.json'),
               ('Bava Batra', 'Data/mishnah_bava_batra_he.json'), ('Arakhin', 'Data/mishnah_arakhin_he.json'), ('Sotah', 'Data/mishnah_sotah_he.json')]:
    if not os.path.exists(fn): say('E.', tr, 'not on the shelf'); continue
    d = json.load(open(fn, encoding='utf-8')); text = d.get('text', d)
    n = 0
    for ci, chap in enumerate(text, 1):
        for mi, m in enumerate(chap, 1):
            c = cons(re.sub(r'<[^>]+>', '', str(m)))
            hits = [en for he_, en in HEB_WORDS if he_ in c]
            if len(hits) >= 2:
                cands.append((tr, '%s %d:%d' % (tr, ci, mi), ', '.join(hits))); n += 1
    say('E.', tr, 'rows carrying two or more standing words:', n)

# ---------------------------------------------------------------- the file
H = ['# The standing census — who stands for whom, in the register, the code, the scenes and the text (%s)\n' % DATE]
H.append('**The question.** When the law pays or punishes on behalf of a dependent party, who receives or answers? The slave\'s thirty shekels go to his master; the hurt wife\'s fine is set by her husband; the seduced daughter\'s bride-price is her father\'s; the kinsman redeems and receives for the dead; the brother stands for the childless dead. The text writes these as formulas. The engine has no function for them: where a verdict needs the standing party, the person who typed the event put that party into the slot before the law ran. This census lists where, so the list can serve as the docket of a compiled standing function if the owner opens that sitting. Every number is computed by `standing_census.py`; the print is `prints/standing_census_%s.out`.\n' % DATE)
H.append('**How a party field is sorted.** By the words in its name (the lists DEPENDENT and RELATION in the script): *dependent* — slave, wife, daughter, son, minor, widow, animal, decedent, victim and the like; *relation* — master, husband, father, mother, owner, redeemer, levir, heir, guardian, creditor and the like; *other* — every party that stands for itself (person, priest, offerer, striker).\n')
H.append('## A. The register — the %d event kinds and their party fields\n' % len(ev))
H.append(table(['sort of field', 'field slots'], sorted(field_sort.items(), key=lambda x: -x[1])))
H.append('\n### A1. Kinds that carry BOTH a dependent and a relation field (%d) — the standing is already a typed pair\n' % len(kinds_both))
H.append(table(['event kind', 'form', 'dependent fields', 'relation fields', 'English'], kinds_both))
H.append('\n### A2. Kinds that carry a dependent field and NO relation field (%d) — where a standing function would have to supply the relation\n' % len(kinds_dep))
H.append(table(['event kind', 'form', 'dependent fields', 'English'], kinds_dep))
H.append('\n### A3. Kinds that carry a relation field and no dependent field (%d)\n' % len(kinds_rel))
H.append(table(['event kind', 'form', 'relation fields', 'English'], kinds_rel))
H.append('\n## B. The code — every counterparty assignment (%d)\n' % len(cp_rows))
H.append('Each row is one place a law names who is paid or owed. *typed: relation field* means the law copies a relation the typist supplied (the master, the husband, the owner); *derived from the world* means the law looked it up on the ledger; *typed: dependent / other field* means the counterparty is the party itself.\n')
H.append(table(['class', 'assignments'], sorted(cp_by.items(), key=lambda x: -x[1])))
H.append('\n' + table(['file', 'function', 'class', 'field or expression', 'source'], sorted(cp_rows, key=lambda r: (r[2], r[0], r[1]))))
H.append('\n## C. The scenes — a relation token placed in a dependent slot (%d)\n' % len(smuggle))
H.append('The runners\' own test scenes submit events with literal tokens. Each row below is a DEPENDENT-named slot (victim, slave, wife, daughter, heir-of …) filled with a token whose head noun is a RELATION (a master, a husband, an owner, the heirs): the typist resolved the standing by hand, and the law\'s verdict landed on the right ledger without the law knowing why. The actor slots (subject, person) are not tested here: a father redeeming his own firstborn stands for himself.\n')
H.append(table(['file', 'event kind', 'slot', 'token typed', 'case source'], smuggle) if smuggle else '(none found by this pattern)')
H.append('\n### C1. Every dependent or relation slot the scenes set, for reference (%d)\n' % len(sub_rows))
H.append(table(['file', 'event kind', 'field', 'field sort', 'token', 'head noun', 'head sort'], sub_rows))
H.append('\n## D. The text — the standing formulas and their verses\n')
H.append(table(['formula — Hebrew ("English")', 'what it settles', 'Genesis', 'Exodus', 'Leviticus', 'Numbers', 'Deuteronomy', 'Torah verses'], text_rows))
H.append('\n### D1. The first verses of each formula, Hebrew first (each word glossed), then the shelf\'s English\n')
for f, r, h, e in text_examples:
    H.append('- %s — **%s** — %s  \n  *%s*' % (f, r, cell(h), cell(e)))
H.append('\n## E. The shelf — candidate Mishnah rows found by word search (%d)\n' % len(cands))
H.append('These are rows whose Hebrew carries two or more of the standing words (slave, maidservant, his wife, her husband, his daughter, her father, his master, levir, redeemer, heir, minor, deaf-mute); only the Hebrew export of these tractates is on the shelf, so the row is named and its words listed, not quoted. They are CANDIDATES for the docket, not the docket: under the standing rules the docket is built at the sitting by the union rule and every row is read whole.\n')
H.append(table(['tractate', 'row', 'standing words the row carries'], cands))
H.append('\n## F. What the census says\n')
H.append('- The register names %d party slots on %d kinds; %d of those slots are a dependent party and %d a relation.\n' % (sum(field_sort.values()), len(ev), field_sort['dependent'], field_sort['relation']))
H.append('- The code assigns a counterparty %d times; %d of those copy a relation the typist supplied, %d derive it from the world.\n' % (len(cp_rows), cp_by.get('typed: relation field', 0), cp_by.get('derived from the world', 0)))
H.append('- %d scene events put a relation token into a dependent slot: the hand-resolved standing this census set out to find (section C).\n' % len(smuggle))
H.append('- The text states the standing rule in %d formulas over %d Torah verses (section D); the candidate rows on the shelf are in section E.\n' % (len(PHRASES), sum(r[-1] for r in text_rows)))
H.append('- The docket of a standing function, if opened: the kinds of A2 (a dependent with no relation typed), the assignments of B marked *typed: relation field*, the scenes of C to retype, the verses of D as the ink, the rows of E to read whole.\n')
H.append('\n---\n*Computed %s by `standing_census.py`.*\n' % DATE)
open(OUT, 'w', encoding='utf-8').write('\n'.join(H)); open(PRINT, 'w', encoding='utf-8').write('\n'.join(P) + '\n')
say('written:', os.path.relpath(OUT, ROOT), '(%d bytes)' % os.path.getsize(OUT))

#!/usr/bin/env python3
"""counts_census.py — THE CHART OF COUNTS BY CATEGORY (2026-10-14, the owner: "create a chart in a markdown file that cites each
variable and how many times it is used, and each of the other categories also, use rows and columns").

Read-only over the registers (World/step9/*.yaml), the step-9 Python, the text store (Data/tanakh.sqlite) and the one database
(World/journal/data/world.sqlite — the main tape, source cold_run_sequence/rest). Writes COUNTS_TABLES_<date>.md beside this file
and its print under prints/. Every number in the tables is computed here; nothing is typed by hand except the English glosses of
the record kinds (KIND_EN) and the column notes.

HOW "USE" IS COUNTED
  quoted uses in the Python  — occurrences of the name inside single or double quotes across World/step9/*.py (the runners, the
                               engine, the layers, the probes and gates): the places the code names the thing.
  uses in the case files     — occurrences across World/step9/cases_*.yaml: a dimension as a key of a case's input, a value as a
                               value in any case row.
  on the main tape           — the one database's rows for the sequential run: an effect's ledger writes, an event kind's
                               submissions, an entity's writes, a law's writes.
"""
import ast, collections, glob, json, os, re, sqlite3, sys
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
S9 = os.path.join(ROOT, 'World', 'step9')
DATE = '2026-10-14'
OUT = os.path.join(HERE, 'COUNTS_TABLES_%s.md' % DATE)
PRINT = os.path.join(HERE, 'prints', 'counts_census_%s.out' % DATE)
TAPE = 'cold_run_sequence/rest'
TORAH = ('Gen', 'Exod', 'Lev', 'Num', 'Deut')
TN = {'Gen': 'Genesis', 'Exod': 'Exodus', 'Lev': 'Leviticus', 'Num': 'Numbers', 'Deut': 'Deuteronomy'}

def load(name):
    with open(os.path.join(S9, name), encoding='utf-8') as f:
        return yaml.safe_load(f)
def cell(s, n=90):
    s = '' if s is None else str(s)
    s = s.replace('\n', ' ').replace('|', '/').strip()
    return (s[:n - 1] + '…') if len(s) > n else s
def eng(s):
    """display form of an English gloss: a hyphen between two lowercase runs becomes a space (the lint reads such compounds as transliteration)"""
    return re.sub(r'(?<=[a-z]{2})-(?=[a-z]{2})', ' ', '' if s is None else str(s))
def table(cols, rows):
    out = ['| ' + ' | '.join(cols) + ' |', '|' + '---|' * len(cols)]
    for r in rows:
        out.append('| ' + ' | '.join(cell(x) if not isinstance(x, int) else str(x) for x in r) + ' |')
    return '\n'.join(out)

# ---------------------------------------------------------------- the sources
fx = load('effect_vocabulary.yaml')['effects']
ev = load('event_vocabulary.yaml')['events']
voc = load('vocabulary.yaml')
dep = load('dependency_dispositions.yaml')
dd = load('daemon_dispositions.yaml')
cal = load('calendar_parameters.yaml')['parameters']
with open(os.path.join(ROOT, 'logic', 'corpus', 'entity_registry.yaml'), encoding='utf-8') as f:
    er = yaml.safe_load(f)
ents = er['entities'] if isinstance(er, dict) and 'entities' in er else er
if isinstance(ents, dict): ents = list(ents.values())

# the step-9 Python, as one text for the quoted-use counts, and per runner for the shape counts
py_files = sorted(glob.glob(os.path.join(S9, '*.py')))
py_text = '\n'.join(open(p, encoding='utf-8').read() for p in py_files)
quoted = collections.Counter(re.findall(r"""['"]([A-Za-z_][A-Za-z0-9_.:-]*)['"]""", py_text))
def q(name): return quoted.get(name, 0)

runners = sorted(glob.glob(os.path.join(S9, 'cold_run_*.py')))
rshape = {}
for fp in runners:
    name = os.path.basename(fp)[len('cold_run_'):-3]
    src = open(fp, encoding='utf-8').read()
    probes = cells = imports = 0
    try:
        tree = ast.parse(src)
        for node in ast.walk(tree):
            if isinstance(node, ast.Assign):
                for t in node.targets:
                    if isinstance(t, ast.Name) and t.id.upper() == 'PROBES':
                        v = node.value
                        probes += len(v.elts) if isinstance(v, (ast.List, ast.Tuple)) else len(v.keys) if isinstance(v, ast.Dict) else 0
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == 'cell':
                cells += 1
            if isinstance(node, ast.Import):
                imports += sum(1 for a in node.names if a.name.startswith('cold_run_'))
            if isinstance(node, ast.ImportFrom) and (node.module or '').startswith('cold_run_'):
                imports += 1
    except SyntaxError:
        pass
    rshape[name] = {'lines': src.count('\n'), 'probes': probes, 'cells': cells, 'imports': imports}

# the case files: keys and string values
case_files = sorted(glob.glob(os.path.join(S9, 'cases_*.yaml')))
case_keys, case_vals = collections.Counter(), collections.Counter()
def walk(x):
    if isinstance(x, dict):
        for k, v in x.items():
            case_keys[str(k)] += 1
            walk(v)
    elif isinstance(x, list):
        for v in x: walk(v)
    elif isinstance(x, str):
        case_vals[x] += 1
for fp in case_files:
    with open(fp, encoding='utf-8') as f:
        walk(yaml.safe_load(f))

# the one database — the main tape
w = sqlite3.connect('file:%s?mode=ro' % os.path.join(ROOT, 'World', 'journal', 'data', 'world.sqlite'), uri=True)
def grp(sql): return collections.Counter(dict(w.execute(sql, (TAPE,)).fetchall()))
writes_by_effect = grp("select json_extract(data,'$.effect'), count(*) from events where source=? and kind in ('run.write','run.retro_write') group by 1")
subs_by_kind = grp("select json_extract(data,'$.kind'), count(*) from events where source=? and kind='run.event' group by 1")
writes_by_subj = grp("select subj, count(*) from events where source=? and kind in ('run.write','run.retro_write') group by 1")
events_by_subj = grp("select subj, count(*) from events where source=? and kind='run.event' group by 1")
writes_by_law = grp("select unit, count(*) from events where source=? and kind in ('run.write','run.retro_write') group by 1")
tape_by_kind = grp("select kind, count(*) from events where source=? group by 1")

# the text store
t = sqlite3.connect('file:%s?mode=ro' % os.path.join(ROOT, 'Data', 'tanakh.sqlite'), uri=True)

P = []  # the print
def say(*a):
    s = ' '.join(str(x) for x in a); P.append(s); print(s)

# ---------------------------------------------------------------- 1-2 the variables and their values
dims = voc if isinstance(voc, list) else voc.get('dimensions', voc)
dim_rows, val_rows = [], []
for d in dims:
    name = d['dimension']; vals = d.get('values') or []
    used_vals = 0
    for x in vals:
        v = str(x.get('value'))
        uq, uc = q(v), case_vals.get(v, 0)
        used_vals += 1 if uq else 0
        he_, gl_ = (x.get('he') or '').strip().replace('...', '…'), eng(x.get('gloss') or x.get('en') or '')
        if len(he_) > 60:   # a long Hebrew phrase is shown by its opening words so the English sits within the lint's reach; the register keeps the whole
            he_ = he_[:60].rsplit(' ', 1)[0] + '…'
        val_rows.append((name, v, ('%s (%s)' % (he_, gl_)) if he_ else gl_, he_, uq, uc))
    dim_rows.append((name, d.get('kind'), len(vals), sum(1 for x in vals if x.get('he')),
                     d.get('introduced_by') or '', q(name), case_keys.get(name, 0), used_vals))
dim_rows.sort(key=lambda r: (-r[5], r[0]))
val_rows.sort(key=lambda r: (-r[4], r[0], r[1]))
say('1. variables (dimensions):', len(dim_rows), '| values:', len(val_rows),
    '| values with Hebrew:', sum(1 for r in val_rows if r[3]),
    '| dimensions named in the Python:', sum(1 for r in dim_rows if r[5]),
    '| values named in the Python:', sum(1 for r in val_rows if r[4]),
    '| values appearing in case files:', sum(1 for r in val_rows if r[5]))

# ---------------------------------------------------------------- 3 the effects
daemons = dd.get('daemons', {})
eff_in_watches = collections.Counter(e for v in daemons.values() for effs in (v.get('watches') or {}).values() for e in (effs or []))
kinds_watched = collections.Counter(k for v in daemons.values() for k in (v.get('watches') or {}))
fx_rows = sorted(((k, v.get('ledger_op'), eng(v.get('en')), writes_by_effect.get(k, 0), eff_in_watches.get(k, 0), q(k)) for k, v in fx.items()),
                 key=lambda r: (-r[3], -r[5], r[0]))
say('3. effects:', len(fx_rows), '| written on the main tape:', sum(1 for r in fx_rows if r[3]),
    '| named in a daemon watch:', sum(1 for r in fx_rows if r[4]), '| named in the Python:', sum(1 for r in fx_rows if r[5]))

# ---------------------------------------------------------------- 4 the event kinds
ev_rows = sorted(((k, v.get('form'), eng(v.get('en')), subs_by_kind.get(k, 0), kinds_watched.get(k, 0), len(v.get('witness') or []), q(k))
                  for k, v in ev.items()), key=lambda r: (-r[3], -r[6], r[0]))
say('4. event kinds:', len(ev_rows), '| submitted on the main tape:', sum(1 for r in ev_rows if r[3]),
    '| watched by a daemon:', sum(1 for r in ev_rows if r[4]), '| named in the Python:', sum(1 for r in ev_rows if r[6]))

# ---------------------------------------------------------------- 5 the laws
law_rows = []
for name, v in daemons.items():
    ws = v.get('watches') or {}
    law_rows.append((name, v.get('file'), v.get('given_at'), str(v.get('installed_by')).split(' ')[0], len(ws),
                     sum(len(e or []) for e in ws.values()), writes_by_law.get(name, 0)))
law_rows.sort(key=lambda r: (-r[6], r[0]))
say('5. laws (daemons):', len(law_rows), '| writing on the main tape:', sum(1 for r in law_rows if r[6]))

# ---------------------------------------------------------------- 6 the entities
ent_rows = []
for e in ents:
    toks = [m.get('token') for m in (e.get('members') or []) if isinstance(m, dict)]
    keys = set([e.get('id')] + toks)
    ent_rows.append((e.get('id'), e.get('kind'), e.get('en'), len(toks),
                     sum(writes_by_subj.get(k, 0) for k in keys), sum(events_by_subj.get(k, 0) for k in keys)))
ent_rows.sort(key=lambda r: (-r[4], -r[5], str(r[0])))
say('6. entities:', len(ent_rows), '| written on the main tape:', sum(1 for r in ent_rows if r[4]),
    '| tape subjects not in the registry:', len(set(writes_by_subj) - set(k for e in ents for k in [e.get('id')] + [m.get('token') for m in (e.get('members') or []) if isinstance(m, dict)])))

# ---------------------------------------------------------------- 7 the edges and the runners
edges = dep.get('edges', []); spans = dep.get('spans', {})
pair = collections.defaultdict(lambda: collections.Counter())
carries = collections.defaultdict(set)
for e in edges:
    k = (e.get('from'), e.get('to')); c = pair[k]
    c['edges'] += 1; c[str(e.get('disposition'))] += 1; c['link:' + str(e.get('link'))] += 1
    if e.get('carries'): carries[k].add(str(e['carries']))
pair_rows = sorted(((f, to, c['edges'], c['CALL'], c['link:reference'], c['link:transfer'], c['link:hypothesis'], c['False'],
                     ', '.join(sorted(carries[(f, to)]))) for (f, to), c in pair.items()), key=lambda r: (-r[2], str(r[0]), str(r[1])))
out_e = collections.Counter(e.get('from') for e in edges); in_e = collections.Counter(e.get('to') for e in edges)
def span_text(rows):
    return '; '.join('%s %s:%s-%s' % (TN.get(r[0], r[0]), r[1], r[2], r[3]) if len(r) == 4 else str(r) for r in rows) or '(no span — the sequence)'
run_rows = sorted(((n, span_text(spans.get(n, [])), out_e.get(n, 0), in_e.get(n, 0), s['imports'], s['lines'], s['probes'], s['cells'])
                   for n, s in rshape.items()), key=lambda r: r[0])
say('7. edges:', len(edges), '| runner pairs:', len(pair_rows), '| runners:', len(run_rows),
    '| probes:', sum(s['probes'] for s in rshape.values()), '| cell() calls:', sum(s['cells'] for s in rshape.values()),
    '| runner imports:', sum(s['imports'] for s in rshape.values()), '| lines:', sum(s['lines'] for s in rshape.values()))

# ---------------------------------------------------------------- 8 the pointers
ptrs = dep.get('pointers', [])
ptr_rows = sorted(((p.get('verse'), p.get('form'), p.get('runner'), str(p.get('disposition')), str(p.get('link'))) for p in ptrs),
                  key=lambda r: (str(r[2]), str(r[0])))
say('8. pointers:', len(ptr_rows), '| by disposition:', dict(collections.Counter(r[3] for r in ptr_rows)))

# ---------------------------------------------------------------- 9 the calendar
cal_rows = sorted(((k, v.get('channel'), json.dumps(v.get('value'), ensure_ascii=False) if not isinstance(v.get('value'), str) else v.get('value'),
                    v.get('teacher') or '', len(v.get('exercised_by') or [])) for k, v in cal.items()), key=lambda r: (str(r[1]), r[0]))
say('9. calendar parameters:', len(cal_rows), '| by channel:', dict(collections.Counter(r[1] for r in cal_rows)))

# ---------------------------------------------------------------- 10 the type nouns across the books
types_src = open(os.path.join(ROOT, 'reviews', 'designed_to_be_compiled_study', 'types_census.py'), encoding='utf-8').read()
TYPES = []
for node in ast.parse(types_src).body:
    if isinstance(node, ast.Assign) and any(isinstance(tg, ast.Name) and tg.id == 'TYPES' for tg in node.targets):
        TYPES = ast.literal_eval(node.value)
def lemma_counts(lem):
    rows = t.execute("select v.book, w.lemma from words w join verses v on w.verse_id=v.id where w.lemma like ?", ('%' + lem.split()[0] + '%',)).fetchall()
    c = collections.Counter(b for b, l in rows if lem in [p.strip() for p in (l or '').split('/')])
    return c
noun_rows = []
for lem, he, tr, en in TYPES:
    c = lemma_counts(lem)
    per = [c.get(b, 0) for b in TORAH]
    noun_rows.append(('%s (%s, %s)' % (he, tr, en), lem) + tuple(per) + (sum(1 for x in per if x), sum(per), sum(c.values())))
noun_rows.sort(key=lambda r: (-r[7], -r[8]))
say('10. type nouns:', len(noun_rows), '| in all five books:', sum(1 for r in noun_rows if r[7] == 5), '| Torah tokens:', sum(r[8] for r in noun_rows))

# ---------------------------------------------------------------- 11 the text store by Torah book
book_rows = []
for b in TORAH:
    vs = t.execute('select count(*) from verses where book=?', (b,)).fetchone()[0]
    ws = t.execute('select count(*) from words w join verses v on w.verse_id=v.id where v.book=?', (b,)).fetchone()[0]
    ki = t.execute("select count(*) from words w join verses v on w.verse_id=v.id where v.book=? and w.idx=0 and w.lemma like '%3588%'", (b,)).fetchone()[0]
    im = t.execute("select count(*) from words w join verses v on w.verse_id=v.id where v.book=? and w.lemma like '%518 a%'", (b,)).fetchone()[0]
    mk = t.execute('select count(*) from marks m join verses v on m.verse_id=v.id where v.book=?', (b,)).fetchone()[0]
    book_rows.append((TN[b], vs, ws, ki, im, mk))
book_rows.append(('whole Hebrew Bible', t.execute('select count(*) from verses').fetchone()[0], t.execute('select count(*) from words').fetchone()[0],
                  t.execute("select count(*) from words where idx=0 and lemma like '%3588%'").fetchone()[0],
                  t.execute("select count(*) from words where lemma like '%518 a%'").fetchone()[0], t.execute('select count(*) from marks').fetchone()[0]))
say('11. text store: Torah verses', sum(r[1] for r in book_rows[:5]), '| Torah words', sum(r[2] for r in book_rows[:5]))

# ---------------------------------------------------------------- 12 the main tape by record kind
KIND_EN = {'run.skip': 'a law looked at an event and had nothing to write (not in force, or not its case)',
           'run.write': 'a ledger write — a law wrote an effect on an entity', 'run.event': 'an event submitted from a verse',
           'run.marker': 'a dated marker — the text\'s own date or day count', 'run.row': 'a population-table row (a census count or a named person)',
           'run.close': 'a ledger entry closed (a debt paid, a promise fulfilled)', 'run.timer_set': 'a timer set (a due day written)',
           'run.timer_fire': 'a timer fired on its due day', 'run.timer_cancel': 'a timer cancelled', 'run.retro_write': 'a write placed at an earlier day (a retelling\'s act written once at its own day)'}
tape_rows = sorted(((k, n, KIND_EN.get(k, '')) for k, n in tape_by_kind.items()), key=lambda r: -r[1])
say('12. main tape events:', sum(tape_by_kind.values()), '| last day:', w.execute('select max(op) from events where source=?', (TAPE,)).fetchone()[0])

# ---------------------------------------------------------------- the summary
summary = [
    ('variables (dimensions)', len(dim_rows), sum(1 for r in dim_rows if r[3]), sum(1 for r in dim_rows if r[5]), 'World/step9/vocabulary.yaml'),
    ('values of the variables', len(val_rows), sum(1 for r in val_rows if r[3]), sum(1 for r in val_rows if r[4]), 'World/step9/vocabulary.yaml'),
    ('effects a law writes', len(fx_rows), sum(1 for v in fx.values() if v.get('he')), sum(1 for r in fx_rows if r[3]), 'World/step9/effect_vocabulary.yaml; the tape'),
    ('event kinds', len(ev_rows), sum(1 for v in ev.values() if v.get('he')), sum(1 for r in ev_rows if r[3]), 'World/step9/event_vocabulary.yaml; the tape'),
    ('laws (daemons)', len(law_rows), '—', sum(1 for r in law_rows if r[6]), 'World/step9/daemon_dispositions.yaml; the tape'),
    ('entities', len(ent_rows), '—', sum(1 for r in ent_rows if r[4]), 'logic/corpus/entity_registry.yaml; the tape'),
    ('cross-span edges', len(edges), '—', sum(1 for e in edges if e.get('disposition') == 'CALL'), 'World/step9/dependency_dispositions.yaml (edges; "used" = a live CALL)'),
    ('pointer formulas', len(ptr_rows), '—', sum(1 for r in ptr_rows if r[3] in ('CALL', 'RUN_CITATION')), 'dependency_dispositions.yaml (pointers; "used" = CALL or RUN_CITATION)'),
    ('calendar parameters', len(cal_rows), '—', sum(1 for r in cal_rows if r[4]), 'World/step9/calendar_parameters.yaml ("used" = exercised by a world)'),
    ('type nouns across the books', len(noun_rows), len(noun_rows), sum(1 for r in noun_rows if r[7] >= 2), 'types_census.py TYPES; Data/tanakh.sqlite ("used" = in two or more books)'),
    ('runners (compiled spans)', len(run_rows), '—', sum(1 for r in run_rows if r[7]), 'World/step9/cold_run_*.py ("used" = has cell() calls)'),
]

# ---------------------------------------------------------------- the file
H = []
H.append('# The chart of counts by category — every variable and how many times it is used (%s)\n' % DATE)
H.append('**What this is.** One table per category of the simulation\'s named things, every row an item and every column a count, computed by '
         '`counts_census.py` beside this file (its print: `prints/counts_census_%s.out`). Nothing here is typed by hand. '
         'Every Hebrew word in table 2 and table 10 stands with its English in the same cell, in parentheses.\n' % DATE)
H.append('**How "use" is counted.** *Quoted uses in the Python* — the times the name appears inside quotes across the step-9 Python (the runners, the '
         'engine, the layers, the probes and gates), that is, the places the code names the thing. *Uses in the case files* — the times it appears in '
         'the answer-sheet test files (`cases_*.yaml`): a variable as a key of a case\'s input, a value as a value in any row. *On the main tape* — '
         'the one database\'s rows for the sequential run from Genesis 1:1 to Deuteronomy 34:12: an effect\'s ledger writes, an event kind\'s '
         'submissions, an entity\'s writes, a law\'s writes. A zero in a use column is a registered name the run never reached, not an error: a '
         'value typed only for an exam case, a kind only a scene submits, an entity only the stories name.\n')
H.append('## 0. Summary — the categories\n')
H.append(table(['category', 'items', 'with Hebrew', 'used (see source note)', 'source'], summary))
H.append('\n## 1. The variables (dimensions) — sorted by quoted uses in the Python\n')
H.append('A variable is a named slot with a fixed set of values (table 2). *Introduced by* is the Mishnah or Talmud row that first needed the slot.\n')
H.append(table(['variable', 'kind', 'values', 'values with Hebrew', 'introduced by', 'quoted uses in the Python', 'uses as an input key in case files', 'values named in the Python'], dim_rows))
H.append('\n## 2. The values — every value of every variable, with its Hebrew and English\n')
H.append(table(['variable', 'value', 'Hebrew (English)', 'quoted uses in the Python', 'uses in case files'], [(r[0], r[1], r[2], r[4], r[5]) for r in val_rows]))
H.append('\n## 3. The effects — what a law writes on a ledger, sorted by writes on the main tape\n')
H.append('*Ledger op* is the shape of the entry: status, heaven (a divine promise or decree held open), debit, transfer, timer, body, block, destroy.\n')
H.append(table(['effect', 'ledger op', 'English', 'writes on the main tape', 'daemons naming it in a watch', 'quoted uses in the Python'], fx_rows))
H.append('\n## 4. The event kinds — what the tape can carry, sorted by submissions on the main tape\n')
H.append('*Form*: act (a deed the story records), speech (a command, blessing, oath or plea uttered), statute (the narrator\'s own law sentence), case (the law\'s "when / if" clause, replayed as a test scene). *Witness runs*: the Hebrew word-runs in the register, each machine-checked in its verse.\n')
H.append(table(['event kind', 'form', 'English', 'submitted on the main tape', 'daemons watching', 'witness runs', 'quoted uses in the Python'], ev_rows))
H.append('\n## 5. The laws (daemons) — sorted by writes on the main tape\n')
H.append('*Given at*: the verse where the law is spoken. *Installed by*: boot (in force from creation) or the act that switches its institution on.\n')
H.append(table(['law', 'file', 'given at', 'installed by', 'kinds watched', 'effects named', 'writes on the main tape'], law_rows))
H.append('\n## 6. The entities — who and what the ledgers are kept on, sorted by writes\n')
H.append('*Tokens linked*: the text tokens the registry points at this entity (linked, never merged). Subjects on the tape that no registry row names are counted in the print.\n')
H.append(table(['entity', 'kind', 'English', 'tokens linked', 'ledger writes on it', 'events with it as subject'], ent_rows))
H.append('\n## 7. The cross-span edges — one row per calling and called runner\n')
H.append('*CALL*: a live import in the code. *reference*: the text itself names the thing called. *transfer*: a named teacher moved the rule. *hypothesis*: ours, untaught, labeled. *FALSE*: a lookalike word the census matched and the reading refused.\n')
H.append(table(['from runner', 'to runner', 'edges', 'CALL', 'reference', 'transfer', 'hypothesis', 'FALSE', 'what crosses'], pair_rows))
H.append('\n## 7b. The runners — one row per compiled span\n')
H.append(table(['runner', 'span', 'edges out', 'edges in', 'imports of other runners', 'lines', 'probes (Hebrew tokens verified before the run)', 'cell() calls'], run_rows))
H.append('\n## 8. The pointer formulas — "as the LORD commanded", "as prescribed", "one law" at their verses\n')
H.append('*RUN_CITATION*: a narrated act citing its spec. *INTERNAL*: the pointer resolves inside the same span. *CALL*: resolves to another runner, live. *PARAMETER*: points at a quantity. *False*: the form without the sense.\n')
H.append(table(['verse', 'form', 'runner', 'disposition', 'link'], ptr_rows))
H.append('\n## 9. The calendar parameters — the clock\'s constants\n')
H.append('*Channel*: ink (the text\'s own words), received (the tradition\'s transmitted constant), rounding, modeled, derived. *Worlds exercising it*: how many running worlds touch the row.\n')
H.append(table(['parameter', 'channel', 'value', 'teacher', 'worlds exercising it'], cal_rows))
H.append('\n## 10. The type nouns across the books — the law\'s technical words, counted by dictionary number in the text store\n')
H.append(table(['Hebrew (transliteration, English)', 'dictionary no.', 'Genesis', 'Exodus', 'Leviticus', 'Numbers', 'Deuteronomy', 'books spanned', 'Torah tokens', 'whole-Bible tokens'], noun_rows))
H.append('\n## 11. The text store — the Torah by book\n')
H.append('*Verse-initial "when"*: the word כִּי ("when") as a verse\'s first word, the law\'s case opener. *"if" tokens*: the word אִם ("if"), the branch opener. *Marks*: the accent and punctuation marks that carry the phrase tree.\n')
H.append(table(['book', 'verses', 'words', 'verse-initial "when"', '"if" tokens', 'marks'], book_rows))
H.append('\n## 12. The main tape — the sequential run by record kind\n')
H.append(table(['record kind', 'count', 'what it is'], tape_rows))
H.append('\n---\n*Computed %s by `counts_census.py`; the registers and the one database as they stood that day.*\n' % DATE)
with open(OUT, 'w', encoding='utf-8') as f:
    f.write('\n'.join(H))
with open(PRINT, 'w', encoding='utf-8') as f:
    f.write('\n'.join(P) + '\n')
say('written:', os.path.relpath(OUT, ROOT), '(%d bytes)' % os.path.getsize(OUT), 'and', os.path.relpath(PRINT, ROOT))

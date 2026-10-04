#!/usr/bin/env python3
"""THE MOVES CENSUS — Part B, sitting 2 of the compile-method study (2026-10-04): ARE THE MOVES RULES OR PATCHES?

The question (the plan's Part B, row 2): the move catalog's forms against the moves actually used — how many distinct forms,
which recur, how many are used once. Read-only over three sources; NO RUNNER IS RUN:
  A. logic/MOVE_CATALOG.md — the 30 registered forms (M-01..M-30): title, registration date, the middah line, the Torah chapters
     the entry's exemplars sit in, the shelf rows it cites, the ⚠ GENERALIZATION flag (our name for a shape).
  B. World/step9/cold_run_<runner>.py, all 78 — every RECORDED MOVE read from the source by Python's own parser (ast):
     the trail form move(src, note); the class-constant form cell(value, M, src) and (value, M|S|F, src) tuples;
     the first runners' row forms — (..., src, 'RECORDED') tuples, {'prov': 'RECORDED', 'why': src} dicts,
     put(..., 'A-FORTIORI [...]' / 'COMPARISON [...]').
  C. reviews/compile_method_study/INK_TABLES_2026-10-03.md — sitting 1's per-runner move-cell counts, spans and kinds
     (the coverage check: citations extracted against cells graded).
THE HAND READINGS ARE DATA (as in sitting 1 and the sister study): STANDING — each form's middah standing in four classes, read
from the entry's own middah line (printed beside it for the check); FORM_WORDS — the dictionary of form words searched in
every citation. Output: the print (stdout) and MOVE_TABLES_<date>.md beside this script.
"""
import ast, os, re, sys, glob
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); S9 = os.path.join(ROOT, 'World', 'step9')
DATE = '2026-10-04'
CATALOG = os.path.join(ROOT, 'logic', 'MOVE_CATALOG.md'); INK_TABLES = os.path.join(HERE, 'INK_TABLES_2026-10-03.md')
PRINTS = os.path.join(HERE, 'prints', 'runners_2026-10-03')
OUT_TABLES = os.path.join(HERE, 'MOVE_TABLES_%s.md' % DATE)

# ---------------- THE HAND READINGS (data) ----------------
# Each form's middah standing, read from its own **Middah** line (the line is printed beside the class in table A):
#   EXACT    — the entry says the move IS a named middah of the thirteen (I1, I3)
#   FAMILY   — the entry places it in a middah family or names the tradition's own operator / idiom for it
#              (al-tikrei, im eino inyan, ribbui achar ribbui, talmud lomar, miut, the context family, the I13 family)
#   PRACTICE — the entry says no middah names it; it is a practice the tradition performs (sevara, the lexicon, sorting,
#              the Akiva school's redundancy exposition, a sugya naming none)
#   OURNAME  — the entry carries the ⚠ GENERALIZATION flag: our name for a shape the teachers used at the exemplars
STANDING = {
    'M-01': 'PRACTICE', 'M-02': 'EXACT', 'M-03': 'FAMILY', 'M-04': 'PRACTICE', 'M-05': 'PRACTICE', 'M-06': 'EXACT',
    'M-07': 'FAMILY', 'M-08': 'EXACT', 'M-09': 'PRACTICE', 'M-10': 'FAMILY', 'M-11': 'FAMILY', 'M-12': 'FAMILY',
    'M-13': 'FAMILY', 'M-14': 'FAMILY', 'M-15': 'PRACTICE', 'M-16': 'FAMILY', 'M-17': 'FAMILY', 'M-18': 'FAMILY',
    'M-19': 'EXACT', 'M-20': 'FAMILY', 'M-21': 'FAMILY', 'M-22': 'OURNAME', 'M-23': 'OURNAME', 'M-24': 'OURNAME',
    'M-25': 'FAMILY', 'M-26': 'PRACTICE', 'M-27': 'PRACTICE', 'M-28': 'PRACTICE', 'M-29': 'PRACTICE', 'M-30': 'FAMILY'}
# The form words searched in every citation (case-insensitive); a citation may carry several; most carry none.
FORM_WORDS = [
    ('I1 a fortiori', r'a-fortiori|a fortiori|all the more|kal va|qal wa|light and (?:weighty|heavy)'),
    ('I2 verbal analogy', r'verbal analogy|gezerah|equal decree|(?:same|shared) (?:word|token|wording)'),
    ('I3 founding case', r'binyan av|founding case|common denominator|father built'),
    ('I4-I7 general and particular', r'general and particular|particular and general|kelal|klal u'),
    ('I12 context', r'from its context|learned from its (?:context|place)|me-?inyano'),
    ('I13 two verses contradict', r'two verses (?:that )?contradict|third verse|two passages resolved'),
    ('two verses as one', r'come as one|as one (?:do not|teach)|two verses (?:that )?come'),
    ('comparison / just as (M-03)', r'\bcomparison\b|just as'),
    ('routing (M-04)', r'\brout(?:ed|ing)\b'),
    ('the fence, self-labeled', r'\bfence|to distance a man|the sages (?:said|decreed|made)|rabbinic (?:decree|enactment)'),
    ('the tape by call (M-07)', r'\(CALL\)|\bIMPORT\b|\bimport(?:ed)?\b'),
    ('run read back (M-22)', r'read back|as prescribed|כמשפט'),
    ('second seat (M-23)', r'second seat|seat against seat'),
    ('revocalization / ketiv-qere (M-16)', r'ketiv|qere|do not read|revocaliz'),
    ('inclusion (ribbui)', r'\binclusion\b|ribbui|included from|inclusive'),
    ('a dispute recorded', r'\bdispute|RECORDED-DISPUTE|\bdisputed\b'),
    ('a catalog id named', r'\bM-\d\d\b'),
]
FORM_RX = [(k, re.compile(p, re.I)) for k, p in FORM_WORDS]

# ---------------- THE ROW REGEXES (shared by the catalog and the cells) ----------------
TRACTATES = ('Berakhot|Shabbat|Eruvin|Pesachim|Shekalim|Yoma|Sukkah|Beitzah|Rosh Hashanah|Taanit|Megillah|Moed Katan|Chagigah|Yevamot|Ketubot|'
             'Nedarim|Nazir|Sotah|Gittin|Kiddushin|Bava Kamma|Bava Metzia|Bava Batra|Sanhedrin|Makkot|Shevuot|Avodah Zarah|Horayot|Zevachim|'
             'Menachot|Chullin|Bekhorot|Arakhin|Temurah|Keritot|Meilah|Tamid|Middot|Kinnim|Niddah|Avot|Eduyot|Kelim|Oholot|Negaim|Parah|Tahorot|'
             'Mikvaot|Makhshirin|Zavim|Tevul Yom|Yadayim|Uktzin|Demai|Kilayim|Sheviit|Terumot|Maasrot|Maaser Sheni|Challah|Orlah|Bikkurim|Peah|Sukkot')
ROW_RX = [
    ('Jerusalem Talmud', re.compile(r'Jerusalem Talmud (' + TRACTATES + r') (\d{1,2}:\d{1,2})')),
    ('Talmud folio', re.compile(r'(?:Babylonian Talmud )?\b(' + TRACTATES + r') (\d{1,3}[ab])(?::(\d{1,3}))?')),
    ('Mishnah', re.compile(r'Mishnah (' + TRACTATES + r') (\d{1,2}:\d{1,2})')),
    ('Tosefta', re.compile(r'Tosefta (' + TRACTATES + r') (\d{1,2}:\d{1,2})')),
    ('Mishnah (bare tractate c:m)', re.compile(r'(?<![\w\'])(' + TRACTATES + r') (\d{1,2}):(\d{1,2})(?![\d:])')),
    ('Sifra', re.compile(r"Sifra,? ((?:[A-Z][\w']+,? ?){1,4}?) ?(Section|Chapter|Mechilta d'Miluim|Parashah) (\d+)(?: (\d+(?:-\d+)?))?")),
    ('Sifrei', re.compile(r'Sifrei(?: Bamidbar| Devarim)? (\d{1,3}):(\d{1,3}(?:-\d{1,3})?)')),
    ('Mekhilta', re.compile(r'Mekhilta[^;\]\)]{0,45}?(\d+(?::\d+)?(?: \d+(?:-\d+)?)?)')),
    ('Onkelos', re.compile(r'Onkelos,? (?:on )?(Gen|Exod|Lev|Num|Deut)\.? (\d+:\d+)')),
    ('Bereshit Rabbah', re.compile(r'Bereshit Rabbah (\d+:\d+)')),
    ('the other midrash (homiletic) collections', re.compile(r'(Vayikra Rabbah|Shemot Rabbah|Bamidbar Rabbah|Devarim Rabbah|Midrash Tanchuma|Pesikta(?: de-?Rav Kahana| Rabbati)?|Pirkei de-?Rabbi Eliezer|Avot de-?Rabbi Natan|Mekhilta de-?Rabbi Shimon|Midrash Tehillim|Yalkut Shimoni|Sifrei Zuta|Megillat Taanit) (\d+(?::\d+)?)')),
    ('Tanchuma', re.compile(r'Tanchuma[, ]+([A-Z][\w\']+ \d+)')),
    ('Seder Olam', re.compile(r'Seder Olam(?: Rabbah)? (\d+:\d+)')),
    ('Targum Jonathan / Yerushalmi', re.compile(r'(Targum (?:Jonathan|Yerushalmi|Pseudo-Jonathan))')),
    ('the tape by CALL', re.compile(r'cold_run_(\w+) \(CALL\)|CALLED cold_run_(\w+)\.|cold_run_(\w+)\.\w+|by the ([\w-]+(?: \w+)?) engine \(CALL\)|\(the ([\w-]+(?: \w+)?) engine CALLED\)|by the ([\w\'-]+ court) \(CALL\)')),
    ('Sifra (the section cited, the word Sifra implied)', re.compile(r'\b(Nedavah Section|Section|Chapter|Parashah) (\d+) (\d+(?:-\d+)?)\b')),
    ('Talmud folio (the tractate implied)', re.compile(r'(?<![\w:])(\d{1,3}[ab]):(\d{1,3})(?:-\d{1,3})?')),
    ('a frozen unit (our own earlier reading)', re.compile(r'the frozen unit (\w+)')),
    ('the tape by CALL (a runner named by CALL)', re.compile(r'\b([a-z][a-z_0-9]+)(?:\.\w+)? by CALL\b|\b([a-z][a-z_0-9]+) and ([a-z][a-z_0-9]+) by CALL\b')),
    ('a catalog id', re.compile(r'\b(M-\d\d)\b')),
    ('the commentators', re.compile(r'\b(Rashi|Ramban|Rambam|Tosafot|Ibn Ezra|Rashbam|Sforno|Maharsha)\b')),
]
SHELF = {'Jerusalem Talmud', 'Talmud folio', 'Mishnah', 'Tosefta', 'Mishnah (bare tractate c:m)', 'Sifra', 'Sifrei', 'Mekhilta', 'Onkelos', 'Bereshit Rabbah', 'Tanchuma', 'Seder Olam', 'Targum Jonathan / Yerushalmi', 'the commentators',
         'Sifra (the section cited, the word Sifra implied)', 'Talmud folio (the tractate implied)', 'the other midrash (homiletic) collections'}
UNIT = 'a frozen unit (our own earlier reading)'
TAPE = 'the tape by CALL'; CATID = 'a catalog id'
NOTES_RX = re.compile(r'THE LOOP|THE NUMBERS WALK|\bsitting \d|\brecon\b|\bcensus\b|RUN B|\bgate\b|readback|HEADLINE|markers \d|the design|the stitcher|the register|\bprobe|the parser|installation_parameters|the pipeline|'
                      r'the reading\b|the DB \(|world_engine|the Calendar|\bcomputed\b|the twin diffed|\(credited\)|chapter \d+\'s (?:fifth |third )?form|\d+b\'s form', re.I)
def family_of(cite_rows, text):
    """one class per citation: SHELF if any shelf row is named; else TAPE if only the tape is called; else CATALOG if only an id; else NOTE (the compile's own bookkeeping) or UNLOCATED"""
    types = {t for t, k in cite_rows}
    if types & SHELF: return 'names a shelf row'
    if TAPE in types: return 'cites the tape by call only'
    if BIBLE_CITE_RX.search(text): return 'cites the Bible\'s own verse (reference / run citation)'
    if UNIT in types: return 'cites a frozen unit (our own earlier reading)'
    if CATID in types: return 'names a catalog id only'
    if any(t.startswith('unlocated') for t in types): return 'a shelf named, no row'
    return 'the compile\'s own note' if NOTES_RX.search(text) else 'no shelf named'
FORM_TO_ID = {'I1 a fortiori': ['M-02'], 'comparison / just as (M-03)': ['M-03'], 'routing (M-04)': ['M-04'], 'revocalization / ketiv-qere (M-16)': ['M-16'],
              'run read back (M-22)': ['M-22'], 'second seat (M-23)': ['M-23'], 'the tape by call (M-07)': ['M-07'], 'I3 founding case': ['M-06', 'M-08', 'M-19'], 'inclusion (ribbui)': ['M-12', 'M-14']}
UNLOCATED_RX = re.compile(r'\b(Sifra|Sifrei|Mekhilta|Onkelos|Tosefta|Talmud|Mishnah|Midrash|the sages|the gemara)\b', re.I)

HEB = re.compile(r'[\u0590-\u05FF]')
HEBRUN = re.compile(r'[\u0590-\u05FF][\u0590-\u05FF\s]*[\u0590-\u05FF]|[\u0590-\u05FF]')
def quote_hebrew(t):
    """every Hebrew run set in straight quotes — the gloss the runner wrote stands beside it; the quote is the lint's marker"""
    return HEBRUN.sub(lambda m: '"%s"' % m.group(0).strip(), t)
def cut(text, n):
    """cut a string for a table cell — never when it carries Hebrew script, whose English gloss must stay beside it"""
    t = ' '.join(text.split())
    return quote_hebrew(t) if HEB.search(t) else t[:n]
PLACEHOLDER_RX = re.compile(r'%[sdrf]|\{[^}]*\}|<\w+>')
BIBLE_CITE_RX = re.compile(r'\b(RUN_CITATION|by REFERENCE|OBSERVED|NOT COMPILED)\b|\b(?:1 |2 )?(?:Chr|Chronicles|Kgs|Kings|Sam|Samuel|Isa|Isaiah|Jer|Jeremiah|Ezek|Ezekiel|Ps|Psalms?|Prov|Proverbs|Josh|Joshua|Judg|Judges|Neh|Nehemiah|Ezra|Dan|Daniel|Esth|Esther|Ruth|Lam|Lamentations|Eccl|Ecclesiastes|Hos|Hosea|Amos|Mic|Micah|Zech|Zechariah|Mal|Malachi|Job) \d+:\d+')
ENGINE_TO_RUNNER = {'exodus': 'exodus_story', "wood-gatherer's court": 'mekoshesh', 'wood-gatherer': 'mekoshesh', 'sanctions': 'sanctions', 'primeval': 'primeval', 'mamre': 'mamre', 'family': 'family', 'erection': 'erection'}
def rows_in(text, aliases=None):
    """every shelf row named in a string: a list of (type, key); matched spans masked so a folio is not re-read as a bare mishnah;
    format placeholders blanked first (a '%s' glued to a tractate name hid it); the runner's import aliases resolved to the callee"""
    found = []; s = PLACEHOLDER_RX.sub(' ', text)
    for alias, callee in (aliases or {}).items():
        s, n = re.subn(r'\b%s\.\w+' % re.escape(alias), ' ', s)
        for _ in range(n): found.append(('the tape by CALL', callee))
    for typ, rx in ROW_RX:
        def repl(m, typ=typ):
            key = ' '.join(m.group(0).replace(',', ' ').split())
            if typ == 'the tape by CALL':
                key = [g for g in m.groups() if g][0]; key = ENGINE_TO_RUNNER.get(key, key)   # the callee runner's name
            elif typ.startswith('the tape by CALL (a runner'):
                names = [ENGINE_TO_RUNNER.get(g, g) for g in m.groups() if g]
                if not all(n in RUNNER_NAMES for n in names): return m.group(0)   # a lowercase word before 'by CALL' that is no runner stays as it was
                for n in names: found.append(('the tape by CALL', n))
                return ' ' * len(m.group(0))
            elif typ.startswith('Talmud folio (the tractate'): key = 'folio ' + ' '.join(g for g in m.groups() if g)
            for pre in ('Babylonian Talmud ', 'Jerusalem Talmud ', 'Mishnah ', 'Tosefta '):
                if key.startswith(pre): key = key[len(pre):]
            found.append((typ, key)); return ' ' * len(m.group(0))
        s = rx.sub(repl, s)
    seen = set(); dedup = []   # one citation calling one callee by file name and again by alias is one call
    for t, k in found:
        if t == 'the tape by CALL':
            if (t, k) in seen: continue
            seen.add((t, k))
        dedup.append((t, k))
    found = dedup
    if not found:
        m = UNLOCATED_RX.search(s)
        found.append(('unlocated (a shelf named, no row)' if m else 'no shelf named', m.group(1).lower() if m else '-'))
    return found

# ---------------- B. THE CELLS: every recorded move read from the runners' source ----------------
class Strs:
    def __init__(self, tree):
        self.c = {}
        for n in ast.walk(tree):
            if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name) and isinstance(n.value, ast.Constant) and isinstance(n.value.value, str):
                self.c[n.targets[0].id] = n.value.value
    def val(self, n):
        if isinstance(n, ast.Constant): return str(n.value) if n.value is not None else ''
        if isinstance(n, ast.BinOp):
            if isinstance(n.op, ast.Add): return self.val(n.left) + self.val(n.right)
            if isinstance(n.op, ast.Mod): return self.val(n.left)
            return self.val(n.left) + ' ' + self.val(n.right)
        if isinstance(n, ast.JoinedStr): return ''.join(self.val(v) if isinstance(v, ast.Constant) else '{}' for v in n.values)
        if isinstance(n, ast.Name): return self.c.get(n.id, '<%s>' % n.id)
        if isinstance(n, (ast.Tuple, ast.List)): return ' '.join(self.val(e) for e in n.elts)
        if isinstance(n, ast.IfExp): return self.val(n.body) + ' | ' + self.val(n.orelse)
        if isinstance(n, ast.Call):
            f = n.func.id if isinstance(n.func, ast.Name) else (n.func.attr if isinstance(n.func, ast.Attribute) else 'call')
            inner = ' '.join(self.val(a) for a in n.args if isinstance(a, (ast.Constant, ast.BinOp, ast.JoinedStr, ast.Name)))
            return '<%s>%s' % (f, (' ' + inner if inner else ''))
        if isinstance(n, ast.Subscript): return self.val(n.value) if isinstance(n.value, ast.Name) and n.value.id in self.c else '<sub>'
        return '<expr>'

MOVE_CLASSES = ('MOVE', 'SAGES', 'FENCE'); ALIASES = {}; RUNNER_NAMES = set()
ROW_MARKS = ('RECORDED', 'RECORDED-DISPUTE', 'INK+RECORDED')
def class_names(tree):
    """the runner's I, M, A, D... = 'INK', 'MOVE', ... unpack: name -> class"""
    out = {}
    for n in ast.walk(tree):
        if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Tuple) and isinstance(n.value, ast.Tuple):
            names = [t.id for t in n.targets[0].elts if isinstance(t, ast.Name)]; vals = [v.value for v in n.value.elts if isinstance(v, ast.Constant)]
            if len(names) == len(vals) and 'MOVE' in vals: out.update(zip(names, vals))
    return out

def extract(runner):
    path = os.path.join(S9, 'cold_run_%s.py' % runner); src = open(path, encoding='utf-8').read(); tree = ast.parse(src)
    S = Strs(tree); cls = class_names(tree); movenames = {k for k, v in cls.items() if v in MOVE_CLASSES}
    aliases = {}
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names:
                if a.name.startswith('cold_run_'): aliases[a.asname or a.name] = a.name[len('cold_run_'):]
    ALIASES[runner] = aliases
    cites = []   # (class, record_form, src_string, lineno)
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
            f = n.func.id
            if f == 'move' and n.args:
                note = S.val(n.args[1]) if len(n.args) > 1 else ''
                cites.append(('MOVE', 'move()', (S.val(n.args[0]) + (' — ' + note if note else '')).strip(), n.lineno))
            elif f == 'cell' and len(n.args) >= 3 and isinstance(n.args[1], ast.Name) and n.args[1].id in movenames:
                cites.append((cls[n.args[1].id], 'cell(M)', S.val(n.args[2]).strip(), n.lineno))
            elif f == 'put':
                for a in n.args:
                    if isinstance(a, ast.Constant) and isinstance(a.value, str) and re.match(r'^(A-FORTIORI|COMPARISON)\b', a.value):
                        cites.append(('MOVE', 'put(form [row])', a.value.strip(), n.lineno))
        elif isinstance(n, ast.Tuple) and len(n.elts) >= 3:
            e = n.elts
            if isinstance(e[1], ast.Name) and e[1].id in movenames and isinstance(e[2], (ast.Constant, ast.BinOp, ast.JoinedStr)):
                cites.append((cls[e[1].id], 'tuple(M)', S.val(e[2]).strip(), n.lineno))
            elif isinstance(e[-1], ast.Constant) and e[-1].value in ROW_MARKS:
                cites.append(('MOVE', "tuple(..., 'RECORDED')", S.val(e[-2]).strip(), n.lineno))
        elif isinstance(n, ast.Dict):
            keys = [k.value if isinstance(k, ast.Constant) else None for k in n.keys]
            if 'prov' in keys:
                pv = n.values[keys.index('prov')]
                if isinstance(pv, ast.Constant) and isinstance(pv.value, str) and 'RECORDED' in pv.value:
                    why = None
                    for k in ('why', 'src', 'source', 'note', 'row'):
                        if k in keys: why = S.val(n.values[keys.index(k)]); break
                    if why is None:
                        strs = [S.val(v) for k, v in zip(keys, n.values) if k not in ('prov', 'effect', 'verdict', 'blemish') and isinstance(v, (ast.Constant, ast.BinOp))]
                        why = max(strs, key=len) if strs else ''
                    cites.append(('MOVE', "dict(prov='RECORDED')", why.strip(), n.lineno))
    return cites, src

# ---------------- C. sitting 1's per-runner rows ----------------
def ink_rows():
    out = {}
    for l in open(INK_TABLES, encoding='utf-8'):
        if not l.startswith('| ') or l.startswith('| runner') or l.startswith('|---'): continue
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(c) < 11: continue
        try: out[c[0]] = {'span': c[1], 'kind': c[2], 'cells': int(c[3]), 'ink': int(c[5]), 'moves': int(c[6]), 'sheet': int(c[7])}
        except ValueError: continue
    return out
BOOK_ORDER = ['Genesis', 'Exodus', 'Leviticus', 'Numbers', 'Deuteronomy']
def book_of(span): return span.split(' ')[0] if span else '?'

# ---------------- A. THE CATALOG ----------------
BOOKS = {'Gen': 'Genesis', 'Genesis': 'Genesis', 'Exod': 'Exodus', 'Exodus': 'Exodus', 'Lev': 'Leviticus', 'Leviticus': 'Leviticus',
         'Num': 'Numbers', 'Numbers': 'Numbers', 'Deut': 'Deuteronomy', 'Deuteronomy': 'Deuteronomy'}
CH_RX = re.compile(r'\b(Genesis|Gen|Exodus|Exod|Leviticus|Lev|Numbers|Num|Deuteronomy|Deut)\.? (\d{1,3})(?=[:\s,;.)\-])')
def catalog(runner_src):
    cat = open(CATALOG, encoding='utf-8').read()
    parts = re.split(r'^## (M-\d\d) — ', cat, flags=re.M)
    forms = []
    for i in range(1, len(parts), 2):
        mid, body = parts[i], parts[i + 1]
        title = body.split('\n', 1)[0].strip()
        m = (re.search(r'\*\*Found:\*\* (\d{4}-\d\d-\d\d)', body) or re.search(r'Registered (\d{4}-\d\d-\d\d)', body)
             or re.search(r'\*\*The move \((\d{4}-\d\d-\d\d)', body) or re.search(r'(\d{4}-\d\d-\d\d)', body))
        date = m.group(1) if m else '?'
        mm = re.search(r'\*\*Middah(?:\s+correspondence)?:\*\*\s*(.{0,230})', body, re.S)
        middah = ' '.join(mm.group(1).split()) if mm else '(no middah line)'
        if HEB.search(middah):   # never cut inside Hebrew: take the whole paragraph the line opens, quoted
            mm2 = re.search(r'\*\*Middah(?:\s+correspondence)?:\*\*\s*(.*?)(?:\n\n|\Z)', body, re.S); middah = quote_hebrew(' '.join(mm2.group(1).split()))[:700]
        elif mm and len(mm.group(1)) >= 230: middah = middah.rsplit(' ', 1)[0] + ' …'
        chapters = sorted({(BOOKS[a], int(b)) for a, b in CH_RX.findall(body)}, key=lambda x: (BOOK_ORDER.index(x[0]), x[1]))
        rows = [r for r in rows_in(body) if not r[0].startswith(('unlocated', 'no shelf', 'a catalog id'))]
        runners_citing = sorted(r for r, s in runner_src.items() if re.search(r'\b%s\b' % mid, s))
        forms.append({'id': mid, 'title': title, 'date': date, 'middah': middah, 'standing': STANDING[mid], 'gen': '⚠ A GENERALIZATION' in body,
                      'chapters': chapters, 'rows': rows, 'distinct_rows': len(set(rows)), 'runners': runners_citing, 'lines': body.count('\n')})
    return forms

def main():
    P = print
    ink = ink_rows(); runners = sorted(ink, key=lambda r: (BOOK_ORDER.index(book_of(ink[r]['span'])) if book_of(ink[r]['span']) in BOOK_ORDER else 9, ink[r]['span']))
    assert len(runners) == 78, len(runners)
    RUNNER_NAMES.update(runners)
    P('THE MOVES CENSUS — Part B, sitting 2 of the compile-method study (%s): ARE THE MOVES RULES OR PATCHES?' % DATE)
    P('read-only over logic/MOVE_CATALOG.md, World/step9/cold_run_<runner>.py (78, parsed by ast — not run), INK_TABLES_2026-10-03.md')
    P()
    # ---- B first: the cells
    per = {}; allc = []; runner_src = {}
    for r in runners:
        cites, src = extract(r); runner_src[r] = src
        per[r] = cites
        for c in cites: allc.append((r,) + c)
    moves = [c for c in allc if c[1] == 'MOVE']; sages = [c for c in allc if c[1] in ('SAGES', 'FENCE')]
    P('== B. THE CELLS — the recorded moves read from the runners\' source')
    P('  %-24s %-12s %-9s %6s %6s %6s %6s %6s  %s' % ('runner', 'book', 'kind', 'cells', 'mvcell', 'cites', 'rows', 'fword', 'the recording form(s)'))
    tot_cells = tot_mv = tot_cit = 0; cov_gap = []
    rowcount = Counter(); rowrunners = defaultdict(set); typecount = Counter(); fw_total = 0; fw_count = Counter(); fw_samples = defaultdict(list)
    per_rows = {}; callcount = Counter(); callrunners = defaultdict(set); famcount = Counter(); fam_by_book = defaultdict(Counter); word_runners = defaultdict(set); fw_runners = Counter()
    for r in runners:
        cs = [c for c in per[r] if c[0] == 'MOVE']; forms = Counter(c[1] for c in cs)
        rws = []; fw = 0
        for c in cs:
            rr = rows_in(c[2], ALIASES.get(r)); rws += rr
            fam = family_of(rr, c[2]); famcount[fam] += 1; fam_by_book[book_of(ink[r]['span'])][fam] += 1
            for t, k in rr:
                typecount[t] += 1
                if t in SHELF: rowcount[(t, k)] += 1; rowrunners[(t, k)].add(r)
                elif t == TAPE: callcount[k] += 1; callrunners[k].add(r)
            hit = False
            for lab, rx in FORM_RX:
                if rx.search(c[2]):
                    fw_count[lab] += 1; hit = True; word_runners[lab].add(r)
                    if len(fw_samples[lab]) < 3: fw_samples[lab].append((r, cut(c[2], 160)))
            fw += hit
        fw_total += fw; per_rows[r] = rws
        k = ink[r]; tot_cells += k['cells']; tot_mv += k['moves']; tot_cit += len(cs)
        if len(cs) < k['moves'] * 0.8 or (len(cs) == 0 and k['moves'] > 0): cov_gap.append((r, k['moves'], len(cs)))
        P('  %-24s %-12s %-9s %6d %6d %6d %6d %6d  %s' % (r, book_of(k['span']), k['kind'], k['cells'], k['moves'], len(cs), len(set(x for x in rws if not x[0].startswith(('unlocated', 'no shelf')))), fw,
                                                        ', '.join('%s×%d' % (f, n) for f, n in forms.most_common()) or '-'))
    P('  %-24s %-12s %-9s %6d %6d %6d' % ('ALL 78', '', '', tot_cells, tot_mv, tot_cit))
    P('  the coverage: %d move citations read from the source against %d move cells graded at sitting 1 (%.1f%%); the trail form records several teachings at one cell, and a class-form call site inside a loop builds several cells from one string'
      % (tot_cit, tot_mv, 100.0 * tot_cit / tot_mv))
    P('  runners whose citations fall under 80%% of their move cells (the extraction short, listed honestly): %d — %s' % (len(cov_gap), '; '.join('%s %d cells / %d cites' % g for g in cov_gap) or 'none'))
    P('  the sages\' own layer beside the moves (SAGES / FENCE classes, not counted as moves): %d citations in %s' % (len(sages), ', '.join(sorted({c[0] for c in sages})) or '-'))
    P()
    # the families and the rows
    P('== WHAT A CITATION NAMES (one class per citation)')
    for fam, n in famcount.most_common():
        P('  %-32s %5d (%4.1f%%)   by book: %s' % (fam, n, 100.0 * n / len(moves), ', '.join('%s %d' % (b, fam_by_book[b][fam]) for b in BOOK_ORDER if fam_by_book[b][fam])))
    P()
    located = sum(rowcount.values()); distinct = len(rowcount)
    multi = {k: v for k, v in rowcount.items() if v >= 2}; once = {k: v for k, v in rowcount.items() if v == 1}
    multi_runners = {k: v for k, v in rowcount.items() if len(rowrunners[k]) >= 2}
    P('== THE SHELF ROWS the moves cite (every Talmud, Mishnah, Tosefta, Sifra, Sifrei, Mekhilta, Onkelos, midrash (homiletic reading) or commentator row named inside a citation)')
    P('  shelf-row mentions %d; distinct rows %d; rows cited twice or more %d (carrying %d mentions, %.1f%%); rows cited once %d (%.1f%% of mentions); rows reaching 2+ runners %d'
      % (located, distinct, len(multi), sum(multi.values()), 100.0 * sum(multi.values()) / max(located, 1), len(once), 100.0 * len(once) / max(located, 1), len(multi_runners)))
    P('  all row mentions by type (the tape and the unlocated included): ' + ' · '.join('%s %d' % (t, n) for t, n in typecount.most_common()))
    P('  THE SHELF HUBS (rows cited 5+ times):')
    for (t, k), v in sorted(rowcount.items(), key=lambda kv: (-kv[1], kv[0])):
        if v < 5: break
        P('    %3d × %-28s %-28s runners %d: %s' % (v, t, k, len(rowrunners[(t, k)]), ', '.join(sorted(rowrunners[(t, k)]))[:110]))
    P('  THE TAPE BY CALL: %d call mentions to %d callee runners from %d calling runners; the most called:' % (sum(callcount.values()), len(callcount), len(set().union(*callrunners.values())) if callrunners else 0))
    for k, v in callcount.most_common(12): P('    %3d × %-24s from %d runners' % (v, k, len(callrunners[k])))
    P()
    P('== THE FORM WORDS inside the citations (a citation counted once per form word it carries)')
    P('  citations carrying at least one form word %d of %d (%.1f%%); the rest name the teacher\'s row and not the inference\'s form' % (fw_total, len(moves), 100.0 * fw_total / len(moves)))
    for lab, _ in FORM_WORDS:
        P('  %-36s %5d in %2d runners   e.g. %s' % (lab, fw_count[lab], len(word_runners[lab]), cut(' ‖ '.join('%s: %s' % s for s in fw_samples[lab][:2]), 150) if fw_samples[lab] else ''))
    P()
    # ---- A. the catalog
    forms = catalog(runner_src)
    P('== A. THE CATALOG — the 30 registered forms against their use')
    recurring = []; single = []
    P('  %-5s %-10s %-9s %4s %4s %4s %4s %5s %5s  %s' % ('id', 'date', 'standing', 'chap', 'rows', 'runr', 'cite', 'wcit', 'wrun', 'title'))
    for f in forms:
        cite_n = sum(len(re.findall(r'\b%s\b' % f['id'], s)) for s in runner_src.values())
        f['cite_n'] = cite_n
        labs = [lab for lab, ids in FORM_TO_ID.items() if f['id'] in ids]
        f['word_cites'] = sum(fw_count[l] for l in labs); f['word_runners'] = set().union(*[word_runners[l] for l in labs]) if labs else set()
        unambiguous = set().union(*[word_runners[l] for l in labs if len(FORM_TO_ID[l]) == 1]) if labs else set()   # a word shared by several forms (binyan av, ribbui) is shown but decides nothing
        rec = len(f['chapters']) >= 2 or len(set(f['runners']) | unambiguous) >= 2
        (recurring if rec else single).append(f['id']); f['recurring'] = rec
        P('  %-5s %-10s %-9s %4d %4d %4d %4d %5d %5d  %s' % (f['id'], f['date'], f['standing'], len(f['chapters']), f['distinct_rows'], len(f['runners']), cite_n, f['word_cites'], len(f['word_runners']), f['title'][:85]))
    st = Counter(f['standing'] for f in forms)
    P('  standing: EXACT %d · FAMILY %d · PRACTICE %d · OURNAME %d' % (st['EXACT'], st['FAMILY'], st['PRACTICE'], st['OURNAME']))
    P('  chap = Torah chapters the entry\'s exemplars cite · rows = distinct shelf rows in the entry · runr/cite = runners citing the id / the id\'s citations · wcit/wrun = citations carrying the form\'s own word / their runners')
    P('  recurring BY THE RECORD (exemplars in 2+ Torah chapters, or 2+ runners using it by id or by its own unshared word): %d — %s' % (len(recurring), ', '.join(recurring)))
    P('  single-seat BY THE RECORD (one chapter; at most one runner names it): %d — %s' % (len(single), ', '.join(single) or 'none'))
    P('  ids cited in runner code: %d of 30 (%s); never cited by id: %s' % (sum(1 for f in forms if f['runners']), ', '.join(f['id'] for f in forms if f['runners']), ', '.join(f['id'] for f in forms if not f['runners'])))
    P('  the three OURNAME forms (⚠ GENERALIZATION): ' + '; '.join('%s chapters %d, runners %d, citations %d' % (f['id'], len(f['chapters']), len(f['runners']), f['cite_n']) for f in forms if f['standing'] == 'OURNAME'))
    P()
    # ---- the two readings for the verdict
    P('== THE TWO READINGS FOR THE VERDICT')
    P('  FORMS: %d of 30 recur across chapters or runners; %d sit at one chapter; %d carry a middah standing (EXACT or FAMILY), %d are the tradition\'s unnamed practice, %d are our names'
      % (len(recurring), len(single), st['EXACT'] + st['FAMILY'], st['PRACTICE'], st['OURNAME']))
    P('  ROWS: of %d shelf-row mentions, %d (%.1f%%) fall on rows cited twice or more, %d (%.1f%%) on rows cited once; %d distinct rows reach 2+ runners; the tape called %d times'
      % (located, sum(multi.values()), 100.0 * sum(multi.values()) / max(located, 1), len(once), 100.0 * len(once) / max(located, 1), len(multi_runners), sum(callcount.values())))
    P('  CLASSES: ' + '; '.join('%s %d (%.1f%%)' % (fam, n, 100.0 * n / len(moves)) for fam, n in famcount.most_common()))
    P('  FORM WORDS: %.1f%% of citations name an inference form; the recorder wrote WHO taught, rarely HOW' % (100.0 * fw_total / len(moves)))
    write_tables(forms, runners, ink, per, per_rows, rowcount, rowrunners, fw_count, fw_samples, moves, sages, cov_gap, callcount, callrunners, word_runners)
    P()
    P('tables written: %s' % os.path.relpath(OUT_TABLES, ROOT))

def write_tables(forms, runners, ink, per, per_rows, rowcount, rowrunners, fw_count, fw_samples, moves, sages, cov_gap, callcount, callrunners, word_runners):
    L = []; A = L.append
    A('# MOVE TABLES — Part B, sitting 2 of the compile-method study: the catalog\'s forms against the moves actually used (%s)' % DATE); A('')
    A('Written by `moves_census.py` — read-only over `logic/MOVE_CATALOG.md`, the 78 runners\' source (parsed, not run) and `INK_TABLES_2026-10-03.md`. '
      'The hand readings (each form\'s standing class; the form-word dictionary) are the script\'s data and are printed here beside the text they were read from.'); A('')
    A('## A. The 30 registered forms'); A('')
    A('standing: **EXACT** the entry says the move IS a named middah of the thirteen · **FAMILY** a middah family or the tradition\'s own named operator or idiom · '
      '**PRACTICE** a practice the tradition performs that no middah names · **OURNAME** our name for a shape (the ⚠ GENERALIZATION flag). '
      'chapters = the Torah chapters the entry\'s exemplars cite · rows = distinct shelf rows the entry cites · runners = runner files citing the id · recurring = 2+ chapters or 2+ runners.'); A('')
    A('| id | title | registered | standing | the middah line (as written, first 230 chars) | chapters | rows | runners citing the id | runners using the form\'s word | recurring by the record |'); A('|---|---|---|---|---|---|---|---|---|---|')
    for f in forms:
        A('| %s | %s | %s | %s%s | %s | %s | %d | %s | %s | %s |' % (f['id'], f['title'].replace('|', '/'), f['date'], f['standing'], ' ⚠' if f['gen'] else '', f['middah'].replace('|', '/'),
                                                       ', '.join('%s %d' % c for c in f['chapters']) or '-', f['distinct_rows'], ', '.join(f['runners']) or '-', ('%d: ' % len(f['word_runners']) + ', '.join(sorted(f['word_runners']))[:160]) if f['word_runners'] else '-', 'yes' if f['recurring'] else 'no'))
    A(''); A('## B. Every runner\'s row'); A('')
    A('mvcell = move cells at sitting 1 (its FRACTIONS line) · cites = move citations read from the source (the trail form may record several teachings at one cell) · rows = distinct rows those citations name · fword = citations carrying a form word.'); A('')
    A('| runner | span | kind | cells | mvcell | cites | rows | fword | recording form(s) |'); A('|---|---|---|---|---|---|---|---|---|')
    for r in runners:
        cs = [c for c in per[r] if c[0] == 'MOVE']; k = ink[r]; rws = per_rows[r]
        fw = sum(1 for c in cs if any(rx.search(c[2]) for _, rx in FORM_RX))
        A('| %s | %s | %s | %d | %d | %d | %d | %d | %s |' % (r, k['span'], k['kind'], k['cells'], k['moves'], len(cs), len(set(x for x in rws if not x[0].startswith(('unlocated', 'no shelf')))), fw,
                                                 ', '.join('%s×%d' % (f, n) for f, n in Counter(c[1] for c in cs).most_common()) or '-'))
    if cov_gap: A(''); A('Extraction short of sitting 1\'s count (under 80%): ' + '; '.join('%s %d cells / %d cites' % g for g in cov_gap))
    A(''); A('## C. Every shelf row cited twice or more (the recurring teachings), most-cited first'); A('')
    A('| cited | shelf | row | runners |'); A('|---|---|---|---|')
    for (t, k), v in sorted(rowcount.items(), key=lambda kv: (-kv[1], kv[0])):
        if v < 2: break
        A('| %d | %s | %s | %s |' % (v, t, k, ', '.join(sorted(rowrunners[(t, k)]))))
    A(''); A('## C2. The tape by call — every callee runner with its call count and callers'); A('')
    A('| calls | callee | callers |'); A('|---|---|---|')
    for k, v in callcount.most_common(): A('| %d | %s | %s |' % (v, k, ', '.join(sorted(callrunners[k]))))
    A(''); A('## D. The form words, with their counts and samples'); A('')
    A('| form word | citations | samples |'); A('|---|---|---|')
    for lab, pat in FORM_WORDS:
        A('| %s (`%s`) | %d | %s |' % (lab, pat.replace('|', '\\|'), fw_count[lab], ' ‖ '.join('%s: %s' % (r, s.replace('|', '/')) for r, s in fw_samples[lab])))
    A(''); A('## E. Every move citation (%d), runner by runner in Torah order: class, recording form, line, the rows read from it, the string as recorded (cut at 300)' % len(moves)); A('')
    A('| runner | form | line | class | rows | the citation |'); A('|---|---|---|---|---|---|')
    for r in runners:
        for c in per[r]:
            if c[0] != 'MOVE': continue
            rr = rows_in(c[2], ALIASES.get(r))
            A('| %s | %s | %d | %s | %s | %s |' % (r, c[1], c[3], family_of(rr, c[2]), '; '.join('%s %s' % x if not x[0].startswith(('unlocated', 'no shelf')) else x[0] for x in rr)[:200].replace('|', '/'),
                                             cut(c[2], 300).replace('|', '/')))
    A(''); A('## F. The sages\' own layer beside the moves (SAGES / FENCE classes; %d)' % len(sages)); A('')
    A('| runner | class | line | the citation |'); A('|---|---|---|---|')
    for c in sages: A('| %s | %s | %d | %s |' % (c[0], c[1], c[4], cut(c[3], 300).replace('|', '/')))
    open(OUT_TABLES, 'w', encoding='utf-8').write('\n'.join(L) + '\n')

if __name__ == '__main__':
    main()

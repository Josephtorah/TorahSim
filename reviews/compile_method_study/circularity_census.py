#!/usr/bin/env python3
"""THE CIRCULARITY CENSUS — Part B, sitting 5 of the compile-method study (2026-10-04): IS THE METHOD CIRCULAR?

The risk (the plan's Part B, row 5): an argument chosen because it makes a test cell pass. Four tests, all read-only, no runner run:
  A. THE DOCKET TEST — every shelf passage a recorded move cites, looked up in the ledgers under logic/oral_triage/ (the passages the
     Talmud, Mishnah, Tosefta and the spines link to each chapter, read whole BEFORE the chapter's cells were written). Four tiers:
     1 the passage is a row of the runner's own chapter files (with the verdict the reading gave it then); 2 a row of another file of the
     same book; 3 a row of another book's files; 4 found in no ledger at all — the passage was brought from outside the read shelf.
  B. THE ANSWER SHEET AS THE ONLY TEACHER — a move whose only passages are Mishnah or Tosefta rows (the test's own answer sheet).
  C. THE STACK — how many passages one move cites (a cell needing several teachings stacked).
  D. THE FIRST GRADED RUNS — every "first graded run" score the maps record, full or short.
Reuses moves_census.py (sitting 2): its extraction of every recorded move from the 78 runners' source, its passage regexes extended here
for the forms sitting 2 missed (Onkelos cited without its book, tractates spelled with an apostrophe, a Sifrei piska by position, the
Tanchuma Buber edition). THE HAND READINGS ARE DATA: the parashah-named ledgers' chapter spans (PARASHAH_SPANS); the ledger files that are
book-level readings (BOOK_LEVEL); the files skipped (SKIP).
"""
import os, re, sys, glob
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, HERE)
import moves_census as MC
DATE = '2026-10-04'; ORAL = os.path.join(ROOT, 'logic', 'oral_triage'); OUT_TABLES = os.path.join(HERE, 'CIRCULARITY_TABLES_%s.md' % DATE)
BOOKS = {'Gen': 'Genesis', 'Genesis': 'Genesis', 'GENESIS': 'Genesis', 'Exod': 'Exodus', 'Exodus': 'Exodus', 'EXODUS': 'Exodus', 'Lev': 'Leviticus', 'Leviticus': 'Leviticus', 'LEVITICUS': 'Leviticus',
         'Num': 'Numbers', 'Numbers': 'Numbers', 'NUMBERS': 'Numbers', 'Deut': 'Deuteronomy', 'Deuteronomy': 'Deuteronomy', 'DEUTERONOMY': 'Deuteronomy'}
ABBR = {'Genesis': 'Gen', 'Exodus': 'Exod', 'Leviticus': 'Lev', 'Numbers': 'Num', 'Deuteronomy': 'Deut'}
BOOK_ORDER = MC.BOOK_ORDER
# ---------------- the hand readings (data) ----------------
PARASHAH_SPANS = {'behar_exam_mishnah': ('Leviticus', 25, 26), 'vayakhel_pekudei_exam_mishnah': ('Exodus', 35, 40), 'noahide_exam_reading': ('Genesis', 1, 11),
                  'exo_22_property_social': ('Exodus', 22, 22), 'exo_23_justice_calendar': ('Exodus', 23, 23), 'exo_24_covenant_ascent': ('Exodus', 24, 24),
                  'exo_27_altar_court': ('Exodus', 27, 27), 'exo_29_investiture': ('Exodus', 29, 29), 'exo_31_craftsmen_shabbat': ('Exodus', 31, 31),
                  'exo_32_golden_calf': ('Exodus', 32, 32), 'exo_33_presence': ('Exodus', 33, 33), 'exo_34_second_tablets': ('Exodus', 34, 34),
                  'exo_35_36_work_start': ('Exodus', 35, 36), 'exo_35_shabbat_donate': ('Exodus', 35, 35), 'exo_37_furniture_made': ('Exodus', 37, 37),
                  'exo_38_court_inventory': ('Exodus', 38, 38), 'exo_39_garments_done': ('Exodus', 39, 39), 'exo_40_erect_fill': ('Exodus', 40, 40),
                  'exo_23_escort_land': ('Exodus', 23, 23), 'exo_26_curtains_boards': ('Exodus', 26, 26), 'exo_25_ark_table_menorah': ('Exodus', 25, 27),
                  'exo_28_priest_garments': ('Exodus', 28, 28), 'exo_30_incense_shekel': ('Exodus', 30, 30),
                  'lev_01_call_and_korban_opening': ('Leviticus', 1, 1), 'lev_01_olah_bird': ('Leviticus', 1, 1), 'lev_01_olah_cattle_procedure': ('Leviticus', 1, 1),
                  'lev_01_olah_flock': ('Leviticus', 1, 1), 'lev_07_shelamim_types': ('Leviticus', 7, 7), 'lev_25_redemption': ('Leviticus', 25, 25),
                  'lev_25_shemittah_yovel': ('Leviticus', 25, 25), 'lev_17_18_blood_arayot': ('Leviticus', 17, 18), 'lev_19_kedoshim': ('Leviticus', 19, 19),
                  'lev_20_sanctions': ('Leviticus', 20, 20), 'lev_22_holy_food_offerings': ('Leviticus', 22, 22), 'lev_23_festivals': ('Leviticus', 23, 23),
                  'lev_24_first_call': ('Leviticus', 24, 24), 'lev_24_lamp_bread_blasphemer': ('Leviticus', 24, 24), 'lev_13_negaim': ('Leviticus', 13, 13),
                  'lev_14_metzora': ('Leviticus', 14, 14), 'lev_15_discharges': ('Leviticus', 15, 15), 'lev_12_childbirth': ('Leviticus', 12, 12),
                  'lev_16_yom_kippur': ('Leviticus', 16, 16), 'lev_21_priests': ('Leviticus', 21, 21), 'emor_exam_mishnah': ('Leviticus', 21, 24),
                  'menachot_topic_docket': ('Leviticus', 2, 2), 'sheviit_topic_docket': ('Leviticus', 25, 25), 'family_docket': ('Genesis', 23, 23),
                  'num_08_12_beha_exam': ('Numbers', 8, 12), 'clocks_topic_docket': ('Leviticus', 12, 15), 'dependency_debt_docket': ('Leviticus', 3, 23)}
BOOK_LEVEL = {'EXOD_TALMUD_TRIAGE_LEDGER': 'Exodus', 'talmud_triage_gen': 'Genesis', 'gen_sweep_mishnah': 'Genesis', 'exodus_backfill_mishnah': 'Exodus',
              'lev_offering_consolidation': 'Leviticus', 'wip_acharei': 'Leviticus', 'wip_behar': 'Leviticus', 'wip_emor': 'Leviticus', 'wip_shemini': 'Leviticus',
              'wip_tazria': 'Leviticus', 'wip_tzav': 'Leviticus', 'wip_exod_triage': 'Exodus'}
SKIP = {'compiler_code_hunt', 'ezek_prelude'}
NAME_ALIAS = {'menachot': 'minchah', 'sheviit': 'yovel', 'shemini_day_run': 'shemini_day', 'kitisa': 'incense_shekel', 'noahide': 'pre_sinai', 'talmud_triage_gen': None}
VERDICTS = ('MATERIAL', 'CONTEXT', 'LAW', 'CREDITED', 'CREDIT', 'DERIVATION', 'DISPUTE', 'DATA', 'AGGADAH', 'OPEN', 'REFERENCE', 'ROUTED', 'OUTSIDE', 'EXCLUDED', 'NOT-BEARING', 'QUOTE', 'CASE')
# ---------------- the extended passage regexes ----------------
TR = MC.TRACTATES + '|Maaser Sheni|Maaserot|Maasrot|Oholot|Sheviit|Peah|Pirkei Avot|Kinnim|Tahorot|Mikvaot|Makhshirin|Yadayim|Uktzin|Demai|Kilayim|Terumot|Challah|Orlah|Bikkurim|Tevul Yom|Shekalim|Kelim|Parah|Negaim|Zavim|Eduyot'
RX = [
    ('Jerusalem Talmud', re.compile(r'Jerusalem Talmud (' + TR + r') (\d{1,2}):(\d{1,2})')),
    ('Talmud folio', re.compile(r'(?:Babylonian Talmud )?\b(' + TR + r') (\d{1,3}[ab])(?::(\d{1,3})(?:-(\d{1,3}))?)?((?:, \d{1,3}[ab](?::\d{1,3}(?:-\d{1,3})?)?)*)')),
    ('Mishnah', re.compile(r'Mishnah (' + TR + r') (\d{1,2}):(\d{1,2})(?:-(?:\d{1,2}:)?(\d{1,2}))?')),
    ('Tosefta', re.compile(r'Tosefta (' + TR + r')(?: Lieberman)? (\d{1,2}):(\d{1,2})(?:-(\d{1,2}))?')),
    ('Mishnah (bare tractate c:m)', re.compile(r'(?<![\w])(' + TR + r') (\d{1,2}):(\d{1,2})(?:-(?:\d{1,2}:)?(\d{1,2}))?(?![\d:])')),
    ('Sifra', re.compile(r"Sifra,? ((?:[A-Z][\w]+,? ?){1,4}?) ?(Section|Chapter|Mechilta d.?Miluim|Parashah) (\d+)(?: (\d+)(?:-(\d+))?)?")),
    ('Sifrei', re.compile(r'Sifrei(?: Bamidbar| Devarim)? (\d{1,3}):(\d{1,3})(?:-(\d{1,3}))?')),
    ('Sifrei (piska by position)', re.compile(r'Sifrei (?:Bamidbar |Devarim )?(?:on Deuteronomy )?(\d{1,3})\b(?!:)')),
    ('Mekhilta', re.compile(r'Mekhilta[^;\]\)]{0,45}?(\d+(?::\d+)?(?: \d+(?:-\d+)?)?)')),
    ('Onkelos', re.compile(r'Onkelos,? (?:on )?(Gen|Exod|Lev|Num|Deut)\.? (\d+):(\d+)(?:-(\d+))?')),
    ('Onkelos (book implied)', re.compile(r'Onkelos,? (?:on )?(\d+):(\d+)(?:-(\d+))?')),
    ('Bereshit Rabbah', re.compile(r'Bereshit Rabbah (\d+):(\d+)')),
    ('the other midrash (homiletic) collections', re.compile(r'(Vayikra Rabbah|Shemot Rabbah|Bamidbar Rabbah|Devarim Rabbah|Pesikta(?: de-?Rav Kahana| Rabbati)?|Pirkei de-?Rabbi Eliezer|Avot de-?Rabbi Natan|Mekhilta de-?Rabbi Shimon|Midrash Tehillim|Yalkut Shimoni|Sifrei Zuta|Megillat Taanit) (\d+(?::\d+)?)')),
    ('Tanchuma', re.compile(r'(?:Midrash )?Tanchuma,? (?:Buber,? )?([A-Z][\w]+ \d+(?::\d+)?)')),
    ('Seder Olam', re.compile(r'Seder Olam(?: Rabbah)? (\d+):(\d+)')),
    ('the commentators', re.compile(r'\b(Rashi|Ramban|Rambam|Tosafot|Ibn Ezra|Rashbam|Sforno|Maharsha)\b')),
]
SHELF2 = {t for t, _ in RX} - {'the commentators'}
def clean(t):
    t = MC.PLACEHOLDER_RX.sub(' ', t).replace("'", '').replace('’', '').replace('ʼ', '')
    return re.sub(r'\b(Ta|Ma|Shevi|Pe|Nega) (anit|aser|aserot|asrot|it|ah|im)\b', r'\1\2', t)
def expand(a, b, cap=40):
    a = int(a); b = int(b) if b else a
    if b < a or b - a > cap: b = a
    return range(a, b + 1)
def passages(text, book=None):
    """every passage named in a string, as normalized keys (type, key); a masked pass so a folio is not re-read as a bare Mishnah row"""
    out = []; s = clean(text)
    for typ, rx in RX:
        def repl(m):
            g = m.groups()
            if typ == 'Talmud folio':
                tr = g[0].replace('Pirkei Avot', 'Avot'); fol = g[1]
                if g[2]:
                    for seg in expand(g[2], g[3]): out.append((typ, '%s %s:%d' % (tr, fol, seg)))
                else: out.append((typ, '%s %s' % (tr, fol)))
                for extra in re.findall(r'(\d{1,3}[ab])(?::(\d{1,3})(?:-(\d{1,3}))?)?', g[4] or ''):
                    if extra[1]:
                        for seg in expand(extra[1], extra[2]): out.append((typ, '%s %s:%d' % (tr, extra[0], seg)))
                    else: out.append((typ, '%s %s' % (tr, extra[0])))
            elif typ in ('Mishnah', 'Mishnah (bare tractate c:m)', 'Tosefta', 'Jerusalem Talmud'):
                pre = {'Mishnah': 'M', 'Mishnah (bare tractate c:m)': 'M', 'Tosefta': 'T', 'Jerusalem Talmud': 'JT'}[typ]
                tr = g[0].replace('Pirkei Avot', 'Avot')
                for mi in expand(g[2], g[3] if len(g) > 3 else None, 15): out.append((typ, '%s %s %s:%d' % (pre, tr, g[1], mi)))
            elif typ == 'Sifra':
                words = g[0].replace(',', ' ').split(); last = {'AM': 'Mot', 'Achare': 'Mot'}.get(words[-1], words[-1]); last = re.sub(r'^De', '', last)
                par = last.lower(); sec = g[1].replace('.', '')
                if g[3]:
                    for r in expand(g[3], g[4], 30): out.append((typ, 'Sifra %s %s %s:%d' % (par, sec, g[2], r)))
                else: out.append((typ, 'Sifra %s %s %s' % (par, sec, g[2])))
            elif typ == 'Sifrei':   # the two Sifrei share piska numbers: the book comes from the citation or from the runner's / ledger's book
                bk = 'Bamidbar' if 'Bamidbar' in m.group(0) else 'Devarim' if 'Devarim' in m.group(0) else {'Numbers': 'Bamidbar', 'Deuteronomy': 'Devarim'}.get(book, '?')
                for r in expand(g[1], g[2], 30): out.append((typ, 'Sifrei %s %s:%d' % (bk, g[0], r)))
            elif typ == 'Sifrei (piska by position)':
                bk = 'Bamidbar' if 'Bamidbar' in m.group(0) else 'Devarim' if 'Devarim' in m.group(0) else {'Numbers': 'Bamidbar', 'Deuteronomy': 'Devarim'}.get(book, '?')
                out.append((typ, 'Sifrei %s %s' % (bk, g[0])))
            elif typ == 'Onkelos':
                for v in expand(g[2], g[3], 30): out.append((typ, 'Onkelos %s %s:%d' % (g[0], g[1], v)))
            elif typ == 'Onkelos (book implied)':
                for v in expand(g[1], g[2], 30): out.append((typ, 'Onkelos %s %s:%d' % (ABBR.get(book, '?'), g[0], v)))
            elif typ == 'Mekhilta':   # the Mekhilta proper is on Exodus; a 'Mekhilta d'Miluim' is the Sifra's installation section (Leviticus 8)
                if re.search(r'Miluim', m.group(0), re.I): out.append(('Sifra', 'Sifra miluim Mechilta ' + ' '.join(g[0].split())))
                else: out.append((typ, 'Mekhilta ' + ' '.join(g[0].split())))
            elif typ == 'Bereshit Rabbah': out.append((typ, 'BR %s:%s' % (g[0], g[1])))
            elif typ == 'Seder Olam': out.append((typ, 'Seder Olam %s:%s' % (g[0], g[1])))
            elif typ == 'the other midrash (homiletic) collections': out.append((typ, '%s %s' % (g[0], g[1])))
            elif typ == 'Tanchuma': out.append((typ, 'Tanchuma ' + g[0]))
            else: out.append((typ, g[0]))
            return ' ' * len(m.group(0))
        s = rx.sub(repl, s)
    return out
# ---------------- the ledgers ----------------
SPAN_RX = re.compile(r'\b(Genesis|Exodus|Leviticus|Numbers|Deuteronomy|GENESIS|EXODUS|LEVITICUS|NUMBERS|DEUTERONOMY|Gen|Exod|Lev|Num|Deut)\.? (\d{1,3})(?::\d+)?(?: ?[-–] ?(\d{1,3})(?::\d+)?)?')
FNAME_RX = re.compile(r'^(gen|exo|lev|num|deu)_(\d{2})(?:_(\d{2}))?_')
FBOOK = {'gen': 'Genesis', 'exo': 'Exodus', 'lev': 'Leviticus', 'num': 'Numbers', 'deu': 'Deuteronomy'}
def file_span(path):
    """(book, chapters) a ledger covers: the hand map, else the header's first span, else the filename's chapters; book-level files -> (book, None)"""
    base = os.path.basename(path)[:-3]; stem = re.sub(r'_20\d\d-\d\d-\d\d$', '', base)
    if stem in SKIP: return None
    if stem in BOOK_LEVEL: return (BOOK_LEVEL[stem], None, stem)
    if stem in PARASHAH_SPANS:
        b, a, z = PARASHAH_SPANS[stem]; return (b, set(range(a, z + 1)), stem)
    head = ''.join(open(path, encoding='utf-8', errors='ignore').readlines()[:12])
    m = SPAN_RX.search(head)
    fm = FNAME_RX.match(stem)
    if fm and not stem.startswith('gen_'):
        a = int(fm.group(2)); z = int(fm.group(3) or a); return (FBOOK[fm.group(1)], set(range(a, z + 1)), stem)
    if m:
        b = BOOKS[m.group(1)]; a = int(m.group(2)); z = int(m.group(3) or a)
        if z < a: z = a
        return (b, set(range(a, z + 1)), stem)
    if stem.startswith('exodus_block') or stem.startswith('exodus_'): return ('Exodus', None, stem)
    if stem.startswith('genesis_block') or stem.startswith('gen_'): return ('Genesis', None, stem)
    return ('?', None, stem)
def index_ledgers():
    """address -> list of (stem, verdict, own|body); the files' spans"""
    idx = defaultdict(list); spans = {}; rows_total = 0
    for path in sorted(glob.glob(os.path.join(ORAL, '*.md'))):
        fs = file_span(path)
        if not fs: continue
        book, chapters, stem = fs; spans[stem] = (book, chapters, ledger_date(os.path.basename(path)))
        for line in open(path, encoding='utf-8', errors='ignore'):
            if not line.startswith('- ') and not line.startswith('| '):
                for t, k in passages(line, book): idx[k].append((stem, '-', 'body'))
                continue
            head, sep, body = re.sub(r'\[[^\]]*\]', '', line).partition(' — ')   # the '[LINK — Deut 9:21 — CREDITED: ...]' bracket carries dashes of its own; the row's verdict follows the bracket
            vm = re.search(r'\b(' + '|'.join(VERDICTS) + r')\b', body[:60]); verdict = vm.group(1) if vm else '-'
            own = passages(head, book)
            if own: rows_total += 1
            for t, k in own: idx[k].append((stem, verdict, 'own'))
            for t, k in passages(body, book): idx[k].append((stem, verdict, 'body'))
    return idx, spans, rows_total
def ink_extra():
    out = {}
    for l in open(MC.INK_TABLES, encoding='utf-8'):
        if not l.startswith('| ') or l.startswith('| runner') or l.startswith('|---'): continue
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(c) < 11: continue
        try: out[c[0]] = {'sheet': int(c[7]), 'hyp': int(c[10])}
        except ValueError: continue
    return out
DOCKET_RULE = '2026-09-05'   # THE_STEPS: the exam docket as the UNION of the link-driven and topic-routed rows — the standing rule of 2026-09-05
LEAN = {'festivals_judges', 'courts_prophet', 'refuge_war_family', 'persons_poor_court', 'firstfruits_ebal_curses', 'covenant_return_charge', 'song_charge_nebo', 'blessing_of_moses', 'moses_death'}
def runner_chapters(span_text):
    out = set()
    for m in re.finditer(r'(Genesis|Exodus|Leviticus|Numbers|Deuteronomy) (\d+):(\d+)-(?:(\d+):)?(\d+)', span_text):
        b = m.group(1); a = int(m.group(2)); z = int(m.group(4) or a)
        for c in range(a, z + 1): out.add((b, c))
    for m in re.finditer(r'(Genesis|Exodus|Leviticus|Numbers|Deuteronomy) (\d+)(?![:\d])', span_text): out.add((m.group(1), int(m.group(2))))
    return out
def main_book(span_text):
    chs = runner_chapters(span_text); c = Counter(b for b, _ in chs)
    return c.most_common(1)[0][0] if c else MC.book_of(span_text)
def runner_date(runner):
    head = ''.join(open(os.path.join(MC.S9, 'cold_run_%s.py' % runner), encoding='utf-8').readlines()[:80])
    m = re.search(r'20\d\d-\d\d-\d\d', head); return m.group(0) if m else None
def ledger_date(name):
    m = re.search(r'(20\d\d-\d\d-\d\d)', name); return m.group(1) if m else None
def own_files(runner, book, chapters, spans):
    own = set()
    for stem, (b, chs, _d) in spans.items():
        if chs is not None and b == book and any(c in chs for (bb, c) in chapters if bb == b): own.add(stem)
        tag = re.sub(r'_(topic_docket|docket|exam_mishnah|exam_reading|run_docket|exam)$', '', stem)
        tag = NAME_ALIAS.get(tag, tag)
        if tag and (tag == runner or stem.startswith(runner + '_') or ('_' + runner + '_') in stem or stem.endswith('_' + runner)): own.add(stem)
    return own
def prefix_of(key):
    """the unit a passage sits in: a Talmud page, a Sifrei piska, a Sifra section, a Mishnah chapter — 'Sanhedrin 27b:21' -> 'Sanhedrin 27b'"""
    m = re.match(r'(.+):\d+$', key)
    return m.group(1) if m else key
def tier_of(key, runner_own, book, idx, spans, prefix_idx=None):
    hits = idx.get(key, [])
    if not hits and prefix_idx is not None:
        # a page-only or piska-only citation ('Bava Kamma 40b', 'Sifrei 25'): the unit the reading opened, any row of it
        if not re.search(r':\d+$', key) and key in prefix_idx:
            units = prefix_idx[key]
            o = [st for st in units if st in runner_own]
            if o: return 1, 'unit opened', sorted(o)[0]
            sb = [st for st in units if spans[st][0] == book]
            if sb: return 2, 'unit opened', sorted(sb)[0]
            return 3, 'unit opened', sorted(units)[0]
        # a segment on a page / a row of a piska the reading opened at another row
        pre = prefix_of(key)
        if pre != key and any(st in runner_own for st in prefix_idx.get(pre, ())): return '4f', None, None
    if not hits: return 4, None, None
    own_hits = [h for h in hits if h[0] in runner_own]
    if own_hits:
        o = [h for h in own_hits if h[2] == 'own']; h = (o or own_hits)[0]; return 1, h[1], h[0]
    same = [h for h in hits if spans[h[0]][0] == book]
    if same:
        o = [h for h in same if h[2] == 'own']; h = (o or same)[0]; return 2, h[1], h[0]
    h = hits[0]; return 3, h[1], h[0]
# ---------------- the first graded runs (the maps) ----------------
def first_graded_runs():
    files = ['World/step9/DEUTERONOMY_WALK.md', 'World/step9/NUMBERS_WALK.md', 'World/step9/COMPILE_DEBT.md', 'World/step9/THE_TENT.md'] + glob.glob(os.path.join(ROOT, 'World/step9/forms_*/**/*.md'), recursive=True)
    recs = {}
    for f in files:
        p = f if os.path.isabs(f) else os.path.join(ROOT, f)
        if not os.path.exists(p): continue
        txt = open(p, encoding='utf-8', errors='ignore').read()
        for m in re.finditer(r'(\d+)/(\d+)\s+(?:cells\s+)?on (?:its|the) first graded run|first graded run[^.;]{0,25}?(\d+)/(\d+)|(\d+)/(\d+) ON THE FIRST GRADED RUN', txt, re.I):
            nums = [g for g in m.groups() if g]; a, b = int(nums[0]), int(nums[1])
            run = re.findall(r'cold_run_(\w+)\.py', txt[max(0, m.start() - 900):m.end()])
            recs.setdefault((run[-1] if run else '?', a, b), os.path.basename(p))
    return recs
def main():
    P = print
    ink = MC.ink_rows(); runners = sorted(ink, key=lambda r: (BOOK_ORDER.index(MC.book_of(ink[r]['span'])), ink[r]['span'])); MC.RUNNER_NAMES.update(runners)
    idx, spans, rows_total = index_ledgers(); extra = ink_extra()
    prefix_idx = defaultdict(set)
    for k, hs in idx.items():
        pre = prefix_of(k)
        for st, v, w in hs: prefix_idx[pre].add(st)
    P('THE CIRCULARITY CENSUS — Part B, sitting 5 of the compile-method study (%s): IS THE METHOD CIRCULAR?' % DATE)
    P('read-only: the 78 runners\' source (parsed, not run — sitting 2\'s extraction), %d ledger files under logic/oral_triage/ (%d rows carrying a passage address; %d distinct addresses indexed), the maps\' first-graded-run records' % (len(spans), rows_total, len(idx)))
    P()
    # the citations
    percite = []   # (runner, book, cls, form, string, passages)
    for r in runners:
        cites, _ = MC.extract(r); book = main_book(ink[r]['span'])
        for c in cites:
            if c[0] != 'MOVE': continue
            percite.append((r, book, c[1], c[2], passages(c[2], book), c[3]))
    P('== THE CITATIONS: %d recorded moves (sitting 2\'s count); passages named inside them %d' % (len(percite), sum(len(x[4]) for x in percite)))
    # the corrected teacherless count
    def fam(pz, text):
        types = {t for t, k in pz}
        if types & SHELF2: return 'names a shelf passage'
        if 'the commentators' in types: return 'names a commentator only'
        rr = MC.rows_in(text)
        return MC.family_of(rr, text)
    famc = Counter(fam(x[4], x[3]) for x in percite)
    P('  what a citation names, with sitting 2\'s parser extended (Onkelos without its book, apostrophe tractates, a piska by position, Tanchuma Buber): ' + '; '.join('%s %d' % kv for kv in famc.most_common()))
    P()
    # ---- A. the docket test
    P('== A. THE DOCKET TEST — every shelf passage a move cites, looked up in the ledgers read before the chapter was compiled')
    rown = {}; tierc = Counter(); tier_book = defaultdict(Counter); tier_type = defaultdict(Counter); verd1 = Counter(); t4 = []; t3 = []; t2 = []; t4f = []; later = []; rdates = {}
    per_runner = {}
    for r in runners:
        book = main_book(ink[r]['span']); chapters = runner_chapters(ink[r]['span']); own = own_files(r, book, chapters, spans); rown[r] = own
        tc = Counter(); n_pass = 0; rdate = runner_date(r); rdates[r] = rdate
        for (rr, bk, form, text, pz, line) in percite:
            if rr != r: continue
            for t, k in pz:
                if t == 'the commentators': tc['commentator'] += 1; continue
                if t == 'Mekhilta' and book == 'Exodus':
                    tc[1] += 1; tierc[1] += 1; tier_book[book][1] += 1; tier_type[t][1] += 1; verd1['spine (Mekhilta read whole for the Exodus block)'] += 1; n_pass += 1; continue
                if t.startswith('Onkelos'):
                    m = re.match(r'Onkelos (\w+) (\d+):', k)
                    if m and (BOOKS.get(m.group(1), '?'), int(m.group(2))) in chapters: tc[1] += 1; tierc[1] += 1; tier_book[book][1] += 1; tier_type[t][1] += 1; verd1['spine (Onkelos read whole)'] += 1; n_pass += 1; continue
                tier, verdict, stem = tier_of(k, own, book, idx, spans, prefix_idx)
                tc[tier] += 1; tierc[tier] += 1; tier_book[book][tier] += 1; tier_type[t][tier] += 1; n_pass += 1
                if tier in (1, 2, 3) and stem and rdate and spans[stem][2] and spans[stem][2] > rdate: later.append((r, book, t, k, stem, spans[stem][2], rdate, tier)); tc['later'] += 1
                if tier == 1: verd1[verdict] += 1
                elif tier == '4f': t4f.append((r, book, t, k, form, line, text))
                elif tier == 4:
                    onv = any((book, int(m.group(1))) in chapters for m in re.finditer(r'(?<![\d:])(\d{1,3}):(\d{1,3})', text) if (book, int(m.group(1))) in chapters) or any(('%s %d:' % (ABBR[book], c)) in text or ('%s %d:' % (book, c)) in text for (b, c) in chapters if b == book)
                    t4.append((r, book, t, k, form, line, text, 'quotes the chapter' if onv else '-'))
                elif tier == 3: t3.append((r, book, t, k, stem, verdict, text))
                elif tier == 2: t2.append((r, book, t, k, stem, verdict, text))
        per_runner[r] = (tc, n_pass, own)
    total = sum(tierc.values())
    P('  shelf passages looked up %d:  tier 1 own chapter files %d (%.1f%%) · tier 2 same book %d (%.1f%%) · tier 3 another book %d (%.1f%%) · tier 4f a page the reading opened, another segment %d (%.1f%%) · tier 4 IN NO LEDGER %d (%.1f%%)' %
      (total, tierc[1], 100.0 * tierc[1] / total, tierc[2], 100.0 * tierc[2] / total, tierc[3], 100.0 * tierc[3] / total, tierc['4f'], 100.0 * tierc['4f'] / total, tierc[4], 100.0 * tierc[4] / total))
    P('  by book: ' + ' | '.join('%s t1 %d t2 %d t3 %d t4f %d t4 %d' % (b, tier_book[b][1], tier_book[b][2], tier_book[b][3], tier_book[b]['4f'], tier_book[b][4]) for b in BOOK_ORDER))
    P('  by passage type (t1/t2/t3/t4f/t4): ' + ' · '.join('%s %d/%d/%d/%d/%d' % (t, c[1], c[2], c[3], c['4f'], c[4]) for t, c in sorted(tier_type.items(), key=lambda kv: -sum(kv[1].values()))))
    lean4 = sum(1 for x in t4 if x[0] in LEAN); P('  tier 4 split: the lean-pass runners (Deuteronomy 16-34, whose exam files hold the Mishnah rows only by the lean ruling) %d · the full-process runners %d' % (lean4, len(t4) - lean4))
    P('  tier 4 by runner (top 12): ' + ', '.join('%s %d' % kv for kv in Counter(x[0] for x in t4).most_common(12)))
    P('  THE DATE CHECK: matched passages whose ledger is DATED AFTER the runner\'s own first date (the ledger caught up later, or the runner was retyped later): %d of %d matched — by runner: %s'
      % (len(later), tierc[1] + tierc[2] + tierc[3], ', '.join('%s %d' % kv for kv in Counter(x[0] for x in later).most_common(10))))
    pre = sorted(r for r in runners if rdates.get(r) and rdates[r] < DOCKET_RULE); post = [r for r in runners if r not in pre]
    P('  THE ERAS: runners whose first date precedes the docket rule of %s: %d — %s' % (DOCKET_RULE, len(pre), ', '.join('%s %s' % (r, rdates[r]) for r in pre)))
    P('           runners dated on or after it: %d; no date read: %s' % (len([r for r in post if rdates.get(r)]), ', '.join(r for r in runners if not rdates.get(r)) or 'none'))
    out_now = len(t4) + len(later); out_pre = sum(1 for x in t4 if x[0] in pre) + sum(1 for x in later if x[0] in pre)
    P('  OUTSIDE EVERY LEDGER WHEN THE RUNNER WAS WRITTEN (tier 4 + ledgered later): %d of %d passages (%.1f%%) — in the pre-rule runners %d, in the runners of the rule %d'
      % (out_now, total, 100.0 * out_now / total, out_pre, out_now - out_pre))
    onv = sum(1 for x in t4 if x[7] != '-'); P('  TIER 4 passages whose citation quotes a verse of the compiled chapter: %d of %d; distinct pages or sections among them: %d' % (onv, len(t4), len({prefix_of(x[3]) for x in t4})))
    P('  the verdict the reading gave a tier-1 passage when it was read ("unit opened" = a page-only or piska-only citation, the unit in the ledger): ' + ' · '.join('%s %d' % kv for kv in verd1.most_common()))
    P('  %-24s %-12s %5s %5s %5s %5s %5s %5s %5s  own ledger files' % ('runner', 'book', 'pass', 't1', 't2', 't3', 't4f', 't4', 'later'))
    for r in runners:
        tc, n, own = per_runner[r]
        P('  %-24s %-12s %5d %5d %5d %5d %5d %5d %5d  %d: %s' % (r, main_book(ink[r]['span']), n, tc[1], tc[2], tc[3], tc['4f'], tc[4], tc['later'], len(own), ', '.join(sorted(own))[:60]))
    P('  TIER 4 — the passages found in no ledger (%d mentions, %d distinct), by type: %s' % (len(t4), len({x[3] for x in t4}), ', '.join('%s %d' % kv for kv in Counter(x[2] for x in t4).most_common())))
    P('  TIER 3 — passages read for another book (%d mentions, %d distinct); the files most drawn on: %s' % (len(t3), len({x[3] for x in t3}), ', '.join('%s %d' % kv for kv in Counter(x[4] for x in t3).most_common(6))))
    P()
    # ---- B. the answer sheet as the only teacher
    P('== B. THE ANSWER SHEET AS THE ONLY TEACHER — a move whose only passages are Mishnah or Tosefta rows')
    onlyM = [x for x in percite if x[4] and all(t in ('Mishnah', 'Mishnah (bare tractate c:m)', 'Tosefta') for t, k in x[4])]
    withT = [x for x in percite if x[4] and any(t not in ('Mishnah', 'Mishnah (bare tractate c:m)', 'Tosefta', 'the commentators') for t, k in x[4])]
    P('  citations naming at least one passage %d: with a Talmud, Sifra, Sifrei, Mekhilta, Onkelos or midrash passage %d (%.1f%%); Mishnah/Tosefta rows ONLY %d (%.1f%%)' %
      (len(onlyM) + len(withT), len(withT), 100.0 * len(withT) / (len(onlyM) + len(withT)), len(onlyM), 100.0 * len(onlyM) / (len(onlyM) + len(withT))))
    P('  Mishnah-only by book: ' + ', '.join('%s %d' % (b, sum(1 for x in onlyM if x[1] == b)) for b in BOOK_ORDER))
    P('  Mishnah-only by runner (top 12): ' + ', '.join('%s %d' % kv for kv in Counter(x[0] for x in onlyM).most_common(12)))
    P()
    # ---- C. the stack
    P('== C. THE STACK — passages named in one move')
    dist = Counter(min(len({k for t, k in x[4]}), 6) for x in percite)
    P('  ' + ' · '.join('%s passages: %d' % ('6+' if n == 6 else n, dist[n]) for n in range(0, 7)))
    stacked = sorted([x for x in percite if len({k for t, k in x[4]}) >= 6], key=lambda x: -len({k for t, k in x[4]}))
    P('  the deepest stacks: ' + '; '.join('%s %d passages (line %d)' % (x[0], len({k for t, k in x[4]}), x[5]) for x in stacked[:6]))
    P()
    # ---- D. the first graded runs
    recs = first_graded_runs(); full = {k for k in recs if k[1] == k[2]}; short = {k for k in recs if k[1] != k[2]}
    P('== D. THE FIRST GRADED RUNS recorded in the maps: %d records — full on the first graded run %d, short %d' % (len(recs), len(full), len(short)))
    P('  full: ' + ', '.join('%s %d/%d' % k for k in sorted(full)))
    P('  short: ' + (', '.join('%s %d/%d (%s)' % (k + (recs[k],)) for k in sorted(short)) or 'none'))
    P('  the hypotheses class (sitting 1, every runner\'s own line): %d cells in %s' % (sum(k['hyp'] for k in extra.values()), ', '.join('%s %d' % (r, extra[r]['hyp']) for r in runners if extra[r]['hyp'])))
    P('  the answer-sheet class (sitting 1): %d cells' % sum(k['sheet'] for k in extra.values()))
    write_tables(runners, ink, percite, per_runner, t4, t3, t2, onlyM, stacked, recs, spans, verd1, famc, t4f, later, rdates)
    P()
    P('tables written: %s' % os.path.relpath(OUT_TABLES, ROOT))
def write_tables(runners, ink, percite, per_runner, t4, t3, t2, onlyM, stacked, recs, spans, verd1, famc, t4f, later, rdates):
    L = []; A = L.append
    JARGON = [('tekiah-teruah-tekiah', 'tekiah-teruah-tekiah (long, broken, long blasts)'), ('ketiv-qere', 'ketiv-qere (the written and the read forms)'), ('ketiv', 'ketiv (the written form)'), ('qere', 'qere (the read form)'), ('tanna', 'tanna (a sage of the Mishnah)'), ('amora', 'amora (a sage of the Talmud)'),
              ('baraita', 'baraita (a teaching outside the Mishnah)'), ('sugya', 'sugya (a Talmud passage)'), ('tekiah', 'tekiah (the long blast)'), ('teruah', 'teruah (the broken blast)'),
              ('halakhah', 'halakhah (the law)'), ('aggadah', 'aggadah (the narrative lore)'), ('karet', 'karet (excision)'), ('mitzva', 'mitzva (a commandment)'), ('terumah', 'terumah (the priestly due)')]
    def cut(t, n):
        """whole strings (a cut can strand a term from its gloss); Hebrew runs quoted; a jargon word not followed by a gloss gets its plain gloss"""
        t = MC.quote_hebrew(' '.join(t.split()))
        for w, g in JARGON:
            t = re.sub(r'\b%s\b(?![\w-])(?!\s*\()' % re.escape(w), g, t, count=1, flags=re.I) if re.search(r'\b%s\b(?![\w-])(?!\s*\()' % re.escape(w), t, re.I) else t
        return t
    A('# CIRCULARITY TABLES — Part B, sitting 5 of the compile-method study (%s)' % DATE); A('')
    A('Written by `circularity_census.py` (read-only; the 78 runners\' source parsed and not run; the ledgers under `logic/oral_triage/`; the maps). The hand readings — the parashah-named ledgers\' chapter spans, the book-level files, the skipped files — are the script\'s data.'); A('')
    A('## A. Every runner: its passages looked up by tier, and the ledger files counted as its own'); A('')
    A('tier 1 = a row of the runner\'s own chapter files (or Onkelos within its chapters, read whole) · tier 2 = a row of another file of the same book · tier 3 = a row of another book\'s files · tier 4 = in no ledger'); A('')
    A('| runner | first date in its file | span | passages | tier 1 | tier 2 | tier 3 | tier 4f | tier 4 | ledgered later | own ledger files |'); A('|---|---|---|---|---|---|---|---|---|---|---|')
    for r in runners:
        tc, n, own = per_runner[r]
        A('| %s | %s | %s | %d | %d | %d | %d | %d | %d | %d | %s |' % (r, rdates.get(r) or '-', ink[r]['span'], n, tc[1], tc[2], tc[3], tc['4f'], tc[4], tc['later'], ', '.join(sorted(own)) or '-'))
    A(''); A('## B. TIER 4 — every passage a move cites that stands in no ledger (%d mentions)' % len(t4)); A('')
    A('| runner | book | type | passage | recording form | line | quotes the compiled chapter | the citation |'); A('|---|---|---|---|---|---|---|---|')
    for x in t4: A('| %s | %s | %s | %s | %s | %d | %s | %s |' % (x[0], x[1], x[2], x[3], x[4], x[5], x[7], cut(x[6], 260).replace('|', '/')))
    A(''); A('## B2. TIER 4f — every Talmud segment cited on a page the reading opened at another segment (%d mentions)' % len(t4f)); A('')
    A('| runner | book | passage | line | the citation |'); A('|---|---|---|---|---|')
    for x in t4f: A('| %s | %s | %s | %d | %s |' % (x[0], x[1], x[3], x[5], cut(x[6], 160).replace('|', '/')))
    A(''); A('## C. TIER 3 — every passage a move cites that was read for another book (%d mentions)' % len(t3)); A('')
    A('| runner | book | type | passage | the ledger it stands in | its verdict there | the citation |'); A('|---|---|---|---|---|---|---|')
    for x in t3: A('| %s | %s | %s | %s | %s | %s | %s |' % (x[0], x[1], x[2], x[3], x[4], x[5], cut(x[6], 200).replace('|', '/')))
    A(''); A('## C2. TIER 2 — every passage a move cites that was read for another chapter of the same book (%d mentions)' % len(t2)); A('')
    A('| runner | book | type | passage | the ledger it stands in | its verdict there | the citation |'); A('|---|---|---|---|---|---|---|')
    for x in t2: A('| %s | %s | %s | %s | %s | %s | %s |' % (x[0], x[1], x[2], x[3], x[4], x[5], cut(x[6], 160).replace('|', '/')))
    A(''); A('## C3. THE DATE CHECK — matched passages whose ledger is dated after the runner\'s own first date (%d)' % len(later)); A('')
    A('| runner | book | type | passage | the ledger | its date | the runner\'s date | tier |'); A('|---|---|---|---|---|---|---|---|')
    for x in later: A('| %s | %s | %s | %s | %s | %s | %s | %s |' % x)
    A(''); A('## D. The moves whose only passages are Mishnah or Tosefta rows — the answer sheet as the only teacher (%d)' % len(onlyM)); A('')
    A('| runner | book | passages | line | the citation |'); A('|---|---|---|---|---|')
    for x in onlyM: A('| %s | %s | %s | %d | %s |' % (x[0], x[1], '; '.join(sorted({k for t, k in x[4]})), x[5], cut(x[3], 220).replace('|', '/')))
    A(''); A('## E. The deepest stacks — moves naming six or more passages (%d)' % len(stacked)); A('')
    A('| runner | passages | line | the citation |'); A('|---|---|---|---|')
    for x in stacked: A('| %s | %d: %s | %d | %s |' % (x[0], len({k for t, k in x[4]}), '; '.join(sorted({k for t, k in x[4]}))[:300], x[5], cut(x[3], 240).replace('|', '/')))
    A(''); A('## F. The first graded runs recorded in the maps (%d)' % len(recs)); A('')
    A('| runner | score | full | the record |'); A('|---|---|---|---|')
    for k in sorted(recs): A('| %s | %d/%d | %s | %s |' % (k[0], k[1], k[2], 'yes' if k[1] == k[2] else 'NO', recs[k]))
    A(''); A('## G. The ledger files and the chapters each covers (the map the docket test used)'); A('')
    A('| file | book | chapters | dated |'); A('|---|---|---|---|')
    for stem, (b, chs, d) in sorted(spans.items()): A('| %s | %s | %s | %s |' % (stem, b, ('%d-%d' % (min(chs), max(chs)) if chs else 'book-level'), d or '-'))
    A(''); A('## H. The verdicts the reading gave the tier-1 passages, and what a citation names with the extended parser'); A('')
    A('| verdict at the reading | passages |'); A('|---|---|')
    for k, v in verd1.most_common(): A('| %s | %d |' % (k or '-', v))
    A(''); A('| what the citation names | citations |'); A('|---|---|')
    for k, v in famc.most_common(): A('| %s | %d |' % (k, v))
    open(OUT_TABLES, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
if __name__ == '__main__':
    main()

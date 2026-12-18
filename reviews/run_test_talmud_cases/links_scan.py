"""THE CITATION-GRAPH SCAN (2026-10-10). Sefaria's whole link export lives on the shelf as Data/links0.csv .. links8.csv
(2,547,248 links: two citations, their works and categories). For each of the nine blind episodes this prints every link
whose one side is a verse of the episode (a verse, a range, or the whole chapter), grouped by the other work's category,
with the linked passage's Hebrew (marks stripped) when that work is on disk under Data/sefaria_export/ or the Data/*_he.json
shelf files. Reading: reviews/run_test_talmud_cases/BLIND_CANDIDATES_search_2026-10-10.md.
Run from anywhere: python3 reviews/run_test_talmud_cases/links_scan.py"""
import csv, re, os, sys, json, glob, collections
D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'Data'))
MARKS = re.compile(r'[֑-ׇ]')   # the Hebrew vowel and accent marks, stripped before matching
def plain(s): return MARKS.sub('', re.sub(r'<[^>]+>', '', s)).replace('־', ' ').replace('״', '"').replace('׳', "'")

# the targets: a plain-English name -> (the book's name in the export, chapter, first verse, last verse)
T = {
 '1 Chronicles 2:34-35 Sheshan (no sons, only daughters; his daughter to his servant)': (r'I Chronicles|1 Chronicles', 2, 34, 35),
 '1 Chronicles 23:22 Eleazar died with daughters only; the sons of Kish took them': (r'I Chronicles|1 Chronicles', 23, 22, 22),
 'Nehemiah 5:1-13 fields pledged, interest, the release': (r'Nehemiah', 5, 1, 13),
 'Judges 11:1-3 Jephthah driven out: you shall not inherit': (r'Judges', 11, 1, 3),
 'Job 42:15 the daughters given inheritance among their brothers': (r'Job', 42, 15, 15),
 '1 Chronicles 2:7 Achar who trespassed in the devoted thing': (r'I Chronicles|1 Chronicles', 2, 7, 7),
 '2 Samuel 12:1-6 the ewe lamb; fourfold': (r'II Samuel|2 Samuel', 12, 1, 6),
 '2 Chronicles 24:20-22 Zechariah stoned in the court': (r'II Chronicles|2 Chronicles', 24, 20, 22),
 '1 Kings 20:39-43 the man of My ban; your life for his life': (r'I Kings|1 Kings', 20, 39, 43),
}
REF = re.compile(r'^(?P<book>[^\d]+?)\s+(?P<ch>\d+)(?::(?P<v1>\d+))?(?:-(?:(?P<ch2>\d+):)?(?P<v2>\d+))?$')
def match(cit, book_re, ch, lo, hi):
    """Does the citation name a verse of the target? Returns 'verse', 'range', 'whole chapter' or None."""
    m = REF.match(cit.strip())
    if not m or not re.fullmatch(book_re, m.group('book').strip()): return None
    c = int(m.group('ch'))
    if m.group('v1') is None:
        return 'whole chapter' if c == ch else None
    v1 = int(m.group('v1')); c2 = int(m.group('ch2')) if m.group('ch2') else c
    v2 = int(m.group('v2')) if m.group('v2') else v1
    if c2 != c:
        return 'range' if (c <= ch <= c2) else None
    if c != ch: return None
    return 'verse' if not (v2 < lo or v1 > hi) else None

hits = {k: [] for k in T}
n = 0
for f in sorted(glob.glob(D + '/links*.csv')):
    with open(f, encoding='utf-8', newline='') as fh:
        r = csv.reader(fh); next(r, None)
        for row in r:
            n += 1
            if len(row) < 7: continue
            c1, c2, typ, t1, t2, cat1, cat2 = row[:7]
            for k, (bre, ch, lo, hi) in T.items():
                m1 = match(c1, bre, ch, lo, hi)
                if m1: hits[k].append((c2, t2, cat2, typ, c1, m1)); continue
                m2 = match(c2, bre, ch, lo, hi)
                if m2: hits[k].append((c1, t1, cat1, typ, c2, m2))
print('%d links scanned' % n, file=sys.stderr)

# resolving a citation to its passage on disk
DAF = re.compile(r'^(\d+)([ab])$')   # a Talmud page: 15b
def load_text(work):
    cands = [work.replace(' ', '_'), work.replace(', ', '_').replace(' ', '_'), work.split(',')[0].replace(' ', '_')]
    for c in cands:
        p = os.path.join(D, 'sefaria_export', c, 'he.json')
        if os.path.exists(p):
            t = json.load(open(p, encoding='utf-8'))
            t = t.get('text', t) if isinstance(t, dict) else t
            if isinstance(t, dict) and ',' in work:
                book = work.split(',', 1)[1].strip()
                if book in t: t = t[book]
            return t, 'export'
    m = re.match(r'^Jerusalem Talmud (.+)$', work)
    if m:
        q = os.path.join(D, 'yerushalmi_%s_he.json' % m.group(1).lower().replace(' ', '_'))
        if os.path.exists(q):
            t = json.load(open(q, encoding='utf-8')); return (t.get('text', t) if isinstance(t, dict) else t), 'bavli'
    q = os.path.join(D, 'bavli_%s_he.json' % work.lower().replace(' ', '_'))
    if os.path.exists(q):
        t = json.load(open(q, encoding='utf-8')); return (t.get('text', t) if isinstance(t, dict) else t), 'bavli'
    return None, None
_cache = {}
def segment(cit, work):
    if work not in _cache: _cache[work] = load_text(work)
    t, kind = _cache[work]
    if t is None: return None
    tail = cit[len(work):].strip()
    idx = []
    for i, p in enumerate(tail.split(':')):
        p = p.split('-')[0].strip()
        m = DAF.match(p)
        if m: idx.append((int(m.group(1)) - 1) * 2 + (0 if m.group(2) == 'a' else 1))
        elif p.isdigit(): idx.append(int(p) - 1)
        else: return None
    cur = t
    try:
        for i in idx: cur = cur[i]
    except Exception: return None
    def flat(x):
        if isinstance(x, str): return x
        if isinstance(x, list): return ' '.join(flat(y) for y in x)
        return ''
    return plain(flat(cur))

for k, hs in hits.items():
    seen = set(); rows = []
    for h in hs:
        key = (h[0], h[4])
        if key in seen: continue
        seen.add(key); rows.append(h)
    bycat = collections.Counter(h[2] for h in rows)
    print('\n' + '=' * 100 + '\n### %s — %d link(s) in %d work(s); by category: %s' % (k, len(rows), len(set(h[1] for h in rows)), ', '.join('%s %d' % kv for kv in bycat.most_common())))
    rows.sort(key=lambda h: (h[2], h[1], h[0]))
    for cit, work, cat, typ, target, how in rows:
        seg = segment(cit, work)
        snip = '(not on disk)' if seg is None else seg[:300].replace('\n', ' ') + (' …' if len(seg) > 300 else '')
        print('  [%s] %s  <- %s (%s%s)\n      %s' % (cat, cit, target, how, (', ' + typ) if typ else '', snip))

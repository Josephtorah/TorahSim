#!/usr/bin/env python3
"""wiring_census.py — SITTING 1 of the designed-to-be-compiled study: THE WIRING (2026-10-03, the owner: "lets run the design to be compiled
study. I need to see the exact links since they are long ... they need to be clear").

Reads World/step9/dependency_dispositions.yaml (read-only) and lays every link out EXACTLY: the citing verse (the use) and the verse or span it
points to (the definition), the DIRECTION in text order (backward = the definition comes earlier in the text; forward = later), the DISTANCE in
chapters, the link's CLASS under the link review law (reference / transfer / hypothesis / none) and its DISPOSITION. Two kinds of link:
  POINTERS — a formula in the text itself ("as the LORD commanded", "as prescribed", "like the peace offering", "one law"): 231.
  EDGES    — one runner's span calling another runner's span, each with the verse the registry names: 1002.
Then the hubs: how concentrated the in-degree is, against 1000 shuffles of the callee ends (the null the plan asks for).
Every number in the sitting's report is read from this print. RUN FROM THE REPO ROOT:
  python3 reviews/designed_to_be_compiled_study/wiring_census.py > reviews/designed_to_be_compiled_study/prints/wiring_census_2026-10-03.out"""
import os, re, random, yaml
from collections import Counter, defaultdict
_ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BOOKS = ['Gen', 'Exod', 'Lev', 'Num', 'Deut']; CHAPTERS = {'Gen': 50, 'Exod': 40, 'Lev': 27, 'Num': 36, 'Deut': 34}
OFFSET = {}; acc = 0
for b in BOOKS: OFFSET[b] = acc; acc += CHAPTERS[b]
def abs_ch(book, ch): return OFFSET[book] + ch            # a chapter's position in the Torah, 1..187
def key(book, ch, vs): return (BOOKS.index(book), ch, vs)
FORM_WORDS = {'AS_WHEN': 'כַּאֲשֶׁר ("as, when") — "as the LORD commanded Moses" and its kin', 'AS_PRESCRIBED': 'כַּמִּשְׁפָּט ("according to the ordinance, as prescribed")',
              'LIKE_OFFERING': 'the comparative כְּ ("like") on an offering noun — "like the fat of the peace offering"', 'ONE_LAW': 'תּוֹרָה אַחַת ("one law") / מִשְׁפָּט אֶחָד ("one judgment")'}
FULL = {'Genesis': 'Gen', 'Exodus': 'Exod', 'Leviticus': 'Lev', 'Numbers': 'Num', 'Deuteronomy': 'Deut'}
VREF = re.compile(r'\b(Gen|Exod|Lev|Num|Deut|Genesis|Exodus|Leviticus|Numbers|Deuteronomy)\s+(\d+):(\d+)(?:-(\d+))?|(?<![\d:])\b(\d+):(\d+)(?:-(\d+))?(?![\d:])')
def parse_verse(s):
    m = re.match(r'(Gen|Exod|Lev|Num|Deut) (\d+):(\d+)', s); return (m.group(1), int(m.group(2)), int(m.group(3)))
def in_span(spans, runner, book, ch):
    return any(b == book and c == ch for b, c, f, l in (spans.get(runner) or []))
def refs_in(text, default_book, spans=None, caller=None, callee=None):
    out = []
    for m in VREF.finditer(text):
        if m.group(1): r = (FULL.get(m.group(1), m.group(1)), int(m.group(2)), int(m.group(3)))
        else:
            ch, vs = int(m.group(5)), int(m.group(6))
            if spans is not None:
                cb = BOOKS[span_start(spans, caller)[0]] if caller and span_start(spans, caller) else None
                tb = BOOKS[span_start(spans, callee)[0]] if callee and span_start(spans, callee) else None
                if cb and in_span(spans, caller, cb, ch): r = (cb, ch, vs)
                elif tb and in_span(spans, callee, tb, ch): r = (tb, ch, vs)
                else: continue                      # a number that is no verse of either span: dropped
            else:
                if ch > CHAPTERS.get(default_book, 0) or vs > 176: continue
                r = (default_book, ch, vs)
        if r not in out: out.append(r)
    return out
# THE HAND READINGS (2026-10-03). The prose of a registry row often names a parallel or a run beside the target, so thirteen pointer rows resolved
# wrongly by the automatic parse; each was read whole and its target set here (None = the row is not a pointer at all). The forward live edges were
# read one by one into five groups (the rule for each is in the report):
#   LATER-CITES-EARLIER  the callee's later verse restates or cites the caller's earlier verse: the text's own direction is BACKWARD; the call runs
#                        forward only because the function was compiled at the later, fuller seat (the definition is the earlier verse)
#   NAMED-BEFORE-ITS-LAW the earlier verse names, uses or runs an institution whose law comes later in the text: a forward reference in the text
#   TEACHER              the link's class is transfer: a teacher made it; the text itself cites in neither direction
#   HYPOTHESIS           our reading, no teacher, no citation; never counted as compiled
#   SPAN-ARTIFACT        the caller's span starts earlier, but the citing verse itself is later than the callee's definition: backward in the text
POINTER_OVERRIDES = {('Exod 26:30', 'sanctuary_build'): ('Exod', 25, 9), ('Exod 29:41', 'incense_shekel'): ('Exod', 29, 40), ('Exod 34:4', 'erection'): ('Exod', 34, 1),
                     ('Exod 40:15', 'erection'): ('Exod', 40, 13), ('Gen 17:23', 'pre_sinai'): ('Gen', 17, 10), ('Gen 12:11', 'primeval'): None,
                     ('Num 21:34', 'chukat'): ('Num', 21, 24), ('Deut 15:6', 'release_firstborn'): ('Deut', 28, 3), ('Num 17:5', 'korach'): ('Num', 18, 8),
                     ('Exod 21:9', 'mishpatim'): ('Exod', 21, 10), ('Exod 21:9', 'mishpatim_3'): ('Exod', 21, 10), ('Lev 6:10', 'tzav'): ('Lev', 6, 17),
                     ('Gen 34:12', 'joseph'): ('Gen', 34, 14), ('Num 22:8', 'balak'): ('Num', 22, 9)}
_L, _N, _T, _H, _S = 'LATER-CITES-EARLIER', 'NAMED-BEFORE-ITS-LAW', 'TEACHER', 'HYPOTHESIS', 'SPAN-ARTIFACT'
EDGE_READING = {}
for frm, tos in {
  _L: {'pre_sinai': ['tochacha', 'yoma', 'clocks', 'incense_shekel', 'calendar', 'decalogue', 'pesach'], 'mishpatim': ['lev24'], 'mishpatim_3': ['sanctions'], 'calendar': ['yovel'],
       'ordinances': ['yovel', 'holiness_b', 'sanctions'], 'sanctuary_build': ['priesthood'], 'vestments': ['priesthood', 'yoma', 'incense_shekel'],
       'incense_shekel': ['mekoshesh', 'yovel', 'moadim', 'priesthood', 'metzora', 'tzav', 'vayikra5'], 'minchah': ['vayikra5'], 'yoma': ['moadim']},
  _N: {'primeval': ['temurah', 'yovel', 'priesthood', 'sanctions', 'shemini', 'offerings', 'minchah', 'family'], 'mamre': ['temurah', 'offerings', 'family'],
       'family': ['persons_poor_court', 'zelophehad', 'incense_shekel', 'pesach'], 'joseph': ['offerings', 'vestments', 'mishpatim_2', 'mishpatim_3'],
       'exodus_story': ['negaim', 'offerings', 'pesach'], 'pesach': ['moadim'], 'ordinances': ['offerings'], 'erection': ['priesthood', 'minchah', 'offerings'],
       'sanctuary_build': ['offerings'], 'incense_shekel': ['yoma', 'chatat', 'minchah', 'offerings'], 'vayikra5': ['yovel', 'tzav'], 'negaim': ['yovel'],
       'naso': ['chukat'], 'beha': ['chukat'], 'shelach': ['korach'], 'korach': ['zelophehad'], 'second_census': ['zelophehad']},
  _T: {'pre_sinai': ['moadim', 'priesthood', 'holiness', 'holiness_b', 'sanctions', 'tzav', 'offerings', 'erection', 'mishpatim', 'ordinances'], 'primeval': ['negaim'],
       'mamre': ['guardians'], 'family': ['priesthood', 'sanctions', 'clocks', 'sanctuary_build', 'guardians', 'mishpatim_2'], 'mishpatim': ['incense_shekel'],
       'calendar': ['moadim'], 'erection': ['moadim', 'shemini_day', 'tzav'], 'sanctuary_build': ['tzav', 'chatat'], 'minchah': ['moadim'], 'chatat': ['vayikra5'],
       'holiness': ['yovel'], 'yovel': ['tochacha'], 'ordinances': ['holiness']},
  _H: {'pre_sinai': ['yovel'], 'family': ['yovel', 'holiness', 'holiness_b', 'mishpatim', 'ordinances'], 'ordinances': ['priesthood']},
  _S: {'opening_speech': ['refuge', 'borders', 'journeys', 'gad_reuben'], 'chatat': ['tzav'], 'erection': ['incense_shekel', 'vestments', 'sanctuary_build'], 'sanctuary_build': ['incense_shekel']},
}.items():
    pass
for g, m in [(_L, {'pre_sinai': ['tochacha', 'yoma', 'clocks', 'incense_shekel', 'calendar', 'decalogue', 'pesach'], 'mishpatim': ['lev24'], 'mishpatim_3': ['sanctions'], 'calendar': ['yovel'],
       'ordinances': ['yovel', 'holiness_b', 'sanctions'], 'sanctuary_build': ['priesthood'], 'vestments': ['priesthood', 'yoma', 'incense_shekel'],
       'incense_shekel': ['mekoshesh', 'yovel', 'moadim', 'priesthood', 'metzora', 'tzav', 'vayikra5'], 'minchah': ['vayikra5'], 'yoma': ['moadim']}),
  (_N, {'primeval': ['temurah', 'yovel', 'priesthood', 'sanctions', 'shemini', 'offerings', 'minchah', 'family'], 'mamre': ['temurah', 'offerings', 'family'],
       'family': ['persons_poor_court', 'zelophehad', 'incense_shekel', 'pesach'], 'joseph': ['offerings', 'vestments', 'mishpatim_2', 'mishpatim_3'],
       'exodus_story': ['negaim', 'offerings', 'pesach'], 'pesach': ['moadim'], 'ordinances': ['offerings'], 'erection': ['priesthood', 'minchah', 'offerings'],
       'sanctuary_build': ['offerings'], 'incense_shekel': ['yoma', 'chatat', 'minchah', 'offerings'], 'vayikra5': ['yovel', 'tzav'], 'negaim': ['yovel'],
       'naso': ['chukat'], 'beha': ['chukat'], 'shelach': ['korach'], 'korach': ['zelophehad'], 'second_census': ['zelophehad']}),
  (_T, {'pre_sinai': ['moadim', 'priesthood', 'holiness', 'holiness_b', 'sanctions', 'tzav', 'offerings', 'erection', 'mishpatim', 'ordinances'], 'primeval': ['negaim'],
       'mamre': ['guardians'], 'family': ['priesthood', 'sanctions', 'clocks', 'sanctuary_build', 'guardians', 'mishpatim_2'], 'mishpatim': ['incense_shekel'],
       'calendar': ['moadim'], 'erection': ['moadim', 'shemini_day', 'tzav'], 'sanctuary_build': ['tzav', 'chatat'], 'minchah': ['moadim'], 'chatat': ['vayikra5'],
       'holiness': ['yovel'], 'yovel': ['tochacha'], 'ordinances': ['holiness']}),
  (_H, {'pre_sinai': ['yovel'], 'family': ['yovel', 'holiness', 'holiness_b', 'mishpatim', 'ordinances'], 'ordinances': ['priesthood']}),
  (_S, {'opening_speech': ['refuge', 'borders', 'journeys', 'gad_reuben'], 'chatat': ['tzav'], 'erection': ['incense_shekel', 'vestments', 'sanctuary_build'], 'sanctuary_build': ['incense_shekel']})]:
    for f, ts in m.items():
        for t in ts: EDGE_READING[(f, t)] = g
TABLES = []    # markdown rows for the companion tables file
HEB = re.compile(r'[\u0591-\u05F4]+(?:[\s,־/]+[\u0591-\u05F4]+)*')
def noheb(x): return HEB.sub('⟨Hebrew: see the registry row⟩', str(x))     # the registry row keeps the Hebrew with its English; this derived print marks it
def cut(x, n):      # a cut at a word boundary, never mid-word
    x = str(x)
    return x if len(x) <= n else x[:n].rsplit(' ', 1)[0] + ' …'
def span_start(spans, runner):
    rows = spans.get(runner) or []
    return min((key(b, c, f) for b, c, f, l in rows), default=None)
def span_text(spans, runner):
    rows = spans.get(runner) or []
    if not rows: return '(no verses: the tape)'
    parts = []
    for b, c, f, l in rows: parts.append('%s %d:%d-%d' % (b, c, f, l))
    return '; '.join(parts[:3]) + (' …' if len(parts) > 3 else '')
def main():
    d = yaml.safe_load(open(os.path.join(_ROOT, 'World', 'step9', 'dependency_dispositions.yaml')))
    S, E, P = d['spans'], d['edges'], d['pointers']
    print('THE WIRING — dependency_dispositions.yaml: %d spans, %d edges, %d pointers' % (len(S), len(E), len(P)))
    print('\n==== A. THE POINTERS — a formula in the text, resolved (231 rows; every one listed)')
    print('legend of the forms: ' + ' | '.join('%s = %s' % kv for kv in FORM_WORDS.items()))
    print('columns: citing verse | form | disposition | class | points to | direction | distance in chapters | the words (from the registry)')
    dirs = Counter(); dist_back = []; rows_out = []
    for p in P:
        cv = parse_verse(p['verse']); book = cv[0]
        disp = str(p['disposition']); tgt_desc = ''; direction = ''; dist = ''
        ov = POINTER_OVERRIDES.get((p['verse'], p['runner']), 'unset')
        if ov is None:
            disp = 'not a pointer'; tgt_desc = '(a temporal "when", no citation: read whole)'; direction = 'n/a'
        elif ov != 'unset':
            r = ov; tgt_desc = '%s %d:%d (read whole)' % r; direction = 'backward' if key(*r) < key(*cv) else 'forward'; dist = abs(abs_ch(book, cv[1]) - abs_ch(r[0], r[1]))
        elif disp == 'CALL' and p.get('target'):
            st = span_start(S, p['target']); tgt_desc = 'the %s runner (%s)' % (p['target'], span_text(S, p['target']))
            if st: direction = 'backward' if st < key(*cv) else 'forward'; dist = abs(abs_ch(book, cv[1]) - abs_ch(BOOKS[st[0]], st[1]))
        elif disp in ('RUN_CITATION', 'INTERNAL'):
            allr = [(bool(VREF.match(p['why'][p['why'].find('%s %d:%d' % r):]) and p['why'].find('%s %d:%d' % r) >= 0), r) for r in refs_in(p['why'], book) if r != cv]
            qual = [r for r in refs_in(p['why'], 'zz') if r != cv and r[0] in BOOKS]   # 'zz' makes bare refs drop: only qualified ones survive
            bare = [r for r in refs_in(p['why'], book) if r != cv and r not in qual and r[1] <= CHAPTERS[book]]
            rs = qual + bare
            if rs:
                r = rs[0]; tgt_desc = '%s %d:%d' % r; direction = 'backward' if key(*r) < key(*cv) else 'forward'; dist = abs(abs_ch(book, cv[1]) - abs_ch(r[0], r[1]))
            else: tgt_desc = '(inside its own span; no verse named)'; direction = 'internal'
        elif disp == 'PARAMETER': tgt_desc = '(a quantity set at the case)'; direction = 'n/a'
        else: tgt_desc = '(not a pointer: a lookalike)'; direction = 'n/a'
        dirs[(disp, direction)] += 1
        if direction in ('backward', 'forward') and dist != '': dist_back.append((direction, dist, p['verse'], disp))
        words = noheb(cut(re.sub(r'\s+', ' ', p['why']), 150))
        rows_out.append((p['verse'], p['form'], disp, p['link'], tgt_desc, direction, dist, words))
    for r in rows_out: print('  %-11s | %-13s | %-12s | %-9s | %-58s | %-8s | %3s | %s' % r)
    print('\n-- A1. pointers by form:', dict(Counter(p['form'] for p in P)))
    print('-- A2. pointers by disposition:', dict(Counter(str(p['disposition']) for p in P)))
    print('-- A3. pointers by (disposition, direction of the thing pointed to):')
    for k, v in sorted(dirs.items()): print('     %-14s %-9s %d' % (k[0], k[1], v))
    real = [x for x in dist_back]
    print('-- A4. resolved pointers (RUN_CITATION + INTERNAL with a verse named + CALL): %d; backward %d, forward %d' % (len(real), sum(1 for x in real if x[0] == 'backward'), sum(1 for x in real if x[0] == 'forward')))
    print('     the forward ones:', [(v, dsp, dist) for dr, dist, v, dsp in real if dr == 'forward'])
    print('     distance in chapters of the backward ones: same chapter %d, 1-9 %d, 10-39 %d, 40+ %d; the longest: %s' % (
        sum(1 for x in real if x[0] == 'backward' and x[1] == 0), sum(1 for x in real if x[0] == 'backward' and 1 <= x[1] <= 9), sum(1 for x in real if x[0] == 'backward' and 10 <= x[1] <= 39),
        sum(1 for x in real if x[0] == 'backward' and x[1] >= 40), sorted([(x[1], x[2]) for x in real if x[0] == 'backward'], reverse=True)[:8]))
    print('\n==== B. THE EDGES — one span calling another (1002 rows; every one listed in the companion table)')
    print('columns: from runner (its span) -> to runner (its span) | disposition | class | direction of the callee in text order | distance in chapters (span start to span start) | the verses named')
    edge_rows = []; dcount = Counter(); dist_rows = []
    for e in E:
        fs, ts = span_start(S, e['from']), span_start(S, e['to'])
        disp = str(e['disposition']); link = e['link']
        if fs is None or ts is None: direction = 'n/a (the tape)'; dist = ''
        else:
            direction = 'backward' if ts < fs else ('forward' if ts > fs else 'same start'); dist = abs(abs_ch(BOOKS[fs[0]], fs[1]) - abs_ch(BOOKS[ts[0]], ts[1]))
        fb = BOOKS[fs[0]] if fs else None
        named = refs_in(e['why'], fb or 'Gen', S, e['from'], e['to'])[:4]
        dcount[(disp, link, direction)] += 1
        if dist != '': dist_rows.append((dist, e['from'], e['to'], disp, link, direction, fs, ts))
        edge_rows.append((e['from'], span_text(S, e['from']), e['to'], span_text(S, e['to']), disp, link, direction, dist, '; '.join('%s %d:%d' % r for r in named), noheb(e.get('taught_by', '')), noheb(cut(re.sub(r'\s+', ' ', e['why']), 400))))
    live = [r for r in dist_rows if r[3] in ('CALL', 'VIA', 'REVERSE', 'PARAMETER', 'OWED') and r[4] != 'none']
    print('-- B1. edges by (disposition, class, direction):')
    for k, v in sorted(dcount.items(), key=lambda kv: -kv[1]): print('     %-10s %-11s %-16s %d' % (k[0], k[1], k[2], v))
    print('-- B2. the LIVE links (CALL/VIA/REVERSE/PARAMETER/OWED with a class): %d — backward %d, forward %d, same start %d' % (len(live), sum(1 for r in live if r[5] == 'backward'), sum(1 for r in live if r[5] == 'forward'), sum(1 for r in live if r[5] == 'same start')))
    byclass = defaultdict(Counter)
    for r in live: byclass[r[4]][r[5]] += 1
    for c, cnt in byclass.items(): print('     class %-11s %s' % (c, dict(cnt)))
    print('-- B3. the live links by distance: same book %d, cross-book %d; chapters apart: 0-9 %d, 10-39 %d, 40-99 %d, 100+ %d' % (
        sum(1 for r in live if r[6][0] == r[7][0]), sum(1 for r in live if r[6][0] != r[7][0]), sum(1 for r in live if r[0] <= 9), sum(1 for r in live if 10 <= r[0] <= 39), sum(1 for r in live if 40 <= r[0] <= 99), sum(1 for r in live if r[0] >= 100)))
    fwd = [r for r in live if r[5] == 'forward']
    print('-- B4. the FORWARD live links (the caller\'s span earlier in the text than the callee\'s): %d — by caller:' % len(fwd), dict(Counter(r[1] for r in fwd).most_common()))
    print('     by caller\'s book:', dict(Counter(BOOKS[r[6][0]] for r in fwd)), '| by class:', dict(Counter(r[4] for r in fwd)))
    print('-- B5. the 40 LONGEST live links (chapters apart; the exact spans and the verses the registry names):')
    for r in sorted(live, key=lambda r: -r[0])[:40]:
        e = next(x for x in edge_rows if x[0] == r[1] and x[2] == r[2])
        print('     %3d ch | %-22s (%s) -> %-16s (%s) | %s %s %s | names %s' % (r[0], r[1], e[1][:28], r[2], e[3][:28], r[3], r[4], r[5], e[8] or '(no verse in the why)'))
    print('\n==== E. THE FORWARD LIVE LINKS — every one (the caller\'s span earlier in the text than the callee\'s), with a first reading of each')
    print('the reading, by the registry\'s own words: LATER-CITES-EARLIER = the callee\'s later verse restates or cites the caller\'s earlier verse (the text\'s citation runs backward;')
    print('  the call runs forward only because the function was compiled where the fuller text is); NAMED-BEFORE-ITS-LAW = the earlier verse names an institution whose law comes later;')
    print('  SPAN-ARTIFACT = the caller\'s span starts earlier but the citing verse itself is later (the opening speech: Numbers 27 + Deuteronomy 1-3)')
    LATER = ('token for token', 'same words', 'the RUN of', 'READ BACK', 'read back', ' = ', 'restat', 'IS the', "is Lev", "is Exod", 'the second seat', 'resolves through', 'cites', 'the same w', 'word for word', 'in the words of')
    groups = Counter()
    for r in sorted(fwd, key=lambda r: (r[6], -r[0])):
        e = next(x for x in edge_rows if x[0] == r[1] and x[2] == r[2]); why = e[10]
        g = EDGE_READING.get((r[1], r[2]), 'UNREAD')
        groups[g] += 1
        print('     %3d | %-22s (%s) -> %-18s (%s) | %s %s | %s | %s | %s' % (r[0], r[1], e[1][:26], r[2], e[3][:26], r[3], r[4], g, e[8] or '-', why[:110]))
    print('-- E1. the forward live links by reading:', dict(groups), '| by caller\'s book:', dict(Counter(BOOKS[r[6][0]] for r in fwd)))
    assert 'UNREAD' not in groups, groups
    back_text = sum(1 for r in live if r[5] == 'backward') + groups['LATER-CITES-EARLIER'] + groups['SPAN-ARTIFACT']
    print('-- E2. THE TEXT\'S OWN DIRECTION over the %d live links: definition earlier than its use %d; an institution named before its law %d; a teacher\'s transfer (no citation either way) %d; our hypothesis %d'
          % (len(live), back_text, groups['NAMED-BEFORE-ITS-LAW'], groups['TEACHER'], groups['HYPOTHESIS']))
    named = [r for r in fwd if EDGE_READING.get((r[1], r[2])) == 'NAMED-BEFORE-ITS-LAW']
    print('     the institutions named before their law, by the caller\'s book:', dict(Counter(BOOKS[r[6][0]] for r in named)), '| the callees most named ahead:', Counter(r[2] for r in named).most_common(6))
    print('\n==== C. THE HUBS — in-degree of the live links, against a shuffled null (1000 shuffles of the callee ends, callers fixed)')
    indeg = Counter(r[2] for r in live)
    print('-- C1. observed in-degree, top 12:', indeg.most_common(12))
    runners = [k for k in S if k != 'sequence']; callers = [r[1] for r in live]; callees = [r[2] for r in live]
    random.seed(20261003); maxs = []; top5s = []
    for _ in range(1000):
        sh = [random.choice(runners) for _ in callees]
        c = Counter(sh); maxs.append(c.most_common(1)[0][1]); top5s.append(sum(v for k, v in c.most_common(5)))
    obs_top5 = sum(v for k, v in indeg.most_common(5))
    maxs.sort(); top5s.sort()
    print('-- C2. observed max in-degree %d; null (uniform random callee) max in-degree: mean %.1f, 95th %d, max %d' % (indeg.most_common(1)[0][1], sum(maxs) / len(maxs), maxs[949], maxs[-1]))
    print('     observed edges into the top 5 callees: %d of %d (%.0f%%); null: mean %.1f, 95th %d' % (obs_top5, len(live), 100 * obs_top5 / len(live), sum(top5s) / len(top5s), top5s[949]))
    print('     callees with in-degree 0 (never called): %d of %d — %s' % (sum(1 for k in runners if indeg[k] == 0), len(runners), [k for k in runners if indeg[k] == 0]))
    # ---- THE COMPANION TABLES FILE (markdown): every link exact, for reading ----
    T = []
    T.append('# The wiring, every link exact — the tables behind sitting 1 (2026-10-03)\n')
    T.append('Generated by `wiring_census.py` from `World/step9/dependency_dispositions.yaml` (read-only); the numbers in the sitting report are read from `prints/wiring_census_2026-10-03.out`. The registry rows quote Hebrew with its English; in this derived table the Hebrew is replaced by a marker and the English kept, so read the registry row itself for the Hebrew. Direction is in TEXT order: backward = the thing pointed to comes earlier in the Torah than the citing verse; forward = later. Distance is in chapters (Genesis 1 to Deuteronomy 34 = 187). "(read whole)" marks a target set by hand after reading the registry row whole.\n')
    T.append('Forms: ' + '; '.join('%s = %s' % kv for kv in FORM_WORDS.items()) + '\n')
    T.append('## A. The 231 pointers — a formula in the text, and what it points to\n')
    T.append('| citing verse | form | disposition | class | points to | direction | chapters | the registry\'s words |'); T.append('|---|---|---|---|---|---|---|---|')
    for r in rows_out: T.append('| %s | %s | %s | %s | %s | %s | %s | %s |' % tuple(noheb(x).replace('|', '/') for x in r))
    T.append('\n## B. The %d forward live links, each with its reading\n' % len(fwd))
    T.append('| reading | chapters | from (its span) | to (its span) | disposition, class | verses named | the registry\'s words |'); T.append('|---|---|---|---|---|---|---|')
    for r in sorted(fwd, key=lambda r: (EDGE_READING.get((r[1], r[2]), ''), r[6], -r[0])):
        e = next(x for x in edge_rows if x[0] == r[1] and x[2] == r[2])
        T.append('| %s | %d | %s (%s) | %s (%s) | %s %s | %s | %s |' % (EDGE_READING.get((r[1], r[2])), r[0], r[1], e[1], r[2], e[3], r[3], r[4], e[8] or '-', noheb(cut(e[10], 260)).replace('|', '/')))
    T.append('\n## C. The 60 longest live links (chapters apart), with the registry\'s words\n')
    T.append('| chapters | from (its span) | to (its span) | disposition, class, direction | verses named | the registry\'s words |'); T.append('|---|---|---|---|---|---|')
    for r in sorted(live, key=lambda r: -r[0])[:60]:
        e = next(x for x in edge_rows if x[0] == r[1] and x[2] == r[2])
        T.append('| %d | %s (%s) | %s (%s) | %s %s %s | %s | %s |' % (r[0], r[1], e[1], r[2], e[3], r[3], r[4], r[5], e[8] or '-', noheb(cut(e[10], 400)).replace('|', '/')))
    T.append('\n## D. Every edge (%d rows)\n' % len(edge_rows))
    T.append('| from | from span | to | to span | disposition | class | direction (span starts) | chapters | verses named | taught by | the registry\'s words |'); T.append('|---|---|---|---|---|---|---|---|---|---|---|')
    for r in edge_rows: T.append('| ' + ' | '.join(noheb(cut(x, 260)).replace('|', '/') for x in r) + ' |')
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'WIRING_TABLES_2026-10-03.md'), 'w', encoding='utf-8').write('\n'.join(T) + '\n')
    print('\n(the companion tables written: WIRING_TABLES_2026-10-03.md)')
    print('\n==== D. THE COMPANION TABLE — every edge (1002 rows)')
    print('from | from span | to | to span | disposition | class | direction | chapters | verses named | taught_by | why')
    for r in edge_rows: print('  ' + ' | '.join(str(x) for x in r))
if __name__ == '__main__': main()

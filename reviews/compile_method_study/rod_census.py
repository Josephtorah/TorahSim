#!/usr/bin/env python3
"""rod_census.py — how many rods, and how much counting, in the Hebrew Bible (2026-10-03, the owner: "How many rods occur in the Hebrew
bible and counting"). The machine counts every token of a Strong's lemma in Data/tanakh.sqlite; the SENSE split (rod vs tribe for the two
homographs) is a READING of every singular and plural occurrence, kept here as data so it can be audited verse by verse. RUN FROM THE REPO ROOT:
python3 reviews/compile_method_study/rod_census.py   (the print on file: prints/rod_census_2026-10-03.out)"""
import os, re, sqlite3
from collections import Counter, defaultdict
_ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
TORAH = {'Gen', 'Exod', 'Lev', 'Num', 'Deut'}
PROPH = {'Josh', 'Judg', '1Sam', '2Sam', '1Kgs', '2Kgs', 'Isa', 'Jer', 'Ezek', 'Hos', 'Joel', 'Amos', 'Obad', 'Jonah', 'Mic', 'Nah', 'Hab', 'Zeph', 'Hag', 'Zech', 'Mal'}
def part(b): return 'Torah' if b in TORAH else ('Prophets' if b in PROPH else 'Writings')
def num(lemma): return re.sub(r'\s*[a-z]$', '', lemma.split('/')[-1]) if lemma else ''
LEMMAS = [('7626', 'שֵׁבֶט shevet (rod; also tribe)'), ('4294', 'מַטֶּה matteh (staff; also tribe)'), ('4731', 'מַקֵּל maqqel (staff, rod)'),
          ('4938', "מִשְׁעֶנֶת mish'enet (staff to lean on)"), ('2415', 'חֹטֶר choter (rod, shoot)'), ('8275', 'שַׁרְבִיט sharbit (scepter)'), ('7752', 'שׁוֹט shot (whip)'),
          ('4487', 'מָנָה manah (to count)'), ('5608', 'סָפַר safar (to count; in the piel, to recount)'), ('6485', 'פָּקַד paqad (to muster or number; to visit; to appoint)'), ('4557', 'מִסְפָּר mispar (number)')]
# THE READING: the verses where the homograph means the rod/staff/scepter, with how many of its tokens in that verse do (every other token = tribe)
SHEVET_ROD = {('Gen', 49, 10): 1, ('Exod', 21, 20): 1, ('Lev', 27, 32): 1, ('Num', 24, 17): 1, ('Judg', 5, 14): 1, ('2Sam', 7, 14): 1, ('2Sam', 23, 21): 1, ('1Chr', 11, 23): 1,
              ('Isa', 9, 3): 1, ('Isa', 10, 5): 1, ('Isa', 10, 15): 1, ('Isa', 10, 24): 1, ('Isa', 11, 4): 1, ('Isa', 14, 5): 1, ('Isa', 14, 29): 1, ('Isa', 28, 27): 1, ('Isa', 30, 31): 1,
              ('Ezek', 19, 11): 1, ('Ezek', 19, 14): 1, ('Ezek', 20, 37): 1, ('Ezek', 21, 15): 1, ('Ezek', 21, 18): 1, ('Amos', 1, 5): 1, ('Amos', 1, 8): 1, ('Mic', 4, 14): 1, ('Mic', 7, 14): 1, ('Zech', 10, 11): 1,
              ('Ps', 2, 9): 1, ('Ps', 23, 4): 1, ('Ps', 45, 7): 2, ('Ps', 89, 33): 1, ('Ps', 125, 3): 1, ('Prov', 10, 13): 1, ('Prov', 13, 24): 1, ('Prov', 22, 8): 1, ('Prov', 22, 15): 1,
              ('Prov', 23, 13): 1, ('Prov', 23, 14): 1, ('Prov', 26, 3): 1, ('Prov', 29, 15): 1, ('Job', 9, 34): 1, ('Job', 21, 9): 1, ('Job', 37, 13): 1, ('Lam', 3, 1): 1}
# read as TRIBE though a rod reading exists: Jer 10:16 and 51:19, Ps 74:2 ("the tribe of His inheritance", the 1917 JPS); counted as tribe here
MATTEH_STAFF = {('Gen', 38, 18): 1, ('Gen', 38, 25): 1, ('Exod', 4, 2): 1, ('Exod', 4, 4): 1, ('Exod', 4, 17): 1, ('Exod', 4, 20): 1, ('Exod', 7, 9): 1, ('Exod', 7, 10): 1, ('Exod', 7, 12): 3,
                ('Exod', 7, 15): 1, ('Exod', 7, 17): 1, ('Exod', 7, 19): 1, ('Exod', 7, 20): 1, ('Exod', 8, 1): 1, ('Exod', 8, 12): 1, ('Exod', 8, 13): 1, ('Exod', 9, 23): 1, ('Exod', 10, 13): 1,
                ('Exod', 14, 16): 1, ('Exod', 17, 5): 1, ('Exod', 17, 9): 1, ('Lev', 26, 26): 1, ('Num', 17, 17): 4, ('Num', 17, 18): 2, ('Num', 17, 20): 1, ('Num', 17, 21): 5, ('Num', 17, 22): 1,
                ('Num', 17, 23): 1, ('Num', 17, 24): 2, ('Num', 17, 25): 1, ('Num', 20, 8): 1, ('Num', 20, 9): 1, ('Num', 20, 11): 1, ('1Sam', 14, 27): 1, ('1Sam', 14, 43): 1,
                ('Isa', 9, 3): 1, ('Isa', 10, 5): 1, ('Isa', 10, 15): 1, ('Isa', 10, 24): 1, ('Isa', 10, 26): 1, ('Isa', 14, 5): 1, ('Isa', 28, 27): 1, ('Isa', 30, 32): 1, ('Jer', 48, 17): 1,
                ('Ezek', 4, 16): 1, ('Ezek', 5, 16): 1, ('Ezek', 7, 10): 1, ('Ezek', 7, 11): 1, ('Ezek', 14, 13): 1, ('Ezek', 19, 11): 1, ('Ezek', 19, 12): 1, ('Ezek', 19, 14): 2,
                ('Mic', 6, 9): 1, ('Hab', 3, 9): 1, ('Hab', 3, 14): 1, ('Ps', 105, 16): 1, ('Ps', 110, 2): 1}
# flagged readings: Mic 6:9 and Hab 3:9 read as rod with the 1917 JPS ("hear ye the rod"; "sworn are the rods of the word"); "staff of bread" (Lev 26:26 etc.) counted as staff
def main():
    c = sqlite3.connect(os.path.join(_ROOT, 'Data', 'tanakh.sqlite')).cursor()
    rows = c.execute("select w.id, w.verse_id, w.idx, w.he, w.lemma, w.morph, v.book, v.chapter, v.verse from words w join verses v on v.id=w.verse_id").fetchall()
    hits = defaultdict(list)
    for r in rows:
        n = num(r[4])
        if n in dict(LEMMAS): hits[n].append(r)
    print('ROD AND COUNTING WORDS IN THE HEBREW BIBLE — every token of the lemma (Strong\'s number) in Data/tanakh.sqlite, 39 books')
    print('%-6s %-56s %6s %6s %9s %9s' % ('lemma', 'word', 'total', 'Torah', 'Prophets', 'Writings'))
    for n, name in LEMMAS:
        cnt = Counter(part(r[6]) for r in hits[n])
        print('%-6s %-56s %6d %6d %9d %9d' % (n, name, len(hits[n]), cnt['Torah'], cnt['Prophets'], cnt['Writings']))
    print()
    for n, name, reading in (('7626', 'shevet', SHEVET_ROD), ('4294', 'matteh', MATTEH_STAFF)):
        per_verse = Counter((r[6], r[7], r[8]) for r in hits[n])
        for k, v in reading.items(): assert per_verse[k] >= v, (n, k, per_verse[k], v)
        rod = sum(reading.values()); tribe = len(hits[n]) - rod
        rod_t = sum(v for k, v in reading.items() if k[0] in TORAH); tribe_t = sum(1 for r in hits[n] if r[6] in TORAH) - rod_t
        print('%s: %d tokens — read as ROD/STAFF/SCEPTER %d (Torah %d), as TRIBE %d (Torah %d); the rod verses listed in this file' % (name, len(hits[n]), rod, rod_t, tribe, tribe_t))
    mq = hits['4731']; print('maqqel: %d tokens, all staff/rod (no homograph); Torah %d' % (len(mq), sum(1 for r in mq if r[6] in TORAH)))
    rods = sum(SHEVET_ROD.values()) + sum(MATTEH_STAFF.values()) + len(mq)
    rods_t = sum(v for k, v in SHEVET_ROD.items() if k[0] in TORAH) + sum(v for k, v in MATTEH_STAFF.items() if k[0] in TORAH) + sum(1 for r in mq if r[6] in TORAH)
    print('RODS (shevet + matteh + maqqel in the rod/staff sense): %d in the Hebrew Bible, %d in the Torah' % (rods, rods_t))
    print()
    sq = [r for r in hits['5608'] if 'Vq' in (r[5] or '')]; sp = [r for r in hits['5608'] if 'Vp' in (r[5] or '')]
    print('COUNTING: manah %d (Torah %d); safar qal "count" %d (Torah %d); safar piel "recount, tell" %d; paqad "muster, number, visit" %d (Torah %d); mispar "number" %d (Torah %d)'
          % (len(hits['4487']), sum(1 for r in hits['4487'] if r[6] in TORAH), len(sq), sum(1 for r in sq if r[6] in TORAH), len(sp), len(hits['6485']), sum(1 for r in hits['6485'] if r[6] in TORAH),
             len(hits['4557']), sum(1 for r in hits['4557'] if r[6] in TORAH)))
    byverse = defaultdict(set)
    for n in ('7626', '4294', '4731'):
        for r in hits[n]: byverse[r[1]].add('rod')
    for r in hits['4487'] + sq: byverse[r[1]].add('count')
    both = [v for v, s in byverse.items() if s == {'rod', 'count'}]
    print('verses with a rod word AND a count verb (manah or safar qal): %d' % len(both))
    for v in both:
        r = next(r for r in rows if r[1] == v); print('   %s %d:%d' % (r[6], r[7], r[8]))
if __name__ == '__main__': main()

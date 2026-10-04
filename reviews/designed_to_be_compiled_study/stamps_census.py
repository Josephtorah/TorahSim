#!/usr/bin/env python3
"""stamps_census.py — SITTING 2 OF THE DESIGNED-TO-BE-COMPILED STUDY: THE STAMPS (2026-10-03).

The property under test (the plan's property 5): a run cites its spec and marks where it departs — the stamp "as the LORD
commanded Moses" sits on the steps that conform and goes missing on the steps that diverge.

READ-ONLY over Data/tanakh.sqlite (the Hebrew tokens with their dictionary numbers and morphology) and the JPS 1917 English
under Data/. Every hand reading is DATA in this file (FORMULA_READING, the PAIRS' step tables), row by row, so each can be
contested. The runners' own prints (prints/cold_run_*_2026-10-03.out) are cited in the report for their alignment lists;
this census recomputes an alignment of its own (the same token-overlap engine the runners use) and prints every pair.

Sections of the print:
  A  the formula census — every Torah verse with "as [X] commanded" (the comparative כַּאֲשֶׁר "as" + צִוָּה "commanded",
     adjacent) or "according to all that [X] commanded" (כְּכֹל אֲשֶׁר צִוָּה), with the commander, the actor and the hand
     class RECEIPT (a narrated act closed by the formula) / RETOLD (a receipt spoken in the first person) / CITATION (the
     formula inside a law or a command, citing an earlier command); by book; the whole-Tanakh count by book for context.
  B  the four spec-and-run pairs, step by step: the run's verses, the spec's verses, the hand class of conformity, the stamp;
     the two-by-two (stamped/unstamped against conforming/departing) per pair and overall; the direction of every stamp's
     referent.
  C  the verse-grain alignment — every run verse's best spec verse by token overlap (the runners' engine).
  D  the twelve princes (Numbers 7): the loop's twelve bodies compared, the footer's totals recomputed.
  E  the register gate's view of the receipts (World/step9/REGISTER_INDEX.md as it stands): the classes by count.
Writes STAMP_TABLES_2026-10-03.md (every seat, every step, every alignment pair, in English with the formula glossed).

Run from anywhere: python3 reviews/designed_to_be_compiled_study/stamps_census.py > reviews/designed_to_be_compiled_study/prints/stamps_census_2026-10-03.out
"""
import collections, json, os, re, sqlite3, sys

_ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
DB = os.path.join(_ROOT, 'Data', 'tanakh.sqlite')
HERE = os.path.dirname(os.path.abspath(__file__))
TABLES = os.path.join(HERE, 'STAMP_TABLES_2026-10-03.md')
REGISTER_INDEX = os.path.join(_ROOT, 'World', 'step9', 'REGISTER_INDEX.md')
TORAH = ['Gen', 'Exod', 'Lev', 'Num', 'Deut']
FULL = {'Gen': 'Genesis', 'Exod': 'Exodus', 'Lev': 'Leviticus', 'Num': 'Numbers', 'Deut': 'Deuteronomy'}
EN_FILE = {'Gen': 'tanakh_genesis_jps1917_en.json', 'Exod': 'tanakh_exodus_jps1917_en.json', 'Lev': 'tanakh_leviticus_jps1917_en.json',
           'Num': 'tanakh_numbers_jps1917_en.json', 'Deut': 'tanakh_deuteronomy_jps1917_en.json'}
# the order of the Bible's books as the DB spells them (the DB's ids run alphabetically by book, so order is computed here)
BOOK_ORDER = ['Gen', 'Exod', 'Lev', 'Num', 'Deut', 'Josh', 'Judg', 'Ruth', '1Sam', '2Sam', '1Kgs', '2Kgs', '1Chr', '2Chr', 'Ezra', 'Neh', 'Esth', 'Job', 'Ps', 'Prov',
              'Eccl', 'Song', 'Isa', 'Jer', 'Lam', 'Ezek', 'Dan', 'Hos', 'Joel', 'Amos', 'Obad', 'Jonah', 'Mic', 'Nah', 'Hab', 'Zeph', 'Hag', 'Zech', 'Mal']


def plain(x):
    return ''.join(ch for ch in x if ch != '/' and not (0x0591 <= ord(ch) <= 0x05C7))


def base(lm):
    return lm.split('/')[-1].split(' ')[0]


def ref(k):
    return '%s %d:%d' % (FULL[k[0]], k[1], k[2])


def short(k):
    return '%s %d:%d' % k


# ---------------------------------------------------------------- the text ----------------------------------------------------------------
db = sqlite3.connect('file:%s?mode=ro' % DB, uri=True)
ROWS = db.execute("SELECT v.book, v.chapter, v.verse, w.idx, w.he, w.lemma, w.morph FROM words w JOIN verses v ON w.verse_id=v.id ORDER BY v.id, w.idx").fetchall()
V = collections.OrderedDict()
for b, c, v, i, he, lm, m in ROWS:
    V.setdefault((b, c, v), []).append((plain(he), lm or '', m or ''))
KEYS = sorted(V, key=lambda k: (BOOK_ORDER.index(k[0]) if k[0] in BOOK_ORDER else 99, k[1], k[2]))
EN = {b: json.load(open(os.path.join(_ROOT, 'Data', EN_FILE[b]), encoding='utf-8'))['text'] for b in TORAH}


def en(k):
    try:
        return re.sub(r'\s+', ' ', EN[k[0]][k[1] - 1][k[2] - 1]).strip()
    except Exception:
        return '(no English on file)'


def toks(k):
    return [t[0] for t in V[k]]


def verses(b, c, a, z):
    return [(b, c, v) for v in range(a, z + 1) if (b, c, v) in V]


# ---------------------------------------------------------------- A. THE FORMULA CENSUS ----------------------------------------------------------------
def formula_seats(keys):
    """every verse with k/834 ("as") immediately before 6680 ("commanded"), or k/3605 834 6680 ("according to all that ... commanded")"""
    out = {}
    for k in keys:
        lm = [t[1] for t in V[k]]
        for i in range(len(lm) - 1):
            if 'k/834' in lm[i] and base(lm[i + 1]) == '6680':
                out.setdefault(k, []).append(('AS', i))
        for i in range(len(lm) - 2):
            if 'k/3605' in lm[i] and base(lm[i + 1]) == '834' and base(lm[i + 2]) == '6680':
                out.setdefault(k, []).append(('ALL', i))
    return out


TORAH_KEYS = [k for k in KEYS if k[0] in TORAH]
SEATS = formula_seats(TORAH_KEYS)
ALL_SEATS = formula_seats(KEYS)

# the hand reading: (commander, actor, class) — typed from each verse read whole; the script checks the commander's token where one is named
FORMULA_READING = {
    ('Gen', 6, 22): ('God', 'Noah did', 'RECEIPT'), ('Gen', 7, 5): ('the LORD', 'Noah did', 'RECEIPT'), ('Gen', 7, 9): ('God', 'the animals came to Noah', 'RECEIPT'),
    ('Gen', 7, 16): ('God', 'the animals went in', 'RECEIPT'), ('Gen', 21, 4): ('God', 'Abraham circumcised Isaac', 'RECEIPT'),
    ('Gen', 47, 11): ('Pharaoh', 'Joseph gave his family a holding', 'RECEIPT'), ('Gen', 50, 12): ('Jacob', 'his sons buried him', 'RECEIPT'),
    ('Exod', 7, 6): ('the LORD', 'Moses and Aaron did so', 'RECEIPT'), ('Exod', 7, 10): ('the LORD', 'Aaron cast down the staff', 'RECEIPT'),
    ('Exod', 7, 20): ('the LORD', 'Moses and Aaron struck the Nile', 'RECEIPT'), ('Exod', 12, 28): ('the LORD', 'Israel did (the Passover)', 'RECEIPT'),
    ('Exod', 12, 50): ('the LORD', 'Israel did (the Passover statute)', 'RECEIPT'), ('Exod', 16, 24): ('Moses', 'the people laid up the manna', 'RECEIPT'),
    ('Exod', 16, 34): ('the LORD', 'Aaron laid up the jar', 'RECEIPT'), ('Exod', 23, 15): ('the LORD (I)', 'you shall keep the feast — a law', 'CITATION'),
    ('Exod', 29, 35): ('the LORD (I)', 'you shall do to Aaron — the spec', 'CITATION'), ('Exod', 31, 11): ('the LORD (I)', 'the craftsmen shall do — the spec', 'CITATION'),
    ('Exod', 34, 4): ('the LORD', 'Moses hewed the tablets', 'RECEIPT'),
    ('Exod', 39, 1): ('the LORD', 'they made the garments (the heading)', 'RECEIPT'), ('Exod', 39, 5): ('the LORD', 'the ephod\'s band', 'RECEIPT'),
    ('Exod', 39, 7): ('the LORD', 'the shoulder stones set', 'RECEIPT'), ('Exod', 39, 21): ('the LORD', 'the breastplate bound', 'RECEIPT'),
    ('Exod', 39, 26): ('the LORD', 'the robe\'s bells and pomegranates', 'RECEIPT'), ('Exod', 39, 29): ('the LORD', 'the sash', 'RECEIPT'),
    ('Exod', 39, 31): ('the LORD', 'the plate\'s cord', 'RECEIPT'), ('Exod', 39, 32): ('the LORD', 'Israel did all the work', 'RECEIPT'),
    ('Exod', 39, 42): ('the LORD', 'Israel did all the work (the inspection)', 'RECEIPT'), ('Exod', 39, 43): ('the LORD', 'Moses saw they had done it', 'RECEIPT'),
    ('Exod', 40, 16): ('the LORD', 'Moses did (the erection\'s head)', 'RECEIPT'), ('Exod', 40, 19): ('the LORD', 'Moses spread the tent and covering', 'RECEIPT'),
    ('Exod', 40, 21): ('the LORD', 'Moses screened the ark with the veil', 'RECEIPT'), ('Exod', 40, 23): ('the LORD', 'Moses arranged the bread', 'RECEIPT'),
    ('Exod', 40, 25): ('the LORD', 'Moses raised the lamps', 'RECEIPT'), ('Exod', 40, 27): ('the LORD', 'Moses burned incense', 'RECEIPT'),
    ('Exod', 40, 29): ('the LORD', 'Moses offered the burnt and meal offering', 'RECEIPT'), ('Exod', 40, 32): ('the LORD', 'they washed at the laver', 'RECEIPT'),
    ('Lev', 8, 4): ('the LORD', 'Moses assembled the congregation', 'RECEIPT'), ('Lev', 8, 9): ('the LORD', 'Moses set the turban and plate on Aaron', 'RECEIPT'),
    ('Lev', 8, 13): ('the LORD', 'Moses dressed the sons', 'RECEIPT'), ('Lev', 8, 17): ('the LORD', 'the bull burned outside the camp', 'RECEIPT'),
    ('Lev', 8, 21): ('the LORD', 'the ram smoked as a burnt offering', 'RECEIPT'), ('Lev', 8, 29): ('the LORD', 'the breast waved, Moses\' portion', 'RECEIPT'),
    ('Lev', 8, 31): ('Moses (I)', 'Aaron and his sons shall eat it — Moses\' speech', 'CITATION'), ('Lev', 9, 7): ('the LORD', 'offer your sin offering — Moses\' command', 'CITATION'),
    ('Lev', 9, 10): ('the LORD', 'Aaron smoked the fat of the sin offering', 'RECEIPT'), ('Lev', 9, 21): ('Moses', 'Aaron waved the breasts and thigh', 'RECEIPT'),
    ('Lev', 10, 15): ('the LORD', 'the breast and thigh are yours — Moses\' speech', 'CITATION'), ('Lev', 10, 18): ('Moses (I)', 'you should have eaten it — Moses\' speech', 'CITATION'),
    ('Lev', 16, 34): ('the LORD', 'he (Aaron) did (the Day of Atonement)', 'RECEIPT'), ('Lev', 24, 23): ('the LORD', 'Israel stoned the blasphemer', 'RECEIPT'),
    ('Num', 1, 19): ('the LORD', 'Moses numbered them', 'RECEIPT'), ('Num', 1, 54): ('the LORD', 'Israel did (the Levites\' charge)', 'RECEIPT'),
    ('Num', 2, 33): ('the LORD', 'the Levites not numbered', 'RECEIPT'), ('Num', 2, 34): ('the LORD', 'Israel camped and journeyed', 'RECEIPT'),
    ('Num', 3, 16): ('(he was commanded)', 'Moses numbered the Levites', 'RECEIPT'), ('Num', 3, 42): ('the LORD', 'Moses numbered the firstborn', 'RECEIPT'),
    ('Num', 3, 51): ('the LORD', 'Moses gave the redemption money', 'RECEIPT'), ('Num', 8, 3): ('the LORD', 'Aaron lit the lamps', 'RECEIPT'),
    ('Num', 8, 20): ('the LORD', 'Moses, Aaron and Israel did to the Levites', 'RECEIPT'), ('Num', 8, 22): ('the LORD', 'they did to the Levites', 'RECEIPT'),
    ('Num', 9, 5): ('the LORD', 'Israel kept the Passover', 'RECEIPT'), ('Num', 15, 36): ('the LORD', 'the congregation stoned the gatherer', 'RECEIPT'),
    ('Num', 17, 26): ('the LORD', 'Moses put back the staffs', 'RECEIPT'), ('Num', 20, 9): ('the LORD (He)', 'Moses took the staff', 'RECEIPT'),
    ('Num', 20, 27): ('the LORD', 'Moses went up Mount Hor', 'RECEIPT'), ('Num', 26, 4): ('the LORD', 'from twenty years old — the command\'s own line', 'CITATION'),
    ('Num', 27, 11): ('the LORD', 'a statute of judgment — the law\'s footer', 'CITATION'), ('Num', 27, 22): ('the LORD', 'Moses took Joshua', 'RECEIPT'),
    ('Num', 30, 1): ('the LORD', 'Moses told Israel', 'RECEIPT'), ('Num', 31, 7): ('the LORD', 'they warred against Midian', 'RECEIPT'),
    ('Num', 31, 31): ('the LORD', 'Moses and Eleazar did', 'RECEIPT'), ('Num', 31, 41): ('the LORD', 'Moses gave the tribute to Eleazar', 'RECEIPT'),
    ('Num', 31, 47): ('the LORD', 'Moses gave to the Levites', 'RECEIPT'), ('Num', 36, 10): ('the LORD', 'the daughters of Zelophehad did', 'RECEIPT'),
    ('Deut', 1, 3): ('the LORD', 'Moses spoke to Israel', 'RECEIPT'), ('Deut', 1, 19): ('the LORD', 'we journeyed from Horeb — retold', 'RETOLD'),
    ('Deut', 1, 41): ('the LORD', 'we will go up and fight — a promise', 'CITATION'), ('Deut', 4, 5): ('the LORD', 'I have taught you — retold', 'RETOLD'),
    ('Deut', 5, 12): ('the LORD', 'keep the sabbath — the Decalogue', 'CITATION'), ('Deut', 5, 16): ('the LORD', 'honor your father and mother — the Decalogue', 'CITATION'),
    ('Deut', 5, 32): ('the LORD', 'observe to do — a charge', 'CITATION'), ('Deut', 6, 25): ('the LORD (He)', 'to do all this commandment — a charge', 'CITATION'),
    ('Deut', 10, 5): ('the LORD', 'I put the tablets in the ark — retold', 'RETOLD'), ('Deut', 12, 21): ('Moses (I)', 'you shall slaughter — a law', 'CITATION'),
    ('Deut', 20, 17): ('the LORD', 'you shall utterly destroy — a law', 'CITATION'), ('Deut', 24, 8): ('Moses (I)', 'observe as the priests teach — a law', 'CITATION'),
    ('Deut', 26, 14): ('the LORD (You)', 'I have done all You commanded — the tithe declaration', 'RETOLD'), ('Deut', 34, 9): ('the LORD', 'Israel hearkened to Joshua', 'RECEIPT'),
}
assert set(FORMULA_READING) == set(SEATS), (sorted(set(FORMULA_READING) - set(SEATS)), sorted(set(SEATS) - set(FORMULA_READING)))
COMMANDER_TOKEN = {'the LORD': '3068', 'God': '430', 'Moses': '4872', 'Pharaoh': '6547'}
_BAD = []
for k, (cmdr, actor, cls) in FORMULA_READING.items():
    if cmdr in COMMANDER_TOKEN:
        lms = [base(t[1]) for t in V[k]]
        pos = [i for f, i in SEATS[k]]
        if not any(COMMANDER_TOKEN[cmdr] in lms[i + 1:i + 6] for i in pos):
            _BAD.append((k, cmdr, lms))
assert not _BAD, _BAD


def formula_phrase(k):
    """the formula's own tokens, consonantal, with the English gloss beside them"""
    out = []
    for f, i in SEATS.get(k, ALL_SEATS.get(k, [])):
        n = 2 if f == 'AS' else 3
        lms = [base(t[1]) for t in V[k]]
        j = i + n
        # take the commander and the object if named: the LORD / God / Moses / Pharaoh / him / them
        while j < len(V[k]) and (lms[j] in ('3068', '430', '4872', '6547', '853') or V[k][j][2].endswith('Sp3ms') or V[k][j][2].endswith('Sp3mp')) and j < i + n + 3:
            j += 1
        out.append(' '.join(toks(k)[i:j]))
    return out


GLOSS = {'AS': '"as [X] commanded ..."', 'ALL': '"according to all that [X] commanded ..."'}

# ---------------------------------------------------------------- B. THE FOUR PAIRS ----------------------------------------------------------------
# each step: (label, run verses, spec verses, CONTENT, ORDER, stamp verse or None, stamp form, the note). CONTENT: SAME / CHANGED / ADDED.
# ORDER: SAME / MOVED. A step CONFORMS when content SAME and order SAME; otherwise it DEPARTS, and the note says how.
# stamp forms: LORD-MOSES = "as the LORD commanded Moses"; LORD-HIM = "as the LORD commanded him"; LORD = "as the LORD commanded";
# MOSES = "as Moses commanded"; ALL = "according to all that the LORD commanded"; FIRST = "like the first" (כָּרִאשׁוֹן); PRESCRIBED = "as prescribed" (כַּמִּשְׁפָּט)
E = lambda c, a, z: [('Exod', c, v) for v in range(a, z + 1)]
L = lambda c, a, z: [('Lev', c, v) for v in range(a, z + 1)]
N = lambda c, a, z: [('Num', c, v) for v in range(a, z + 1)]

PAIRS = collections.OrderedDict()
PAIRS['I-a THE MAKING (Exodus 25-27, 30 the spec; 36:8-38:31 the run)'] = [
    ('M1 the curtains', E(36, 8, 19), E(26, 1, 14), 'SAME', 'MOVED', None, None, 'the house made before the ark against the spec\'s ark-first (25:10 before 26:1); the idiom shifts ("a woman to her sister" to "one to one"); the overhang clause 26:12-13 dropped'),
    ('M2 the boards', E(36, 20, 34), E(26, 15, 30), 'SAME', 'MOVED', None, None, 'before the ark; 26:30 "you shall erect" dropped (its run is 40:18)'),
    ('M3 the veil and the screen', E(36, 35, 38), E(26, 31, 37), 'SAME', 'MOVED', None, None, 'before the ark; the placements 26:33-35 dropped (their run is 40:21-24)'),
    ('M4 the ark', E(37, 1, 9), E(25, 10, 22), 'SAME', 'MOVED', None, None, 'after the house; the ban on the staves 25:15, the testimony 25:16 and 25:21, the meeting 25:22 dropped (their run is 40:20 and Leviticus 1:1)'),
    ('M5 the table', E(37, 10, 16), E(25, 23, 30), 'SAME', 'SAME', None, None, 'numerals equal; the bread 25:30 dropped (its run is 40:23)'),
    ('M6 the lampstand', E(37, 17, 24), E(25, 31, 40), 'SAME', 'SAME', None, None, 'the lighting 25:37 and the pattern 25:40 dropped (the lighting\'s run is 40:25); the run counts "seven lamps"'),
    ('M7 the incense altar', E(37, 25, 28), E(30, 1, 10), 'SAME', 'MOVED', None, None, 'from the later speech of chapter 30, set among the vessels of chapter 25; 30:6-10 (its place, Aaron\'s burning, the yearly atonement) dropped'),
    ('M8 the oil and the incense', E(37, 29, 29), E(30, 22, 38), 'SAME', 'MOVED', None, None, 'from chapter 30; the recipes\' measures not restated'),
    ('M9 the altar of burnt offering', E(38, 1, 7), E(27, 1, 8), 'SAME', 'SAME', None, None, 'the vessels, the net and the ledge 27:3-5 and the pattern 27:8 dropped'),
    ('M10 the laver', E(38, 8, 8), E(30, 17, 21), 'SAME', 'MOVED', None, None, 'from chapter 30; the mirrors of the women added as its material; the washing 30:19-21 dropped (its run is 40:30-32)'),
    ('M11 the court', E(38, 9, 20), E(27, 9, 19), 'SAME', 'SAME', None, None, '27:15, 27:17-19 dropped by the alignment'),
    ('M12 the accounts', E(38, 21, 31), E(30, 11, 16), 'ADDED', 'SAME', None, None, 'an accounting the spec never commanded; its silver is the census half-shekel of 30:11-16'),
]
PAIRS['I-b THE GARMENTS (Exodus 28 the spec; 39:1-43 the run)'] = [
    ('G0 the heading: the garments of service, the holy garments', E(39, 1, 1), E(28, 2, 4), 'SAME', 'SAME', ('Exod', 39, 1), 'LORD-MOSES', 'the run opens with the stamp on its heading'),
    ('G1 the ephod', E(39, 2, 5), E(28, 6, 8), 'SAME', 'SAME', ('Exod', 39, 5), 'LORD-MOSES', '39:3 adds the process (the gold beaten into plates and cut into threads) — a making detail the spec never states, no departure in the thing made'),
    ('G2 the shoulder stones', E(39, 6, 7), E(28, 9, 12), 'SAME', 'SAME', ('Exod', 39, 7), 'LORD-MOSES', 'the engraving 28:9-11 folded into one verse; 28:12 "Aaron shall bear their names" (a use clause) dropped'),
    ('G3 the breastplate', E(39, 8, 21), E(28, 15, 28), 'SAME', 'SAME', ('Exod', 39, 21), 'LORD-MOSES', '28:29-30 the names borne and the Urim (use clauses) dropped'),
    ('G4 the robe', E(39, 22, 26), E(28, 31, 35), 'SAME', 'SAME', ('Exod', 39, 26), 'LORD-MOSES', '28:35 the sound and "that he die not" (use clauses) dropped'),
    ('G5 the tunics, turban, caps, breeches, sash', E(39, 27, 29), E(28, 39, 42), 'SAME', 'MOVED', ('Exod', 39, 29), 'LORD-MOSES', 'the white set made after the robe where the spec names the plate between (28:36-38); the sash moved after the breeches; 28:41 the investiture and 28:43 the statute dropped (their run is Leviticus 8)'),
    ('G6 the plate', E(39, 30, 31), E(28, 36, 38), 'SAME', 'MOVED', ('Exod', 39, 31), 'LORD-MOSES', 'fourth in the spec, last in the run; 28:38 the plate\'s propitiation (a use clause) dropped'),
    ('G7 the completion, the delivery, the inspection', E(39, 32, 43), E(25, 1, 9) + E(31, 1, 11), 'SAME', 'SAME', ('Exod', 39, 32), 'ALL', 'three receipts of the whole work (39:32 "according to all", 39:42 "according to all", 39:43 "as the LORD commanded"); the manifest 39:33-41 has no spec verse'),
]
PAIRS['I-c THE ERECTION (Exodus 40:1-15 the command, 25-30 the specs; 40:17-33 the run)'] = [
    ('E1 the tabernacle erected, the tent spread, the covering', E(40, 17, 19), E(40, 2, 2) + E(26, 30, 30) + E(26, 7, 7) + E(26, 14, 14), 'SAME', 'SAME', ('Exod', 40, 19), 'LORD-MOSES', 'the use clause 26:30 "erect" and the tent-and-covering of 26:7, 26:14 run'),
    ('E2 the testimony into the ark, the staves, the cover; the veil screening', E(40, 20, 21), E(40, 3, 3) + E(25, 15, 16) + E(25, 21, 21) + E(26, 33, 33), 'SAME', 'SAME', ('Exod', 40, 21), 'LORD-MOSES', 'four use clauses the making dropped (25:15, 25:16, 25:21, 26:33) run here'),
    ('E3 the table north; the bread arranged', E(40, 22, 23), E(40, 4, 4) + E(26, 35, 35) + E(25, 30, 30), 'SAME', 'SAME', ('Exod', 40, 23), 'LORD-MOSES', '25:30 "bread before Me continually" run (the law of the bread is Leviticus 24:5-9, later)'),
    ('E4 the lampstand south; the lamps raised', E(40, 24, 25), E(40, 4, 4) + E(26, 35, 35) + E(25, 37, 37) + E(27, 20, 21), 'SAME', 'SAME', ('Exod', 40, 25), 'LORD-MOSES', '25:37 "light its lamps" and 27:20-21 run (the law of the lamps is Leviticus 24:1-4, later)'),
    ('E5 the golden altar before the veil; MOSES burned incense', E(40, 26, 27), E(40, 5, 5) + E(30, 6, 7), 'CHANGED', 'SAME', ('Exod', 40, 27), 'LORD-MOSES', 'the actor: 30:7 "AARON shall burn on it incense of spices"; the run has Moses burn it — the one stamped step whose actor the spec names otherwise'),
    ('E6 the screen of the door', E(40, 28, 28), E(40, 5, 5) + E(26, 36, 37), 'SAME', 'SAME', None, None, 'a placement with no use clause in the spec — UNSTAMPED'),
    ('E7 the altar of burnt offering at the door; the burnt and meal offering offered', E(40, 29, 29), E(40, 6, 6) + E(29, 38, 42), 'SAME', 'SAME', ('Exod', 40, 29), 'LORD-MOSES', 'the daily offering of 29:38-42 run — its spec is addressed to Moses ("this is what YOU shall offer"), so Moses offering it is no change of actor'),
    ('E8 the laver between the tent and the altar; Moses, Aaron and his sons washed', E(40, 30, 32), E(40, 7, 7) + E(30, 18, 21), 'CHANGED', 'SAME', ('Exod', 40, 32), 'LORD-MOSES', 'the actor: 30:19 "Aaron and his sons shall wash" — the run adds MOSES; 40:32 repeats 30:20\'s two occasions word for word'),
    ('E9 the court and its screen; Moses finished the work', E(40, 33, 33), E(40, 8, 8) + E(27, 9, 18), 'SAME', 'SAME', None, None, 'a placement with no use clause — UNSTAMPED'),
]
ERECTION_UNRUN = [('40:9-11 the anointing of the tabernacle, the altar, the laver', 'Leviticus 8:10-11'), ('40:12-15 the washing, dressing and anointing of Aaron and his sons', 'Leviticus 8:6-13')]
PAIRS['II THE INVESTITURE (Exodus 29 the spec, with 40:9-15; Leviticus 8 the run)'] = [
    ('I1 the take-list and the assembling', L(8, 1, 5), E(29, 1, 3), 'SAME', 'SAME', ('Lev', 8, 4), 'LORD-HIM', '"Moses did as the LORD commanded him" — the receipt before the acts; 8:5 "this is the thing the LORD commanded"'),
    ('I2 the washing; Aaron dressed (tunic, sash, robe, ephod, band, breastplate with the Urim, turban, plate)', L(8, 6, 9), E(29, 4, 6) + E(28, 30, 30) + E(29, 9, 9), 'SAME', 'SAME', ('Lev', 8, 9), 'LORD-MOSES', 'the sash (29:9) and the Urim and Thummim (28:30) come from the spec\'s other verses; 29:5\'s own order kept'),
    ('I3 the tabernacle anointed; the altar sprinkled SEVEN times and anointed with its vessels; the laver', L(8, 10, 11), E(40, 9, 11) + E(30, 26, 29), 'ADDED', 'SAME', None, None, 'the sevenfold sprinkling of the altar has no spec verse anywhere; the step itself is Exodus 40:9-11\'s, not Exodus 29\'s — UNSTAMPED'),
    ('I4 Aaron anointed', L(8, 12, 12), E(29, 7, 7) + E(40, 13, 13), 'SAME', 'MOVED', None, None, '29:7 anoints Aaron directly after his dressing; the run interposes the tabernacle\'s anointing (8:10-11) — UNSTAMPED'),
    ('I5 the sons dressed (tunics, sashes, caps)', L(8, 13, 13), E(29, 8, 9), 'SAME', 'SAME', ('Lev', 8, 13), 'LORD-MOSES', ''),
    ('I6 the sin-offering bull: hands laid, slaughter, finger-blood on the horns, poured at the base, fat smoked, flesh and hide burned outside', L(8, 14, 17), E(29, 10, 14) + E(29, 36, 37), 'SAME', 'SAME', ('Lev', 8, 17), 'LORD-MOSES', '8:15 "sanctified it to atone upon it" draws on 29:36-37 (the altar\'s atonement)'),
    ('I7 the burnt-offering ram: hands, slaughter, blood around, cut, head and pieces and fat smoked, entrails and legs washed, the whole smoked', L(8, 18, 21), E(29, 15, 18), 'SAME', 'SAME', ('Lev', 8, 21), 'LORD-MOSES', ''),
    ('I8 the ram of installation: blood on the right ear, thumb, toe of Aaron and of the sons, around; fat, tail, kidneys, lobe, right thigh, the three breads waved and smoked; the breast waved, Moses\' portion', L(8, 22, 29), E(29, 19, 20) + E(29, 22, 26), 'SAME', 'SAME', ('Lev', 8, 29), 'LORD-MOSES', '29:21 (the sprinkling on the garments) is skipped at its place — see I9'),
    ('I9 the anointing oil and the blood sprinkled on Aaron, his garments, his sons, their garments', L(8, 30, 30), E(29, 21, 21), 'SAME', 'MOVED', None, None, 'the spec places it between the blood on the extremities (29:20) and the fat (29:22); the run after the wave (8:29) — UNSTAMPED'),
    ('I10 boil the flesh at the door, eat it with the bread; burn the remainder (Moses\' speech)', L(8, 31, 32), E(29, 31, 34), 'SAME', 'SAME', ('Lev', 8, 31), 'CITATION', '"as I commanded" (or "as I was commanded") inside Moses\' speech — the formula as a citation, not a receipt'),
    ('I11 seven days at the door (Moses\' speech)', L(8, 33, 35), E(29, 30, 30) + E(29, 35, 35), 'SAME', 'SAME', None, 'OTHER', '8:35 "for so I am commanded" (כִּי כֵן צֻוֵּיתִי "for so I was commanded") — another form'),
    ('I12 the chapter\'s receipt', L(8, 36, 36), E(29, 1, 37), 'SAME', 'SAME', None, 'OTHER', '"Aaron and his sons did all the things which the LORD commanded by the hand of Moses" — the relative form, not the comparative'),
]
INVESTITURE_UNRUN = [('29:27-28 the statute of the wave portions', 'a law clause, not a step'), ('29:29-30 the garments to the son after him', 'a law clause'),
                     ('29:36-37 the bull every day for seven days; the altar\'s seven-day atonement', 'not narrated; 8:15 "to atone upon it" the trace'),
                     ('29:38-42 the daily offering', 'run at Exodus 40:29'), ('29:43-46 the promise', 'a promise, not a step')]
PAIRS['III THE EIGHTH DAY (Leviticus 1-4 and 7 the spec, 9:2-4 Moses\' own take-list; Leviticus 9 the run)'] = [
    ('D1 the take-list carried out: "they took what Moses commanded"', L(9, 1, 5), L(9, 2, 4) + L(4, 3, 3) + L(4, 14, 14), 'CHANGED', 'SAME', ('Lev', 9, 5), 'MOSES', 'against Moses\' take-list (9:2-4) the taking conforms and is stamped; against Leviticus 4 the animals are changed in the command itself — a CALF for the anointed\'s bull (4:3), a HE-GOAT for the congregation\'s bull (4:14)'),
    ('D2 Moses\' command: "this is the thing the LORD commanded"; "offer ... as the LORD commanded"', L(9, 6, 7), L(9, 2, 4), 'SAME', 'SAME', ('Lev', 9, 7), 'CITATION', 'the formula inside a command — a citation, not a receipt'),
    ('D3 Aaron\'s calf slaughtered; the blood: finger on the horns, poured at the base', L(9, 8, 9), L(4, 5, 7) + L(4, 25, 25), 'CHANGED', 'SAME', None, None, 'the spec for the ANOINTED priest\'s sin offering takes the blood inside (4:5-7: before the veil, the incense altar\'s horns, seven times); the run uses the OUTER protocol of 4:25 and 4:30 — UNSTAMPED'),
    ('D4 the fat, the kidneys and the lobe smoked', L(9, 10, 10), L(4, 8, 10), 'SAME', 'SAME', ('Lev', 9, 10), 'LORD-MOSES', 'the day\'s one full-form stamp, on the one act of the calf that follows the spec'),
    ('D5 the flesh and the hide burned outside the camp', L(9, 11, 11), L(4, 11, 12) + L(6, 19, 19), 'CHANGED', 'SAME', None, None, 'the inner-blood carcass rule (4:11-12) applied to an outer-blood offering, whose flesh the spec has eaten (6:19) — UNSTAMPED'),
    ('D6 the ram burnt offering: blood around; pieces and head smoked; entrails and legs washed and smoked', L(9, 12, 14), L(1, 10, 13), 'SAME', 'SAME', None, None, 'conforms to the flock\'s burnt offering — UNSTAMPED'),
    ('D7 the people\'s goat slaughtered and "purified like the first"', L(9, 15, 15), L(9, 8, 9) + L(4, 24, 25), 'SAME', 'SAME', ('Lev', 9, 15), 'FIRST', 'the stamp\'s form is "like the first" (כָּרִאשׁוֹן "like the first") — a pointer to 9:8-9 inside the run'),
    ('D8 the burnt offering "as prescribed"', L(9, 16, 16), L(1, 3, 13), 'SAME', 'SAME', ('Lev', 9, 16), 'PRESCRIBED', 'the stamp\'s form is "as prescribed" (כַּמִּשְׁפָּט "as prescribed") — a pointer into Leviticus 1'),
    ('D9 the meal offering: his palm filled, smoked, beside the morning burnt offering', L(9, 17, 17), L(2, 1, 2) + E(29, 39, 39), 'SAME', 'SAME', None, None, '"his palm" for the spec\'s "his fistful" (2:2); the morning offering of Exodus 29:39 already on the altar — UNSTAMPED'),
    ('D10 the ox and the ram peace offerings: blood around; the fats on the breasts; smoked', L(9, 18, 20), L(3, 1, 5) + L(3, 6, 11) + L(7, 30, 30), 'SAME', 'SAME', None, None, 'one fat list for two species (the tail is the ram\'s alone, 3:9) — UNSTAMPED'),
    ('D11 the breasts and the right thigh waved', L(9, 21, 21), L(7, 30, 34), 'SAME', 'SAME', ('Lev', 9, 21), 'MOSES', '"as Moses commanded" — the dues of 7:30-34 are the law "which the LORD commanded Moses" (7:38)'),
    ('D12 the blessing, the glory, the fire', L(9, 22, 24), L(9, 4, 4) + L(9, 6, 6), 'SAME', 'SAME', None, None, 'the promise of 9:4 and 9:6 fulfilled; no spec step'),
]
PAIRS['IV THE TWELVE PRINCES (Numbers 7:11 the command, 2:3-31 the order, Leviticus 1-4 the classes; 7:12-83 the run; 7:84-88 the footer)'] = [
    ('P the twelve blocks, one prince a day in the camp\'s order', N(7, 12, 83), N(7, 11, 11) + N(2, 3, 31), 'SAME', 'SAME', None, 'FOOTER', 'no comparative stamp; the receipt is the footer\'s arithmetic (section D): twelve identical bodies, their totals summed'),
]
# the day's seats of the stamp inside the run's own verses, for the stamp-direction count (every stamp's referent: BACKWARD / INTERNAL / FORWARD)
STAMP_REFERENT = {
    ('Exod', 39, 1): ('Exod', 28, 2), ('Exod', 39, 5): ('Exod', 28, 8), ('Exod', 39, 7): ('Exod', 28, 12), ('Exod', 39, 21): ('Exod', 28, 28), ('Exod', 39, 26): ('Exod', 28, 34),
    ('Exod', 39, 29): ('Exod', 28, 39), ('Exod', 39, 31): ('Exod', 28, 37), ('Exod', 39, 32): ('Exod', 25, 9), ('Exod', 39, 42): ('Exod', 25, 9), ('Exod', 39, 43): ('Exod', 25, 9),
    ('Exod', 40, 16): ('Exod', 40, 2), ('Exod', 40, 19): ('Exod', 26, 14), ('Exod', 40, 21): ('Exod', 26, 33), ('Exod', 40, 23): ('Exod', 25, 30), ('Exod', 40, 25): ('Exod', 25, 37),
    ('Exod', 40, 27): ('Exod', 30, 7), ('Exod', 40, 29): ('Exod', 29, 38), ('Exod', 40, 32): ('Exod', 30, 20),
    ('Lev', 8, 4): ('Exod', 29, 1), ('Lev', 8, 9): ('Exod', 29, 6), ('Lev', 8, 13): ('Exod', 29, 8), ('Lev', 8, 17): ('Exod', 29, 14), ('Lev', 8, 21): ('Exod', 29, 18), ('Lev', 8, 29): ('Exod', 29, 26),
    ('Lev', 9, 5): ('Lev', 9, 2), ('Lev', 9, 10): ('Lev', 4, 8), ('Lev', 9, 15): ('Lev', 9, 8), ('Lev', 9, 16): ('Lev', 1, 3), ('Lev', 9, 21): ('Lev', 7, 30),
}


def direction(stamp, target):
    a = (TORAH.index(stamp[0]), stamp[1], stamp[2]); b = (TORAH.index(target[0]), target[1], target[2])
    if b < a: return 'BACKWARD'
    if b == a: return 'SELF'
    return 'FORWARD'


# ---------------------------------------------------------------- C. THE ALIGNMENT ENGINE (the runners') ----------------------------------------------------------------
def norm(w):
    w = re.sub(r'^ו', '', w); w = re.sub(r'^[הלכב]', '', w) if len(w) > 3 else w
    return w


def bag(k): return collections.Counter(norm(w) for w in toks(k))


def jac(a, b):
    A, B = bag(a), bag(b); i = sum((A & B).values()); u = sum((A | B).values()); return i / u if u else 0


def best_match(run_verse, pool):
    return max(((round(jac(run_verse, s), 2), s) for s in pool), key=lambda x: (x[0], [-TORAH.index(x[1][0]), -x[1][1], -x[1][2]]))


POOLS = {
    'I-a': E(25, 10, 40) + E(26, 1, 37) + E(27, 1, 21) + E(30, 1, 10) + E(30, 17, 21) + E(30, 22, 38) + E(30, 11, 16),
    'I-b': E(28, 1, 43) + E(25, 1, 9) + E(31, 1, 11),
    'I-c': E(40, 1, 15),
    'I-c*': [k for c in range(25, 31) for k in verses('Exod', c, 1, 60)],
    'II': E(29, 1, 37) + E(40, 9, 15) + E(30, 26, 30),
    'III': [k for c in (1, 2, 3, 4, 6, 7) for k in verses('Lev', c, 1, 60)] + [('Exod', 29, 39)],
}


def pool_for(name):
    return POOLS[name.split(' ')[0]]


# ---------------------------------------------------------------- D. THE PRINCES ----------------------------------------------------------------
BLOCKS = [(d, N(7, 12 + 6 * (d - 1), 17 + 6 * (d - 1))) for d in range(1, 13)]
PRINCE_BODY = {'silver dish (shekels)': 130, 'silver bowl (shekels)': 70, 'golden spoon (shekels)': 10, 'bullock': 1, 'ram': 1, 'lamb': 1, 'goat for a sin offering': 1,
               'oxen for peace offerings': 2, 'rams for peace offerings': 5, 'he-goats for peace offerings': 5, 'lambs for peace offerings': 5}
FOOTER_TOTALS = {'silver dishes': 12, 'silver bowls': 12, 'golden spoons': 12, 'silver (shekels)': 2400, 'gold (shekels)': 120, 'bullocks': 12, 'rams': 12, 'lambs': 12,
                 'goats for a sin offering': 12, 'oxen for peace offerings': 24, 'rams for peace offerings': 60, 'he-goats for peace offerings': 60, 'lambs for peace offerings': 60}
FOOTER_CHECK = {'silver (shekels)': 12 * (130 + 70), 'gold (shekels)': 12 * 10, 'oxen for peace offerings': 12 * 2, 'rams for peace offerings': 12 * 5,
                'he-goats for peace offerings': 12 * 5, 'lambs for peace offerings': 12 * 5}
FOOTER_TOKENS = {('Num', 7, 85): ['אלפים', 'וארבע', 'מאות'], ('Num', 7, 86): ['עשרים', 'ומאה'], ('Num', 7, 87): ['שנים', 'עשר'], ('Num', 7, 88): ['עשרים', 'וארבעה', 'ששים']}


TOKEN_GLOSS = {'את': 'the object marker', 'המקריב': 'he that offered', 'הראשון': 'the first', 'ויהי': 'and it was', 'וקרבנו': 'and his offering', 'למטה': 'of the tribe',
               'עתודים': 'he-goats, full spelling', 'עתדים': 'he-goats, short spelling', 'לבני': 'of the sons of', 'נשיא': 'prince', 'הקרב': 'he offered', 'הקריב': 'offered',
               'יום': 'day', 'עשר': 'ten', 'שנים': 'two', 'עשתי': 'eleven (first part)'}


def glossed(words):
    return ', '.join('%s ("%s")' % (w, TOKEN_GLOSS.get(w, '?')) for w in words) if words else '-'


def block_core(ks):
    """the block's tokens with the proper nouns (the prince, his father, his tribe) and the ordinal day removed"""
    out = []
    for k in ks:
        for he, lm, m in V[k]:
            if 'Np' in m or '/Ao' in m or m.startswith('HAo') or 'Ao' in m.split('/')[-1]:
                continue
            out.append(he)
    return out


# ---------------------------------------------------------------- E. THE REGISTER'S VIEW ----------------------------------------------------------------
def register_receipts():
    rows = []
    try:
        txt = open(REGISTER_INDEX, encoding='utf-8').read().split('\n')
    except OSError:
        return rows, 'no REGISTER_INDEX.md on file'
    on = False
    for ln in txt:
        if ln.startswith('-- B. THE RECEIPTS'): on = True; continue
        if on and ln.startswith('-- '): break
        if on and ln.strip():
            m = re.match(r'\s+(\w+ \d+:\d+)\s+(\S+)\s+(\S+)', ln)
            if m: rows.append((m.group(1), m.group(2), m.group(3)))
    head = [ln for ln in txt if ln.startswith('DECLARED')]
    return rows, (head[0] if head else '')


# ---------------------------------------------------------------- THE PRINT ----------------------------------------------------------------
def main():
    out = []
    P = out.append
    P('stamps_census.py — SITTING 2 THE STAMPS (2026-10-03) — read-only over Data/tanakh.sqlite; the hand readings are data in this file')
    P('')
    # ---- A
    P('==== A. THE FORMULA CENSUS (the Torah) ====')
    byform = collections.Counter(f for k in SEATS for f, i in SEATS[k])
    P('verses carrying the formula: %d — the forms: AS (כַּאֲשֶׁר צִוָּה "as [X] commanded") %d, ALL (כְּכֹל אֲשֶׁר צִוָּה "according to all that [X] commanded") %d' % (len(SEATS), byform['AS'], byform['ALL']))
    bybook = collections.Counter(k[0] for k in SEATS)
    P('by book: ' + ', '.join('%s %d' % (FULL[b], bybook[b]) for b in TORAH))
    bycls = collections.Counter(FORMULA_READING[k][2] for k in SEATS)
    P('by the hand class: RECEIPT (a narrated act closed by the formula) %d, RETOLD (a receipt in the first person) %d, CITATION (the formula inside a law or command) %d' % (bycls['RECEIPT'], bycls['RETOLD'], bycls['CITATION']))
    bycmd = collections.Counter(FORMULA_READING[k][0] for k in SEATS)
    P('by the commander named: ' + ', '.join('%s %d' % (c, n) for c, n in bycmd.most_common()))
    rec = [k for k in SEATS if FORMULA_READING[k][2] == 'RECEIPT']
    P('the receipts by book: ' + ', '.join('%s %d' % (FULL[b], collections.Counter(k[0] for k in rec)[b]) for b in TORAH))
    # the clusters: the chapters holding three or more receipts
    bych = collections.Counter((k[0], k[1]) for k in rec)
    P('the receipt clusters (chapters with three or more): ' + ', '.join('%s %d: %d' % (FULL[b], c, n) for (b, c), n in sorted(bych.items(), key=lambda x: (TORAH.index(x[0][0]), x[0][1])) if n >= 3))
    in_pairs = [k for k in rec if (k[0] == 'Exod' and k[1] in (39, 40)) or (k[0] == 'Lev' and k[1] in (8, 9))]
    P('receipts inside the four pairs\' run chapters (Exodus 39-40, Leviticus 8-9): %d of %d receipts; outside them %d' % (len(in_pairs), len(rec), len(rec) - len(in_pairs)))
    # the full form across the Tanakh
    def is_full_form(k, i):
        lm = [base(t[1]) for t in V[k]]
        return i + 4 < len(lm) and lm[i + 1] == '6680' and lm[i + 2] == '3068' and lm[i + 3] == '853' and lm[i + 4] == '4872'
    full = [k for k in ALL_SEATS if any(f == 'AS' and is_full_form(k, i) for f, i in ALL_SEATS[k])]
    byb = collections.Counter(k[0] for k in full)
    P('the full form (כַּאֲשֶׁר צִוָּה יְהוָה אֶת־מֹשֶׁה "as the LORD commanded Moses") across the Bible: %d verses — %s' % (len(full), ', '.join('%s %d' % (b, byb[b]) for b in BOOK_ORDER if byb[b])))
    P('the two forms across the Bible, all books: %d verses — %s' % (len(ALL_SEATS), ', '.join('%s %d' % (b, n) for b, n in sorted(collections.Counter(k[0] for k in ALL_SEATS).items(), key=lambda x: BOOK_ORDER.index(x[0]) if x[0] in BOOK_ORDER else 99))))
    P('')
    P('every seat (the Torah), in text order:')
    for k in sorted(SEATS, key=lambda k: (TORAH.index(k[0]), k[1], k[2])):
        cmdr, actor, cls = FORMULA_READING[k]
        P('  %-20s %-4s %-9s commander %-18s %s' % (ref(k), '+'.join(f for f, i in SEATS[k]), cls, cmdr, actor))
    P('')
    # ---- B
    P('==== B. THE FOUR PAIRS, STEP BY STEP ====')
    grand = collections.Counter(); grand_rows = []
    stamp_dirs = collections.Counter()
    for name, steps in PAIRS.items():
        P('-- ' + name)
        c = collections.Counter()
        for label, run, spec, content, order, stamp, form, note in steps:
            conform = 'CONFORMS' if (content == 'SAME' and order == 'SAME') else 'DEPARTS (%s)' % ('/'.join(x for x in (content if content != 'SAME' else '', order if order != 'SAME' else '') if x))
            stamped = 'STAMPED %s %s' % (short(stamp), form) if stamp and form not in ('CITATION',) else ('CITATION %s' % short(stamp) if stamp else ('FOOTER' if form == 'FOOTER' else ('other form' if form == 'OTHER' else 'UNSTAMPED')))
            P('  %-14s run %s -> spec %s | %s | %s' % (label.split(' ')[0], '%s %d:%d-%d' % (FULL[run[0][0]], run[0][1], run[0][2], run[-1][2]) if run[0][1] == run[-1][1] else '%s %d:%d-%d:%d' % (FULL[run[0][0]], run[0][1], run[0][2], run[-1][1], run[-1][2]),
                                                      '; '.join(sorted(set('%s %d' % (FULL[s[0]], s[1]) for s in spec), key=lambda x: x)), conform, stamped))
            if note: P('                 %s' % note)
            is_act = not (form in ('CITATION', 'OTHER', 'FOOTER') or label.startswith('D2') or label.startswith('D12') or label.startswith('G7'))
            if is_act:
                cell = ('STAMPED' if stamp else 'UNSTAMPED', 'CONFORMS' if conform == 'CONFORMS' else 'DEPARTS')
                c[cell] += 1; grand[cell] += 1; grand_rows.append((name.split(' ')[0], label, cell, content, order, stamp, form))
            if stamp and stamp in STAMP_REFERENT:
                stamp_dirs[direction(stamp, STAMP_REFERENT[stamp])] += 1
        P('  the two-by-two (the act steps; commands, speeches, receipts of the whole and the princes\' footer excluded): stamped+conforms %d, stamped+departs %d, unstamped+conforms %d, unstamped+departs %d'
          % (c[('STAMPED', 'CONFORMS')], c[('STAMPED', 'DEPARTS')], c[('UNSTAMPED', 'CONFORMS')], c[('UNSTAMPED', 'DEPARTS')]))
    P('')
    P('THE TWO-BY-TWO OVER THE FOUR PAIRS (act steps): stamped+conforms %d, stamped+departs %d, unstamped+conforms %d, unstamped+departs %d — act steps %d'
      % (grand[('STAMPED', 'CONFORMS')], grand[('STAMPED', 'DEPARTS')], grand[('UNSTAMPED', 'CONFORMS')], grand[('UNSTAMPED', 'DEPARTS')], sum(grand.values())))
    sd = [r for r in grand_rows if r[2] == ('STAMPED', 'DEPARTS')]
    P('the stamped departures, exactly: ' + '; '.join('%s %s (%s %s)' % (r[0], r[1].split(' ')[0], 'content ' + r[3] if r[3] != 'SAME' else '', 'order ' + r[4] if r[4] != 'SAME' else '') for r in sd))
    ud = [r for r in grand_rows if r[2] == ('UNSTAMPED', 'DEPARTS')]
    P('the unstamped departures, exactly: ' + '; '.join('%s %s (%s%s)' % (r[0], r[1].split(' ')[0], 'content ' + r[3] + ' ' if r[3] != 'SAME' else '', 'order ' + r[4] if r[4] != 'SAME' else '') for r in ud))
    uc = [r for r in grand_rows if r[2] == ('UNSTAMPED', 'CONFORMS')]
    P('the conforming steps without a stamp, exactly: ' + '; '.join('%s %s' % (r[0], r[1].split(' ')[0]) for r in uc))
    # the rites alone (Leviticus 8 and 9)
    rites = [r for r in grand_rows if r[0] in ('II', 'III')]
    rc = collections.Counter(r[2] for r in rites)
    P('THE SACRIFICIAL PAIRS ALONE (Leviticus 8 and 9): stamped+conforms %d, stamped+departs %d, unstamped+conforms %d, unstamped+departs %d'
      % (rc[('STAMPED', 'CONFORMS')], rc[('STAMPED', 'DEPARTS')], rc[('UNSTAMPED', 'CONFORMS')], rc[('UNSTAMPED', 'DEPARTS')]))
    import math
    def tail(Ntot, K, n, x):
        # the probability that drawing n unstamped steps at random from Ntot steps of which K depart leaves at least x departures among them
        return sum(math.comb(K, i) * math.comb(Ntot - K, n - i) for i in range(x, min(K, n) + 1)) / math.comb(Ntot, n)
    Ntot = sum(grand.values()); K = grand[('STAMPED', 'DEPARTS')] + grand[('UNSTAMPED', 'DEPARTS')]; n = grand[('UNSTAMPED', 'CONFORMS')] + grand[('UNSTAMPED', 'DEPARTS')]
    P('THE NULL (the same %d stamps placed at random over the %d act steps, %d of which depart): the chance that %d or more departures fall unstamped = %.4f; the expected number unstamped = %.1f'
      % (Ntot - n, Ntot, K, grand[('UNSTAMPED', 'DEPARTS')], tail(Ntot, K, n, grand[('UNSTAMPED', 'DEPARTS')]), n * K / Ntot))
    Nr = sum(rc.values()); Kr = rc[('STAMPED', 'DEPARTS')] + rc[('UNSTAMPED', 'DEPARTS')]; nr = rc[('UNSTAMPED', 'CONFORMS')] + rc[('UNSTAMPED', 'DEPARTS')]
    P('THE NULL FOR THE SACRIFICIAL PAIRS (%d stamps over %d steps, %d departing): the chance that %d or more departures fall unstamped = %.4f; expected %.1f'
      % (Nr - nr, Nr, Kr, rc[('UNSTAMPED', 'DEPARTS')], tail(Nr, Kr, nr, rc[('UNSTAMPED', 'DEPARTS')]), nr * Kr / Nr))
    # the making read order-free (the spec's chapter order not taken as an execution order): its seven MOVED steps become CONFORMS
    g2 = collections.Counter(grand)
    mk_moved = sum(1 for r in grand_rows if r[0] == 'I-a' and r[2] == ('UNSTAMPED', 'DEPARTS') and r[3] == 'SAME' and r[4] == 'MOVED')
    g2[('UNSTAMPED', 'DEPARTS')] -= mk_moved; g2[('UNSTAMPED', 'CONFORMS')] += mk_moved
    K2 = g2[('STAMPED', 'DEPARTS')] + g2[('UNSTAMPED', 'DEPARTS')]
    P('THE MAKING READ ORDER-FREE (its %d order moves counted as conforming): stamped+conforms %d, stamped+departs %d, unstamped+conforms %d, unstamped+departs %d; the null\'s chance = %.4f'
      % (mk_moved, g2[('STAMPED', 'CONFORMS')], g2[('STAMPED', 'DEPARTS')], g2[('UNSTAMPED', 'CONFORMS')], g2[('UNSTAMPED', 'DEPARTS')], tail(Ntot, K2, n, g2[('UNSTAMPED', 'DEPARTS')])))
    rite_dep = [r for r in grand_rows if r[0] in ('II', 'III') and r[2][1] == 'DEPARTS' and not r[1].startswith('D1 ')]
    P('THE DEPARTURES OF RITE (an act added, moved or changed inside the sacrificial sequence, the take-list\'s command excluded): %d — unstamped %d (%s)'
      % (len(rite_dep), sum(1 for r in rite_dep if r[2][0] == 'UNSTAMPED'), '; '.join('%s %s' % (r[0], r[1].split(' ')[0]) for r in rite_dep)))
    P('THE STAMPS\' REFERENTS (the %d stamps of the run chapters whose target verse is read by hand in STAMP_REFERENT): %s' % (sum(stamp_dirs.values()), ', '.join('%s %d' % (d, n) for d, n in stamp_dirs.most_common())))
    # the erection: stamp iff a use clause from chapters 25-30 — measured by token overlap
    P('')
    P('THE ERECTION, verse by verse: each executed verse\'s best spec verse in chapters 25-30 (token overlap), its best command verse in 40:1-15, and the stamp:')
    for k in E(40, 17, 33):
        j1, s1 = best_match(k, POOLS['I-c*']); j2, s2 = best_match(k, POOLS['I-c'])
        P('  %-14s spec %s %.2f | command %s %.2f | %s' % (short(k), short(s1), j1, short(s2), j2, 'STAMP' if k in STAMP_REFERENT else '-'))
    P('')
    # ---- C
    P('==== C. THE VERSE-GRAIN ALIGNMENT (every run verse -> its best spec verse by token overlap; the threshold the runners use is 0.30) ====')
    align_rows = {}
    for name, steps in PAIRS.items():
        key = name.split(' ')[0]
        if key == 'IV': continue
        pool = pool_for(name)
        rows = []
        for label, run, spec, *_ in steps:
            for k in run:
                j, s = best_match(k, pool)
                rows.append((k, s, j))
        align_rows[key] = rows
        n_ok = sum(1 for r in rows if r[2] >= 0.3)
        P('%s: run verses %d, matched at 0.30 or better %d (%d%%); below the threshold: %s' % (key, len(rows), n_ok, round(100 * n_ok / len(rows)), ', '.join(short(r[0]) for r in rows if r[2] < 0.3)))
    P('')
    # ---- D
    P('==== D. THE TWELVE PRINCES (Numbers 7) ====')
    cores = {d: block_core(ks) for d, ks in BLOCKS}
    ref_core = collections.Counter(cores[3])
    for d, ks in BLOCKS:
        c = collections.Counter(cores[d])
        extra = sorted((c - ref_core).elements()); missing = sorted((ref_core - c).elements())
        P('  day %2d  %s  tokens %d  against day 3: added %s; missing %s' % (d, '%s %d:%d-%d' % (FULL[ks[0][0]], ks[0][1], ks[0][2], ks[-1][2]), len(cores[d]), glossed(extra), glossed(missing)))
    same = sum(1 for d, ks in BLOCKS if collections.Counter(cores[d]) == ref_core)
    P('blocks identical to day 3 after the names and the ordinal are removed: %d of 12' % same)
    # the order against Numbers 2
    TRIBE = {'3063': 'Judah', '3485': 'Issachar', '2074': 'Zebulun', '7205': 'Reuben', '8095': 'Simeon', '1410': 'Gad', '669': 'Ephraim', '4519': 'Manasseh', '1144': 'Benjamin', '1835': 'Dan', '836': 'Asher', '5321': 'Naphtali'}
    order7 = []
    for d, ks in BLOCKS:
        for k in ks:
            for he, lm, m in V[k]:
                if base(lm) in TRIBE and TRIBE[base(lm)] not in order7: order7.append(TRIBE[base(lm)]); break
    order2 = []
    for k in N(2, 3, 31):
        for he, lm, m in V[k]:
            if base(lm) in TRIBE and TRIBE[base(lm)] not in order2: order2.append(TRIBE[base(lm)])
    P('the princes\' order (Numbers 7): %s' % ', '.join(order7))
    P('the camp\'s order (Numbers 2:3-31): %s' % ', '.join(order2))
    P('the two orders equal: %s' % (order7 == order2))
    P('the footer\'s totals (7:84-88) recomputed from one body times twelve: ' + '; '.join('%s %d = %d (%s)' % (n, FOOTER_TOTALS[n], FOOTER_CHECK[n], 'equal' if FOOTER_TOTALS[n] == FOOTER_CHECK[n] else 'DIFFER') for n in FOOTER_CHECK))
    for k, needed in FOOTER_TOKENS.items():
        have = [w in toks(k) for w in needed]
        P('  %s carries the number words %s: %s' % (short(k), needed, all(have)))
    P('')
    # ---- E
    P('==== E. THE REGISTER GATE\'S VIEW OF THE RECEIPTS (World/step9/REGISTER_INDEX.md as it stands from the last chain pass) ====')
    rrows, head = register_receipts()
    P('the index\'s head line: %s' % head)
    P('receipts the gate censused: %d — by its computed class: %s' % (len(rrows), ', '.join('%s %d' % (c, n) for c, n in collections.Counter(r[1] for r in rrows).most_common())))
    P('  CLOSE = a ledger entry closed at the verse (green); ACT = a write at the verse, nothing closed; EVENT = an event, nothing written; CHAPTER = a close elsewhere in the chapter; NONE = nothing at the verse')
    P('  the gate\'s receipts inside the four pairs\' run chapters: ' + ', '.join('%s %s' % (r[0], r[1]) for r in rrows if r[0].split(' ')[0] in ('Exod', 'Lev') and int(r[0].split(' ')[1].split(':')[0]) in ((39, 40) if r[0].startswith('Exod') else (8, 9))))
    P('')
    text = '\n'.join(out)
    print(text)
    write_tables(align_rows, rrows, head, cores, ref_core)


# ---------------------------------------------------------------- THE TABLES FILE ----------------------------------------------------------------
def write_tables(align_rows, rrows, head, cores, ref_core):
    T = []
    A = T.append
    A('# STAMP TABLES — sitting 2 of the designed-to-be-compiled study: every seat, every step, every alignment pair (2026-10-03)')
    A('')
    A('Written by `stamps_census.py` (read-only over `Data/tanakh.sqlite`; the English is the JPS 1917 under `Data/`). The formula: כַּאֲשֶׁר צִוָּה ("as [X] commanded") and כְּכֹל אֲשֶׁר צִוָּה ("according to all that [X] commanded"). Every hand reading here is data in the census script, row by row.')
    A('')
    A('## A. Every seat of the formula in the Torah (%d verses)' % len(SEATS))
    A('')
    A('| verse | form | class | commander | the act or clause | the verse (JPS 1917) |')
    A('|---|---|---|---|---|---|')
    for k in sorted(SEATS, key=lambda k: (TORAH.index(k[0]), k[1], k[2])):
        cmdr, actor, cls = FORMULA_READING[k]
        A('| %s | %s | %s | %s | %s | %s |' % (ref(k), '+'.join(f for f, i in SEATS[k]), cls, cmdr, actor, en(k).replace('|', '/')))
    A('')
    A('## B. The four pairs, step by step')
    A('')
    A('CONTENT: SAME / CHANGED / ADDED against the spec; ORDER: SAME / MOVED. A step CONFORMS when both are SAME. The stamp column names the verse and the form (LORD-MOSES "as the LORD commanded Moses"; LORD-HIM "as the LORD commanded him"; MOSES "as Moses commanded"; ALL "according to all that the LORD commanded"; FIRST "like the first"; PRESCRIBED "as prescribed"; CITATION the formula inside a speech).')
    for name, steps in PAIRS.items():
        A('')
        A('### %s' % name)
        A('')
        A('| step | run verses | spec verses | content | order | stamp | note |')
        A('|---|---|---|---|---|---|---|')
        for label, run, spec, content, order, stamp, form, note in steps:
            rv = '%s %d:%d-%d' % (FULL[run[0][0]], run[0][1], run[0][2], run[-1][2]) if run[0][1] == run[-1][1] else '%s %d:%d-%d:%d' % (FULL[run[0][0]], run[0][1], run[0][2], run[-1][1], run[-1][2])
            # compress spec verses into ranges
            spec_s = []
            for b, c in sorted(set((s[0], s[1]) for s in spec), key=lambda x: (TORAH.index(x[0]), x[1])):
                vs = sorted(s[2] for s in spec if s[0] == b and s[1] == c)
                rngs = []; a = z = vs[0]
                for v in vs[1:]:
                    if v == z + 1: z = v
                    else: rngs.append((a, z)); a = z = v
                rngs.append((a, z))
                spec_s.append('%s %d:%s' % (FULL[b], c, ', '.join('%d' % a if a == z else '%d-%d' % (a, z) for a, z in rngs)))
            A('| %s | %s | %s | %s | %s | %s | %s |' % (label, rv, '; '.join(spec_s), content, order, ('%s %s' % (ref(stamp), form)) if stamp else (form or 'none'), note))
        if name.startswith('I-c'):
            A('')
            A('Commanded in 40:9-15 and not executed in Exodus: ' + '; '.join('%s — run at %s' % x for x in ERECTION_UNRUN) + '.')
        if name.startswith('II'):
            A('')
            A('Spec clauses of Exodus 29 with no step in Leviticus 8: ' + '; '.join('%s (%s)' % x for x in INVESTITURE_UNRUN) + '.')
        # the run's verses in English
        A('')
        A('The run\'s verses in English (every verse of the steps above):')
        A('')
        seen = set()
        for label, run, *_ in steps:
            for k in run:
                if k in seen: continue
                seen.add(k)
                mark = ' **[STAMP]**' if k in STAMP_REFERENT or (k[0] == 'Lev' and k in (('Lev', 9, 15), ('Lev', 9, 16))) else ''
                A('- %s%s — %s' % (ref(k), mark, en(k)))
    A('')
    A('## C. The verse-grain alignment — every run verse and its best spec verse by token overlap')
    A('')
    A('The engine is the runners\' own: each token stripped of a leading "and" and of a one-letter prefix, the two verses compared as bags of tokens (shared over total). The runners\' threshold is 0.30; a lower score means the run verse has no close spec verse (an added process, a summary, a departure).')
    for key, rows in align_rows.items():
        A('')
        A('### %s' % key)
        A('')
        A('| run verse | best spec verse | overlap | at the threshold |')
        A('|---|---|---|---|')
        for k, s, j in rows:
            A('| %s | %s | %.2f | %s |' % (ref(k), ref(s), j, 'yes' if j >= 0.3 else 'NO'))
    A('')
    A('## D. The twelve princes — the twelve bodies against day 3, and the footer')
    A('')
    A('| day | verses | tokens (names and ordinal removed) | added against day 3 | missing against day 3 |')
    A('|---|---|---|---|---|')
    for d, ks in BLOCKS:
        c = collections.Counter(cores[d])
        A('| %d | %s %d:%d-%d | %d | %s | %s |' % (d, FULL[ks[0][0]], ks[0][1], ks[0][2], ks[-1][2], len(cores[d]), glossed(sorted((c - ref_core).elements())), glossed(sorted((ref_core - c).elements()))))
    A('')
    A('(Each token is given with its English in parentheses. Day 1 opens "and he that offered his offering on the first day was" (7:12) and names Nahshon "of the tribe of Judah" without the word "prince"; day 2 carries the doubled verb "he offered ... he offered his offering" (7:18-19); days 1 and 2 spell "he-goats" in the full spelling, the other ten in the short; days 11 and 12 differ only in the number words of their ordinals, which the morphology tags as cardinals.)')
    A('')
    A('The footer 7:84-88 in English:')
    for k in N(7, 84, 88):
        A('- %s — %s' % (ref(k), en(k)))
    A('')
    A('## E. The register gate\'s receipts (World/step9/REGISTER_INDEX.md, the last chain pass) — %s' % head)
    A('')
    A('| verse | the gate\'s class | declared or green |')
    A('|---|---|---|')
    for r in rrows:
        A('| %s | %s | %s |' % r)
    open(TABLES, 'w', encoding='utf-8').write('\n'.join(T) + '\n')
    print('wrote %s (%d bytes)' % (os.path.relpath(TABLES, _ROOT), os.path.getsize(TABLES)))


if __name__ == '__main__':
    main()

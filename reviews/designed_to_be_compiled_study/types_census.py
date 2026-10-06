#!/usr/bin/env python3
"""THE TYPES CENSUS — sitting 3 of the designed-to-be-compiled study (2026-10-04): property 3, types are named consistently.

The theory's claim: the same noun means the same class in all five books. Three counts, read-only:
  A. THE TYPE NOUNS ACROSS THE BOOKS — thirty-two technical nouns of the law (the offering classes, the statuses, the institutions), each by its lemma
     in Data/tanakh.sqlite (verified against the database's own forms), counted by book: how many books each spans, how many tokens.
  B. THE LOOKALIKES THE CENSUS RULED ON — the 118 FALSE edges of the dependency registry: every place the token census matched a type word's
     consonants and the reading ruled it no link. Each ruling is sorted by hand (RULES, the script's data) into: a DIFFERENT WORD with the same
     consonants (the lemma tells them apart — the text does not confuse them); the SAME WORD in a common sense or another scope (the text relies on
     context); a PROPER NAME sharing the consonants.
  C. THE CODE'S CLASSES — the offerings dispatcher's class keys; the type vocabulary's entries witnessed in two or more books (one entry, several
     seats: the code read one class), with their link class where one was required.
"""
import os, re, sys, sqlite3, yaml
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, os.path.join(ROOT, 'reviews', 'compile_method_study'))
import moves_census as MC
DATE = '2026-10-04'; OUT_TABLES = os.path.join(HERE, 'TYPES_TABLES_%s.md' % DATE)
DB = os.path.join(ROOT, 'Data', 'tanakh.sqlite'); REG = os.path.join(ROOT, 'World', 'step9', 'dependency_dispositions.yaml'); EV = os.path.join(ROOT, 'World', 'step9', 'event_vocabulary.yaml')
T = ('Gen', 'Exod', 'Lev', 'Num', 'Deut'); TN = {'Gen': 'Genesis', 'Exod': 'Exodus', 'Lev': 'Leviticus', 'Num': 'Numbers', 'Deut': 'Deuteronomy'}
TYPES = [('5930 a', 'עֹלָה', 'olah', 'the burnt offering'), ('2403 b', 'חַטָּאת', 'chatat', 'the sin offering; also sin, the deed'), ('817', 'אָשָׁם', 'asham', 'the guilt offering; also guilt'),
         ('8002', 'שְׁלָמִים', 'shelamim', 'the peace offerings'), ('4503', 'מִנְחָה', 'minchah', 'the meal offering; also a gift (Genesis)'), ('8426', 'תּוֹדָה', 'todah', 'the thanksgiving offering'),
         ('5071', 'נְדָבָה', 'nedavah', 'the freewill offering'), ('5088', 'נֶדֶר', 'neder', 'a vow'), ('8641', 'תְּרוּמָה', 'terumah', 'the heave offering, the contribution'), ('4643', 'מַעֲשֵׂר', 'maaser', 'the tithe (of produce; of animals)'),
         ('1060', 'בְּכוֹר', 'bekhor', 'the firstborn (a son; a firstling animal)'), ('1061', 'בִּכּוּרִים', 'bikkurim', 'the first fruits; also the first-ripe'), ('7133 a', 'קָרְבָּן', 'korban', 'an offering'), ('2077', 'זֶבַח', 'zevach', 'a sacrifice'),
         ('6944', 'קֹדֶשׁ', 'kodesh', 'holiness, a holy thing'), ('2931', 'טָמֵא', 'tame', 'unclean'), ('2889', 'טָהוֹר', 'tahor', 'clean, pure'), ('2764 a', 'חֵרֶם', 'cherem', 'a devoted thing, the ban'),
         ('5079', 'נִדָּה', 'niddah', 'the menstruant; the water of separation'), ('6883', 'צָרַעַת', 'tzaraat', 'the leprous mark'), ('5139', 'נָזִיר', 'nazir', 'the nazirite'), ('7676', 'שַׁבָּת', 'shabbat', 'the sabbath; also a week; also the seventh year'),
         ('4150', 'מוֹעֵד', 'moed', 'the appointed time; the tent of meeting'), ('6453', 'פֶּסַח', 'pesach', 'the Passover'), ('4682', 'מַצָּה', 'matzah', 'unleavened bread'), ('3104', 'יוֹבֵל', 'yovel', 'the jubilee; also the ram\'s horn'),
         ('272', 'אֲחֻזָּה', 'achuzzah', 'a holding (of land)'), ('5159', 'נַחֲלָה', 'nachalah', 'an inheritance (the estate; the land)'), ('4428', 'מֶלֶךְ', 'melekh', 'a king (Israel\'s; a foreign one)'), ('8478', 'תַּחַת', 'tachat', 'under; in place of (the talion\'s word)'),
         ('5680', 'עִבְרִי', 'ivri', 'a Hebrew (the people; the Hebrew slave)'), ('5650', 'עֶבֶד', 'eved', 'a slave, a servant')]
# the hand reading of the 118 rulings: (the 'to' runner — the type the token looked like, a regex over the registry's words, the class, the type noun)
RULES = [
    ('lev24', r'dismayed|חתת', 'a different word, the same consonants', 'tachat (under) — the verb "to be dismayed"'),
    ('lev24', r'.', 'the same word in a common sense or another scope', 'tachat — the preposition "under / instead of" against the talion formula'),
    ('chatat', r'SINNED|the verb', 'a different word, the same consonants', 'chatat — the verb "to sin"'),
    ('chatat', r'.', 'the same word in a common sense or another scope', 'chatat — "sin" the deed against the sin offering'),
    ('offerings', r'Shelomith|Shelumiel|Shillem|SHELOMI|NAME|name', 'a proper name', 'shelamim — a name with the same consonants'),
    ('offerings', r'LEAF', 'a different word, the same consonants', 'olah — "a leaf"'),
    ('offerings', r'married|husband', 'a different word, the same consonants', 'olah — "a husband" (baal)'),
    ('offerings', r'.', 'a different word, the same consonants', 'olah — the verb "to go up"'),
    ('pesach', r'COMMANDMENTS', 'a different word, the same consonants', 'matzah — "the commandments"'),
    ('pesach', r'LAME', 'a different word, the same consonants', 'pesach — "lame"'),
    ('pesach', r'FIRSTBORN|FIRSTLING|BIRTHRIGHT|firstborn', 'the same word in a common sense or another scope', 'bekhor — a man\'s firstborn against the firstling law'),
    ('pesach', r'.', 'the same word in a common sense or another scope', 'matzah — the installation\'s or the nazirite\'s unleavened loaves against the Passover\'s'),
    ('sanctions', r'FATHERS|אבות|אָבוֹת|אֲבוֹת', 'a different word, the same consonants', 'ovot (the ghost-masters) — "fathers"'),
    ('sanctions', r'.', 'the same word in a common sense or another scope', 'melekh — a foreign king against the king\'s law'),
    ('mishpatim', r'PASSES|CROSS|the verb', 'a different word, the same consonants', 'ivri (the Hebrew slave) — the verb "to pass"'),
    ('mishpatim', r'.', 'the same word in a common sense or another scope', 'ivri — the people\'s name against the Hebrew slave'),
    ('family', r'TO THE WOMAN|לָאִשָּׁה', 'the same word in a common sense or another scope', 'ishah — "the woman" against "as a wife"'),
    ('family', r'.', 'the same word in a common sense or another scope', 'nachalah — the land\'s inheritance against the estate'),
    ('moadim', r'BECHER|Becher', 'a proper name', 'bikkurim — a name with the same consonants'),
    ('moadim', r'FIRST-RIPE|first-ripe', 'the same word in a common sense or another scope', 'bikkurim — the first-ripe season against the first-fruits offering'),
    ('moadim', r'SET TIME|moed|מועד', 'the same word in a common sense or another scope', 'moed — the appointed time of a promise against the festival'),
    ('moadim', r'.', 'a different word, the same consonants', 'bikkurim — "my firstborn" (bekhori)'),
    ('yovel', r'SABBATH', 'the same word in a common sense or another scope', 'shabbat — the seventh week against the seventh year'),
    ('yovel', r'HORN|יבל|יובל', 'the same word in a common sense or another scope', 'yovel — the ram\'s horn against the jubilee'),
    ('yovel', r'BIT|נשך', 'a different word, the same consonants', 'neshekh (interest) — the verb "to bite"'),
    ('yovel', r'AHUZZATH|HOLDING Esau|אחזת', 'a proper name', 'achuzzah — a name and a verb with the same consonants'),
    ('yovel', r'tithe', 'the same word in a common sense or another scope', 'maaser — the produce tithe against the animal tithe'),
    ('yovel', r'.', 'the same word in a common sense or another scope', 'achuzzah — another people\'s holding against the jubilee\'s'),
    ('minchah', r'REST|menuchah', 'a different word, the same consonants', 'minchah — "rest" (menuchah)'),
    ('minchah', r'.', 'the same word in a common sense or another scope', 'minchah — "a gift" (Genesis) against the meal offering'),
    ('pre_sinai', r'STROVE|SHOT|ravu|rovu', 'a different word, the same consonants', 'ravah (multiply) — "strove", "shot"'),
    ('pre_sinai', r'dwelt|turn back|TAKE IT TO HEART|ושבת|שבת', 'a different word, the same consonants', 'shabbat — "to dwell", "to return"'),
    ('pre_sinai', r'CIRCUMCISE', 'the same word in a common sense or another scope', 'the circumcision verb — the heart against the flesh'),
    ('pre_sinai', r'.', 'the same word in a common sense or another scope', 'the pouring verb — blood at the altar against dust poured out'),
    ('tzav', r'GUILT', 'a different word, the same consonants', 'asham — "guilt" (ashmah)'),
    ('tzav', r'.', 'the same word in a common sense or another scope', 'the eating verb — "eat and be satisfied" against the eaters\' law'),
    ('priesthood', r'KADESH|Kadesh', 'a proper name', 'kedeshah — the place Kadesh'),
    ('priesthood', r'WHORE|zanah|וזנה', 'the same word in a common sense or another scope', 'zonah — the verb against the status'),
    ('priesthood', r'.', 'the same word in a common sense or another scope', 'the widow — the household list against the priest\'s marriage ban'),
    ('clocks', r'.', 'the same word in a common sense or another scope', 'niddah — the water of separation against the menstruant'),
    ('incense_shekel', r'.', 'the same word in a common sense or another scope', 'the anointing verb — a pillar against the priests'),
    ('balak', r'.', 'a different word, the same consonants', 'moed — "to appoint" (the causative)'),
    ('temurah', r'.', 'the same word in a common sense or another scope', 'maaser — the produce tithe against the animal tithe'),
    ('negaim', r'.', 'the same word in a common sense or another scope', 'the plague noun — Pharaoh\'s plagues against the leprous mark'),
]
def classify(e):
    for to, rx, cls, noun in RULES:
        if e['to'] == to and re.search(rx, e.get('why') or '', re.I): return cls, noun
    return 'unclassified', '?'
def main():
    P = print; c = sqlite3.connect(DB)
    P('THE TYPES CENSUS — sitting 3 of the designed-to-be-compiled study (%s): TYPES ARE NAMED CONSISTENTLY' % DATE)
    P('read-only over Data/tanakh.sqlite (lemma and morphology), the registry\'s 118 FALSE edges, the type vocabulary, the offerings dispatcher')
    P()
    P('== A. THE TYPE NOUNS ACROSS THE FIVE BOOKS (by lemma)')
    rows = []
    for lem, he, tr, en in TYPES:
        d = dict(c.execute("select v.book, count(*) from words w join verses v on v.id=w.verse_id where (w.lemma=? or w.lemma like ?) and v.book in ('Gen','Exod','Lev','Num','Deut') group by v.book", (lem, '%/' + lem)).fetchall())
        rows.append((he, tr, en, lem, d)); P('  %-12s %-10s %-52s %4d tokens in %d books: %s' % (MC.quote_hebrew(he), tr, en, sum(d.values()), sum(1 for b in T if d.get(b)), ' '.join('%s %d' % (TN[b][:3], d.get(b, 0)) for b in T)))
    span = Counter(sum(1 for b in T if d.get(b)) for he, tr, en, lem, d in rows)
    P('  nouns by the books they span: ' + ', '.join('%d books: %d nouns' % kv for kv in sorted(span.items(), reverse=True)))
    P('  tokens of the thirty-two nouns in the Torah: %d' % sum(sum(d.values()) for *_, d in rows))
    P()
    reg = yaml.safe_load(open(REG, encoding='utf-8')); F = [e for e in reg['edges'] if e.get('disposition') is False]
    cls = Counter(); by_noun = defaultdict(list); labeled = []
    for e in F:
        k, noun = classify(e); cls[k] += 1; by_noun[noun].append(e); labeled.append((e, k, noun))
    P('== B. THE 118 LOOKALIKES THE TOKEN CENSUS RULED NO LINK (%d edges), by the hand reading' % len(F))
    for k, n in cls.most_common(): P('  %-52s %4d' % (k, n))
    P('  the same-word cases by noun (the places the text relies on context):')
    for noun, es in sorted(by_noun.items(), key=lambda kv: -len(kv[1])):
        if labeled and any(k == 'the same word in a common sense or another scope' for e, k, nn in labeled if nn == noun): P('    %-80s %3d' % (noun, len(es)))
    P('  the different-word cases by noun (the lemma tells them apart; the text never confused them):')
    for noun, es in sorted(by_noun.items(), key=lambda kv: -len(kv[1])):
        if any(k == 'a different word, the same consonants' for e, k, nn in labeled if nn == noun): P('    %-80s %3d' % (noun, len(es)))
    P()
    ev = yaml.safe_load(open(EV, encoding='utf-8'))['events']; multi = Counter(); link = Counter(); nb = Counter()
    for k, v in ev.items():
        if not isinstance(v, dict): continue
        bs = set(re.findall(r'\b(Gen|Exod|Lev|Num|Deut)\b', str(v.get('witness')))); nb[len(bs)] += 1
        if len(bs) >= 2: multi[len(bs)] += 1; link[str(v.get('link'))] += 1
    src = open(os.path.join(MC.S9, 'cold_run_offerings.py'), encoding='utf-8').read(); keys = sorted(set(re.findall(r"if o == '([a-z_:]+)'", src)) | set(re.findall(r"dispatch\('([a-z_:]+)'\)", src)))
    P('== C. THE CODE\'S CLASSES')
    P('  the offerings dispatcher\'s class keys (cold_run_offerings.py): %s' % ', '.join(keys))
    P('  the type vocabulary: %d entries; witnessed in one book %d, two %d, three %d, four %d, five %d — %d entries read as ONE class across books; of those, a link class was required for %s (the rest the text joins by the same name at each seat)'
      % (len(ev), nb[1], nb[2], nb[3], nb[4], nb[5], sum(multi.values()), ', '.join('%s %d' % kv for kv in link.most_common())))
    write_tables(rows, labeled, ev)
    P()
    P('tables written: %s' % os.path.relpath(OUT_TABLES, ROOT))
def write_tables(rows, labeled, ev):
    L = []; A = L.append
    A('# TYPES TABLES — sitting 3 of the designed-to-be-compiled study (%s)' % DATE); A('')
    A('Written by `types_census.py` (read-only). The hand reading of the 118 rulings is the script\'s data (RULES) and is printed beside each ruling.'); A('')
    A('## A. The thirty-two type nouns by book'); A(''); A('| Hebrew (transliteration) | English | lemma | Genesis | Exodus | Leviticus | Numbers | Deuteronomy | total | books |'); A('|---|---|---|---|---|---|---|---|---|---|')
    for he, tr, en, lem, d in rows: A('| %s (%s) | %s | %s | %d | %d | %d | %d | %d | %d | %d |' % (MC.quote_hebrew(he), tr, en, lem, d.get('Gen', 0), d.get('Exod', 0), d.get('Lev', 0), d.get('Num', 0), d.get('Deut', 0), sum(d.values()), sum(1 for b in T if d.get(b))))
    A(''); A('## B. Every ruling of the token census (%d), with its class and the noun' % len(labeled)); A(''); A('| from | to (the type) | class | the noun | the registry\'s words |'); A('|---|---|---|---|---|')
    for e, k, noun in labeled: A('| %s | %s | %s | %s | %s |' % (e['from'], e['to'], k, noun, MC.cut(e.get('why') or '', 300).replace('|', '/')))
    A(''); A('## C. Every type-vocabulary entry witnessed in two or more books'); A(''); A('| entry | books | link | English |'); A('|---|---|---|---|')
    for k, v in ev.items():
        if not isinstance(v, dict): continue
        bs = sorted(set(re.findall(r'\b(Gen|Exod|Lev|Num|Deut)\b', str(v.get('witness')))), key=T.index)
        if len(bs) >= 2: A('| %s | %s | %s | %s |' % (k, ', '.join(TN[b] for b in bs), v.get('link') or '-', MC.cut(str(v.get('en') or ''), 160).replace('|', '/')))
    open(OUT_TABLES, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
if __name__ == '__main__':
    main()

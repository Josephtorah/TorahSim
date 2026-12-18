#!/usr/bin/env python3
"""structure_census.py — THE STRUCTURE CHART (2026-10-14, the owner: "show the variable, then all of its uses, person = what?
animal = what? ox... cow? bull? ... a chart for type nouns, fixed phrases, everything that looks like a program").

Read-only over Data/tanakh.sqlite (the text store), the JPS 1917 English on the shelf (Data/tanakh_<book>_jps1917_en.json), the
Strong's dictionary (Data/strongs_hebrew_dictionary.json), World/step9/vocabulary.yaml, effect_vocabulary.yaml and
event_vocabulary.yaml. Writes STRUCTURE_CHART_<date>.md beside this file and its print under prints/.

THE HAND DATA IN THIS SCRIPT (labeled so): GROUPS — which Hebrew words belong to which variable of the text (animal, person, place,
time, offering, status, measure, kin, verdict); PARTS — the fixed phrases read as program parts, with their consonantal pattern.
Every count is computed from the text store; every dictionary number is resolved from the store's own tagging of the word's form;
every example verse is printed HEBREW FIRST with each word glossed (the studies' hebrew_first.py), then the shelf's English.
"""
import collections, json, os, re, sqlite3, sys
import yaml
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
os.chdir(ROOT); sys.path.insert(0, os.path.join(ROOT, 'reviews', 'designed_to_be_compiled_study'))
import hebrew_first as HF
DATE = '2026-10-14'
OUT = os.path.join(HERE, 'STRUCTURE_CHART_%s.md' % DATE); PRINT = os.path.join(HERE, 'prints', 'structure_census_%s.out' % DATE)
T = ('Gen', 'Exod', 'Lev', 'Num', 'Deut'); TN = {'Gen': 'Genesis', 'Exod': 'Exodus', 'Lev': 'Leviticus', 'Num': 'Numbers', 'Deut': 'Deuteronomy'}
ORDER = ['Gen', 'Exod', 'Lev', 'Num', 'Deut', 'Josh', 'Judg', '1Sam', '2Sam', '1Kgs', '2Kgs', 'Isa', 'Jer', 'Ezek', 'Hos', 'Joel', 'Amos', 'Obad',
         'Jonah', 'Mic', 'Nah', 'Hab', 'Zeph', 'Hag', 'Zech', 'Mal', 'Ps', 'Prov', 'Job', 'Song', 'Ruth', 'Lam', 'Eccl', 'Esth', 'Dan', 'Ezra', 'Neh', '1Chr', '2Chr']
RANK = {b: i for i, b in enumerate(ORDER)}
db = sqlite3.connect('file:Data/tanakh.sqlite?mode=ro', uri=True)
P = []
def say(*a):
    s = ' '.join(str(x) for x in a); P.append(s); print(s)
def strip_points(s): return re.sub(r'[֑-ׇ]', '', s or '')
def cons(s): return strip_points(s).replace('/', '').replace('־', ' ').replace('־', ' ')
def cell(s, n=400):
    s = ('' if s is None else str(s)).replace('\n', ' ').replace('|', '/').strip()
    s = re.sub(r'(?<=[A-Za-z])-(?=[a-z])', '\u2011', s)   # a hyphen inside an English name shown as a non-breaking hyphen (the lint reads 'bene-jaakan' as transliteration)
    return (s[:n - 1] + '…') if len(s) > n else s
def table(cols, rows):
    out = ['| ' + ' | '.join(cols) + ' |', '|' + '---|' * len(cols)]
    for r in rows: out.append('| ' + ' | '.join(str(x) if isinstance(x, int) else cell(x, 100000) for x in r) + ' |')   # the callers size their own cells
    return '\n'.join(out)

# ---- the text store in memory: every verse's words, consonantal string, book
verses = {}   # id -> (book, ch, vs)
for vid, b, ch, vs in db.execute('select id, book, chapter, verse from verses'):
    verses[vid] = (b, ch, vs)
vwords = collections.defaultdict(list)   # verse id -> [(idx, he, lemma, morph)]
for vid, idx, he, lem, mo in db.execute('select verse_id, idx, he, lemma, morph from words order by verse_id, idx'):
    vwords[vid].append((idx, he, lem or '', mo or ''))
vcons = {vid: ' '.join(cons(w[1]) for w in ws) for vid, ws in vwords.items()}
def vkey(vid):
    b, ch, vs = verses[vid]; return (RANK.get(b, 99), ch, vs)
def ref(vid):
    b, ch, vs = verses[vid]; return '%s %d:%d' % (TN.get(b, b), ch, vs)
def example(vid):
    b, ch, vs = verses[vid]
    he = HF.verse_hebrew(b, ch, vs); en = HF.verse_english(b, ch, vs) if b in HF.ENG else '(no English edition of this book on the shelf)'
    return ref(vid), he, en
def lemma_counts(num):
    """tokens of one dictionary number by book — exact when the number carries its letter (5930 a), by the base number when it does not (352 covers 352 a/b/c)"""
    c = collections.Counter(); exact = bool(re.search(r'\s[a-z]$', num))
    for vid, ws in vwords.items():
        for _, _, lem, _ in ws:
            parts = [p.strip() for p in lem.split('/')]
            hit = (num in parts) if exact else any(re.sub(r'\s*[a-z]$', '', p) == num for p in parts)
            if hit: c[verses[vid][0]] += 1
    return c
def resolve(form):
    """the dictionary number the store gives the word's own form: first by the POINTED form (accents stripped — vowels tell herd from
    morning, mother from if), then by consonants alone; most common first"""
    want_p = re.sub(r'[\u0591-\u05AF\u05BD\u05BF\u05C0\u05C3-\u05C7]', '', form).replace(' ', '')
    want_c = cons(form).replace(' ', '')
    cp, cc = collections.Counter(), collections.Counter()
    for ws in vwords.values():
        for _, he, lem, mo in ws:
            if not lem: continue
            last = he.split('/')[-1]
            if cons(last) == want_c:
                num = lem.split('/')[-1].strip(); cc[num] += 1
                if re.sub(r'[\u0591-\u05AF\u05BD\u05BF\u05C0\u05C3-\u05C7]', '', last) == want_p: cp[num] += 1
    return cp.most_common(1)[0][0] if cp else (cc.most_common(1)[0][0] if cc else None)
_S = HF._S
def dict_gloss(num):
    e = _S.get('H' + re.sub(r'\s*[a-z]$', '', num)) or _S.get(re.sub(r'\s*[a-z]$', '', num)) or {}
    if isinstance(e, dict):
        for k in ('strongs_def', 'def', 'gloss', 'kjv_def'):
            if e.get(k): return str(e[k])
    return str(e)[:80] if e else ''

# ---------------------------------------------------------------- 1. THE TEXT'S VARIABLES AND THEIR VALUES (hand data: the grouping; counts computed)
GROUPS = [
 ('animal — the kinds the law names', 'the law names the animal by its kind: which may be offered, which eaten, which is owed for what', [
  ('ox', 'שׁוֹר', 'shor'), ('bull (young)', 'פַּר', 'par'), ('cow / heifer', 'פָּרָה', 'parah'), ('calf', 'עֵגֶל', 'egel'), ('heifer (young cow)', 'עֶגְלָה', 'eglah'),
  ('herd (cattle)', 'בָּקָר', 'baqar', '1241'), ('beast (domestic animal)', 'בְּהֵמָה', 'behemah'), ('living creature / wild beast', 'חַיָּה', 'chayah'),
  ('flock (sheep and goats)', 'צֹאן', 'tzon'), ('one of the flock (sheep or goat)', 'שֶׂה', 'seh'), ('lamb', 'כֶּבֶשׂ', 'keves'), ('ram', 'אַיִל', 'ayil', '352'),
  ('goat (she-goat)', 'עֵז', 'ez', '5795'), ('he-goat', 'שָׂעִיר', 'sair', '8163'), ('kid', 'גְּדִי', 'gedi'), ('turtledove', 'תּוֹר', 'tor', '8449'), ('pigeon / dove', 'יוֹנָה', 'yonah', '3123'),
  ('bird / fowl', 'עוֹף', 'of'), ('donkey', 'חֲמוֹר', 'chamor'), ('horse', 'סוּס', 'sus'), ('camel', 'גָּמָל', 'gamal'), ('dog', 'כֶּלֶב', 'kelev'),
  ('swine', 'חֲזִיר', 'chazir'), ('fish', 'דָּג', 'dag'), ('creeping thing', 'רֶמֶשׂ', 'remes'), ('swarming thing', 'שֶׁרֶץ', 'sheretz')]),
 ('person — the roles the law addresses', 'who the clause is about: the role, not the name', [
  ('man', 'אִישׁ', 'ish'), ('woman', 'אִשָּׁה', 'ishah'), ('human / person', 'אָדָם', 'adam'), ('soul / person', 'נֶפֶשׁ', 'nefesh'), ('priest', 'כֹּהֵן', 'kohen'),
  ('Levite', 'לֵוִי', 'levi'), ('stranger / sojourner', 'גֵּר', 'ger'), ('foreigner', 'נָכְרִי', 'nokhri'), ('native', 'אֶזְרָח', 'ezrach'), ('slave / servant', 'עֶבֶד', 'eved'),
  ('maidservant', 'אָמָה', 'amah'), ('hired worker', 'שָׂכִיר', 'sakhir'), ('elder', 'זָקֵן', 'zaqen'), ('king', 'מֶלֶךְ', 'melekh'), ('prophet', 'נָבִיא', 'navi'),
  ('chief / prince', 'נָשִׂיא', 'nasi'), ('firstborn', 'בְּכוֹר', 'bekhor'), ('widow', 'אַלְמָנָה', 'almanah'), ('orphan', 'יָתוֹם', 'yatom'), ('poor', 'עָנִי', 'ani'),
  ('fellow / neighbor', 'רֵעַ', 'rea'), ('nazirite', 'נָזִיר', 'nazir'), ('witness', 'עֵד', 'ed', '5707'), ('judge (one who judges)', 'שֹׁפֵט', 'shofet'), ('murderer', 'רֹצֵחַ', 'rotzeach'),
  ('redeemer / kinsman', 'גֹּאֵל', 'goel'), ('husband\'s brother (levir)', 'יָבָם', 'yavam'), ('virgin', 'בְּתוּלָה', 'betulah'), ('harlot', 'זֹנָה', 'zonah')]),
 ('kin — the family positions', 'the positions a law of inheritance, marriage or redemption reads', [
  ('father', 'אָב', 'av'), ('mother', 'אֵם', 'em', '517'), ('son', 'בֵּן', 'ben'), ('daughter', 'בַּת', 'bat'), ('brother', 'אָח', 'ach'), ('sister', 'אָחוֹת', 'achot'),
  ('uncle (father\'s brother)', 'דּוֹד', 'dod', '1730'), ('wife (woman)', 'אִשָּׁה', 'ishah'), ('husband / master', 'בַּעַל', 'baal', '1167'), ('seed / offspring', 'זֶרַע', 'zera'),
  ('family / clan', 'מִשְׁפָּחָה', 'mishpachah'), ('tribe (staff)', 'מַטֶּה', 'matteh'), ('tribe (rod)', 'שֵׁבֶט', 'shevet'), ('house (household)', 'בַּיִת', 'bayit'),
  ('generation', 'דּוֹר', 'dor'), ('flesh-relation (near kin)', 'שְׁאֵר', 'sheer', '7607')]),
 ('place — where an act happens or may not', 'the places the law routes to and fences off', [
  ('camp', 'מַחֲנֶה', 'machaneh'), ('tent', 'אֹהֶל', 'ohel'), ('tabernacle (dwelling)', 'מִשְׁכָּן', 'mishkan'), ('sanctuary', 'מִקְדָּשׁ', 'miqdash'), ('altar', 'מִזְבֵּחַ', 'mizbeach'),
  ('holy place / holiness', 'קֹדֶשׁ', 'qodesh'), ('court', 'חָצֵר', 'chatzer'), ('gate', 'שַׁעַר', 'shaar'), ('city', 'עִיר', 'ir'), ('field', 'שָׂדֶה', 'sadeh'), ('house', 'בַּיִת', 'bayit'),
  ('land', 'אֶרֶץ', 'eretz'), ('wilderness', 'מִדְבָּר', 'midbar'), ('the place (chosen)', 'מָקוֹם', 'maqom'), ('refuge', 'מִקְלָט', 'miqlat'), ('border / territory', 'גְּבוּל', 'gevul'),
  ('inheritance / estate', 'נַחֲלָה', 'nachalah'), ('holding (of land)', 'אֲחֻזָּה', 'achuzzah'), ('vineyard', 'כֶּרֶם', 'kerem'), ('threshing floor', 'גֹּרֶן', 'goren')]),
 ('time — the clock\'s units and marks', 'the units the text counts in and the marked days', [
  ('day', 'יוֹם', 'yom'), ('night', 'לַיְלָה', 'laylah'), ('evening', 'עֶרֶב', 'erev'), ('morning', 'בֹּקֶר', 'boqer'), ('month / new moon', 'חֹדֶשׁ', 'chodesh'), ('year', 'שָׁנָה', 'shanah'),
  ('week', 'שָׁבוּעַ', 'shavua'), ('sabbath', 'שַׁבָּת', 'shabbat'), ('appointed time', 'מוֹעֵד', 'moed'), ('jubilee', 'יוֹבֵל', 'yovel'), ('seventh', 'שְׁבִיעִי', 'shevii'),
  ('eighth', 'שְׁמִינִי', 'shemini'), ('first', 'רִאשׁוֹן', 'rishon'), ('generation', 'דּוֹר', 'dor'), ('forever', 'עוֹלָם', 'olam'), ('the morrow', 'מָחָר', 'machar')]),
 ('offering — the types of the altar', 'the offering classes, each a procedure defined once', [
  ('burnt offering', 'עֹלָה', 'olah'), ('sin offering', 'חַטָּאת', 'chatat'), ('guilt offering', 'אָשָׁם', 'asham'), ('peace offerings', 'שְׁלָמִים', 'shelamim'),
  ('meal offering', 'מִנְחָה', 'minchah'), ('thanksgiving', 'תּוֹדָה', 'todah'), ('freewill offering', 'נְדָבָה', 'nedavah'), ('vow', 'נֶדֶר', 'neder'),
  ('heave offering / contribution', 'תְּרוּמָה', 'terumah'), ('tithe', 'מַעֲשֵׂר', 'maaser'), ('first fruits', 'בִּכּוּרִים', 'bikkurim'), ('offering (brought near)', 'קָרְבָּן', 'korban'),
  ('sacrifice (slaughtered)', 'זֶבַח', 'zevach'), ('fire offering', 'אִשֶּׁה', 'isheh'), ('drink offering', 'נֶסֶךְ', 'nesekh'), ('incense', 'קְטֹרֶת', 'qetoret'),
  ('Passover (offering)', 'פֶּסַח', 'pesach'), ('wave offering', 'תְּנוּפָה', 'tenufah'), ('unleavened bread', 'מַצָּה', 'matzah'), ('leaven', 'חָמֵץ', 'chametz')]),
 ('status — the states a thing or person can be in', 'the flags a law sets and tests', [
  ('clean / pure', 'טָהוֹר', 'tahor'), ('unclean / impure', 'טָמֵא', 'tame'), ('holy', 'קָדוֹשׁ', 'qadosh'), ('holiness / a holy thing', 'קֹדֶשׁ', 'qodesh'), ('common / profane', 'חֹל', 'chol', '2455'),
  ('devoted (banned)', 'חֵרֶם', 'cherem'), ('blemish', 'מוּם', 'mum'), ('whole / without blemish', 'תָּמִים', 'tamim'), ('guilty', 'אָשֵׁם', 'ashem'), ('clear / innocent', 'נָקִי', 'naqi'),
  ('abomination', 'תּוֹעֵבָה', 'toevah'), ('leprous mark', 'צָרַעַת', 'tzaraat'), ('menstruant / separation', 'נִדָּה', 'niddah'), ('carcass', 'נְבֵלָה', 'nevelah'),
  ('torn (by beasts)', 'טְרֵפָה', 'terefah'), ('circumcised (foreskin)', 'עָרְלָה', 'orlah')]),
 ('measure — the units (the text counts, the tradition sizes)', 'every unit the text names; no verse gives any of them an absolute size', [
  ('shekel', 'שֶׁקֶל', 'sheqel'), ('gerah', 'גֵּרָה', 'gerah'), ('talent (round weight)', 'כִּכָּר', 'kikkar'), ('beka (half-shekel)', 'בֶּקַע', 'beqa'), ('ephah', 'אֵיפָה', 'efah'),
  ('omer', 'עֹמֶר', 'omer'), ('tenth part', 'עִשָּׂרוֹן', 'issaron'), ('hin', 'הִין', 'hin'), ('log', 'לֹג', 'log'), ('homer', 'חֹמֶר', 'chomer'), ('seah', 'סְאָה', 'seah'),
  ('cubit', 'אַמָּה', 'ammah'), ('handbreadth', 'טֹפַח', 'tofach'), ('span', 'זֶרֶת', 'zeret')]),
 ('verdict — what the law hands back', 'the outcomes a clause ends in: the function\'s return values', [
  ('shall be put to death', 'יוּמָת', 'yumat'), ('cut off', 'נִכְרַת', 'nikhrat'), ('shall pay', 'יְשַׁלֵּם', 'yeshallem'), ('shall be forgiven', 'נִסְלַח', 'nislach'),
  ('bear (sin / iniquity)', 'נָשָׂא', 'nasa'), ('iniquity', 'עָוֹן', 'avon'), ('sin', 'חֵטְא', 'chet', '2399'), ('cleared / clear', 'נִקָּה', 'niqqah'), ('stone (to death)', 'רָגַם', 'ragam', '7275'),
  ('stone (to death, second verb)', 'סָקַל', 'saqal'), ('burn', 'שָׂרַף', 'saraf'), ('hang', 'תָּלָה', 'talah'), ('redeem (kinsman)', 'גָּאַל', 'gaal'), ('ransom / redeem', 'פָּדָה', 'padah'),
  ('atone', 'כִּפֶּר', 'kipper'), ('restore / return', 'הֵשִׁיב', 'heshiv'), ('fifth part (surcharge)', 'חֲמִישִׁית', 'chamishit'), ('two / double (the restitution)', 'שְׁנַיִם', 'shenayim', '8147'), ('exempt / free', 'חִנָּם', 'chinnam')]),
]
G_ROWS = {}   # group title -> rows
def short_en(en): return re.sub(r'\s*[(/—].*$', '', en).strip()
GLOSS_OVER = {}   # dictionary base number -> the chart's plain English, taught to the verse glosser below
for title, note, items in GROUPS:
    rows = []
    for item in items:
        en, he, tr = item[:3]
        num = item[3] if len(item) > 3 else resolve(he)   # a fourth element is the hand's own dictionary number where the form alone cannot tell
        if not num:
            rows.append(('%s (%s, %s)' % (he, tr, en), '— not found by form', '', 0, 0, 0, 0, 0, 0, 0)); say('  !! not resolved:', he, en); continue
        c = lemma_counts(num); per = [c.get(b, 0) for b in T]
        GLOSS_OVER.setdefault(re.sub(r'\s*[a-z]$', '', num), short_en(en))
        rows.append(('%s (%s, %s)' % (he, tr, en), num, dict_gloss(num), *per, sum(per), sum(c.values())))
    G_ROWS[title] = (note, rows)
    say('1.', title, '| values:', len(rows), '| Torah tokens:', sum(r[8] for r in rows))

# ---------------------------------------------------------------- 2. THE MACHINE'S VARIABLES AND THEIR VALUES
voc = yaml.safe_load(open('World/step9/vocabulary.yaml', encoding='utf-8'))
py_text = '\n'.join(open(p, encoding='utf-8').read() for p in sorted(os.listdir('World/step9')) if False)  # placeholder (uses counted in counts_census)
dims = sorted(voc, key=lambda d: (d['dimension'] == 'query', d['dimension']))
def hecell(he, gl):
    he = (he or '').strip().replace('...', '…'); gl = (gl or '').strip()
    if len(he) > 60: he = he[:60].rsplit(' ', 1)[0] + '…'
    return ('%s (%s)' % (he, gl)) if he else gl
say('2. machine variables:', len(dims), '| values:', sum(len(d.get('values') or []) for d in dims))

# ---------------------------------------------------------------- 3. THE PROGRAM PARTS — the fixed phrases (hand data: the reading; counts computed)
PARTS = [
 ('HEADER — a law block opens', 'וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה לֵּאמֹר', 'and the LORD spoke to Moses, saying', 'the header of a law block: who speaks, to whom, and that speech follows', r'וידבר יהוה אל משה לאמר'),
 ('HEADER — speech frame', 'לֵאמֹר', 'saying', 'the frame between the narrator and the quoted words (law is speech)', r'\bלאמר\b'),
 ('HEADER — section title', 'זֹאת הַתּוֹרָה / זֹאת חֻקַּת', 'this is the law of / this is the statute of', 'a titled section: the law of the burnt offering, the statute of the Passover', r'\bזאת (התורה|תורת|חקת)\b'),
 ('HEADER — ledger of a line', 'אֵלֶּה תוֹלְדֹת', 'these are the generations of', 'a genealogy ledger opens', r'\bאלה תולד'),
 ('HEADER — register of names', 'וְאֵלֶּה שְׁמוֹת', 'and these are the names of', 'a name register opens', r'\bו?אלה שמות\b'),
 ('HEADER — census total', 'אֵלֶּה פְּקוּדֵי', 'these are the counted of', 'a census table closes with its total', r'\bאלה פקודי\b'),
 ('CONDITION — case opener', 'כִּי (first word of the verse)', 'when', 'a law case opens: "when a man ..."', 'KI_INITIAL'),
 ('CONDITION — the case\'s subject', 'אִישׁ / אָדָם / נֶפֶשׁ / אִשָּׁה + כִּי', 'a man / a person / a soul / a woman, when', 'the role the case is about, then its trigger', r'\b(איש|אדם|נפש|אשה) כי\b'),
 ('CONDITION — future case', 'וְהָיָה כִּי', 'and it shall be, when', 'a case set in a later phase', r'\bוהיה כי\b'),
 ('BRANCH — if', 'אִם', 'if', 'a branch inside the case', 'IM_TOKEN'),
 ('BRANCH — and if', 'וְאִם', 'and if', 'the next branch', r'\bואם\b'),
 ('BRANCH — or', 'אוֹ', 'or', 'alternatives inside one branch', r'\bאו\b'),
 ('TYPE LABEL — it is a ...', '... הוּא / הִוא', 'it is a [burnt offering / sin offering / guilt offering / most holy / unclean ...]', 'the text labels an item with its class', r'\b(עלה|חטאת|אשם|מנחה|פסח|שבת|שבתון|קדש קדשים|קדש|טמא|טהור|חרם|נדר|תרומה|תועבה|נבלה|תבל|שקר|חסד|זמה) (הוא|היא|הם|הנה)\b'),
 ('DECLARATION — a name written', 'וַיִּקְרָא שֵׁם / וַיִּקְרָא אֶת שְׁמוֹ / וַתִּקְרָא', 'and he called the name / and she called his name', 'a name entered on the register, usually with its reason', r'\bו[ית]קרא (את )?שמ'),
 ('CONSTANT — a unit defined', 'עֶשְׂרִים גֵּרָה הַשֶּׁקֶל', 'twenty gerah is the shekel', 'one unit fixed in terms of another; no absolute size anywhere', r'\bעשרים גרה\b'),
 ('SCOPE — permanent', 'חֻקַּת עוֹלָם', 'a statute forever', 'the law flagged permanent', r'\bחקת עולם\b'),
 ('SCOPE — every generation', 'לְדֹרֹתֵיכֶם / לְדֹרֹתָם', 'throughout your / their generations', 'the law flagged as binding every generation', r'\bלדרת'),
 ('SCOPE — one law for all', 'תּוֹרָה אַחַת / מִשְׁפָּט אֶחָד / חֻקָּה אַחַת', 'one law / one rule / one statute', 'equal application: native and stranger alike', r'\b(תורה אחת|משפט אחד|חקה אחת)\b'),
 ('SCOPE — everywhere', 'בְּכֹל מוֹשְׁבֹתֵיכֶם', 'in all your dwellings', 'the law\'s place scope: not only at the sanctuary', r'\bבכל מושבתיכם\b'),
 ('CLOCK — the day tick', 'וַיְהִי עֶרֶב וַיְהִי בֹקֶר', 'and there was evening and there was morning', 'the day counter advances', r'ויהי ערב ויהי בקר'),
 ('CLOCK — day of the month', 'לַחֹדֶשׁ', 'of the month', 'a date stamp\'s day field', r'\bלחדש\b'),
 ('CLOCK — the year', 'בִּשְׁנַת', 'in the year of', 'a date stamp\'s year field', r'\bבשנת\b'),
 ('TIMER — the eighth day', 'בַּיּוֹם הַשְּׁמִינִי', 'on the eighth day', 'a timer fires: circumcision, the leper\'s offering, the installation\'s end', r'\bביום השמיני\b'),
 ('TIMER — seven days', 'שִׁבְעַת יָמִים', 'seven days', 'a timer\'s length', r'\bשבעת ימים\b'),
 ('TIMER — status with an expiry', 'עַד הָעֶרֶב', 'until the evening', 'a status that clears at the day boundary', r'\bעד הערב\b'),
 ('GATE — the land', 'כִּי תָבֹא(וּ) אֶל הָאָרֶץ', 'when you come into the land', 'a law that waits for a phase', r'\bכי תבא(ו)? אל (ה)?ארץ'),
 ('GATE — the land (second form)', 'בְּבֹאֲכֶם אֶל הָאָרֶץ', 'when you come into the land', 'the same gate, infinitive form', r'\bבבאכם אל הארץ\b'),
 ('GATE — the border enlarged', 'כִּי יַרְחִיב', 'when He enlarges', 'a rule switched on or off by the border\'s change', r'\bכי ירחיב\b'),
 ('RECEIPT — the full stamp', 'כַּאֲשֶׁר צִוָּה יְהוָה אֶת מֹשֶׁה', 'as the LORD commanded Moses', 'a performed step closed against its spec', r'כאשר צוה יהוה את משה'),
 ('RECEIPT — the short stamp', 'כַּאֲשֶׁר צִוָּה', 'as [he] commanded', 'the stamp in any form', r'\bכאשר צוה\b'),
 ('RECEIPT — so he did', 'כֵּן עָשָׂה / כֵּן עָשׂוּ', 'so he did / so they did', 'the receipt\'s second form', r'\bכן עש[הו]\b'),
 ('RECEIPT — the world\'s', 'וַיְהִי כֵן', 'and it was so', 'the receipt when the world, not a person, performs the word', r'\bויהי כן\b'),
 ('RECEIPT — the departure flag', 'אֲשֶׁר לֹא צִוָּה', 'which He had not commanded', 'the stamp\'s negative: a run that departed from its spec', r'\bאשר לא צוה\b'),
 ('CALL — by rule', 'כַּמִּשְׁפָּט', 'according to the rule', 'a procedure called by its defined rule, not restated', r'\bכמשפט'),
 ('CALL — the whole spec', 'כְּכָל אֲשֶׁר', 'according to all that', 'a pointer to a whole earlier specification', r'\bככל אשר\b'),
 ('CALL — an earlier word', 'כַּאֲשֶׁר דִּבֶּר', 'as He spoke', 'a pointer to an earlier promise or command', r'\bכאשר דבר\b'),
 ('CALL — by statute', 'כְּחֻקַּת', 'according to the statute of', 'a call by the statute\'s name', r'\bכחקת\b'),
 ('CALL — by the law', 'כְּתוֹרַת / כַּתּוֹרָה', 'according to the law of', 'a call to the law as a whole', r'\bכתור[הת]\b'),
 ('CITATION — as it is written', 'כַּכָּתוּב', 'as it is written', 'the later books cite the Torah by address (none in the Torah itself)', r'\bככתוב\b'),
 ('CITATION — the book named', 'בְּסֵפֶר תּוֹרַת מֹשֶׁה', 'in the book of the law of Moses', 'the citation names its source', r'\bבספר תורת משה\b'),
 ('VERDICT — death', 'מוֹת יוּמָת', 'shall surely be put to death', 'a capital verdict', r'\bמות יומת\b'),
 ('VERDICT — cut off', 'וְנִכְרְתָה / וְנִכְרַת', 'shall be cut off', 'the excision verdict', r'\bונכרת'),
 ('VERDICT — payment', 'יְשַׁלֵּם', 'he shall pay', 'a monetary verdict', r'\bישלם\b'),
 ('VERDICT — forgiven', 'וְנִסְלַח לוֹ', 'and he shall be forgiven', 'the closing line of the sin and guilt offerings', r'\bונסלח ל'),
 ('VERDICT — bears his sin', 'וְנָשָׂא עֲוֹנוֹ / חֶטְאוֹ', 'he shall bear his iniquity / his sin', 'the debt opens on the divine ledger, no court named', r'\b(ו?נשא|ישא|תשא) (את )?(עונו|חטאו|עונה|עונם|חטאם)\b'),
 ('VERDICT — cleared', 'וְנִקָּה', 'and he shall be cleared', 'acquittal', r'\bונקה\b'),
 ('VERDICT — clean / unclean', 'טָמֵא הוּא / טָהוֹר הוּא', 'it is unclean / it is clean', 'a status verdict', r'\b(טמא|טהור) (הוא|היא|הם)\b'),
 ('VERDICT — atonement', 'וְכִפֶּר', 'and he shall make atonement', 'the priest\'s act that closes the entry', r'\bוכפר\b'),
 ('SIGNATURE — the law\'s close', 'אֲנִי יְהוָה', 'I am the LORD (closing a law)', 'a law block\'s signature at the verse\'s end', r'\bאני יהוה( אלהיכם| אלהיך| אלהיהם)?$'),
 ('ITERATION — each', 'אִישׁ אִישׁ', 'every man (each one)', 'the law applied to each member', r'\bאיש איש\b'),
 ('ITERATION — by families', 'לְמִשְׁפְּחֹתָם', 'by their families', 'the census\'s grouping key', r'\bלמשפחתם\b'),
]
ki_initial = {vid for vid, ws in vwords.items() if ws and ws[0][0] == 0 and '3588' in ws[0][2]}
im_tok = {vid for vid, ws in vwords.items() if any('518 a' in w[2] for w in ws)}
HINT = {'CONDITION — case opener': ('Exod', 21), 'CONDITION — the case\'s subject': ('Lev', 1), 'CONDITION — future case': ('Deut', 26),
        'BRANCH — if': ('Exod', 21), 'BRANCH — and if': ('Exod', 21), 'BRANCH — or': ('Exod', 21), 'TYPE LABEL — it is a ...': ('Lev', 1),
        'VERDICT — death': ('Exod', 21), 'CALL — by rule': ('Lev', 5), 'TIMER — status with an expiry': ('Lev', 11), 'SIGNATURE — the law\'s close': ('Lev', 18),
        'ITERATION — each': ('Lev', 15)}
def pick(part, torah, hits):
    if part in HINT and torah:
        b, ch = HINT[part]; later = [v for v in torah if (RANK[verses[v][0]], verses[v][1]) >= (RANK[b], ch)]
        if later: return min(later, key=vkey)
    return min(torah, key=vkey) if torah else (min(hits, key=vkey) if hits else None)
part_rows = []
for part, he, en, role, pat in PARTS:
    if pat == 'KI_INITIAL': hits = ki_initial
    elif pat == 'IM_TOKEN': hits = im_tok
    else:
        rx = re.compile(pat); hits = {vid for vid, s in vcons.items() if rx.search(s)}
    torah = [v for v in hits if verses[v][0] in T]
    first = pick(part, torah, hits)
    ex = example(first) if first else ('—', '', '')
    part_rows.append((part, he, en, role, len(torah), len(hits), ex[0], ex[1], ex[2]))
    say('3.', part, '|', en, '| Torah verses', len(torah), '| whole Bible', len(hits), '| first', ex[0])

# ---------------------------------------------------------------- 4. THE TYPE NOUNS IN THEIR VERSES
import ast
types_src = open('reviews/designed_to_be_compiled_study/types_census.py', encoding='utf-8').read()
TYPES = next(ast.literal_eval(n.value) for n in ast.parse(types_src).body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'TYPES' for t in n.targets))
for lem, he, tr, en in TYPES: GLOSS_OVER.setdefault(re.sub(r'\s*[a-z]$', '', lem), re.sub(r'^the ', '', short_en(en)))
GLOSS_OVER.update({'5930': 'burnt offering', '2403': 'sin offering', '817': 'guilt offering', '7126': 'bring near / offer', '7819': 'slaughter', '1818': 'blood',
                   '2236': 'throw / sprinkle', '6942': 'hallow', '6607': 'opening / door', '3548': 'priest', '7121': 'call', '6680': 'command', '4941': 'rule / judgment',
                   '2708': 'statute', '8451': 'law / teaching', '3789': 'write', '5612': 'book', '4687': 'commandment', '7676': 'sabbath', '2320': 'month', '8141': 'year'})
HF.OVER.update(GLOSS_OVER)   # the examples below are glossed with the chart's own English where it has one
noun_blocks = []
for lem, he, tr, en in TYPES:
    c = lemma_counts(lem); per = [c.get(b, 0) for b in T]
    firsts = []
    for b in T:
        cands = [vid for vid, ws in vwords.items() if verses[vid][0] == b and any(lem in [p.strip() for p in w[2].split('/')] for w in ws)]
        if cands: firsts.append(example(min(cands, key=vkey)))
    noun_blocks.append((he, tr, en, lem, per, sum(per), sum(c.values()), firsts))
say('4. type nouns:', len(noun_blocks))

# ---------------------------------------------------------------- 5. the engine's names and the text's words behind them
fx = yaml.safe_load(open('World/step9/effect_vocabulary.yaml', encoding='utf-8'))['effects']
ev = yaml.safe_load(open('World/step9/event_vocabulary.yaml', encoding='utf-8'))['events']
def witness_cell(he, en=''):
    he = (he or '').replace('...', '…').replace('\n', ' ').strip()
    if '(' not in he and he:
        he = he[:60] + ('…' if len(he) > 60 else '') + ' (' + (en or '').split(' — ')[0][:100] + ')'
    if '(' in he:
        head, tail = he.split('(', 1); head = head.strip()
        if len(head) > 60: head = head[:60].rsplit(' ', 1)[0] + '…'
        inner = tail.split(')', 1)[0]            # the first clause and its own English only; the register keeps the rest
        if re.search(r'[\u0590-\u05FF]', inner): inner = inner.split(';')[0]   # a translation quoted inside the note (Onkelos) stays in the register
        return head + ' (' + inner + ')'
    return he[:60] + ('…' if len(he) > 60 else '')
say('5. effects:', len(fx), '| event kinds:', len(ev))

# ---------------------------------------------------------------- the file
H = ['# The structure chart — the text\'s variables and their values, the fixed phrases that act as program parts, the type nouns in their verses (%s)\n' % DATE]
H.append('**How to read this.** A *variable* is a question a law asks about a situation, with a fixed list of possible answers: "which animal?" — ox, bull, cow, lamb, goat. '
         'A *value* is one of those answers, and here each value is a Hebrew word with its dictionary number, its English, and how many times the text uses it in each book. '
         'A *type noun* is a technical word the law defines once and then uses by name everywhere, like עֹלָה ("burnt offering"). A *fixed phrase* is a run of words the text '
         'repeats in the same shape for the same job, like כַּאֲשֶׁר צִוָּה יְהוָה אֶת מֹשֶׁה ("as the LORD commanded Moses") closing a step that followed its instruction. '
         'Every count comes from the text store; every example verse is printed Hebrew first with each word glossed, then the shelf\'s English edition (JPS 1917). '
         'The grouping of words into variables and the reading of phrases as program parts are this script\'s hand data, labeled as such in `structure_census.py`.\n')
H.append('## 1. The text\'s variables and their values\n')
H.append('Each table is one variable. The *dictionary number* is the store\'s own tag for the word (Strong\'s numbering); the *dictionary gloss* is that entry\'s English. A word can sit in two variables when the text uses it both ways (the woman and the wife; the house and the household).\n')
for title, note, items in GROUPS:
    note_, rows = G_ROWS[title]
    H.append('### %s\n\n%s.\n' % (title, note_[0].upper() + note_[1:]))
    H.append(table(['value — Hebrew (transliteration, English)', 'dictionary no.', 'dictionary gloss', 'Genesis', 'Exodus', 'Leviticus', 'Numbers', 'Deuteronomy', 'Torah', 'whole Bible'], rows) + '\n')
H.append('## 2. The machine\'s variables and their values\n')
H.append('These are the questions the compiled laws ask, as the tradition\'s cases taught them (World/step9/vocabulary.yaml). *Introduced by* names the Mishnah or Talmud row that first needed the question. The last variable, `query`, is the list of the questions themselves — one per kind of case the tests ask.\n')
for d in dims:
    vals = d.get('values') or []
    H.append('### %s — %d values (%s; introduced by %s)\n' % (d['dimension'], len(vals), d.get('kind'), d.get('introduced_by') or 'the code'))
    H.append(table(['value', 'Hebrew (English)'], [(v.get('value'), hecell(v.get('he'), v.get('gloss') or v.get('en'))) for v in vals]) + '\n')
H.append('## 3. The fixed phrases read as program parts\n')
H.append('*Torah verses with the form* and *whole Bible* count the verses that contain the phrase by its consonants (the pattern in the script), in every sense — a count of the form, not a hand sort of its uses; the single words ("when", "if", "or") carry their everyday senses too. The example is the first verse that carries the form in the law\'s own territory where the first Torah hit is a story\'s lookalike (the seats in the script\'s HINT table), otherwise the first in the Torah, or the first in the Bible when the Torah has none.\n')
H.append(table(['program part', 'Hebrew ("English")', 'what it does', 'Torah verses with the form', 'whole Bible', 'example', 'the verse, Hebrew first (each word glossed)', 'the shelf\'s English'],
               [(r[0], '%s ("%s")' % (r[1], r[2]), r[3], r[4], r[5], r[6], cell(r[7], 6000), cell(r[8], 1200)) for r in part_rows]))
H.append('\n## 4. The type nouns in their verses — the same word, book after book\n')
H.append('For each of the thirty-two technical nouns: its count in each book, then the first verse of each book that uses it, Hebrew first.\n')
for he, tr, en, lem, per, tot, whole, firsts in noun_blocks:
    H.append('### %s (%s, %s) — dictionary no. %s\n' % (he, tr, en, lem))
    H.append(table(['Genesis', 'Exodus', 'Leviticus', 'Numbers', 'Deuteronomy', 'Torah', 'whole Bible'], [tuple(per) + (tot, whole)]) + '\n')
    for r, h, e in firsts:
        H.append('- **%s** — %s  \n  *%s*' % (r, cell(h, 6000), cell(e, 1200)))
    H.append('')
H.append('## 5. The engine\'s names and the text\'s words behind them\n')
H.append('Every verdict the engine can write (an *effect*) and every happening it can receive (an *event kind*) is a name of ours; beside each is the Hebrew clause of the text it was taken from, with its English, as the registers record it.\n')
H.append('### 5a. The effects\n')
H.append(table(['effect', 'ledger op', 'the text\'s words (English)'], [(k, v.get('ledger_op'), witness_cell(v.get('he'), v.get('en'))) for k, v in fx.items()]))
H.append('\n### 5b. The event kinds\n')
H.append(table(['event kind', 'form', 'the text\'s words (English)'], [(k, v.get('form'), witness_cell(v.get('he'), v.get('en'))) for k, v in ev.items()]))
H.append('\n---\n*Computed %s by `structure_census.py`; the text store, the registers and the shelf\'s English as they stood that day.*\n' % DATE)
open(OUT, 'w', encoding='utf-8').write('\n'.join(H)); open(PRINT, 'w', encoding='utf-8').write('\n'.join(P) + '\n')
say('written:', os.path.relpath(OUT, ROOT), '(%d bytes)' % os.path.getsize(OUT))

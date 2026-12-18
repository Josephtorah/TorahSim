"""THE TEXT SEARCH BY NAMES (2026-10-10). Every Hebrew work on disk — Data/sefaria_export/*/he.json (the Talmuds, the midrash,
the codes and the commentaries) plus the Data/*_he.json shelf files — read whole with the vowel and accent marks stripped and
searched for the nine blind episodes' names and distinctive phrases. This is the net for a teacher who paraphrases without
citing the verse. Prints per episode the works that hold each phrase, by tier (1 the shelf's teachers: Talmud, Mishnah,
Tosefta, midrash; 2 the codes; 3 the commentaries; 4 other), with a snippet. Two phrases proved too broad and were set aside
in the reading: the name Jephthah (also the verb "he will open") and the name Jemimah (also "from year to year").
Reading: reviews/run_test_talmud_cases/BLIND_CANDIDATES_search_2026-10-10.md. Run: python3 reviews/run_test_talmud_cases/wide_search.py"""
import re, os, sys, glob, json, collections
from multiprocessing import Pool
D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'Data'))
MARKS = re.compile(r'[֑-ׇ]')
TAGS = re.compile(r'<[^>]+>')
def plain(s): return MARKS.sub('', TAGS.sub('', s)).replace('־', ' ').replace('״', '"').replace('׳', "'")

# the phrases (Hebrew, marks stripped) with their English
Q = {
 '1 Chronicles 2:34-35 Sheshan': ['ששן',            # Sheshan
                                   'ירחע'],          # Jarha, his Egyptian slave
 '1 Chronicles 23:22 Eleazar\'s daughters and the sons of Kish': ['בני קיש',    # the sons of Kish
                                                                   'וישאום'],    # and they took them (as wives)
 'Nehemiah 5 pledges and interest': ['אנחנו ערבים',       # we are pledging (5:3)
                                      'משא איש באחיו',    # a loan each on his brother (5:7)
                                      'ומאת הכסף',        # and the hundredth of the money (5:11)
                                      'נעזבה נא',         # let us leave off (5:10)
                                      'שדתינו וכרמינו',   # our fields and our vineyards (5:3-4)
                                      'כבשים את בנינו',   # forcing our sons (into bondage, 5:5)
                                      'השיבו נא להם'],    # restore to them (5:11)
 'Judges 11:2 Jephthah shall not inherit': ['לא תנחל בבית',   # you shall not inherit in the house (11:2)
                                             'בן אשה אחרת',    # the son of another woman (11:2)
                                             'יפתח'],          # Jephthah — too broad, set aside in the reading
 'Job 42:15 daughters inherit among brothers': ['נחלה בתוך אחיהם',   # an inheritance among their brothers
                                                 'בנות איוב',         # the daughters of Job
                                                 'ימימה'],            # Jemimah — too broad, set aside in the reading
 '1 Chronicles 2:7 Achar': ['עכר עוכר',        # Achar the troubler
                            'אשר מעל בחרם',    # who trespassed in the devoted thing
                            'עוכר ישראל',      # the troubler of Israel
                            'בני כרמי עכר'],   # the sons of Carmi: Achar
 '2 Samuel 12:6 fourfold': ['ארבעתים',        # fourfold
                            'הכבשה ישלם'],    # the ewe lamb he shall repay
 '2 Chronicles 24:21 Zechariah son of Jehoiada stoned': ['זכריה בן יהוידע',   # Zechariah son of Jehoiada
                                                          'וירגמהו אבן',       # and they stoned him with stone
                                                          'במצות המלך בחצר',   # at the king's command in the court
                                                          'ויקשרו עליו'],      # and they conspired against him
 '1 Kings 20:42 the man of My ban': ['איש חרמי',          # the man of My ban
                                      'נפשך תחת נפשו',    # your life for his life
                                      'תחת נפשו ועמך'],   # for his life, and your people
}
PH = [(k, p) for k, ps in Q.items() for p in ps]

def scan(f):
    try:
        raw = open(f, encoding='utf-8', errors='replace').read()
    except Exception as e:
        return f, [], str(e)
    if '\\u05' in raw[:200000] and 'א' not in raw[:200000]:   # a file with the Hebrew escaped
        try: raw = json.dumps(json.load(open(f, encoding='utf-8')), ensure_ascii=False)
        except Exception: pass
    s = plain(raw)
    out = []
    for k, p in PH:
        i = s.find(p)
        if i >= 0:
            out.append((k, p, s.count(p), s[max(0, i - 120):i + 160].replace('\n', ' ').replace('"', '')))
    return f, out, None

def tier(name):
    n = name.lower()
    if n.startswith('export:'): n = n[7:]
    if '_on_' in n: return '3 commentary/super-commentary'
    if re.search(r'^(bavli_|yerushalmi_|mishnah_|tosefta_)', n) or re.search(r'jerusalem_talmud|^mishnah|^tosefta', n): return '1 shelf: Talmud/Mishnah/Tosefta'
    if re.search(r'rabbah|midrash|tanchuma|pesikta|sifra|sifrei|sifre|mekhilta|yalkut|pirkei_derabbi|seder_olam|tanna_debei|aggadat|avot_derabbi|lekach_tov|sekhel_tov|megillat_taanit|otzar_midrashim|ein_yaakov', n): return '1 shelf: midrash'
    if re.search(r'mishneh_torah|rambam|shulchan|tur|sefer_hamitzvot|sefer_mitzvot|chinukh|kitzur|mishnah_berurah|arukh_hashulchan|rif|rosh|halakh', n): return '2 codes'
    if re.search(r'rashi|radak|ralbag|ibn_ezra|ramban|malbim|metzudat|abarbanel|sforno|alshekh|kli_yakar|or_hachaim|chizkuni|bekhor_shor|rashbam|tosafot', n): return '3 commentary/super-commentary'
    return '4 other'

if __name__ == '__main__':
    files = [('export:' + f.split('/')[-2], f) for f in sorted(glob.glob(D + '/sefaria_export/*/he.json'))]
    files += [(os.path.basename(f)[:-8], f) for f in sorted(glob.glob(D + '/*_he.json'))]
    print('%d files' % len(files), file=sys.stderr)
    with Pool(8) as pool:
        res = pool.map(scan, [f for _, f in files], chunksize=16)
    names = {f: n for n, f in files}
    hits = collections.defaultdict(list)
    errs = 0
    for f, out, err in res:
        if err: errs += 1
        for k, p, c, snip in out:
            hits[k].append((tier(names[f]), names[f], p, c, snip))
    print('%d read errors' % errs, file=sys.stderr)
    for k in Q:
        hs = sorted(hits.get(k, []))
        by = collections.Counter(h[0] for h in hs)
        print('\n' + '=' * 100 + '\n### %s — %d work(s): %s' % (k, len(set(h[1] for h in hs)), ', '.join('%s %d' % kv for kv in sorted(by.items()))))
        for t, name, p, c, snip in hs:
            print('  [%s] %s <%s x%d> …%s…' % (t, name, p, c, snip))

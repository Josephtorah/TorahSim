#!/usr/bin/env python3
"""names_census.py — sitting 7 of the designed-to-be-compiled study: THE NAME REGISTRY (2026-10-06).
Read-only over Data/tanakh.sqlite (every word of the Torah with its root number), the JPS 1917 English on the
shelf, Data/strongs_hebrew_dictionary.json (to gloss root numbers), the tape's source and Berakhot 13a (read whole).
Claim under test (the public site): a name once given is permanent; a renaming retires the old name inside the
verse that renames; names are stable designators. HAND marks a sort done by reading."""
import sqlite3, re, json, collections, subprocess
import importlib.util as _ilu, os as _os
_hf_spec=_ilu.spec_from_file_location('hebrew_first', _os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'hebrew_first.py')); hebrew_first=_ilu.module_from_spec(_hf_spec); _hf_spec.loader.exec_module(hebrew_first)
T=['Gen','Exod','Lev','Num','Deut']; EN={'Gen':'Genesis','Exod':'Exodus','Lev':'Leviticus','Num':'Numbers','Deut':'Deuteronomy'}
c=sqlite3.connect('file:Data/tanakh.sqlite?mode=ro', uri=True)
ORDER={}
for i,(b,) in enumerate(c.execute("select distinct book from verses")): ORDER[b]=i
BOOKS=[r[0] for r in c.execute("select distinct book from verses")]
def base(l): return re.sub(r'\s*[a-z]$','',l.split('/')[-1]).strip()
def pref(l): return ''.join(l.split('/')[:-1]) if '/' in l else ''
V={}; W=collections.defaultdict(list); ALL={}
for vid,b,ch,v in c.execute("select id,book,chapter,verse from verses"): ALL[vid]=(b,ch,v)
for vid,(b,ch,v) in ALL.items():
    if b in T: V[vid]=(b,ch,v)
LEM=collections.defaultdict(set)   # lemma -> set of verse ids (whole Bible)
for vid,idx,he,lem,mo in c.execute("select verse_id,idx,he,lemma,morph from words order by verse_id,idx"):
    if vid in V: W[vid].append((idx,he,lem or '',mo or ''))
    if lem: LEM[base(lem)].add(vid)
JPS={b:'genesis exodus leviticus numbers deuteronomy'.split()[i] for i,b in enumerate(T)}; _j={}
def eng(b,ch,v):
    if b not in _j: dd=json.load(open('Data/tanakh_%s_jps1917_en.json'%JPS[b],encoding='utf-8')); _j[b]=dd['text'] if isinstance(dd,dict) else dd
    try: return re.sub(r'<[^>]+>','',_j[b][ch-1][v-1]).replace('’',"'").replace('—',' - ')
    except IndexError: return '(no English line at this number)'
STR=json.load(open('Data/strongs_hebrew_dictionary.json',encoding='utf-8'))
def gloss(n): e=STR.get('H'+n,{}); return e.get('xlit','?')
def ref(b,ch,v): return '%s %d:%d' % (EN[b],ch,v)
def key(k): return (T.index(V[k][0]),V[k][1],V[k][2])
def vid_of(b,ch,v): return [k for k,x in V.items() if x==(b,ch,v)][0]
def torah_uses(lem): return sorted([k for k in LEM[lem] if k in V], key=key)
def bible_uses(lem): return [k for k in LEM[lem]]
def before_after(lem, b,ch,v):
    pt=(T.index(b),ch,v); us=torah_uses(lem)
    return [k for k in us if key(k)<pt], [k for k in us if key(k)>pt]
# ------------------------------------------------------------------ A. the registry writes
def A_writes():
    print('== A. THE REGISTRY WRITES — every "called ... name" (qara 7121 within 3 tokens of shem 8034) in the Torah')
    nam=sorted([vid for vid,ws in W.items() if any(abs(i-j)<=3 for i,w in enumerate(ws) if base(w[2])=='7121' for j,x in enumerate(ws) if base(x[2])=='8034')], key=key)
    print('   verses:', len(nam), dict(collections.Counter(EN[V[k][0]] for k in nam)))
    KIND={  # HAND sort of the 82 (read from the print of 2026-10-06)
     'BIRTH': ['Gen 4:25','Gen 4:26','Gen 5:29','Gen 16:11','Gen 16:15','Gen 17:19','Gen 19:37','Gen 19:38','Gen 21:3','Gen 25:25','Gen 25:26','Gen 29:32','Gen 29:33','Gen 29:34','Gen 29:35','Gen 30:6','Gen 30:8','Gen 30:11','Gen 30:13','Gen 30:18','Gen 30:20','Gen 30:21','Gen 30:24','Gen 35:18','Gen 38:3','Gen 38:4','Gen 38:5','Gen 38:29','Gen 38:30','Gen 41:51','Gen 41:52','Exod 2:10','Exod 2:22'],
     'PERSON': ['Gen 3:20','Gen 5:2'],
     'RENAME-PERSON': ['Gen 17:5','Gen 17:15','Gen 25:30','Gen 35:10','Gen 41:45'],
     'PLACE': ['Gen 4:17','Gen 11:9','Gen 19:22','Gen 22:14','Gen 26:20','Gen 26:21','Gen 26:22','Gen 31:48','Gen 32:3','Gen 32:31','Gen 33:17','Gen 35:8','Gen 50:11','Exod 15:23','Exod 17:7','Exod 17:15','Num 11:3','Num 11:34','Num 21:3'],
     'RENAME-PLACE': ['Gen 28:19','Num 32:38','Num 32:42','Deut 3:14'],
     'REPEAT': ['Gen 5:3','Gen 35:15','Gen 26:18'],   # the same name written again (Seth retold; Bethel a second time; Isaac restoring his father's well names)
     'NAME-OF-GOD': ['Gen 16:13'],
     'THING': ['Gen 2:20'],
     'COMMENT': ['Gen 27:36','Gen 48:6','Gen 48:16','Deut 25:10'],   # about names, not a write
     'NOT-A-WRITE': ['Gen 12:8','Gen 13:4','Gen 21:33','Gen 26:25','Exod 33:19','Exod 34:5','Deut 28:10','Deut 32:3','Exod 31:2','Exod 35:30'],   # "called upon the name of the LORD"; "called by name Bezalel" (a summons)
    }
    k2={}
    for kd,refs in KIND.items():
        for r in refs: k2[r]=kd
    unsorted=[]
    for vid in nam:
        b,ch,v=V[vid]; r='%s %d:%d'%(b,ch,v)
        if r not in k2: unsorted.append(r)
    print('   HAND kinds:', {kd:len(v) for kd,v in KIND.items()}, '| sum', sum(len(v) for v in KIND.values()), '| unsorted:', unsorted)
    print('   THE 82, HEBREW FIRST (every word glossed), the kind, then the English edition — the sort is made from the Hebrew (the owner\'s rule, 2026-10-07):')
    for vid in nam:
        b,ch,v=V[vid]; r='%s %d:%d'%(b,ch,v); print('     %s [%s]\n       HE: %s\n       EN: %s' % (r, k2.get(r,'?'), hebrew_first.verse_hebrew(b,ch,v), hebrew_first.verse_english(b,ch,v)[:140]))
    EXTRA={  # HAND: naming acts phrased without the word "name" (found by the "called it / the place / them" print)
     'Gen 1:5':'God calls the light Day and the darkness Night (two writes)','Gen 1:8':'the firmament, Heaven','Gen 1:10':'the dry land, Earth; the waters, Seas (two writes)',
     'Gen 2:23':'she shall be called Woman','Gen 16:14':'the well, Beer-lahai-roi ("the well of the Living One who sees me")','Gen 21:31':'that place, Beer-sheba','Gen 26:33':'the well Shibah; the city Beer-sheba',
     'Gen 31:47':'Laban: Jegar-sahadutha; Jacob: Galeed (one heap, two names in two languages)','Gen 32:29':'thy name shall no more be called Jacob but Israel (said, not "called")',
     'Gen 33:20':'the altar, El-elohe-Israel','Gen 35:7':'the place, El-beth-el','Exod 16:31':'the manna','Exod 33:7':'the tent, the tent of meeting','Num 13:16':'Moses called Hoshea Joshua','Num 13:24':'the valley of Eshcol','Num 32:41':'the villages, Havvoth-jair'}
    print('   plus %d verses that name without the word "name" (HAND): %s' % (len(EXTRA), '; '.join('%s %s'%(k,v) for k,v in EXTRA.items())))
    writes=[vid for vid in nam if k2.get('%s %d:%d'%V[vid]) not in ('COMMENT','NOT-A-WRITE')]
    reason=[vid for vid in writes if any(base(w[2])=='3588' or (base(w[2])=='559' and pref(w[2]).startswith('l')) or (base(w[2])=='3651' and any(base(x[2])=='5921' for x in W[vid])) for w in W[vid])]
    print('   of the %d writes among the 82, %d carry a stated reason ("because", "saying", "therefore")' % (len(writes), len(reason)))
    tot_writes=len(writes)+len(EXTRA)+3   # Gen 1:5 and 1:10 hold two writes each; 26:33 holds two names
    print('   REGISTRY WRITES IN THE TORAH, at least: %d (the %d among the 82 + %d phrased without "name", counting the double writes)' % (tot_writes, len(writes), len(EXTRA)+3))
    return nam, k2, KIND, EXTRA, len(writes), len(reason), tot_writes
# ------------------------------------------------------------------ B. the renames
RENAMES=[  # HAND: (who/what, old lemma, old gloss, new lemma, new gloss, book, ch, v of the renaming act)
 ('Abram -> Abraham','87','Abram','85','Abraham','Gen',17,5),
 ('Sarai -> Sarah','8297','Sarai','8283','Sarah','Gen',17,15),
 ('Jacob -> Israel','3290','Jacob','3478','Israel (also the people)','Gen',32,29),
 ('Esau -> Edom','6215','Esau','123','Edom (also the nation)','Gen',25,30),
 ('Ben-oni -> Benjamin','1126','Ben-oni','1144','Benjamin','Gen',35,18),
 ('Joseph -> Zaphenath-paneah','3130','Joseph','6847','Zaphenath-paneah','Gen',41,45),
 ('Hoshea -> Joshua','1954','Hoshea','3091','Joshua','Num',13,16),
 ('Luz -> Beth-el','3870','Luz','1008','Beth-el','Gen',28,19),
 ('Kenath -> Nobah','7079','Kenath','5025','Nobah','Num',32,42),
]
def B_renames():
    print('\n== B. THE RENAMES — does the old name retire? (verses in the Torah; the whole Bible in brackets)')
    print('   %-30s %-22s %6s %6s   %-22s %6s %6s  first later use of the old name' % ('rename','old','before','after','new','before','after'))
    rows=[]
    for name,ol,og,nl,ng,b,ch,v in RENAMES:
        ob,oa=before_after(ol,b,ch,v); nb,na=before_after(nl,b,ch,v)
        obib=len([k for k in bible_uses(ol) if k not in V]); first=ref(*V[oa[0]]) if oa else '-'
        print('   %-30s %-22s %6d %6d   %-22s %6d %6d  %s   [old name outside the Torah: %d verses]' % (name, og, len(ob), len(oa), ng, len(nb), len(na), first, obib))
        rows.append((name,og,len(ob),len(oa),ng,len(nb),len(na),first,obib))
    jac=[ref(*V[k]) for k in before_after('3290','Gen',32,29)[1][:6]]
    print('   Jacob\'s first later uses:', jac, '| Jacob in Genesis 46:2 (God calls him "Jacob, Jacob"): %s' % ('yes' if vid_of('Gen',46,2) in LEM['3290'] else 'no'))
    print('   Joshua (3091) before Numbers 13:16, by verse:', [ref(*V[k]) for k in before_after('3091','Num',13,16)[0]])
    return rows
# ------------------------------------------------------------------ C. names used before they are given
PLACES=[  # HAND: (name, lemma, naming act)
 ('Babel','894','Gen',11,9),('Beer-lahai-roi','883','Gen',16,14),('Zoar','6820','Gen',19,22),('Beer-sheba','884','Gen',21,31),('Esek','6230','Gen',26,20),('Sitnah','7856','Gen',26,21),('Rehoboth','7344','Gen',26,22),
 ('Beth-el','1008','Gen',28,19),('Galeed','1567','Gen',31,48),('Mahanaim','4266','Gen',32,3),('Peniel','6439','Gen',32,31),('Succoth','5523','Gen',33,17),('El-beth-el','416','Gen',35,7),('Allon-bacuth','439','Gen',35,8),
 ('Abel-mizraim','67','Gen',50,11),('Marah','4785','Exod',15,23),('Massah','4532','Exod',17,7),('Meribah','4809','Exod',17,7),('Taberah','8404','Num',11,3),('Kibroth-hattaavah','6914','Num',11,34),('Eshcol','812','Num',13,24),
 ('Hormah','2767','Num',21,3),('Havvoth-jair','2334','Num',32,41),('Nobah','5025','Num',32,42),
 ('Abraham','85','Gen',17,5),('Sarah','8283','Gen',17,15),('Israel','3478','Gen',32,29),('Edom','123','Gen',25,30),('Benjamin','1144','Gen',35,18),('Joshua','3091','Num',13,16)]
def C_forward():
    print('\n== C. NAMES USED BEFORE THE TEXT GIVES THEM (the Torah)')
    fwd=[]
    for name,lem,b,ch,v in PLACES:
        bef,aft=before_after(lem,b,ch,v)
        if bef: fwd.append((name,len(bef),[ref(*V[k]) for k in bef][:6])); print('   %-18s named at %-15s used BEFORE in %d verse(s): %s' % (name, ref(b,ch,v), len(bef), ', '.join(ref(*V[k]) for k in bef[:6])))
    print('   %d of %d names checked are used before their naming verse; %d are not' % (len(fwd), len(PLACES), len(PLACES)-len(fwd)))
    return fwd
# ------------------------------------------------------------------ D. the alias table
ALIASES=[  # HAND, each checked below against the English of the verse: (verse, old or other name, the name the text equates it with)
 ('Gen',14,2,'Bela','Zoar'),('Gen',14,3,'Siddim','Salt Sea'),('Gen',14,7,'En-mishpat','Kadesh'),('Gen',14,8,'Bela','Zoar'),('Gen',14,17,'Shaveh','King'),
 ('Gen',23,2,'Kiriath','Hebron'),('Gen',23,19,'Mamre','Hebron'),('Gen',26,33,'Shibah','Beer-sheba'),('Gen',28,19,'Luz','Beth-el'),('Gen',31,47,'Jegar-sahadutha','Galeed'),
 ('Gen',35,6,'Luz','Beth-el'),('Gen',35,19,'Ephrath','Beth-lehem'),('Gen',35,27,'Kiriath','Hebron'),('Gen',36,1,'Esau','Edom'),('Gen',36,8,'Esau','Edom'),('Gen',36,19,'Esau','Edom'),('Gen',48,7,'Ephrath','Beth-lehem'),
 ('Num',33,36,'Zin','Kadesh'),('Deut',2,11,'Emim','Rephaim'),('Deut',2,20,'Zamzummim','Rephaim'),('Deut',3,9,'Sirion','Senir'),('Deut',3,14,'Havvoth-jair','this day'),('Deut',4,48,'Sion','Hermon')]
def D_aliases():
    print('\n== D. THE ALIAS TABLE — "X, the same is Y"; "which the Sidonians call Sirion"; "formerly Luz"')
    ok=0
    for b,ch,v,a,bb in ALIASES:
        e=eng(b,ch,v); good=(a.split('-')[0] in e and bb.split(' ')[0] in e); ok+=good
        print('   %-18s %-16s = %-12s %s | %s' % (ref(b,ch,v), a, bb, 'ok' if good else 'CHECK', e[:90]))
    print('   alias statements: %d (%d checked against the English)' % (len(ALIASES), ok))
    return len(ALIASES), ok
# ------------------------------------------------------------------ E. the tradition's ruling
def E_talmud():
    print('\n== E. THE TRADITION\'S OWN RULING — Babylonian Talmud, Berakhot 12b:28 to 13a:12, read whole')
    d=json.load(open('Data/sefaria_export/Berakhot/en.json',encoding='utf-8')); t=d['text'] if isinstance(d,dict) else d
    clean=lambda x: re.sub(r'<[^>]+>','',x)
    segs=[('12b:28',t[23][27])]+[('13a:%d'%(j+1), t[24][j]) for j in range(0,12)]
    for s,x in segs: print('   %-7s %s' % (s, clean(x)[:420]))
    return len(segs)
# ------------------------------------------------------------------ F. the program
def F_program():
    print('\n== F. THE PROGRAM — how the tape keys the renamed people (cold_run_sequence.py), and the one database\'s name events')
    src=open('World/step9/cold_run_sequence.py',encoding='utf-8').read().split('\n')
    for a,b_ in (('abram','abraham'),('sarai','sarah'),('jacob','israel'),('esau','edom'),('hoshea','joshua'),('ben_oni','benjamin')):
        la=[i+1 for i,l in enumerate(src) if "'%s'"%a in l]; lb=[i+1 for i,l in enumerate(src) if "'%s'"%b_ in l]
        print('   %-8s %4d lines (first %s, last %s) | %-9s %4d lines (first %s, last %s) | old key after the new key first appears: %d lines' % (a,len(la),la[:1],la[-1:],b_,len(lb),lb[:1],lb[-1:], len([i for i in la if lb and i>lb[0]])))
    e=sqlite3.connect('file:World/journal/data/world.sqlite?mode=ro', uri=True)
    print('   name events in the one database (kind fold.name):', e.execute("select count(*) from events where kind='fold.name'").fetchone()[0], '— the creation week\'s labels (light -> Day, ...) from the Genesis 1 units, layer L1; no module records the eighty-odd naming acts of the story as a registry')
if __name__=='__main__':
    A=A_writes(); B=B_renames(); C=C_forward(); Dd=D_aliases(); E=E_talmud(); F_program()

#!/usr/bin/env python3
"""boot_manna_census.py — sitting 10 of the designed-to-be-compiled study: TWO MORE SPEC-AND-RUN PAIRS (2026-10-06).
The public site: every "let there be" is answered by "and it was so"; the "it was good" is withheld on day two; the seventh
day has no evening-and-morning seal; three things (darkness, the deep, the waters) are used before they are made; the manna
falls double on the sixth day and not on the seventh, as the law said. Sitting 2 measured four runs where PEOPLE perform a
law; here the WORLD performs. Read-only over Data/tanakh.sqlite and the JPS 1917 English; Bereshit Rabbah quoted live. HAND
marks a sort done by reading."""
import sqlite3, re, json, collections
import importlib.util as _ilu, os as _os
_hf_spec=_ilu.spec_from_file_location('hebrew_first', _os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'hebrew_first.py')); hebrew_first=_ilu.module_from_spec(_hf_spec); _hf_spec.loader.exec_module(hebrew_first)
c=sqlite3.connect('file:Data/tanakh.sqlite?mode=ro', uri=True)
def base(l): return re.sub(r'\s*[a-z]$','',l.split('/')[-1]).strip()
def core(mo): m=mo.split('/')[-1]; return m[1:] if m.startswith('H') else m
_j={}
def eng(b,ch,v):
    f={'Gen':'genesis','Exod':'exodus'}[b]
    if b not in _j: dd=json.load(open('Data/tanakh_%s_jps1917_en.json'%f,encoding='utf-8')); _j[b]=dd['text'] if isinstance(dd,dict) else dd
    return re.sub(r'<[^>]+>','',_j[b][ch-1][v-1]).replace('’',"'").replace('—',' - ')
def words(b,ch,v): return [(he,base(l or ''),core(m or '')) for he,l,m in c.execute("select w.he,w.lemma,w.morph from words w join verses v on w.verse_id=v.id where v.book=? and v.chapter=? and v.verse=? order by w.idx",(b,ch,v))]
# ------------------------------------------------------------------ A. the week
DAYS={1:[(1,v) for v in range(1,6)],2:[(1,v) for v in range(6,9)],3:[(1,v) for v in range(9,14)],4:[(1,v) for v in range(14,20)],5:[(1,v) for v in range(20,24)],6:[(1,v) for v in range(24,32)],7:[(2,v) for v in range(1,4)]}
DEMANDS={  # HAND: the spoken demands of the week, with the verb form the database gives each
 (1,3):'let there be light (jussive)',(1,6):'let there be a firmament (jussive)',(1,9):'let the waters be gathered (jussive)',(1,11):'let the earth put forth grass (jussive)',(1,14):'let there be lights (jussive)',
 (1,20):'let the waters swarm (imperfect used as a jussive)',(1,22):'be fruitful and multiply — a blessing on the creatures (imperative, jussive)',(1,24):'let the earth bring forth living creatures (jussive)',
 (1,26):'let us make man (cohortative) and let them have dominion (jussive)',(1,28):'be fruitful, multiply, fill, subdue, have dominion — the blessing on man (five imperatives)',(1,29):'I have given you every herb for food — a grant (perfect)'}
def A_week():
    print('== A. THE WEEK — demand, receipt, doing, approval, seal, by day')
    print('   %-4s %-8s %-8s %-7s %-9s %-5s  the verses' % ('day','demands','receipts','doings','approvals','seal'))
    tot=collections.Counter(); per={}
    for d,vs in DAYS.items():
        f=collections.Counter(); notes=[]
        for ch,v in vs:
            ws=words('Gen',ch,v); L=[w[1] for w in ws]
            if (ch,v) in DEMANDS: f['demand']+=1; notes.append('%d:%d demand' % (ch,v))
            if '1961' in L and '3651' in L: f['receipt']+=1; notes.append('%d:%d "and it was so"' % (ch,v))
            if (ch,v)==(1,3) and L.count('216')>=2: f['receipt']+=1; notes.append('1:3 "and there was light"')
            if '1254' in L or ('6213' in L and any(w[2].startswith('Vqw') for w in ws if w[1]=='6213')): f['doing']+=1; notes.append('%d:%d made/created' % (ch,v))
            if '7200' in L and '2896' in L: f['approval']+=1; notes.append('%d:%d "saw that it was good"' % (ch,v))
            if '6153' in L and '1242' in L: f['seal']+=1; notes.append('%d:%d evening and morning' % (ch,v))
        per[d]=f; tot.update(f)
        print('   %-4d %-8d %-8d %-7d %-9d %-5d  %s' % (d, f['demand'], f['receipt'], f['doing'], f['approval'], f['seal'], '; '.join(notes)))
    print('   the week: demands %d, receipts "and it was so" or "there was light" %d, doings %d, approvals %d, seals %d' % (tot['demand'],tot['receipt'],tot['doing'],tot['approval'],tot['seal']))
    print('   WITHHELD: day 2 has no "good" (the only working day without it); day 7 has no evening-and-morning seal (the only day without it); day 5 has no "and it was so" (its receipt is "and God created", 1:21), as does the making of man (1:27)')
    hits=[]
    for b,ch,v,lems,mos in c.execute("select v.book,v.chapter,v.verse,group_concat(w.lemma,'|'),group_concat(w.morph,'|') from words w join verses v on w.verse_id=v.id where v.book in ('Gen','Exod','Lev','Num','Deut') group by v.id order by v.id"):
        L=lems.split('|'); M=mos.split('|')
        for i in range(len(L)-1):
            if base(L[i])=='1961' and 'Vqw' in M[i] and base(L[i+1])=='3651' and not L[i+1].startswith('c/'): hits.append('%s %d:%d' % (b,ch,v)); break
    print('   "and it was so" — and-it-was immediately followed by so — in the whole Torah: %d verses: %s' % (len(hits), ', '.join(hits)))
    G={5:'one',8:'second',13:'third',19:'fourth',23:'fifth',31:'the sixth'}
    print('   the day numbers: ' + ', '.join('1:%d %s ("%s") %s' % (v, he, G[v], 'cardinal' if 'Ac' in m else 'ordinal' if 'Ao' in m else m) for v,he,m in c.execute("select v.verse, w.he, w.morph from words w join verses v on w.verse_id=v.id where v.book='Gen' and v.chapter=1 and (w.morph like '%Ac%' or w.morph like '%Ao%') and v.verse in (5,8,13,19,23,31) order by v.verse")))
    return per, tot
# ------------------------------------------------------------------ B. the manna
MANNA=[  # HAND: (the spec verse, what it says, the run verse, who performs, verdict, the mark the text puts on it)
 ((16,4),'the people shall go out and gather a day\'s portion every day',(16,21),'the people','CONFORMS','"and they gathered it morning by morning" — a plain report'),
 ((16,12),'at dusk flesh, in the morning bread',(16,13),'the world','CONFORMS','"and it came to pass at even, that the quails came up ... and in the morning"'),
 ((16,16),'an omer a head, according to the number of your persons',(16,18),'the world','CONFORMS','"he that gathered much had nothing over, and he that gathered little had no lack" — the measure enforced by the world whatever the hand gathered'),
 ((16,19),'let no man leave of it till the morning',(16,20),'the people','DEPARTS','"they hearkened not ... it bred worms, and rotted; and Moses was wroth" — the world\'s sanction and the text\'s rebuke'),
 ((16,5),'on the sixth day ... twice as much',(16,22),'the world','CONFORMS','"and it came to pass that on the sixth day they gathered twice as much bread"'),
 ((16,23),'bake and seethe today; lay up the rest till the morning (the sixth day\'s exception)',(16,24),'the people','CONFORMS','"they laid it up till the morning, AS MOSES BADE; and it did not rot" — the people\'s step marked, the world\'s exception confirmed'),
 ((16,26),'six days gather; on the seventh there shall be none',(16,27),'the world and the people','CONFORMS / DEPARTS','the world: "they found none"; the people: "there went out some ... to gather" — rebuked, 16:28 "how long refuse ye"'),
 ((16,29),'abide ye every man in his place on the seventh day',(16,30),'the people','CONFORMS','"so the people rested on the seventh day"'),
 ((16,32),'an omerful kept throughout your generations, laid up before the LORD',(16,34),'Aaron','CONFORMS','"AS THE LORD COMMANDED MOSES, so Aaron laid it up" — the one full stamp of the chapter'),
]
def B_manna():
    print('\n== B. THE MANNA — the law said, the world and the people did (Exodus 16)')
    for (sc,sv),spec,(rc,rv),who,verd,mark in MANNA:
        print('   spec 16:%-3d %s' % (sv, spec)); print('        HE: %s' % hebrew_first.verse_hebrew('Exod',sc,sv)[:600]); print('        EN: %s' % eng('Exod',sc,sv)[:150]); print('   run  16:%-3d [%s] %s — %s' % (rv, who, verd, mark)); print('        HE: %s' % hebrew_first.verse_hebrew('Exod',rc,rv)[:600]); print('        EN: %s' % eng('Exod',rc,rv)[:150])
    world=[r for r in MANNA if r[3].startswith('the world')]; people=[r for r in MANNA if 'people' in r[3] or r[3]=='Aaron']
    print('   steps: %d | the world performs in %d (every one conforms, marked "and it came to pass" or by the outcome itself) | people perform in %d: conform %d, depart %d (both departures sanctioned or rebuked in the text) | full stamps "as the LORD commanded Moses": 1 (16:34, Aaron\'s jar) | "as Moses bade": 1 (16:24)' % (len(MANNA), len(world), len(people), sum(1 for r in people if r[4]=='CONFORMS'), sum(1 for r in people if 'DEPARTS' in r[4])))
    print('   the unit note, 16:36: "%s" — a unit defined by a unit (sitting 4\'s second channel)' % eng('Exod',16,36))
    lord=c.execute("select group_concat(v.verse) from verses v where v.book='Exod' and v.chapter=16 and exists(select 1 from words w where w.verse_id=v.id and w.lemma like '%6680%') and exists(select 1 from words w where w.verse_id=v.id and w.lemma like 'k/834%') and exists(select 1 from words w where w.verse_id=v.id and w.lemma like '%3068%')").fetchone()[0]
    moses=c.execute("select group_concat(v.verse) from verses v where v.book='Exod' and v.chapter=16 and exists(select 1 from words w where w.verse_id=v.id and w.lemma like '%6680%') and exists(select 1 from words w where w.verse_id=v.id and w.lemma like 'k/834%') and not exists(select 1 from words w where w.verse_id=v.id and w.lemma like '%3068%')").fetchone()[0]
    which=c.execute("select group_concat(v.verse) from verses v where v.book='Exod' and v.chapter=16 and exists(select 1 from words w where w.verse_id=v.id and w.lemma like '%6680%') and not exists(select 1 from words w where w.verse_id=v.id and w.lemma like 'k/834%')").fetchone()[0]
    print("   Exodus 16: 'AS THE LORD commanded' (the full stamp) at verse %s; 'as Moses commanded' (a lesser stamp, Moses the commander) at verse %s; 'WHICH the LORD hath commanded' (a law heading, not a stamp) at verses %s" % (lord, moses, which))
# ------------------------------------------------------------------ C. used before made
def C_before_made():
    print('\n== C. PRESENT BEFORE ANY MAKING — the nouns of Genesis 1:2 and whether a making precedes them (HAND, with the database\'s lemmas)')
    ws=words('Gen',1,2); nouns=[(he,l) for he,l,m in ws if m.startswith('Nc')]
    MADE={'776':'created in 1:1 ("God created the heaven and the earth")','2822':'NEVER MADE in the Torah — named Night (1:5), divided from light (1:4); its making is stated outside the five books, Isaiah 45:7 "I form the light, and create darkness"','8415':'NEVER MADE — the deep is simply there; it recurs at the flood (7:11, 8:2)','4325':'NEVER MADE — the waters are divided (1:6-7), gathered (1:9) and named Seas (1:10), never created','7307':'the wind (spirit) of God — God\'s own, not a creature','6440':'face, surface — a relation word','8414':'unformed; a state','922':'void; a state'}
    GL={'776':'earth','8414':'unformed','922':'void','2822':'darkness','6440':'face','8415':'the deep','7307':'wind, spirit','430':'God','4325':'the waters'}
    for he,l in nouns: print('   %-12s ("%s") lemma %-5s %s' % (he, GL.get(l,'?'), l, MADE.get(l,'(a common noun)')))
    print('   used before made: 3 — darkness, the deep, the waters; filed beside sitting 1\'s forty forward namings and sitting 7\'s seven names used before given')
# ------------------------------------------------------------------ D. the teachers
def D_teachers():
    print('\n== D. THE TRADITION ON THE WITHHELD "GOOD" — Bereshit Rabbah 4:6, read whole, quoted live')
    d=json.load(open('Data/sefaria_export/Bereshit_Rabbah/en.json',encoding='utf-8')); t=d['text'] if isinstance(d,dict) else d
    s=re.sub(r'<[^>]+>','',t[3][5]); i=s.find('Why is'); print('   ' + s[i:i+1100])
    print('   the seventh day\'s missing seal: no reading found on the shelf today in Bereshit Rabbah 9-11 (its sections on the Sabbath\'s edges, 9:14 and 10:8, speak of the added hour, not the absent formula) — OPEN')
if __name__=='__main__':
    A_week(); B_manna(); C_before_made(); D_teachers()

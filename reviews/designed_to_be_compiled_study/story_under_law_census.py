#!/usr/bin/env python3
"""story_under_law_census.py — sitting 8 of the designed-to-be-compiled study: THE STORY UNDER THE LATER LAW (2026-10-06).
The owner's idea (2026-10-06): the law is loaded first, then the story runs; a thing used before its law is not an error
of order but a definition disclosed later. The test: take the forty links of sitting 1 where the text names a thing before
the chapter that defines it, and for every one that is an ACT in the story (or a run), ask whether the act matches the
later law — CONFORMS / PARTLY / CLASHES / CANNOT-TELL (HAND, with the reason). Eight famous cases outside the forty added.
The teachers of the idea read whole from the shelf and quoted live. Read-only. English is the JPS 1917 on the shelf."""
import json, re, os, collections
import importlib.util as _ilu, os as _os
_hf_spec=_ilu.spec_from_file_location('hebrew_first', _os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'hebrew_first.py')); hebrew_first=_ilu.module_from_spec(_hf_spec); _hf_spec.loader.exec_module(hebrew_first)
T=['Gen','Exod','Lev','Num','Deut']; EN={'Gen':'Genesis','Exod':'Exodus','Lev':'Leviticus','Num':'Numbers','Deut':'Deuteronomy'}
JPS={b:'genesis exodus leviticus numbers deuteronomy'.split()[i] for i,b in enumerate(T)}; _j={}
ENGLISH_NUMBERING={'Exod 20:24':'Exod 20:21'}   # the JPS 1917 numbers the Decalogue chapter differently; the verse is the same
def eng(ref):
    ref=ENGLISH_NUMBERING.get(ref,ref)
    m=re.match(r'(\w+) (\d+):(\d+)', ref); b,ch,v=m.group(1),int(m.group(2)),int(m.group(3))
    if b not in _j: dd=json.load(open('Data/tanakh_%s_jps1917_en.json'%JPS[b],encoding='utf-8')); _j[b]=dd['text'] if isinstance(dd,dict) else dd
    try: return re.sub(r'<[^>]+>','',_j[b][ch-1][v-1]).replace('threshing-floor','threshing floor').replace('’',"'").replace('—',' - ')
    except IndexError: return '(no English line)'
def name(ref): b=ref.split(' ')[0]; return ref.replace(b, EN[b],1)
# ------------------------------------------------------------------ the forty, judged (HAND)
# fields: n, link, story verse, law verse, kind, verdict, note
FORTY=[
 (1,'primeval -> temurah','Gen 14:20','Lev 27:30','STORY-ACT','CONFORMS',"Abram gives a tenth of all to a priest of God; Abel's firstlings (4:4) — the tithe and the firstling given as the law later says they are the LORD's; the law's recipient (the Levite, Numbers 18:21) differs"),
 (2,'primeval -> yovel','Gen 14:20','Lev 25:10','VIA','-','the same tithe reaching a second module through the first; not a second act'),
 (3,'primeval -> priesthood','Gen 14:18','Lev 21:1','STORY-ACT','CANNOT-TELL',"Melchizedek 'priest of God Most High': the office before Aaron's law; the later law gives Israel's priesthood to Aaron's line and never says no other priest exists (Jethro, Potiphera)"),
 (4,'primeval -> sanctions','Gen 15:2','Lev 20:20','WORD','-',"'I go childless' — the penalty's word in Abram's mouth; no act under the law"),
 (5,'primeval -> shemini','Gen 7:2','Lev 11:3','STORY-ACT','CONFORMS-BY-NAME',"Noah takes the CLEAN beasts by sevens; the text gives no list, so the match is to the word. Rashi on 7:2: those 'which will in future be permitted to Israel; we thus learn that Noah studied the Torah.' Zevachim 116a:9 asks the very question — were there pure and impure species in Noah's day? — and answers"),
 (6,'primeval -> offerings','Gen 8:20','Lev 1:14','STORY-ACT','PARTLY',"Abel's FAT (4:4) as Leviticus 3:16 says all fat is the LORD's — conforms; Noah's 'every clean fowl' is broader than Leviticus 1:14's turtledoves and pigeons. Zevachim 115b:18: 'before the Tabernacle was established, all animals were fit' — a different phase, not a breach"),
 (7,'primeval -> minchah','Gen 15:9','Lev 1:14','STORY-ACT','PARTLY',"Abraham's turtledove (tor) is Leviticus 1:14's bird exactly; his second bird is a gozal, a nestling, the general word for a young bird, which the tradition reads as the young pigeon — conforms with that reading; Cain's 'offering' (minchah) of fruit (4:3) is not Leviticus 2's fine flour, but the story's word is the general word for a gift (Jacob's present to Esau, 32:14), so it cannot be judged (sharpened from the Hebrew, 2026-10-07)"),
 (8,'primeval -> family','Gen 16:3','Deut 24:1','WORD','-',"the marriage formula 'to him as a wife'; a formula, not conduct under a rule"),
 (9,'mamre -> temurah','Gen 28:22','Lev 27:30','STORY-ACT','CONFORMS',"Jacob vows: 'of all that Thou shalt give me I will surely give the tenth unto Thee'"),
 (10,'mamre -> offerings','Gen 22:13','Lev 1:10','STORY-ACT','CONFORMS',"a ram, a male of the flock, offered up as a burnt offering; Jacob's sacrifice eaten with his kin (31:54) has the peace offering's shape — Zevachim 116a:13-20 debates whether the sons of Noah brought peace offerings at all"),
 (11,'mamre -> family','Gen 20:12','Lev 18:9','STORY-ACT','CLASHES',"'she is my sister, the daughter of my father' against Leviticus 18:9's ban on the father's daughter; and Abraham gives ALL to Isaac (25:5-6) though Ishmael was born first, against Deuteronomy 21:17's double portion. Rashi on 20:12: the paternal sister 'is permitted to be married to a descendant of Noah' — a different law before Sinai; Sanhedrin 91a (cited in the registry) reads the gifts as deeds in his lifetime"),
 (12,'family -> persons_poor_court','Gen 38:8','Deut 25:5','STORY-ACT','CONFORMS',"'go in unto thy brother's wife, and perform the duty of a husband's brother unto her, and raise up seed to thy brother' — the levirate's duty and purpose as Deuteronomy 25:5-6 states them. Bereshit Rabbah 85:5: 'Judah was the first to initiate the mitzva of levirate marriage'"),
 (13,'family -> zelophehad','Gen 48:6','Num 27:8','STORY-ACT','CANNOT-TELL',"Joseph's later sons 'called after the name of their brethren in their inheritance': an inheritance order is assumed; which order, the verse does not say"),
 (14,'family -> incense_shekel','Gen 23:15','Exod 30:13','WORD','-',"four hundred shekels 'current money with the merchant': the story names its own standard; a unit, not conduct"),
 (15,'family -> pesach','Gen 48:14','Deut 21:16','STORY-ACT','CLASHES',"Deuteronomy 21:15-17 speaks of two wives, one loved and one HATED (senuah), and forbids setting the loved one's son over the hated one's firstborn; Genesis 29:31 says in the same word that Leah was HATED (senuah), and her firstborn Reuben lost the birthright to Rachel's Joseph — the clash on the law's own word. Ephraim set before Manasseh (48:14-19) is not under this law, both being sons of one mother; it is the same pattern told again. The text gives the reason for Reuben's loss (49:4; 1 Chronicles 5:1) (sharpened from the Hebrew, 2026-10-07)"),
 (16,'joseph -> offerings','Gen 35:14','Deut 16:22','STORY-ACT','PARTLY',"Jacob's sacrifices at Beer-sheba (46:1) conform in kind; his libation on a PILLAR (35:14, 28:18) clashes with Deuteronomy 16:22's ban. Sifrei Devarim 146: 'the pillar was cherished by the Patriarchs but hateful to their descendants' — a law that changed sign"),
 (17,'joseph -> vestments','Gen 37:31','Exod 28:4','WORD','-',"the coat dipped in the goat's blood; the vestments law is the priests' garments; no act under it"),
 (18,'joseph -> mishpatim_2','Gen 34:12','Exod 22:15','STORY-ACT','CONFORMS',"Shechem: 'ask me never so much dowry and gift' for the girl he lay with — Exodus 22:15-16's remedy for the seducer: pay the bride-price and marry"),
 (19,'joseph -> mishpatim_3','Gen 44:10','Exod 22:2','STORY-ACT','CONFORMS',"the brothers offer death for the thief and slavery for all (44:9); the steward answers 'he with whom it is found shall be my bondman; and ye shall be blameless' — the thief alone, enslaved not killed, as Exodus 22:2 sells the thief who cannot pay"),
 (20,'exodus_story -> negaim','Exod 4:6','Lev 13:2','WORD','-',"'leprous, as white as snow' — the sign's whiteness; no act under the law"),
 (21,'exodus_story -> offerings','Exod 18:12','Lev 3:1','STORY-ACT','CONFORMS',"Jethro's burnt offering and sacrifices, eaten with Aaron and the elders 'before God'; Moses' 'sacrifices and burnt-offerings' (10:25) — the two kinds. Zevachim 116a:18-20 reads 10:25 and asks whether Jethro came before or after Sinai"),
 (22,'exodus_story -> pesach','Exod 12:29','Exod 13:15','LAW-CITES-STORY','-',"every firstborn struck before the firstborn's law; the law gives the event as its own reason (13:15 'when Pharaoh hardened himself ... the LORD slew all the firstborn ... therefore I sacrifice')"),
 (23,'pesach -> moadim','Exod 13:10','Lev 23:5','LAW-NAMES-LAW','-',"a law naming a later law's term ('its season')"),
 (24,'ordinances -> offerings','Exod 20:24','Lev 1:3','LAW-NAMES-LAW','-',"the altar law names burnt and peace offerings before Leviticus 1 and 3"),
 (25,'erection -> priesthood','Exod 40:23','Lev 24:6','RUN-ACT','CONFORMS',"Moses sets the bread in order (40:23) and lights the lamps (40:25) before Leviticus 24 states their law; both verses carry 'as the LORD commanded Moses' — stamped"),
 (26,'erection -> minchah','Exod 40:29','Lev 2:1','RUN-ACT','CONFORMS',"the burnt offering and the meal offering on the altar; its spec is 29:38-42; stamped 'as the LORD commanded Moses'"),
 (27,'erection -> offerings','Exod 24:5','Lev 1:3','RUN-ACT','PARTLY',"24:5's bulls as burnt and peace offerings conform in kind; 32:6's offerings before the calf use the law's forms for an idol — the sin the text condemns"),
 (28,'sanctuary_build -> offerings','Exod 38:1','Lev 1:3','WORD','-',"'the altar of burnt-offering': the run names the altar by its use; a name"),
 (29,'incense_shekel -> yoma','Exod 30:10','Lev 16:18','LAW-NAMES-LAW','-',"'once in the year' names the Day before Leviticus 16"),
 (30,'incense_shekel -> chatat','Exod 29:12','Lev 4:7','RUN-ACT','CLASHES',"the installation bull 'a sin-offering' (29:14) with its blood on the OUTER altar's horns against Leviticus 4:7's inner horns — recorded at sitting 2 (the eighth day's calf repeats it); the tradition's reading of the installation as a one-time rite not read today — OPEN"),
 (31,'incense_shekel -> minchah','Exod 29:41','Lev 2:4','LAW-NAMES-LAW','-','law naming a later law'),
 (32,'incense_shekel -> offerings','Exod 29:18','Lev 1:3','LAW-NAMES-LAW','-','law naming a later law'),
 (33,'vayikra5 -> yovel','Lev 5:15','Lev 27:25','LAW-NAMES-LAW','-','law naming a later law'),
 (34,'vayikra5 -> tzav','Lev 5:15','Lev 7:1','LAW-NAMES-LAW','-','law naming a later law'),
 (35,'negaim -> yovel','Lev 14:34','Lev 25:10','LAW-NAMES-LAW','-','law naming a later law'),
 (36,'naso -> chukat','Num 5:2','Num 19:11','LAW-NAMES-LAW','-','law naming a later law'),
 (37,'beha -> chukat','Num 8:7','Num 19:9','LAW-NAMES-LAW','-','law naming a later law'),
 (38,'shelach -> korach','Num 15:20','Num 18:8','LAW-NAMES-LAW','-','law naming a later law'),
 (39,'korach -> zelophehad','Num 18:20','Num 27:8','LAW-NAMES-LAW','-','law naming a later law'),
 (40,'second_census -> zelophehad','Num 26:33','Num 27:1','RECORD','-',"the daughters' census row stands before their plea and the law it produces — data before the law that uses it"),
]
OUTSIDE=[
 ('O1','Jacob marries two sisters','Gen 29:28','Lev 18:18','STORY-ACT','CLASHES',"unmarked by the text. Ramban on Leviticus 18:25, read from the shelf: Jacob 'married them only outside the Land,' and Rachel died 'on the way when they started coming into the Land' — the law of the land binds in the land"),
 ('O2','Amram marries his aunt','Exod 6:20','Lev 18:12','STORY-ACT','CLASHES',"unmarked by the text; the tradition's 'before the law was given' not read today — OPEN"),
 ('O3','Judah and Tamar','Gen 38:26','Lev 18:15','STORY-ACT','CLASHES',"the father-in-law, where Deuteronomy 25:5 gives the duty to the brother; the text marks it: 'she is more righteous than I' and 'he knew her again no more' (38:26). Bereshit Rabbah 85:5 reads the levirate's start here"),
 ('O4','Reuben and Bilhah','Gen 35:22','Lev 18:8','STORY-ACT','CLASHES',"the law's word is the father's WIFE (eshet avikha); the story's is the father's CONCUBINE (pilegesh aviv) — not the same word; the match is supplied by the text's own judgment, 49:4 'thou wentest up to thy father's bed' (sharpened from the Hebrew, 2026-10-07)"),
 ('O5',"Jacob's pillars",'Gen 28:18','Deut 16:22','STORY-ACT','CLASHES',"Sifrei Devarim 146: cherished by the Patriarchs, hateful to their descendants — the law changed sign between the fathers and the sons"),
 ('O6',"Abraham's five animals",'Gen 15:9','Lev 1:2','STORY-ACT','CONFORMS',"a heifer (of the herd), a she-goat and a ram (of the flock), a turtledove — four of the law's species exactly; the fifth, a gozal, is the general word for a nestling, read by the tradition as the young pigeon (sharpened from the Hebrew, 2026-10-07)"),
 ('O7','The Sabbath before Sinai','Exod 16:23','Exod 20:8','STORY-ACT','CONFORMS',"the double portion, the rest, 'let no man go out of his place' — the law kept before it is spoken at Sinai"),
 ('O8','The sale of Joseph','Gen 37:28','Exod 21:16','STORY-ACT','CLASHES',"'he that stealeth a man, and selleth him ... shall surely be put to death'; condemned by the text itself (42:21-22; 50:17)"),
]
def rows(title, rows_):
    print('== %s' % title)
    for r in rows_:
        n,link,sv,lv,kind,verd,note=r
        print('%-4s %-32s %-14s | %-14s | %-16s | %-16s' % (str(n), link, name(sv), name(lv), kind, verd))
        def _he(ref):
            m=re.match(r'(\w+) (\d+):(\d+)', ref); return hebrew_first.verse_hebrew(m.group(1),int(m.group(2)),int(m.group(3)))[:600]
        print('        story HE: %s' % _he(sv)); print('        story EN: %s' % eng(sv)[:170]); print('        law   HE: %s' % _he(lv)); print('        law   EN: %s' % eng(lv)[:170]); print('        note:  %s' % note)
    kinds=collections.Counter(r[4] for r in rows_); acts=[r for r in rows_ if r[4] in ('STORY-ACT','RUN-ACT')]
    verd=collections.Counter(r[5] for r in acts)
    print('   kinds: %s' % dict(kinds)); print('   acts: %d — verdicts: %s' % (len(acts), dict(verd)))
    return kinds, verd, len(acts)
def teachers():
    print('\n== THE TEACHERS OF THE IDEA, read whole from the shelf (quoted live; the whole rows are in the files named)')
    clean=lambda x: re.sub(r'[\u0590-\u05ff][\u0590-\u05ff\s\u0591-\u05c7\-]*', '', re.sub(r'<[^>]+>','',x)).strip() if isinstance(x,str) else ''   # the Hebrew lemma the export leads with is dropped; the English gloss follows it
    def load(b): d=json.load(open('Data/sefaria_export/%s/en.json'%b,encoding='utf-8')); return d['text'] if isinstance(d,dict) else d
    y=load('Yoma'); print('   Yoma 28b:9:', clean(y[55][8])[:420]); print('   Yoma 28b:10:', clean(y[55][9])[:300])
    k=load('Kiddushin'); print('   Kiddushin 82a:10:', clean(k[162][9])[-330:])
    br=load('Bereshit_Rabbah'); s=clean(br[0][0]); i=s.find('looked'); print('   Bereshit Rabbah 1:1:', s[i-150:i+120])
    r=load('Rashi_on_Genesis'); print('   Rashi on Genesis 7:2:', clean(r[6][1][0])[:200]); print('   Rashi on Genesis 20:12:', clean(r[19][11][0])[:260])
    z=load('Zevachim'); dz=lambda d,s: z[2+2*(d-2)+(1 if s=='b' else 0)]
    print('   Zevachim 115b:18:', clean(dz(115,'b')[17])[:330]); print('   Zevachim 116a:9:', clean(dz(116,'a')[8])[:420]); print('   Zevachim 116a:13:', clean(dz(116,'a')[12])[:300])
    sd=load('Sifrei_Devarim'); p=sd[145]; txt=' '.join(clean(x) for x in (p if isinstance(p,list) else [p])); print('   Sifrei Devarim 146:', re.sub(r'\s+',' ',txt)[:420])
    print('   Bereshit Rabbah 85:5:', clean(br[84][4])[:220])
    rm=json.load(open('Data/sefaria_export/Ramban_on_Leviticus/en.json',encoding='utf-8'))['text']
    found=False
    for key,val in (rm.items() if isinstance(rm,dict) else []):
        try:
            seg=val[17][24]; segs=seg if isinstance(seg,list) else [seg]
            for s_ in segs:
                s_=clean(s_)
                if re.search(r'sisters', s_):
                    i=s_.find('sisters'); print('   Ramban on Leviticus 18:25 (the sisters sentence):', s_[max(0,i-900):i+400]); found=True
        except Exception: pass
    if not found: print('   Ramban on Leviticus 18:25: not reached in the export\'s structure today — OPEN')
if __name__=='__main__':
    print('THE STORY UNDER THE LATER LAW — the forty of sitting 1, judged one by one (HAND); then eight famous cases outside the forty\n')
    k1,v1,a1=rows('A. THE FORTY', FORTY); print(); k2,v2,a2=rows('B. EIGHT CASES OUTSIDE THE FORTY', OUTSIDE); teachers()

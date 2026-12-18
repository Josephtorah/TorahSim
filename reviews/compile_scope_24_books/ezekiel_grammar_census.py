#!/usr/bin/env python3
"""ezekiel_grammar_census.py — sitting 9's grammar census (reviews/designed_to_be_compiled_study/grammar_census.py, 2026-10-06)
run over EZEKIEL on the owner's word (2026-10-17: "run the grammar census over ezekiel 40-48"). Read-only over Data/tanakh.sqlite.
The measure is sitting 9's, copied verbatim: per verse, narr = the story verb 'and then he did' (wayyiqtol, OSHB conjugation code w);
cmd = a second-person command (imperfect i, weqatal q, imperative v, jussive j); rule = a third-person 'he shall' (i, q, j); perf3 =
a third-person perfect. A chapter is called STORY when narr > cmd+rule, else LAW. Two counts added for this run, labeled as ours:
first = a first-person 'I will' (person 1, i or q) — the prophecy's voice; cond = the verse carries a conditional particle
(אם / im / "if", Strong's 518, or כי / ki / "when, for", 3588) — case law's hinge. The Torah is recomputed by the same code as the
baseline. Run from the repo root (hebrew_first.py opens Data/tanakh.sqlite by a relative path)."""
import sqlite3, re, collections, os, sys
_ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
sys.path.insert(0, os.path.join(_ROOT,'reviews','designed_to_be_compiled_study'))
import hebrew_first as HF
c=sqlite3.connect('file:%s?mode=ro'%os.path.join(_ROOT,'Data','tanakh.sqlite'), uri=True)
T=['Gen','Exod','Lev','Num','Deut']; EN={'Gen':'Genesis','Exod':'Exodus','Lev':'Leviticus','Num':'Numbers','Deut':'Deuteronomy','Ezek':'Ezekiel'}
BOOKS=T+['Ezek']
V={}; W=collections.defaultdict(list)
for vid,b,ch,v in c.execute("select id,book,chapter,verse from verses where book in (%s)"%','.join("'%s'"%b for b in BOOKS)): V[vid]=(b,ch,v)
for vid,idx,he,lem,mo in c.execute("select verse_id,idx,he,lemma,morph from words where verse_id in (select id from verses where book in (%s)) order by verse_id,idx"%','.join("'%s'"%b for b in BOOKS)):
    if vid in V: W[vid].append((idx,he,lem or '',mo or ''))
def base(l): return re.sub(r'\s*[a-z]$','',l.split('/')[-1]).strip()
def core(mo):
    parts=[p[1:] if p.startswith('H') else p for p in mo.split('/')]
    for p in parts:
        if p.startswith('V'): return p
    return parts[-1]
def forms(ws):
    f=collections.Counter()
    for w in ws:
        m=core(w[3])
        if m.startswith('V') and len(m)>=4:
            conj,person=m[2],m[3]
            if conj=='w': f['narr']+=1
            if person=='2' and conj in 'iqvj': f['cmd']+=1
            if conj=='a' and person not in '123': f['inf_abs']+=1
            if person=='3' and conj in 'iqj': f['rule']+=1
            if person=='3' and conj=='p': f['perf3']+=1
            if person=='1' and conj in 'iq': f['first']+=1          # ours: the 'I will' of prophecy
        if base(w[2]) in ('518','3588'): f['cond_words']+=1
    if f['inf_abs'] and not f['narr']: f['cmd']+=f['inf_abs']
    return f
# sitting 9's hand labels for the Torah, verbatim
LABEL={}
def lab(book,label,chapters):
    for ch in chapters: LABEL[(book,ch)]=label
lab('Gen','STORY',range(1,51)); lab('Gen','MIXED',[9,17]); lab('Gen','SONG',[49])
lab('Exod','STORY',list(range(1,12))+[14,17,18,19,24,32,33,36,37,38,39]); lab('Exod','MIXED',[12,13,16,34,35,40]); lab('Exod','SONG',[15]); lab('Exod','LAW',[20,21,22,23]+list(range(25,32)))
lab('Lev','LAW',list(range(1,8))+list(range(11,24))+[25,26,27]); lab('Lev','STORY',[8,9]); lab('Lev','MIXED',[10,24])
lab('Num','LIST',[1,2,7,26,33]); lab('Num','MIXED',[3,8,9,10,27,31]); lab('Num','LAW',[4,5,6,15,18,19,28,29,30,34,35,36]); lab('Num','STORY',[11,12,13,14,16,17,20,21,22,25,32]); lab('Num','SONG',[23,24])
lab('Deut','SPEECH',list(range(1,12))+[27,28,29,30]); lab('Deut','LAW',range(12,27)); lab('Deut','STORY',[31,34]); lab('Deut','SONG',[32,33])
# OUR hand labels for Ezekiel, from the Hebrew (2026-10-17): 1-39 the prophecies (speech, 'thus says the LORD'), with the vision
# chapters marked; 40-48 the temple vision — the guide's tour told as story, the rules as law, the portions as a list
lab('Ezek','PROPHECY',range(1,40)); lab('Ezek','VISION',[1,8,9,10,11]); lab('Ezek','MIXED',[3,24,33,37])
lab('Ezek','VISION',[40,41,42]); lab('Ezek','MIXED',[43,47]); lab('Ezek','LAW',[44,45,46]); lab('Ezek','LIST',[48])
CH=collections.defaultdict(collections.Counter); VERSES=collections.defaultdict(list)
for vid,ws in W.items():
    b,ch,v=V[vid]; f=forms(ws); CH[(b,ch)].update(f); CH[(b,ch)]['words']+=len(ws); CH[(b,ch)]['verses']+=1; VERSES[(b,ch)].append((v,f,ws))
def call(f): return 'STORY' if f['narr'] > f['cmd']+f['rule'] else 'LAW'
def rate(f,k): return 100.0*f[k]/f['words'] if f['words'] else 0.0
print('== A. EZEKIEL BY CHAPTER — sitting 9\'s counts, our label, the grammar\'s call (narr=story verb, cmd=you shall, rule=he shall, first=I will)')
print('   %-9s %-9s %6s %5s %5s %5s %5s %6s  %-5s %s' % ('chapter','label','words','narr','cmd','rule','first','perf3','call',''))
for ch in range(1,49):
    f=CH[('Ezek',ch)]; L=LABEL[('Ezek',ch)]; g=call(f)
    print('   %-9s %-9s %6d %5d %5d %5d %5d %6d  %-5s %s' % ('Ezek %d'%ch, L, f['words'], f['narr'], f['cmd'], f['rule'], f['first'], f['perf3'], g, '<- 40-48' if ch>=40 else ''))
print()
print('== B. PER LABEL, VERBS PER HUNDRED WORDS — the Torah (sitting 9\'s labels, recomputed) against Ezekiel (our labels)')
byL=collections.defaultdict(collections.Counter)
for (b,ch),f in CH.items(): byL[('Torah' if b in T else 'Ezek 1-39' if ch<40 else 'Ezek 40-48', LABEL[(b,ch)])].update(f)
print('   %-11s %-9s %6s %7s %7s %7s %7s %7s' % ('text','label','words','narr','cmd','rule','cmd+rule','first'))
for (txt,L),f in sorted(byL.items()):
    print('   %-11s %-9s %6d %7.1f %7.1f %7.1f %7.1f %7.1f' % (txt,L,f['words'],rate(f,'narr'),rate(f,'cmd'),rate(f,'rule'),rate(f,'cmd')+rate(f,'rule'),rate(f,'first')))
print()
print('== C. THE CLOSEST TORAH ANALOGS — the offerings law (Leviticus 1-7, Numbers 28-29) and the sanctuary spec (Exodus 25-31) against Ezekiel 43-46, per hundred words')
def block(name, keys):
    f=collections.Counter()
    for k in keys: f.update(CH[k])
    print('   %-28s %6d %7.1f %7.1f %7.1f %7.1f %7.1f' % (name,f['words'],rate(f,'narr'),rate(f,'cmd'),rate(f,'rule'),rate(f,'cmd')+rate(f,'rule'),rate(f,'first')))
print('   %-28s %6s %7s %7s %7s %7s %7s' % ('block','words','narr','cmd','rule','cmd+rule','first'))
block('Leviticus 1-7 (offerings)', [('Lev',i) for i in range(1,8)]); block('Numbers 28-29 (the calendar)', [('Num',28),('Num',29)])
block('Exodus 25-31 (the spec)', [('Exod',i) for i in range(25,32)]); block('Exodus 35-40 (the build)', [('Exod',i) for i in range(35,41)])
block('Ezekiel 40-42 (the tour)', [('Ezek',i) for i in (40,41,42)]); block('Ezekiel 43-46 (the rules)', [('Ezek',i) for i in (43,44,45,46)])
block('Ezekiel 47-48 (the land)', [('Ezek',47),('Ezek',48)]); block('Ezekiel 1-39 (prophecy)', [('Ezek',i) for i in range(1,40)])
block('Torah LAW chapters', [k for k,L in LABEL.items() if k[0] in T and L=='LAW']); block('Torah STORY chapters', [k for k,L in LABEL.items() if k[0] in T and L=='STORY'])
block('Deuteronomy SPEECH chapters', [k for k,L in LABEL.items() if k[0]=='Deut' and L=='SPEECH'])
print()
print('== D. EZEKIEL 40-48 VERSE BY VERSE — the law verses (cmd or rule), split CASE (a conditional particle in the verse) / BARE; the seams (a story verb beside a law verb) and their frames')
FRAME_LEMMAS={'559','1696'}   # אמר amar "say", דבר dibber "speak" — the frame verbs ('and he said to me', 'saying')
tot=collections.Counter()
for ch in range(40,49):
    cs=collections.Counter(); seams=[]
    for v,f,ws in sorted(VERSES[('Ezek',ch)]):
        law=f['cmd']+f['rule']>0
        if law: cs['law']+=1; cs['case' if f['cond_words'] else 'bare']+=1
        if f['narr'] and law:
            framed=any(base(w[2]) in FRAME_LEMMAS and core(w[3]).startswith('V') for w in ws)
            cs['seam']+=1; cs['framed']+=framed; seams.append('%d%s'%(v,'' if framed else '*'))
        if f['narr'] and not law: cs['story_only']+=1
        if not f['narr'] and not law: cs['no_verb_kind']+=1
    tot.update(cs)
    print('   Ezek %d: verses %d | law verses %d (case %d, bare %d) | story-only %d | neither %d | seams %d (framed %d): %s' % (ch, CH[('Ezek',ch)]['verses'], cs['law'], cs['case'], cs['bare'], cs['story_only'], cs['no_verb_kind'], cs['seam'], cs['framed'], ' '.join(seams) or '-'))
print('   40-48 TOTAL: law verses %d (case %d, bare %d) | story-only %d | neither %d | seams %d (framed %d; * = unframed)' % (tot['law'],tot['case'],tot['bare'],tot['story_only'],tot['no_verb_kind'],tot['seam'],tot['framed']))
print()
print('== E. THE HEBREW FIRST — one verse of each kind, every word glossed (the English renderings in the report are ours; no English edition of Ezekiel on the shelf)')
for ch,v,why in [(40,5,'the tour — the guide measures'),(43,18,'the altar law begins — the frame'),(44,22,'a priestly rule — bare'),(45,20,'a rule with its condition'),(46,6,'the new-moon offering — against Numbers 28:11'),(47,13,'the land — the list begins'),(48,1,'the portions')]:
    f=forms([w for w in W[[k for k,val in V.items() if val==('Ezek',ch,v)][0]]])
    print('--- Ezekiel %d:%d (%s): narr %d cmd %d rule %d first %d cond %d' % (ch,v,why,f['narr'],f['cmd'],f['rule'],f['first'],f['cond_words']))
    print('   '+HF.verse_hebrew('Ezek',ch,v))

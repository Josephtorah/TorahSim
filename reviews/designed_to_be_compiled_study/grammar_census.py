#!/usr/bin/env python3
"""grammar_census.py — sitting 9 of the designed-to-be-compiled study: LAW GRAMMAR AND STORY GRAMMAR (2026-10-06).
The public site: "Story grammar serves story; law grammar serves law; they never confuse. Case law branches; absolute commands
stand unbranched." Four counts, read-only over Data/tanakh.sqlite (every word's grammar tag), with a HAND label per chapter
(LAW / STORY / MIXED / SPEECH / SONG / LIST), and the tradition's own law map — the verses Maimonides' Sefer HaMitzvot cites
for the 613 commandments (Data/sefaria_export/Sefer_HaMitzvot/en.json) — as an independent check. English: the JPS 1917 on the shelf."""
import sqlite3, re, json, collections
T=['Gen','Exod','Lev','Num','Deut']; EN={'Gen':'Genesis','Exod':'Exodus','Lev':'Leviticus','Num':'Numbers','Deut':'Deuteronomy'}; CODE={v:k for k,v in EN.items()}
c=sqlite3.connect('file:Data/tanakh.sqlite?mode=ro', uri=True)
V={}; W=collections.defaultdict(list)
for vid,b,ch,v in c.execute("select id,book,chapter,verse from verses where book in ('Gen','Exod','Lev','Num','Deut')"): V[vid]=(b,ch,v)
for vid,idx,he,lem,mo in c.execute("select verse_id,idx,he,lemma,morph from words where verse_id in (select id from verses where book in ('Gen','Exod','Lev','Num','Deut')) order by verse_id,idx"):
    if vid in V: W[vid].append((idx,he,lem or '',mo or ''))
def base(l): return re.sub(r'\s*[a-z]$','',l.split('/')[-1]).strip()
def pref(l): return ''.join(l.split('/')[:-1]) if '/' in l else ''
def core(mo):
    """the verb's own tag: OSHB writes an attached pronoun as a second segment ('HVqw3ms/Sp3ms' = and-he-called-him), so take the segment that is the verb"""
    parts=[p[1:] if p.startswith('H') else p for p in mo.split('/')]
    for p in parts:
        if p.startswith('V'): return p
    return parts[-1]
def forms(ws):
    """the verb forms of a verse: narr = 'and then he did' (wayyiqtol, code w); cmd = second-person command (imperfect i, weqatal q, imperative v);
    rule = third-person 'he shall' (imperfect i, weqatal q, jussive j); perf3 = third-person perfect ('a man has...')."""
    f=collections.Counter()
    for w in ws:
        m=core(w[3])
        if m.startswith('V') and len(m)>=4:
            conj,person=m[2],m[3]
            if conj=='w': f['narr']+=1
            if person=='2' and conj in 'iqvj': f['cmd']+=1          # 'you shall', 'do', 'do not' (the jussive carries the prohibition)
            if conj=='a' and person not in '123': f['inf_abs']+=1   # the infinitive absolute: 'Remember', 'Honour' in the Decalogue
            if person=='3' and conj in 'iqj': f['rule']+=1
            if person=='3' and conj=='p': f['perf3']+=1
    if f['inf_abs'] and not f['narr']: f['cmd']+=f['inf_abs']   # an infinitive absolute in a verse with no story verb is a command
    return f
JPS={b:'genesis exodus leviticus numbers deuteronomy'.split()[i] for i,b in enumerate(T)}; _j={}
def eng(b,ch,v):
    if b=='Exod' and ch==20 and v>=18: v=v-3   # the JPS 1917 counts the Decalogue as fourteen verses
    if b not in _j: dd=json.load(open('Data/tanakh_%s_jps1917_en.json'%JPS[b],encoding='utf-8')); _j[b]=dd['text'] if isinstance(dd,dict) else dd
    try: return re.sub(r'<[^>]+>','',_j[b][ch-1][v-1]).replace('’',"'").replace('—',' - ')
    except IndexError: return '(no English line)'
def ref(b,ch,v): return '%s %d:%d' % (EN[b],ch,v)
# ---------------------------------------------------------------- the HAND labels, one per chapter
LABEL={}
def lab(book, label, chapters):
    for ch in chapters: LABEL[(book,ch)]=label
lab('Gen','STORY',range(1,51)); lab('Gen','MIXED',[9,17]); lab('Gen','SONG',[49])
lab('Exod','STORY',list(range(1,12))+[14,17,18,19,24,32,33,36,37,38,39]); lab('Exod','MIXED',[12,13,16,34,35,40]); lab('Exod','SONG',[15]); lab('Exod','LAW',[20,21,22,23]+list(range(25,32)))
lab('Lev','LAW',list(range(1,8))+list(range(11,24))+[25,26,27]); lab('Lev','STORY',[8,9]); lab('Lev','MIXED',[10,24])
lab('Num','LIST',[1,2,7,26,33]); lab('Num','MIXED',[3,8,9,10,27,31]); lab('Num','LAW',[4,5,6,15,18,19,28,29,30,34,35,36]); lab('Num','STORY',[11,12,13,14,16,17,20,21,22,25,32]); lab('Num','SONG',[23,24])
lab('Deut','SPEECH',list(range(1,12))+[27,28,29,30]); lab('Deut','LAW',range(12,27)); lab('Deut','STORY',[31,34]); lab('Deut','SONG',[32,33])
assert len(LABEL)==187, len(LABEL)
# ---------------------------------------------------------------- A. chapters
def A_chapters():
    print('== A. THE CHAPTERS — story verbs against law verbs, with the HAND label and the grammar\'s own call')
    CH=collections.defaultdict(collections.Counter)
    for vid,ws in W.items(): b,ch,v=V[vid]; CH[(b,ch)].update(forms(ws)); CH[(b,ch)]['words']+=len(ws); CH[(b,ch)]['verses']+=1
    def call(f): return 'STORY' if f['narr'] > f['cmd']+f['rule'] else 'LAW'
    agree=collections.Counter(); dis=[]
    print('   %-10s %-6s %5s %5s %5s %5s  %s' % ('chapter','label','narr','cmd','rule','perf3','grammar says'))
    for (b,ch),f in sorted(CH.items(), key=lambda x:(T.index(x[0][0]),x[0][1])):
        L=LABEL[(b,ch)]; g=call(f)
        if L in ('LAW','STORY'):
            agree[(L, g==L)]+=1
            if g!=L: dis.append((b,ch,L,g,f))
        print('   %-10s %-6s %5d %5d %5d %5d  %s%s' % ('%s %d'%(EN[b][:4],ch), L, f['narr'], f['cmd'], f['rule'], f['perf3'], g, '' if L not in ('LAW','STORY') or g==L else '   <- DISAGREES'))
    law_ok=agree[('LAW',True)]; law_n=law_ok+agree[('LAW',False)]; st_ok=agree[('STORY',True)]; st_n=st_ok+agree[('STORY',False)]
    print('   LAW chapters: %d of %d called LAW by the grammar | STORY chapters: %d of %d called STORY | disagreements: %s' % (law_ok,law_n,st_ok,st_n, ['%s %d (%s -> %s)'%(EN[b][:4],ch,L,g) for b,ch,L,g,f in dis]))
    byL=collections.defaultdict(collections.Counter)
    for k,f in CH.items(): byL[LABEL[k]].update(f)
    print('   per label, verbs per hundred words: ' + '; '.join('%s narr %.1f cmd %.1f rule %.1f' % (L, 100.0*f['narr']/f['words'], 100.0*f['cmd']/f['words'], 100.0*f['rule']/f['words']) for L,f in sorted(byL.items())))
    return CH, dis
# ---------------------------------------------------------------- B. verses that mix the two grammars
def B_mixes():
    print('\n== B. "THEY NEVER CONFUSE" — verses carrying both a story verb and a law verb')
    mixed=[]; frames=0; other=[]
    for vid,ws in W.items():
        f=forms(ws)
        if f['narr'] and (f['cmd'] or f['rule']):
            saying=any(base(w[2])=='559' and core(w[3])=='Vqc' and pref(w[2]).startswith('l') for w in ws)   # "saying" (the infinitive le'mor)
            spoke=any(base(w[2]) in ('1696','559','7121','6680') and core(w[3])[:3] in ('Vpw','Vqw') for w in ws)   # "and he spoke / said / called / commanded"
            mixed.append(vid)
            if saying or spoke: frames+=1
            else: other.append(vid)
    print('   verses with both: %d of %d | with a speech frame ("and he said / spoke ... saying"): %d | without a frame: %d' % (len(mixed), len(V), frames, len(other)))
    byL=collections.Counter(LABEL[(V[k][0],V[k][1])] for k in other); print('   the frameless mixes by the chapter\'s label:', dict(byL))
    print('   twelve frameless mixes, read:')
    for vid in sorted(other, key=lambda k:(T.index(V[k][0]),V[k][1],V[k][2]))[:12]: b,ch,v=V[vid]; print('     %-18s %s' % (ref(b,ch,v), eng(b,ch,v)[:150]))
    return len(mixed), frames, len(other)
# ---------------------------------------------------------------- C. the tradition's law map
def C_mitzvot():
    print('\n== C. THE TRADITION\'S OWN LAW MAP — the verses Sefer HaMitzvot cites for the commandments, and their grammar')
    d=json.load(open('Data/sefaria_export/Sefer_HaMitzvot/en.json',encoding='utf-8')); t=d['text'] if isinstance(d,dict) else d
    anchors=[]; allrefs=set(); n_cmd=0
    for sec in ('Positive Commandments','Negative Commandments'):
        entries=t[sec]
        for e in entries:
            s=json.dumps(e); refs=re.findall(r'(Genesis|Exodus|Leviticus|Numbers|Deuteronomy) (\d+):(\d+)', s)
            n_cmd+=1
            if refs: anchors.append((CODE[refs[0][0]], int(refs[0][1]), int(refs[0][2]))); allrefs.update((CODE[r[0]],int(r[1]),int(r[2])) for r in refs)
    anc=set(anchors)
    print('   commandments: %d | with a Torah verse cited: %d | distinct anchor verses (the first cited): %d | all distinct Torah verses cited: %d' % (n_cmd, len(anchors), len(anc), len(allrefs)))
    print('   anchors by book:', dict(collections.Counter(EN[a[0]] for a in anc)))
    inv={v:k for k,v in V.items()}
    g=collections.Counter(); narr_only=[]
    for a in anc:
        vid=inv.get(a)
        if not vid: g['not in the five books\' verse table']+=1; continue
        f=forms(W[vid])
        if f['cmd'] or f['rule']: g['law grammar (a command or a "he shall")']+=1
        elif f['narr']: g['story grammar only']+=1; narr_only.append(vid)
        else: g['no finite verb of either kind']+=1
    print('   grammar of the anchor verses:', dict(g))
    print('   the anchors with story grammar only — law the tradition reads out of a told act:')
    for vid in sorted(narr_only, key=lambda k:(T.index(V[k][0]),V[k][1],V[k][2])): b,ch,v=V[vid]; print('     %-18s %s' % (ref(b,ch,v), eng(b,ch,v)[:140]))
    byL=collections.Counter(LABEL[(a[0],a[1])] for a in anc if a in inv); print('   anchors by the chapter\'s HAND label:', dict(byL))
    return n_cmd, len(anc), g, byL
# ---------------------------------------------------------------- D. branching
def D_branching():
    print('\n== D. CASE LAW BRANCHES, ABSOLUTE COMMANDS DO NOT — per LAW chapter, verses opening a case ("if / when" + a third-person verb) against verses with a bare second-person command')
    print('   %-10s %6s %6s' % ('chapter','cases','bare'))
    tot=collections.Counter(); rows=[]
    for (b,ch),L in sorted(LABEL.items(), key=lambda x:(T.index(x[0][0]),x[0][1])):
        if L!='LAW': continue
        cases=bare=0
        for vid,ws in W.items():
            if V[vid][0]!=b or V[vid][1]!=ch: continue
            f=forms(ws); lem=[base(w[2]) for w in ws]
            if ('3588' in lem or '518' in lem) and (f['perf3'] or f['rule']): cases+=1
            elif f['cmd'] and not ('3588' in lem or '518' in lem): bare+=1
        rows.append((b,ch,cases,bare)); tot['cases']+=cases; tot['bare']+=bare
        print('   %-10s %6d %6d' % ('%s %d'%(EN[b][:4],ch), cases, bare))
    print('   all LAW chapters: case verses %d, bare-command verses %d' % (tot['cases'], tot['bare']))
    return rows
if __name__=='__main__':
    A=A_chapters(); B=B_mixes(); C=C_mitzvot(); Dd=D_branching()

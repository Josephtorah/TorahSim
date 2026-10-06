#!/usr/bin/env python3
"""time_census.py — sitting 6 of the designed-to-be-compiled study: THE CLOCK (2026-10-05).
Read-only. Nine counts over Data/tanakh.sqlite (the Torah's own words), the calendar registry,
the tape's source and the one database. Habit under test: time is COUNTED in the text and SIZED
outside it. English quotes are the JPS 1917 translation on the shelf."""
import sqlite3, re, json, yaml, collections, sys
T=['Gen','Exod','Lev','Num','Deut']; EN={'Gen':'Genesis','Exod':'Exodus','Lev':'Leviticus','Num':'Numbers','Deut':'Deuteronomy'}
JPS={b:'genesis exodus leviticus numbers deuteronomy'.split()[i] for i,b in enumerate(T)}
c=sqlite3.connect('file:Data/tanakh.sqlite?mode=ro', uri=True)
_jps={}
def eng(b,ch,v):
    if b not in _jps:
        d=json.load(open('Data/tanakh_%s_jps1917_en.json'%JPS[b],encoding='utf-8')); _jps[b]=d['text'] if isinstance(d,dict) else d
    try: return re.sub(r'<[^>]+>','',_jps[b][ch-1][v-1]).replace('’',"'").replace('—',' - ')
    except Exception: return '?'
def ref(b,ch,v): return '%s %d:%d' % (EN[b],ch,v)
# ---- the verses and their words
V={}; W=collections.defaultdict(list)
for vid,b,ch,v in c.execute("select id,book,chapter,verse from verses where book in ('Gen','Exod','Lev','Num','Deut')"): V[vid]=(b,ch,v)
for vid,idx,he,lem,mo in c.execute("select verse_id,idx,he,lemma,morph from words where verse_id in (select id from verses where book in ('Gen','Exod','Lev','Num','Deut')) order by verse_id,idx"):
    if vid in V: W[vid].append((idx,he,lem or '',mo or ''))
def base(lem): return re.sub(r'\s*[a-z]$','',lem.split('/')[-1]).strip()
def pref(lem): return ''.join(lem.split('/')[:-1]) if '/' in lem else ''   # every prefix letter: "and-in-" = 'cb'
def has(vid,lem): return any(base(w[2])==lem for w in W[vid])
def order(k): return (T.index(k[0]),k[1],k[2])
# ---- Hebrew numbers
CARD={'259':1,'8147':2,'7969':3,'702':4,'2568':5,'8337':6,'7651':7,'8083':8,'8672':9,'6235':10,'6240':10,'6249':1,'6242':20,'7970':30,'705':40,'2572':50,'8346':60,'7657':70,'8084':80,'8673':90}
ORD={'7223':1,'8145':2,'7992':3,'7243':4,'2549':5,'8345':6,'7637':7,'8066':8,'8671':9,'6224':10}
HUN,THO,MYR='3967','505','7233'; UNITS={'8141','3117','2320','3391','7620'}; INTERVENE={'8141','3117'}   # only a bare "year"/"day" may sit inside a number phrase ("thirty year and a hundred year")
def core(mo): return re.sub(r'^H','',mo.split('/')[-1])
def numstate(w): m=core(w[3]); return m[3] if m.startswith('A') and len(m)>3 else ''   # s singular / p plural / d dual
def dual_unit(w): m=core(w[3]); return base(w[2]) in UNITS and m.startswith('N') and len(m)>3 and m[3]=='d' and 'Nc' in m   # "two years" said as a dual noun
def is_num(w): return base(w[2]) in CARD or base(w[2]) in ORD or base(w[2]) in (HUN,THO,MYR) or re.search(r'A[co]',w[3]) is not None or dual_unit(w)
def spans(vid):
    """number phrases: runs of numeral tokens (one unit noun may intervene). -> [(i0,i1,value,ordinals)]"""
    ws=W[vid]; out=[]; i=0
    while i<len(ws):
        if not is_num(ws[i]): i+=1; continue
        j=i; toks=[]
        def is_ord(w): return base(w[2]) in ORD and core(w[3]).startswith('A')
        def starts_new(w): return bool(toks) and (bool(set(pref(w[2])) & set('blmk')) or is_ord(w) or is_ord(toks[-1]))   # a preposition opens a new phrase; an ordinal stands alone
        while j<len(ws) and (is_num(ws[j]) or (base(ws[j][2]) in INTERVENE and not pref(ws[j][2]) and not dual_unit(ws[j]) and j+1<len(ws) and is_num(ws[j+1]) and not starts_new(ws[j+1]) and toks)):
            if is_num(ws[j]):
                if starts_new(ws[j]): break
                toks.append(ws[j])
            j+=1
        add=[]; total=0; ords=[]
        for w in toks:
            l=base(w[2]); st=numstate(w)
            if dual_unit(w) or (l in UNITS and core(w[3])[:1]=='A' and st=='d'): add.append(2)   # "two years" said as a dual
            elif l==HUN:
                if st=='d': add.append(200)
                elif st=='p' and add and 1<=add[-1]<=9: add[-1]*=100
                else: add.append(100)
            elif l in (THO,MYR):
                unit=1000 if l==THO else 10000; grp=sum(add); add=[]
                total += (2*unit if st=='d' and grp==0 else (grp or 1)*unit)
            elif l in ORD and core(w[3]).startswith('A'): ords.append(ORD[l])   # the ordinals are tagged Ao in Genesis 1 and Aa elsewhere
            elif l in CARD: add.append(CARD[l])
        out.append((i,j-1,total+sum(add),ords)); i=j
    return out
def check_parse():
    print('parser checks (verse -> values):')
    for (b,ch,v),want in [(('Gen',5,3),130),(('Gen',5,5),930),(('Gen',6,3),120),(('Gen',11,23),200),(('Gen',5,6),105),(('Gen',41,1),2),(('Exod',12,40),430),(('Exod',38,28),1775),(('Num',1,46),603550),(('Num',2,32),603550)]:
        vid=[k for k,x in V.items() if x==(b,ch,v)][0]; vals=[s[2] for s in spans(vid) if s[2]]
        print('   %-18s -> %-22s %s' % (ref(b,ch,v), vals, 'OK' if want in vals else 'CHECK (want %d)'%want))
# ================================================================
def A_day_edge():
    print('\n== A. THE DAY\'S EDGE — verses with both evening (6153) and morning (1242)')
    rows=sorted([vid for vid in V if has(vid,'6153') and has(vid,'1242')], key=lambda k:order(V[k]))
    form=[vid for vid in rows if V[vid][0]=='Gen' and V[vid][1]==1]
    print('   verses with both words in the Torah:', len(rows), '| the Genesis 1 formula "and there was evening and there was morning":', len(form))
    for vid in rows: b,ch,v=V[vid]; print('   %-18s %s' % (ref(b,ch,v), eng(b,ch,v)[:150]))
    return len(rows), len(form)
def B_dates():
    print('\n== B. DATE STAMPS — year-dates ("in the Nth year"), month-dates ("in the Nth month"), days of the month ("on the Nth of the month")')
    per=collections.defaultdict(collections.Counter); full=[]; exodus=[]; anyd=[]; flags={}
    for vid in V:
        ws=W[vid]; sp=spans(vid); y=m=d=False; implied=False
        for (i0,i1,val,ords) in sp:
            first=ws[i0]; bfirst='b' in pref(first[2])
            after=[ws[k] for k in range(i1+1,min(len(ws),i1+3))]; before=[ws[k] for k in range(max(0,i0-2),i0)]
            for w in before+after:
                l=base(w[2]); p=pref(w[2]); mo=core(w[3])
                if l=='8141' and (('b' in p and ords) or (mo.endswith('c') and before and w is before[-1]) or (bfirst and after and w is after[0])): y=True   # "in the Nth year" / "in the year of N" / "in N year"
                if l=='6218' and (bfirst or 'b' in p): d=True
            if ords and any(base(w[2])=='2320' for w in before+after): m=True
            if after and base(after[0][2])=='2320' and not pref(after[0][2]).replace('d','') and val and bfirst: m=True   # "in the eleventh month" said with a cardinal
            if val and bfirst and any(base(w[2])=='2320' and ('l' in pref(w[2]) or 'b' in pref(w[2])) for w in after): d=True
            if ords and bfirst and not any(base(w[2])=='2320' for w in before+after): implied=True
        if ws and any(base(w[2])=='6218' and 'b' in pref(w[2]) for w in ws) and any(base(w[2])=='2320' and 'l' in pref(w[2]) for w in ws): d=True   # "on the tenth of the month"
        if implied and d and not m: m=True; flags[vid]='month implied'
        if y or m or d:
            b,ch,v=V[vid]; per[b]['year']+=y; per[b]['month']+=m; per[b]['day']+=d; per[b]['any']+=1; anyd.append(vid); flags.setdefault(vid,'')
            flags[vid]=('Y' if y else '-')+('M' if m else '-')+('D' if d else '-')+(' '+flags[vid] if flags[vid] else '')
            if y and m and d: full.append(vid)
            if has(vid,'3318') and has(vid,'4714'): exodus.append(vid)
    print('   %-12s %5s %5s %5s %5s' % ('book','year','month','day','any'))
    tot=collections.Counter()
    for b in T:
        print('   %-12s %5d %5d %5d %5d' % (EN[b],per[b]['year'],per[b]['month'],per[b]['day'],per[b]['any'])); tot.update(per[b])
    print('   %-12s %5d %5d %5d %5d' % ('the Torah',tot['year'],tot['month'],tot['day'],tot['any']))
    print('   FULL STAMPS (year + month + day in one verse):', len(full))
    for vid in sorted(full,key=lambda k:order(V[k])): b,ch,v=V[vid]; print('     %-18s %s' % (ref(b,ch,v), eng(b,ch,v)[:170]))
    print('   dates that name the going out of Egypt in the same verse:', len(exodus))
    for vid in sorted(exodus,key=lambda k:order(V[k])): b,ch,v=V[vid]; print('     %-18s %s' % (ref(b,ch,v), eng(b,ch,v)[:170]))
    print('   EVERY DATED VERSE (Y year, M month, D day of the month):')
    for vid in sorted(anyd,key=lambda k:order(V[k])): b,ch,v=V[vid]; print('     %-18s %-16s %s' % (ref(b,ch,v), flags[vid], eng(b,ch,v)[:140]))
    return tot, full, exodus
def C_counters():
    print('\n== C. THE COMMAND TO COUNT — every verb of the root s-p-r "count" (5608) in the Torah')
    rows=[]
    for vid in V:
        for w in W[vid]:
            if base(w[2])=='5608' and core(w[3]).startswith('V'): rows.append((vid,w))
    rows.sort(key=lambda r:order(V[r[0]]))
    law=[]; other=[]
    for vid,w in rows:
        mo=core(w[3]); person=mo[3:4] if len(mo)>3 else ''; conj=mo[2:3]
        cmd = mo[1:2]=='q' and ((person=='2' and conj in 'iqv') or (conj=='q' and person=='3'))   # qal = count; "you shall count" / "and she shall count"
        (law if cmd else other).append((vid,w))
    qal=sum(1 for vid,w in rows if core(w[3])[1:2]=='q'); piel=sum(1 for vid,w in rows if core(w[3])[1:2]=='p')
    print('   verb tokens:', len(rows), '| in the qal stem, "count":', qal, '| in the piel stem, "tell, recount":', piel, '| other stems:', len(rows)-qal-piel)
    print('   commands to count (qal; second person, or "and he/she shall count"):', len(law), '| other (narrative counting, "cannot be counted", infinitives, and every "tell"):', len(other))
    print('   THE COMMANDS:')
    for vid,w in law: b,ch,v=V[vid]; print('     %-18s [%s] %s' % (ref(b,ch,v), w[3], eng(b,ch,v)[:150]))
    print('   THE OTHERS:')
    for vid,w in other: b,ch,v=V[vid]; print('     %-18s [%s] %s' % (ref(b,ch,v), w[3], eng(b,ch,v)[:110]))
    return len(rows), law, other
def D_checksums():
    print('\n== D. STATED ARITHMETIC — Genesis 5: begot at A, lived B after, total C; does A + B = C?')
    vals=[]
    for vid in sorted([k for k in V if V[k][0]=='Gen' and V[k][1]==5 and 3<=V[k][2]<=31], key=lambda k:order(V[k])):
        nums=[s[2] for s in spans(vid) if s[2]]
        if nums: vals.append((V[vid][2], nums[0]))
    trip=[vals[i:i+3] for i in range(0,len(vals)-len(vals)%3,3)]
    ok=0
    names=['Adam','Seth','Enosh','Kenan','Mahalalel','Jared','Enoch','Methuselah','Lamech']
    for t,nm in zip(trip,names):
        (va,a),(vb,b_),(vc,cc)=t; good=(a+b_==cc); ok+=good
        print('   %-11s 5:%-2d %4d + 5:%-2d %4d = 5:%-2d %4d  %s' % (nm,va,a,vb,b_,vc,cc,'OK' if good else 'FAILS'))
    print('   nine lives: %d of 9 sums hold' % ok)
    def val(b,ch,v):
        vid=[k for k,x in V.items() if x==(b,ch,v)][0]; return [s[2] for s in spans(vid) if s[2]]
    print('   Noah: 600 at the flood (7:6) %s + 350 after (9:28) %s = 950 (9:29) %s -> %s' % (val('Gen',7,6), val('Gen',9,28), val('Gen',9,29), 'OK' if 600+350==950 else 'FAILS'))
    print('   Jacob: 130 at the going down (47:9) %s + 17 in Egypt (47:28) %s = 147 (47:28) %s -> %s' % (val('Gen',47,9), val('Gen',47,28)[:1], val('Gen',47,28)[1:], 'OK' if 130+17==147 else 'FAILS'))
    print('   Shem: Noah 500 at the sons (5:32) %s, 600 at the flood (7:6) -> Shem 100 at the flood; "Shem was 100 ... two years after the flood" (11:10) %s -> the two statements are 2 years apart [the engine\'s C4 DIVERGE]' % (val('Gen',5,32), val('Gen',11,10)))
    return ok
def E_units():
    print('\n== E. THE UNITS OF TIME — stated relations and the lengths never given')
    print('   stated conversions (read by hand from the verses, HAND):')
    for b,ch,v,note in [('Lev',23,15,'seven complete weeks'),('Lev',23,16,'until the morrow after the seventh week: fifty days'),('Lev',25,8,'seven sabbaths of years = forty-nine years'),('Num',14,34,'a day for a year')]:
        print('     %-18s %-48s %s' % (ref(b,ch,v), note, eng(b,ch,v)[:120]))
    print('   verses with month (2320) + day (3117) + a number of 28 or more (a month-length statement would look like this):')
    hits=[vid for vid in V if has(vid,'2320') and has(vid,'3117') and any(28<=s[2]<=31 for s in spans(vid))]
    for vid in sorted(hits,key=lambda k:order(V[k])): b,ch,v=V[vid]; print('     %-18s %s' % (ref(b,ch,v), eng(b,ch,v)[:150]))
    if not hits: print('     none')
    print('   verses with year (8141) + day (3117) + a number of 354 to 366 (a year-length statement):')
    hits2=[vid for vid in V if has(vid,'8141') and has(vid,'3117') and any(354<=s[2]<=366 for s in spans(vid))]
    for vid in sorted(hits2,key=lambda k:order(V[k])): b,ch,v=V[vid]; print('     %-18s %s' % (ref(b,ch,v), eng(b,ch,v)[:150]))
    if not hits2: print('     none')
    print('   "a month of days" (month 2320 or 3391 followed by the plural days 3117) — the idiom for a whole month, no number:')
    idiom=[]
    for vid in V:
        ws=W[vid]
        for i in range(len(ws)-1):
            if base(ws[i][2]) in ('2320','3391') and 'l' not in pref(ws[i][2]) and base(ws[i+1][2])=='3117' and core(ws[i+1][3])[:4]=='Ncmp': idiom.append(vid); break
    for vid in sorted(set(idiom),key=lambda k:order(V[k])): b,ch,v=V[vid]; print('     %-18s %s' % (ref(b,ch,v), eng(b,ch,v)[:130]))
    print('   "thirty days" (30 + day 3117) — durations, never a month\'s length:')
    th=[vid for vid in V if has(vid,'3117') and any(s[2]==30 for s in spans(vid))]
    for vid in sorted(th,key=lambda k:order(V[k])): b,ch,v=V[vid]; print('     %-18s %s' % (ref(b,ch,v), eng(b,ch,v)[:130]))
    print('   the flood: 2nd month 17th day (7:11) to 7th month 17th day (8:4) = "a hundred and fifty days" (7:24, 8:3): five months = 150 days, 30 a month — computable, never stated as a rule [the engine\'s C1]')
    return len(hits), len(hits2), len(set(idiom)), len(th)
def F_gap():
    print('\n== F. THE GAP — "next" without "how long"')
    ate=[vid for vid in V if any(base(W[vid][i][2])=='310' and base(W[vid][i+1][2])=='1697' and base(W[vid][i+2][2])=='428' for i in range(len(W[vid])-2))]
    print('   "after these things" (after 310 + things 1697 + these 428):', len(ate))
    for vid in sorted(ate,key=lambda k:order(V[k])): b,ch,v=V[vid]; print('     %-18s %s' % (ref(b,ch,v), eng(b,ch,v)[:110]))
    ak=[vid for vid in V if any(base(w[2])=='310' for w in W[vid]) and any(base(w[2])=='3651' and 'k' not in pref(w[2]) for w in W[vid]) and any(base(w[2])=='310' and base(W[vid][i+1][2])=='3651' for i,w in enumerate(W[vid][:-1]))]
    print('   "afterward" (after 310 + thus 3651, adjacent):', len(ak))
    q=[vid for vid in V if any(base(w[2])=='7093' and 'm' in pref(w[2]) for w in W[vid])]   # "from the end of" = after an interval; Genesis 6:13's "the end of all flesh" has no such prefix
    qn=[vid for vid in q if any(s[2] for s in spans(vid))]; q0=[vid for vid in q if vid not in qn]
    print('   "at the end of" (from-the-end 7093 with the prefix m): %d verses — %d WITH a number (a stated interval), %d WITHOUT' % (len(q),len(qn),len(q0)))
    print('   WITH a number:')
    for vid in sorted(qn,key=lambda k:order(V[k])): b,ch,v=V[vid]; print('     %-18s %s' % (ref(b,ch,v), eng(b,ch,v)[:120]))
    print('   WITHOUT:')
    for vid in sorted(q0,key=lambda k:order(V[k])): b,ch,v=V[vid]; print('     %-18s %s' % (ref(b,ch,v), eng(b,ch,v)[:120]))
    return len(ate), len(ak), len(q), len(qn)
def G_sequence():
    print('\n== G. THE SEQUENCE VERBS — "and he did / and it was" forms (the wayyiqtol, the narrative\'s "then") per book, all stems')
    per=collections.Counter(); words=collections.Counter()
    for vid in V:
        b=V[vid][0]; words[b]+=len(W[vid])
        for w in W[vid]:
            if re.search(r'V[a-zA-Z]w', w[3]): per[b]+=1
    for b in T: print('   %-12s %5d of %6d words  (%.1f%%)' % (EN[b],per[b],words[b],100.0*per[b]/words[b]))
    return per, words
def H_registry():
    print('\n== H. THE CLOCK\'S SETTINGS — World/step9/calendar_parameters.yaml by channel')
    d=yaml.safe_load(open('World/step9/calendar_parameters.yaml',encoding='utf-8'))['parameters']
    ch=collections.Counter(v.get('channel') for v in d.values() if isinstance(v,dict)); print('   ', dict(ch), 'of', len(d))
    print('   THE VERSE\'S OWN (ink):')
    for k,v in d.items():
        if isinstance(v,dict) and v.get('channel')=='ink': print('     %-26s %-26s %s' % (k, str(v.get('value'))[:26], str(v.get('source') or '')[:120]))
    print('   RECEIVED FROM THE TRADITION (the first 20 of %d):' % ch['received'])
    n=0
    for k,v in d.items():
        if isinstance(v,dict) and v.get('channel')=='received' and n<20: n+=1; print('     %-26s %-26s %s' % (k, str(v.get('value'))[:26], re.sub(r'[\u0590-\u05ff][\u0590-\u05ff\s\u0591-\u05c7\-]*', '[Hebrew, see the registry]', str(v.get('source') or ''))[:110]))
    return ch, len(d)
def I_engine():
    print('\n== I. THE ENGINE\'S RECORD — markers, timers, checkpoints')
    src=open('World/step9/cold_run_sequence.py',encoding='utf-8').read()
    print('   markers on the tape (w.marker calls in cold_run_sequence.py):', src.count('w.marker('))
    e=sqlite3.connect('file:World/journal/data/world.sqlite?mode=ro', uri=True)
    print('   layers:', [tuple(r) for r in e.execute("select layer, count(*) from events group by layer order by layer")])
    for kind in ('run.marker','run.timer_set','run.timer_fire'):
        print('   %-16s %s' % (kind, [tuple(r) for r in e.execute("select layer, count(*) from events where kind=? group by layer order by layer",(kind,))]))
    top=e.execute("select layer from events where kind='run.timer_set' group by layer order by count(*) desc limit 1").fetchone()[0]
    s=e.execute("select count(*) from events where kind='run.timer_set' and layer=?",(top,)).fetchone()[0]; f=e.execute("select count(*) from events where kind='run.timer_fire' and layer=?",(top,)).fetchone()[0]
    print('   the fullest layer %s: timers set %d, fired %d' % (top,s,f))
    for kind in ('run.marker','run.timer_set','run.timer_fire'):
        print('   %-16s distinct subjects %4d | distinct sources %3d' % (kind, e.execute("select count(distinct subj) from events where kind=? and layer=?",(kind,top)).fetchone()[0], e.execute("select count(distinct source) from events where kind=? and layer=?",(kind,top)).fetchone()[0]))
    print('   a sample of timer subjects:', [r[0] for r in e.execute("select distinct subj from events where kind='run.timer_set' and layer=? limit 8",(top,))])
    import json as _j
    kinds=collections.Counter()
    for (dat,) in e.execute("select data from events where kind='run.timer_set' and layer=?",(top,)):
        try: d=_j.loads(dat); kinds[str(d.get('timer') or d.get('name') or d.get('kind') or list(d.keys())[:3])]+=1
        except Exception: kinds['?']+=1
    print('   timer kinds (from the event data, top 12):', kinds.most_common(12))
    print('   one timer_set event whole:', e.execute("select subj,data,unit,ref,source from events where kind='run.timer_set' and layer=? limit 1",(top,)).fetchone())
    cp=yaml.safe_load(open('World/step9/checkpoint_positions.yaml',encoding='utf-8'))['checkpoints']
    fin=collections.Counter(v['final'] for v in cp.values()); print('   checkpoints %d: %s' % (len(cp), dict(fin)))
    print('   the DIVERGE list:')
    for k,v in cp.items():
        if v['final']=='DIVERGE': print('     %-12s %s' % (k, v['name'][:150]))
    return s,f,len(cp),fin
if __name__=='__main__':
    check_parse(); A=A_day_edge(); B=B_dates(); C=C_counters(); Dd=D_checksums(); E=E_units(); F=F_gap(); G=G_sequence(); H=H_registry(); I=I_engine()

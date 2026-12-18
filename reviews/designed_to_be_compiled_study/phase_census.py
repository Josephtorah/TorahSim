#!/usr/bin/env python3
"""phase_census.py — sitting 11 of the designed-to-be-compiled study: LAWS THAT WAIT FOR A PHASE (2026-10-06).
The public site: rules change lawfully by phase (cities of refuge after the conquest; jurisdiction tied to the Temple; the jubilee's
cessation suspending the servant's release). In the Torah the switch is a family of formulas: "when you come into the land," "when
the LORD brings you into the land," "when you cross the Jordan," "when the LORD enlarges your border," "when He gives you rest."
Counts, read-only over Data/tanakh.sqlite with the JPS 1917 English; the hand sort (HAND) marks each hit GATE (opens a law) or not."""
import sqlite3, re, json, collections
import importlib.util as _ilu, os as _os
_hf_spec=_ilu.spec_from_file_location('hebrew_first', _os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'hebrew_first.py')); hebrew_first=_ilu.module_from_spec(_hf_spec); _hf_spec.loader.exec_module(hebrew_first)
T=['Gen','Exod','Lev','Num','Deut']; EN={'Gen':'Genesis','Exod':'Exodus','Lev':'Leviticus','Num':'Numbers','Deut':'Deuteronomy'}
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
def key(k): return (T.index(V[k][0]),V[k][1],V[k][2])
JPS={b:'genesis exodus leviticus numbers deuteronomy'.split()[i] for i,b in enumerate(T)}; _j={}
def eng(b,ch,v):
    if b not in _j: dd=json.load(open('Data/tanakh_%s_jps1917_en.json'%JPS[b],encoding='utf-8')); _j[b]=dd['text'] if isinstance(dd,dict) else dd
    try: return re.sub(r'<[^>]+>','',_j[b][ch-1][v-1]).replace('’',"'").replace('—',' - ')
    except IndexError: return '(no English line)'
def ref(k): b,ch,v=V[k]; return '%s %d:%d' % (EN[b],ch,v)
def has(ws, lem, morph_re=None, prefix=None):
    for w in ws:
        if base(w[2])==lem and (morph_re is None or re.search(morph_re, core(w[3]))) and (prefix is None or pref(w[2]).startswith(prefix)): return True
    return False
# ---------------------------------------------------------------- A. the gate formulas
def A_gates():
    print('== A. THE GATE FORMULAS — every verse carrying one, with the hand sort')
    fam={}
    for vid,ws in W.items():
        tags=[]
        ki = has(ws,'3588') or has(ws,'834')   # "when"/"if" or "which"
        if (has(ws,'935','V.i2|V.q2') or (has(ws,'935','V.r') and has(ws,'859'))) and has(ws,'776') and ki: tags.append('COME-INTO-THE-LAND')   # "when you come / are come into the land"
        if has(ws,'935','Vh[ipc]') and has(ws,'776') and has(ws,'3068') and ki: tags.append('THE-LORD-BRINGS-YOU')   # "when the LORD brings you into the land"
        if has(ws,'5674','V.i2|V.q2|V.r|V.c') and has(ws,'3383'): tags.append('CROSS-THE-JORDAN')
        if has(ws,'7337','Vh[ip]') and has(ws,'1366'): tags.append('ENLARGES-YOUR-BORDER')
        if has(ws,'5117','Vh[ipc]') and has(ws,'341') : tags.append('GIVES-YOU-REST')
        if has(ws,'3423','V.i2|V.q2') and has(ws,'776') and has(ws,'3427','V.q2|V.i2'): tags.append('INHERIT-AND-DWELL')  # "and you inherit it and dwell in it"
        if tags: fam[vid]=tags
    GATE={  # HAND: the hits that open a law (the law they open), after reading the print of 2026-10-06
     'Exod 12:25':'the Passover service in the land','Exod 13:5':'the unleavened bread and the service','Exod 13:11':'the firstborn consecrated',
     'Lev 14:34':'the plague in a house','Lev 19:23':'the fruit trees\' first three years','Lev 23:10':'the sheaf of the first fruits (the omer)','Lev 25:2':'the land\'s sabbath, the jubilee count',
     'Num 15:2':'the libations with the offerings','Num 15:18':'the first of your dough','Num 33:51':'drive out the inhabitants; the altars destroyed','Num 34:2':'the borders of the inheritance','Num 35:10':'the cities of refuge',
     'Deut 6:10':'the warning against forgetting','Deut 7:1':'the seven nations: no covenant, no mercy','Deut 11:29':'the blessing on Gerizim and the curse on Ebal','Deut 12:10':'the central place, the rest from enemies','Deut 12:20':'slaughter of desire within your gates (the camp rule lifted)','Deut 12:29':'not after their gods',
     'Deut 11:31':'the whole law code of chapters 12-26 — "since you are crossing the Jordan ... you shall keep all the statutes" (11:31-32; 12:1 "in the land") — added at the Hebrew-first review of 2026-10-07','Deut 17:14':'the king','Deut 18:9':'no diviner or necromancer','Deut 19:1':'the three cities of refuge in Canaan','Deut 19:8':'three more cities when the border is enlarged','Deut 25:19':'blot out Amalek','Deut 26:1':'the first fruits and their declaration','Deut 27:2':'the stones on crossing the Jordan','Deut 27:3':'the law written on the stones','Deut 27:4':'the stones on Mount Ebal','Deut 27:12':'the tribes on the two mountains','Deut 31:3':'the LORD goes over before you','Deut 30:5':'the return from exile',
    }
    gates=[]; not_gates=[]
    for vid in sorted(fam, key=key):
        b,ch,v=V[vid]; r='%s %d:%d'%(b,ch,v); g=GATE.get(r)
        print('   %-18s %-42s %s | %s' % (ref(vid), '+'.join(fam[vid]), ('GATE -> '+g) if g else 'not a gate (story or speech)', eng(b,ch,v)[:110]))
        print('      HE: %s' % hebrew_first.verse_hebrew(b,ch,v)[:520])
        (gates if g else not_gates).append(vid)
    print('   hits: %d | GATES (open a law): %d | not gates: %d | by book, gates: %s' % (len(fam), len(gates), len(not_gates), dict(collections.Counter(EN[V[k][0]] for k in gates))))
    print('   formulas among the gates:', dict(collections.Counter(t for k in gates for t in fam[k])))
    return gates, GATE
# ---------------------------------------------------------------- B. performed before the gate?
def B_before():
    print('\n== B. WAS ANY GATED LAW PERFORMED BEFORE ITS GATE OPENED? (the whole Torah ends before the crossing) — HAND, from the story')
    rows=[('the Passover service (Exod 12:25 gated to the land)','Numbers 9:1-5 — kept at Sinai in the second year, by a fresh direct command: "let the children of Israel keep the passover in its appointed season" (9:2); the tradition (Sifrei Bamidbar 67) reads it as the one wilderness Passover, by that command','PERFORMED ONCE BEFORE THE GATE, BY EXPLICIT COMMAND'),
          ('the cities of refuge (Num 35:10 gated to the crossing; Deut 19:1 to the dispossession)','Deuteronomy 4:41-43 — Moses sets apart the three cities east of the Jordan before the crossing; Makkot 9b-10a: they did not receive a slayer until the three in Canaan were set apart','HALF-PERFORMED BEFORE THE GATE; THE TRADITION RULES IT INACTIVE'),
          ('the sheaf, the first fruits, the dough, the tithe of the land, the fruit trees, the land\'s sabbath, the king, the central place, the stones on Ebal','no performance in the five books','NOT PERFORMED BEFORE THE GATE'),
          ('the reverse switch: the tent-door slaughter rule (Lev 17:3-4, the camp)','Deuteronomy 12:15, 20-21 lifts it "when the LORD thy God shall enlarge thy border ... thou mayest kill of thy herd and of thy flock ... within all thy gates"; Chullin 16b-17a debates whether the wilderness rule bound all slaughter','A LAW SWITCHED OFF AT A PHASE, BY THE TEXT ITSELF')]
    for law,evidence,verdict in rows: print('   %-70s\n      %s\n      -> %s' % (law, evidence, verdict))
# ---------------------------------------------------------------- C. the perpetual marker
def C_perpetual():
    print('\n== C. THE OTHER MARKERS — "a statute for ever" and "throughout your generations"')
    forever=[vid for vid,ws in W.items() if has(ws,'2708') and has(ws,'5769')]
    gens=[vid for vid,ws in W.items() if any(base(w[2])=='1755' and 'Sp2' in w[3] for w in ws)]
    print('   "a statute for ever": %d verses — %s' % (len(forever), dict(collections.Counter(EN[V[k][0]] for k in forever))))
    print('   "throughout your generations": %d verses — %s' % (len(gens), dict(collections.Counter(EN[V[k][0]] for k in gens))))
    both=set(forever)&set(gens); print('   both in one verse: %d' % len(both))
    print('   examples:', '; '.join(ref(k) for k in sorted(forever, key=key)[:8]))
    return len(forever), len(gens)
# ---------------------------------------------------------------- D. the program
def D_program():
    print('\n== D. THE PROGRAM — how the engine represents the gates (text searches of World/step9)')
    import subprocess
    out=subprocess.run("grep -l -i -E 'come into the land|entered_the_land|in_the_land|when you come|phase|gate' World/step9/cold_run_*.py World/step9/world_engine.py 2>/dev/null | wc -l; grep -h -o -i -E \"'(in_the_land|entered_the_land|land_phase|phase_[a-z_]+|mode_[a-z_]+)'\" World/step9/cold_run_*.py World/step9/world_engine.py 2>/dev/null | sort | uniq -c | sort -rn | head -8; grep -c -i 'come into the land' World/step9/cold_run_yovel.py World/step9/cold_run_moadim.py World/step9/cold_run_shoftim.py 2>/dev/null", shell=True, capture_output=True, text=True).stdout
    print(out)
if __name__=='__main__':
    A=A_gates(); B_before(); C_perpetual(); D_program()

#!/usr/bin/env python3
"""standing_probes.py — THE STANDING FUNCTION's fire-probes (2026-10-14; THE_LOOP.md "THE STANDING FUNCTION — the design"), written BEFORE
the runner, the effects, the daemon's declaration and the two laws' change. Against the unchanged engine every probe must FAIL; after the
code every probe must PASS. All run in-process on SMALL probe worlds over REGISTERED kinds only. Ten probes:
  S1  the nine effects registered in effect_vocabulary.yaml, each with Hebrew and English (belongs_to_the_master, under_her_husband,
      in_her_fathers_house, due_to_the_master, due_to_the_husband, due_to_the_father, due_to_the_heirs, due_to_herself, pays_after_a_time)
  S2  law_standing declared in daemon_dispositions.yaml with given_at and installed_by, its watches EQUAL to the daemon gate's parse of its body
  S3  a slave bought, then gored: the thirty's counterparty is THE MASTER, read from the slave's ledger (belongs_to_the_master), never typed
  S4  a slave gored with no master on the ledger and none in the event: the DERIVED holder 'the-master-of-<slave>', the path printed
  S5  a free man wronged: the holder is himself (Num 5:7 — to him against whom he was guilty)
  S6  the robbed father dead with a son: the restitution's counterparty the son — by the ladder (cold_run_zelophehad called); through law_naso
  S7  the convert dead: the priest (cold_run_naso's compiled cell called), the effect due_to_priest
  S8  a wife married, then struck pregnant: the fine's holder her husband, from her ledger (under_her_husband)
  S9  the na'arah's fine: the father; stood in court then the father died: the brothers; the father dead before judgment: herself; matured
      before judgment: herself (Mishnah Ketubot 4:1)
  S10 the slave as injurer: exempt now, pays_after_a_time held OPEN; freed: pays (Mishnah Bava Kamma 8:4)
Not run by the sweep; a suite of gates_chain.sh's PROBES. Run: python3 World/step9/standing_probes.py
"""
import os, sys, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import yaml
import effects_layer as FX
import world_engine as WE

results = []
def probe(name):
    def deco(fn):
        try:
            ok, note = fn()
        except BaseException as e:                   # the unchanged engine lacks the construct: a FAIL, named
            ok, note = False, '%s: %s' % (type(e).__name__, str(e)[:160])
        results.append((name, bool(ok), note))
        return fn
    return deco

NINE = ['belongs_to_the_master', 'under_her_husband', 'in_her_fathers_house', 'due_to_the_master', 'due_to_the_husband', 'due_to_the_father',
        'due_to_the_heirs', 'due_to_herself', 'pays_after_a_time']
HEB = lambda s: any('א' <= ch <= 'ת' for ch in str(s))
def quiet_world(laws, era):
    with contextlib.redirect_stdout(io.StringIO()):
        w = WE.World(era=era, epoch='count'); w.laws = list(laws); w.advance(w.clock.at_year(1))
    return w
def entries(w, eid, eff): return [e for e in w.entity(eid).ledger if e['effect'] == eff]

@probe('S1 the nine effects registered, each with Hebrew and English')
def s1():
    missing = [e for e in NINE if e not in FX.REGISTRY]
    bare = [e for e in NINE if e in FX.REGISTRY and not (HEB(FX.REGISTRY[e].get('he')) and FX.REGISTRY[e].get('en'))]
    return (not missing and not bare), 'missing %s; without Hebrew+English %s' % (missing, bare)

@probe('S2 law_standing declared; its watches equal the daemon gate\'s parse of its body')
def s2():
    dd = yaml.safe_load(open(os.path.join(HERE, 'daemon_dispositions.yaml'), encoding='utf-8'))['daemons']
    d = dd.get('law_standing')
    if not d: return False, 'law_standing not declared'
    import daemon_census as DC
    src = open(os.path.join(HERE, 'cold_run_standing.py'), encoding='utf-8').read()
    parsed = DC.parse_daemons(src, 'cold_run_standing.py')['law_standing']['kinds']
    want = {k: sorted(v) for k, v in (d.get('watches') or {}).items()}
    got = {k: sorted(v['effects']) for k, v in parsed.items()}
    return (want == got and d.get('given_at') and d.get('installed_by')), 'declared %s | parsed %s' % (want, got)

@probe('S3 a slave bought then gored: the thirty to THE MASTER, read from the slave\'s ledger')
def s3():
    import cold_run_standing as ST
    w = quiet_world([WE.law_goring_ox, ST.law_standing], 'S3')
    w.submit({'kind': 'slave_bought', 'subject': 'the-master', 'whom': 'the-slave', 'case_source': 'Mishnah Bava Kamma 4:5 — the case presupposes a master'})
    w.submit({'kind': 'ox_gores', 'subject': 'the-ox', 'ox': 'the-ox', 'owner': 'reuben', 'victim': 'the-slave', 'victim_kind': 'slave', 'case_source': 'Mishnah Bava Kamma 4:5 — the slave gored'})
    st = entries(w, 'the-slave', 'belongs_to_the_master'); pay = entries(w, 'reuben', 'gives_fixed_sum')
    ok = bool(st) and st[0].get('value') == 'the-master' and bool(pay) and pay[0].get('counterparty') == 'the-master' and pay[0].get('amount') == 30
    return ok, 'status %s; counterparty %s amount %s' % ([e.get('value') for e in st], [e.get('counterparty') for e in pay], [e.get('amount') for e in pay])

@probe('S4 a slave gored with no master known: the DERIVED holder, the path printed')
def s4():
    import cold_run_standing as ST
    w = quiet_world([WE.law_goring_ox, ST.law_standing], 'S4')
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        w.submit({'kind': 'ox_gores', 'subject': 'the-ox', 'ox': 'the-ox', 'owner': 'reuben', 'victim': 'the-nameless-slave', 'victim_kind': 'slave', 'case_source': 'Mishnah Bava Kamma 4:5'})
    pay = entries(w, 'reuben', 'gives_fixed_sum')
    ok = bool(pay) and pay[0].get('counterparty') == 'the-master-of-the-nameless-slave' and 'derived' in buf.getvalue()
    return ok, 'counterparty %s; printed %r' % ([e.get('counterparty') for e in pay], buf.getvalue().strip()[:120])

@probe('S5 a free man wronged: the holder is himself')
def s5():
    import cold_run_standing as ST
    w = quiet_world([ST.law_standing], 'S5')
    h = ST.holder_of(w, 'judah', 'restitution', {'kind': 'theft_confessed_case', 'victim': 'judah', 'case_source': 'Num 5:7'})
    return (h[0] == 'judah' and h[1] == 'due_to_herself' or h[0] == 'judah'), 'holder %s' % (h,)

@probe('S6 the robbed father dead with a son: the son by the ladder, through law_naso')
def s6():
    import cold_run_standing as ST
    h = ST.holder_of(None, 'the-father', 'restitution', {'kind': 'theft_confessed_case', 'victim': 'the-father', 'died': True, 'survivors': {'son': True}, 'case_source': 'Mishnah Bava Kamma 9:9'})
    ok1 = h[0] == 'the-son-of-the-father' and h[1] == 'due_to_the_heirs'
    with contextlib.redirect_stdout(io.StringIO()):
        import cold_run_naso as NS
    w = quiet_world([ST.law_standing, NS.law_naso], 'S6')
    with contextlib.redirect_stdout(io.StringIO()):
        w.submit({'kind': 'theft_confessed_case', 'subject': 'the-son-who-robbed-his-father', 'person': 'the-son-who-robbed-his-father', 'ask': 'robbed_father', 'value': 100,
                  'victim': 'the-father', 'died': True, 'survivors': {'son': True}, 'case_source': 'Num 5:7; Mishnah Bava Kamma 9:9 — robbed his father'})
    pays = entries(w, 'the-son-who-robbed-his-father', 'pays')
    ok2 = bool(pays) and pays[0].get('counterparty') == 'the-son-of-the-father'
    return ok1 and ok2, 'holder %s; law_naso counterparty %s' % (h, [e.get('counterparty') for e in pays])

@probe('S7 the convert dead: the priest (naso\'s compiled cell called)')
def s7():
    import cold_run_standing as ST
    h = ST.holder_of(None, 'the-convert', 'restitution', {'kind': 'theft_confessed_case', 'victim': 'the-convert', 'died': True, 'convert': True, 'survivors': {}, 'case_source': 'Num 5:8'})
    return (h[0] == 'the-priest' and h[1] == 'due_to_priest'), 'holder %s' % (h,)

@probe('S8 a wife married then struck pregnant: the fine\'s holder her husband, from her ledger')
def s8():
    import cold_run_standing as ST
    w = quiet_world([ST.law_standing], 'S8')
    w.submit({'kind': 'married', 'subject': 'leah', 'husband': 'jacob', 'case_source': 'Gen 29:23'})
    st = entries(w, 'leah', 'under_her_husband')
    h = ST.holder_of(w, 'leah', 'fetus', {'kind': 'pregnant_woman_struck', 'case_source': 'Exod 21:22'})
    return (bool(st) and st[0].get('value') == 'jacob' and h[0] == 'jacob' and h[1] == 'due_to_the_husband'), 'status %s; holder %s' % ([e.get('value') for e in st], h)

@probe('S9 the na\'arah\'s fine: the father; judged then he died: the brothers; he died first: herself; matured first: herself')
def s9():
    import cold_run_standing as ST
    D = ST.DATA
    a = ST.standing({'party': 'naarah', 'claim': 'fine', 'father': 'the-father'}, D)[0]
    b = ST.standing({'party': 'naarah', 'claim': 'fine', 'father': 'the-father', 'before_judgment': False, 'father_dead': True}, D)[0]
    c = ST.standing({'party': 'naarah', 'claim': 'fine', 'father': 'the-father', 'before_judgment': True, 'father_dead': True}, D)[0]
    d = ST.standing({'party': 'naarah', 'claim': 'fine', 'father': 'the-father', 'before_judgment': True, 'matured': True}, D)[0]
    return (a, b, c, d) == ('the father', 'the brothers', 'herself', 'herself'), 'got %s' % ((a, b, c, d),)

@probe('S10 the slave as injurer: exempt now, pays_after_a_time; freed: pays')
def s10():
    import cold_run_standing as ST
    D = ST.DATA
    v1, e1, _ = ST.standing({'party': 'canaanite_slave', 'role': 'injurer', 'claim': 'body'}, D)
    v2, e2, _ = ST.standing({'party': 'canaanite_slave', 'role': 'injurer', 'claim': 'body', 'freed': True}, D)
    return ('pays_after_a_time' in e1 and 'pays' in e2 and 'pays_after_a_time' not in e2), 'now %s %s; freed %s %s' % (v1, e1, v2, e2)

if __name__ == '__main__':
    ok = 0
    for name, good, note in results:
        ok += good
        print('%s  %s\n      %s' % ('PASS' if good else 'FAIL', name, note))
    print('\nstanding_probes: %d/%d' % (ok, len(results)))
    sys.exit(0 if ok == len(results) else 1)

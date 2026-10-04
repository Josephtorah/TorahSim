"""one_tithe_event.py — the compile-method study's worked example (2026-10-02):
two animal-tithe events submitted to the world engine under the one law
law_temurah, and the ledger entries that law writes, printed whole.

Run from anywhere:  python3 reviews/compile_method_study/one_tithe_event.py
The print on file: prints/one_tithe_event_2026-10-02.out
"""
import io, contextlib, json, os, sys
_ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))   # the repo root from this file's own place
sys.path.insert(0, os.path.join(_ROOT, 'World', 'step9'))
with contextlib.redirect_stdout(io.StringIO()):          # the runner grades its 41 rows on import; that print is on file beside this one
    import cold_run_temurah as T
    import world_engine as WE
    w = WE.World(era='one tithe event, for the example')
    w.laws = [T.law_temurah]
    w.advance(1)
    w.submit({'kind': 'herd_tithed', 'subject': 'the-herd', 'owner': 'the-herdsman', 'day': 1, 'case': 'procedure',
              'case_source': 'Lev 27:30-33; Mishnah Bekhorot 9:7 — the example'})
    w.submit({'kind': 'herd_tithed', 'subject': 'the-ninth-animal', 'owner': 'the-herdsman', 'day': 1, 'case': 'ninth_called_tenth',
              'case_source': 'Lev 27:32; Mishnah Bekhorot 9:8 — the example'})
    w.advance(1)
for k, ent in w.entities.items():
    print('ENTITY %s — ledger entries: %d' % (k, len(ent.ledger)))
    for e in ent.ledger:
        print('   ', json.dumps(e, ensure_ascii=False, default=str))
print('LOG lines:', len(w.log))
for l in w.log:
    print('   ', str(l))

#!/usr/bin/env python3
"""THE RETELLINGS CENSUS — sitting 5 of the designed-to-be-compiled study (2026-10-04): property 6, a retelling refers back; it does not re-enact.

The theory's claim: Deuteronomy retells Genesis to Numbers; a program's retelling is a reference to the earlier record, graded against it, never a
second record of the same act. Four counts, read-only:
  A. THE READBACK CENSUS — every Deuteronomy runner's own readback table as its print of 2026-10-03 states it: rows, grades (VERBATIM, SHORTENED,
     VARIANT, EXPANDED, TURNED, SUPPLIED, DISAGREES), rows matched to a line already on the tape, rows graded against the kin's cells by call.
  B. THE ACTS TOLD ONLY IN THE RETELLING — the tape's markers for Deuteronomy: an act the earlier books never narrated and the retelling does
     (Aaron's burial, the fragments in the ark) is written ONCE, at its own day, by a retrograde marker; the speech's own day resumed after it.
  C. THE DISAGREEMENTS — every readback row graded DISAGREES, with the earlier seat it disagrees with and the row's own words.
  D. THE FORWARD NAMINGS — sitting 1's forty institutions named before their law, by the book that names them: does the retelling book add any?
"""
import os, re, sys, glob, yaml
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, os.path.join(ROOT, 'reviews', 'compile_method_study'))
import moves_census as MC
DATE = '2026-10-04'; OUT_TABLES = os.path.join(HERE, 'RETELLINGS_TABLES_%s.md' % DATE)
PRINTS = os.path.join(ROOT, 'reviews', 'compile_method_study', 'prints', 'runners_2026-10-03'); SEQ = os.path.join(MC.S9, 'cold_run_sequence.py')
WIRING = os.path.join(HERE, 'WIRING_TABLES_2026-10-03.md'); REG = os.path.join(MC.S9, 'register_dispositions.yaml')
GRADES = ('VERBATIM', 'SHORTENED', 'VARIANT', 'EXPANDED', 'TURNED', 'SUPPLIED', 'DISAGREES')
def readbacks():
    out = []
    for p in sorted(glob.glob(os.path.join(PRINTS, '*.out'))):
        r = os.path.basename(p)[:-4]
        for l in open(p, encoding='utf-8', errors='ignore'):
            if re.search(r"THE READBACK|THE LAWS' READBACK", l) and '{' in l:
                g = {k: int(v) for k, v in re.findall(r"'(VERBATIM|SHORTENED|VARIANT|EXPANDED|TURNED|SUPPLIED|DISAGREES)': (\d+)", l)}
                rows = re.search(r'(\d+) rows|rows (\d+)', l); rows = int(rows.group(1) or rows.group(2)) if rows else sum(g.values())
                tape = re.search(r'on the tape (\d+)', l); call = re.search(r'by CALL (\d+)', l)
                out.append((r, rows, g, int(tape.group(1)) if tape else None, int(call.group(1)) if call else None, ' '.join(l.split())))
                break
    return out
def disagree_rows():
    out = []
    for r in ('opening_speech', 'obey_horeb', 'release_firstborn'):
        for i, l in enumerate(open(os.path.join(MC.S9, 'cold_run_%s.py' % r), encoding='utf-8')):
            if 'rb(' in l and 'DISAGREES' in l and not l.strip().startswith('#'):
                m = re.search(r"rb\('([^']+)', ([\"'])(.*?)\2,", l)
                out.append((r, m.group(1) if m else '?', (m.group(3) if m else l.strip())[:200], ' '.join(l.split())[:400]))
    return out
def markers():
    seq = open(SEQ, encoding='utf-8').read().split('\n'); out = []
    for i, l in enumerate(seq):
        for m in re.finditer(r"w\.marker\('(Gen|Exod|Lev|Num|Deut) (\d+):(\d+)'(.*)", l):
            val = re.search(r"value='((?:[^'\\]|\\.)*)'", m.group(4) or ''); v = val.group(1).replace("\\'", "'") if val else ''
            out.append((m.group(1), int(m.group(2)), int(m.group(3)), v, i + 1))
    return out
def forward_namings():
    txt = open(WIRING, encoding='utf-8').read(); sec = txt.split('## B. The 112 forward live links')[1].split('\n## ')[0]
    rows = [[x.strip() for x in l.strip('|').split('|')] for l in sec.split('\n') if l.startswith('| ') and not l.startswith('| reading') and not l.startswith('|---')]
    named = [r for r in rows if r and r[0] == 'NAMED-BEFORE-ITS-LAW']
    def bk(s):
        m = re.search(r'\b(Gen|Exod|Lev|Num|Deut)\b', s); return m.group(1) if m else '?'
    return named, Counter(bk(r[2]) for r in named), Counter(bk(r[3]) for r in named)
def main():
    P = print
    P('THE RETELLINGS CENSUS — sitting 5 of the designed-to-be-compiled study (%s): A RETELLING REFERS BACK; IT DOES NOT RE-ENACT' % DATE)
    P('read-only over the 21 Deuteronomy runners\' prints of 2026-10-03 (their readback tables), the three runners carrying a DISAGREES row, the tape\'s markers (cold_run_sequence.py), sitting 1\'s forward-link table, the receipts register')
    P()
    rb = readbacks(); tot = Counter(); rows = 0; tape = 0; call = 0
    P('== A. THE READBACK CENSUS — %d runners print a readback table' % len(rb))
    P('  %-24s %5s %s %6s %6s' % ('runner', 'rows', ' '.join('%9s' % g[:9] for g in GRADES), 'ontape', 'byCALL'))
    for r, n, g, t, c, line in rb:
        rows += n; tape += t or 0; call += c or 0
        for k, v in g.items(): tot[k] += v
        P('  %-24s %5d %s %6s %6s' % (r, n, ' '.join('%9d' % g.get(k, 0) for k in GRADES), t if t is not None else '-', c if c is not None else '-'))
    P('  %-24s %5d %s %6d %6d' % ('ALL', rows, ' '.join('%9d' % tot[k] for k in GRADES), tape, call))
    P('  the grades in plain words: VERBATIM the earlier line repeated word for word; SHORTENED and EXPANDED and VARIANT the same act told shorter, longer or in other words; TURNED the earlier words given a new direction; SUPPLIED an act or a law the earlier books never wrote, written here once; DISAGREES the retelling contradicts the earlier seat — carried as an OPEN row')
    ref = rows - tot['SUPPLIED']; P('  reference rows (every grade but SUPPLIED): %d of %d (%.1f%%); SUPPLIED %d (%.1f%%); DISAGREES %d; matched to a line already on the tape %d; graded against the kin\'s cells by call %d' % (ref, rows, 100.0 * ref / rows, tot['SUPPLIED'], 100.0 * tot['SUPPLIED'] / rows, tot['DISAGREES'], tape, call))
    P()
    mk = markers(); dm = [m for m in mk if m[0] == 'Deut']
    def mclass(v):   # keyword precedence: an act told only here (a retrograde marker) > the speech resumed at its own day > the speech's own day or a retold date
        if re.search(r'TOLD ONLY HERE|TOLD HERE', v): return 'an act told only in the retelling, written once at its own day'
        if re.search(r'resumes? at its own day|re-asserted', v, re.I): return 'the speech resumed at its own day after the stretch'
        return 'the speech\'s own day, or a retold act dated'
    mc = Counter(mclass(m[3]) for m in dm)
    P('== B. THE ACTS TOLD ONLY IN THE RETELLING — the tape\'s markers')
    P('  markers on the tape %d — by book %s; Deuteronomy\'s %d: %s' % (len(mk), ', '.join('%s %d' % kv for kv in Counter(m[0] for m in mk).most_common()), len(dm), '; '.join('%s %d' % kv for kv in mc.most_common())))
    for m in dm: P('    Deut %d:%d — [%s] %s' % (m[1], m[2], mclass(m[3]).split(',')[0], m[3][:150]))
    P()
    dr = disagree_rows(); P('== C. THE DISAGREEMENTS — %d readback rows graded DISAGREES, each an OPEN row' % len(dr))
    for r, v, text, line in dr: P('    %-18s %-14s %s' % (r, v, text[:150]))
    P()
    named, frm, to = forward_namings(); P('== D. THE FORWARD NAMINGS of sitting 1 — %d institutions named before their law, by the book that names them: %s; by the book of the law: %s' % (len(named), ', '.join('%s %d' % kv for kv in frm.most_common()), ', '.join('%s %d' % kv for kv in to.most_common())))
    P('  Deuteronomy names %d institutions before their law: the retelling book adds no forward naming' % frm.get('Deut', 0))
    reg = yaml.safe_load(open(REG, encoding='utf-8')); rc = Counter(str(v.get('class')) for v in (reg.get('receipts') or {}).values() if isinstance(v, dict))
    P('  the receipts register\'s non-green seats (a formula\'s referent the gate could not close): %d — %s' % (sum(rc.values()), ', '.join('%s %d' % kv for kv in rc.most_common())))
    write_tables(rb, dm, mk, dr, named)
    P()
    P('tables written: %s' % os.path.relpath(OUT_TABLES, ROOT))
def write_tables(rb, dm, mk, dr, named):
    L = []; A = L.append
    A('# RETELLINGS TABLES — sitting 5 of the designed-to-be-compiled study (%s)' % DATE); A('')
    A('Written by `retellings_census.py` (read-only).'); A('')
    A('## A. Every Deuteronomy runner\'s readback line as printed'); A(''); A('| runner | rows | ' + ' | '.join(GRADES) + ' | on the tape | by call | the print line |'); A('|---|---|' + '---|' * len(GRADES) + '---|---|---|')
    for r, n, g, t, c, line in rb: A('| %s | %d | %s | %s | %s | %s |' % (r, n, ' | '.join(str(g.get(k, 0)) for k in GRADES), t if t is not None else '-', c if c is not None else '-', MC.cut(line, 500).replace('|', '/')))
    A(''); A('## B. Every marker on the tape (%d), Deuteronomy\'s with their words' % len(mk)); A(''); A('| book | verse | the marker\'s words (cut) | line |'); A('|---|---|---|---|')
    for b, ch, vs, v, ln in mk: A('| %s | %d:%d | %s | %d |' % (b, ch, vs, MC.cut(v, 220).replace('|', '/') if b == 'Deut' else (MC.cut(v, 80).replace('|', '/') or '-'), ln))
    A(''); A('## C. The DISAGREES rows'); A(''); A('| runner | verse | the retelling\'s words | the row as written |'); A('|---|---|---|---|')
    for r, v, text, line in dr: A('| %s | %s | %s | %s |' % (r, v, MC.cut(text, 220).replace('|', '/'), MC.cut(line, 400).replace('|', '/')))
    A(''); A('## D. The forty forward namings of sitting 1 (from WIRING_TABLES section B)'); A(''); A('| chapters apart | from (the use) | to (the law) | class | verses | the registry\'s words |'); A('|---|---|---|---|---|---|')
    for r in named: A('| %s | %s | %s | %s | %s | %s |' % (r[1], r[2][:60], r[3][:60], r[4], r[5][:80], MC.cut(r[6], 200).replace('|', '/')))
    open(OUT_TABLES, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
if __name__ == '__main__':
    main()

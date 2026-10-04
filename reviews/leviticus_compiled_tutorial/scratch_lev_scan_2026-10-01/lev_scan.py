#!/usr/bin/env python3
# THE LEVITICUS TUTORIAL REPORT (2026-10-01) — the scanner: one digest per Leviticus runner from the runner's own file and the registries. Read-only. Output: <scratch>/lev_digests/<runner>.txt
import os, re, sys, json, yaml, subprocess
ROOT = subprocess.check_output(['git', 'rev-parse', '--show-toplevel'], text=True).strip(); S9 = f'{ROOT}/World/step9'
OUT = sys.argv[1]
dd = yaml.safe_load(open(f'{S9}/daemon_dispositions.yaml', encoding='utf-8')); dp = yaml.safe_load(open(f'{S9}/dependency_dispositions.yaml', encoding='utf-8'))
fx = yaml.safe_load(open(f'{S9}/effect_vocabulary.yaml', encoding='utf-8'))['effects']; ev = yaml.safe_load(open(f'{S9}/event_vocabulary.yaml', encoding='utf-8'))['events']
spans = dp['spans']; LEV = {k: v for k, v in spans.items() if any(s[0] == 'Lev' for s in v)}
def in_span(verse_text, span):
    out = set()
    for m in re.finditer(r'Lev (\d+):(\d+)', verse_text):
        c, v = int(m.group(1)), int(m.group(2))
        for b, ch, a, z in span:
            if b == 'Lev' and ch == c and a <= v <= z: out.add('Lev %d:%d' % (c, v))
    return sorted(out)
for runner, span in sorted(LEV.items(), key=lambda kv: (kv[1][0][1], kv[1][0][2])):
    p = f'{S9}/cold_run_{runner}.py'; src = open(p, encoding='utf-8').read(); lines = src.split('\n')
    L = []; W = L.append
    W('==== RUNNER cold_run_%s.py — SPAN %s — %d lines, %d bytes' % (runner, ', '.join('%s %d:%d-%d' % tuple(s) for s in span), len(lines), len(src)))
    m = re.search(r'^"""(.*?)"""', src, re.S | re.M); W('---- DOCSTRING (head):'); W((m.group(1) if m else '(none)')[:3000])
    W('---- CODED LINKS (import lines with THE EDGE comments):')
    for l in lines:
        if re.match(r'^(import|from) cold_run_', l): W('  ' + l[:220])
    W('---- FUNCTIONS (def + first docstring line):')
    for i, l in enumerate(lines):
        mm = re.match(r'^(def|    def) (\w+)\(', l)
        if mm:
            doc = ''
            for j in range(i + 1, min(i + 4, len(lines))):
                t = lines[j].strip()
                if t.startswith('"""') or t.startswith("'''"): doc = t.strip('"\'')[:150]; break
            W('  %s  %s' % (mm.group(2), doc))
    daemons = {n: v for n, v in dd['daemons'].items() if v.get('file') == f'cold_run_{runner}.py'}
    W('---- DAEMONS (daemon_dispositions.yaml):')
    for n, v in daemons.items(): W('  %s: given_at %s, installed_by %s, wraps %s; watches %s' % (n, v.get('given_at'), v.get('installed_by'), str(v.get('wraps'))[:120], json.dumps(v.get('watches'), ensure_ascii=False)[:600]))
    fb = dd['functions'].get(runner, {}); W('---- FUNCTIONS BLOCK (registered cells, %d): %s' % (len(fb), ', '.join('%s[%s]' % (k, (v.get('status') if isinstance(v, dict) else v)) for k, v in list(fb.items())[:40])))
    out_e = [e for e in dp['edges'] if e.get('from') == runner]; in_e = [e for e in dp['edges'] if e.get('to') == runner]
    W('---- EDGES OUT (%d): what this runner calls or references' % len(out_e))
    for e in out_e: W('  -> %-24s %-9s %-10s carries=%s | %s' % (e.get('to'), e.get('disposition'), e.get('link'), str(e.get('carries'))[:40], str(e.get('why'))[:160]))
    W('---- EDGES IN (%d): who calls this runner' % len(in_e))
    for e in in_e: W('  <- %-24s %-9s %-10s carries=%s' % (e.get('from'), e.get('disposition'), e.get('link'), str(e.get('carries'))[:40]))
    pts = [t for t in dp['pointers'] if t.get('runner') == runner]; W('---- POINTERS (%d): verses that cite elsewhere (as-when / as-written formulas)' % len(pts))
    for t in pts[:20]: W('  %s %s %s %s | %s' % (t.get('verse'), t.get('form'), t.get('disposition'), t.get('link'), str(t.get('why'))[:140]))
    kinds = [(k, v) for k, v in ev.items() if in_span(json.dumps(v.get('witness', '')) + ' ' + str(v.get('ink', '')), span)]
    W('---- KINDS (event_vocabulary.yaml) witnessed in the span (%d): the lines the tape carries here' % len(kinds))
    for k, v in kinds[:60]: W('  %-52s [%s] %s' % (k, v.get('form'), str(v.get('en'))[:150]))
    effs = [(k, v) for k, v in fx.items() if in_span(str(v.get('ink', '')) + ' ' + str(v.get('he', '')), span)]
    W('---- EFFECTS (effect_vocabulary.yaml) inked in the span (%d): what the laws write on ledgers' % len(effs))
    for k, v in effs[:80]: W('  %-52s [%s] %s' % (k, v.get('ledger_op'), str(v.get('en'))[:140]))
    cps = [l.strip()[:200] for l in open(f'{S9}/cold_run_sequence.py', encoding='utf-8') if l.strip().startswith("cp('") and re.search(r'Lev (%s):' % '|'.join(str(s[1]) for s in span), l)]
    W('---- CHECKPOINTS in the sequence file naming the span chapters (%d):' % len(cps))
    for c in cps[:12]: W('  ' + c)
    mish = sorted(set(re.findall(r'\b(Zevachim|Menachot|Chullin|Bekhorot|Arakhin|Temurah|Keritot|Meilah|Kinnim|Tamid|Middot|Yoma|Shevuot|Horayot|Negaim|Parah|Niddah|Zavim|Kelim|Oholot|Makhshirin|Tevul Yom|Yadayim|Uktzin|Shekalim|Sukkah|Rosh Hashanah|Megillah|Chagigah|Pesachim|Shabbat|Eruvin|Beitzah|Taanit|Moed Katan|Kiddushin|Sotah|Nazir|Nedarim|Ketubot|Yevamot|Gittin|Bava Kamma|Bava Metzia|Bava Batra|Sanhedrin|Makkot|Avodah Zarah|Avot|Eduyot|Berakhot|Peah|Demai|Kilayim|Sheviit|Terumot|Maasrot|Maaser Sheni|Challah|Orlah|Bikkurim|Sifra|Torat Kohanim|Onkelos) ?(\d+[:ab]?\d*)?', src)))
    W('---- SHELF NAMES in the runner (the test data and the teachers): ' + ', '.join(sorted(set(a for a, b in mish)))[:900])
    open(f'{OUT}/{runner}.txt', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('%-14s %7d bytes  span %s' % (runner, len('\n'.join(L)), span))

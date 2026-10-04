#!/usr/bin/env python3
"""build_audio_epub.py — THE WORKED EXAMPLE as an AUDIO EDITION in EPUB (2026-10-02, the owner: "convert this into a epub. do the best you
can to make it understandable as audio. drop long names with underscores, slashes, etc. leave the markdown as it is").

The markdown is READ ONLY — nothing here edits it. The audio edition differs from the written one in these ways, each applied by a rule below:
  * file names, paths and identifiers are spoken as plain names (a map for the known ones; a generic cleanup for the rest);
  * every code block is replaced by a spoken paraphrase of what the code does (twelve blocks, twelve paraphrases, counted);
  * the two tables become sentences, one per row;
  * the Hebrew script is not read; every English gloss is kept in quotation marks (the written edition carries the Hebrew);
  * verse and row addresses are spoken ("Leviticus 27 verse 32", "Mishnah Bekhorot chapter 9, row 7"); fractions as "25 of 41";
    dates as words; line-number references dropped; arrows and dashes become pauses;
  * every heading ends in a full stop, every paragraph and item in terminal punctuation; each section is its own file.
RUN FROM THE REPO ROOT: python3 reviews/compile_method_study/build_audio_epub.py"""
import os, re, zipfile, html, uuid, datetime, xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'EXAMPLE_one_function_tithe_under_the_rod_2026-10-02.md')
OUT = os.path.join(HERE, 'EXAMPLE_one_function_tithe_under_the_rod_2026-10-02_audio.epub')
TITLE = 'One Function End to End: the Animal Tithe Under the Rod (audio edition)'; AUTHOR = 'TorahSim'; LANG = 'en'; DATE = '2026-10-02'
TERMINAL = ('.', '!', '?', ':', '"', ')', '”')

PREFACE = ('A note on this audio edition. The Hebrew words of the written edition are not read here; the English of every Hebrew phrase is kept, '
           'in quotation marks. File names and code names are spoken as plain names. Each block of code is replaced by a spoken account of what it '
           'does. Every number was read from a print kept beside the written edition.')

# ---- the spoken names for the known identifiers (longest first at match time) ----
NAMES = {
 'World/step9/cold_run_temurah.py': "the temurah runner's file", 'cold_run_temurah.py': "the temurah runner's file",
 'World/step9/cold_run_yovel.py': "the Jubilee runner's file", 'cold_run_yovel.py': "the Jubilee runner's file",
 'cold_run_<name>.py': 'cold run, then the span\'s name', 'cold_run_yovel.tithe_naming': "the Jubilee runner's tithe-naming function",
 'YOVEL.tithe_naming': "the Jubilee runner's tithe-naming function", 'tithe_naming': 'tithe naming',
 'import cold_run_yovel as YOVEL': 'the import line that loads the Jubilee runner',
 'World/step9/cold_run_sequence.py': 'the tape file', 'cold_run_sequence.py': 'the tape file',
 'World/step9/world_engine.py': 'the world engine file', 'World/step9/compile_guards.py': 'the guards file',
 'World/step9/dependency_dispositions.yaml': 'the dependency registry', 'dependency_dispositions.yaml': 'the dependency registry',
 'World/step9/daemon_dispositions.yaml': 'the daemon registry', 'daemon_dispositions.yaml': 'the daemon registry',
 'World/step9/event_vocabulary.yaml': 'the event registry', 'event_vocabulary.yaml': 'the event registry',
 'World/step9/effect_vocabulary.yaml': 'the effect registry', 'effect_vocabulary.yaml': 'the effect registry',
 'Data/tanakh.sqlite': 'the Hebrew text database', 'Data/mishnah_bekhorot_he.json': 'the Mishnah Bekhorot data file',
 'Data/tanakh_leviticus_jps1917_en.json': 'the Leviticus English data file',
 'logic/units/lev_27_vows_valuations.yaml': 'the Leviticus 27 unit', 'logic/oral_triage/': 'the dockets folder',
 'logic/oral_triage/behar_exam_mishnah_2026-09-05.md': 'the Behar exam docket', 'logic/oral_triage/sheviit_topic_docket_2026-09-05.md': 'the Sheviit topic docket',
 'STUDY_PLAN_compile_method_2026-10-02.md': 'the study plan', 'prints/': 'the prints folder',
 'prints/cold_run_temurah_2026-10-02.out': "the temurah runner's print", 'prints/one_tithe_event_2026-10-02.out': 'the one-event print',
 'one_tithe_event.py': 'the one-event script',
 'law_temurah(event, world)': 'the temurah law', 'law_temurah': 'the temurah law', 'tithe(case)': 'the tithe function', 'tithe': 'the tithe function',
 "tithe('ninth_called_tenth')": "the tithe function on the case 'ninth called tenth'",
 "{'v', 'p', 'why', 'fx'}": 'verdict, tag, why, effects', 'I, M, A, D, P, H': 'I, M, A, D, P and H',
 'cell(verdict, tag, why, effects)': 'A cell carries four things, the verdict, the tag, the why and the effects', 'cell': 'the cell function',
 'FX.validate(fx)': 'The effects check', 'FX.NONE': 'The no-effect marker', 'SHEET': 'sheet', 'TESTS': 'tests', 'def': 'function definition',
 'herd_tithed': 'herd tithed', 'consecrated': 'consecrated', 'substitution': 'substitution', 'I': 'I', 'M': 'M', 'transfer': 'transfer',
 'disposition: CALL': 'disposition CALL', 'link: reference': 'link reference', 'carries: value': 'carries value', 'taught_by:': "'taught by' entry",
 "routing receipt: cold_run_yovel.tithe_naming() CALLED (3 namings); cold_run_pesach.firstborn(donkey) CALLED -> 'redeem with a lamb, else break the neck'": "the routing receipt line, which says that the Jubilee runner's tithe-naming function was called, three namings, and the Passover runner's firstborn function was called for the donkey, answering 'redeem with a lamb, else break the neck'",
 "pos == 10 → 'tithe'": "The rule that position ten gives 'tithe'", "pos == 9 and called 'tenth' → 'sanctified_eaten_blemished'": "The rule that position nine, called 'tenth', gives 'sanctified, eaten blemished'",
 "pos == 11 → 'shelamim' only if tenth_uprooted": "The rule that position eleven gives 'a peace offering' only if the tenth was uprooted",
 "'counted_under_the_rod_the_tenth_holy'": "'counted under the rod, the tenth holy'", "['consecrated']": "'consecrated'",
 'effect': 'effect', 'subject': 'subject', 'counterparty': 'counterparty', 'value': 'value', 'source_law': 'source law', 'case_source': 'case source',
 'written_by': 'written by', 'op: status': 'operation, status', 'day 1': 'day one', 'open: false': 'open, false', "fired_by: ['law_temurah']": 'fired by the temurah law',
 'from: temurah, to: yovel, CALL, reference, carries: value': 'from temurah to yovel; CALL; reference; carries value',
 'World/step9/': 'the step-nine folder',
}

def spoken(code):
    """a code span -> its spoken name: the map, else basename, no extension, no date, no underscores."""
    if code in NAMES: return NAMES[code]
    s = code.strip()
    m = re.match(r"^tithe\('([a-z_]+)'\)$", s)
    if m: return "the tithe function on the case '%s'" % m.group(1).replace('_', ' ')
    s = s.split('/')[-1]
    s = re.sub(r'_\d{4}-\d{2}-\d{2}', '', s)
    s = re.sub(r'\.(py|yaml|md|out|json|sqlite)$', '', s)
    return s.replace('_', ' ')

# ---- the twelve code blocks, each a spoken account (in file order) ----
PARAPHRASES = [
 "In the sheet list the two rows read: Bekhorot, chapter 9, row 7, with the token 'with the rod'; and Bekhorot, chapter 9, row 8, with the token 'ninth'.",
 "The check reads, in words: for every row on the sheet, the named token must be found in the row's own text, or the run stops with the message 'answer-sheet check failed'.",
 ("The function reads, in words. Define the tithe function, taking a case. If the case is 'procedure', return a cell whose verdict is 'counted under the rod, "
  "the tenth holy', tagged INK; its reason quotes verse 32, 'all that passes under the rod, the tenth shall be holy', then names Bekhorot chapter 9 row 7's pen, "
  "the small gate, the count one to nine, and the tenth marked; its one effect is 'consecrated'. If the case is 'took ten of a hundred', return a cell whose verdict "
  "is 'not a tithe', tagged INK; its reason is that 'the tenth' in verse 32 is an ordinal and not a proportion, so a hundred and took ten, or ten and took one, is no "
  "tithe, citing Bekhorot chapter 9 row 7; it writes no effect. If the case is 'ninth called tenth', return a cell whose verdict is whatever the Jubilee runner's "
  "tithe-naming function answered for the ninth, tagged IMPORT; its reason records the call that was made and the answer that came back, and names the error rule "
  "compiled in the Jubilee engine; its effect is 'consecrated'."),
 ("The three rows read, in words. Row one, named 'Bekhorot chapter 9 row 7, the pen, the small gate, the count, the tenth marked': the tithe function on the case "
  "'procedure'; expected, 'counted under the rod, the tenth holy'. Row two, named 'Bekhorot chapter 9 row 7, a hundred and took ten, not a tithe': the function on "
  "the case 'took ten of a hundred'; expected, 'not a tithe'. Row three, named 'Bekhorot chapter 9 row 8, through the Jubilee engine, the ninth called tenth, "
  "sanctified, eaten blemished': the function on the case 'ninth called tenth'; expected, 'sanctified, eaten blemished'."),
 ("The print's eight tithe lines, in words. Each begins with the word OK, meaning the cell matched. Bekhorot 9 row 7, the pen, the small gate, the count, the tenth "
  "marked: INK; effect, consecrated. Bekhorot 9 row 7, not marked, counted lying or standing, tithed: INK; effect, consecrated. Bekhorot 9 row 7, a hundred and took "
  "ten, not a tithe: INK; no effect. Temurah 3 row 5, the tithe substituted, both holy, not redeemed: INK; effects, substitution and consecrated. Bekhorot 9 row 1, "
  "herd and flock not tithed together: INK; no effect. Bekhorot 9 row 1, sheep and goats tithed together, 'and flock', all flock one: INK; effect, consecrated. "
  "Bekhorot 9 row 8, through the Jubilee engine, the ninth called tenth, sanctified, eaten blemished: IMPORT; effect, consecrated. Bekhorot 9 row 8, through the "
  "Jubilee engine, the eleventh called tenth, a peace offering: IMPORT; effect, consecrated."),
 ("The two grade lines read: Matrix, 41 of 41 cells match the answer sheet. Fractions: pure ink 25 of 41, sixty percent; recorded moves 10 of 41, twenty-four "
  "percent; answer-sheet 3 of 41; data 0 of 41; imports 3 of 41; hypotheses 0 of 41."),
 ("The lines read, in words. Load the Jubilee runner, and call it YOVEL for short. Load the Passover runner, and call it PESACH. Then build a small table of three "
  "answers from the Jubilee runner's tithe-naming function. First, 'ninth called tenth': hand the function a herdsman who called the ninth 'tenth', the tenth "
  "'ninth' and the eleventh 'tenth', and keep its answer for the ninth. Second, 'plain': hand it a herdsman who named them correctly, ninth, tenth, eleventh, and "
  "keep its answer for the tenth. Third, 'eleventh called tenth': the same mistaken herdsman as the first, and keep its answer for the eleventh."),
 ("The row reads: from temurah, to yovel; disposition, CALL; link, reference; carries, value; why: the valuation table and the tithe's naming, that is, the "
  "Jubilee runner's tithe-naming function and its valuation cells."),
 ("The function reads, in words. Define tithe naming, taking the herdsman's calls: a table of position to name, for the ninth, tenth and eleventh animals to pass "
  "under the rod. Its note says: the tenth is holy by the ink, verse 32; an error sanctifies the neighbor it names 'tenth', by the Sifra's inclusion of the ninth "
  "and the eleventh from 'shall be holy', claim 23; and the eleventh only if the name 'tenth' was uprooted from the tenth, Mishnah Bekhorot chapter 9 row 8's rule. "
  "First it notes whether the tenth was uprooted, that is, whether the tenth was called anything other than 'tenth'. Then, for each of the three positions: if this "
  "is the tenth, the answer is 'tithe', with the comment INK, 'the tenth shall be holy', whatever it was called. Otherwise, if this is the ninth and it was called "
  "'tenth', the answer is 'sanctified, eaten blemished', with the comment MOVE, the neighbor named in error. Otherwise, if this is the eleventh and it was called "
  "'tenth', the answer is 'a peace offering' when the tenth was uprooted, and 'not sanctified' when it was not. Otherwise the answer is 'profane'."),
 ("The entry reads, in words. The temurah law: its file is the temurah runner; it wraps the temurah span, Leviticus 27 verses 9 to 15 and 26 to 33, the "
  "consecration, the substitution, the redemption, the devotion, the tithe; it is given at Leviticus 27 verse 9; it is installed by being called from the tent. "
  "It watches five kinds. A thing consecrated: it may write consecrated. A substitute declared: substitution, consecrated, lashes, redemption right. A consecrated "
  "thing redeemed: adds a fifth, redemption right, redeem or break. A thing devoted: most holy, due to priest, put to death, consecrated. A herd tithed: "
  "consecrated, substitution."),
 ("The branch reads, in words. If the event's kind is 'herd tithed': take the owner and the subject from the event, and call the tithe function on the event's "
  "case, or on 'procedure' if no case was named. If the cell's effects include 'consecrated', add a ledger entry: effect consecrated, on the subject, the owner as "
  "counterparty, the value the cell's verdict, and as its source the fifth law branch quoting verse 32, 'all that passes under the rod, the tenth shall be holy', "
  "followed by the cell's own reason. If the cell's effects include 'substitution', add a ledger entry: effect substitution, on the subject, the owner as "
  "counterparty, the value the cell's verdict, and as its source the same branch quoting verse 33, 'if he substitutes it, it and its substitute shall be holy, it "
  "shall not be redeemed', followed by the cell's reason. Return the entries."),
 ("The print reads, in words. Entity 'the herd', one ledger entry: effect, consecrated; subject, the herd; counterparty, the herdsman; no amount; no due date; "
  "value, 'counted under the rod, the tenth holy'; source law, the fifth branch, INK, verse 32, 'all that passes under the rod, the tenth shall be holy', then the "
  "cell's reason; case source, Leviticus 27 verses 30 to 33 and Mishnah Bekhorot chapter 9 row 7, the example; written by the temurah law; operation, status; day "
  "one; not open; sequence zero. Entity 'the ninth animal', one ledger entry: effect, consecrated; subject, the ninth animal; counterparty, the herdsman; value, "
  "'sanctified, eaten blemished'; source law, the fifth branch, INK, verse 32, then the receipt: called the Jubilee runner's tithe-naming function with the ninth "
  "called tenth, the tenth ninth, the eleventh tenth, and asked for the ninth, which answered 'sanctified, eaten blemished'; case source, Leviticus 27 verse 32 and "
  "Mishnah Bekhorot chapter 9 row 8, the example; written by the temurah law; operation, status; day one; not open; sequence one."),
]
EVIDENCE_SOURCES = ("- The sources quoted: the temurah runner's file, the Jubilee runner's file, the dependency registry, the daemon registry, the event registry, "
                    "the effect registry, the Leviticus 27 unit's claim 23, and the two dockets named in section 2.")
MONTHS = {'09': 'September', '10': 'October'}
def say_date(m):
    d = int(m.group(3)); suf = 'th' if 11 <= d <= 13 else {1: 'st', 2: 'nd', 3: 'rd'}.get(d % 10, 'th')
    return '%s %d%s, %s' % (MONTHS[m.group(2)], d, suf, m.group(1))

def audio_pass(md):
    """the markdown text -> the audio edition's markdown (code blocks, tables, names, Hebrew, addresses)."""
    # 1. code blocks -> paraphrases
    blocks = re.findall(r'```[a-z]*\n.*?```', md, flags=re.S)
    assert len(blocks) == len(PARAPHRASES), (len(blocks), len(PARAPHRASES))
    for b, p in zip(blocks, PARAPHRASES): md = md.replace(b, p, 1)
    # 2. tables -> one sentence per row
    def table(m):
        rows = [r for r in m.group(0).strip().split('\n') if not re.match(r'^\|[-| ]+\|$', r)]
        head = [c.strip() for c in rows[0].strip('|').split('|')]
        out = []
        for r in rows[1:]:
            cells = [c.strip() for c in r.strip('|').split('|')]
            if len(cells) == 3: out.append('%s: %s. Found in %s.' % (cells[0], cells[1], cells[2]))
            elif len(cells) == 2 and 'of 41' in head[1]: out.append('%s: %s of 41.' % (cells[0], cells[1]))
            else: out.append(': '.join(cells) + '.')
        return '\n\n'.join(out) + '\n'
    md = re.sub(r'(?:^\|.*\|\n)+', table, md, flags=re.M)
    # 3. the evidence bullet with its line lists
    md = re.sub(r'^- The sources quoted:.*$', EVIDENCE_SOURCES, md, flags=re.M)
    # 4. code spans -> spoken names ("the function `tithe`" first, so it does not double)
    md = md.replace('the function `tithe`', 'the tithe function').replace('`tithe(case)` in that file', 'the tithe function in that file')
    md = md.replace('The unit `logic/units/lev_27_vows_valuations.yaml` holds claim **LV27-23**', 'The Leviticus 27 unit holds claim 23')
    md = md.replace('WITNESS_READ', 'witness-read').replace('LAW / CONTEXT', 'LAW or CONTEXT')
    for a, b in [
        ("the dict `{'v', 'p', 'why', 'fx'}`", 'the four fields: verdict, tag, why, effects'),
        ("the letters `I, M, A, D, P, H` in the runner", 'the letters I, M, A, D, P and H in the runner'),
        ("Mishnah Bekhorot 9:8 (row 8):", 'Mishnah Bekhorot 9:8:'),
        ("The print's line 7 is the receipt:", 'The print holds the receipt,'),
        ("The tape (`cold_run_sequence.py`) imports the runner at line 79 and pairs it with its law in the install list at line 139; the daemon registry (`World/step9/daemon_dispositions.yaml`, lines 1318-1328) says where and what it watches:",
         'The tape file imports the runner and pairs it with its law in its install list; the daemon registry says where and what it watches:'),
        ("`event_vocabulary.yaml` line 2230, `herd_tithed`: form `case`;", "The event registry's entry for herd tithed: form, case;"),
        ("`effect_vocabulary.yaml` line 588, `consecrated` — `ledger_op: status`;", "the effect registry's entry for consecrated: ledger operation, status;"),
        ("`one_tithe_event.py` in this folder builds", 'The one-event script in this folder builds'),
        ("`op: status` the ledger operation; `day 1` when; `open: false` because a status is not a debt awaiting payment.",
         'the operation is a status; the day is day one; and it is not open, because a status is not a debt awaiting payment.'),
        ("the law `law_temurah`", 'the temurah law'),
        ("means the file `World/step9/cold_run_temurah.py`; every runner is `cold_run_<name>.py` in that folder.",
         "means that runner's file; every runner's file is named cold run, then the span's name, in the same folder."),
        ("the script `one_tithe_event.py`", 'the one-event script'),
    ]:
        assert md.count(a) == 1, a[:60]
        md = md.replace(a, b)
    md = re.sub(r'`([^`]+)`', lambda m: spoken(m.group(1)), md)
    # 5. the Hebrew script out, its gloss kept
    md = re.sub(r'[֑-״]+(?:[\s,־]+[֑-״]+)*', '', md)
    md = re.sub(r'\(\s*("[^"]+")\)', r'\1', md)
    md = re.sub(r'(\w)  +"', r'\1 "', md)
    md = re.sub(r'"\s+"', '", "', md)
    md = re.sub(r'…\s*…', '…', md)
    # 6. addresses, fractions, dates, line references, arrows, dashes
    md = re.sub(r'\bLev(?:iticus)? 27:(\d+)-(\d+)', r'Leviticus 27 verses \1 to \2', md)
    md = re.sub(r'\bLev(?:iticus)? 27:(\d+)', r'Leviticus 27 verse \1', md)
    md = re.sub(r'\b27:(\d+)-(\d+)', r'verses \1 to \2', md)
    md = re.sub(r"\b27:(\d+)('s)?", lambda m: 'verse %s%s' % (m.group(1), m.group(2) or ''), md)
    md = re.sub(r'\b(Bekhorot|Nazir|Temurah|Arakhin|Menachot) (\d+):(\d+)-(\d+)', r'\1 chapter \2, rows \3 to \4', md)
    md = re.sub(r'\b(Bekhorot|Nazir|Temurah|Arakhin|Menachot) (\d+):(\d+)', r'\1 chapter \2, row \3', md)
    md = re.sub(r'\brow (\d+):(\d+)', r'row \2 of chapter \1', md)
    md = re.sub(r'\bin (\d+):(\d+)\b', r'in chapter \1, row \2', md)
    md = re.sub(r'\bChapter (\d+) (\d+)-(\d+)', r'chapter \1, paragraphs \2 to \3', md)
    md = re.sub(r'\bChapter (\d+) (\d+)\b(?!:)', r'chapter \1, paragraph \2', md)
    md = re.sub(r'\b(\d+)/41\b', r'\1 of 41', md)
    md = re.sub(r'\((\d+)%\)', r'(\1 percent)', md)
    md = re.sub(r'\b(\d{4})-(\d{2})-(\d{2})\b', say_date, md)
    md = re.sub(r'\bclaim LV27-23\b', 'claim 23', md).replace('LV27-23', 'claim 23')
    md = md.replace('the 1917 JPS English', 'the 1917 Jewish Publication Society English')
    md = re.sub(r"print's lines? [\d-]+ (says|is)", r'print \1', md)
    md = re.sub(r'\s*\((?:at )?(?:print )?lines? [\d, -]+\)', '', md)
    md = re.sub(r',? ?\blines? \d+(?:-\d+)?(?=[,:;.) ])', '', md)
    md = md.replace(' → ', ', then ').replace('→', 'then').replace(' · ', ', ').replace(' — ', ', ').replace('—', ', ')
    md = re.sub(r'\b([a-z]+(?:_[a-z0-9]+)+)\b', lambda m: m.group(1).replace('_', ' '), md)   # any identifier left
    md = re.sub(r'\bverses (\d+) to (\d+)', lambda m: 'verses %s and %s' % (m.group(1), m.group(2)) if int(m.group(2)) == int(m.group(1)) + 1 else m.group(0), md)
    md = md.replace("'sanctified eaten blemished'", "'sanctified, eaten blemished'").replace("'counted under the rod the tenth holy'", "'counted under the rod, the tenth holy'")
    md = re.sub(r'[ \t]{2,}', ' ', md)
    md = md.replace(' ,', ',').replace(',,', ',').replace(' .', '.')
    # 7. section headings read as "Section N."
    md = re.sub(r'^## (\d+)\. ', r'## Section \1. ', md, flags=re.M)
    # 8. the preface after the title block's first paragraph
    md = md.replace('\n\n**Why this one.**', '\n\n' + PREFACE + '\n\n**Why this one.**', 1)
    return md

def inline(text):
    t = html.escape(text, quote=False)
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
def end_stop(text):
    s = text.rstrip(); return s if s.endswith(TERMINAL) else s + '.'
def heading_text(text):
    s = text.strip().rstrip('.:;').replace(' — ', ': '); return s + '.'

def parse(md):
    blocks, para, items, kind = [], [], [], None
    def flush():
        nonlocal para, items, kind
        if para: blocks.append(('p', ' '.join(para))); para = []
        if items: blocks.append((kind, items)); items = []; kind = None
    for raw in md.split('\n'):
        line = raw.rstrip()
        if not line.strip(): flush(); continue
        m = re.match(r'^(#{1,3}) (.*)$', line)
        if m: flush(); blocks.append(('h', len(m.group(1)), m.group(2))); continue
        if line.strip() == '---': flush(); blocks.append(('hr',)); continue
        mb = re.match(r'^(- |\d+\. )(.*)$', line)
        if mb:
            if para: blocks.append(('p', ' '.join(para))); para = []
            k = 'ul' if mb.group(1) == '- ' else 'ol'
            if items and k != kind: blocks.append((kind, items)); items = []
            kind = k; items.append(mb.group(2).strip()); continue
        if items and line.startswith('  '): items[-1] += ' ' + line.strip(); continue
        if items: flush()
        para.append(line.strip())
    flush(); return blocks

def render(blocks):
    out = []
    for b in blocks:
        if b[0] == 'h': out.append('<h%d>%s</h%d>' % (b[1], inline(heading_text(b[2])), b[1]))
        elif b[0] == 'p': out.append('<p>%s</p>' % inline(end_stop(b[1])))
        elif b[0] in ('ul', 'ol'): out.append('<%s>\n' % b[0] + '\n'.join('<li>%s</li>' % inline(end_stop(i)) for i in b[1]) + '\n</%s>' % b[0])
        elif b[0] == 'hr': out.append('<hr/>')
    return '\n'.join(out)

def split_sections(blocks):
    chapters, cur, cur_title = [], [], None
    for b in blocks:
        if b[0] == 'h' and b[1] == 2:
            if cur: chapters.append((cur_title, cur))
            cur, cur_title = [b], b[2]
        else:
            if cur_title is None and b[0] == 'h' and b[1] == 1: cur_title = 'Title and preface'
            cur.append(b)
    if cur: chapters.append((cur_title, cur))
    return chapters

XHTML = '''<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="en" lang="en">
<head><meta charset="utf-8"/><title>%s</title><link rel="stylesheet" type="text/css" href="../style.css"/></head>
<body epub:type="bodymatter"><section epub:type="chapter">
%s
</section></body></html>
'''
CSS = '''body { font-family: Georgia, serif; line-height: 1.5; margin: 1em; }
h1 { font-size: 1.6em; margin: 1.2em 0 0.6em; } h2 { font-size: 1.3em; margin: 1.4em 0 0.5em; } h3 { font-size: 1.1em; margin: 1.3em 0 0.4em; }
p { margin: 0 0 0.9em; } ul, ol { margin: 0 0 0.9em 1.2em; } li { margin-bottom: 0.4em; } hr { border: 0; border-top: 1px solid #999; margin: 1.5em 0; }
'''
def main():
    md = audio_pass(open(SRC, encoding='utf-8').read())
    open(os.path.join(HERE, 'prints', 'audio_edition_text_2026-10-02.md'), 'w', encoding='utf-8').write(md)   # the spoken text, for checking
    chapters = split_sections(parse(md)); files = []
    for i, (title, blocks) in enumerate(chapters):
        name = 'text/ch%02d.xhtml' % i; doc = XHTML % (html.escape(heading_text(title).rstrip('.')), render(blocks))
        ET.fromstring(doc.encode('utf-8')); files.append((name, heading_text(title).rstrip('.'), doc))
    uid = 'urn:uuid:' + str(uuid.uuid5(uuid.NAMESPACE_URL, 'torahsim/compile_method_study/example_tithe_audio/2026-10-02'))
    manifest = '\n'.join('<item id="c%02d" href="%s" media-type="application/xhtml+xml"/>' % (i, n) for i, (n, t, d) in enumerate(files))
    spine = '\n'.join('<itemref idref="c%02d"/>' % i for i in range(len(files)))
    opf = '''<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="en">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="uid">%s</dc:identifier><dc:title>%s</dc:title><dc:creator>%s</dc:creator><dc:language>%s</dc:language><dc:date>%s</dc:date>
<meta property="dcterms:modified">%s</meta>
</metadata>
<manifest>
<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>
<item id="css" href="style.css" media-type="text/css"/>
%s
</manifest>
<spine toc="ncx">
%s
</spine>
</package>
''' % (uid, html.escape(TITLE), AUTHOR, LANG, DATE, datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), manifest, spine)
    nav = '''<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="en" lang="en">
<head><meta charset="utf-8"/><title>Contents</title><link rel="stylesheet" type="text/css" href="style.css"/></head>
<body><nav epub:type="toc" id="toc"><h1>Contents.</h1><ol>
%s
</ol></nav></body></html>
''' % '\n'.join('<li><a href="%s">%s</a></li>' % (n, html.escape(t)) for n, t, d in files)
    ncx = '''<?xml version="1.0" encoding="utf-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
<head><meta name="dtb:uid" content="%s"/><meta name="dtb:depth" content="1"/><meta name="dtb:totalPageCount" content="0"/><meta name="dtb:maxPageNumber" content="0"/></head>
<docTitle><text>%s</text></docTitle>
<navMap>
%s
</navMap></ncx>
''' % (uid, html.escape(TITLE), '\n'.join('<navPoint id="np%02d" playOrder="%d"><navLabel><text>%s</text></navLabel><content src="%s"/></navPoint>' % (i, i + 1, html.escape(t), n) for i, (n, t, d) in enumerate(files)))
    for doc in (opf, nav, ncx): ET.fromstring(doc.encode('utf-8'))
    container = '''<?xml version="1.0" encoding="utf-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>
'''
    with zipfile.ZipFile(OUT, 'w') as z:
        z.writestr(zipfile.ZipInfo('mimetype'), 'application/epub+zip', compress_type=zipfile.ZIP_STORED)
        z.writestr('META-INF/container.xml', container, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr('OEBPS/content.opf', opf, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr('OEBPS/nav.xhtml', nav, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr('OEBPS/toc.ncx', ncx, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr('OEBPS/style.css', CSS, compress_type=zipfile.ZIP_DEFLATED)
        for n, t, d in files: z.writestr('OEBPS/' + n, d, compress_type=zipfile.ZIP_DEFLATED)
    print('EPUB written: %s — %d section files, %d bytes' % (os.path.basename(OUT), len(files), os.path.getsize(OUT)))
    for n, t, d in files: print('  %s  %s' % (n, t))
if __name__ == '__main__': main()

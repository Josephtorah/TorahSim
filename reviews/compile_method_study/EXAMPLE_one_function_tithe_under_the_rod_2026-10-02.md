# One function end to end — the animal tithe under the rod (Leviticus 27:32-33): the worked example for the compile-method study

**Written:** 2026-10-02, on the owner's word ("give one very detailed example of a function, or a link to another part of the program showing the logic and the references"). **Status:** the example for Part A of `STUDY_PLAN_compile_method_2026-10-02.md`. Every number below is read from a print kept in `prints/`.

**Why this one.** It is small (one verse and a half), and it has every part the method uses: the verse's own words, a reading recorded before any code, a Mishnah row as the answer, a Sifra argument as a move, a live call into another runner, a law installed on the tape, and an entry written on a ledger. Once this one path is clear, every other runner is the same path with different words.

---

## 0. The words, each defined once (in the order the example meets them)

| The word | What it is | Where it lives |
|---|---|---|
| **the verse** | the Hebrew of the Torah, the only source the code may read | `Data/tanakh.sqlite` (the words table) |
| **the unit** | the record of the READING of a chapter: the verse's tree, each claim, the rows it cites — written before any code | `logic/units/lev_27_vows_valuations.yaml` |
| **a docket** | the list of Mishnah, Sifra and Talmud rows read for a sitting, each marked LAW / CONTEXT with a one-line English digest | `logic/oral_triage/` |
| **a runner** | one Python file compiling one span of law; it carries its functions, its test rows, its grade and its law | `World/step9/cold_run_temurah.py` |
| **a function** | a piece of the runner that takes a named case and returns ONE answer with its reason | `tithe(case)` in that file |
| **a cell** | the answer a function returns: the verdict, a provenance tag, the words it rests on, the effects it writes | the dict `{'v', 'p', 'why', 'fx'}` |
| **the tag** | where a cell's answer came from: INK (the verse alone), MOVE (a recorded argument), ANSWER-SHEET (the Mishnah's own rule with no ink), DATA (a quantity fed at run time), IMPORT (another runner's function called live), HYPOTHESIS (our reading with no teacher) | the letters `I, M, A, D, P, H` in the runner |
| **the answer sheet** | the Mishnah rows the cells are graded against, loaded from the data files at run time, never typed into the code | `Data/mishnah_bekhorot_he.json` and the runner's `SHEET` list |
| **a test row** | one grading: a name, a cell, and the expected verdict typed as a literal from the Mishnah row | the runner's `TESTS` list |
| **the matrix** | the grade: how many cells match, and the fractions by tag | the runner's print |
| **a link (an edge)** | one runner calling another runner's function; the import at the top of the file is the live wire, and a row in the registry says what kind of link it is | `import cold_run_yovel as YOVEL`; `World/step9/dependency_dispositions.yaml` |
| **a move** | a step the verse does not state, taken from a recorded argument (Sifra, Talmud, Mishnah) and labeled with its source | the `M` cells |
| **the daemon (the law)** | the function the tape installs at the verse; it watches for events of named kinds and writes effects | `law_temurah(event, world)` |
| **a kind** | the name of an event the tape can carry, with the verse that witnesses it | `herd_tithed` in `World/step9/event_vocabulary.yaml` |
| **an effect** | what a law writes on a ledger: a status, a timer, a block, a debit, a transfer | `consecrated` in `World/step9/effect_vocabulary.yaml` |
| **an entity and its ledger** | a thing in the world (a herd, a person, a field) and the append-only list of effects written on it | `World/step9/world_engine.py` |
| **the tape** | the Torah's events in verse order; at each law span it imports the runner and installs the law | `World/step9/cold_run_sequence.py` |

---

## 1. The verse

Leviticus 27:32 — וְכָל מַעְשַׂר בָּקָר וָצֹאן ("And all the tithe of the herd or the flock") כֹּל אֲשֶׁר יַעֲבֹר תַּחַת הַשָּׁבֶט ("whatsoever passeth under the rod") הָעֲשִׂירִי יִהְיֶה קֹּדֶשׁ לַיהוָה ("the tenth shall be holy unto the LORD") — the 1917 JPS English, from `Data/tanakh_leviticus_jps1917_en.json`.

Leviticus 27:33 — לֹא יְבַקֵּר בֵּין טוֹב לָרַע וְלֹא יְמִירֶנּוּ ("He shall not inquire whether it be good or bad, neither shall he change it"); וְאִם הָמֵר יְמִירֶנּוּ וְהָיָה הוּא וּתְמוּרָתוֹ יִהְיֶה קֹדֶשׁ לֹא יִגָּאֵל ("and if he change it at all, then both it and that for which it is changed shall be holy; it shall not be redeemed").

Four things the code reads off these words, and nothing else:

1. a procedure — כֹּל אֲשֶׁר יַעֲבֹר תַּחַת הַשָּׁבֶט ("all that passes under the rod"): the animals pass, one at a time, under a rod;
2. an ordinal — הָעֲשִׂירִי ("THE TENTH"): the tenth one to pass, not a tenth part;
3. a status — יִהְיֶה קֹּדֶשׁ ("shall be holy"): the tenth becomes consecrated;
4. two bans and one consequence on 27:33 — no examining good from bad, no substituting, and if substituted, both animals holy and neither redeemable.

Two nouns matter for one cell: בָּקָר וָצֹאן ("herd and flock") are two words, so the two are tithed apart; צֹאן ("flock") is one word covering sheep and goats, so those are tithed together.

---

## 2. The reading, recorded before any code

The unit `logic/units/lev_27_vows_valuations.yaml` holds claim **LV27-23** for this verse. It records the verse's tree (its top split: left, "all the tithe of the herd and flock, all that passes under the rod"; right, הָעֲשִׂירִי יִהְיֶה קֹדֶשׁ לַיהוָה "the tenth shall be holy to the LORD"), one operator (WITNESS_READ: "the passing predicate and the error rule"), and the rows it cites: Sifra Bechukotai Chapter 12 11-13 and Chapter 13 1-3, and Onkelos on 27:32 (תְּחוֹת חֻטְרָא "under the rod"). The claim's text says, in English, what those rows teach: herd and flock not tithed on each other, sheep with goats yes; "all that passes" excludes what cannot pass; counted lying or standing still counts; a hundred taken as ten is no tithe; and THE ERROR RULE — if he called the ninth "tenth", the tenth "ninth" and the eleventh "tenth", all three are sanctified; the ninth is eaten when blemished, the tenth is tithe, the eleventh a peace offering.

The dockets record which rows were read whole and what each is:

- `logic/oral_triage/behar_exam_mishnah_2026-09-05.md` — Mishnah Bekhorot 9:1 LAW (VERBATIM): the Mishnah is Sifra Bechukotai Chapter 12 11-13 word for word. Mishnah Bekhorot 9:7 LAW (VERBATIM): the Mishnah is Sifra Chapter 13 1 word for word. Mishnah Nazir 5:3 LAW (VERBATIM): the two houses on the error rule — Beit Hillel's reason, "not the rod sanctified it; the verse that sanctified the tenth sanctified the ninth and the eleventh" (Sifra Chapter 13 2-3).
- `logic/oral_triage/sheviit_topic_docket_2026-09-05.md` — Mishnah Bekhorot 9:8 LAW: the error rule verbatim, with its closing rule (unless the name "tenth" was uprooted from the tenth, the eleventh is not sanctified), marked "compiled this sitting as the naming machine".

So before a line of code: the verse, its tree, the rows, and which rows are the Mishnah saying the Sifra's words.

---

## 3. The answer sheet — the Mishnah rows, loaded at run time

Mishnah Bekhorot 9:7 (from `Data/mishnah_bekhorot_he.json`, chapter 9, row 7): כֵּיצַד מְעַשְּׂרָן, כּוֹנְסָן לַדִּיר וְעוֹשֶׂה לָהֶן פֶּתַח קָטָן ("How does one tithe them? He gathers them into a pen and makes them a small opening") … וּמוֹנֶה בַשֵּׁבֶט, אֶחָד, שְׁנַיִם … תִּשְׁעָה, וְהַיוֹצֵא עֲשִׂירִי סוֹקְרוֹ בְסִקְרָא ("and counts with the rod: one, two … nine, and the one that goes out tenth he marks with red"); לֹא סְקָרוֹ בְסִקְרָא וְלֹא מְנָאָם בַּשֵּׁבֶט ("if he did not mark it with red and did not count them with the rod"), אוֹ שֶׁמְּנָאָם רְבוּצִים אוֹ עוֹמְדִים ("or counted them lying or standing"), הֲרֵי אֵלּוּ מְעֻשָּׂרִים ("they are tithed"); הָיָה לוֹ מֵאָה וְנָטַל עֲשָׂרָה, עֲשָׂרָה וְנָטַל אֶחָד, אֵין זֶה מַעֲשֵׂר ("had a hundred and took ten, ten and took one — this is not tithe").

Mishnah Bekhorot 9:8 (row 8): קָרָא לַתְּשִׁיעִי עֲשִׂירִי וְלָעֲשִׂירִי תְּשִׁיעִי ("called the ninth tenth, the tenth ninth") וּלְאַחַד עָשָׂר עֲשִׂירִי, שְׁלָשְׁתָּן מְקֻדָּשִׁין ("and the eleventh tenth: all three are sanctified"); הַתְּשִׁיעִי נֶאֱכָל בְּמוּמוֹ, וְהָעֲשִׂירִי מַעֲשֵׂר, וְאַחַד עָשָׂר קָרֵב שְׁלָמִים ("the ninth is eaten when blemished, the tenth is tithe, and the eleventh is offered as a peace offering").

How the runner uses them. The rows are NOT in the source. The runner opens the data file at run time and checks that each row it will grade against contains a token from its own text. The two rows for this function are listed in the runner's `SHEET` as:

```
('Bekhorot', 9, 7, 'בשבט'),  ('Bekhorot', 9, 8, 'תשיעי'),
```

that is, row 9:7 must contain בַשֵּׁבֶט ("with the rod") and row 9:8 must contain תְּשִׁיעִי ("ninth"), or the run stops:

```
for b, ch, m, must in SHEET:
    assert must in strip(BOOKS[b][ch - 1][m - 1]), 'answer-sheet check failed: ...'
```

The print of 2026-10-02 (`prints/cold_run_temurah_2026-10-02.out`, line 8) says that the twenty Mishnah rows were each verified by a token in their own text (`answer sheet: 20 Mishnah rows ... in their own ink`).

---

## 4. The function

This is `tithe(case)` in `World/step9/cold_run_temurah.py` (line 286). It takes a case name and returns a cell. Three of its branches, quoted from the file:

```python
def tithe(case):
    if case == 'procedure':
        return cell('counted_under_the_rod_the_tenth_holy', I, 'כל אשר יעבר תחת השבט העשירי יהיה קדש (all that '
                    'passes under the rod, the TENTH shall be holy, 27:32) — Bekhorot 9:7\'s pen, the small '
                    'gate, the count one to nine, the tenth marked', ['consecrated'])
    ...
    if case == 'took_ten_of_a_hundred':
        return cell('not_a_tithe', I, 'העשירי (THE TENTH, 27:32) — the ordinal, not a proportion: a hundred and '
                    'took ten, ten and took one — no tithe (Bekhorot 9:7)', [FX.NONE])
    ...
    if case == 'ninth_called_tenth':
        return cell(TN['ninth_called_tenth'], P, 'CALLED cold_run_yovel.tithe_naming({9: tenth, 10: ninth, 11: '
                    'tenth})[9] -> %r — the error rule compiled in the Jubilee engine (round 47) [IMPORT, '
                    'live call]' % TN['ninth_called_tenth'], ['consecrated'])
```

Read one cell. `cell(verdict, tag, why, effects)`:

- **the verdict** — `'counted_under_the_rod_the_tenth_holy'`: the answer, as a name;
- **the tag** — `I` means INK: the verse alone decides this;
- **the why** — the Hebrew the answer rests on, with its English, and the Mishnah row it will be graded against;
- **the effects** — `['consecrated']`: if a law fires this cell on a real event, THIS is what gets written on the ledger. `FX.NONE` means the cell decides something but writes nothing (a hundred taken as ten is simply not a tithe: no status changes).

`FX.validate(fx)` inside `cell` refuses any effect name not in the effect registry. A cell cannot invent a ledger operation.

The second branch shows the ink doing the work alone: הָעֲשִׂירִי ("the tenth") is an ordinal in Hebrew, so taking ten of a hundred is not what the verse says. The Mishnah agrees; the code did not need the Mishnah to reach it.

The third branch is the link. It is read in section 6.

---

## 5. The test rows and the run

Three of the runner's test rows (its `TESTS` list), quoted:

```python
('Bekhorot 9:7 — the pen, the small gate, the count, the tenth marked', tithe('procedure'), 'counted_under_the_rod_the_tenth_holy'),
('Bekhorot 9:7 — a hundred and took ten: not a tithe',                  tithe('took_ten_of_a_hundred'), 'not_a_tithe'),
('Bekhorot 9:8 (via the Jubilee engine) — the ninth called tenth: sanctified, eaten blemished', tithe('ninth_called_tenth'), 'sanctified_eaten_blemished'),
```

Each row is: a name that cites the Mishnah row, the cell the function returns, and the expected verdict typed by hand from the Mishnah row. The expected value is a literal. A guard (`World/step9/compile_guards.py`) reads the file and refuses an expectation that was computed from the engine's own answer; the print's line 9 says `guard: 41 test rows, every expected value a literal from the answer sheet [honest-pairing guard satisfied]`.

The run grades every row and prints one line per row. The tithe rows, from the print (lines 77-92):

```
OK  Bekhorot 9:7 — the pen, the small gate, the count, the tenth marked                          [INK]
     effects: consecrated
OK  Bekhorot 9:7 — not marked, counted lying or standing: tithed                                 [INK]
     effects: consecrated
OK  Bekhorot 9:7 — a hundred and took ten: not a tithe                                           [INK]
     effects: —
OK  Temurah 3:5 — the tithe substituted: both holy, not redeemed                                 [INK]
     effects: substitution, consecrated
OK  Bekhorot 9:1 — herd and flock not tithed together                                            [INK]
     effects: —
OK  Bekhorot 9:1 — sheep and goats tithed together ("and flock" — all flock one)                 [INK]
     effects: consecrated
OK  Bekhorot 9:8 (via the Jubilee engine) — the ninth called tenth: sanctified, eaten blemished  [IMPORT]
     effects: consecrated
OK  Bekhorot 9:8 (via the Jubilee engine) — the eleventh called tenth: a peace offering          [IMPORT]
     effects: consecrated
```

The grade for the whole runner (print lines 94-95):

```
MATRIX: 41/41 cells match the answer sheet
FRACTIONS: pure ink 25/41 (60%) · recorded moves 10/41 (24%) · answer-sheet 3/41 · data 0/41 · imports 3/41 · hypotheses 0/41
```

| tag | cells of 41 |
|---|---|
| INK — the verse alone | 25 |
| MOVE — a recorded argument | 10 |
| ANSWER-SHEET — the Mishnah's own rule, no ink under it | 3 |
| DATA — a quantity fed at run time | 0 |
| IMPORT — another runner's function, called live | 3 |
| HYPOTHESIS — ours, no teacher | 0 |

This is the measurement Part B's sitting 1 collects across all 79 runners. For this runner, six of the eight tithe cells stand on the verse alone, and two come through a link.

---

## 6. The link to another part of the program

The third branch did not decide anything itself. It read a value prepared at the top of the file (line 121-125):

```python
import cold_run_yovel as YOVEL
import cold_run_pesach as PESACH
TN = {'ninth_called_tenth':    YOVEL.tithe_naming({9: 'tenth', 10: 'ninth', 11: 'tenth'})[9],
      'plain':                 YOVEL.tithe_naming({9: 'ninth', 10: 'tenth', 11: 'eleventh'})[10],
      'eleventh_called_tenth': YOVEL.tithe_naming({9: 'tenth', 10: 'ninth', 11: 'tenth'})[11]}
```

In words: this runner loads the Jubilee runner (`cold_run_yovel.py`, the one that compiled Leviticus 25 and the rest of 27) and calls its function `tithe_naming`, handing it what the herdsman CALLED the ninth, tenth and eleventh animals. It asks for the ninth's fate and gets back `'sanctified_eaten_blemished'`. The print's line 7 is the receipt: `routing receipt: cold_run_yovel.tithe_naming() CALLED (3 namings); cold_run_pesach.firstborn(donkey) CALLED -> 'redeem with a lamb, else break the neck'`.

**Why the rule lives in the other runner.** The Jubilee runner was compiled first (round 47, 2026-09-05), and the rows for 27:32-33 were read in its docket; its own comment says the naming machine was written there because the review had found "the error rule never written". When the temurah runner was compiled later the same day, the rule already existed, so the new runner calls it rather than copying it. One rule, one home; everyone else calls.

**The registry row.** Every call between runners is declared in `World/step9/dependency_dispositions.yaml`, and a gate checks that the declared call matches a live import in the file. This link's row (line 313):

```yaml
- {from: temurah, to: yovel, disposition: CALL, link: reference, carries: value,
   why: "the valuation table and the tithe's naming — YV.tithe_naming, the valuation cells"}
```

- `disposition: CALL` — a live import exists and was verified;
- `link: reference` — the link review law's class: the verse itself names the institution (the tithe of 27:32), so the link needs no teacher; a `transfer` link, where a rule moves between two contexts on a shared word, would need a `taught_by:` naming the Talmud passage that taught it, or the gate refuses it;
- `carries: value` — what crosses the wire is a value (a verdict name), not a procedure or a count.

**The callee, and where its logic comes from.** The function in `cold_run_yovel.py` (line 641):

```python
def tithe_naming(calls):
    """calls: {position: name} for the ninth, tenth, eleventh to pass under
    the rod. THE TENTH IS HOLY by the ink (27:32); an ERROR sanctifies the
    neighbor it names 'tenth' (the Sifra's inclusion of the ninth and the
    eleventh from 'shall be holy' — LV27-23), and the eleventh only if the
    name 'tenth' was UPROOTED from the tenth (Mishnah Bekhorot 9:8's rule)."""
    tenth_uprooted = calls.get(10) != 'tenth'
    out = {}
    for pos in (9, 10, 11):
        nm = calls.get(pos)
        if pos == 10:
            out[pos] = 'tithe'                      # INK: העשירי יהיה קדש — whatever it was called
        elif pos == 9 and nm == 'tenth':
            out[pos] = 'sanctified_eaten_blemished' # MOVE: the neighbor named in error
        elif pos == 11 and nm == 'tenth':
            out[pos] = 'shelamim' if tenth_uprooted else 'not_sanctified'
        else:
            out[pos] = 'profane'
    return out
```

Three lines, three sources, each labeled:

- `pos == 10 → 'tithe'` is **INK**: הָעֲשִׂירִי יִהְיֶה קֹדֶשׁ ("the tenth shall be holy") — whatever the herdsman called it, the tenth to pass is the tithe. The verse says this.
- `pos == 9 and called 'tenth' → 'sanctified_eaten_blemished'` is a **MOVE**: the verse does not say the ninth becomes holy. Sifra Bechukotai Chapter 13 2-3 argues it (Beit Hillel: the verse that sanctified the tenth sanctified the ninth and the eleventh), and Mishnah Bekhorot 9:8 states the result and the ninth's fate (eaten when blemished). The code replays the argument as a branch and names the rows.
- `pos == 11 → 'shelamim' only if tenth_uprooted` is the Mishnah's closing rule in 9:8: the eleventh is sanctified only when the name "tenth" was taken away from the real tenth.

So the chain for the third cell is: temurah's `tithe('ninth_called_tenth')` → IMPORT → yovel's `tithe_naming` → a MOVE → Sifra Bechukotai Chapter 13 2-3 and Mishnah Bekhorot 9:8 → the unit's claim LV27-23, where those rows were first read. In the matrix the cell counts as IMPORT, not as INK, because this runner did not derive it from the verse; the callee's own matrix counts it as a MOVE.

---

## 7. The law on the tape

A function answers a question when asked. A law acts when something happens. The runner's law is `law_temurah(event, world)` (line 340). The tape (`cold_run_sequence.py`) imports the runner at line 79 and pairs it with its law in the install list at line 139; the daemon registry (`World/step9/daemon_dispositions.yaml`, lines 1318-1328) says where and what it watches:

```yaml
law_temurah:
  file: cold_run_temurah.py
  wraps: temurah (Lev 27:9-15, 26-33 — the consecration, the substitution, the redemption, the devotion, the tithe)
  given_at: Lev 27:9
  installed_by: called_from_the_tent
  watches:
    thing_consecrated:    [consecrated]
    substitute_declared:  [substitution, consecrated, lashes, redemption_right]
    consecrated_redeemed: [adds_fifth, redemption_right, redeem_or_break]
    thing_devoted:        [most_holy, due_to_priest, put_to_death, consecrated]
    herd_tithed:          [consecrated, substitution]
```

Read the last line: when an event of kind `herd_tithed` passes on the tape, this law may write `consecrated` or `substitution`, and nothing else. The branch of the law that handles it (lines 396-402):

```python
if k == 'herd_tithed':
    o = event['owner']; t = event['subject']; c = tithe(event.get('case', 'procedure')); out = []
    if 'consecrated' in c['fx']:
        out.append(E_('consecrated', t, cp=o, value=c['v'], law='F5 [INK 27:32 "all that passes under the rod, the TENTH shall be holy" — %s]' % c['why'][:90]))
    if 'substitution' in c['fx']:
        out.append(E_('substitution', t, cp=o, value=c['v'], law='F5 [INK 27:33 "if he substitutes it, it and its substitute shall be holy, it shall not be redeemed" — %s]' % c['why'][:70]))
    return out
```

The law does not decide anything itself. It takes the event's case, calls the same `tithe(case)` the tests graded, and turns the cell's effects into ledger entries: the subject is the animal, the counterparty the owner, the value the cell's verdict, and the entry's source is the verse with the cell's reason.

The event's kind is registered too. `event_vocabulary.yaml` line 2230, `herd_tithed`: form `case`; witnessed by Lev 27:30 and 27:32 (the Hebrew of both, with English, is in the entry); consumed by `law_temurah` into `consecrated, substitution`; fields `owner, case, calls`. And the effect is registered: `effect_vocabulary.yaml` line 588, `consecrated` — `ledger_op: status`; its Hebrew is 27:9's כֹּל אֲשֶׁר יִתֵּן מִמֶּנּוּ לַיהוָה יִהְיֶה־קֹּדֶשׁ ("all that he gives of it to the LORD shall be holy"); its ink seats are the nine verses of chapter 27 that carry the word holy.

---

## 8. The ledger entry — what the world remembers

`one_tithe_event.py` in this folder builds a world with only this law, submits two `herd_tithed` events on day 1 (a herd tithed by the procedure; a ninth animal called "tenth"), and prints what was written. The print (`prints/one_tithe_event_2026-10-02.out`):

```
ENTITY the-herd — ledger entries: 1
    {"effect": "consecrated", "subject": "the-herd", "counterparty": "the-herdsman", "amount": null, "due": null,
     "value": "counted_under_the_rod_the_tenth_holy",
     "source_law": "F5 [INK 27:32 \"all that passes under the rod, the TENTH shall be holy\" — כל אשר יעבר תחת השבט העשירי יהיה קדש (all that passes under the rod, the TENTH shall be ho]",
     "case_source": "Lev 27:30-33; Mishnah Bekhorot 9:7 — the example",
     "bound": [0, null], "written_by": "law_temurah", "op": "status", "day": 1, "year": null, "open": false, "seq": 0}
ENTITY the-ninth-animal — ledger entries: 1
    {"effect": "consecrated", "subject": "the-ninth-animal", "counterparty": "the-herdsman", ...,
     "value": "sanctified_eaten_blemished",
     "source_law": "F5 [INK 27:32 \"all that passes under the rod, the TENTH shall be holy\" — CALLED cold_run_yovel.tithe_naming({9: tenth, 10: ninth, 11: tenth})[9] -> 'sanctified_eat]",
     "case_source": "Lev 27:32; Mishnah Bekhorot 9:8 — the example",
     "bound": [0, null], "written_by": "law_temurah", "op": "status", "day": 1, "year": null, "open": false, "seq": 1}
```

Field by field: `effect` is the registered name; `subject` the entity the status is written on; `counterparty` the owner; `value` the cell's verdict; `source_law` the verse, with the cell's reason — and for the second entry, the receipt of the call into the Jubilee runner; `case_source` what the event cited; `written_by` the law; `op: status` the ledger operation; `day 1` when; `open: false` because a status is not a debt awaiting payment. The log beneath it shows the order: EVENT, then WRITE, each stamped `fired_by: ['law_temurah']`.

This is the effects law in one picture: the law wrote on the herd's ledger. It did not add a line to the tape. The tape stays the Torah's events; the ledgers hold what the laws did to the world.

---

## 9. The whole path in one line

verse (27:32) → the unit's claim LV27-23 (the tree, the rows) → the dockets (which rows are LAW, which are the Sifra verbatim) → the function `tithe` (a cell per case, tagged) → the test rows (the Mishnah's verdict as a literal) → the print (41/41; the fractions) → the law `law_temurah` on the tape at 27:9 → an event `herd_tithed` → an entry `consecrated` on the herd's ledger.

And the side path, for the two cells the verse does not decide alone: `tithe('ninth_called_tenth')` → IMPORT → `cold_run_yovel.tithe_naming` → a MOVE → Sifra Bechukotai Chapter 13 2-3 and Mishnah Bekhorot 9:8 → the registry row `from: temurah, to: yovel, CALL, reference, carries: value`.

---

## 10. How these will be named from here on

- "**the temurah runner**" means the file `World/step9/cold_run_temurah.py`; every runner is `cold_run_<name>.py` in that folder.
- "**the function tithe in temurah**" means one `def` in that file that returns cells by case.
- "**temurah calls yovel's tithe_naming**" means a live import at the top of the temurah file plus a CALL row in the dependency registry; "the edge" is that row; "reference" or "transfer" is its class under the link review law.
- "**a cell**" is one answer with its tag; "**an INK cell**" rests on the verse alone; "**a MOVE**" is a Sifra or Talmud argument replayed as a branch, with the row named; "**an IMPORT**" is another runner's function called live; "**a HYPOTHESIS**" is ours with no teacher and is never counted as compiled.
- "**the law law_temurah**" or "**the daemon**" is the function the tape installs; "**it watches herd_tithed**" means the kind is in its watch list; "**it writes consecrated**" means that effect goes on a ledger.
- "**the tape**" is `cold_run_sequence.py`; "**the matrix**" and "**the fractions**" are the runner's own print; "**the print**" is the file in `prints/` the number was read from.

## Evidence

- `prints/cold_run_temurah_2026-10-02.out` — the runner's full print of 2026-10-02 (101 lines; the matrix, the fractions, the routing receipt, the watch coverage).
- `prints/one_tithe_event_2026-10-02.out` — the two events and their ledger entries; the script `one_tithe_event.py`.
- The sources quoted: `World/step9/cold_run_temurah.py` lines 121-125, 286-323, 340, 396-402; `World/step9/cold_run_yovel.py` lines 641-659; `World/step9/dependency_dispositions.yaml` line 313; `World/step9/daemon_dispositions.yaml` lines 1318-1328; `World/step9/event_vocabulary.yaml` line 2230; `World/step9/effect_vocabulary.yaml` line 588; `logic/units/lev_27_vows_valuations.yaml` claim LV27-23; the two dockets named in section 2.

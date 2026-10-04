# Part B, sitting 2 — ARE THE MOVES RULES OR PATCHES? (2026-10-04)

**The owner's word:** "ok run sitting 2." **The answer in one line:** the moves are the tradition's own forms, not one-off patches: of the thirty registered forms, twenty-seven are the tradition's by the catalog's own account and twenty-one recur across chapters or runners; of 4,455 recorded moves in the 78 runners, 87 percent name a shelf row and 11 percent cite the program's own earlier line, and only 92 (2.1 percent) record no teacher at all. **Verdict:** SUPPORTS, with two limits — seven in ten citations record who taught but not how the inference ran, and the three forms that are our own names (M-22, M-23, M-24) are where sitting 5 must look.

## 1. What was measured, and how

The question is the plan's Part B, row 2: the move catalog's forms against the moves actually used — how many distinct forms, which recur, how many are used once. A **rule** here means a form or a teaching used the same way in more than one place; a **patch** means a reading made for one cell and never seen again.

Two layers were counted, both read-only, by `moves_census.py`:

- **The catalog** (`logic/MOVE_CATALOG.md`, 30 entries M-01 to M-30): each entry's registration date, its middah line (the tradition's own name for the inference, where the entry gives one), the Torah chapters its exemplars cite, the shelf rows it cites, the runner files that cite its id, and the ⚠ GENERALIZATION flag that marks a form as our own name for a shape. Each form's **standing** is a hand reading of its middah line into four classes, printed beside the line in the tables: EXACT (the entry says the move is a named middah of the thirteen), FAMILY (a middah family or the tradition's own named operator), PRACTICE (a practice the tradition performs that no middah names), OURNAME (the flag).
- **The cells**: every recorded move in the 78 runners, read from the source by Python's own parser (no runner was run). The runners record a move in three families of form: the trail form `move(source, note)` in 45 runners; the class-constant form `cell(value, M, source)` and `(value, M, source)` tuples in 27; and the first runners' row forms (a `'RECORDED'` tuple, a `{'prov': 'RECORDED'}` dict, `put(..., 'A-FORTIORI [...]')`) in 6. The parser met those forms over nine passes, each pass adding a form of record the print showed it had missed (a module alias, "by the X engine (CALL)", the Numbers runners' "CALLED cold_run_x.f", a Sifra section cited without the word Sifra, a folio without its tractate, a frozen unit, a format placeholder glued to a tractate name). The coverage check against sitting 1's counts: **4,455 citations against 4,404 move cells (101.2 percent)**; two runners fall short (the wood-gatherer 20 of 26, Zelophehad 33 of 49) because a loop builds several cells from one string, and the trail form records several teachings at one cell.

Inside each citation the census read the **rows** named (by tractate and folio, by Mishnah chapter and row, Sifra section, Sifrei piska, Mekhilta, Onkelos, the midrash collections, the commentators, the tape's own runners by call) and searched a dictionary of **form words** (a fortiori, verbal analogy, founding case, comparison, routing, the fence, the call, read back, second seat, revocalization, inclusion, dispute, a catalog id). The dictionary is the script's data and is printed with its counts and samples.

## 2. The thirty forms

| id | the form | standing | chapters its exemplars cite | runners citing the id | runners using its own word | recurring by the record |
|---|---|---|---|---|---|---|
| M-01 | the diff | PRACTICE | 0 | 0 | 0 | no |
| M-02 | the a fortiori | EXACT (I1) | 0 | 0 | 39 | yes |
| M-03 | the comparison | FAMILY | 0 | 0 | 8 | yes |
| M-04 | the routing | PRACTICE | 1 | 0 | 6 | yes |
| M-05 | the threshold parse | PRACTICE | 0 | 0 | 0 | no |
| M-06 | the generalization | EXACT (I3) | 1 | 0 | (2, shared) | no |
| M-07 | the cross-module import | FAMILY | 16 | 4 | 54 | yes |
| M-08 | the exemplar generalization | EXACT (I3) | 1 | 0 | (2, shared) | no |
| M-09 | the keyword dictionary | PRACTICE | 0 | 1 | 0 | no |
| M-10 | the pointer fetch | FAMILY | 6 | 0 | 0 | yes |
| M-11 | the word-order read | FAMILY | 2 | 1 | 0 | yes |
| M-12 | the grammatical-number hook | FAMILY | 2 | 2 | (7, shared) | yes |
| M-13 | the clause-position read | FAMILY | 0 | 0 | 0 | no |
| M-14 | the doubling arithmetic | FAMILY | 0 | 0 | (7, shared) | no |
| M-15 | the voice read | PRACTICE | 1 | 0 | 0 | no |
| M-16 | the revocalization read | FAMILY | 4 | 7 | 13 | yes |
| M-17 | the tension resolution | FAMILY | 2 | 1 | 0 | yes |
| M-18 | the freed-token reassignment | FAMILY | 9 | 3 | 0 | yes |
| M-19 | the template broadcast | EXACT (I3) | 1 | 0 | (2, shared) | no |
| M-20 | the warning completion | FAMILY | 5 | 2 | 0 | yes |
| M-21 | the intersection solve | FAMILY | 2 | 2 | 0 | yes |
| M-22 | the run read back into the spec | OURNAME ⚠ | 20 | 9 | 13 | yes |
| M-23 | the second seat's delta | OURNAME ⚠ | 20 | 7 | 17 | yes |
| M-24 | the repetition test | OURNAME ⚠ | 12 | 1 | 0 | yes |
| M-25 | the article as the distinguished member | FAMILY | 3 | 0 | 0 | yes |
| M-26 | the accent read | PRACTICE | 12 | 1 | 0 | yes |
| M-27 | the speaker split | PRACTICE | 3 | 0 | 0 | yes |
| M-28 | the letter read | PRACTICE | 3 | 1 | 0 | yes |
| M-29 | the exemplar's limbs | PRACTICE | 3 | 0 | 0 | yes |
| M-30 | the retreat | FAMILY | 2 | 0 | 0 | yes |

**Standing:** EXACT 4, FAMILY 14, PRACTICE 9, OURNAME 3 — twenty-seven of thirty are the tradition's own forms by the catalog's own middah lines; three are our names for shapes the teachers used, each flagged in the catalog itself. **Recurrence by the record:** 21 forms recur (exemplars in two or more Torah chapters, or two or more runners naming the form by id or by its own word); 9 sit at one chapter with at most one runner naming them (M-01, M-05, M-06, M-08, M-09, M-13, M-14, M-15, M-19). A word shared by several forms (the founding case by M-06, M-08 and M-19; inclusion by M-12 and M-14) is shown but decides nothing. **Ids named in code:** 14 of 30; the first six forms, registered from the first runner on 2026-09-02, are never cited by id — three of them (a fortiori, comparison, routing) are cited by their word in 39, 8 and 6 runners.

## 3. What a citation names

| what the citation names | citations | share | by book |
|---|---|---|---|
| a shelf row (Talmud, Mishnah, Tosefta, Sifra, Sifrei, Mekhilta, Onkelos, a midrash collection, a commentator) | 3,875 | 87.0% | Genesis 392, Exodus 426, Leviticus 772, Numbers 1,343, Deuteronomy 942 |
| the tape by call only — the program's own earlier line | 474 | 10.6% | Exodus 2, Leviticus 6, Numbers 184, Deuteronomy 282 |
| the compile's own note (the readback forms, the recon, the census, a computed reading) | 41 | 0.9% | Genesis 1, Exodus 3, Numbers 9, Deuteronomy 28 |
| a shelf named without its row | 37 | 0.8% | Exodus 13, Leviticus 1, Numbers 16, Deuteronomy 7 |
| the Bible's own verse as a reference or a run citation | 14 | 0.3% | Exodus 2, Numbers 6, Deuteronomy 6 |
| a catalog id only | 9 | 0.2% | Genesis 1, Exodus 3, Leviticus 1, Numbers 4 |
| a frozen unit — our own earlier reading | 3 | 0.1% | Genesis 3 |
| nothing the parser could read | 2 | 0.0% | Leviticus 1, Numbers 1 |

Ninety-eight percent of the recorded moves name either a teacher's row or the program's own earlier line. The 92 that name neither (the notes, the unlocated shelves, the bare ids, the frozen units, the two blanks) are the exception list — every one is in the tables' section E with its class, and they are the first thing sitting 5 opens.

## 4. The rows — reuse

| | count |
|---|---|
| shelf-row mentions inside the 4,455 citations | 7,586 |
| distinct shelf rows | 5,847 |
| rows cited twice or more | 1,253 (carrying 2,992 mentions, 39.4%) |
| rows cited once | 4,594 (60.6% of mentions) |
| rows reaching two or more runners | 429 |
| the tape called | 1,596 calls to 76 callee runners from 51 calling runners |

By shelf: the Babylonian Talmud 4,349 mentions (3,003 with the tractate named, 1,346 a folio with the tractate implied by the cell), the Mishnah 1,217 (901 named, 316 as a bare tractate chapter and row), the Sifrei 852, the Sifra 721, Bereshit Rabbah 181, the Mekhilta 79, the Tosefta 69, Onkelos 53.

**A row cited once is not a patch.** A teaching about one verse is cited at that verse; sixty percent of mentions falling on rows cited once is the shape of a verse-by-verse compile, not of invention. The test of reuse is the 429 rows that reach two or more runners and the hubs among them: Mishnah Sanhedrin 7:6 (the idolater's acts) in 8 runners; Mishnah Makkot 3:2 (the lashes list) 9 times in 3; Mishnah Makkot 3:5 8 times in 2; Sifrei Bamidbar 118:1 8 times in the Korach runner; Mishnah Bekhorot 4:1 7 times in 2; Seder Olam Rabbah 9:2 (the chronology) in 4; Sifrei Devarim 53:1 in 4; Babylonian Talmud Arakhin 15a:14 (the ten trials) in 3; Rambam named 7 times in 3. Every row cited twice or more is in the tables' section C; every callee with its callers in C2.

**The tape by call is the most used move.** The cross-module import (M-07) is one form, cited 1,596 times across 51 of the 78 runners: the ordinances engine called 72 times from 17 runners, the erection 68 from 18, Numbers 19-21 (the red heifer, the serpent, Sihon) 64 from 20, the seven nations 62 from 15, the Exodus story 60 from 19, the Horeb charge 60 from 16. In Deuteronomy 282 citations cite nothing but the tape; this is the readback's form, a retelling graded against the line it retells.

## 5. The form words — the three the plan named

Of 4,455 citations, **1,371 (30.8 percent) carry a word that names the inference's form**; the rest name the row and not the form.

| form word | citations | runners |
|---|---|---|
| the tape by call (M-07) | 1,138 | 54 |
| a dispute recorded (two opinions kept) | 87 | 43 |
| a fortiori (I1; M-02) | 77 | 39 |
| the verbal analogy (I2) | 59 | 34 |
| a catalog id named | 38 | 19 |
| the second seat's delta (M-23) | 32 | 17 |
| revocalization, the ketiv and the qere (M-16) | 22 | 13 |
| the run read back (M-22) | 17 | 13 |
| comparison, "just as" (M-03) | 15 | 8 |
| the fence, self-labeled | 14 | 12 |
| routing (M-04) | 9 | 6 |
| inclusion, ribbui (the repeated token) | 7 | 7 |
| the founding case (I3) | 2 | 2 |
| context (I12) | 2 | 2 |
| two verses that contradict (I13) | 2 | 2 |
| two verses as one | 1 | 1 |
| general and particular (I4 to I7) | 0 | 0 |

The plan named three forms to look for. **The verbal analogy** appears by name in 59 citations across 34 runners — every one a teacher's analogy cited, as the link review law requires, since the machine may enumerate shared tokens but never license an analogy of its own; whether each of the 59 has its teacher named beside it is sitting 5's check. **Two verses as one** appears once by name. **The fence** appears by its own signature in 14 citations across 12 runners, and six more cells carry the SAGES or FENCE class outright (the offerings and the species runners) — the tradition's self-labeled safeguards are kept apart from the moves, never counted as compiled from the ink.

## 6. The finding

The catalog is a registry of the tradition's forms, not of our inventions. Twenty-seven of thirty entries place their move in the tradition's own vocabulary — four as a named middah of the thirteen, fourteen in a middah family or under the tradition's own name for the operator (the al-tikrei reading, the freed clause, the inclusion after inclusion, the pincer argument), nine as a practice the tradition performs without naming it (reasoned analysis, the lexicon, sorting derivatives under primaries, the accent layer). The three that are ours are flagged in the catalog as generalizations and are the heaviest-attested entries in it: twenty chapters each for the run read back and the second seat's delta, twelve for the repetition test.

The record of use is uneven in a telling way. The six forms registered from the first runner are never cited by id — the ids came later — but three of them are cited by their own word in dozens of runners. The nine single-seat forms are each the tradition's own practice registered from one exemplar (the diff, the threshold parse, the keyword dictionary, the clause-position read, the doubling arithmetic, the voice read, and three founding-case forms); by the record they recur nowhere, and the record does not say whether they were used unlabeled.

At the cell level the moves are overwhelmingly cited teachings: 87 percent name a shelf row, 11 percent the program's own line. The 92 citations with neither are the compile talking to itself — the readback forms, the recon, a computed count, a frozen unit of our own — recorded in the move slot because the trail form had no other slot for them.

## 7. The verdict

**SUPPORTS.** The moves are rules by both readings. At the form level the catalog's entries are the tradition's forms, flagged where they are ours, and twenty-one of thirty recur across chapters or runners. At the cell level the moves are cited teachings and live calls into the program's own earlier lines; the share that names no teacher is two in a hundred and is listed exactly.

**What counts against the method, as measured.** Seven in ten citations record who taught and not how the inference ran, so the form-level census stands on the catalog and on 31 percent of the record; a per-citation reading of the form is owed and is too large for one sitting (3,084 citations). The three our-name forms carry 52 chapters of exemplars between them, and a generalization of ours is exactly where a reading chosen to pass a cell could hide behind a teacher's row — the plan's sitting 5. Nine forms recur nowhere by the record. The recording form itself was not uniform: three families, nine passes of the parser to read them all.

**The honest limits.** The standing classes are a hand reading of each entry's middah line, printed beside the line. The form words are a dictionary; "comparison" and "just as" also occur as plain English. A bare "tractate chapter:row" is read as a Mishnah row; a bare folio as the Talmud with its tractate implied by the cell. The tape's call count counts mentions, one per callee per citation. The two short runners are short by loops, not by missing moves.

**What it opened.** The 92 teacherless citations as sitting 5's exception list (tables, section E, by class). The per-citation form reading, sampled at sitting 5 rather than done whole. The nine single-seat forms: a sitting could search the runners for each form's shape unlabeled. The move slot's second use as a note slot in the trail form: a record-forms debt (a NOTE kind beside INK, MOVE and DATA).

## Evidence
- `moves_census.py` (the standing classes and the form-word dictionary are its data); `prints/moves_census_2026-10-04.out` (the print every number here was read from); `MOVE_TABLES_2026-10-04.md` (1.5 MB: A the thirty forms with their middah lines; B every runner's row; C every shelf row cited twice or more; C2 every callee with its callers; D the form words with samples; E every one of the 4,455 citations with its class, its rows and its string; F the six SAGES and FENCE cells).
- `INK_TABLES_2026-10-03.md` (sitting 1's per-runner move counts, the coverage check); `logic/MOVE_CATALOG.md` (the thirty entries, read in place); the 78 runners' source under `World/step9/`, parsed and not run.

---
**CORRECTION (sitting 5, 2026-10-04):** the 92 citations "naming no teacher" above were 66 once the parser was extended (Onkelos cited without its book name, tractates spelled with an apostrophe, a Sifrei piska by position, a Tanchuma Buber row — 26 real teachers); of the 66, 41 are the compile's own notes written into the move slot. See `SITTING_B5_circularity_2026-10-04.md`, section "Correction to sitting 2".

# Part B, sitting 3 — DOES THE MISHNAH BEHAVE LIKE AN ANSWER SHEET? (2026-10-04)

**The owner's word:** "start the next step in the study." **The question in plain words:** the method treats the Mishnah as the answer sheet, the table of decided cases the code is graded against. Does the Mishnah actually behave like one: are its rows decided cases the code can reproduce, how much of it has been used that way, what happens where a row carries two opinions, and does the code carry the Mishnah's own labels when the Mishnah says a rule is the sages' and not the Torah's? **The answer in one line:** where the Mishnah was used, it behaved like an answer sheet — every graded row matched, the rows the reading judged to be decided law were the ones graded, and the rows with two opinions were graded at the same rate as the rest — but only three units in ten have been used at all, three tractates not once, and the code did not carry the Mishnah's own "this is the sages'" labels into its cells. **Verdict:** SUPPORTS for the answer-sheet behavior where it was tested; one claim of Part A contradicted (the self-label carry).

## 1. What was measured, and how

The Mishnah on the local shelf is 63 tractates, 525 chapters, 4,192 units (one unit = one numbered paragraph, chapter:paragraph), Hebrew in `Data/mishnah_*_he.json` with the English export beside it. The census (`answer_sheet_census.py`, read-only, no runner run) counted four things for every unit:

- **Read:** does the unit stand as a row in any docket or reading ledger under `logic/oral_triage/`, and what verdict did the reading give it (LAW a decided case that feeds a cell, CONTEXT, MATERIAL, DISPUTE, ROUTED a classification row, OUTSIDE the span, and so on)? Sitting 5's ledger index supplies this; its verdict parse was corrected here to read past the link bracket on a row, which also moved sitting 5's verdict line (corrected there).
- **Graded:** does the unit appear on a graded case line (OK or PASS, or an "answer sheet:" header) in the 78 runners' prints of 2026-10-03, and with which class of evidence did the cell pass (INK, MOVE, ANSWER-SHEET, DATA, IMPORT, SAGES, FENCE, HYPOTHESIS; the Numbers trail prints carry no tag)?
- **Disputed:** does the unit carry two opinions? The definition is the Hebrew's own: two or more occurrences of אוֹמֵר ("says", omer), or וַחֲכָמִים ("and the sages", va-chakhamim), or דִּבְרֵי רַבִּי ("the words of Rabbi X", divrei Rabbi). For the disputed units graded, the case line and its continuation were read for the authorities named.
- **Self-labeled:** does the unit itself say where a rule comes from? Seven phrases, each a hand reading glossed in the print: מִן הַתּוֹרָה ("from the Torah", min ha-Torah), סוֹפְרִים ("the scribes", sofrim — "the words of the scribes"), לְהַרְחִיק ("to distance", le-harchik — "to distance a man from transgression"), מִדּוֹת חֲכָמִים ("the measures of the sages", midot chakhamim), גָּזַר ("decreed", gazar — a decree), תִּקֵּן ("enacted", tiken — an enactment), לְמֹשֶׁה מִסִּינַי ("to Moses from Sinai", le-Moshe mi-Sinai — "a law to Moses from Sinai").

Match rates are not in question: sitting 1 found every matrix full, 7,772 of 7,772 cells. What varies is coverage and the class of evidence.

## 2. How much of the Mishnah has been used, and how

| | units | share |
|---|---|---|
| the Mishnah | 4,192 | |
| read as a docket or ledger row | 2,469 | 58.9% |
| graded as a test case in a runner | 1,251 | 29.8% |
| read and graded | 1,225 | |
| graded but never a ledger row | 26 | |

**The reading's verdicts on the 2,469 read units** (a unit may carry several across files): LAW 1,441; CONTEXT 653; CREDIT or CREDITED 409 (read in an earlier ledger); MATERIAL 353; DISPUTE 184; ROUTED 179 (a classification row, the input sorted onto an existing branch); OUTSIDE 62; DATA 9; EXCLUDED 7; NOT-BEARING 6; DERIVATION 6; QUOTE 4; REFERENCE 1; no verdict on the row's own line 470. So of the Mishnah rows the reading opened, roughly six in ten were judged decided law a cell could answer, and the rest were context, routing, or outside the span. That is what an answer sheet mixed with commentary looks like: the Mishnah is a verdict table in part and a textbook in part, and the reading sorted the two.

**The class of evidence on the 2,359 graded case lines naming a Mishnah row:** MOVE 819; trail without a tag 494 (the Numbers runners); ANSWER-SHEET 462; INK 272; IMPORT 142; DATA 98; the "answer sheet:" header 55; FENCE 3; HYPOTHESIS 2. The sheet's rows are reproduced, mostly through a named argument, in 272 lines by the verse alone, and in 462 by stating the sheet's own row (sitting 5's answer-sheet-only count).

**By tractate.** The tractates that implement the compiled law were read whole and graded heavily; the rest were barely touched. Read in full (every unit a ledger row): 21 tractates, among them the offerings (Menachot, Zevachim 91%), the firstlings (Bekhorot 95%), the vows (Nazir), the heifer (Parah), the valuations (Arakhin), the sanctions (Keritot, Horayot). Most graded, as a share of the tractate: Kinnim 100%, Horayot 90%, Keritot 86%, Zavim 84%, Nazir 77%, Bekhorot 74%, Peah 71%, Orlah 69%, Parah 67%, Sanhedrin 65%, Taanit 65%, Menachot 62%, Zevachim 60%, Sotah 60%. Never read and never graded: Demai (doubtful produce), Oktzin (stems), Tevul Yom (the one who immersed by day). Under one unit in ten graded: Gittin 1%, Tahorot 1%, Makhshirin 2%, Eruvin 3%, Kelim 4%, Eduyot 5%, Ketubot 5%, Meilah 5%, Yadayim 5%, Shabbat 6%, Beitzah 7%. The pattern follows the Torah's own law spans: the Mishnah's Sabbath, divorce, vessels and purities tractates have little Torah text to be graded against, and the method has not reached them. Every tractate's row is in the tables' section A.

**The 26 graded units that stand in no ledger** (Bava Batra 10:8, Bava Kamma 5:4, Bava Metzia 7:2, Chullin 4:1, Ketubot 3:4, Megillah 1:5, Moed Katan 1:7, the Negaim rows of the marks runner, and the rest) are cases the first runners and the narratives graded from the Mishnah export directly, before the docket rule, or by a topic route the ledgers did not record. They are a reading debt, listed in the print.

## 3. The rows with two opinions

**1,260 of the Mishnah's 4,192 units (30.1 percent) carry two opinions** by the Hebrew's own markers. Of them 748 were read and **376 graded as test cases, 30.1 percent of all graded units**: the same share as in the Mishnah as a whole. The code did not avoid the disputed rows.

What the reading said of the disputed rows it read: LAW 383 (a decided case in spite of the dispute, usually because the Mishnah states the ruling anonymously beside the attributed view), CONTEXT 178, DISPUTE 136 (the dual track kept), CREDIT 122, MATERIAL 112, ROUTED 44, OUTSIDE 16, no verdict on the line 177, the rest small. What the cells did with them, by the class on their 686 case lines: MOVE 243, ANSWER-SHEET 158, trail 145, INK 50, IMPORT 45, DATA 35, header 9, HYPOTHESIS 1.

**How the case line treats the dispute,** read from the line and its continuation: no authority named, the verdict stated bare, 548; one authority named 52; two or more opinions named on the line 39; routed as data 35; the sages alone named, the majority taken, 12. The case lines are terse labels, so a bare verdict on the line does not mean the cell ignored the dispute; the argument is often in the cell's source string, which sitting 2 found naming a dispute in 87 citations across 43 runners. But it does mean the print, the method's own public face, shows one side in four lines of five. Every disputed graded unit is in the tables' section B with its Hebrew, its English, its class and its line, for anyone to read the treatment row by row.

## 4. The Mishnah's own labels, and whether the code carried them

Part A claims: "Where the Mishnah itself labels a layer as the sages' addition or a fence, the code carries that label and not 'ink'." The census tested it.

| the Mishnah's phrase | units | read | graded | the classes on the graded lines |
|---|---|---|---|---|
| "from the Torah" (min ha-Torah) | 14 | 9 | 7 | ANSWER-SHEET 10, MOVE 8, INK 2, header 1 |
| "the words of the scribes" (divrei sofrim) | 18 | 11 | 6 | ANSWER-SHEET 5, MOVE 2, trail 2, IMPORT 1 |
| "to distance a man from transgression" (le-harchik) | 3 | 1 | 1 | MOVE 1, ANSWER-SHEET 1 |
| "the measures of the sages" (midot chakhamim) | 1 | 1 | 1 | trail 6, MOVE 1 |
| a decree (gazar, gezerah) | 22 | 13 | 5 | ANSWER-SHEET 3, MOVE 3, trail 2, INK 1 |
| an enactment (tiken, takanah) | 31 | 14 | 6 | MOVE 4, INK 2, trail 1 |
| "a law to Moses from Sinai" (le-Moshe mi-Sinai) | 3 | 1 | 0 | — |
| all self-labeled units | 90 | 49 | 25 | |

The sages'-own labels (the scribes, the distance, the measures, the decree, the enactment) mark 75 units. Nineteen of them were graded as cases. **Zero of the nineteen carry the SAGES or FENCE class.** The whole code carries five such cells (three FENCE, two SAGES), in the offerings and the species runners, and none of the five sits on a unit the Mishnah itself labels. The code did record the sages' layer in words: sitting 2 found the fence named in 14 citations across 12 runners. But as a class of evidence, the thing Part A says the cell carries, it is absent where the Mishnah's own text calls for it. Three units carry "a law to Moses from Sinai"; one was read, none graded. Every self-labeled unit is in the tables' section C with its Hebrew, its English and what the code did with it.

## 5. The finding

Where the Mishnah was used, it behaved as the method says: a table of decided cases. The rows the reading judged to be law were the rows graded; every graded row matched; the disputed rows were graded at the Mishnah's own rate, not skipped; and the reading sorted the Mishnah's other voices (context, routing, outside the span) away from the verdict table before the code was written. The coverage follows the Torah's own law: the tractates with Torah text to grade against were read whole and graded in large part, and the tractates whose subject the Torah barely writes (the Sabbath's labors, divorce, vessels, the purities) are still largely unread.

Two things the test exposed. The print shows one side of a dispute in four case lines of five, and the dual track, where it exists, lives in the cell's source string rather than on the graded line. And the Mishnah's own labeling of a rule as the sages' is not carried as a class: of the nineteen self-labeled units graded, none is marked SAGES or FENCE. Part A's sentence on this is wrong as written and should be corrected.

## 6. The verdict

**SUPPORTS**, for the answer-sheet behavior where it was tested: 1,251 units graded, all matched, the law rows the ones chosen, the disputes not dodged. **One claim of Part A contradicted:** the code does not carry the Mishnah's own self-labels as a class.

**What counts against the method, as measured.** Three units in ten used; three tractates never opened; eleven tractates under one unit in ten. Four disputed case lines in five show a bare verdict. Nineteen self-labeled units graded without the label. Twenty-six graded units in no ledger.

**The honest limits.** The dispute marker is the Hebrew's "says" twice, "and the sages", or "the words of Rabbi X"; a dispute phrased otherwise is missed, and a unit quoting two speakers in agreement is counted. The self-label roots for decree and enactment also catch ordinary uses of those verbs. "Graded" means a case line of the print named the row; the trail-form prints of Numbers name a case's sources on one line, so a Mishnah row named there as a source counts as graded. The classes are the prints' own tags.

**What it opened.** Part A's self-label sentence to be corrected. A relabel debt: the nineteen self-labeled units graded, and the 311 Mishnah-only moves of sitting 5, to carry the SAGES or ANSWER-SHEET class. The 26 unledgered graded units as a reading debt. The disputed case lines' treatment as a hand-reading sitting over the 686 lines, or a print form that shows both opinions where the cell keeps both.

## Evidence
- `answer_sheet_census.py` (the dispute definition, the self-label phrases with their glosses, and the authority list are its data); `prints/answer_sheet_census_2026-10-04.out` (the print every number here was read from); `ANSWER_SHEET_TABLES_2026-10-04.md` (A the 63 tractates with units, read, graded, classes, verdicts, disputed and self-labeled counts; B every disputed unit graded, with its Hebrew, English, class, treatment and line; C every self-labeled unit with what the code did; D every graded case line naming a Mishnah row).
- `Data/mishnah_*_he.json` and `Data/sefaria_export/Mishnah_*/en.json` (the text); `logic/oral_triage/` (the ledgers, through sitting 5's index); `prints/runners_2026-10-03/` (the case lines); `logic/MISHNAH_TOPICS.md` (the tractates' names and glosses).

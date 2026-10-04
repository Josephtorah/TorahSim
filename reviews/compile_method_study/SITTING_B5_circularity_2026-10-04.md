# Part B, sitting 5 — IS THE METHOD CIRCULAR? (2026-10-04)

**The owner's word:** "run sitting 5." **The question in plain words:** when the bare verse was not enough and a Talmud passage was brought in to decide a cell, was that passage picked only because it made the test pass? **The answer in one line:** no, in the main. Nine in ten of the passages the moves cite were already rows of the chapter's own docket, read whole and graded before the chapter's cells were written; one in a hundred stood in no ledger at all when its runner was written, and every one of those names its passage and what it says. **Verdict:** SUPPORTS, with the exposure listed exactly: 133 passages outside every ledger at the time of writing, 774 cells resting on the Mishnah's own row, and the fact that no runner was ever graded before its moves, because the method writes the teacher into the cell first.

## 1. The three tests the plan named, and what was measurable

The plan's row 5 named three tests. **The first graded run's score before any move** does not exist as a measurement, and the record says why: the method's order is docket, design, runner, grade. The teachers are written into the cells with the docket open, and the first graded run is the first run. The maps record 28 first graded runs, all 28 full (section 6). **Moves per cell** is measured in section 5 as the passages one move stacks. **Whether a passage argues the point on its own or was found by searching for the answer** is the heart of it, and the record offers a sharp proxy: the dockets. For every chapter a docket or reading ledger was built before the compile, from the shelf's own links to the chapter's verses and from the spines read whole in verse order, each row graded LAW, DERIVATION, CONTEXT or MATERIAL at the reading. A passage already in that docket came to the verse by the tradition's own linking, before any cell existed. A passage in no ledger was brought from outside the read shelf, which is where "searched for the answer" would show.

The census (`circularity_census.py`, read-only, no runner run) took sitting 2's 4,455 recorded moves, extracted every passage each one names (sitting 2's parser extended for Onkelos cited without its book, tractates spelled with an apostrophe, a Sifrei piska by position and the Tanchuma Buber edition), and looked each passage up in the 303 ledger files under `logic/oral_triage/` (36,681 rows carrying an address; 28,778 distinct addresses). Each ledger's chapter span was read from its header or filename; a runner's own files are those covering its chapters or named for it. Each passage lands in a tier: **1** a row of the runner's own chapter files; **2** a row of another file of the same book; **3** a row of another book's files; **4f** a Talmud page, Sifrei piska or Sifra section the reading opened, cited at a row the ledger did not list; **4** in no ledger at all. The ledger's date against the runner's first date adds a check: a passage whose ledger is younger than the runner was outside every ledger when the runner was written, whatever tier it lands in now.

## 2. The docket test

| tier | passages | share |
|---|---|---|
| 1 — a row of the chapter's own docket or reading ledger | 9,486 | 90.3% |
| 2 — a row of another chapter's ledger, same book | 317 | 3.0% |
| 3 — a row of another book's ledger | 134 | 1.3% |
| 4f — a page or section the reading opened, at a row not listed | 507 | 4.8% |
| 4 — in no ledger | 61 | 0.6% |
| all passages named inside the 4,455 moves | 10,505 | |

By book (tiers 1 / 2 / 3 / 4f / 4): Genesis 458 / 80 / 14 / 16 / 9; Exodus 564 / 74 / 28 / 4 / 28; Leviticus 1,213 / 44 / 10 / 3 / 7; Numbers 2,638 / 23 / 25 / 145 / 6; Deuteronomy 4,613 / 96 / 57 / 339 / 11. *(These tier-2, tier-3 and tier-4f counts were corrected at sitting 4 the same day, when the Sifrei of Numbers and the Sifrei of Deuteronomy, which share piska numbers, were given distinct keys; tiers 1 and 4 did not move.)*

**What the reading had said about the tier-1 passages** when it read them, before the cell: LAW 2,968; DERIVATION 1,091; MATERIAL 2,844; CONTEXT 573; DISPUTE 644; credited to an earlier ledger 158; outside the span 33; routed 4; excluded 3; the two spines read whole (Onkelos 201, the Mekhilta of the Exodus block 67); a page cited whole 49; verdict not on the row's own line 850. *(These counts were corrected at sitting 3 the same day: the first parse stopped at a dash inside a row's link bracket and read no verdict for 898 rows; the tiers above are unchanged.)* So nearly a third of the passages later used as moves had been graded LAW at the reading, that is, the reading foresaw the cell. More than a third had been graded MATERIAL or CONTEXT, and the compile later found in them the row that decides a cell. That is the one place inside the read set where "chosen because it passes" could operate: not a search outside the shelf, but a promotion within it. It is reported here, not hidden.

**The date check.** 72 of the 9,937 matched passages sit in a ledger dated after the runner's own first date. These were outside every ledger when the runner was written; a later chapter's reading ledgered them. With the 61 of tier 4 that makes **133 passages (1.3 percent) outside every ledger at the moment of writing**. Eleven of them belong to the two runners whose files carry a first date before the docket rule of 2026-09-05 (the offerings and the guilt offering); 122 to runners of the rule's era, most to the Exodus story (23 in tier 4, 16 ledgered later), the Genesis narratives (Mamre, the primeval chapters, Joseph), the Naso runner and the slave laws.

**The 61 of tier 4, read by hand.** They are 59 distinct addresses on 32 pages or sections, and every one names its passage and quotes what it says. Eighteen of the 61 are one sugya cited as a range (Nedarim 31b:15-32, Moses lax about the circumcision, on Exodus 4:24). The rest: the midwives (Sotah 11b, on Exodus 1:15), the anger at Exodus 4:14 (Zevachim 102a), the song (Sotah 30b), the statutes at Marah (Sanhedrin 56b, on 15:25); the four who died by the serpent's counsel (Shabbat 55b, on Genesis 3); Timna (Sanhedrin 99b), Joseph's twenty-two years (Megillah 17a), altering words for peace (Yevamot 65b, on Genesis 50:16); the camel's verb (Mishnah Shabbat 24:3, on Genesis 24:17); joy with joy (Moed Katan 9a, on 29:27); the goring ox's three days (Bava Kamma 23b, on Exodus 21:29); the maidservant's "free, without money" (Kiddushin 4a, on 21:11); the keepers' a fortiori (Bava Metzia 94b:15, the first runner, before any docket existed); the day-old child (Niddah 44b, on Leviticus 24:17); the devoted field and the jubilee (Arakhin 26a, 28b, 29a, on Leviticus 27:20-21); the anointed priest's blood on the eighth day (the Mekhilta, on Leviticus 9:9); the warning that named the labor (Sanhedrin 80b, on Numbers 15:33); the second Passover's four cases (Pesachim 93b:7-9, on Numbers 9:13); Moses' face as the sun (Bava Batra 75a, on Numbers 27:20); the eighth day's rejoicing (Mishnah Sukkah 4:8, on Deuteronomy 16:15); love against fear (Sotah 31a:3-5, on Deuteronomy 6:5); and three reached through a call into another runner's verse. One, Eruvin 55a in the covenant charge, is marked OWED by the compiler inside the citation itself. None is a bare "the Talmud says so". Every one is in the tables' section B with its string.

**Tier 3 (another book's reading, 134)** is mostly the Exodus story and the Genesis narratives citing passages the Exodus and Genesis triage ledgers or a later Numbers or Deuteronomy docket hold, and Deuteronomy runners citing passages first read for Numbers; every one is in section C with the ledger that holds it. **Tier 4f (507)** is the row-driven runners of Numbers and Deuteronomy citing a neighboring segment of a page the docket had opened at another segment: Deuteronomy 339, Numbers 145. The lean-pass runners (Deuteronomy 16-34), whose exam files hold the Mishnah rows only by the lean ruling, contribute 3 of the 61 tier-4 passages.

## 3. The answer sheet as the only teacher

A move that names only Mishnah or Tosefta rows, and no Talmud, Sifra, Sifrei, Mekhilta, Onkelos or midrash passage, rests on the test's own answer sheet. Of the 3,906 moves naming at least one passage, **311 (8.0 percent)** are of this kind: Numbers 208 (Naso 66, Korach 28, the vows 27, the spies 25, the red heifer 21, the lamps and Levites 13), Leviticus 70 (the sanctions 23, the meal offering 22), Deuteronomy 23, Exodus 7, Genesis 3. Sitting 1 counted 463 cells more whose runner labeled them answer-sheet outright. Together **774 cells of 7,772 (10.0 percent) rest on the Mishnah's own row**. They are labeled, not hidden, and they are not derivations: the Mishnah states the rule and the cell repeats it. Every one of the 311 is in section D.

## 4. The stack

| passages named in one move | moves |
|---|---|
| none (the tape by call, or a note) | 549 |
| one | 1,922 |
| two | 925 |
| three | 391 |
| four | 215 |
| five | 111 |
| six or more | 342 |

The deepest stacks (the seducers 51, the good land 43, Korach 41, the release 39 and 38, the food tithe 37) are the Deuteronomy readback moves, which list every row of a readback form in one string; they are inventories, not chains of inference. A move needing three or more teachings is 1,059 of 4,455 (24 percent).

## 5. The first graded runs

The maps record 28 first graded runs; all 28 passed in full. Five lines that read "33/42", "56/63", "87/94", "59/66" and "9/10" beside those words are the moves' share of the cells and the tape's own first run, not short matrices. There is no run before the moves to compare against, because the method never ran one: the teachers were written into the cells from the docket and the design, and then the matrix was graded. The structural equivalent of a "before" score is sitting 1's ink share: 26.9 percent of all cells stand on the Hebrew alone and would pass with every move removed.

The guards the method already carried: the docket rule (THE_STEPS: a law span's exam docket is the union of the link-driven rows and the topic-routed rows of its implementing tractates, read whole before the compile); the link review law (no link of our own unless a teacher taught it); the hypothesis class for an untaught transfer, kept and labeled, never counted as compiled — 14 cells in five runners (the family code 8, the sin offering 1, the second census 1, the release 2, the song 2); and the answer-sheet class, 463 cells labeled as the Mishnah's own.

## 6. The finding

The method is not circular in the way the plan feared. A passage chosen because it makes a cell pass would have to come from outside the chapter's own reading, and 90 percent of the passages the moves cite were rows of that reading, graded before the cell existed; nearly a third of them had already been graded LAW. The passages outside every ledger at the time of writing are 133 of 10,505, and the 61 that still stand in no ledger are, each one, a named Talmud passage quoting its content on the compiled verse, concentrated in the earliest runners and the Exodus narrative, with one marked OWED by the compiler.

Two things the method does that look like circularity and are not hidden. One in ten cells rests on the Mishnah's own row with no independent teacher, labeled as such in 463 cases and recorded as a move in 311. And the compile promoted some 3,417 passages the reading had graded MATERIAL or CONTEXT into moves; that promotion happened inside the read set, after the reading, and it is the one place a reading chosen for the answer could sit. The three forms that are our own names (sitting 2's M-22, M-23, M-24) draw their passages from the same dockets as every other form; the census found nothing that singles them out.

## 7. The verdict

**SUPPORTS.** The moves were taken, overwhelmingly, from passages the tradition itself links to the verse and that the reading had opened and graded before any cell was written. The method's order, docket before runner, is what makes the result checkable, and the check passes at 90 percent with the remainder listed.

**What counts against the method, as measured.** 133 passages (1.3 percent) were outside every ledger when their runner was written, and the first week's runners drew their Talmud rows from the block triage ledgers or from memory before the docket rule existed. 774 cells (10 percent) rest on the Mishnah's own row. No runner has a before-the-moves score, and none can be produced without re-cutting the cells. The promotion of MATERIAL and CONTEXT rows into moves is unmeasured as to motive.

**The honest limits.** A ledger "row" means an address the parser read; a passage the reading opened but wrote without its address would count as unledgered. The runner's "first date" is the first date its file carries, and a retyped runner carries a later one, so the pre-rule era shows two runners where the ledgers' dates say eight were compiled before 2026-09-05. Onkelos and the Mekhilta are counted read whole by declaration. Address matching across three weeks of hand-written forms is the parser's, corrected in nine passes for sitting 2 and six for this sitting; every residue is listed by passage.

**What it opened.** The 133 passages as a reading debt: each to be ledgered in its chapter's file with a verdict, or struck. The 311 Mishnah-only moves of the trail-form runners: a relabel to the answer-sheet class, so the two eras count alike. The promotion question: a sitting that reads, for a sample of MATERIAL-graded passages later used as moves, whether the passage decides the cell on its own words. And sitting 2's correction below.

## Correction to sitting 2

Sitting 2 reported 92 citations naming no teacher. With the parser extended here, 66 name no teacher: 41 are the compile's own notes written into the move slot, 9 name a catalog id only, 9 name a shelf without its row, 4 name nothing, 3 cite a frozen unit of our own. The other 26 were Onkelos cited without its book name, tractates spelled with an apostrophe, a Sifrei piska by position and a Tanchuma Buber row, all real teachers. A one-line correction is appended to sitting 2's report.

## Evidence
- `circularity_census.py` (the parashah-named ledgers' chapter spans, the book-level files and the skipped files are its data); `prints/circularity_census_2026-10-04.out` (the print every number here was read from); `CIRCULARITY_TABLES_2026-10-04.md` (A every runner with its first date, tiers and own ledger files; B the 61 tier-4 passages with their strings; B2 the 507 of tier 4f; C the 134 of tier 3 with the ledger that holds each; C2 the 317 of tier 2; C3 the 72 ledgered later with both dates; D the 311 Mishnah-only moves; E the deepest stacks; F the 28 first graded runs; G the 303 ledger files with their chapters and dates; H the verdicts at the reading).
- `moves_census.py` and `MOVE_TABLES_2026-10-04.md` (sitting 2, the moves this sitting looked up); `logic/oral_triage/` (the ledgers, read in place); `World/step9/DEUTERONOMY_WALK.md`, `NUMBERS_WALK.md`, `COMPILE_DEBT.md`, `THE_TENT.md` and the forms folders (the first-graded-run records).

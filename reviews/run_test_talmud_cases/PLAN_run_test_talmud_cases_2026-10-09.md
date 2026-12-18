# THE RUN TEST — the Talmud's later-book cases as held-out tests of the compiled Torah

**Status:** PLAN, from the owner's discussion of 2026-10-09 ("we need to discuss how we are going to study what we already compiled so we can tell the world if the structure of the bible can be compiled into a working simulation. Nothing we have done so far is convincing."). Written so the thread can compact and come back to it. **Nothing here is built or ruled; the pilot (section 6) waits on the owner's word.**

**Last updated:** 2026-10-09.

---

## 0. The question, and the skeptic's answer in plain words

The owner asked what a full-stack developer who designs simulations would need to hear before the claim "the Bible's structure compiles into a working simulation" caught their interest.

The honest answer: what we have is a careful transcription checked against itself. We read the Torah and the tradition, wrote seventy-nine chapter functions (one per compiled chapter span) that say what the text says, and confirmed that they say it. Our own circularity study (reviews/compile_method_study, sitting 5) found that nine of ten passages a function cites were read before the function was written. A developer calls that training on the test set. It proves care; it does not prove the thing compiles.

A developer leans forward at one question: **what does the simulation tell you that nobody typed in?** Three things answer it:

1. **Held-out prediction.** Feed the engine a situation the Torah never states, with the known answer sealed away, and see whether the engine's verdict matches. Score it. Publish the misses first, because a method that never fails is a method nobody trusts.
2. **A baseline.** Run the same pipeline on text that was not designed to compile and show the difference. Without a baseline, "it compiles" may only mean "we worked hard on it."
3. **Reproducibility in ten minutes.** Clone, one command, one chapter, one case, one verdict with its trace back to the verses, on a stranger's machine. Today the full gates chain takes a night.

This plan is about the first of the three. The other two are owed separately.

## 1. What the engine takes as input (it is not text)

The engine never reads a verse. Its input is **the tape**: a file in which a reader (so far, one person) typed what happened as **events**. An event says: what kind of act (a **kind**, from a registered vocabulary of about 1,300 act names built during the Torah's compile), who did it (a **subject**, an entry in **the registry** of people, places and institutions), to whom or what, at which verse, and on which day when the text dates it. The laws are **daemons**: functions that watch the stream of events and fire on the kinds they care about, writing their verdicts as **effects** on **the ledger** (the per-subject record of what stands written about them). Every law sees every event and ignores what is not its business, so "take what is relevant, skip the rest" is already a yes at the law level. At the text level the sorting is human: the reader decided which verses became events. The engine checks the reader's typing against the Hebrew ink (every number and name typed must be in the verse) but it does not produce events. **Today the compiler's front end is a person.** A machine front end that turns verses into events does not exist (see section 4, piece 5).

## 2. The later books are the run — the design's own held-out test

The design always meant the books after the Torah to be **the run**: the Torah is the spec and the law code; Joshua through Chronicles are stories in which those laws should fire. Achan's trial, Zelophehad's daughters receiving their land, the cities of refuge set apart, Ruth's redemption, Naboth's field, Jeremiah's field deed and release year, Ezekiel's priestly rules, Ezra's marriages, Nehemiah's Sabbath. Those books were not used to write the law functions, and each reports what actually happened. So they are exactly the held-out test of section 0: type only the situation from the text, never the verdict; let the Torah's laws produce the verdict; compare with what the book says came of it. Agreement is a prediction. Disagreement is a bug in our law, a bug in the typing, or a place where the text's own system did something the law never covered — and each is a finding.

## 3. Not the Torah's full process — the light event process

The Torah's compile process was built for law: read the chapter with the tradition's shelf (the Mishnah, the Talmud and the midrash (the tradition's verse-by-verse commentary) read whole, row by row), derive the rule from the Hebrew, write a function, grade its cells against the Mishnah as the answer sheet. The later books are mostly story; story needs no function and has no answer sheet. What a story needs is to be typed as events the laws can see.

"The verse as it is with simple formatting" is a step too light: a verse like "and all Israel stoned him with stones" must become "stoning carried out, by the assembly, on Achan, at Joshua 7:25" before a law can see it. That translation is small, but it is a translation.

**What survives from the Torah process:** the reading is from the Hebrew first (the owner's rule), every Hebrew word shown with its English; every typed name and number is checked against the ink of the verse; the records are kept as we go. **What goes:** the shelf reading per portion, the freeze, the cells, the Mishnah grading.

## 4. What needs to be built (five pieces, in order)

1. **The case docket.** A census over the Talmud shelf for every row that quotes a verse from Joshua through Chronicles while discussing a Torah law. That is the teacher-named list; **the link law** (owner-ruled 2026-09-07: no link of our own unless a teacher taught it) says only those count. One entry per case, written from the Hebrew: the episode's verses, the law's Torah verses, the tractate and page that ties them, what the text says happened. **The Talmud's own verdict goes in a separate sealed column, filled in after the events are typed, never before.**
2. **The event lines and their ink check.** One plain file per episode: verse, actor, kind, object, values, the day if the text dates it. A checker refuses a line whose actor's name or verb root is not in that verse's Hebrew (the lemma database for the whole Hebrew Bible exists: elijah_docket/tanakh.sqlite, read only). Kinds come from the Torah's vocabulary first — a law can only fire on a kind it already watches. A genuinely new kind is registered and counts as a **coverage gap**, not a miss.
3. **The case runner.** Take the world as it stands at the Torah's last verse (the saved running world), fork it per case the way the scenario tool already does (world_journal.scenario, cursor_probes K6), enter the episode's people in the registry, submit the events in order, read what the laws wrote on the ledger. That is the engine's verdict, with its trace to the law and the verse. The Torah tape and its stamps do not move — the cases are forks.
4. **The grader.** Per verdict: HIT, MISS, or SILENCE (no law wrote anything). Misses and silences first, each with its trace, so a reader sees whether the law is wrong, the typing is wrong, or the text's system is outside the law. Then the hit rate.
5. **The proposer (later).** A machine pass that guesses an event line from the verse: the lemma database for the verb root and the persons, the accent trees for subject and object, a root-to-kind table learned from the Torah tape's own 1,456 events. Not needed for the first run. Its correction rate is the measure of how mechanical the compiling is — the evidence for the front-end half of the claim. **Prove it first by regenerating the Torah's own tape** and comparing with the typed one.

## 5. How many cases

The number should be the Talmud's, not ours: the census decides. The estimate from the shelf is sixty to a hundred and fifty episodes, a few hundred verdicts. Twenty proves the pipeline. A hundred is evidence a developer would weigh, because most verdicts are two-sided (guilty or exempt, valid or void) and chance alone gets half. **Cases that turn on a date** (the release year, the jubilee) **wait on the clock design pass** already owed (reviews/designed_to_be_compiled_study, sitting 6).

## 6. THE PILOT — test before going all in (the owner, 2026-10-09: "we need to test before we go all in")

Five cases, typed by hand from the Hebrew, no proposer, no docket census, the existing scenario fork as the runner. Chosen so that all three outcomes should appear — a pilot that only shows hits teaches nothing.

| Case | Episode | The compiled law it should wake | Expected outcome of the pilot |
|---|---|---|---|
| Achan's trial | Joshua 7 | the sentence and stoning kinds already on the Torah tape (the wood gatherer, Numbers 15; the blasphemer, Leviticus 24) | HIT likely |
| Zelophehad's daughters receive their land | Joshua 17:3-6 | law_zelophehad (Numbers 27; Numbers 36) | HIT likely — the engine should write the inheritance |
| Ruth's redemption | Ruth 4 | redemption (Leviticus 25, cold_run_yovel) and the levirate (Deuteronomy 25, cold_run_persons_poor_court) | two laws at once; HIT or an instructive MISS |
| Jephthah's vow | Judges 11 | the vows law (Numbers 30, cold_run_vows) | the text's hard case; MISS possible |
| Naboth's field | 1 Kings 21 | an executed man's property to the king — a rule of the tradition, probably not compiled | SILENCE expected — shows what silence looks like |

**What the pilot answers:** whether a kind typed from a later book is recognized by a law written from the Torah; whether the world at the Torah's last verse takes new people and a new day; how long typing an episode from the Hebrew takes; whether the sealed-verdict comparison is clean or leaks.

**The stop rule:** if the laws fire and the verdicts grade, build pieces 1, 2 and 4 and go wide. If the laws sit silent on well-chosen kinds, the vocabulary is the wall; stop and read that before any month is spent on a proposer.

**Cost:** a day or two; a small runner script over the existing fork; no new infrastructure.

## 7. Guards against leaking the answer

- Event lines carry only what the text says happened. The verdict is the engine's alone.
- The Talmud's verdict is written into a sealed column after the events are typed, and the comparison is mechanical.
- A miss is evidence, never a retype: a law is not edited to pass a case. A miss is read and recorded; a change to a law is a separate, dated act with its reason, and the case reruns.
- Only teacher-named cases (the link law). Our own pairing of an episode with a law is a labeled hypothesis, reported apart.
- Hebrew first for every hand judgment; the English inline; the ink check on every typed name and number.

## 8. Dependencies and standing debts

- **The clock design pass** (owed since sitting 6 of the theory study) for every dated case.
- **The skip-line question** (for the owner's word; THE_LOOP.md 2026-10-09): under the `standing` installation setting (his rule: every law loaded from creation, waiting only for its institution) every call of a law not yet in force writes a SKIP line — 41,234 per run of the tape, four of five rows of the one database. One line per waiting stretch instead of per event would keep the information at a thousandth of the rows. Discussion, not a ruling.
- **The gates chain's fourth pass** under `standing` (stopped on his word 2026-10-09 in the positions step; resume with `--from positions`).
- The baseline (section 0, item 2) and the ten-minute demo (item 3) — owed separately; not in this plan.

## 9. Where things go

- This folder (`reviews/run_test_talmud_cases/`): this plan; the docket when built (`DOCKET_<date>.yaml`); the event files per episode (`cases/<book>_<chapter>_<name>.yaml`); the runner and grader; the prints under `prints/`; the report `REPORT_run_test_<date>.md`.
- On substantive update this file is renamed to the day's date and the INDEX fixed (the rule of dated filenames).
- The records as always: THE_LOOP.md for engine matters, the state doc's NOTE under its current item, the recovery page's section 2, the memory.

## 10. Open for the owner's word

1. Start the pilot (section 6)?
2. After the pilot: the docket census and the wide run?
3. The skip-line volume under `standing` (section 8).
4. The baseline corpus and the ten-minute demo — when.

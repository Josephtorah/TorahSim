# THE PILOT — five later-book cases run against the compiled Torah (2026-10-09)

**Status:** RUN AND GRADED, on the owner's word ("lets create and run the five case pilot", 2026-10-09). The plan is `PLAN_run_test_talmud_cases_2026-10-09.md` (section 6 is the pilot). Nothing in the engine or in any law was edited for this run. **Last updated:** 2026-10-09.

## 0. The result in plain words

The question the pilot asked: when an episode from a book AFTER the Torah is typed as events (what happened, never the verdict) and submitted to the world as it stands at the Torah's last verse, do the laws written from the Torah recognize it, answer it, and answer as the tradition answers?

The answer: yes, the pipeline works end to end, and the answers are mixed in exactly the way a real test should be. One example before any count. Achan's stoning (Joshua 7:25) was typed as the one registered act `stoning_carried_out` with the fields the text gives (confessed, stoned by all Israel, the trespass named). The stoning law written from Numbers 15 fired and wrote four things on Achan: confessed before the stoning, stoned by all Israel, buried in the court's graveyard, and NOT hanged. Then the Talmud rows were opened. Sanhedrin 43b-44a: he confessed and it atoned; he was stoned (Ravina: judged as the betrothed maiden, by stoning); only the blasphemer and idolater are hanged. Three hits and a right silence, with the burial unreported by the text.

The counts, over the five cases. A HIT means the engine wrote what the Talmud's row says; a MISS means it wrote something else or left owed what should be paid; a SILENCE means the text's act has no registered kind, so the engine could not be asked.

| | teacher-named expectations | hypotheses (our pairing, no teacher) |
|---|---|---|
| HIT | 8 | 2 |
| MISS | 3 | 0 |
| SILENCE | 4 | 0 |

Of the eight hits, seven are blind predictions. The eighth (Achan's confession) is the Mishnah's own teaching returned: Mishnah Sanhedrin 6:2 derives the confession rule from Joshua 7 itself, and the compiled cell cites that verse. It is counted and marked.

## 1. What was built (the plan's pieces 2, 3 and 4, in pilot form)

- **The preface** (`cases/_preface_joshua_4_entry.yaml`): one act every case needs, the people coming up out of the Jordan (Joshua 4:19). Under the `standing` installation setting (the owner's rule: every law is loaded from creation and waits only for its institution) the land's laws wait for exactly this act. It was typed from the Hebrew like any event.
- **Five case files** (`cases/<book>_<chapter>_<name>.yaml`): the events typed from the Hebrew read whole, every word glossed (`prints/pilot_hebrew_read_2026-10-09.txt`); each event carries the verse, the Hebrew with its English, and a `witness` line; the acts the text records that have NO registered kind are listed as `untyped_acts`; the `sealed_verdict` block was filled AFTER the run from Talmud rows read whole, with the rows named; the `expect` list is the sealed verdict in the engine's own words.
- **The runner** (`pilot_runner.py --run`): replays the tape to the Torah's last verse and forks the live world there (the tape's own cursor tool); submits the preface, then the case's events through the scenario mark (every journal line of the case says it is a scenario); performs the closes the text records; writes the daemons that fired, the daemons that skipped and why, every ledger write with the law and verse it cites, the timers set, the closes, and the touched ledgers, to `prints/<case>.json` and `.txt`; appends the fork's own journal segment under `prints/journal/<case>/`, its hash chain continuing from the base's. The one database is never touched.
- **The ink check** (inside the runner): every `witness` line names a verse and Hebrew words; a line whose words are not all in that verse's Hebrew (the text store `Data/tanakh.sqlite`) is refused. Twenty-two witness lines, all passed.
- **The grader** (`--grade`): HIT / MISS / SILENCE per sealed expectation, with four shapes: a write present or absent; a Torah debit CLOSED by the case; the count of OPEN entries after the case; a coverage gap (no kind to type, graded SILENCE by construction). Hypotheses are graded apart. The table is `prints/grades_2026-10-09.txt`.

The five cases ran in 25 seconds in one process (the runners' import cache warm; one second per case after the import).

## 2. The five cases

**Achan — Joshua 7.** Typed: Jericho devoted (Joshua 6:17-19, the kind `thing_devoted`); the stoning with confession (7:19-25). The engine: Jericho most holy, not sold, not redeemed (the devoted-thing law, Leviticus 27:28); Achan confessed, stoned by all Israel, buried in the court's graveyard; not hanged. Sealed from Sanhedrin 43b:3-8 and 44a:1-8: the confession atoned ("troubled this day, not in the world to come"); his judgment was by stoning; he trespassed three devoted things; nothing of a hanging. **Four hits** (confessed, stoned, hanged-absent, most holy); the burial ungraded (the text has a heap of stones, 7:26).

**Zelophehad's daughters — Joshua 17:3-6.** At the fork the daughters' ledger carries ONE OPEN debit from the Torah: holding owed "by the mouth of the LORD" (Numbers 27:6-11), which the Torah never pays. Typed: the second plea before Eleazar, Joshua and the princes (17:4, the kind `daughters_approached`) and the giving as the close of that debit (17:4, "and he gave them, by the mouth of the LORD, an inheritance"). The engine: the inheritance law born at their own case fired on the plea and wrote the holding owed again ("the daughter"); the Torah's debit closed at Joshua 17:4. Sealed from Bava Batra 119a:1-7 and 122b:6: the daughters TOOK their portions (three, or four by Rabbi Yehuda from Joshua 17:5's ten). **Two hits** (the verdict; the receipt), **one miss** (one holding still stands owed after the giving, because the daemon debited afresh at the repeated plea; it does not know Joshua's plea is the same case), **one silence** (the firstborn's double share, Joshua 17:5's ten portions by lot, has no registered kind).

**Ruth 4.** Typed: the field of the holding sold by Naomi and acquired by Boaz (4:3, 4:9, the kind `field_sold`); the widow of a childless man with no brother alive, claimed "to raise up the name of the dead" (4:5, 4:10, 1:5, the kind `levirate_claimed`). The engine: a redemption right on the parcel by harvest years and a return at the jubilee (Leviticus 25); no levirate bond, "no brother in the world". Then the rows. **The Talmud reads Ruth 4 as something else.** Bava Metzia 47a:14-15: "this was formerly in Israel concerning the redemption and the exchange" (4:7), where "redemption" is SALE (Leviticus 27:20) and "exchange" is BARTER (Leviticus 27:10), and the shoe is the act of acquisition; Ketubot 7b:3: the grooms' blessing with ten, from 4:2. No row on the shelf ties Ruth 4 to the kinsman's redemption of a field or to the levirate. So the plan's two pairings became HYPOTHESES under the link law (owner-ruled: no link of our own unless a teacher taught it). **Two silences** on the teacher-named verdicts (acquisition by the shoe; the blessing with ten — no kinds, no compiled law), **two hypothesis hits** apart from the totals (the engine's own answers are consistent with the plain text).

**Jephthah's vow — Judges 11.** Typed: a man's vow to the LORD, its object whatever comes out of his house (11:30-31, the kind `vow_uttered`). The engine: the vow binds, a debit toward Heaven (Numbers 30:3). Sealed from Taanit 4a:5-8: he asked improperly ("it could have been even an unclean thing") and was answered improperly (his daughter); "is there no balm in Gilead" (Jeremiah 8:22), a remedy stood; and Chagigah 10a:9 (Shmuel): "he shall not profane his word" (Numbers 30:3), HE does not release it, but OTHERS release it for him. **One hit** (the vow bound), **one miss** (no cell for the object's fitness, none for release by others). The miss the plan foresaw, and it is sharper than foreseen: the release rule is taught from the very verse the vows runner compiled.

**Naboth's field — 1 Kings 21.** Typed: the stoning on the charge "Naboth cursed God and the king" (21:13, the kind `stoning_carried_out` with the transgression blasphemy). The engine: stoned, HANGED (the sages' row: the blasphemer is hanged), buried in the court's graveyard. Sealed from Sanhedrin 48b:8-12: those executed by the KING, their property to the king (Rabbi Yehuda: to the heirs; Ahab his cousin); "and the king" stands in the charge so the property fall to the king, "God" to increase wrath. **One hit** (stoned), **one silence** (the property to the king: no compiled law on the king's executions, no kind for the seizure — the silence the plan predicted), **one miss** (the engine hanged him: the protocol takes a procured charge at face value; it has no notion of false witnesses, since Deuteronomy 19's law is declared on the tape with no case kind).

## 3. The three misses, read (a miss is evidence, never a retype)

1. **A repeated plea re-debits** (the daughters). The inheritance daemon writes a holding owed at every plea. Joshua's plea is the Numbers 27 case come to its receipt, and the daemon cannot tell. Right verdict, unfinished bookkeeping. A fix would be a rule, dated, on his word: a plea on a case whose holding already stands owed is a reference, not a new debit.
2. **The vows law has no release and no fitness cell** (Jephthah). Numbers 30:3 was compiled as "he shall not profane his word"; the tradition reads the same words as "he does not, but others do" (Chagigah 10a:9). The compile took the plain sense and missed the row. Not a typing error; a compile gap in the vows runner.
3. **The stoning protocol has no procured-charge check** (Naboth). The law hanged a man on a charge the text itself calls engineered. Two things are missing: a case kind for false witnesses (Deuteronomy 19:16-21 is a declaration on the tape, from the lean pass), and any link between a stoning event and the trial that produced it.

## 4. The four silences, read: the vocabulary wall is real but not a wall

Every silence is a coverage gap: the lot's portions, the shoe as acquisition, the grooms' blessing, the king's seizure. More telling is the count of the text's acts that could not be typed at all. Of the twenty-nine acts the five episodes record (listed per case under `untyped_acts`), eight were typed and twenty-one had no registered kind. The Torah's 1,286 kinds are the Torah's own acts; a later book's ordinary acts (a lot cast, a shoe given, a fast proclaimed, a vineyard seized) are not among them. The stop rule in the plan said: if the laws sit silent on well-chosen kinds, the vocabulary is the wall. They did not sit silent — every case woke a law and every law answered. But a wide run will meet this wall at every episode, and the answer is the plan's own: register the missing kinds as a separate dated act and count them as coverage, not as misses.

## 5. What else the run showed

- **The institution gate worked on a later-book act.** The entry into the land, typed from Joshua 4:19, switched the land's laws on under `standing` (the tent daemon wrote `in_force` on the land; the jubilee runner set the sabbatical and jubilee timers). No daemon skipped on any case event.
- **The clock.** All five episodes sit on the fork's day (creation day 908,901, Moses' last day), because no marker dates them; Ruth and Kings are centuries later. Dated cases wait on the clock design pass, as the plan says. One figure for that pass: the jubilee timer fell due 3,860 days after the entry and the sabbatical 938 days after, the calendar's cycle counted from the epoch rather than fifty and seven years from the entry.
- **The link law is a research instrument.** Ruth 4 taught it: the teacher decides which Torah law a story tests, and it may not be the law a modern reader expects. The docket census (the plan's piece 1) must be built from the rows, not from our guesses.
- **The guard held.** The prints existed before any row was opened; the sealed blocks say so; no law was edited; the hypotheses are apart.

## 6. The stop rule, applied

The laws fired and the verdicts graded. By the plan's own rule the next step is to build pieces 1, 2 and 4 in full (the docket from the shelf, the event files with the ink check, the grader) and go wide — ON THE OWNER'S WORD. Two things the pilot adds to that step: the kind registry must be allowed to grow at a later-book episode (a dated act per new kind), and the three misses are each a dated change to a law or a typing rule, to be ruled on one at a time, never patched to pass.

## 7. Files

- `cases/` — the preface and the five case files (events, untyped acts, the sealed verdicts with the rows named, the expectations).
- `pilot_runner.py` — the runner, the ink check, the grader.
- `prints/pilot_hebrew_read_2026-10-09.txt` — the Hebrew of the episodes, every word glossed (the reading); `prints/<case>.json` and `.txt` — the engine's verdicts; `prints/journal/<case>/` — the forks' journal segments; `prints/grades_2026-10-09.txt` — the grades.

## 8. Open for the owner's word

1. Go wide: the docket census over the shelf, then the cases it names?
2. Register the missing kinds as coverage (a dated act), or hold the vocabulary at the Torah's?
3. The three misses: rule on each (a repeated-plea rule; the vows runner's release cell; a false-witness case kind) — or leave them standing as findings.
4. The baseline corpus and the ten-minute demo (the plan's section 0, items 2 and 3) — still owed separately.

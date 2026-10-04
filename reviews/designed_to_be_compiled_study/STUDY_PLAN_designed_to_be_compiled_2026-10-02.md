# The "designed to be compiled" study — the plan (OPEN; sittings 1 and 2 run 2026-10-03)

**Last updated:** 2026-10-03 · **Status:** OPEN — BEGUN 2026-10-03 on the owner's word ("ok lets run the design to be compiled study"); sitting 1 RUN, verdict SUPPORTS (`SITTING_1_the_wiring_2026-10-03.md`); sitting 2 RUN 2026-10-03 on his word ("continue the study"), verdict SUPPORTS (`SITTING_2_the_stamps_2026-10-03.md`); sittings 3-5 not yet run.

## The owner's theory, in his words (2026-10-02)

"I want to study the simulation code. I want to see how it is interconnected. That is no accident. The system was designed to be compiled. That is my theory. We need to study with this filter, determine if it is true or false."

And on the Leviticus tutorial that preceded it: "I have no idea what most of the references you cite mean ... This is not just a tutorial, it is a study." The tutorial (`reviews/leviticus_compiled_tutorial/`) stands as a map of where the code lives, not as the study. A study-by-cases plan (watching the ledger) was offered and set aside: "I don't want to study the ledger."

## The theory stated so it can fail

"The text was written with the properties of a program." A program has a short list of properties, each countable in the TEXT, not only in our code:

1. **Definitions come before uses.** The burnt offering is defined in Leviticus 1 before anything calls it.
2. **Uses cite their definition by a formula.** "As the fat of the peace offering." "As the LORD commanded Moses." "One law for them."
3. **Types are named consistently.** The same noun means the same class in all five books.
4. **Quantities are left to a second channel.** The text says "a tenth"; it never says how big a tenth is.
5. **A run cites its spec and marks where it departs.** Leviticus 9 stamps "as commanded" on five steps and not on the one that diverges (9:11).
6. **A retelling refers back; it does not re-enact.** Deuteronomy's retellings are graded against the earlier tape, never written twice.

If the text has these, the theory stands. If it has them only where we put them, it falls.

## Why the test is possible now

Every link the project made between chapters was classed under the link review law (`reviews/STANDING_DECISIONS.md`; the memory `link-review-law`): **reference** where the text itself names the connection, **transfer** where only a teacher did, **hypothesis** where neither did, **reverse** where a cycle is run from the other side, **false** where a lookalike was tested and rejected. That law was built for honesty; it is also a controlled measurement. The reference links are the text's own wiring; the rest are ours or the tradition's.

**The data already on file:**
- `World/step9/dependency_dispositions.yaml` — 1,002 edges and 231 formula pointers, each with its class and the verse it rests on; 78 spans.
- `World/step9/register_dispositions.yaml` — the receipts ("as the LORD commanded Moses" and its kin) with their computed class; the register gate's print DECLARED 98, FAILS 0 at the last pass.
- The provenance fractions printed by every runner's matrix (pure ink / named moves / data per cell) — e.g. the song of Deuteronomy 32: pure ink 0/72; Leviticus 11: most cells ink.
- The readback censuses in the Deuteronomy runners (VERBATIM / SHORTENED / VARIANT / SUPPLIED per chapter).
- The run-against-spec pairs with their stamps: Exodus 25-31 vs 35-40; Exodus 29 vs Leviticus 8; Leviticus 1-4 vs Leviticus 9; Numbers 7.

## What would count against the theory

Forward references with no forward marker in the text. Formulas that resolve to two places. Retellings that contradict without a signal. A call graph no different from a shuffled one. Quantities stated inconsistently where they are stated at all.

## The honest limit

The test shows structure, not intent. A text with all six properties could be the work of one careful author, or a drafting tradition, or something designed to be compiled. We can show whether the structure is there and how strong it is. We cannot read minds from it.

## The sittings (each: one property, one measurement, a verdict — supports / against / undecided — logged the day it runs)

| # | Property | The measurement | Source |
|---|---|---|---|
| 1 | The wiring | Links by class and by book; for every reference link, does the definition precede the use in text order; what the forward ones look like; the hubs' in-degree against a shuffled null | dependency_dispositions.yaml (read-only; under an hour) |
| 2 | The stamps | The four run-against-spec pairs: do "as commanded" stamps sit on conforming steps and go missing on diverging ones | the runners tzav, shemini_day, vestments, erection, naso; the register |
| 3 | The types | The offering-class nouns and the status words across the five books: same word, same referent or not | Data/tanakh.sqlite tokens; the dispatcher's classes |
| 4 | The two channels | Per chapter, numbers the text states against numbers the code had to take as parameters | every runner's DATA / PARAMETER rows |
| 5 | The retellings | Deuteronomy's readback counts chapter by chapter | the Deuteronomy runners' readback tables |

**Recommended first:** sitting 1 — cheapest, and if the forward references turn out unmarked the theory is in trouble early.

## The log

Entries go below, dated, one per sitting: the question, the measurement as run, the numbers from the print, the verdict, what it opened.

- **2026-10-03 — Sitting 1, THE WIRING.** The question: properties 1 and 2 on the link registry (1,002 edges, 231 pointers, 79 spans). Run by `wiring_census.py` (read-only over `dependency_dispositions.yaml`); the print `prints/wiring_census_2026-10-03.out`; every link laid out in `WIRING_TABLES_2026-10-03.md`. The numbers: pointers resolved 179, backward 172, forward 7 (five a verse or two ahead, one within its chapter, one 13 chapters: Deuteronomy 15:6 to 28:3); live links 807, the text's own direction definition-first 730 (90%), named-before-its-law 40 (5%, unmarked: Genesis 19, Exodus 13, Leviticus 3, Numbers 5), teacher's transfer 30, hypothesis 7; cross-book 502 of 807; 122 links of 100+ chapters, the forty longest all Deuteronomy or Numbers 35 to Genesis, all backward, on shared rare words; hubs: max in-degree 30 (offerings) against a null 95th percentile of 22 and maximum 27 over 1,000 shuffles. **VERDICT: SUPPORTS** (properties 1 and 2 at the wiring), with the forty unmarked forward namings as the standing objection, carried to sittings 2 and 5. Report: `SITTING_1_the_wiring_2026-10-03.md`. Opened: the hand readings (13 pointers, 112 forward edges) are data in the census and can be contested row by row.
- **2026-10-03 — Sitting 2, THE STAMPS.** The question: property 5 on the four spec-and-run pairs. Run by `stamps_census.py` (read-only over `Data/tanakh.sqlite`; the hand readings its data); the print `prints/stamps_census_2026-10-03.out`; every seat, step and alignment pair in `STAMP_TABLES_2026-10-03.md`; the six runners re-run, their prints kept. The numbers: the formula at 88 Torah verses (67 receipts, 4 retold, 17 citations; the clusters Exodus 39: 10, Exodus 40: 8, Leviticus 8: 6); the four pairs cut into 47 act steps — stamped and conforming 20, stamped and departing 5, unstamped and conforming 9, unstamped and departing 13 (the null's chance of 13 or more 0.0068); the sacrificial pairs alone 10 / 1 / 3 / 5 (0.0237); the five departures of rite (Leviticus 8:10-11, 8:12, 8:30; 9:9, 9:11) all unstamped; the making (Exodus 36-38) unstamped whole, its order the reverse of the spec's; the garments' seven blocks all stamped, two of them out of the spec's order; the erection's seven stamps on the seven steps that perform a spec use clause, the two placements unstamped, two stamped steps with Moses for Aaron (40:27, 40:32); the stamps' referents 26 of 26 backward; the princes' twelve bodies 8 of 12 identical, the footer's totals recomputed equal. **VERDICT: SUPPORTS**, with the five stamped departures (two order moves, two actor changes, the eighth day's take-list) as the exception list, and one dependency: the making's seven order moves count as departures only if the spec's chapter order is an execution order (read order-free the whole-count null is 0.40; the sacrificial pairs carry the verdict). Report: `SITTING_2_the_stamps_2026-10-03.md`. Opened: the two stamped actor changes are the seats of Zevachim 101b and 21b (a stamped departure is where a sugya stands — the compile-method study's sitting 5); Leviticus 9's four pointer forms in one chapter (sitting 3); sitting 1's forty forward namings untouched by the stamps, carried to sitting 5.

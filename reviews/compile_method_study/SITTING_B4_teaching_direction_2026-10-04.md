# Part B, sitting 4 — WHICH WAY DOES THE TEACHING RUN? (2026-10-04)

**The owner's word:** "start the next step in the study." **The question in plain words:** when the Talmud teaches a chapter of the Torah something its own words do not say, where does the teaching come from? From the Talmud's discussion of that very verse, from a passage about an earlier verse, or from a passage about a later one, the way the first execution of the offerings in Leviticus 9 hands Leviticus 1 a rule it never wrote? And does the code's own wiring run the same way? **The answer in one line:** the teaching is overwhelmingly local; where it crosses verses it comes from earlier verses two and a half times as often as from later ones, and the later-teaches-earlier cases are 256 passages, listed one by one, most of them Deuteronomy's retellings reaching back into the earlier books; the code's dependencies run the other way, the later chapter calling the earlier one in six cases of seven, with 148 edges where an earlier chapter needs a later one, concentrated in Genesis and Exodus reaching into Leviticus. **Verdict:** SUPPORTS, consistent with the compile-rules picture, with one gap in the code named in section 5.

## 1. What was measured, and how

Three layers, all read-only (`direction_census.py`), no runner run.

- **Where the teaching anchors.** For each of the 10,505 passages the 4,455 recorded moves cite (sitting 2's moves, sitting 5's passage reading), the ledgers under `logic/oral_triage/` say which verses the passage is about: the link bracket on a Talmud or Mishnah row (`[LINK — Deut 9:21]`, the verses the passage cites), the "On 32:1" on a spine row, the arrow on a Mishnah row, the verse inside an Onkelos or Mekhilta address, or the verse heading a section of a block ledger. A spine row with none of these is anchored to its ledger file's chapters. Each passage's anchors were set against the chapters of the runner that cited it, in the Torah's order: LOCAL (an anchor inside the runner's chapters), EARLIER (every anchor before them), LATER (every anchor after them), BOTH, TOPIC-ROUTED (a row the docket took by its tractate's subject, carrying no verse), NO VERSE, NOT IN A LEDGER.
- **Which way the code calls.** The dependency registry's 1,002 edges between runners, and the 1,596 calls recorded inside moves, each read by the two runners' places in Torah order: the later runner calling the earlier (a definition reused) or the earlier calling the later (the earlier law needing the later chapter's code). A REVERSE edge is written backwards in the registry to avoid an import cycle; its note says which runner calls, and it was read that way.
- **The catalog's direction moves and the named example.** The run read back into the spec (M-22), the second seat's delta (M-23), the repetition test (M-24), the import (M-07) and the pointer fetch (M-10), with their chapters and runners from sitting 2; and Leviticus 9:16 in the code.

One correction fell out of the work. The two Sifrei, on Numbers and on Deuteronomy, share piska numbers, and sitting 5's passage key had dropped the book name when a runner cited "Sifrei 116:1" bare; a Numbers runner's Sifrei row was landing on the Deuteronomy ledger. The key now carries the book (from the citation, else from the runner's or ledger's book), and the Mekhilta of the installation chapters (the Sifra's section, not the Exodus Mekhilta) was separated likewise. Sitting 5's tier-2, tier-3 and tier-4f counts moved by a few passages and are corrected there; its tiers 1 and 4 did not move. Before that fix this sitting's LATER count read 450 with 331 anchored in Deuteronomy; after it, 256 and 154. The first number was the collision, not the teaching.

## 2. Where the teaching anchors

| the passage a move cites is anchored | passages | share |
|---|---|---|
| LOCAL — inside the chapter being compiled | 5,619 | 53.5% |
| EARLIER — every anchor before the chapter | 635 | 6.0% |
| LATER — every anchor after the chapter | 256 | 2.4% |
| BOTH — anchors before and after, none inside | 72 | 0.7% |
| TOPIC-ROUTED — a row taken by tractate, no verse | 3,233 | 30.8% |
| no verse on any row | 415 | 4.0% |
| not in a ledger | 275 | 2.6% |

How the anchor was read: explicit on the row 4,753; explicit on another row of the same page or section 803; the ledger's section heading 325; implied by the spine file's chapters 701.

Of the 6,582 passages with a verse anchor, 85 percent are the Talmud, the Sifra or the Sifrei discussing the very chapter; 9.6 percent come from an earlier verse; 3.9 percent from a later one; 1.1 percent from both sides. **Earlier outnumbers later 635 to 256.** By book of the compiled chapter (local / earlier / later / both / topic): Genesis 298 / 5 / 31 / 8 / 52; Exodus 164 / 33 / 49 / 6 / 289; Leviticus 905 / 23 / 33 / 8 / 287; Numbers 1,597 / 133 / 59 / 25 / 912; Deuteronomy 2,655 / 441 / 84 / 25 / 1,693. By shelf: the Talmud local 2,560, earlier 375, later 125; the spines (Sifra, Sifrei, Mekhilta, Onkelos, the midrash (homiletic readings)) local 2,707, earlier 77, later 33; the Mishnah and Tosefta local 352, earlier 183, later 98, topic-routed 900.

The topic-routed third is its own answer: those rows reached the chapter not through a verse at all but through the tractate that implements the law (the docket rule's union of link-driven and topic-routed rows). For them "which way" has no verse answer; the Mishnah's table was consulted by subject.

**The LATER passages, 256.** By the anchor's book: Deuteronomy 154, Numbers 66, Genesis 13, Leviticus 12, Exodus 11. By type: the Talmud 121, the Mishnah 95, the Sifrei 27, the Sifra 4, Seder Olam 4. By runner: the place of the name (Deuteronomy 12) 18, Naso 13, the pre-Sinai laws 11, the Horeb charge 11, the erection 10, the good land 10, the incense and shekel 9, the primeval chapters 8, Korach 8, the blessing and curse 8, the seven nations 8, the family code 7. What they are, read from the table: Deuteronomy's own later chapters teaching its earlier ones (the tithe and firstling rows of chapters 14 and 15 reaching into chapter 12's law of the place; chapter 26's confession into Korach's dues); passages on Deuteronomy 34, Moses' death, cited for Naso's matters; the Sabbath's Talmud rows, anchored at Sinai and after, cited for the creation week; the repetition rule of Sanhedrin 59a, anchored at Genesis 32 and Deuteronomy 5, deciding the pre-Sinai laws' scope; Numbers 18's dues cited for Leviticus 1's offerings. Every one is in the tables' section B with its anchors and its citation; the 635 EARLIER passages are in B2.

## 3. Which way the code calls

| the registry's 1,002 edges | edges |
|---|---|
| the later runner calls the earlier (a definition reused) | 743 |
| the earlier runner calls the later (the earlier law needs the later code) | 148 |
| overlapping spans | 34 |
| unplaced (the tape file, a span without chapters) | 77 |

The 148 backward edges by book pair, caller to callee: Genesis to Leviticus 54, Exodus to Leviticus 51, Genesis to Exodus 27, Leviticus to Leviticus 9, Numbers to Numbers 5, one each inside Exodus and Genesis. By link class: reference 75, none 36, taught transfer 29, hypothesis 8. By caller: the pre-Sinai laws 30 (the Noahide laws reaching into the Sinai engines that repeat them, the repetition test), the family code 20 (Genesis' purchase, oath, pledge and inheritance reaching the civil engines), the incense and shekel 16, the primeval chapters 11, Joseph 11, Mamre 10, the erection 9, the Exodus story 7, the ordinances 6, the sanctuary 5 (the altar's spec reaching the rites that will run on it). Every one is in section C with the registry's own words; all 1,002 edges with their direction in C2.

The 1,596 calls recorded inside moves run the same way: 1,552 the later runner calling the earlier, 26 overlapping, 18 the earlier calling the later, in 13 pairs (the second census to Zelophehad, Korach to Zelophehad, the family code to the keepers and to the Jubilee, the slave laws to the talion of Leviticus 24, the maidservant to the sanctions, the calendar to the Jubilee, the erection to the priesthood, the incense to Tzav and the priesthood, the guilt offering to Tzav, Naso and the lamps to the red heifer). Section D lists them.

The registry's 231 formula pointers ("as the LORD commanded") were resolved by hand in the sister study: 172 of 179 point backward. This census's mechanical read of the registry's words finds a target in only 66 and is not relied on.

## 4. The catalog's direction moves

| move | chapters its exemplars cite | runners citing the id | direction by construction |
|---|---|---|---|
| M-22 the run read back into the spec | 20 (Genesis 24; Exodus 25, 28, 29, 30, 31, 34, 39, 40; Leviticus 1, 2, 3, 8, 9 ...) | 9 | run to spec: Leviticus 9 to Leviticus 1-3 (later to earlier), Leviticus 9 to Numbers 6's blessing (earlier to later) |
| M-23 the second seat's delta | 20 (Genesis 2, 38; Exodus 12, 20, 31, 32, 34; Leviticus 23, 24; Numbers 1, 14, 15, 18 ...) | 7 | the second writing diffed against the first: later to earlier |
| M-24 the repetition test | 12 (Genesis 9, 32; Exodus 21-23; Leviticus 7, 12, 17, 19, 24; Deuteronomy 5, 25) | 1 | the Sinai seat decides the pre-Sinai law's scope: later to earlier |
| M-07 the cross-module import | 16 | 4 | either way (the Jubilee frees Exodus 21's slave; Leviticus 24 prices Exodus 21's eye) |
| M-10 the pointer fetch | 6 | 0 | either way |

The run read back into the spec runs run to spec, not later to earlier: Leviticus 9's execution teaches Leviticus 1 behind it and Numbers 6 ahead of it. The direction the catalog names is between a law and its first execution, wherever each sits in the text.

## 5. The named example, in the code

Leviticus 9:16: "and he brought the burnt offering and did it as prescribed." The Talmud (Menachot 93b) reads "as prescribed" as "as the law of the freewill burnt offering," and so the obligatory burnt offering, which Leviticus 1 never mentions, requires hand-laying: the run teaches the spec. In the code, the eighth-day runner's cell for 9:16 is an IMPORT: it calls the offerings runner's procedure by the pointer and grades the run against the spec. The runner's header states the backward teaching in words. The offerings runner, Leviticus 1 to 3, mentions Menachot 93b nowhere and carries no cell for the obligatory offering's hand-laying; its one "hand-laying" is the Sifra's list of what the burnt offering is valid without. The registry's edges run eighth day to offerings, to Tzav, to the sin offering, to the meal offering, all reference and procedure: the run cites the spec. **So the plan's own example is in the code as a reading at the run's seat, not as a rule in the spec's runner.** The compile's direction, the run graded against the spec by live call, is implemented; the tradition's direction, the run legislating a column for the spec, is recorded where it was read and not written back. That is a gap, and it is the catalog's M-22 claim ("legislates a column the law's own text leaves open") that the code only half honors.

## 6. The finding

The teaching runs mostly nowhere: it stays on the verse. Fifty-four percent of the passages the moves cite are the tradition's discussion of the chapter itself, and another thirty-one percent reached the chapter by subject, through the tractate, with no verse direction at all. Where a teaching crosses verses, it comes from an earlier verse two and a half times as often as from a later one, and the later cases are 256 passages, concentrated in Deuteronomy's retellings reaching back and in the repetition rule reaching from Sinai into Genesis.

The code runs the other way, and that is as it should be. The code reuses definitions: six edges in seven call an earlier runner. The 148 that call a later one sit exactly where the tradition says the later text decides the earlier: Genesis' laws scoped by their Sinai repetition, Exodus' sanctuary needing Leviticus' rites, Exodus 21's eye priced by Leviticus 24. A compiler reads the whole source; a rule derived from a later passage and applied to an earlier law is what whole-program compilation does, and the registry's backward edges are that, each with its link class and 29 of them with a named teacher.

The gap is at the plan's own example. The run-teaches-spec move is recorded as a reading where the run is compiled, with the spec's runner left as the ink wrote it. The claim "the Talmud holds the compile rules" is consistent with the record; the claim that the code writes those rules back into the spec is not yet true for M-22's twenty chapters.

## 7. The verdict

**SUPPORTS.** The teaching's direction is measured and consistent with the compile-rules picture: local in the main, earlier over later where it crosses, the later-teaches-earlier cases listed, the code's backward edges where the tradition puts them.

**What counts against the method, as measured.** The spec runners do not carry the columns the runs teach them: the M-22 teachings live at the run's seat (section 5). 36 backward edges carry no link class and 8 are hypotheses. A third of the teaching reached its chapter by subject rather than by verse, so its direction is not a verse direction. 275 passages stand in no ledger and 415 have no verse on any row.

**The honest limits.** An anchor is what the ledger row says the passage cites; a passage about many verses is placed by all of them, and a bare page citation borrows its page's anchors (803 cases). The spine rows without an explicit anchor are placed at their file's chapters (701). The runner's place is its span's chapters; a runner spanning two books is placed by its main book. The direction of a REVERSE edge is read from the registry's note. Two Sifrei and two Mekhiltas were confused until this sitting; the fix is in the shared parser.

**What it opened.** The M-22 write-back debt: for each of the twenty chapters where a run teaches a spec, the taught column to be written into the spec's runner as a cell citing the run's passage, or the registry to carry an explicit run-to-spec edge. The 36 unclassed backward edges to be classed. The sister study's sitting 5 (the retellings) will meet this sitting's 154 Deuteronomy-anchored LATER passages from the other side.

## Evidence
- `direction_census.py` (the spine types anchored by their file and the book order are its data); `prints/direction_census_2026-10-04.out` (the print every number here was read from); `DIRECTION_TABLES_2026-10-04.md` (A every runner's anchor counts; B the 256 LATER passages with anchors and citations; B2 the 635 EARLIER; C the 148 backward edges with the registry's words; C2 all 1,002 edges with direction; D the 13 backward call pairs; E the catalog's direction moves).
- `circularity_census.py` (the shared passage reader, corrected here for the two Sifrei and the two Mekhiltas; sitting 5's print rerun and its counts corrected in its report); `World/step9/dependency_dispositions.yaml` (the registry); `logic/oral_triage/` (the anchors); `World/step9/cold_run_shemini_day.py` and `cold_run_offerings.py` (the named example).

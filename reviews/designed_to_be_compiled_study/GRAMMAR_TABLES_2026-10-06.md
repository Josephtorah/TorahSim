# Sitting 9 — LAW GRAMMAR AND STORY GRAMMAR — the tables (2026-10-06)

Every number in `SITTING_9_law_grammar_and_story_grammar_2026-10-06.md` is read from `prints/grammar_census_2026-10-06.out`, written by `grammar_census.py` (read-only over `Data/tanakh.sqlite`, whose grammar column tags every one of the Torah's 79,982 words; the JPS 1917 English; `Data/sefaria_export/Sefer_HaMitzvot/en.json`). The chapter labels are by hand (HAND) and are in the script; the full 187-row chapter table is in the print.

## T0. The verb forms counted
| form | plain meaning | the tag |
|---|---|---|
| story verb ("narr") | "and then he did": the storyteller's chain of events | the sequential imperfect, code w |
| command ("cmd") | "you shall," "do," "do not," spoken to a second person | second-person imperfect, converted perfect, imperative, jussive; and the infinitive absolute used as a command ("Remember," "Honour") in a verse with no story verb |
| rule ("rule") | "he shall," "it shall be": the third-person statement of what is to be | third-person imperfect, converted perfect, jussive |
| background ("perf3") | "a man has done," "he smote": the third-person perfect | |

## T1. The chapters: six labels by hand, and what the grammar says
| label (HAND) | chapters | story verbs per 100 words | commands | rules |
|---|---|---|---|---|
| LAW | 61 | 0.6 | 4.7 | 9.2 |
| STORY | 84 | 9.5 | 2.6 | 2.0 |
| MIXED | 16 | 4.3 | 3.6 | 3.9 |
| SPEECH (Moses' retelling and exhortation, Deuteronomy 1-11, 27-30) | 15 | 2.3 | 5.4 | 3.9 |
| SONG (Genesis 49; Exodus 15; Numbers 23-24; Deuteronomy 32-33) | 6 | 5.3 | 3.1 | 6.0 |
| LIST (the censuses and the itinerary, Numbers 1, 2, 7, 26, 33) | 5 | 4.3 | 0.8 | 1.1 |

**The grammar's one rule:** a chapter is STORY if its story verbs outnumber its commands and rules together, else LAW. Against the hand labels: **LAW 61 of 61 called LAW; STORY 72 of 84 called STORY.** The twelve story chapters the grammar calls LAW: Genesis 6, 15, 44; Exodus 3, 5, 7, 10, 11, 19, 33; Numbers 14; Deuteronomy 31 — every one a chapter carried by dialogue (God's commands to Noah, the covenant speech to Abram, the burning bush, Pharaoh's negotiations, Joseph's steward, the spies' sentence, Moses' charge to Joshua). *Corrected 2026-10-06: the first print had skipped verbs carrying an attached pronoun; the counts here are from the corrected run, the verdict unchanged.*

**Deuteronomy's speech chapters by the grammar:** 1 and 9 called STORY (Moses retelling the journey, "and we went"); 2-6, 10-11, 27-30 called LAW (exhortation, "thou shalt").

## T2. Verses that carry both grammars
| | verses |
|---|---|
| verses in the Torah | 5,853 |
| verses with both a story verb and a command or rule | 574 |
| of these, with a speech frame in the verse ("and the LORD spoke unto Moses, saying"; "and he said") | 496 |
| without a frame | 78 — in STORY chapters 43, LAW 17, SONG 7, SPEECH 6, MIXED 5 |

**The 17 frameless mixes inside LAW chapters, read:** Exodus 20:25 (case law whose condition narrates, "if thou lift up thy tool upon it"); Leviticus 16:34 (the law's closing stamp, "and he did as the LORD commanded Moses"); Leviticus 20:23 and 20:26 (motive clauses telling the story as the law's reason: "for they did all these things, and therefore I abhorred them"; "and have set you apart"); Numbers 5:27 (a procedure's sequence told in story forms); Numbers 15:34 (a real story inside the law chapter: the wood-gatherer "and they put him in ward"); Numbers 35:16, 17, 18, 20, 21, 23 (case law whose protasis narrates the deed: "if he smote him ... so that he died"); Deuteronomy 15:15 and 24:18 (the law's reason told as story: "thou wast a bondman in Egypt, and the LORD thy God redeemed thee; therefore I command thee"); Deuteronomy 22:14, 22:16 and 26:5 (speech the law scripts: the husband's charge, the father's answer, the first-fruits recital "a wandering Aramean was my father, and he went down into Egypt").

**The 43 in STORY chapters** are of three kinds (read from the first twelve): speech continuing from a frame in the verse before (Genesis 12:19, 33:11, 37:27); the third-person imperfect used for a past habit in narration ("out of that well they watered the flocks," 29:2; 30:38); and jussives in the story ("let them be for lights ... and it was so," 1:15; "judge betwixt us," 31:53).

## T3. The tradition's own law map: Sefer HaMitzvot
| | count |
|---|---|
| commandments | 613 |
| whose opening cites a Torah verse | 588 (the other 25 quote the verse's words without a reference) |
| distinct anchor verses (the first verse each commandment cites) | 440 |
| anchors by book | Genesis 3, Exodus 88, Leviticus 166, Numbers 41, Deuteronomy 142 |
| anchors with law grammar (a command or a "he shall") | 426 |
| anchors with story grammar only | 3 (Leviticus 23:26 and Numbers 35:1 are passage heads, "and the LORD spoke unto Moses, saying"; Deuteronomy 13:14 the condemned city's case told as a story) |
| anchors with no finite verb of either kind | 9 (nominal sentences: "This month shall be unto you the beginning of months"; "I am the LORD thy God") |
| anchors not placeable | 2 (one a slip in the source, Leviticus 30:7; one in the English numbering of Leviticus 6) |
| anchors by the chapter's hand label | LAW 384, MIXED 34, SPEECH 16, STORY 2, LIST 1, SONG 1 |

A limit: the source cites some chapters in the English verse numbering (Leviticus 6, Exodus 22, Numbers 17 and 30 differ from the Hebrew by a few verses); a shifted anchor lands on a neighbor in the same law chapter.

## T4. Case law branches, bare commands do not
Per LAW chapter: verses opening a case ("if" or "when" with a third-person verb) against verses with a bare second-person command and no "if."
| chapter | case verses | bare commands |
|---|---|---|
| Exodus 20 (the Decalogue) | 3 | 12 |
| Exodus 21 | 26 | 1 |
| Exodus 22 | 18 | 6 |
| Exodus 23 | 5 | 16 |
| Leviticus 19 | 6 | 23 |
| Deuteronomy 22 | 14 | 9 |
| all 61 LAW chapters | 368 | 526 |

The full per-chapter list is in the print.

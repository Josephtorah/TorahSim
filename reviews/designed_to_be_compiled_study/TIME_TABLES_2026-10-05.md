# Sitting 6 — THE CLOCK — the tables (2026-10-05)

Every number in `SITTING_6_the_clock_2026-10-05.md` is read from `prints/time_census_2026-10-05.out`, written by `time_census.py` (read-only over `Data/tanakh.sqlite`, `World/step9/calendar_parameters.yaml`, `World/step9/cold_run_sequence.py`, `World/step9/checkpoint_positions.yaml` and the one database `World/journal/data/world.sqlite`). English quotes are the JPS 1917 translation on the shelf. HAND marks a sort done by reading.

## T1. The day's edge
Verses with both "evening" (lemma 6153) and "morning" (1242): **23** in the Torah. The six of Genesis 1 (1:5, 8, 13, 19, 23, 31) are the formula "and there was evening and there was morning" and define the day. The other seventeen (Genesis 49:27; Exodus 16:8, 16:12, 16:13, 18:13, 18:14, 27:21, 29:39, 29:41; Leviticus 6:13, 24:3; Numbers 9:15, 9:21, 28:4, 28:8; Deuteronomy 16:4, 28:67) name both times of day and none states a different edge (HAND). Leviticus 23:32, "from even unto even," is not in the list (it has no "morning") and agrees with the edge (HAND).

## T2. The dated verses (Y a year named, M a month named, D a day of the month named)
| book | Y | M | D | dated verses |
|---|---|---|---|---|
| Genesis | 4 | 5 | 5 | 7 |
| Exodus | 1 | 6 | 5 | 7 |
| Leviticus | 7 | 8 | 9 | 17 |
| Numbers | 4 | 13 | 12 | 15 |
| Deuteronomy | 4 | 1 | 1 | 4 |
| the Torah | 20 | 33 | 32 | **50** |

**The seven full stamps (year, month and day in one verse):** Genesis 7:11 (the flood begins), Genesis 8:13 (the waters dried), Exodus 40:17 (the tabernacle raised), Numbers 1:1 (the census commanded), Numbers 10:11 (the cloud lifts), Numbers 33:38 (Aaron dies), Deuteronomy 1:3 (Moses begins to speak).

**Dates that name the going out of Egypt in the same verse (the era):** Exodus 16:1, 19:1; Numbers 1:1, 9:1, 33:38 (5). Deuteronomy 1:3's "fortieth year" names no era in the verse.

**The fifty sorted by hand (HAND):** 19 date a narrated event — Genesis 7:11, 8:4, 8:5, 8:13, 8:14, 14:5, 47:18; Exodus 16:1, 19:1, 40:17; Numbers 1:1, 1:18, 9:1, 9:5, 10:11, 20:1, 33:3, 33:38; Deuteronomy 1:3. 31 give a law its calendar place — Exodus 12:2, 12:3, 12:18, 40:2; Leviticus 16:29, 19:24, 19:25, 23:5, 23:6, 23:24, 23:27, 23:32, 23:34, 23:39, 23:41, 25:4, 25:9, 25:10, 25:11, 25:20, 25:21; Numbers 9:3, 9:11, 28:16, 28:17, 29:1, 29:7, 29:12; Deuteronomy 15:9, 15:12, 26:12.

## T3. The command to count — the root s-p-r, סָפַר ("he counted"), lemma 5608, every verb in the Torah
| form | tokens |
|---|---|
| the qal stem, "count" | 10 |
| the piel stem, "tell, recount" | 13 |
| other stems | 2 |
| **commands to count** (qal; second person, or "and he/she shall count") | **7** |

The seven: Genesis 15:5 (to Abraham, "count the stars," a story); Leviticus 15:13, 15:28, 23:15, 23:16, 25:8; Deuteronomy 16:9 (six law seats). The four parts of each law counter (HAND, from the verses):
| counter | start event | unit | length | at expiry |
|---|---|---|---|---|
| the sheaf count, Leviticus 23:15-16, Deuteronomy 16:9 | the sheaf brought / the sickle put to the grain | days, grouped in weeks | fifty days, seven weeks | the new grain offering |
| the jubilee count, Leviticus 25:8 (its start at 25:2) | "when you come into the land" | years | forty-nine | the horn on the tenth of the seventh month; the fiftieth year hallowed |
| the discharge, Leviticus 15:13 and 15:28 | the discharge stops | days | seven | wash, and be clean |

## T4. The stated sums
| life | begot at | lived after | total stated | holds? |
|---|---|---|---|---|
| Adam | 130 (5:3) | 800 (5:4) | 930 (5:5) | yes |
| Seth | 105 | 807 | 912 | yes |
| Enosh | 90 | 815 | 905 | yes |
| Kenan | 70 | 840 | 910 | yes |
| Mahalalel | 65 | 830 | 895 | yes |
| Jared | 162 | 800 | 962 | yes |
| Enoch | 65 | 300 | 365 | yes |
| Methuselah | 187 | 782 | 969 | yes |
| Lamech | 182 (5:28) | 595 (5:30) | 777 (5:31) | yes |
| Noah | 600 at the flood (7:6) | 350 (9:28) | 950 (9:29) | yes |
| Jacob | 130 at the going down (47:9) | 17 in Egypt (47:28) | 147 (47:28) | yes |

Nine of nine in Genesis 5, read by the parser from the Hebrew number words; Noah and Jacob the same. One tension the text itself holds: Noah is 500 when his sons are named (5:32) and 600 at the flood (7:6), so Shem would be 100 at the flood; 11:10 says Shem was 100 "two years after the flood." The engine's checkpoint C4 records the two-year gap as DIVERGE.

## T5. The units of time
| stated conversion | verse |
|---|---|
| seven complete weeks, "fifty days" to the morrow after the seventh week | Leviticus 23:15-16 |
| seven sabbaths of years = forty-nine years | Leviticus 25:8 |
| a day for a year | Numbers 14:34 |

| a length the text never states | verses found |
|---|---|
| a month's length (month + day + a number 28 to 31) | **none** |
| a year's length (year + day + a number 354 to 366) | **none** |
| "a month of days," the idiom for a whole month, no number | 4: Genesis 29:14; Numbers 11:20, 11:21; Deuteronomy 21:13 |
| "thirty days" | 2, both mourning: Numbers 20:29 (Aaron), Deuteronomy 34:8 (Moses) |

Computable, never stated: the flood's "hundred and fifty days" (7:24, 8:3) runs from the seventeenth of the second month (7:11) to the seventeenth of the seventh (8:4), five months, thirty a month. The clock registry's month is the tradition's, twenty-nine days and a half (Rosh Hashanah 25a); the engine's checkpoint C1 on the flood's 150 days is DIVERGE and OPEN-4.

## T6. "Next" without "how long"
| phrase | verses |
|---|---|
| "after these things" | 6, all Genesis: 15:1, 22:1, 22:20, 39:7, 40:1, 48:1 |
| "afterward" (after + thus) | 19 |
| "at the end of" with a number (a stated interval) | 8: Genesis 8:6 (forty days), 16:3 (ten years), 41:1 (two years); Exodus 12:41 (430 years); Numbers 13:25 (forty days); Deuteronomy 9:11 (forty days and nights), 15:1 and 31:10 (seven years) |
| "at the end of" without a number | 1: Genesis 4:3, "in process of time" |

## T7. The sequence verbs ("and he did," "and it was" — the narrative's "then"), all stems
| book | sequence verbs | of words | share |
|---|---|---|---|
| Genesis | 2,105 | 20,612 | 10.2% |
| Exodus | 888 | 16,713 | 5.3% |
| Leviticus | 189 | 11,950 | 1.6% |
| Numbers | 750 | 16,413 | 4.6% |
| Deuteronomy | 255 | 14,294 | 1.8% |

## T8. The clock's settings — `World/step9/calendar_parameters.yaml`
| channel | settings |
|---|---|
| the verse's own (ink) | 11: the day begins at evening; month one; the sabbatical seventh year; the forty-nine-year cycle; the fiftieth year; the horn on the tenth of the seventh month; the festival dates; how "in the Nth year of X's life" is read; where a forty-day window is counted from; Laban's "ten times"; Laban's seven days' pursuit |
| received from the tradition | 59: the month's length (29 days 12 hours 793 parts), the added month and its place, the four new years, the grounds and threshold for adding a month, the solar year, the rounding of a king's year, the jubilee's start and sanctification, the patriarchs' birth months, the second tablets' day, and the rest |
| derived from the text's own arithmetic | 3 |
| a rounding | 1 (whole days for the half-day month) |
| modeled | 1 (the equinox's offset) |
| total | 75 |

## T9. The engine's record
| item | count |
|---|---|
| markers on the tape (dated anchors placed by hand from the verses) | 173 |
| timer-set events in the one database's tape layer | 660 (40 distinct subjects, written by 8 runs of the tape) |
| timer-fire events | 612 |
| checkpoints (stated facts the computed clock is checked against) | 361: 343 MATCH, 18 DIVERGE |

The eighteen DIVERGE sorted by hand (HAND): three are the text against the text — C1 the flood's 150 days against the months (the month's length), C3a the 430 years (Exodus 12:40) against the generations when read from the descent, C4 Shem's two years; two are settings of the 430 (C3c-literal, C3d-85); the other thirteen are the tradition's dates against the text's count (CS0, CS1, CS4, C10, CE3, CF2, CM5, CH1) or counts outside time (CD8, CE8, CF6, CK4, CJ3b).

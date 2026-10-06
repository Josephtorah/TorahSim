# Sitting 4 — THE TWO CHANNELS (2026-10-04)

**The owner's word:** "lets finish the theory's. do number 4." **The property under test (the plan's fourth):** quantities are left to a second channel. The text says "a tenth"; it never says how big a tenth is. A program keeps its counts in the code and its magnitudes in a configuration it reads at run time; if the Torah was written to be compiled, it should state how many freely and how big almost never, and the code built from it should have had to fetch the sizes from somewhere else. **The answer in one line:** the text states 2,488 numbers and names its measure units 233 times, relates one unit to another in six verses, and gives no unit an absolute size anywhere; the code that runs it keeps 75 calendar quantities in a registry of its own, 59 of them labeled by the registry itself as received from the tradition and not from the verse. **Verdict:** SUPPORTS.

## 1. What was measured, and how

Four counts, all read-only (`two_channels_census.py`). The text's numbers: every cardinal and ordinal numeral in the five books, found by the morphology column of `Data/tanakh.sqlite`, which marks a numeral as such, so no word list was needed; the three fraction words (half, twice written; the tenth-part). The text's units: every token of the fourteen measure units the Torah uses, by lemma, each verified against the database's own forms (the shekel, the gerah, the ephah, the hin, the log, the omer, the tenth-part, the cubit, the handbreadth, the span, the homer, the seah, the beka, the talent — the talent kept only where a metal or a number stands beside it, since the same word is a loaf and a plain). The internal definitions: every verse in which two units stand together with a number, each read by hand as a definition (one unit stated in terms of another) or a recipe or price. The code's second channel: the runners' DATA rows read from their source by Python's own parser, classified by what the row holds; the calendar registry's parameters by the channel the registry labels for each; the dependency registry's PARAMETER edges.

## 2. The text's numbers

| book | cardinals | ordinals |
|---|---|---|
| Genesis | 480 | 42 |
| Exodus | 547 | 67 |
| Leviticus | 190 | 53 |
| Numbers | 915 | 62 |
| Deuteronomy | 121 | 11 |
| the Torah | 2,253 | 235 |

Two thousand four hundred and eighty-eight numerals, the fraction words beside them: half, מַחֲצִית ("machatzit") 11, half, חֵצִי ("chatzi") 31, the tenth-part, עִשָּׂרוֹן ("issaron") 33. Numbers, the book of the censuses, carries two in five. The text is not shy of counting.

## 3. The text's units

| unit | tokens | where |
|---|---|---|
| the cubit (אַמָּה, ammah) | 73 | Genesis 5, Exodus 59, Numbers 6, Deuteronomy 3 |
| the shekel (שֶׁקֶל) | 63 | Genesis 2, Exodus 14, Leviticus 14, Numbers 33 |
| the tenth-part (עִשָּׂרוֹן, issaron) | 33 | Exodus 1, Leviticus 5, Numbers 27 |
| the hin (הִין) | 16 | Exodus 3, Leviticus 2, Numbers 11 |
| the ephah (אֵיפָה) | 9 | Exodus 1, Leviticus 3, Numbers 2, Deuteronomy 3 |
| the talent (כִּכָּר, kikkar) | 8 | Exodus 8 |
| the omer as a measure (עֹמֶר) | 6 | Exodus 6 |
| the log (לֹג) | 5 | Leviticus 5 |
| the gerah (גֵּרָה) | 4 | Exodus 1, Leviticus 1, Numbers 2 |
| the span (זֶרֶת, zeret) | 4 | Exodus 4 |
| the handbreadth (טֹפַח, tofach), the homer (חֹמֶר), the beka (בֶּקַע) | 2 each | Exodus; Leviticus and Numbers; Genesis and Exodus |
| the seah, סְאָה ("seah") | 1 | Genesis 18:6 |

Two hundred and thirty-three unit tokens against 2,488 numerals: the text counts eleven times more often than it measures, and when it measures it names the unit and moves on. Every token is in the tables' section B with its verse. (The omer as the sheaf of Leviticus 23 and Deuteronomy 24, the same word, is counted apart and is not a measure.)

## 4. The internal definitions

Nineteen verses hold two units and a number. Read one by one, **six define a unit by another unit** and thirteen are recipes or prices (a tenth-part of flour with a fourth of a hin of oil; a homer of barley at fifty shekels; the census gold in talents and shekels).

| the definition | where | the value |
|---|---|---|
| the shekel is twenty gerah | Exodus 30:13; Leviticus 27:25; Numbers 3:47; Numbers 18:16 | four seats, one value |
| the omer is the tenth of the ephah | Exodus 16:36 | one seat |
| the beka is half a shekel | Exodus 38:26 | one seat |
| the talent is three thousand shekels | Exodus 38:25-26, by arithmetic: 603,550 half-shekels make 100 talents and 1,775 shekels | derived, not stated |

Every one of these relates a unit to another unit. **No verse gives any unit an absolute size**: not the gerah in grains of anything, not the ephah as a volume, not the cubit as a length of a body or a rod. The ratios are stated consistently where they are stated at all (the shekel's twenty gerah at four seats with one value), which the plan named as the thing that would count against the theory if it failed. The magnitudes are simply not in the text. They are where the plan said they would be: in a second channel. Every verse is in section C, quoted whole.

## 5. The code's second channel

The code built from this text had to get the sizes from somewhere, and the registries say where.

**The calendar registry** (`World/step9/calendar_parameters.yaml`) holds 75 quantities the engine's clock needs: the day's boundary, the month's rounding, the festivals' days, the year's turn. The registry labels each with its channel. **Received from the tradition 59; from the verse 11; derived 3; a rounding 1; modeled 1.** Four quantities in five that make the calendar run are not in the Torah's text; the registry says so of itself, row by row, with the teacher named under the link review law.

**The DATA cells.** In the Genesis-to-Leviticus runners, where one data row is one cell, 98 cells carry a quantity or a table the verse does not give: 27 are a date or a clock, 21 are a measure's size (the olive's bulk, the egg, the cubit's handbreadths, the log, the sela), 12 a count or a table, 9 a threshold the text leaves open, 6 a name or a list, 2 a price, 21 unclassified by the keyword reading. The Numbers and Deuteronomy runners write a data note per fact rather than per cell, 1,729 notes, most of them the readback tables, the parameters and the dates of the row-driven compile; 39 of them are measures' sizes. The registry adds 14 PARAMETER edges, a quantity read from another runner's data with no procedure called. Sections D to F list every row.

## 6. The finding

The property holds as the plan stated it. The Torah states how many with abandon, 2,488 times, and how big almost never: it names fourteen units 233 times, ties them to each other in six verses, and never once says what any of them is in the world. The one place it comes close, the talent, it leaves to arithmetic. The sizes live elsewhere, and the code's own registries show the elsewhere: 59 of 75 calendar quantities received from the tradition, and the measures' sizes among the data cells, each labeled as data and not as the verse's law.

That is the shape of a program with a configuration file. The code carries the logic and the counts; the configuration carries the magnitudes, read at run time. The tradition's own saying about the measures, that they were given to Moses at Sinai and not written, is the second channel naming itself.

## 7. The verdict

**SUPPORTS.**

**What counts against the theory, as measured.** Nothing in the counts. The ratios the text does give are consistent (the shekel's twenty gerah at four seats), so the plan's failure condition, quantities stated inconsistently where stated at all, did not trigger.

**The honest limits.** The unit list is fourteen; a measure named once under a word the lemma list does not carry would be missed. The definition reading is a hand reading of nineteen verses, each shown. The data-cell classifier is a keyword reading and leaves 21 of 98 class-form cells and 956 of 1,729 trail notes unclassified; the calendar registry's channel labels are the registry's own, not re-read here. The cubit's 73 tokens are mostly the sanctuary's dimensions, where the text gives counts of cubits and never the cubit's length.

**What it opened.** A sitting could read the 21 measure-size cells against the tradition's own measure table (Eruvin 4a and its kin) to show the second channel's source row by row. The talent's derived ratio is a small proof of the text's arithmetic consistency worth adding to sitting 2's checksum footer.

## Evidence
- `two_channels_census.py` (the unit lemmas and the definition reading are its data); `prints/two_channels_census_2026-10-04.out` (the print every number here was read from); `TWO_CHANNELS_TABLES_2026-10-04.md` (A numerals by book; B every unit token with its verse; C the nineteen verses quoted; D every DATA row by form and class; E the 75 calendar parameters by channel; F the 14 PARAMETER edges).
- `Data/tanakh.sqlite` (the words with lemma and morphology); `World/step9/calendar_parameters.yaml`; `World/step9/dependency_dispositions.yaml`; the 78 runners' source under `World/step9/`.

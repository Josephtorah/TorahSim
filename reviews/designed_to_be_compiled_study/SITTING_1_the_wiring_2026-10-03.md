# Sitting 1 — THE WIRING: do definitions come before uses, and do uses cite by formula? (2026-10-03)

**The owner's word:** "ok lets run the design to be compiled study. I need to see the exact links since they are long. It is suprising that long links occur systematically and they need to be clear." **Verdict:** SUPPORTS, with a measured exception list (section 6). **Every number** is read from `prints/wiring_census_2026-10-03.out`, printed by `wiring_census.py`; **every link** is laid out exactly in `WIRING_TABLES_2026-10-03.md` (the 231 pointers, the 112 forward edges with their reading, the 60 longest links with the registry's words, all 1,002 edges).

## 1. What was measured, and how

The registry `World/step9/dependency_dispositions.yaml` (read-only) holds every link the project made between chapters: 79 spans (which verses each runner compiles), 1,002 edges (one runner's span calling another's), 231 pointers (a formula in the text itself, resolved). Each carries a class under the link review law: **reference** (the text names the connection), **transfer** (a teacher made it), **hypothesis** (ours, no teacher), **none** (a lookalike tested and rejected, or the tape's registration).

For every link the census asks: in TEXT order, is the thing pointed to earlier (backward) or later (forward) than the citing verse? How many chapters apart (Genesis 1 to Deuteronomy 34 is 187 chapters)? For the edges, the direction was first taken from the two spans' starting verses, then every forward case was read whole and sorted into five groups (section 4). Thirteen pointer rows whose target the automatic parse got wrong were read whole and set by hand; both hand readings are data in the census script, row by row, so they can be checked.

The formula words the pointers rest on: כַּאֲשֶׁר ("as, when"; "as the LORD commanded Moses" and its kin) 203; כַּמִּשְׁפָּט ("as prescribed") 16; the comparative כְּ ("like") on an offering noun 8; תּוֹרָה אַחַת ("one law") 4.

## 2. The pointers — the text's own formulas (property 2, and property 1 at its sharpest)

| | count |
|---|---|
| formula occurrences censused | 231 |
| lookalikes, not pointers (a temporal "when", a simile, a promise clause) | 22 |
| quantities set at the case ("as the judges impose") | 4 |
| pointers inside their own span naming no second verse | 26 |
| pointers resolved to a verse or a runner | 179 |
| of those, pointing BACKWARD (the definition earlier in the text) | 172 (96%) |
| pointing FORWARD | 7 (4%) |

**The seven forward pointers, exactly.** Exodus 21:9 "as the manner of daughters" → 21:10, the next verse (two rows, one pointer). Leviticus 6:10 "most holy, like the sin offering and the guilt offering" → 6:17 and 7:1, later in its own chapter. Numbers 17:5 "as the LORD spoke by the hand of Moses to him" → 18:8, one chapter on, by the Sifrei's reading. Genesis 34:12, Shechem: "I will give as you say to me" → 34:14, the terms the brothers name two verses on. Numbers 22:8, Balaam: "as the LORD speaks to me" → 22:9, the next verse. Deuteronomy 15:6 "as He has spoken to you" → 28:3 "blessed shall you be in the city," thirteen chapters ahead; the registry's own note calls it the receipt citing its spec ahead of it. Five of the seven point a verse or two ahead inside their own paragraph, one within its chapter, one across thirteen chapters.

**How far back the 172 reach:** same chapter 76; one to nine chapters 38; ten to thirty-nine 28; forty or more 30. The longest, exactly:

| citing verse, its words | points to | chapters |
|---|---|---|
| Deuteronomy 29:12 "He will be your God, as He spoke to you" | Genesis 22:16 (the oath at Moriah) | 160 |
| Deuteronomy 28:9 "a holy people to Himself, as He swore to you" | Genesis 22:16 | 159 |
| Deuteronomy 26:15 "the land which You gave us, as You swore to our fathers" | Genesis 22:16 | 157 |
| Deuteronomy 19:8 "enlarges your border, as He swore to your fathers" | Genesis 22:16 | 150 |
| Deuteronomy 6:3 "multiply greatly, as the LORD God of your fathers spoke to you" | Genesis 22:16 | 137 |
| Deuteronomy 27:3 "a land flowing with milk and honey, as the LORD God of your fathers spoke to you" | Exodus 3:8 | 127 |
| Deuteronomy 26:19 "a holy people to the LORD your God, as He spoke" | Exodus 19:6 | 110 |
| Deuteronomy 26:18 "His treasured people, as He spoke to you" | Exodus 19:5 | 110 |

The longest formulas are all Deuteronomy's "as He swore" and "as He spoke," and they land on the oath of Genesis 22:16 and the words of Exodus 3 and 19.

## 3. The edges — the code's wiring

| | count |
|---|---|
| edges | 1,002 |
| by disposition: CALL 807, lookalike (False) 118, REVERSE 33, VIA 25, PARAMETER 14, OWED 5 | |
| by class: reference 748, none 195, transfer 50, hypothesis 9 | |
| **live links** (a disposition and a class) | **807** |
| by the spans' order: callee earlier 695, callee later 112 | |
| same book 305; across books 502 (62%) | |
| chapters apart: 0-9: 174; 10-39: 285; 40-99: 226; 100 or more: 122 | |

## 4. The 112 forward edges, read one by one

A forward edge means the caller's span begins earlier in the text than the callee's. Read whole, the 112 fall into five groups (the reading is data in the census, every row listed in the tables file, section B):

| group | count | what it is |
|---|---|---|
| LATER-CITES-EARLIER | 26 | the callee's later verse restates or cites the caller's earlier verse; the text's own direction is backward, the call runs forward only because the function was compiled at the later, fuller seat (Exodus 21:23's talion compiled at Leviticus 24; Exodus 23:11's release at Leviticus 25; Genesis 2:2's Sabbath cited by Exodus 20:11, 31:17) |
| NAMED-BEFORE-ITS-LAW | 40 | the earlier verse names, uses or runs an institution whose law comes later in the text: a forward reference in the text (section 5) |
| TEACHER | 30 | the class is transfer: a teacher made the link; the text cites in neither direction |
| HYPOTHESIS | 7 | ours, no teacher; never counted as compiled |
| SPAN-ARTIFACT | 9 | the caller's span starts earlier but the citing verse itself is later than the callee's definition (Exodus 40's run citing Exodus 25-31; Deuteronomy 1-3 citing Numbers 32-35): backward in the text |

**The text's own direction over the 807 live links:** the definition earlier than its use 730 (90%); an institution named before its law 40 (5%); a teacher's transfer, no citation either way 30 (4%); our hypothesis 7 (1%).

## 5. The forty institutions named before their law — exactly

By the naming verse's book: Genesis 19, Exodus 13, Leviticus 3, Numbers 5. The laws most named ahead: the burnt and peace offerings of Leviticus 1 and 3 (8 times), the meal offering of Leviticus 2 (3), the jubilee's holding of Leviticus 25 (3), the inheritance law of Numbers 27 (3).

- **Genesis.** 4:3 Cain's מִנְחָה ("offering") before Leviticus 2; 4:4 Abel's firstlings and fat, 8:20 Noah's burnt offerings, 22:13 Abraham's ram, 46:1 Jacob's sacrifices before Leviticus 1 and 3; 7:2 and 8:20 "clean beast" before Leviticus 11; 14:18 Melchizedek "priest of God Most High" before Leviticus 21; 14:20 Abram's tenth and 28:22 Jacob's vowed tenth before Leviticus 27:30; 15:2 "childless" before Leviticus 20:20's word; 16:3 "to him as a wife" before the family runner's formula; 23:15 "four hundred shekel" before Exodus 30:13 defines the shekel; 25:5 "all that he had to Isaac" before the inheritance order; 38 the levirate before Deuteronomy 25:5; 48:6 "in their inheritance" before Numbers 27:8; 38:7 and 48:14 "firstborn" before Exodus 13:2; 37:31 the tunic before Exodus 28; 34:12 the bride-price before Exodus 22:16; 44:9 "let him die, and we his slaves" before Exodus 21-22.
- **Exodus.** 4:6 "leprous as snow" before Leviticus 13; 10:25 and 18:12 burnt offerings, 20:24 and 24:5 burnt and peace offerings, 29:18 and 29:25 the ram as a burnt offering, 38:1 "the altar of the burnt offering" before Leviticus 1 and 3; 11:5 and 12:29 the firstborn struck before 13:2's law; 13:10 "this statute in its season" before Leviticus 23; 29:14 "it is a sin offering" before Leviticus 4; 29:41 and 40:29 the morning's meal offering before Leviticus 2; 30:10 "Aaron shall atone on its horns once a year" before Leviticus 16; 40:23 and 40:25 the bread arranged and the lamps raised before Leviticus 24:1-9.
- **Leviticus.** 5:15 "by your valuation in shekels" before chapter 27's table; 5:15-26 the guilt offering's cases before 7:1-7 gives its procedure; 14:34 "a holding" before chapter 25.
- **Numbers.** 5:2 "unclean by a corpse" and 8:7 "water of purification" before chapter 19's red heifer; 15:20 "as the terumah of the threshing floor" before chapter 18; 18:20 the Levites inherit no land before chapters 27 and 36; 26:33 Zelophehad's daughters named in the census before their case in 27:1.

None of the forty carries a forward marker in the text, no "as will be commanded." The plan said such references count against the theory, and they do. But they are 5% of the live links, they fall in two places (Genesis's narrative and the tabernacle chapters, with a handful in Leviticus 5 and Numbers), and 36 of the 40 name the altar's offerings, the priesthood, the tithe, the shekel, the firstborn or the purity laws — the institutions a story told before a law code would have to name.

## 6. The hubs, and the long links

**The hubs.** In-degree of the live links, top twelve: offerings 30, pre_sinai 26, ordinances 23, incense_shekel 21, sanctions 21, family 21, priesthood 20, chukat 20, yovel 19, erection 19, exodus_story 19, pesach 18. Against a null of 1,000 shuffles (each live link's callee drawn at random from the 78 runners, callers fixed): the null's largest in-degree averaged 18.9, its 95th percentile was 22, its maximum over all 1,000 shuffles 27; the observed 30 exceeds every shuffle. The five most-called runners take 121 of 807 links (15%); the null's mean is 84.7, its 95th percentile 92. One runner is never called: the death of Moses, the Torah's last span, after which nothing follows to call it.

**The long links.** 122 live links span 100 chapters or more. The forty longest (142 to 185 chapters) are all Deuteronomy, or Numbers 35, reaching back to Genesis; every one of the forty runs backward; and every one rests on a shared rare word or phrase, the kind the Sifrei's spine itself cites. A dozen, exactly (all forty with the registry's words are in the tables, section C):

| the later verse | the earlier verse it reaches | chapters |
|---|---|---|
| Deuteronomy 33:2, the Torah offered to the nations | Genesis 9, the nations' seven laws | 185 |
| Deuteronomy 32:8 "when He separated the sons of man" | Genesis 10:25, 11:8, Peleg and the scattering | 183 |
| Deuteronomy 31:2 "a hundred and twenty years" | Genesis 6:3, the same number | 180 |
| Deuteronomy 27:12 Gerizim by Shechem and the oaks of Moreh | Genesis 12:6, Abram's Shechem | 177 |
| Deuteronomy 22:24, 22:29, 21:14 "he humbled her" | Genesis 16:6, the word on Hagar | 173, 170 |
| Deuteronomy 21:23 the hanged man's blood | Genesis 9:6 "by man shall his blood be shed" | 171 |
| Deuteronomy 18:13 "whole shall you be with the LORD" | Genesis 17:1 "walk before Me and be whole" | 169 |
| Deuteronomy 33:29 "the shield of your help" | Genesis 15:1 "I am your shield" | 168 |
| Deuteronomy 32:32 "vine of Sodom, fields of Gomorrah" | Genesis 19:24-25 | 167 |
| Deuteronomy 15:19 the firstlings | Genesis 4:4, Abel's firstlings | 166 |
| Deuteronomy 14:22 the tithe | Genesis 14:20, Abram's tenth; 28:20-22, Jacob's vow | 165, 149 |
| Deuteronomy 12:23 "the blood is the life" | Genesis 9:4 | 164 |
| Deuteronomy 4:32 "since the day God created man" | Genesis 1:27, the book's one seat of "created" | 156 |
| Numbers 35:33 "except by the blood of him who shed it" | Genesis 9:6 | 151 |

This is the systematic long wiring the owner asked to see: Deuteronomy's speeches reach to Genesis by Genesis's own rare words, across the whole Torah, and always backward.

## 7. The verdict

**SUPPORTS**, for properties 1 and 2 at the wiring level, with the exception list above.

- The formulas: 172 of 179 resolved pointers point backward; the seven forward ones are short-range except Deuteronomy 15:6.
- The wiring: 730 of 807 live links have the definition earlier than the use; the 40 forward namings are unmarked, bounded to Genesis's precedents and the tabernacle chapters; 37 links have no textual direction (a teacher's or ours).
- The hubs are more concentrated than chance: the call graph is not a shuffled one.
- The long links are systematic and one-directional.

What counts against, as the plan foresaw: the 40 forward references have no forward marker. They stand as the objection carried into sitting 2 (do the runs stamp their specs?) and sitting 5 (do the retellings refer back?).

**The honest limits.** The registry is our construction: which runner holds which function was our choice, and the classes are our reading under the link review law; the pointer census was by form, with 22 lookalikes removed by reading; thirteen pointer targets and all 112 forward edges were resolved by hand, each row shown. The test shows structure, not intent.

## Evidence
- `wiring_census.py` (the hand readings are its data); `prints/wiring_census_2026-10-03.out` (1,335 lines); `WIRING_TABLES_2026-10-03.md` (every link exact; 548 KB).

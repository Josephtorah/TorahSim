# THE GRAMMAR CENSUS OVER EZEKIEL 40-48 (2026-10-17)

**The owner's word:** "run the grammar census over ezekiel 40-48." **The question** (from
DISCUSSION_do_other_books_give_laws_ezekiel_2026-10-17.md): the tradition sorts Ezekiel's rules into bins of its own; does the
text itself, by its verbs alone, read those chapters as law? **The tool:** sitting 9's census of the designed-to-be-compiled
study (reviews/designed_to_be_compiled_study/grammar_census.py, 2026-10-06), its measure copied verbatim into
`ezekiel_grammar_census.py` here and run over Ezekiel with the Torah recomputed beside it as the baseline. The print:
`prints/ezekiel_grammar_census_2026-10-17.out`. Read-only; nothing in the engine touched.

## 1. What was measured

Every word in the one text store carries a grammar tag. Sitting 9 counts three verb forms in every verse: the **story verb**
("and then he did" — the form that carries narration), the **command** ("you shall," "do not" — second person), and the
**rule** ("he shall," "it shall be" — third person). A chapter is **called STORY** when its story verbs outnumber its commands
and rules together, else **called LAW**. Two counts were added for this run and are ours, not sitting 9's: **"I will"** (a
first-person future, the voice of prophecy — "I will scatter you") and whether the verse carries a **conditional particle**
(אם / im / "if", or כי / ki / "when, for") — the hinge of case law.

**Our hand labels for Ezekiel, from the Hebrew:** chapters 1-39 PROPHECY (speech — "thus says the Lord GOD"), with the vision
chapters marked VISION (1, 8-11) and four MIXED (3, 24, 33, 37); chapters 40-42 VISION (the guide's tour of the house);
43 and 47 MIXED (the glory's return and the altar law; the river and the borders); 44, 45, 46 LAW; 48 LIST (the portions).
The Torah's labels are sitting 9's, unchanged. The hand labels sit beside the counts; the grammar's call is the test.

## 2. The example first

**A rule** — Ezekiel 44:22: וְאַלְמָנָה וּגְרוּשָׁה לֹא יִקְחוּ לָהֶם לְנָשִׁים (a widow or a divorcee they shall not take as
wives) כִּי אִם בְּתוּלֹת מִזֶּרַע בֵּית יִשְׂרָאֵל (but only virgins of the seed of the house of Israel) וְהָאַלְמָנָה אֲשֶׁר
תִּהְיֶה אַלְמָנָה מִכֹּהֵן יִקָּחוּ (and the widow who is a priest's widow they may take). Three rule verbs, no story verb.
The same shape as Leviticus 21:7.

**The tour** — Ezekiel 40:5: וְהִנֵּה חוֹמָה מִחוּץ לַבַּיִת סָבִיב סָבִיב (and behold, a wall outside the house all around)
וּבְיַד הָאִישׁ קְנֵה הַמִּדָּה (and in the man's hand a measuring reed) ... וַיָּמָד אֶת רֹחַב הַבִּנְיָן קָנֶה אֶחָד (and he measured
the breadth of the building, one reed). One story verb, "and he measured," the guide at work — and a verse that is mostly
description with no verb at all.

**The text naming itself** — Ezekiel 43:12: זֹאת תּוֹרַת הַבָּיִת (this is the law of the house) עַל רֹאשׁ הָהָר כָּל גְּבֻלוֹ
סָבִיב סָבִיב קֹדֶשׁ קָדָשִׁים (on the top of the mountain, its whole border all around, most holy) הִנֵּה זֹאת תּוֹרַת הַבָּיִת
(behold, this is the law of the house). The word is the Torah's own word for a law section — תּוֹרַת (the law of) as in
Leviticus 6:2's "this is the law of the burnt offering." Likewise 43:11 כָּל חֻקֹּתָיו (all its statutes) וְכָל תּוֹרֹתָו (and all its
laws), 43:18 אֵלֶּה חֻקּוֹת הַמִּזְבֵּחַ (these are the statutes of the altar), 44:5 לְכָל חֻקּוֹת בֵּית יְהוָה
וּלְכָל תּוֹרֹתָו (all the statutes of the house of the LORD and all its laws), 44:24 וְאֶת תּוֹרֹתַי וְאֶת חֻקֹּתַי (and my laws and my statutes)
יִשְׁמֹרוּ (they shall keep).

## 3. What the verbs say

**The nine chapters** (words; story verbs; commands; rules; "I will"; the call):

| chapter | our label | words | story | cmd | rule | I will | the grammar's call |
|---|---|---|---|---|---|---|---|
| 40 | VISION | 724 | 27 | 4 | 7 | 0 | STORY |
| 41 | VISION | 370 | 8 | 0 | 5 | 0 | STORY |
| 42 | VISION | 285 | 3 | 0 | 8 | 0 | LAW |
| 43 | MIXED | 415 | 8 | 13 | 17 | 3 | LAW |
| 44 | LAW | 501 | 8 | 7 | 54 | 1 | LAW |
| 45 | LAW | 396 | 0 | 12 | 24 | 0 | LAW |
| 46 | LAW | 381 | 5 | 3 | 42 | 0 | LAW |
| 47 | MIXED | 366 | 14 | 6 | 28 | 1 | LAW |
| 48 | LIST | 527 | 0 | 4 | 18 | 0 | LAW |

**The rules chapters read as law at the Torah's rate.** Chapters 44-46, per hundred words: story verbs 1.0, commands 1.7,
rules 9.4, "I will" 0.1. The Torah's sixty-one law chapters by the same code: story 0.6, commands 4.7, rules 9.2, "I will"
0.4. The rule rate is the same. The difference is in the second person: the Torah's law speaks to "you" more; Ezekiel's rules
speak of "the priests," "the prince," "they." Chapter 45 has no story verb at all.

**The tour reads as description, not law.** Chapters 40-41 are called STORY: "and he brought me," "and he measured." Chapter
42 is called LAW on three rule verses (42:13-14, the priests' chambers — "there the priests shall eat the most holy things")
among sixteen verses with no verb of either kind — the chapter grain's coarseness, sitting 9's own stated limit. The tour's
rate, story 2.8 and law verbs 1.7 per hundred words, is not the Torah's story rate (9.5) but near the build account of
Exodus 35-40 (5.1 and 2.0), with more verbless description: across 40-48, 93 of 260 verses carry neither a story verb nor a
law verb — measurements and names.

**The land reads as a list.** Chapters 47:13-48:35 are called LAW by their rule verbs ("it shall be to him ... one portion"),
the same limit sitting 9 met at Numbers 34's borders: a list's "shall be" is a rule by form.

**The mixed chapters split where the hand says.** Chapter 43: the glory's return (43:1-12) in story verbs, the altar's law
(43:13-27) in rules, the seam at 43:18 framed: וַיֹּאמֶר אֵלַי בֶּן אָדָם כֹּה אָמַר אֲדֹנָי יְהוִה אֵלֶּה חֻקּוֹת הַמִּזְבֵּחַ (and he
said to me: son of man, thus says the Lord GOD, these are the statutes of the altar). Chapter 47: the river (47:1-12) in
story verbs, the borders (47:13-23) in rules.

**Case law against bare law.** Of the 124 law verses in 40-48, 18 carry a conditional particle and 106 do not. (The particle
count is an upper bound: כי אם / ki im / "but only" in 44:22 is counted though it is no condition.) Ezekiel's law is in the
absolute form — the Decalogue's and Leviticus 19's — not Exodus 21's branching case form (twenty-six cases to one bare
command there). The seams: eleven verses carry a story verb beside a law verb; eight of them hold a speech verb as the frame.

**Against the book's own prophecy.** Chapters 1-39 are called LAW by the verbs alone in 33 of 39 chapters. That is sitting
9's limit, stated there: the grammar marks speech against narration, and prophecy is speech. What separates the prophecy
from the rules of 44-46 is the voice. "I will" runs 3.0 per hundred words in the prophecy chapters, 0.1 in 44-46, 0.4 in
the Torah's law chapters. The prophet threatens in the first person; the law speaks of third parties.

**The closest Torah blocks** (per hundred words: story / commands / rules / "I will"):

| block | words | story | cmd | rule | I will |
|---|---|---|---|---|---|
| Leviticus 1-7 (the offerings' law) | 2,456 | 0.4 | 1.2 | 13.3 | 0.0 |
| Exodus 25-31 (the sanctuary's spec) | 3,123 | 0.3 | 7.4 | 4.3 | 0.4 |
| Exodus 35-40 (the build) | 2,740 | 5.1 | 1.2 | 0.8 | 0.0 |
| Ezekiel 40-42 (the tour) | 1,379 | 2.8 | 0.3 | 1.5 | 0.0 |
| Ezekiel 43-46 (the rules) | 1,693 | 1.2 | 2.1 | 8.1 | 0.2 |
| Ezekiel 47-48 (the land) | 893 | 1.6 | 1.1 | 5.2 | 0.1 |
| Ezekiel 1-39 (the prophecy) | 14,765 | 3.0 | 3.6 | 4.7 | 2.7 |

Ezekiel's rules have Leviticus 1-7's shape — rule-heavy, few commands — at a lower density. The sanctuary spec of Exodus
25-31 is the other way, command-heavy: "you shall make." Ezekiel's house is not commanded to be built; it is measured, and
its service is ruled.

## 4. The tradition's law map

Maimonides' list of the commandments on the shelf (Data/sefaria_export/Sefer_HaMitzvot/en.json, 688 units) mentions Ezekiel
in two units, both as an explanation of a Torah commandment: 44:20's "they shall not let locks grow" explaining Leviticus
10:6's hair rule, and 44:31's torn flesh beside the Torah's priestly rules. No commandment is seated in Ezekiel. So the
text and the map point opposite ways, and both are right about their own thing: the text of 43-46 reads as law; the
tradition's count of binding commandments seats none of the 613 there.

## 5. What this means for the compile question

1. **The text marks Ezekiel 43:13-46:24 as law.** By the verbs it reads at the Torah's law rate; by its own words it calls
   itself "the law of the house" and "the statutes of the altar"; by voice it is not the book's prophecy. This is a
   property of the text, measured, not a classification by the tradition.
2. **The tradition's bins are what remain.** Received law written down later (44:9, 44:20-21), law for a house not yet built
   (45:18, 46:6 against Numbers 28:11), a rule read to agree (44:22) — the Talmud's handling, not the grammar's. The grammar
   cannot tell those bins apart; it sees one law block.
3. **The engine has no rule for a law block met in the run.** The run test types the later books as events against watchers
   switched on by the Torah. Ezekiel 43-46 is not an event; it is a spec in law grammar, inside a vision, after the Torah's
   end. Three things it could be in the machine, each a decision: a spec whose watchers the Torah's compile already holds
   (then a check, not an install); a spec with a gate that never opens in the run we have (then a parked law with its gate
   named); or a labeled hypothesis row until a teacher sorts it (the link law). For his word.
4. **Sitting 9's limit holds outside the Torah too.** The verbs alone would file the whole of Ezekiel's prophecy as law; the
   frame and the voice are needed, and this run adds the voice count as a usable mark: "I will" at 3.0 against 0.1.

**Honest limits.** The Ezekiel labels are ours by chapter, made today from the Hebrew; the chapter grain misfiles 42 and 48 as
sitting 9 warned it would; the "I will" and conditional counts are ours, not sitting 9's; the conditional count is an upper
bound; no English edition of Ezekiel is on the shelf, so the renderings here are ours.

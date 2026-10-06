# Sitting 3 — THE TYPES (2026-10-04)

**The owner's word:** "lets finish the theory's." **The property under test (the plan's third):** types are named consistently — the same noun means the same class in all five books. A program's type names do not drift: a word that names a class in one file names the same class everywhere. **The answer in one line:** the law's technical nouns are one class across the Torah (nine of thirty-two appear in all five books, thirteen in four, 2,098 tokens in all), and every place our token census found a lookalike and ruled it no link, 118 in all, sorts into three kinds, none of which is a type word used for a different class: thirty-two are a different word with the same consonants, which the lemma tells apart; seventy-eight are the same word in its common sense or another scope, where the text relies on context; eight are proper names. **Verdict:** SUPPORTS, with the dozen nouns that double as common words listed as the places the text leaves to the reader.

## 1. What was measured, and how

Three counts (`types_census.py`, read-only). First, thirty-two technical nouns of the law, the offering classes, the statuses and the institutions, each by its lemma in `Data/tanakh.sqlite`, counted by book; the lemma codes were verified against the database's own forms, since the burnt offering (עֹלָה, olah) and the verb "to go up" share consonants but not a lemma. Second, the registry's 118 FALSE edges: every place the token census, which matches consonants, found a type word's shape in a chapter and the reading ruled it no link. Each ruling was sorted by hand into three kinds, the sorting kept as the script's data and printed beside each edge: a different word with the same consonants; the same word in a common sense or another scope; a proper name. Third, the code's own classes: the offerings dispatcher's keys, and the type vocabulary's entries witnessed at verses in two or more books, read by the code as one class.

## 2. The type nouns across the five books

Of the thirty-two nouns, **nine stand in all five books**: the burnt offering (148 tokens), the sin offering (141), the appointed time (160), the sacrifice (72), the firstborn (69), the clean (69), unleavened bread (39), the preposition of the talion "under" (137) and the servant (180). **Thirteen stand in four books**: the peace offerings (54), the meal offering (113), the freewill offering, the vow, the heave offering (44), the tithe, holiness (221), the nazirite, the sabbath (47), the Passover, the holding, the inheritance (74), the king (101). Six stand in three, three in two, and one, the thanksgiving offering, in Leviticus alone. Every count by book is in the tables' section A.

The shape is a shared vocabulary: the offering classes defined in Leviticus are named in Genesis before them and in Numbers and Deuteronomy after them by the same words, and the book that defines a class is not the only book that uses it.

## 3. The lookalikes the census ruled on

| the ruling | edges |
|---|---|
| the same word in a common sense or another scope | 78 |
| a different word with the same consonants | 32 |
| a proper name | 8 |
| all FALSE edges | 118 |

**The different words, 32.** The verb "to go up" wearing the burnt offering's consonants (5 edges); "fathers" wearing the ghost-masters' (4); the verb "to sin" (3); "to dwell" and "to return" wearing the sabbath's (3); the verb "to pass" wearing the Hebrew slave's (2); "the commandments" wearing the unleavened bread's (2); "my firstborn" wearing the first fruits' (2); "strove" and "shot" wearing "multiply"'s (2); "to be dismayed" wearing "under"'s (2); "lame" wearing the Passover's; "guilt" wearing the guilt offering's; "a leaf"; "rest" wearing the meal offering's; "to appoint"; "a husband"; "to bite" wearing interest's. In every one of these the text itself never confused the two: they are different lemmas, and a parser that reads consonants alone is the only thing that could join them. These say nothing against the property.

**The same word, 78.** Here one lemma carries a technical sense and a common one, and the text does not mark which: "under" the preposition against the talion's "eye under eye" (21); a foreign king against the king's law (11); the land as Israel's inheritance against a man's estate (10); "sin" the deed against the sin offering (6); a man's firstborn against the firstling law (6); the installation's or the nazirite's unleavened loaves against the Passover's (3); the Hebrews as a people against the Hebrew slave (2); another people's holding against the jubilee's (2); the widow in the household list against the priest's marriage ban (2); the produce tithe against the animal tithe (2); and one each for the sabbath as a week against the seventh year, the ram's horn against the jubilee, the appointed time of a promise against the festival, "a gift" in Genesis against the meal offering, the first-ripe season against the first-fruits offering, the water of separation against the menstruant, and four verbs (to pour, to anoint, to eat, to circumcise) used of other objects. Every edge is in section B with the registry's words.

**The proper names, 8.** Shelomith, Shelumiel, Shillem and Shelomi wearing the peace offerings' consonants; Becher the first fruits'; Ahuzzath the holding's; Kadesh the cult prostitute's.

## 4. The code's classes

The offerings dispatcher sorts every offering onto a short list of keys: the burnt offering, the outer and the two inner sin offerings, the peace offerings, the communal peace offerings with the guilt offering, the firstling with the tithe and the Passover, the fat and its ban. The type vocabulary holds 1,286 event types; 1,130 are witnessed in one book, **156 at verses in two or more books (85 in two, 54 in three, 16 in four, one in five)**, each a single entry the code read as one class. For 131 of the 156 no link class was needed: the same name at each seat joined them. For 25 the reading classed the join, every one a reference, the text itself naming the connection. Section C lists them.

## 5. The finding

The property holds for the technical nouns. A burnt offering is a burnt offering in Genesis 8, Leviticus 1, Numbers 28 and Deuteronomy 12; a sin offering, a peace offering, a vow, a tithe, a sabbath, a Passover and a jubilee are each one class wherever they are written, and the code read them so, with 156 types joined across books by their names alone and 25 by a reference the text makes. The lookalikes that the census had to rule on are not failures of naming. Thirty-two are different words that happen to share letters, which is a fact about Hebrew writing and not about the law's vocabulary. Eight are names.

What the text does do, in seventy-eight places, is use a technical noun in its plain sense without a marker: sin the deed beside the sin offering, the king of Egypt beside the king's law, the land's inheritance beside the estate, a son's firstborn beside the firstling's. The same noun means the same class, but the class has a plain sense too, and the text leaves the reader to tell the law's scope from context. That is exactly the work the tradition does and the token census had to do; it is also exactly what a programming language does not allow, since a type name there means one thing. The property stands with that qualification said.

## 6. The verdict

**SUPPORTS**, with the qualification of section 5.

**What counts against the theory, as measured.** A dozen type nouns carry a plain sense the text does not mark: under, king, inheritance, sin, firstborn, unleavened bread, Hebrew, holding, widow, tithe, sabbath, the horn. In a program these would be two identifiers.

**The honest limits.** The thirty-two nouns are a hand list; a type word outside it was not counted. The 118 rulings are the lookalikes the census happened to test where a runner's token census ran, not a census of every homograph in the text. The sorting of the 118 is a hand reading, kept as data and printed edge by edge. The lemma codes are the database's; a lemma the database splits or merges differently from the tradition would move a count.

**What it opened.** A sitting could read, for each of the twelve double-sense nouns, every token in the Torah and sort it technical or plain, to give the property a token-level score instead of the census's sample. The sister study's sitting 2 of the compile-method study found the tradition's own name for this work: the keyword dictionary (M-09), the lexicon beneath the thirteen rules.

## Evidence
- `types_census.py` (the thirty-two nouns with their lemmas and the sorting rules are its data); `prints/types_census_2026-10-04.out` (the print every number here was read from); `TYPES_TABLES_2026-10-04.md` (A the thirty-two nouns by book; B all 118 rulings with their class and the registry's words; C the 156 type-vocabulary entries witnessed in two or more books).
- `Data/tanakh.sqlite`; `World/step9/dependency_dispositions.yaml` (the FALSE edges); `World/step9/event_vocabulary.yaml`; `World/step9/cold_run_offerings.py` (the dispatcher).

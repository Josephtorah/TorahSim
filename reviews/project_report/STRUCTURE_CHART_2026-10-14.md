# The structure chart — the text's variables and their values, the fixed phrases that act as program parts, the type nouns in their verses (2026-10-14)

**How to read this.** A *variable* is a question a law asks about a situation, with a fixed list of possible answers: "which animal?" — ox, bull, cow, lamb, goat. A *value* is one of those answers, and here each value is a Hebrew word with its dictionary number, its English, and how many times the text uses it in each book. A *type noun* is a technical word the law defines once and then uses by name everywhere, like עֹלָה ("burnt offering"). A *fixed phrase* is a run of words the text repeats in the same shape for the same job, like כַּאֲשֶׁר צִוָּה יְהוָה אֶת מֹשֶׁה ("as the LORD commanded Moses") closing a step that followed its instruction. Every count comes from the text store; every example verse is printed Hebrew first with each word glossed, then the shelf's English edition (JPS 1917). The grouping of words into variables and the reading of phrases as program parts are this script's hand data, labeled as such in `structure_census.py`.

## 1. The text's variables and their values

Each table is one variable. The *dictionary number* is the store's own tag for the word (Strong's numbering); the *dictionary gloss* is that entry's English. A word can sit in two variables when the text uses it both ways (the woman and the wife; the house and the household).

### animal — the kinds the law names

The law names the animal by its kind: which may be offered, which eaten, which is owed for what.

| value — Hebrew (transliteration, English) | dictionary no. | dictionary gloss | Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|---|---|---|
| שׁוֹר (shor, ox) | 7794 | a bullock (as a traveller) | 2 | 24 | 10 | 4 | 12 | 52 | 79 |
| פַּר (par, bull (young)) | 6499 | a bullock (apparently as breaking forth in wild strength, or perhaps as dividing the hoof) | 1 | 9 | 30 | 52 | 0 | 92 | 133 |
| פָּרָה (parah, cow / heifer) | 6510 | a heifer | 12 | 0 | 0 | 5 | 0 | 17 | 26 |
| עֵגֶל (egel, calf) | 5695 | a (male) calf (as frisking round), especially one nearly grown (i.e. a steer) | 0 | 6 | 3 | 0 | 2 | 11 | 35 |
| עֶגְלָה (eglah, heifer (young cow)) | 5697 a | a (female) calf, especially one nearly grown (i.e. a heifer) | 1 | 0 | 0 | 0 | 4 | 5 | 12 |
| בָּקָר (baqar, herd (cattle)) | 1241 | beef cattle or an animal of the ox family of either gender (as used for plowing); collectively, a herd | 17 | 9 | 12 | 50 | 10 | 98 | 183 |
| בְּהֵמָה (behemah, beast (domestic animal)) | 929 | properly, a dumb beast; especially any large quadruped or animal (often collective) | 21 | 18 | 31 | 15 | 18 | 103 | 190 |
| חַיָּה (chayah, living creature / wild beast) | 2416 c | alive; hence, raw (flesh); fresh (plant, water, year), strong; also (as noun, especially in the feminine singular and masculine plural) life (or living thing), whether literally or figuratively | 18 | 2 | 9 | 1 | 1 | 31 | 106 |
| צֹאן (tzon, flock (sheep and goats)) | 6629 | a collective name for a flock (of sheep or goats); also figuratively (of men) | 63 | 15 | 9 | 12 | 17 | 116 | 274 |
| שֶׂה (seh, one of the flock (sheep or goat)) | 7716 | a member of a flock, i.e. a sheep or goat | 4 | 13 | 5 | 1 | 5 | 28 | 47 |
| כֶּבֶשׂ (keves, lamb) | 3532 | a ram (just old enough to butt) | 0 | 6 | 13 | 68 | 0 | 87 | 107 |
| אַיִל (ayil, ram) | 352 | properly, strength; hence, anything strong; specifically a chief (politically); also a ram (from his strength); a pilaster (as a strong support); an oak or other strong tree | 5 | 23 | 22 | 66 | 1 | 117 | 184 |
| עֵז (ez, goat (she‑goat)) | 5795 | a she‑goat (as strong), but masculine in plural (which also is used elliptically for goat's hair) | 11 | 7 | 12 | 25 | 1 | 56 | 74 |
| שָׂעִיר (sair, he‑goat) | 8163 | shaggy; as noun, a he‑goat; by analogy, a faun | 3 | 0 | 21 | 27 | 0 | 51 | 59 |
| גְּדִי (gedi, kid) | 1425 | a Gadite (collectively) or descendants of Gad | 0 | 0 | 0 | 1 | 4 | 5 | 16 |
| תּוֹר (tor, turtledove) | 8449 | a ring‑dove, often (figuratively) as a term of endearment | 1 | 0 | 9 | 1 | 0 | 11 | 14 |
| יוֹנָה (yonah, pigeon / dove) | 3123 | a dove (apparently from the warmth of their mating) | 5 | 0 | 9 | 1 | 0 | 15 | 33 |
| עוֹף (of, bird / fowl) | 5775 | a bird (as covered with feathers, or rather as covering with wings), often collectively | 22 | 0 | 10 | 0 | 3 | 35 | 71 |
| חֲמוֹר (chamor, donkey) | 2543 | a male ass (from its dun red) | 17 | 12 | 0 | 6 | 6 | 41 | 96 |
| סוּס (sus, horse) | 5483 b | a horse (as leaping); also a swallow (from its rapid flight) | 2 | 6 | 0 | 0 | 4 | 12 | 137 |
| גָּמָל (gamal, camel) | 1581 | a camel | 25 | 1 | 1 | 0 | 1 | 28 | 54 |
| כֶּלֶב (kelev, dog) | 3612 | Caleb, the name of three Israelites | 0 | 0 | 0 | 9 | 1 | 10 | 35 |
| חֲזִיר (chazir, swine) | 2386 | a hog (perhaps as penned) | 0 | 0 | 1 | 0 | 1 | 2 | 7 |
| דָּג (dag, fish) | 1709 | a fish (often used collectively) | 1 | 0 | 0 | 1 | 0 | 2 | 19 |
| רֶמֶשׂ (remes, creeping thing) | 7431 | a reptile or any other rapidly moving animal | 10 | 0 | 0 | 0 | 0 | 10 | 17 |
| שֶׁרֶץ (sheretz, swarming thing) | 8318 | a swarm, i.e. active mass of minute animals | 2 | 0 | 12 | 0 | 1 | 15 | 15 |

### person — the roles the law addresses

Who the clause is about: the role, not the name.

| value — Hebrew (transliteration, English) | dictionary no. | dictionary gloss | Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|---|---|---|
| אִישׁ (ish, man) | 376 | a man as an individual or a male person; often used as an adjunct to a more definite term (and in such cases frequently not expressed in translation) | 159 | 96 | 94 | 131 | 90 | 570 | 2184 |
| אִשָּׁה (ishah, woman) | 802 | a woman | 152 | 38 | 35 | 41 | 41 | 307 | 781 |
| אָדָם (adam, human / person) | 120 | ruddy i.e. a human being (an individual or the species, mankind, etc.) | 47 | 14 | 15 | 24 | 7 | 107 | 552 |
| נֶפֶשׁ (nefesh, soul / person) | 5315 | properly, a breathing creature, i.e. animal of (abstractly) vitality; used very widely in a literal, accommodated or figurative sense (bodily or mental) | 43 | 17 | 60 | 50 | 35 | 205 | 754 |
| כֹּהֵן (kohen, priest) | 3548 | literally one officiating, a priest; also (by courtesy) an acting priest (although a layman) | 7 | 11 | 194 | 69 | 14 | 295 | 750 |
| לֵוִי (levi, Levite) | 3878 | Levi, a son of Jacob | 6 | 8 | 0 | 15 | 7 | 36 | 64 |
| גֵּר (ger, stranger / sojourner) | 1616 | properly, a guest; by implication, a foreigner | 2 | 12 | 21 | 11 | 22 | 68 | 92 |
| נָכְרִי (nokhri, foreigner) | 5237 | strange, in a variety of degrees and applications (foreign, non‑relative, adulterous, different, wonderful) | 1 | 3 | 0 | 0 | 5 | 9 | 45 |
| אֶזְרָח (ezrach, native) | 249 | a spontaneous growth, i.e. native (tree or persons) | 0 | 3 | 7 | 4 | 0 | 14 | 17 |
| עֶבֶד (eved, slave / servant) | 5650 | a servant | 88 | 43 | 9 | 11 | 29 | 180 | 800 |
| אָמָה (amah, maidservant) | 519 | a maidservant or female slave | 7 | 9 | 3 | 0 | 8 | 27 | 56 |
| שָׂכִיר (sakhir, hired worker) | 7916 | a man at wages  by the day or year | 0 | 2 | 6 | 0 | 2 | 10 | 17 |
| זָקֵן (zaqen, elder) | 2205 | old | 9 | 12 | 3 | 9 | 21 | 54 | 178 |
| מֶלֶךְ (melekh, king) | 4428 | a king | 41 | 14 | 0 | 20 | 26 | 101 | 2522 |
| נָבִיא (navi, prophet) | 5030 | a prophet or (generally) inspired man | 1 | 1 | 0 | 2 | 10 | 14 | 316 |
| נָשִׂיא (nasi, chief / prince) | 5387 a | properly, an exalted one, i.e. a king or sheik; also a rising mist | 4 | 4 | 1 | 62 | 0 | 71 | 130 |
| בְּכוֹר (bekhor, firstborn) | 1060 | firstborn; hence, chief | 15 | 20 | 1 | 25 | 8 | 69 | 118 |
| אַלְמָנָה (almanah, widow) | 490 | a widow; also a desolate place | 1 | 2 | 2 | 1 | 11 | 17 | 56 |
| יָתוֹם (yatom, orphan) | 3490 | a bereaved person | 0 | 2 | 0 | 0 | 11 | 13 | 42 |
| עָנִי (ani, poor) | 6041 | depressed, in mind or circumstances | 0 | 1 | 2 | 0 | 4 | 7 | 76 |
| רֵעַ (rea, fellow / neighbor) | 7453 | an associate (more or less close) | 7 | 20 | 4 | 0 | 21 | 52 | 187 |
| נָזִיר (nazir, nazirite) | 5139 | separate, i.e. consecrated (as prince, a Nazirite); hence (figuratively from the latter) an unpruned vine (like an unshorn Nazirite) | 1 | 0 | 2 | 6 | 1 | 10 | 16 |
| עֵד (ed, witness) | 5707 | concretely, a witness; abstractly, testimony; specifically, a recorder, i.e. prince | 4 | 3 | 1 | 3 | 14 | 25 | 70 |
| שֹׁפֵט (shofet, judge (one who judges)) | 8199 | to judge, i.e. pronounce sentence (for or against); by implication, to vindicate or punish; by extenssion, to govern; passively, to litigate (literally or figuratively) | 5 | 8 | 1 | 2 | 11 | 27 | 203 |
| רֹצֵחַ (rotzeach, murderer) | 7523 | properly, to dash in pieces, i.e. kill (a human being), especially to murder | 0 | 1 | 0 | 20 | 7 | 28 | 47 |
| גֹּאֵל (goel, redeemer / kinsman) | 1350 a | to be the next of kin (and as such to buy back a relative's property, marry his widow, etc.) | 1 | 2 | 22 | 8 | 2 | 35 | 103 |
| יָבָם (yavam, husband's brother (levir)) | 2992 | to marry a (deceased) brother's widow | 1 | 0 | 0 | 0 | 2 | 3 | 3 |
| בְּתוּלָה (betulah, virgin) | 1330 | a virgin (from her privacy); sometimes (by continuation) a bride; also (figuratively) a city or state | 1 | 2 | 2 | 0 | 4 | 9 | 50 |
| זֹנָה (zonah, harlot) | 2181 | to commit adultery (usually of the female, and less often of simple fornication, rarely of involuntary ravishment); figuratively, to commit idolatry (the Jewish people being regarded as the spouse of Jehovah) | 3 | 3 | 9 | 2 | 3 | 20 | 92 |

### kin — the family positions

The positions a law of inheritance, marriage or redemption reads.

| value — Hebrew (transliteration, English) | dictionary no. | dictionary gloss | Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|---|---|---|
| אָב (av, father) | 1 | father, in a literal and immediate, or figurative and remote application | 208 | 24 | 25 | 85 | 71 | 413 | 1213 |
| אֵם (em, mother) | 517 | a mother (as the bond of the family); in a wide sense (both literally and figuratively (like father)) | 26 | 7 | 15 | 2 | 13 | 63 | 220 |
| בֵּן (ben, son) | 1121 a | a son (as a builder of the family name), in the widest sense (of literal and figurative relationship, including grandson, subject, nation, quality or condition, etc., (like father or brother), etc.) | 365 | 233 | 160 | 611 | 127 | 1496 | 4929 |
| בַּת (bat, daughter) | 1323 | a daughter (used in the same wide sense as other terms of relationship, literally and figuratively) | 110 | 23 | 23 | 26 | 22 | 204 | 587 |
| אָח (ach, brother) | 251 | a brother (used in the widest sense of literal relationship and metaphorical affinity or resemblance (like father)) | 178 | 17 | 23 | 19 | 48 | 285 | 630 |
| אָחוֹת (achot, sister) | 269 | a sister (used very widely (like brother), literally and figuratively) | 24 | 9 | 10 | 3 | 1 | 47 | 114 |
| דּוֹד (dod, uncle (father's brother)) | 1730 | (figuratively) to love; by implication, a love‑token, lover, friend; specifically an uncle | 0 | 0 | 4 | 1 | 0 | 5 | 61 |
| אִשָּׁה (ishah, wife (woman)) | 802 | a woman | 152 | 38 | 35 | 41 | 41 | 307 | 781 |
| בַּעַל (baal, husband / master) | 1167 | a master; hence, a husband, or (figuratively) owner (often used with another noun in modifications of this latter sense) | 4 | 14 | 1 | 1 | 3 | 23 | 83 |
| זֶרַע (zera, seed / offspring) | 2233 | seed; figuratively, fruit, plant, sowing‑time, posterity | 59 | 6 | 24 | 9 | 14 | 112 | 229 |
| מִשְׁפָּחָה (mishpachah, family / clan) | 4940 | a family, i.e. circle of relatives; figuratively, a class (of persons), a species (of animals) or sort (of things); by extension a tribe or people | 12 | 7 | 6 | 159 | 1 | 185 | 303 |
| מַטֶּה (matteh, tribe (staff)) | 4294 | a branch (as extending); figuratively, a tribe; also a rod, whether for chastising (figuratively, correction), ruling (a sceptre), throwing (a lance), or walking (a staff; figuratively, a support of life, e.g. bread) | 2 | 27 | 2 | 111 | 0 | 142 | 252 |
| שֵׁבֶט (shevet, tribe (rod)) | 7626 | a scion, i.e. (literally) a stick (for punishing, writing, fighting, ruling, walking, etc.) or (figuratively) a clan | 3 | 4 | 1 | 6 | 18 | 32 | 190 |
| בַּיִת (bayit, house (household)) | 1004 b | a house (in the greatest variation of applications, especially family, etc.) | 109 | 59 | 53 | 58 | 45 | 324 | 2051 |
| דּוֹר (dor, generation) | 1755 | properly, a revolution of time, i.e. an age or generation; also a dwelling | 7 | 19 | 14 | 10 | 11 | 61 | 167 |
| שְׁאֵר (sheer, flesh‑relation (near kin)) | 7607 | flesh (as swelling out), as living or forfood; generally food of any kind; figuratively, kindred by blood | 0 | 1 | 6 | 1 | 0 | 8 | 16 |

### place — where an act happens or may not

The places the law routes to and fences off.

| value — Hebrew (transliteration, English) | dictionary no. | dictionary gloss | Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|---|---|---|
| מַחֲנֶה (machaneh, camp) | 4264 | an encampment (of travellers or troops); hence, an army, whether literal (of soldiers) or figurative (of dancers, angels, cattle, locusts, stars; or even the sacred courts) | 8 | 19 | 18 | 49 | 10 | 104 | 216 |
| אֹהֶל (ohel, tent) | 168 | a tent (as clearly conspicuous from a distance) | 23 | 62 | 44 | 76 | 9 | 214 | 345 |
| מִשְׁכָּן (mishkan, tabernacle (dwelling)) | 4908 | a residence (including a shepherd's hut, the lair of animals, figuratively, the grave; also the Temple); specifically, the Tabernacle (properly, its wooden walls) | 0 | 58 | 4 | 42 | 0 | 104 | 139 |
| מִקְדָּשׁ (miqdash, sanctuary) | 4720 | a consecrated thing or place, especially, a palace, sanctuary (whether of Jehovah or of idols) or asylum | 0 | 2 | 9 | 5 | 0 | 16 | 74 |
| מִזְבֵּחַ (mizbeach, altar) | 4196 | an altar | 13 | 59 | 87 | 29 | 10 | 198 | 401 |
| קֹדֶשׁ (qodesh, holy place / holiness) | 6944 | a sacred place or thing; rarely abstract, sanctity | 0 | 70 | 92 | 55 | 4 | 221 | 466 |
| חָצֵר (chatzer, court) | 2691 a | a yard (as inclosed by a fence); also a hamlet (as similarly surrounded with walls) | 0 | 29 | 2 | 6 | 0 | 37 | 144 |
| שַׁעַר (shaar, gate) | 8179 | an opening, i.e. door or gate | 9 | 12 | 0 | 1 | 34 | 56 | 374 |
| עִיר (ir, city) | 5892 b | a city (a place guarded by waking or a watch) in the widest sense (even of a mere encampment or post) | 49 | 3 | 14 | 49 | 58 | 173 | 1093 |
| שָׂדֶה (sadeh, field) | 7704 b | a field (as flat) | 48 | 22 | 25 | 8 | 13 | 116 | 320 |
| בַּיִת (bayit, house) | 1004 b | a house (in the greatest variation of applications, especially family, etc.) | 109 | 59 | 53 | 58 | 45 | 324 | 2051 |
| אֶרֶץ (eretz, land) | 776 | the earth (at large, or partitively a land) | 311 | 136 | 82 | 123 | 197 | 849 | 2504 |
| מִדְבָּר (midbar, wilderness) | 4057 b | a pasture (i.e. open field, whither cattle are driven); by implication, a desert; also speech (including its organs) | 7 | 27 | 4 | 48 | 19 | 105 | 270 |
| מָקוֹם (maqom, the place (chosen)) | 4725 | properly, a standing, i.e. a spot; but used widely of a locality (general or specific); also (figuratively) of a condition (of body or mind) | 47 | 10 | 24 | 19 | 33 | 133 | 401 |
| מִקְלָט (miqlat, refuge) | 4733 | an asylum (as a receptacle) | 0 | 0 | 0 | 11 | 0 | 11 | 20 |
| גְּבוּל (gevul, border / territory) | 1366 | properly, a cord (as twisted), i.e. (by implication) a boundary; by extension the territory inclosed | 3 | 7 | 0 | 29 | 14 | 53 | 241 |
| נַחֲלָה (nachalah, inheritance / estate) | 5159 | properly, something inherited, i.e. (abstractly) occupancy, or (concretely) an heirloom; generally an estate, patrimony or portion | 2 | 1 | 0 | 46 | 25 | 74 | 222 |
| אֲחֻזָּה (achuzzah, holding (of land)) | 272 | something seized, i.e. a possession (especially of land) | 9 | 0 | 20 | 9 | 1 | 39 | 66 |
| כֶּרֶם (kerem, vineyard) | 3754 | a garden or vineyard | 1 | 3 | 4 | 4 | 8 | 20 | 92 |
| גֹּרֶן (goren, threshing floor) | 1637 | a threshing‑floor (as made even); by analogy, any open area | 2 | 0 | 0 | 3 | 2 | 7 | 37 |

### time — the clock's units and marks

The units the text counts in and the marked days.

| value — Hebrew (transliteration, English) | dictionary no. | dictionary gloss | Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|---|---|---|
| יוֹם (yom, day) | 3117 | a day (as the warm hours), whether literal (from sunrise to sunset, or from one sunset to the next), or figurative (a space of time defined by an associated term), (often used adverb) | 152 | 115 | 113 | 121 | 167 | 668 | 2303 |
| לַיְלָה (laylah, night) | 3915 | properly, a twist (away of the light), i.e. night; figuratively, adversity | 25 | 18 | 2 | 9 | 9 | 63 | 233 |
| עֶרֶב (erev, evening) | 6153 | dusk | 13 | 13 | 33 | 13 | 5 | 77 | 134 |
| בֹּקֶר (boqer, morning) | 1242 | properly, dawn (as the break of day); generally, morning | 19 | 36 | 9 | 12 | 4 | 80 | 214 |
| חֹדֶשׁ (chodesh, month / new moon) | 2320 | the new moon; by implication, a month | 11 | 18 | 15 | 38 | 4 | 86 | 283 |
| שָׁנָה (shanah, year) | 8141 | a year (as a revolution of time) | 161 | 30 | 59 | 92 | 29 | 371 | 877 |
| שָׁבוּעַ (shavua, week) | 7646 | to sate, i.e. fill to satisfaction (literally or figuratively) | 0 | 2 | 1 | 0 | 7 | 10 | 97 |
| שַׁבָּת (shabbat, sabbath) | 7676 | intermission, i.e (specifically) the Sabbath | 0 | 15 | 25 | 4 | 3 | 47 | 111 |
| מוֹעֵד (moed, appointed time) | 4150 | properly, an appointment, i.e. a fixed time or season; specifically, a festival; conventionally ayear; by implication, an assembly (as convened for a definite purpose); technically the congregation; by extension, the place of meeting; also a signal (as appointed beforehand) | 4 | 38 | 49 | 65 | 4 | 160 | 223 |
| יוֹבֵל (yovel, jubilee) | 3104 | the blast of a horn (from its continuous sound); specifically, the signal of the silver trumpets; hence, the instrument itself and the festival thus introduced | 0 | 1 | 20 | 1 | 0 | 22 | 27 |
| שְׁבִיעִי (shevii, seventh) | 7637 | seventh | 4 | 17 | 20 | 13 | 3 | 57 | 98 |
| שְׁמִינִי (shemini, eighth) | 8066 | eight | 0 | 1 | 10 | 3 | 0 | 14 | 28 |
| רִאשׁוֹן (rishon, first) | 7223 | first, in place, time or rank (as adjective or noun) | 10 | 11 | 9 | 13 | 12 | 55 | 182 |
| דּוֹר (dor, generation) | 1755 | properly, a revolution of time, i.e. an age or generation; also a dwelling | 7 | 19 | 14 | 10 | 11 | 61 | 167 |
| עוֹלָם (olam, forever) | 5769 | properly, concealed, i.e. the vanishing point; generally, time out of mind (past or future), i.e. (practically) eternity; frequentatively, adverbial (especially with prepositional prefix) always | 13 | 17 | 21 | 10 | 12 | 73 | 438 |
| מָחָר (machar, the morrow) | 4279 | properly, deferred, i.e. the morrow; usually (adverbially) tomorrow; indefinitely, hereafter | 1 | 11 | 0 | 4 | 1 | 17 | 52 |

### offering — the types of the altar

The offering classes, each a procedure defined once.

| value — Hebrew (transliteration, English) | dictionary no. | dictionary gloss | Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|---|---|---|
| עֹלָה (olah, burnt offering) | 5930 a | a step or (collectively, stairs, as ascending); usually a holocaust (as going up in smoke) | 7 | 17 | 62 | 56 | 6 | 148 | 287 |
| חַטָּאת (chatat, sin offering) | 2403 b | an offence (sometimes habitual sinfulness), and its penalty, occasion, sacrifice, or expiation; also (concretely) an offender | 4 | 8 | 82 | 43 | 4 | 141 | 292 |
| אָשָׁם (asham, guilt offering) | 817 | guilt; by implication, a fault; also a sin‑offering | 1 | 0 | 27 | 5 | 0 | 33 | 46 |
| שְׁלָמִים (shelamim, peace offerings) | 8002 | properly, requital, i.e. a (voluntary) sacrifice in thanks | 0 | 4 | 30 | 19 | 1 | 54 | 87 |
| מִנְחָה (minchah, meal offering) | 4503 | a donation; euphemistically, tribute; specifically a sacrificial offering (usually bloodless and voluntary) | 12 | 3 | 36 | 62 | 0 | 113 | 211 |
| תּוֹדָה (todah, thanksgiving) | 8426 | properly, an extension of the hand, i.e. (by implication) avowal, or (usually) adoration; specifically, a choir of worshippers | 0 | 0 | 5 | 0 | 0 | 5 | 32 |
| נְדָבָה (nedavah, freewill offering) | 5071 | properly (abstractly) spontaneity, or (adjectively) spontaneous; also (concretely) a spontaneous or (by inference, in plural) abundant gift | 0 | 2 | 5 | 2 | 4 | 13 | 26 |
| נֶדֶר (neder, vow) | 5088 | a promise (to God); also (concretely) a thing promised | 2 | 0 | 6 | 20 | 6 | 34 | 60 |
| תְּרוּמָה (terumah, heave offering / contribution) | 8641 | a present (as offered up), especially in sacrifice or as tribute | 0 | 17 | 6 | 18 | 3 | 44 | 76 |
| מַעֲשֵׂר (maaser, tithe) | 4643 | a tenth; especially a tithe | 1 | 0 | 3 | 6 | 7 | 17 | 32 |
| בִּכּוּרִים (bikkurim, first fruits) | 1061 | the first‑fruits of the crop | 0 | 4 | 4 | 3 | 0 | 11 | 18 |
| קָרְבָּן (korban, offering (brought near)) | 7133 a | something brought near the altar, i.e. a sacrificial present | 0 | 0 | 40 | 38 | 0 | 78 | 80 |
| זֶבַח (zevach, sacrifice (slaughtered)) | 2077 | properly, a slaughter, i.e. the flesh of an animal; by implication, a sacrifice (the victim or the act) | 2 | 9 | 35 | 20 | 6 | 72 | 162 |
| אִשֶּׁה (isheh, fire offering) | 802 | a woman | 152 | 38 | 35 | 41 | 41 | 307 | 781 |
| נֶסֶךְ (nesekh, drink offering) | 5262 | a libation; also a cast idol | 1 | 3 | 3 | 34 | 0 | 41 | 64 |
| קְטֹרֶת (qetoret, incense) | 7004 | a fumigation | 0 | 19 | 5 | 21 | 0 | 45 | 60 |
| פֶּסַח (pesach, Passover (offering)) | 6453 | a pretermission, i.e. exemption; used only techically of the Jewish Passover (the festival or the victim) | 0 | 6 | 1 | 11 | 4 | 22 | 49 |
| תְּנוּפָה (tenufah, wave offering) | 8573 | a brandishing (in threat); by implication, tumult; specifically, the official undulation of sacrificial offerings | 0 | 6 | 14 | 8 | 0 | 28 | 30 |
| מַצָּה (matzah, unleavened bread) | 4682 | properly, sweetness; concretely, sweet (i.e. not soured or bittered with yeast); specifically, an unfermented cake or loaf, or (elliptically) the festival of Passover (because no leaven was then used) | 1 | 16 | 12 | 7 | 3 | 39 | 53 |
| חָמֵץ (chametz, leaven) | 2557 a | ferment, (figuratively) extortion | 0 | 5 | 4 | 0 | 1 | 10 | 11 |

### status — the states a thing or person can be in

The flags a law sets and tests.

| value — Hebrew (transliteration, English) | dictionary no. | dictionary gloss | Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|---|---|---|
| טָהוֹר (tahor, clean / pure) | 2889 | pure (in a physical, chemical, ceremonial or moral sense) | 6 | 28 | 21 | 8 | 6 | 69 | 93 |
| טָמֵא (tame, unclean / impure) | 2931 | foul in a religious sense | 0 | 0 | 47 | 11 | 8 | 66 | 88 |
| קָדוֹשׁ (qadosh, holy) | 6918 | sacred (ceremonially or morally); (as noun) God (by eminence), an angel, a saint, a sanctuary | 0 | 2 | 20 | 9 | 7 | 38 | 118 |
| קֹדֶשׁ (qodesh, holiness / a holy thing) | 6944 | a sacred place or thing; rarely abstract, sanctity | 0 | 70 | 92 | 55 | 4 | 221 | 466 |
| חֹל (chol, common / profane) | 2455 | properly, exposed; hence, profane | 0 | 0 | 1 | 0 | 0 | 1 | 7 |
| חֵרֶם (cherem, devoted (banned)) | 2764 a | physical (as shutting in) a net (either literally or figuratively); usually a doomed object; abstractly extermination | 0 | 0 | 4 | 1 | 3 | 8 | 29 |
| מוּם (mum, blemish) | 3971 b | to stain; a blemish (physically or morally) | 0 | 0 | 10 | 1 | 4 | 15 | 19 |
| תָּמִים (tamim, whole / without blemish) | 8549 | entire (literally, figuratively or morally); also (as noun) integrity, truth | 2 | 2 | 22 | 19 | 2 | 47 | 91 |
| אָשֵׁם (ashem, guilty) | 817 | guilt; by implication, a fault; also a sin‑offering | 1 | 0 | 27 | 5 | 0 | 33 | 46 |
| נָקִי (naqi, clear / innocent) | 5355 a | innocent | 2 | 2 | 0 | 1 | 6 | 11 | 41 |
| תּוֹעֵבָה (toevah, abomination) | 8441 | properly, something disgusting (morally), i.e. (as noun) an abhorrence; especially idolatry or (concretely) an idol | 2 | 2 | 6 | 0 | 17 | 27 | 117 |
| צָרַעַת (tzaraat, leprous mark) | 6883 | leprosy | 0 | 0 | 29 | 0 | 1 | 30 | 35 |
| נִדָּה (niddah, menstruant / separation) | 5079 | properly, rejection; by implication, impurity, especially personal (menstruation) or moral (idolatry, incest) | 0 | 0 | 13 | 6 | 0 | 19 | 29 |
| נְבֵלָה (nevelah, carcass) | 5038 | a flabby thing, i.e. a carcase or carrion (human or bestial, often collectively); figuratively, an idol | 0 | 0 | 19 | 0 | 4 | 23 | 48 |
| טְרֵפָה (terefah, torn (by beasts)) | 2966 | prey, i.e. flocks devoured by animals | 1 | 2 | 3 | 0 | 0 | 6 | 9 |
| עָרְלָה (orlah, circumcised (foreskin)) | 6190 | the prepuce | 6 | 1 | 2 | 0 | 1 | 10 | 16 |

### measure — the units (the text counts, the tradition sizes)

Every unit the text names; no verse gives any of them an absolute size.

| value — Hebrew (transliteration, English) | dictionary no. | dictionary gloss | Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|---|---|---|
| שֶׁקֶל (sheqel, shekel) | 8255 | probably a weight; used as a commercial standard | 2 | 14 | 14 | 33 | 0 | 63 | 88 |
| גֵּרָה (gerah, gerah) | 1625 | the cud (as scraping the throat) | 0 | 0 | 7 | 0 | 4 | 11 | 11 |
| כִּכָּר (kikkar, talent (round weight)) | 3603 | a circle, i.e. (by implication) a circumjacent tract or region, especially the Ghor or valley of the Jordan; also a (round) loaf; also a talent (or large [round] coin) | 7 | 9 | 0 | 0 | 1 | 17 | 68 |
| בֶּקַע (beqa, beka (half‑shekel)) | 1234 | to cleave; generally, to rend, break, rip or open | 2 | 2 | 0 | 1 | 0 | 5 | 51 |
| אֵיפָה (efah, ephah) | 374 | an ephah or measure for grain; hence, a measure in general | 0 | 1 | 3 | 2 | 3 | 9 | 40 |
| עֹמֶר (omer, omer) | 6016 a | properly, a heap, i.e. a sheaf; also an omer, as a dry measure | 0 | 0 | 4 | 0 | 1 | 5 | 8 |
| עִשָּׂרוֹן (issaron, tenth part) | 6241 | (fractional) a tenth part | 0 | 1 | 5 | 27 | 0 | 33 | 33 |
| הִין (hin, hin) | 1969 | a hin or liquid measure | 0 | 3 | 2 | 11 | 0 | 16 | 22 |
| לֹג (log, log) | 3849 | a log or measure forliquids | 0 | 0 | 5 | 0 | 0 | 5 | 5 |
| חֹמֶר (chomer, homer) | 2563 a | properly, a bubbling up, i.e. of water, a wave; of earth, mire or clay (cement); also a heap; hence, a chomer or dry measure | 1 | 1 | 0 | 0 | 0 | 2 | 16 |
| סְאָה (seah, seah) | 5429 | a seah, or certain measure (as determinative) forgrain | 1 | 0 | 0 | 0 | 0 | 1 | 9 |
| אַמָּה (ammah, cubit) | 520 a | properly, a mother (i.e. unit of measure, or the fore‑arm (below the elbow), i.e. a cubit; also a door‑base (as a bond of the entrance) | 5 | 59 | 0 | 6 | 3 | 73 | 247 |
| טֹפַח (tofach, handbreadth) | 2948 | {a spread of the hand, i.e. a palm‑breadth (not 'span' of the fingers); architecturally, a corbel (as a supporting palm)} | 0 | 2 | 0 | 0 | 0 | 2 | 5 |
| זֶרֶת (zeret, span) | 2239 | the spread of the fingers, i.e. a span | 0 | 4 | 0 | 0 | 0 | 4 | 7 |

### verdict — what the law hands back

The outcomes a clause ends in: the function's return values.

| value — Hebrew (transliteration, English) | dictionary no. | dictionary gloss | Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|---|---|---|
| יוּמָת (yumat, shall be put to death) | 4191 | to die (literally or figuratively); causatively, to kill | 78 | 59 | 41 | 79 | 46 | 303 | 836 |
| נִכְרַת (nikhrat, cut off) | 3772 | to cut (off, down or asunder); by implication, to destroy or consume; specifically, to covenant (i.e. make an alliance or bargain, originally by cutting flesh and passing between the pieces) | 8 | 14 | 20 | 10 | 17 | 69 | 289 |
| יְשַׁלֵּם (yeshallem, shall pay) | 7999 a | to be safe (in mind, body or estate); figuratively, to be (causatively, make) completed; by implication, to be friendly; by extension, to reciprocate (in various applications) | 1 | 18 | 4 | 0 | 4 | 27 | 103 |
| נִסְלַח (nislach, shall be forgiven) | 5545 | to forgive | 0 | 1 | 10 | 8 | 1 | 20 | 47 |
| נָשָׂא (nasa, bear (sin / iniquity)) | 5375 | to lift, in a great variety of applications, literal and figurative, absolute and relative | 46 | 33 | 22 | 47 | 20 | 168 | 651 |
| עָוֹן (avon, iniquity) | 5771 | perversity, i.e. (moral) evil | 4 | 6 | 18 | 12 | 2 | 42 | 232 |
| חֵטְא (chet, sin) | 2399 | a crime or its penalty | 1 | 0 | 4 | 4 | 8 | 17 | 34 |
| נִקָּה (niqqah, cleared / clear) | 5352 | to be (or make) clean (literally or figuratively); by implication (in an adverse sense) to be bare, i.e. extirpated | 2 | 4 | 0 | 5 | 1 | 12 | 44 |
| רָגַם (ragam, stone (to death)) | 7275 | to cast together (stones), i.e. to lapidate | 0 | 0 | 6 | 3 | 1 | 10 | 16 |
| סָקַל (saqal, stone (to death, second verb)) | 5619 | properly, to be weighty; but used only in the sense of lapidation or its contrary (as if a delapidation) | 0 | 8 | 0 | 0 | 4 | 12 | 22 |
| שָׂרַף (saraf, burn) | 8313 | to be (causatively, set) on fire | 2 | 4 | 21 | 5 | 6 | 38 | 117 |
| תָּלָה (talah, hang) | 8518 | to suspend (especially to gibbet) | 3 | 0 | 0 | 0 | 2 | 5 | 28 |
| גָּאַל (gaal, redeem (kinsman)) | 1350 a | to be the next of kin (and as such to buy back a relative's property, marry his widow, etc.) | 1 | 2 | 22 | 8 | 2 | 35 | 103 |
| פָּדָה (padah, ransom / redeem) | 6299 | to sever, i.e. ransom; gener. to release, preserve | 0 | 8 | 4 | 6 | 6 | 24 | 59 |
| כִּפֶּר (kipper, atone) | 3722 a | to cover (specifically with bitumen); figuratively, to expiate or condone, to placate or cancel | 1 | 9 | 49 | 16 | 3 | 78 | 102 |
| הֵשִׁיב (heshiv, restore / return) | 7725 | to turn back (hence, away) transitively or intransitively, literally or figuratively (not necessarily with the idea of return to the starting point); generally to retreat; often adverbial, again | 68 | 28 | 18 | 31 | 35 | 180 | 1056 |
| חֲמִישִׁית (chamishit, fifth part (surcharge)) | 2549 | fifth; also a fifth | 3 | 0 | 9 | 4 | 0 | 16 | 45 |
| שְׁנַיִם (shenayim, two / double (the restitution)) | 8147 | two; also (as ordinal) twofold | 63 | 113 | 41 | 87 | 25 | 329 | 768 |
| חִנָּם (chinnam, exempt / free) | 2600 | gratis, i.e. devoid of cost, reason or advantage | 1 | 2 | 0 | 1 | 0 | 4 | 32 |

## 2. The machine's variables and their values

These are the questions the compiled laws ask, as the tradition's cases taught them (World/step9/vocabulary.yaml). *Introduced by* names the Mishnah or Talmud row that first needed the question. The last variable, `query`, is the list of the questions themselves — one per kind of case the tests ask.

### act — 12 values (choice; introduced by Mishnah Shabbat 19:3)

| value | Hebrew (English) |
|---|---|
| bathing | מַרְחִיצִין (bathing (the child)) |
| circumcision | מִילָה (the circumcision itself) |
| kept_full_sabbath | שֶׁשָּׁבַת ("who rested" — kept a full day of rest) |
| studied_torah | שֶׁעוֹסֵק בַּתּוֹרָה ("who occupies himself with Torah") |
| studied_own_seven | בְּשֶׁבַע מִצְוֹת דִּידְהוּ ("in their own seven commandments" — the resolution's carve‑out) |
| search_by_lamp | בּוֹדְקִין… לְאוֹר הַנֵּר (search by lamplight) |
| broke_bone | הַשּׁוֹבֵר אֶת הָעֶצֶם (broke the bone) |
| left_over | הַמּוֹתִיר (left over) |
| ate_on_pesach | הָאוֹכֵל חָמֵץ בְּפֶסַח (ate leaven on Passover) |
| blinded_own_slave | סִמֵּא אֶת עֵין עַבְדּוֹ (blinded his own slave's eye) |
| accepted_responsibility | קִבֵּל עָלָיו אַחֲרָיוּת (the Jew accepted responsibility for the deposit) |
| designated_room | יִחֵד לוֹ בַּיִת (a room designated for the gentile's own use) |

### actor — 6 values (choice; introduced by Mishnah Shabbat 24:1)

| value | Hebrew (English) |
|---|---|
| gentile | נָכְרִי (a gentile) |
| minor | קָטָן (a minor) |
| miriam | מִרְיָם (Miriam) |
| moses | משֶׁה (Moses) |
| king | מֶלֶךְ (the king/leader of Horayot's talui row) |
| anointed_priest | כֹּהֵן מָשִׁיחַ (the anointed priest) |

### addition_status — 1 values (choice; introduced by Mishnah Shevuot 2:2)

| value | Hebrew (English) |
|---|---|
| unconsecrated | an addition made without the full constitution — no sanctity conferred |

### admitted_kind — 2 values (choice; introduced by Mishnah Shevuot 6:3)

| value | Hebrew (English) |
|---|---|
| different | טְעָנוֹ חִטִּין וְהוֹדָה לוֹ בִשְׂעֹרִים (admitted a different kind) |
| land | קַרְקָעוֹת (land) |

### aimed_at — 1 values (choice; introduced by Mishnah Bava Kamma 4:6)

| value | Hebrew (English) |
|---|---|
| beast_killed_man | נִתְכַּוֵּן לַהֲרֹג אֶת הַבְּהֵמָה וְהָרַג אֶת הָאָדָם (aimed at the beast, killed the man) |

### amenity — 5 values (choice; introduced by Mishnah Eruvin 2:5)

| value | Hebrew (English) |
|---|---|
| watch_hut | שׁוֹמֵירָה (a watch‑hut) |
| dwelling | בֵית דִּירָה (a dwelling) |
| near_town | סְמוּכָה לָעִיר (near the town) |
| pit | בוֹר (even just a pit, ditch, or cave (R. Yehudah)) |
| none | none of these (R. Akiva permits on the measure alone) |

### animal — 5 values (choice; introduced by Mishnah Chullin 7:1)

| value | Hebrew (English) |
|---|---|
| beast | בְּהֵמָה (domesticated animal (the row pairs it with חַיָּה, the wild animal)) |
| bird | עוֹף (fowl — excluded, 'for it has no spoon (of the thigh)') |
| fetus | שָׁלִיל (the fetus found in the slaughtered mother) |
| impure_species | טְמֵאָה (an impure species — the 7:6 dispute's subject) |
| rooster | תַּרְנְגוֹל (a rooster — the stoned one of Jerusalem) |

### animal_class — 2 values (choice; introduced by Mishnah Chullin 10:1)

| value | Hebrew (English) |
|---|---|
| sacrificial | מֻקְדָּשִׁין (consecrated animals) |
| convert_uncertain | גֵּר סָפֵק (the convert's cow, conversion date uncertain) |

### appearer — 1 values (choice; introduced by Mishnah Chagigah 1:1)

| value | Hebrew (English) |
|---|---|
| lame | הַחִגֵּר (the lame) |

### asked_forgiveness — 2 values (choice; introduced by Mishnah Bava Kamma 8:7)

| value | Hebrew (English) |
|---|---|
| yes | שֶׁיְּבַקֵּשׁ מִמֶּנּוּ (that he ask of him) |
| no | forgiveness never sought |

### bearer — 4 values (choice; introduced by Mishnah Bekhorot 1:2)

| value | Hebrew (English) |
|---|---|
| donkey | חֲמוֹר (a donkey) |
| high_priest | כֹּהֵן גָּדוֹל (the high priest — serves in eight vessels) |
| common_priest | הֶדְיוֹט (the common priest — serves in four) |
| cow | פָּרָה (a cow — the bearer in the species‑matching case) |

### bench — 1 values (choice; introduced by Mishnah Rosh Hashanah 2:9)

| value | Hebrew (English) |
|---|---|
| any_three | כָּל שְׁלשָׁה וּשְׁלשָׁה (every three that stood as a court) |

### birth — 2 values (choice; introduced by Mishnah Bekhorot 2:6)

| value | Hebrew (English) |
|---|---|
| two_males_together | שְׁנֵי זְכָרִים וְיָצְאוּ שְׁנֵי רָאשֵׁיהֶן כְּאֶחָד (two males, heads out together) |
| caesarean_and_next | יוֹצֵא דֹּפֶן וְהַבָּא אַחֲרָיו (the caesarean and the one after it) |

### births — 0 values (integer; introduced by Mishnah Yevamot 6:6 — וְלֹא יָלְדָה ('and she did not give birth'))

| value | Hebrew (English) |
|---|---|

### blood_license — 2 values (choice; introduced by Mishnah Sanhedrin 8:6)

| value | Hebrew (English) |
|---|---|
| standing | אֵין לוֹ דָמִים (no blood‑guilt for his killer) |
| lapsed | יֶשׁ לוֹ דָמִים (blood‑guilt stands) |

### blood_source — 2 values (choice; introduced by Mishnah Keritot 5:1)

| value | Hebrew (English) |
|---|---|
| lifeblood | דָּם שֶׁהַנְּשָׁמָה יוֹצְאָה בוֹ (blood with which the soul departs) |
| spleen_heart_eggs | דַּם הַטְּחוֹל דַּם הַלֵּב (the blood of spleen, heart, eggs...) |

### born — 2 values (choice; introduced by Mishnah Bekhorot 1:2)

| value | Hebrew (English) |
|---|---|
| horse_like | כְּמִין סוּס (horse‑like) |
| donkey_like | כְּמִין חֲמוֹר (young resembling another species) |

### born_after — 1 values (choice; introduced by Mishnah Bekhorot 8:1)

| value | Hebrew (English) |
|---|---|
| stillbirth | הַבָּא אַחַר הַנְּפָלִים (the one who comes after stillbirths) |

### branches — 0 values (integer; introduced by Mishnah Menachot 3:7)

| value | Hebrew (English) |
|---|---|

### broke — 1 values (choice; introduced by Mishnah Sanhedrin 8:6)

| value | Hebrew (English) |
|---|---|
| jar | שָׁבַר אֶת הֶחָבִית (he broke the jar) |

### brother_from — 1 values (choice; introduced by Mishnah Yevamot 2:5)

| value | Hebrew (English) |
|---|---|
| slave_woman | מִן הַשִּׁפְחָה (from the slave‑woman) |

### brought — 1 values (choice; introduced by Mishnah Bikkurim 1:3)

| value | Hebrew (English) |
|---|---|
| before_shavuot | קֹדֶם לָעֲצֶרֶת (before Shavuot) |

### candidate — 2 values (choice; introduced by Mishnah Sanhedrin 3:3)

| value | Hebrew (English) |
|---|---|
| dice_player | הַמְשַׂחֵק בְּקֻבְיָא (the dice player) |
| interest_lender | הַמַּלְוֶה בְרִבִּית (the interest lender) |

### case_type — 4 values (choice; introduced by Mishnah Sanhedrin 1:1)

| value | Hebrew (English) |
|---|---|
| monetary | דִּינֵי מָמוֹנוֹת (monetary cases) |
| capital | דִּינֵי נְפָשׁוֹת (capital cases) |
| fines | הָאוֹנֵס וְהַמְפַתֶּה (the fine cases) |
| tribe_or_high_priest | אֶת הַשֵּׁבֶט… כֹּהֵן גָּדוֹל (a tribe or the high priest — the 71 docket) |

### child_state — 2 values (choice; introduced by Mishnah Shabbat 19:3)

| value | Hebrew (English) |
|---|---|
| third_day_after_circumcision | בַּיּוֹם הַשְּׁלִישִׁי (on the third day after circumcision) |
| safek_or_androgynos | סָפֵק וְאַנְדְּרוֹגִינוֹס (a doubtful case or an androgynos) |

### children — 2 values (list; introduced by Mishnah Yevamot 6:6)

| value | Hebrew (English) |
|---|---|
| male | זָכָר (male) |
| female | נְקֵבָה (female) |

### circumciser — 1 values (choice; introduced by Babylonian Talmud Avodah Zarah 26b:12)

| value | Hebrew (English) |
|---|---|
| gentile | עוֹבֵד כּוֹכָבִים (a gentile (as the circumciser)) |

### claimant — 1 values (choice; introduced by Mishnah Shevuot 6:4)

| value | Hebrew (English) |
|---|---|
| minor | קָטָן (a minor) |

### commandment — 3 values (choice; introduced by Babylonian Talmud Sanhedrin 59b:1)

| value | Hebrew (English) |
|---|---|
| circumcision | מִילָה (circumcision) |
| procreation | פְּרִיָּה וּרְבִיָּה (procreation (be fruitful and multiply)) |
| sciatic_nerve | גִּיד הַנָּשֶׁה (the sinew of the thigh‑vein) |

### compartments — 1 values (choice; introduced by Mishnah Sanhedrin 11:3)

| value | Hebrew (English) |
|---|---|
| five | חֲמִשָּׁה טוֹטָפוֹת (five compartments) |

### contents — 1 values (choice; introduced by Mishnah Bava Kamma 6:5)

| value | Hebrew (English) |
|---|---|
| hidden_vessels | וְהָיוּ בּוֹ כֵלִים (vessels hidden in the stack) |

### count — 1 values (choice; introduced by Pirkei Avot 3:6)

| value | Hebrew (English) |
|---|---|
| one | אֶחָד (one) |

### counterparty — 2 values (choice; introduced by Mishnah Nedarim 3:11)

| value | Hebrew (English) |
|---|---|
| israelite | יִשְׂרָאֵל (an Israelite) |
| descendant_of_ishmael_or_esau | אֻמּוֹת הָעוֹלָם (the nations (the row's category for those outside the called line)) |

### court_state — 6 values (choice; introduced by Mishnah Horayot 1:4)

| value | Hebrew (English) |
|---|---|
| one_dissented | אֶחָד מֵהֶן אָמַר טוֹעִין אַתֶּם (a judge dissented) |
| mufla_absent | מֻפְלָא שֶׁל בֵּית דִּין לֹא הָיָה שָׁם (the chief absent) |
| member_disqualified | גֵּר מַמְזֵר נָתִין (an unfit member seated) |
| oath_or_tumah_ruling | שְׁמִיעַת קוֹל וּבִטּוּי וְטֻמְאָה (a graded‑tier ruling) |
| same_category_doubt | מִין אֶחָד (doubt within one category) |
| neither_could_alone | זֶה אֵינוֹ יָכוֹל וְזֶה אֵינוֹ יָכוֹל (neither could carry alone) |

### cubit_handbreadths — 0 values (integer; introduced by Mishnah Menachot 11:5)

| value | Hebrew (English) |
|---|---|

### damage_domain — 2 values (choice; introduced by Mishnah Bava Kamma 2:2)

| value | Hebrew (English) |
|---|---|
| public | רְשׁוּת הָרַבִּים (the public domain) |
| victims | רְשׁוּת הַנִּזָּק (the victim's domain) |

### day — 2 values (choice; introduced by Mishnah Yoma 8:7 (context; the Shabbat term explicit at Yoma 85a))

| value | Hebrew (English) |
|---|---|
| shabbat | שַׁבָּת (Shabbat) |
| eve_of_sabbath | עֶרֶב שַׁבָּת (the eve of Shabbat — the day capital trials cannot open) |

### defect — 2 values (choice; introduced by Babylonian Talmud Avodah Zarah 51a:15)

| value | Hebrew (English) |
|---|---|
| missing_limb | מְחֻסַּר אֵבֶר (missing a limb) |
| terefah | טְרֵפָה (mortally injured (cannot live/breed)) |

### depth — 2 values (choice; introduced by Mishnah Bava Kamma 5:5)

| value | Hebrew (English) |
|---|---|
| ten_handbreadths | עֲשָׂרָה טְפָחִים (ten handbreadths) |
| less_than_ten | פְּחוּתִין מֵעֲשָׂרָה טְפָחִים (less than ten handbreadths) |

### destination — 2 values (choice; introduced by Mishnah Menachot 8:4)

| value | Hebrew (English) |
|---|---|
| menorah | מְנוֹרָה (the lamp — the crushed first pressing only) |
| meal_offering | מְנָחוֹת (the meal‑offerings — the stricter grade not demanded) |

### dimension_asked — 2 values (choice; introduced by Mishnah Chullin 8:6)

| value | Hebrew (English) |
|---|---|
| meilah_piggul_notar_tamei | מְעִילָה פִּגּוּל נוֹתָר וְטָמֵא (sacrilege, rejection, leftover, impurity liability) |
| species_breadth | בְּהֵמָה חַיָּה וָעוֹף (which species the ban covers) |

### direction — 1 values (choice; introduced by Mishnah Sotah 1:9)

| value | Hebrew (English) |
|---|---|
| good | לְעִנְיַן הַטּוֹבָה (in the good direction) |

### dish — 1 values (choice; introduced by Mishnah Beitzah 2:7)

| value | Hebrew (English) |
|---|---|
| helmeted_kid | גְּדִי מְקֻלָּס (the helmeted kid) |

### duty — 1 values (choice; introduced by Mishnah Pesachim 10:5)

| value | Hebrew (English) |
|---|---|
| maror | מָרוֹר (the bitter herb) |

### eaten — 3 values (choice; introduced by Mishnah Bava Kamma 2:2)

| value | Hebrew (English) |
|---|---|
| suited_produce | פֵּרוֹת וִירָקוֹת (produce and greens — what suits the tooth) |
| outside_curtains | חוּץ לַקְּלָעִים (eaten outside the curtains — the court hangings as the line) |
| within_curtains | eaten within the boundary the hangings draw |

### element — 1 values (choice; introduced by Mishnah Yadayim 4:8)

| value | Hebrew (English) |
|---|---|
| ruler_with_name | הַמּוֹשֵׁל עִם הַשֵּׁם (the ruler with the Name) |

### era — 3 values (choice; introduced by Babylonian Talmud Sanhedrin 59b:13)

| value | Hebrew (English) |
|---|---|
| adam | אָדָם הָרִאשׁוֹן (the first man (before the flood grant)) |
| noach | בְּנֵי נֹחַ (the sons of Noach (after the Gen 9:3 grant)) |
| patriarchal | בֵּית דִּינוֹ שֶׁל שֵׁם (the era of the court of Shem) |

### error_scope — 2 values (choice; introduced by Mishnah Horayot 1:3)

| value | Hebrew (English) |
|---|---|
| whole_principle | לַעֲקֹר אֶת כָּל הַגּוּף (the court uprooted a whole principle) |
| partial | לְבַטֵּל מִקְצָת (the court nullified part and kept part) |

### event — 3 values (choice; introduced by Mishnah Yoma 8:7)

| value | Hebrew (English) |
|---|---|
| rockslide_burial | מַפֹּלֶת (a collapse/rockslide ('one upon whom a rockslide fell')) |
| one_cup_exited | יָצָא אַחַד מֵהֶן לַחוּץ (one of the two blood‑cups carried outside) |
| firstling_died | פִּדְיוֹן פֶּטֶר חֲמוֹר שֶׁמֵּת (the donkey‑firstling died before redemption reached the priest) |

### exchange — 3 values (choice; introduced by Mishnah Menachot 11:7)

| value | Hebrew (English) |
|---|---|
| simultaneous | טִפְחוֹ שֶׁל זֶה כְנֶגֶד טִפְחוֹ שֶׁל זֶה (this one's handbreadth beside that one's — withdrawing and placing together) |
| same_day_gap | אֵלּוּ נוֹטְלִין וְאֵלּוּ מַנִּיחִין (these withdraw and these place later the same day) |
| overnight_vacant | the table left bare overnight |

### extension_elements — 6 values (list; introduced by Mishnah Shevuot 2:2)

| value | Hebrew (English) |
|---|---|
| king | מֶלֶךְ (the king) |
| prophet | נָבִיא (the prophet) |
| urim_tummim | אוּרִים וְתֻמִּים (the Urim and Tummim) |
| sanhedrin_71 | סַנְהֶדְרִין שֶׁל שִׁבְעִים וְאֶחָד (a Sanhedrin of seventy‑one) |
| two_thanksgivings | שְׁתֵּי תוֹדוֹת (two thanksgiving offerings) |
| song | שִׁיר (song) |

### fell — 2 values (choice; introduced by Mishnah Bava Kamma 5:6)

| value | Hebrew (English) |
|---|---|
| ox_with_vessels | שׁוֹר וְכֵלָיו (an ox with its vessels) |
| son_or_slave | בֵּן אוֹ בַת עֶבֶד אוֹ אָמָה (a son or daughter, slave or maid) |

### food — 4 values (choice; introduced by Babylonian Talmud Sanhedrin 59b:13)

| value | Hebrew (English) |
|---|---|
| meat | בָּשָׂר (meat) |
| limb_from_living | אֵבֶר מִן הַחַי (a limb from a living animal) |
| blood_from_living | דָּם מִן הַחַי (blood from a living animal) |
| swarming_limb | שְׁרָצִים (swarming creatures (posed against the limb ban)) |

### food_state — 3 values (choice; introduced by Mishnah Zevachim 13:2)

| value | Hebrew (English) |
|---|---|
| pure_sacrificial | קֹדֶשׁ טָהוֹר (ritually pure sacrificial food) |
| impure_sacrificial | קֹדֶשׁ טָמֵא (ritually impure sacrificial food) |
| slaughtered_for_unclean | נִזְרַק בְּטֻמְאָה (the Pesach sacrificed in communal impurity) |

### forewarned — 1 values (choice; introduced by Babylonian Talmud Sanhedrin 57b:2)

| value | Hebrew (English) |
|---|---|
| no | שֶׁלֹּא בְּהַתְרָאָה (without forewarning) |

### forgot — 4 values (choice; introduced by Mishnah Shabbat 7:1)

| value | Hebrew (English) |
|---|---|
| principle | עִקַּר שַׁבָּת (forgot the very principle of the Sabbath) |
| days | knew the principle, forgot which day |
| labors | knew the day, forgot the labors |
| none_same_kind | מֵעֵין מְלָאכָה אַחַת (many labors of one kind, nothing forgotten) |

### found — 2 values (choice; introduced by Mishnah Yoma 8:7)

| value | Hebrew (English) |
|---|---|
| alive_mid_clearing | מְצָאוּהוּ חַי (they found him alive) |
| dead_mid_clearing | וְאִם מֵת (and if dead) |

### funds_source — 1 values (choice; introduced by Mishnah Shekalim 4:6)

| value | Hebrew (English) |
|---|---|
| consecrated_property | הַמַּקְדִּישׁ נְכָסָיו (one who consecrates his property) |

### grower — 1 values (choice; introduced by Mishnah Bikkurim 1:2)

| value | Hebrew (English) |
|---|---|
| sharecropper | הָאֲרִיסִין (the sharecroppers) |

### guarded — 1 values (choice; introduced by Mishnah Bava Kamma 4:9)

| value | Hebrew (English) |
|---|---|
| adequately | וְנָעַל בְּפָנָיו כָּרָאוּי (locked before it adequately) |

### held — 2 values (choice; introduced by Babylonian Talmud Sukkah 45b)

| value | Hebrew (English) |
|---|---|
| as_grown | דֶּרֶךְ גְּדִילָתָן (the way they grow — upright as they stood) |
| inverted | held against the way of growth |

### holders — 1 values (choice; introduced by Mishnah Bava Kamma 5:6)

| value | Hebrew (English) |
|---|---|
| two_partners | שְׁנֵי שֻׁתָּפִין (two partners) |

### injurer_paid — 2 values (choice; introduced by Mishnah Bava Kamma 8:7)

| value | Hebrew (English) |
|---|---|
| yes | אַף עַל פִּי שֶׁהוּא נוֹתֵן לוֹ (even though he gives him (the payment)) |
| no | payment not made |

### intent — 5 values (choice; introduced by Mishnah Pesachim 5:2)

| value | Hebrew (English) |
|---|---|
| not_for_its_name | שֶׁלֹּא לִשְׁמוֹ (not for its name) |
| out_of_time | חוּץ לִזְמַנּוֹ (to eat or burn beyond the designated time) |
| out_of_place | חוּץ לִמְקוֹמוֹ (to eat or burn outside the designated area) |
| leave_blood_tomorrow | לְהַנִּיחַ דָּמוֹ לְמָחָר (to leave the blood or fats for the next day) |
| wrong_manner | שֶׁאֵין דַּרְכּוֹ (to eat the uneatable or burn the unburnable) |

### item — 12 values (choice; introduced by Mishnah Kiddushin 2:9)

| value | Hebrew (English) |
|---|---|
| meat_in_milk | בָשָׂר בְּחָלָב (meat in milk) |
| donkey_firstling | פֶּטֶר חֲמוֹר (the firstling of a donkey) |
| stoned_ox | שׁוֹר הַנִּסְקָל (the stoned ox) |
| showbread | לֶחֶם הַפָּנִים (the showbread — bread of the face) |
| two_loaves | שְׁתֵּי הַלֶּחֶם (the two loaves of Shavuot) |
| bells | זוֹגִין (bells — the hem‑bell's own token in Sabbath adornment law) |
| breast_thigh | חָזֶה וָשׁוֹק (the breast and thigh — the waved dues) |
| fistful | הַקֹּמֶץ (the removed handful of the meal‑offering) |
| the_blood | הַדָּם (the offering's blood itself) |
| hide_bones_gravy | הָעוֹר וְהָרֹטֶב וְהָעֲצָמוֹת (hide, gravy, spices, tendons, bones, horns, hooves) |
| disqualified_item | פְּסוּלִין (a disqualified item that had ascended) |
| leaven | חָמֵץ (leavened bread) |

### judges — 1 values (choice; introduced by Babylonian Talmud Sanhedrin 57b:3)

| value | Hebrew (English) |
|---|---|
| 1 | דַּיָּן אֶחָד (one judge) |

### keeper — 3 values (choice; introduced by Mishnah Bava Metzia 7:8)

| value | Hebrew (English) |
|---|---|
| unpaid | שׁוֹמֵר חִנָּם (the unpaid keeper) |
| borrower | הַשּׁוֹאֵל (the borrower) |
| paid | נוֹשֵׂא שָׂכָר (the paid keeper) |

### killer — 1 values (choice; introduced by Babylonian Talmud Sanhedrin 57b:9)

| value | Hebrew (English) |
|---|---|
| woman | בַּת נֹחַ שֶׁהָרְגָה (a daughter of Noach who killed) |

### lamps — 0 values (integer; introduced by Mishnah Menachot 3:7)

| value | Hebrew (English) |
|---|---|

### law — 3 values (choice; introduced by Babylonian Talmud Sanhedrin 56a:24 (the seven-laws baraita))

| value | Hebrew (English) |
|---|---|
| bloodshed | שְׁפִיכוּת דָּמִים (bloodshed) |
| robbery | גָּזֵל (robbery) |
| mixed_kinds | כִּלְאַיִם (mixed kinds (crossbreeding)) |

### length_to_width — 3 values (choice; introduced by Mishnah Eruvin 2:5)

| value | Hebrew (English) |
|---|---|
| equal | a square enclosure |
| over_by_cubit | יָתֵר עַל רָחְבָּהּ אֲפִלּוּ אַמָּה אַחַת (length exceeds width even by one cubit (R. Eliezer forbids)) |
| double | אָרְכָּהּ פִּי שְׁנַיִם בְּרָחְבָּהּ (length double its width — the courtyard's own proportion (R. Yose permits)) |

### lifted — 1 values (choice; introduced by Mishnah Shabbat 1:1)

| value | Hebrew (English) |
|---|---|
| poor_man | הֶעָנִי (the poor man) |

### lineage — 3 values (choice; introduced by Babylonian Talmud Sanhedrin 59b:10)

| value | Hebrew (English) |
|---|---|
| sons_of_ishmael | בְּנֵי יִשְׁמָעֵאל (the sons of Ishmael) |
| sons_of_esau | בְּנֵי עֵשָׂו (the sons of Esau) |
| sons_of_keturah | בְּנֵי קְטוּרָה (the sons of Keturah) |

### load — 1 values (choice; introduced by Mishnah Bava Metzia 2:10)

| value | Hebrew (English) |
|---|---|
| overload | יָתֵר עַל מַשָּׂאוֹ (more than its load) |

### loaf_state — 4 values (choice; introduced by Mishnah Menachot 7:3)

| value | Hebrew (English) |
|---|---|
| outside_wall | חוּץ לַחוֹמָה (the loaves stood outside the wall at the slaughter) |
| pre_crust | עַד שֶׁלֹּא קָרְמוּ (slaughtered before the loaves crusted) |
| tereifah_found | נִמְצֵאת טְרֵפָה (the animal found mortally wounded) |
| blemish_found | נִמְצֵאת בַּעֲלַת מוּם (the animal found blemished) |

### made_for — 2 values (choice; introduced by Mishnah Challah 1:6)

| value | Hebrew (English) |
|---|---|
| market_sale | לִמְכֹּר בַּשּׁוּק (made to sell in the market) |
| oneself | לְעַצְמוֹ (made for oneself) |

### married_years — 0 values (integer; introduced by Mishnah Yevamot 6:6 — עֶשֶׂר שָׁנִים (eser shanim, 'ten years'))

| value | Hebrew (English) |
|---|---|

### material — 3 values (choice; introduced by Mishnah Shabbat 2:3)

| value | Hebrew (English) |
|---|---|
| tree_product | כָּל הַיּוֹצֵא מִן הָעֵץ (whatever comes from the tree) |
| flax | פִשְׁתָּן (flax — the one tree‑product that wicks and tents (the spread TENT of Exod 40:19)) |
| folded_unsinged_cloth | פְּתִילַת הַבֶּגֶד שֶׁקִּפְּלָהּ וְלֹא הִבְהֲבָהּ (a cloth wick folded but not singed — the R. Eliezer / R. Akiva dispute) |

### medium — 1 values (choice; introduced by Mishnah Pesachim 2:8)

| value | Hebrew (English) |
|---|---|
| fruit_juice | מֵי פֵרוֹת (fruit juices) |

### member — 1 values (choice; introduced by Pirkei Avot 5:6)

| value | Hebrew (English) |
|---|---|
| manna | הַמָּן (the manna) |

### miscarriage_at_year — 0 values (integer; introduced by Mishnah Yevamot 6:6 — הִפִּילָה ('she miscarried'), the restart clause)

| value | Hebrew (English) |
|---|---|

### mixture — 1 values (choice; introduced by Mishnah Zevachim 11:8)

| value | Hebrew (English) |
|---|---|
| imparts_taste | בְּנוֹתֵן טַעַם (the stringent component imparts taste) |

### moment — 11 values (choice; introduced by Mishnah Bava Kamma 4:8)

| value | Hebrew (English) |
|---|---|
| after_verdict | מִשֶּׁנִּגְמַר דִּינוֹ (after the verdict) |
| verdict_voided | עַד שֶׁלֹּא נִסְקַל (the process collapsed before stoning) |
| hour_of_anger | בִשְׁעַת כַּעֲסוֹ (the hour of his anger) |
| dead_before_him | שֶׁמֵּתוֹ מֻטָּל לְפָנָיו (while his dead lies before him) |
| before_midnight | קֹדֶם חֲצוֹת (before midnight) |
| after_midnight | לְאַחַר חֲצוֹת (after midnight) |
| past_scopus | עָבַר צוֹפִים (past Mount Scopus, out of sight of Jerusalem) |
| before_scopus | לֹא עָבַר (not yet past Scopus) |
| night_of_fifteenth | לֵיל חֲמִשָּׁה עָשָׂר (the first night of the Festival) |
| night_of_fourteenth | לֵיל אַרְבָּעָה עָשָׂר (the night before the removal day) |
| from_hour_six | מִשֵּׁשׁ שָׁעוֹת (from the sixth hour of the fourteenth onward) |

### month — 1 values (choice; introduced by Mishnah Pesachim 4:9)

| value | Hebrew (English) |
|---|---|
| nisan_in_nisan | נִיסָן בְּנִיסָן (Nisan in Nisan) |

### mother — 1 values (choice; introduced by Mishnah Kiddushin 3:12)

| value | Hebrew (English) |
|---|---|
| slave_woman | שִׁפְחָה (a slave‑woman) |

### mother_slaughtered — 2 values (choice; introduced by Mishnah Chullin 5:5)

| value | Hebrew (English) |
|---|---|
| night | הַלַּיְלָה (at night) |
| day | הַיּוֹם (in the daytime) |

### oath_scope — 7 values (choice; introduced by Mishnah Shevuot 4:10)

| value | Hebrew (English) |
|---|---|
| blanket_congregation | אָמַר בְּבֵית הַכְּנֶסֶת (the synagogue blanket adjuration) |
| oath_before_knowledge | קָדְמָה שְׁבוּעָה לָעֵדוּת (the oath preceded the knowledge) |
| demanded_by_messenger | שִׁלַּח בְּיַד עַבְדּוֹ (demanded through a messenger) |
| promised_gift_claim | שֶׁעָתִיד לִתֵּן לִי (a promised‑gift claim) |
| denial_in_court | כָּפְרוּ בְּבֵית דִּין (the denial before the court) |
| others_concern_no_harm | דָּבָר שֶׁל אֲחֵרִים (others' matters, his option) |
| contradicts_known_fact | נִשְׁבַּע לְשַׁנּוֹת אֶת הַיָּדוּעַ (contradicting the known) |

### occasion — 2 values (choice; introduced by Mishnah Pesachim 9:3)

| value | Hebrew (English) |
|---|---|
| second_pesach | פֶּסַח שֵׁנִי (the second Passover) |
| yom_kippur | יוֹם הַכִּפּוּרִים (the Day of Atonement) |

### occupation — 1 values (choice; introduced by Mishnah Ketubot 5:6)

| value | Hebrew (English) |
|---|---|
| sailors | הַסַּפָּנִים (the sailors) |

### offender — 2 values (choice; introduced by Mishnah Sanhedrin 7:4)

| value | Hebrew (English) |
|---|---|
| sorcerer | הַמְכַשֵּׁף (the sorcerer) |
| murderer | הַנֶּהֱרָגִים (those executed by sword) |

### offense — 3 values (choice; introduced by Mishnah Keritot 1:1)

| value | Hebrew (English) |
|---|---|
| compounding_oil | הַמְפַטֵּם אֶת הַשֶּׁמֶן (compounding the anointing oil) |
| compounding_incense | הַמְפַטֵּם אֶת הַקְּטֹרֶת (compounding the incense) |
| anointing_with_oil | הַסָּךְ בְּשֶׁמֶן הַמִּשְׁחָה (anointing with the sacred oil) |

### offerer — 1 values (choice; introduced by Babylonian Talmud Avodah Zarah 51a:15)

| value | Hebrew (English) |
|---|---|
| noahide | בְּנֵי נֹחַ (the sons of Noach (as offerers)) |

### offering — 14 values (choice; introduced by Mishnah Pesachim 7:4)

| value | Hebrew (English) |
|---|---|
| pesach | הַפֶּסַח (the Passover offering) |
| most_holy | קָדְשֵׁי קָדָשִׁים (most‑holy offerings) |
| other_sacred | קָדָשִׁים (sacred food other than the Passover) |
| shelamim | שְׁלָמִים (a peace‑offering) |
| chatat | חַטָּאת (a sin‑offering) |
| asham | אָשָׁם (a guilt‑offering) |
| gentile_offering | קָדְשֵׁי גוֹיִם (offerings consecrated by gentiles) |
| inner_chatat | חַטָּאוֹת הַפְּנִימִיּוֹת (the inner burnt sin‑offerings) |
| lesser_sanctity | קָדָשִׁים קַלִּים (offerings of lesser sanctity) |
| todah | תּוֹדָה (the thanksgiving offering) |
| bird_chatat | חַטַּאת הָעוֹף (the bird sin‑offering) |
| bird_olah | עוֹלַת הָעוֹף (the bird burnt‑offering) |
| israelite_minchah | מִנְחַת יִשְׂרָאֵל (an Israelite's meal‑offering) |
| priest_minchah | מִנְחַת כֹּהֲנִים (a priest's meal‑offering) |

### offering_class — 2 values (choice; introduced by Mishnah Zevachim 14:10)

| value | Hebrew (English) |
|---|---|
| communal | קָרְבְּנוֹת צִבּוּר (communal offerings) |
| individual | קָרְבְּנוֹת יָחִיד (an individual's offerings) |

### offering_defect — 2 values (choice; introduced by Mishnah Zevachim 8:12)

| value | Hebrew (English) |
|---|---|
| impurity | טָמֵא (the offering became impure — within the plate’s jurisdiction) |
| exited | יוֹצֵא (the offering left its bounds — outside the plate’s jurisdiction) |

### offering_state — 2 values (choice; introduced by Mishnah Zevachim 12:2)

| value | Hebrew (English) |
|---|---|
| disqualified_before_sprinkling | לֹא זָכָה הַמִּזְבֵּחַ בִּבְשָׂרָהּ (disqualified before the altar acquired its flesh) |
| not_for_its_sake | שֶׁלֹּא לִשְׁמָהּ (slaughtered not for its own sake) |

### offspring_slaughtered — 2 values (choice; introduced by Mishnah Chullin 5:5)

| value | Hebrew (English) |
|---|---|
| following_day | הַיּוֹם הוֹלֵךְ אַחַר הַלַּיְלָה (the following daytime ('the day goes after the night')) |
| following_night | הַלַּיְלָה (the following night (a new day begun)) |

### olive — 0 values (integer; introduced by Mishnah Menachot 8:4)

| value | Hebrew (English) |
|---|---|

### order_from — 1 values (choice; introduced by Mishnah Bava Metzia 2:10)

| value | Hebrew (English) |
|---|---|
| father_contrary | אָמַר לוֹ אָבִיו (his father ordered against the duty) |

### owner — 2 values (choice; introduced by Mishnah Pesachim 2:2)

| value | Hebrew (English) |
|---|---|
| gentile | שֶׁל נָכְרִי (a gentile's) |
| israelite | שֶׁל יִשְׂרָאֵל (an Israelite's) |

### owner_helps — 1 values (choice; introduced by Mishnah Bava Metzia 2:10)

| value | Hebrew (English) |
|---|---|
| no | הוֹאִיל וְעָלֶיךָ מִצְוָה (the owner sat aside) |

### pair — 8 values (choice; introduced by Mishnah Chullin 8:4)

| value | Hebrew (English) |
|---|---|
| pure_in_pure | בְּשַׂר טְהוֹרָה בַּחֲלֵב טְהוֹרָה (pure meat in pure milk) |
| pure_in_impure | בַּחֲלֵב בְּהֵמָה טְמֵאָה (pure meat in impure milk (and the reverse)) |
| fowl_in_milk | עוֹף (fowl in milk) |
| redeem_vs_break_neck | פְּדִיָּה… עֲרִיפָה (redemption vs neck‑breaking) |
| designate_vs_redeem | יְעִידָה… פְּדִיָּה (designation vs redemption) |
| father_vs_mother | הָאָב קוֹדֵם לָאֵם (father vs mother) |
| redeem_vs_break | redemption vs neck‑breaking |
| yibbum_vs_chalitzah | levirate marriage vs release — the flipped order |

### part — 2 values (choice; introduced by Mishnah Chullin 7:1)

| value | Hebrew (English) |
|---|---|
| sinew_fat | וְחֶלְבּוֹ (the sinew's own fat ('and its fat is permitted')) |
| innards | בְּנֵי מֵעָיו (its innards) |

### partner — 5 values (choice; introduced by Babylonian Talmud Sanhedrin 58a:8)

| value | Hebrew (English) |
|---|---|
| male | זָכָר (a male) |
| neighbors_wife | אֵשֶׁת חֲבֵרוֹ (the neighbor's wife) |
| animal | בְּהֵמָה וְחַיָּה (beast and wild animal) |
| fathers_side | אָבִיו ("his father" — the disputed referent (father's sister vs father's wife)) |
| maternal_sister | בַּת אֵם (the mother's daughter (maternal sister)) |

### passage — 3 values (choice; introduced by Mishnah Megillah 4:10)

| value | Hebrew (English) |
|---|---|
| calf_first_account | the first calf account — read and translated |
| calf_second_account | Aaron's own account 32:21-24 — read, not translated |
| david_amnon | the David and Amnon episodes — neither |

### payer — 8 values (choice; introduced by Mishnah Shekalim 1:3)

| value | Hebrew (English) |
|---|---|
| israelite | יִשְׂרְאֵלִים (an Israelite — pledged) |
| levite | לְוִיִּם (a Levite — pledged) |
| convert | גֵּרִים (a convert — pledged) |
| freed_slave | עֲבָדִים מְשֻׁחְרָרִים (a freed slave — pledged) |
| woman | נָשִׁים (a woman — not pledged) |
| slave | עֲבָדִים (a slave — not pledged) |
| minor | קְטַנִּים (a minor — not pledged; began‑by‑father never stops) |
| priest | כֹּהֲנִים (a priest — not pledged, for the ways of peace) |

### payment — 3 values (choice; introduced by Mishnah Shekalim 1:6)

| value | Hebrew (English) |
|---|---|
| joint_two | two paying one coin jointly |
| on_behalf_of_exempt | paying for a priest, woman, slave, or minor |
| sela_taking_shekel | a sela given, a shekel taken back |

### person — 4 values (choice; introduced by Mishnah Yevamot 6:6)

| value | Hebrew (English) |
|---|---|
| man | אָדָם (a person/man — the Mishnah's subject of the duty ('a man may not neglect...')) |
| woman | אִשָּׁה (woman) |
| priest | כֹּהֵן (a priest) |
| priest_daughter | בַּת כֹּהֵן (a priest's daughter) |

### petitioner — 4 values (choice; introduced by Mishnah Yoma 7:5)

| value | Hebrew (English) |
|---|---|
| king | מֶלֶךְ (the king) |
| court | בֵית דִּין (the court) |
| community_need | מִי שֶׁהַצִּבּוּר צָרִיךְ בּוֹ (one whom the community needs) |
| private_person | a private petitioner — the oracle does not answer |

### placed — 1 values (choice; introduced by Mishnah Shabbat 1:1)

| value | Hebrew (English) |
|---|---|
| poor_man | הֶעָנִי (the poor man) |

### placement — 1 values (choice; introduced by Mishnah Megillah 4:8)

| value | Hebrew (English) |
|---|---|
| forehead_or_palm | עַל מִצְחוֹ אוֹ עַל פַּס יָדוֹ (on his forehead or his palm) |

### plea — 1 values (choice; introduced by Mishnah Bava Kamma 9:8)

| value | Hebrew (English) |
|---|---|
| stolen | נִגְנָב (it was stolen) |

### pressing — 0 values (integer; introduced by Mishnah Menachot 8:4)

| value | Hebrew (English) |
|---|---|

### priest_state — 1 values (choice; introduced by Mishnah Zevachim 12:1)

| value | Hebrew (English) |
|---|---|
| tvul_yom | טְבוּל יוֹם (immersed that day, awaiting nightfall) |

### proof — 3 values (choice; introduced by Mishnah Bava Kamma 9:8)

| value | Hebrew (English) |
|---|---|
| self_admission | הוֹדָה מֵעַצְמוֹ (he admitted on his own) |
| witnesses_after_oath | וְהָעֵדִים מְעִידִין (witnesses testify after the oath) |
| self_admission_after_oath | הוֹדָה מֵעַצְמוֹ (own admission after the oath) |

### provoked — 1 values (choice; introduced by Mishnah Bava Kamma 4:4)

| value | Hebrew (English) |
|---|---|
| by_men | וְלֹא שֶׁיַּגִּיחוּהוּ (not that they make it gore) |

### relation — 1 values (choice; introduced by Mishnah Rosh Hashanah 1:7)

| value | Hebrew (English) |
|---|---|
| father_and_son | אָב וּבְנוֹ (father and son) |

### repeated_at_sinai — 2 values (choice; introduced by Babylonian Talmud Sanhedrin 59a:11)

| value | Hebrew (English) |
|---|---|
| yes | וְנִשְׁנֵית בְּסִינַי (and repeated at Sinai) |
| no | וְלֹא נִשְׁנֵית בְּסִינַי (and not repeated at Sinai) |

### ruling_scope — 4 values (choice; introduced by Mishnah Horayot 2:2)

| value | Hebrew (English) |
|---|---|
| self_ruled_self_acted | הוֹרָה בִּפְנֵי עַצְמוֹ (ruled and acted alone) |
| deed_without_ruling | הֶעְלֵם דָּבָר עִם שִׁגְגַת הַמַּעֲשֶׂה (a deed‑slip without a ruling) |
| removed_after_sin | עָבַר מִמְּשִׁיחוּתוֹ (removed from office after the sin) |
| sinned_before_appointment | עַד שֶׁלֹּא נִתְמַנּוּ (sinned before appointment) |

### said — 1 values (choice; introduced by Babylonian Talmud Sanhedrin 72b:17)

| value | Hebrew (English) |
|---|---|
| on_that_condition | עַל מְנָת כֵּן אֲנִי עוֹשֶׂה ("on that condition I act" — full acceptance of the warning) |

### said_to_noahides — 1 values (choice; introduced by Babylonian Talmud Sanhedrin 59a:11)

| value | Hebrew (English) |
|---|---|
| yes | שֶׁנֶּאֶמְרָה לִבְנֵי נֹחַ (said to the sons of Noach) |

### sale — 1 values (choice; introduced by Mishnah Bava Kamma 7:5)

| value | Hebrew (English) |
|---|---|
| minus_one_hundredth | חוּץ מֵאֶחָד מִמֵּאָה שֶׁבּוֹ (short one hundredth of it) |

### scope — 1 values (choice; introduced by Mishnah Horayot 1:3)

| value | Hebrew (English) |
|---|---|
| carrying_only | הַמּוֹצִיא מֵרְשׁוּת לִרְשׁוּת (carrying between domains only) |

### seen_by — 1 values (choice; introduced by Mishnah Rosh Hashanah 3:1)

| value | Hebrew (English) |
|---|---|
| court_itself | רָאוּהוּ בֵית דִּין (the court itself saw it) |

### sequence — 2 values (choice; introduced by Mishnah Bava Metzia 8:1)

| value | Hebrew (English) |
|---|---|
| owner_first | שָׁאַל הַבְּעָלִים וְאַחַר כָּךְ (the owner engaged first) |
| cow_first | שָׁאַל אֶת הַפָּרָה וְאַחַר כָּךְ (the cow borrowed first) |

### service — 4 values (choice; introduced by Mishnah Sanhedrin 7:6)

| value | Hebrew (English) |
|---|---|
| temple_style | אֶחָד הַזּוֹבֵחַ (slaughter and its Temple‑style kin) |
| embrace_kiss | הַמְגַפֵּף וְהַמְנַשֵּׁק (embracing and kissing) |
| slaughter_sprinkle_fats | שְׁחִיטָתוֹ וּזְרִיקַת דָּמוֹ (its slaughter, blood‑sprinkling, intestine‑cleaning, fat‑burning) |
| roasting_washing | צְלִיָּתוֹ וַהֲדָחַת קְרָבָיו (its roasting and the washing of its intestines) |

### shape — 1 values (choice; introduced by Mishnah Megillah 4:8)

| value | Hebrew (English) |
|---|---|
| round | עֲגֻלָּה (round) |

### situation — 1 values (choice; introduced by Mishnah Eruvin 4:5)

| value | Hebrew (English) |
|---|---|
| asleep_at_nightfall | מִי שֶׁיָּשֵׁן בַּדֶּרֶךְ וְלֹא יָדַע שֶׁחֲשֵׁכָה (asleep on the road, unaware of nightfall) |

### slaughter_time — 1 values (choice; introduced by Mishnah Pesachim 5:3)

| value | Hebrew (English) |
|---|---|
| before_midday | קֹדֶם חֲצוֹת (before midday) |

### slaughtered_for — 2 values (choice; introduced by Mishnah Pesachim 5:3)

| value | Hebrew (English) |
|---|---|
| non_eaters_only | שֶׁלֹּא לְאוֹכְלָיו (not for its eaters) |
| eaters_and_non | לְאוֹכְלָיו וְשֶׁלֹּא לְאוֹכְלָיו (for eaters and non‑eaters) |

### speech — 2 values (choice; introduced by Mishnah Bava Metzia 4:10)

| value | Hebrew (English) |
|---|---|
| remind_deeds | זְכֹר מַעֲשֶׂיךָ הָרִאשׁוֹנִים (remember your former deeds) |
| remind_fathers_deeds | זְכֹר מַעֲשֵׂה אֲבוֹתֶיךָ (remember your fathers'' deeds) |

### stage — 3 values (choice; introduced by Mishnah Bava Metzia 3:12)

| value | Hebrew (English) |
|---|---|
| intent_only | הַחוֹשֵׁב לִשְׁלֹחַ יָד (intended misuse, no act yet) |
| trial_open | מַשָּׂא וּמַתָּן (the trial's deliberation stage) |
| verdict | גְּמַר דִּין (the verdict stage) |

### state — 4 values (choice; introduced by Mishnah Makkot 3:3)

| value | Hebrew (English) |
|---|---|
| pure | בַּפֶּסַח הַטָּהוֹר (in the pure Passover) |
| tam | תָּם (innocent — the un‑forewarned ox) |
| muad | מוּעָד (forewarned) |
| onen | אוֹנֵן (the pre‑burial mourner) |

### statute — 1 values (choice; introduced by Mishnah Pesachim 9:5)

| value | Hebrew (English) |
|---|---|
| pesach | פֶּסַח (the Passover statute) |

### subject — 4 values (choice; introduced by Mishnah Eduyot 2:10)

| value | Hebrew (English) |
|---|---|
| generation_of_the_flood | דּוֹר הַמַּבּוּל (the generation of the flood) |
| the_wicked_in_gehinom | רְשָׁעִים בְּגֵיהִנֹּם (the wicked in Gehinnom) |
| generation_of_the_dispersion | דּוֹר הַפַּלָּגָה (the generation of the dispersion (Babel)) |
| men_of_sodom | אַנְשֵׁי סְדוֹם (the men of Sodom) |

### subject_gender — 1 values (choice; introduced by Babylonian Talmud Sanhedrin 57b:10)

| value | Hebrew (English) |
|---|---|
| woman | בַּת נֹחַ שֶׁזִּנְּתָה (a daughter of Noach who was unfaithful) |

### target — 3 values (choice; introduced by Babylonian Talmud Sanhedrin 72b:15)

| value | Hebrew (English) |
|---|---|
| pursuer_to_kill | רוֹדֵף (a pursuer chasing his fellow to kill him) |
| penitent | בַעַל תְּשׁוּבָה (a penitent) |
| converts_son | בֶן גֵּרִים (a convert's son) |

### temple — 3 values (choice; introduced by Mishnah Shekalim 8:8)

| value | Hebrew (English) |
|---|---|
| absent | שֶׁלֹּא בִּפְנֵי הַבַּיִת (the Temple not standing) |
| tabernacle | מִשְׁכָּן (the tabernacle — the wilderness sanctuary) |
| second_temple | מִקְדָּשׁ שֵׁנִי (the Second Temple) |

### testified — 2 values (choice; introduced by Mishnah Makkot 1:2)

| value | Hebrew (English) |
|---|---|
| money_debt | שֶׁחַיָּב לַחֲבֵרוֹ מָאתַיִם זוּז (that he owes two hundred zuz) |
| lashes | שֶׁהוּא חַיָּב מַלְקוּת (that he is liable to lashes) |

### thief_from — 1 values (choice; introduced by Mishnah Bava Kamma 7:1)

| value | Hebrew (English) |
|---|---|
| thief | הַגּוֹנֵב אַחַר הַגַּנָּב (one who steals from the thief) |

### thigh — 2 values (choice; introduced by Mishnah Chullin 7:1)

| value | Hebrew (English) |
|---|---|
| right | יָרֵךְ שֶׁל יָמִין (the right thigh) |
| left | יָרֵךְ שֶׁל שְׂמֹאל (the left thigh) |

### times — 1 values (choice; introduced by Mishnah Bava Metzia 2:10)

| value | Hebrew (English) |
|---|---|
| repeated | אֲפִלּוּ אַרְבָּעָה וַחֲמִשָּׁה פְעָמִים (even four and five times) |

### token — 2 values (choice; introduced by Babylonian Talmud Sanhedrin 56b:4-7 (the word-by-word derivation))

| value | Hebrew (English) |
|---|---|
| vayetzav | וַיְצַו ("and He commanded" — the disputed token (courts vs idolatry)) |
| every_tree | מִכֹּל עֵץ הַגָּן ("of every tree of the garden" — the robbery leg) |

### touched_by — 1 values (choice; introduced by Mishnah Middot 3:4)

| value | Hebrew (English) |
|---|---|
| iron | בַּרְזֶל (iron) |

### uncertain — 3 values (multi_choice; introduced by Mishnah Yoma 8:7 — סָפֵק (safek, 'doubt') three times in one row)

| value | Hebrew (English) |
|---|---|
| victim_present | סָפֵק הוּא שָׁם סָפֵק אֵינוֹ שָׁם (doubt he is there, doubt he is not) |
| victim_alive | סָפֵק חַי סָפֵק מֵת (doubt alive, doubt dead) |
| victim_jewish | סָפֵק נָכְרִי סָפֵק יִשְׂרָאֵל (doubt gentile, doubt Jew) |

### use — 1 values (choice; introduced by Mishnah Mikvaot 5:4)

| value | Hebrew (English) |
|---|---|
| ritual_immersion | מִקְוֶה (use as a mikveh (ritual immersion pool)) |

### via — 3 values (choice; introduced by Mishnah Bava Kamma 6:4)

| value | Hebrew (English) |
|---|---|
| incompetent | חֵרֵשׁ שׁוֹטֶה וְקָטָן (the deaf‑mute, the deranged, the minor) |
| wind | לִבְּתָה הָרוּחַ (the wind fanned it) |
| hand_or_teeth | זוֹ בָזוֹ אוֹ בְשִׁנָּיו (by hand or teeth — no implement) |

### victim — 1 values (choice; introduced by Babylonian Talmud Sanhedrin 57b:5)

| value | Hebrew (English) |
|---|---|
| fetus | עֻבָּר (the fetus ('the man within a man')) |

### victim_asked — 1 values (choice; introduced by Mishnah Bava Kamma 8:7)

| value | Hebrew (English) |
|---|---|
| yes | שֶׁיְּבַקֵּשׁ מִמֶּנּוּ (the injurer sought forgiveness of him) |

### victim_owner — 1 values (choice; introduced by Mishnah Bava Kamma 4:3)

| value | Hebrew (English) |
|---|---|
| temple | שֶׁל הֶקְדֵּשׁ (the Temple's) |

### victim_withholds — 1 values (choice; introduced by Mishnah Bava Kamma 8:7)

| value | Hebrew (English) |
|---|---|
| yes | אַכְזָרִי (withholds forgiveness (the row's 'cruel')) |

### vow — 2 values (choice; introduced by Mishnah Nedarim 3:11)

| value | Hebrew (English) |
|---|---|
| no_benefit_from_sons_of_noah | קוֹנָם שֶׁאֵינִי נֶהֱנֶה לִבְנֵי נֹחַ (konam‑vow — no benefit from the sons of Noah) |
| no_benefit_from_seed_of_abraham | שֶׁאֵינִי נֶהֱנֶה לְזֶרַע אַבְרָהָם (konam‑vow — no benefit from the seed of Abraham) |

### water_body — 2 values (choice; introduced by Mishnah Mikvaot 5:4)

| value | Hebrew (English) |
|---|---|
| sea | כָּל הַיַּמִּים (any sea ('all the seas')) |
| great_sea | הַיָּם הַגָּדוֹל (the Great Sea (the Mediterranean) — R. Yehudah's carve‑out) |

### wearer — 1 values (choice; introduced by Mishnah Shabbat 6:9)

| value | Hebrew (English) |
|---|---|
| princes_sons | בְנֵי מְלָכִים (princes' sons — the prevalent case; and anyone (ba‑hoveh)) |

### witness_is — 2 values (choice; introduced by Babylonian Talmud Sanhedrin 57b:2)

| value | Hebrew (English) |
|---|---|
| woman | מִפִּי אִשָּׁה (from a woman's mouth (her testimony)) |
| relative | קָרוֹב (a relative) |

### witnesses — 1 values (choice; introduced by Babylonian Talmud Sanhedrin 57b:2)

| value | Hebrew (English) |
|---|---|
| 1 | עֵד אֶחָד (one witness) |

### wound — 1 values (choice; introduced by Mishnah Sanhedrin 11:1)

| value | Hebrew (English) |
|---|---|
| none | עַד שֶׁיַּעֲשֶׂה בָהֶן חַבּוּרָה (no wound made) |

### query — 1419 values (choice; introduced by Mishnah Eduyot 2:10)

| value | Hebrew (English) |
|---|---|
| duration_of_judgment | מִשְׁפַּט (the judgment of — the row's repeated frame) |
| share_in_world_to_come | חֵלֶק לָעוֹלָם הַבָּא (a share in the world to come — the chapter's repeated frame) |
| covenants_over_circumcision | שְׁלֹשׁ עֶשְׂרֵה בְרִיתוֹת (thirteen covenants (cut over circumcision) — R. Yishmael's count) |
| noahide_laws_census | שֶׁבַע מִצְוֹת (the seven commandments — the census question) |
| laws_commanded_to_adam | אָדָם הָרִאשׁוֹן לֹא נִצְטַוָּה אֶלָּא ("the first man was commanded only on..." — the Adam‑count frame) |
| which_token_yields | מְנָהָנֵי מִילֵי ("from where are these words" — the derivation question) |
| noahide_executed_for | בֶּן נֹחַ נֶהֱרָג ("a Noahide is executed for..." — the count‑ladder frame) |
| conviction_stands | נֶהֱרָג בְּדַיָּן אֶחָד ("executed by one judge..." — the procedure frame) |
| relation_permitted | גִּלּוּי עֲרָיוֹת (forbidden relations — the membership question) |
| relation_liability | לֹא תֵּיהָרֵג ("shall she not be executed?" — the liability frame of 57b:10) |
| gentile_liability | חַיָּב מִיתָה ("liable to death" — the gentile‑liability frame) |
| who_is_bound | לָזֶה וְלָזֶה נֶאֶמְרָה ("said to both" — the repeated‑at-Sinai frame) |
| food_permitted | לֹא הוּתַּר לוֹ בָּשָׂר לַאֲכִילָה ("meat was not permitted him to eat" — the grant‑timeline frame) |
| dominion_meaning | וּרְדוּ ("and have dominion" — eating or labor?) |
| offering_valid | מְחֻסַּר אֵבֶר… אָסוּר לִבְנֵי נֹחַ (the offering‑fitness question) |
| noahide_bound_by | מֻזְהָר ("warned" (bound) — is a Noahide bound by this law) |
| circumcision_valid | מִילָה בְּעוֹבֵד כּוֹכָבִים (circumcision performed by a gentile — valid?) |
| harlotry_justiciable | זְנוּת… גָּזְרוּ (harlotry — decreed against and triable?) |
| bystander_may_kill | הַצֵּל דָּמוֹ שֶׁל זֶה בְּדָמוֹ שֶׁל זֶה ("save the blood of this one by the blood of that one" — the license question) |
| pursuer_court_liability | פָּטוּר… חַיָּב (the pursuer's own court‑liability after the warning) |
| damage_category_census | אֲבוֹת נְזִיקִין (the fathers of damage — the census question) |
| assessment_land | מֵיטַב (from which land damages are assessed) |
| species_scope | דִּבֶּר הַכָּתוּב בַּהֹוֶה (the ordinary‑case generalization question) |
| damage_liability | חָב הַמַּזִּיק (the damager's liability) |
| fire_agency | הַשּׁוֹלֵחַ אֶת הַבְּעֵרָה (sending the fire — whose hands make liability) |
| fire_distance | עַד כַּמָּה תַעֲבֹר הַדְּלֵקָה (how far the blaze carries liability) |
| fire_scope | וְהָיוּ בּוֹ כֵלִים (what in the stack is paid for) |
| theft_payment | תַּשְׁלוּמֵי כֶפֶל (the theft payment ladder) |
| deposit_plea | הֵיכָן פִּקְדוֹנִי (the deposit pleadings) |
| keeper_liability | אַרְבָּעָה שׁוֹמְרִין (the four keepers' liability) |
| misuse_liability | הַשּׁוֹלֵחַ יָד בְּפִקָּדוֹן (misuse of the deposit) |
| owner_with | בְּעָלָיו עִמּוֹ (the owner‑with‑him exemption) |
| oath_default | נִשְׁבָּעִין וְלֹא מְשַׁלְּמִין (the Torah oath default) |
| partial_admission | מִקְצָת הַטַּעֲנָה (partial admission of the claim) |
| oath_on_claim_of | אֵין נִשְׁבָּעִין עַל טַעֲנַת (whose claim grounds an oath) |
| speech_permitted | אוֹנָאָה בִדְבָרִים (wronging by words) |
| interest_violators | עוֹבְרִין בְּלֹא תַעֲשֶׂה (who transgresses in an interest loan) |
| unload_duty | עָזֹב תַּעֲזֹב (the unloading duty) |
| court_size | דִּינֵי מָמוֹנוֹת בִּשְׁלֹשָׁה (the bench size) |
| deliberation_start | מַתְחִילִין מִן הַצָּד (where deliberation begins) |
| court_authority | כְּבֵית דִּינוֹ שֶׁל משֶׁה (the bench's standing authority) |
| witness_fit | וְאֵלּוּ הֵן הַפְּסוּלִין (witness fitness) |
| tunneler_payment | נִדּוֹן עַל שֵׁם סוֹפוֹ (the tunneler's payment liability) |
| execution_mode | אֵלּוּ הֵן הַנִּסְקָלִין (the execution mode) |
| idol_service_liability | אֶחָד הָעוֹבֵד וְאֶחָד הַזּוֹבֵחַ (liability by service form) |
| vow_in_idol_name | הַנּוֹדֵר בִּשְׁמוֹ (vowing in an idol's name) |
| bribe_taker_fate | עֵינָיו כֵּהוֹת (the bribe‑taker's recorded fate) |
| appearance_obligated | הַכֹּל חַיָּבִין בָּרְאִיָּה (who must appear) |
| appearance_minimum | הָרְאִיָּה שְׁתֵּי כֶסֶף (the appearance minimum) |
| meat_milk | בְּשַׂר בְּהֵמָה טְהוֹרָה בַּחֲלֵב (the meat‑in‑milk species matrix) |
| betrothal_with | הַמְקַדֵּשׁ בְּ (betrothal with a forbidden item) |
| pesach_slaughter_with_leaven | הַשּׁוֹחֵט אֶת הַפֶּסַח עַל הֶחָמֵץ (slaughtering the Passover over leaven) |
| gift_reordered | הַמַּקְדִים תְּרוּמָה לַבִּכּוּרִים (the reordered gifts) |
| gift_order_reason | יִקְדְּמוּ בִכּוּרִים (why firstfruits precede) |
| bikkurim_brings | מֵאֵיזֶה טַעַם אֵינוֹ מֵבִיא (who brings firstfruits) |
| bikkurim_timing | קֹדֶם לָעֲצֶרֶת (firstfruits before Shavuot) |
| bikkurim_liability | חַיָּב בְּאַחֲרָיוּתָן (responsibility for the firstfruits) |
| bikkurim_era | בִּפְנֵי הַבַּיִת (firstfruits with or without the Temple) |
| hefker_scope | הֶבְקֵר לָעֲנִיִּים (the ownerless‑declaration's scope) |
| offering_validity | פָּסוּל / כָּשֵׁר (invalid or valid — the chapter-5 frame) |
| slaughter_cohorts | נִשְׁחָט בְּשָׁלֹשׁ כִּתּוֹת (slaughtered in three cohorts — the census question) |
| communal_impurity | הַפֶּסַח שֶׁבָּא בְטֻמְאָה (the Passover that comes in impurity) |
| agency_source | בּוֹ וּבִשְׁלוּחוֹ (in person or through his agent — the doctrine's source question) |
| preparation_mode | כֵּיצַד צוֹלִין (how is it roasted) |
| imitation_offering | גְּדִי מְקֻלָּס (the helmeted kid — offering‑lookalike outside) |
| bone_or_leftover | הַשּׁוֹבֵר / הַמּוֹתִיר (the bone‑breaker / the leaver‑over) |
| eating_window | הַפֶּסַח אַחַר חֲצוֹת (the Passover after midnight) |
| leaven_duty | בּוֹדְקִין אֶת הֶחָמֵץ (the leaven is searched for) |
| leaven_after_pesach | חָמֵץ שֶׁעָבַר עָלָיו הַפֶּסַח (leaven kept through Passover) |
| leaven_measure | שְׂאֹר בְּכַזַּיִת (leaven‑agent at an olive's bulk — the measure question) |
| leaven_penalty | הָאוֹכֵל חָמֵץ בְּפֶסַח (one who eats leaven on Passover) |
| seder_census | שְׁלֹשָׁה דְבָרִים אֵלּוּ (these three things — the charter census) |
| matzah_species | יוֹצֵא בָהֶן יְדֵי חוֹבָתוֹ (the species that discharge the duty) |
| era_delta | מַה בֵּין פֶּסַח מִצְרַיִם לְפֶסַח דּוֹרוֹת (what distinguishes the Egypt Passover from the generations') |
| month_sanctification | מְקֻדָּשׁ מְקֻדָּשׁ (sanctified, sanctified — the procedure question) |
| month_witness | כְּשֵׁרִין לְעֵדוּת הַחֹדֶשׁ (valid for month‑testimony) |
| intercalation | עִבֵּר נִיסָן בְּנִיסָן (intercalated Nisan in Nisan) |
| donkey_firstling | פֶּטֶר חֲמוֹר (the firstling of a donkey) |
| duty_precedence | מִצְוַת פְּדִיָּה קוֹדֶמֶת (which duty precedes) |
| firstling_assignment | פָּטוּר מִן הַבְּכוֹרָה (who is the firstling — the assignment question) |
| firstborn_tracks | בְּכוֹר לַנַּחֲלָה וְאֵינוֹ בְכוֹר לַכֹּהֵן (firstborn for inheritance and not for the priest) |
| prohibition_class | אוֹסְרִין בְּכָל שֶׁהֵן (forbidding in any amount — the class question) |
| tefillin_form | הָעוֹשֶׂה תְפִלָּתוֹ עֲגֻלָּה (one who makes his tefillin round — the form question) |
| boundary_allowance | יֵשׁ לוֹ אַלְפַּיִם אַמָּה (he has two thousand cubits — the allowance question) |
| carrying_liability | יְצִיאוֹת הַשַּׁבָּת (the Sabbath carryings‑out) |
| court_error | הוֹרוּ בֵית דִּין (the court ruled in error) |
| rest_roster | נוֹתֵן כִּיסוֹ לְנָכְרִי (gives his purse to a gentile — the roster question) |
| challah_threshold | מִקַּב לְחַלָּה (from a kav for challah — the threshold question) |
| court_composition | מַתְחִילִין מִן הַצָּד (they begin from the side — the composition question) |
| plotting_penalty | מְעִידִין אָנוּ בְאִישׁ פְּלוֹנִי (we testify against so‑and‑so — the plotting penalty) |
| plotting_timing | עַד שֶׁיִּגָּמֵר הַדִּין (until the verdict is concluded — the timing question) |
| honor_weight | שֶׁשְּׁנֵיהֶם שְׁקוּלִים (that both are equal — the weight question) |
| altar_stone_fitness | שֶׁהַבַּרְזֶל פּוֹסֵל בִּנְגִיעָה (iron invalidates by touch) |
| altar_immersion | מִפְּנֵי שֶׁהֵן כַּקַּרְקַע (because they are like ground) |
| emission_viability | לְפוֹלֶטֶת שִׁכְבַת זֶרַע בַּיּוֹם הַשְּׁלִישִׁי (she who emits seed on the third day) |
| song_mode | כְּקוֹרִין אֶת הַהַלֵּל (as the Hallel is read — the mode question) |
| verse_as_incantation | הַלּוֹחֵשׁ עַל הַמַּכָּה (one who whispers over a wound) |
| hands_reading | וְכִי יָדָיו שֶׁל משֶׁה עוֹשׂוֹת מִלְחָמָה (and did Moses' hands make war?) |
| discharge_capacity | אֵין מוֹצִיאִין אֶת הָרַבִּים (cannot discharge the many) |
| plague_census | עֶשֶׂר מַכּוֹת (ten plagues — the census question) |
| twilight_census | נִבְרְאוּ בְּעֶרֶב שַׁבָּת בֵּין הַשְּׁמָשׁוֹת (created on the eve of the Sabbath at twilight) |
| decalogue_liturgy | קָרְאוּ עֲשֶׂרֶת הַדְּבָרִים (they read the ten utterances) |
| presence_quorum | שְׁכִינָה שְׁרוּיָה בֵינֵיהֶם (the Presence rests among them — the quorum question) |
| document_form | שֶׁאַתֶּם כּוֹתְבִין אֶת הַמּוֹשֵׁל עִם הַשֵּׁם (that you write the ruler with the Name) |
| circumcision_delay | לֹא נִתְלָה לוֹ מְלֹא שָׁעָה (not suspended even a full hour) |
| measure_for_measure | וְכֵן לְעִנְיַן הַטּוֹבָה (and so for the good — the measure question) |
| duty_reason | עַל שׁוּם (because of — the reason frame) |
| slave_acquisition_modes | עֶבֶד עִבְרִי נִקְנֶה (the Hebrew slave is acquired) |
| slave_exit_events | וְקוֹנֶה אֶת עַצְמוֹ (and acquires himself — the exit question) |
| pierced_exit | הַנִּרְצָע (the pierced one) |
| child_status | הַוָּלָד כְּמוֹתָהּ (the child follows her) |
| levirate_tie | זוֹקֵק אֶת אֵשֶׁת אָחִיו (binds his brother's wife — the tie question) |
| intimacy_vow_limit | הַמַּדִּיר אֶת אִשְׁתּוֹ מִתַּשְׁמִישׁ (one who vows his wife from intimacy) |
| onah_schedule | הָעוֹנָה הָאֲמוּרָה בַתּוֹרָה (the season stated in the Torah) |
| goring_payment | מְשַׁלֵּם חֲצִי נֶזֶק (pays half damage — the payment question) |
| split_verse_condition | וּמָכְרוּ אֶת הַשּׁוֹר הַחַי (and they shall sell the live ox — the condition question) |
| ox_trial_size | שׁוֹר הַנִּסְקָל בְּעֶשְׂרִים וּשְׁלֹשָׁה (the stoned ox by twenty‑three) |
| ox_death_liability | אֵינוֹ חַיָּב מִיתָה (not liable to death — the ox question) |
| ransom_liability | מְשַׁלֵּם כֹּפֶר (pays ransom) |
| benefit_ban_start | אֵינוֹ מֻקְדָּשׁ (not consecrated — when does the ban start) |
| betrothal_with_banned | הַמְקַדֵּשׁ בְּשׁוֹר הַנִּסְקָל (one who betroths with the stoned ox) |
| gored_slave_tariff | נוֹתֵן שְׁלשִׁים סֶלַע (gives thirty sela) |
| stoning_scope | שֶׁנִּסְקַל תַּרְנְגוֹל (that a rooster was stoned) |
| pit_death_liability | הַחוֹפֵר בּוֹר (the pit‑digger — the death‑liability question) |
| pit_victim | נָפַל לְתוֹכוֹ שׁוֹר (an ox fell into it — the victim question) |
| pit_ownership | בּוֹר שֶׁל שְׁנֵי שֻׁתָּפִין (a pit of two partners) |
| injury_heads_census | חַיָּב עָלָיו מִשּׁוּם חֲמִשָּׁה דְבָרִים (liable on five heads — the census) |
| injurer_comparison | זֶה חֹמֶר בָּאָדָם מִבַּשּׁוֹר (this is the stringency of man over the ox) |
| fine_with_capital | אֵין מְשַׁלֵּם מָמוֹן (pays no money — fine beside capital) |
| actor_vs_ox | חַיָּב עַל מַעֲשֵׂה שׁוֹרוֹ וּפָטוּר עַל מַעֲשֵׂה עַצְמוֹ (liable for his ox's deed, exempt for his own — the inversion grid) |
| tariff_scope | אֶלָּא בְּשׁוֹר וָשֶׂה בִּלְבַד (only in ox and sheep — the tariff scope) |
| tariff_liability | מְשַׁלֵּם תַּשְׁלוּמֵי כֶפֶל (pays the double — which tariff applies) |
| kidnap_elements | עַד שֶׁיַּכְנִיסֶנּוּ לִרְשׁוּתוֹ (until he brings him into his domain — the element list) |
| parent_striker | אֵינוֹ חַיָּב עַד שֶׁיַּעֲשֶׂה בָהֶן חַבּוּרָה (not liable until he makes a wound) |
| craftsmen_payment | Craftsmen payment — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| surplus_offering | Surplus offering — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| extension_validity | Extension validity — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| entrant_liability | Entrant liability — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| extension_bench | Extension bench — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| table_dimensions | Table dimensions — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| bread_form | Bread form — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| bread_dimensions | Bread dimensions — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| frankincense_placement | Frankincense placement — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| tamid_satisfied | Tamid satisfied — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| table_order | Table order — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| rod_work_on_sabbath | Rod work on sabbath — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| menorah_validity | Menorah validity — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| partition_count | Partition count — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| curtain_openings | Curtain openings — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| mitzvah_object_orientation | Mitzvah object orientation — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| sheretz_removal_method | Sheretz removal method — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| sheretz_removal_zones | Sheretz removal zones — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| sheretz_found_elsewhere | Sheretz found elsewhere — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| karpef_limit | Karpef limit — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| karpef_carrying | Karpef carrying — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| eating_liability | Eating liability — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| oil_acceptable | Oil acceptable — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| meal_offering_requires_crushed | Meal offering requires crushed — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| oil_grade_order | Oil grade order — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) |
| garment_count | Garment count — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-05) |
| oracle_access | Oracle access — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-05) |
| fiscal_minimum | Fiscal minimum — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-05) |
| plate_propitiates | Plate propitiates — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-05) |
| blood_two_cups | Blood two cups — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-05) |
| stone_engraving_method | Stone engraving method — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-05) |
| sabbath_wearing | Sabbath wearing — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-05) |
| grooming_liability | Grooming liability — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-05) |
| waving_motions | Waving motions — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-05) |
| waving_required | Waving required — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-05) |
| waving_geography | Waving geography — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-05) |
| eating_eligibility | Eating eligibility — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-05) |
| convert_pesach_eve | Convert pesach eve — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-05) |
| shekel_announcement | Shekel announcement — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| shekalim_reading | Shekalim reading — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| shekel_pledged | Shekel pledged — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| kalbon_owed | Kalbon owed — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| shekel_invariant | Shekel invariant — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| shekel_denominations | Shekel denominations — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| offering_count | Offering count — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| festival_readings | Festival readings — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| targum_permitted | Targum permitted — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| firstling_liable | Firstling liable — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| redemption_lamb | Redemption lamb — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| plow_harvest_scope | Plow harvest scope — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| confession_classes | Confession classes — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| incense_grind | Incense grind — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| court_error_liability | Court error liability — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| karet_count | Karet count — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| karet_listed | Karet listed — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| timing_prohibited | Timing prohibited — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| engraving_reading | Engraving reading — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) |
| capital_trial_eve | capital trial eve — the row’s question |
| verdict_conclusion | verdict conclusion — the row’s question |
| carrying_out_count | carrying out count — the row’s question |
| priest_shekel | priest shekel — the row’s question |
| wick_permitted | wick permitted — the row’s question |
| tent_uncleanness | tent uncleanness — the row’s question |
| court_liability | הוֹרָאַת בֵּית דִּין (the court's erroneous‑ruling liability) |
| hp_liability | מָשִׁיחַ (the anointed priest's liability) |
| leader_liability | נָשִׂיא (the leader's liability) |
| talui_liability | אָשָׁם תָּלוּי (the suspended guilt‑offering's liability) |
| testimony_oath | שְׁבוּעַת הָעֵדוּת (the oath of testimony) |
| utterance_oath_count | שְׁבוּעוֹת שְׁתַּיִם שֶׁהֵן אַרְבַּע (the utterance oaths' census) |
| utterance_oath | שְׁבוּעַת בִּטּוּי (the oath of utterance) |
| tumah_awareness_count | יְדִיעוֹת הַטֻּמְאָה (the tumah awarenesses' census) |
| tumah_hidden_variable | וְנֶעְלַם מִמֶּנּוּ (which hiddenness triggers) |
| tumah_in_courtyard_exit | נִטְמָא בָּעֲזָרָה (became unclean inside the court) |
| deposit_oath_scope | שְׁבוּעַת הַפִּקָּדוֹן (the deposit oath's persons) |
| doubt_specificity | סְפֵק יְדִיעָה (the doubt's category specificity) |
| talui_for_meilah_doubt | סְפֵק מְעִילָה (doubt of sacrilege and the talui) |
| offering_inheritance | חַטָּאת שֶׁמֵּת בְּעָלֶיהָ (the dead owner's designated offering) |
| offering_monies_conversion | מוֹתַר דָּמִים (offering monies across tiers) |
| minchah_omission_validity | לֹא יָצַק לֹא בָלַל (the omissions and validity) |
| leaven_liability_scope | שְׁיָרֶיהָ חָמֵץ (the leavened remainder) |
| adjunct_matrix_types | טְעוּנוֹת שֶׁמֶן וּלְבוֹנָה (the oil/frankincense type table) |
| communal_semichah_exception | סְמִיכָה בְּקָרְבְּנוֹת צִבּוּר (communal hand‑laying exceptions) |
| omer_parch_device | אָבִיב קָלוּי בָּאֵשׁ (the omer's parching device) |
| vow_normalization | הֲרֵי עָלַי מִנְחָה מִן שְׂעֹרִים (the malformed minchah vow) |
| savor_equality | אֶחָד הַמַּרְבֶּה וְאֶחָד הַמַּמְעִיט (the equal savor of much and little) |
| altar_no_return | אִם עָלוּ יֵרְדוּ (what descends from the altar) |
| burned_bulls_site | פָּרִים הַנִּשְׂרָפִים (the burned bulls' site) |
| bird_age_validity | כָּשֵׁר בַּתּוֹרִים פָּסוּל בִּבְנֵי יוֹנָה (the bird age windows) |
| elders_semichah_count | סְמִיכַת זְקֵנִים (the elders' hand‑laying count) |
| joint_labor_liability | שְׁנַיִם שֶׁעָשׂוּהָ (two who performed one labor) |
| wood_donation_minimum | הֲרֵי עָלַי עֵצִים (the wood vow's floor) |
| frankincense_donation_minimum | הֲרֵי עָלַי לְבוֹנָה (the frankincense vow's floor) |
| anointed_vs_garments_difference | מְשׁוּחַ בְּשֶׁמֶן הַמִּשְׁחָה (anointed vs many‑garmented) |
| court_collection | חַיָּבֵי חַטָּאוֹת אֵין מְמַשְׁכְּנִין (repossession and the compelled offering) |
| restitution_delivery | יוֹלִיכֶנּוּ אַחֲרָיו לְמָדַי (the delivery duty to Media) |
| fifth_recursion | חוֹמֶשׁ עַל חוֹמֶשׁ (the fifth upon the fifth) |
| father_robbery_oath | הַגּוֹזֵל אֶת אָבִיו (robbing the father under oath) |
| festival_offerings | סְמִיכָה בְּיוֹם טוֹב (festival offerings and hand‑laying) |
| lobe_attachment | הָאֵצְבַּע וְהַכָּבֵד (the lobe's attachments) |
| daily_lamb_carriers | בְּתִשְׁעָה כֹהֲנִים (the daily lamb's carriers) |
| wrong_intent_fitness | שֶׁלֹּא לִשְׁמָן (slaughtered not for their own sake — the fitness question) |
| bad_intent_effect | מַחֲשָׁבָה (the effect of a disqualifying thought at a service) |
| piggul_liability | פִּגּוּל (liability for the rejected‑offering prohibition) |
| notar_tumah_liability | נוֹתָר וְטָמֵא (liability for leftover and impure‑eating on an item) |
| altar_retention_criterion | אִם עָלוּ לֹא יֵרְדוּ (what the altar keeps once it ascended) |
| dislodged_limb | פָּקְעוּ מֵעַל הַמִּזְבֵּחַ (limbs dislodged from the altar fire) |
| garment_laundering | תְּכַבֵּס (blood‑sprayed garment laundering) |
| purge_venue | בְּמָקוֹם קָדוֹשׁ (where laundering, breaking, scouring happen) |
| scour_rinse_scope | מְרִיקָה וּשְׁטִיפָה (which vessels require scouring and rinsing) |
| mixture_rule | אִם יֵשׁ בָּהֶן בְּנוֹתֵן טַעַם (mixed cooking of stringent and lenient meat) |
| chavitin_halves_from_house | חֲצָאִים (may the high priest bring half‑tenths from home) |
| chavitin_successor | כֹּהֵן אַחֵר (the replacement priest mid‑day) |
| chavitin_no_successor | לֹא מִנּוּ כֹּהֵן אַחֵר (no successor appointed — whose property funds it) |
| chavitin_loaf_count | שְׁתֵּים עֶשְׂרֵה (the griddle‑cake offering loaf count) |
| todah_leavened_count | חָמֵץ (how many thanksgiving loaves are leavened) |
| todah_flour_total | חָמֵשׁ סְאִין יְרוּשַׁלְמִיּוֹת (the thanksgiving flour total) |
| loaf_consecration | קָדַשׁ הַלֶּחֶם (when the accompanying loaves become consecrated) |
| todah_offspring | וְלַד תּוֹדָה (offspring and substitutes of a thanks offering) |
| todah_loaf_challah | חַלָּה (dough‑gift liability of todah loaves) |
| pan_vow_substitution | מַחֲבַת וּמַרְחֶשֶׁת (discharging a pan vow with the other vessel) |
| folding_spec | קִפּוּל (the folding of meal‑offering pieces) |
| priest_minchah_eating | מִנְחַת כֹּהֵן (who eats a priestly meal‑offering) |
| sotah_minchah_rite | מִנְחַת סוֹטָה (the suspected wife's meal‑offering rite) |
| fat_burning_window | הֶקְטֵר חֲלָבִים (the window for burning fats and limbs) |
| nullified_nazirite_shelamim | הֵפֵר לָהּ בַּעְלָהּ (the nullified nazirite's peace‑offering) |
| tamei_ate | טָמֵא שֶׁאָכַל (the impure person who ate sacrificial food) |
| dues_share | חוֹלְקִים (sharing in the sacrificial dues) |
| hide_acquisition | עוֹר הָעוֹלָה (who acquires the burnt‑offering hide) |
| foreleg_jaw_maw | הַזְּרוֹעַ וְהַלְּחָיַיִם וְהַקֵּבָה (the chullin priestly gifts) |
| festival_watch_shares | חָלְקוּ כָּל הַמִּשְׁמָרוֹת (the watches' shares at the festivals) |
| fat_vs_blood | חֹמֶר בַּחֵלֶב מִבַּדָּם (the fat/blood stringency comparison) |
| blood_karet | דָּם (karet liability for blood by its source) |
| wood_pile_count | מַעֲרָכוֹת (the daily wood‑pile count on the altar) |
| ash_removal_gate | קִדּוּשׁ יָדַיִם וְרַגְלַיִם (the gate before the ash removal) |
| afternoon_tamid_schedule | תָּמִיד שֶׁל בֵּין הָעַרְבַּיִם (the afternoon daily offering schedule) |
| pesach_shabbat_override | דּוֹחִין אֶת הַשַּׁבָּת (which Paschal services override Shabbat) |
| slaughter_atop_altar | עַל גַּבֵּי הַמִּזְבֵּחַ (most‑sacred offerings slaughtered atop the altar) |
| bird_rite_corner | קֶרֶן (the corner of a bird offering's rite) |
| yom_kippur_hp_preparation | שִׁבְעַת יָמִים (the high priest before Yom Kippur) |
| milluim_loaf_kinds | לַחְמֵי הַמִּלּוּאִים (the installation ram's bread kinds) |
| paired_components | מְעַכְּבוֹת זוֹ אֶת זוֹ (paired offering components preventing each other) |
| meat_left_city | יָצָא חוּץ לִירוּשָׁלַיִם (consecrated meat carried out of Jerusalem) |
| inner_outer_blood_mix | נִתְעָרְבוּ (inner‑altar blood mixed with outer‑altar blood) |
| pre_tabernacle_service | עַד שֶׁלֹּא הוּקַם הַמִּשְׁכָּן (who served before the tabernacle stood) |
| bamah_offering_scope | בָּמָה (what may be offered on a private altar) |
| removal_day | תַּשְׁבִּיתוּ שְּׂאֹר (on which day the remove‑leaven duty falls) |
| removal_night_scope | לֵיל (whether the leaven ban binds by night) |
| eating_hour_fence | שָׁעוֹת (through which hour of the fourteenth leaven may be eaten) |
| seen_vs_found | לֹא יֵרָאֶה / לֹא יִמָּצֵא (the assignment of the not‑be‑seen and not‑be‑found phrases) |
| deposit_duty | הִפְקִידוֹ (duty over a gentile's leaven in a Jew's domain) |
| leaven_zone_scope | בְּכֹל גְּבֻלֶךָ (where the leaven bans reach beyond the house) |
| leaven_benefit_scope | הֲנָאָה (whether benefit from leaven is banned on Passover) |
| benefit_derivation_route | לֹא יֵאָכֵל (which recorded route grounds the benefit ban) |
| charred_before_time | חֲרָכוֹ (leaven charred before the ban's hour) |
| burning_benefit | בִּשְׁעַת בִּעוּרוֹ (benefit taken from leaven while burning it) |
| removal_mode | הַשְׁבָּתָה (by what means leaven is removed) |
| inference_validity | דִּין (whether a derivation stringent at its start and lenient after stands) |
| elapsed_leaven_law_layer | שֶׁעָבַר עָלָיו הַפֶּסַח (which layer of law bans a Jew's leaven after Passover) |
| elapsed_gentile_lashes | לוֹקֶה (lashes for eating a gentile's leaven kept through Passover) |
| ban_window_census | שְׁלֹשָׁה קְרָאֵי (how many eating‑ban windows the three verses carry) |
| egypt_passover_leaven_days | פֶּסַח מִצְרַיִם (how many days Egypt's own Passover banned leaven) |
| leaven_mixture_liability | עֵרוּבוֹ (liability for a leaven admixture) |
| leaven_full_liability | חָמֵץ דָּגָן גָּמוּר (liability for full‑fledged leavened bread) |
| leavened_by_other_substance | מַחְמֶצֶת (dough leavened by another substance) |
| leaven_two_words_reason | שְׂאֹר וְחָמֵץ (why the verse writes both leaven and leavened bread) |
| date_vs_egg_volume | כּוֹתֶבֶת (the large date's volume against the egg's) |
| matza_after_temple | בָּעֶרֶב תֹּאכְלוּ מַצֹּת (whether matza binds with no Temple standing) |
| matza_impure_far_traveled | טָמֵא וְדֶרֶךְ רְחוֹקָה (matza duty of the impure and the far‑traveled) |
| day_boundary_source | מֵעֶרֶב עַד עֶרֶב (the verse fixing that the day begins at evening) |
| search_count | בְּדִיקָה (how many leaven searches are owed) |
| study_window | שׁוֹאֲלִין וְדוֹרְשִׁין (how long before Passover its laws are expounded) |
| three_judges_source | שְׁלֹשָׁה אֱלֹהִים (which recorded derivation grounds the three‑judge court) |
| first_mention_counted | רִאשׁוֹן לְגוּפוֹ (whether a term's first mention joins a tally) |
| even_court_valid | בֵּית דִּין שָׁקוּל (whether a court of even number stands) |
| odd_court_scope | נוֹטֶה (which case classes the odd‑court rule governs) |
| monetary_majority | אַחֲרֵי רַבִּים (whether monetary verdicts follow a bare majority) |
| twenty_three_derivation | עֵדָה שׁוֹפֶטֶת (how the twenty‑three‑judge bench is counted out) |
| convict_margin | הַטָּיָתְךָ לְרָעָה (the majority needed to convict against the one to acquit) |
| lashes_court | מַכּוֹת בִּשְׁלֹשָׁה (how many judges hear a lashes case) |
| beast_that_killed | זְאֵב וַאֲרִי (the bench for a dangerous beast that killed) |
| ox_at_sinai | שׁוֹר שֶׁל סִינַי (the bench an ox at Mount Sinai would have faced) |
| great_matter_meaning | הַדָּבָר הַגָּדֹל (what 'every great matter' brings to the great court) |
| lesser_courts_appointer | מַעֲמִידִין (who appoints the lesser courts) |
| judge_qualification | עִמָּךְ (what 'with you' requires of an appointed judge) |
| town_court_minimum | עִיר שֶׁל מָאתַיִם וּשְׁלֹשִׁים (how many residents earn a town its lesser court) |
| officer_census | שָׂרֵי אֲלָפִים (the wilderness officer count computed from the verse's tiers) |
| king_on_bench | אֵין מוֹשִׁיבִין מֶלֶךְ (whether a king sits on the court) |
| king_judged | מֶלֶךְ לֹא דָּן (whether the king himself is judged) |
| entrance_mitzvot_order | שָׁלֹשׁ מִצְוֹת (the order of the three entrance duties) |
| self_incrimination | קָרוֹב אֵצֶל עַצְמוֹ (testimony that would render the witness himself wicked) |
| false_witness_lash_source | לֹא תַעֲנֶה (why the false witness needs his own lash derivation) |
| children_for_fathers | פֹּקֵד עֲוֺן אָבֹת (the fathers‑iniquity verse against each‑dies‑for‑his‑own‑sin) |
| return_for_acquittal | מַחֲזִירִין לִזְכוּת (bringing the convicted back on a claim to acquit) |
| return_for_liability | אֵין מַחֲזִירִין לְחוֹבָה (bringing the acquitted back on a claim to convict) |
| monetary_trial_times | בַּיּוֹם וּבַלַּיְלָה (when monetary trials open and conclude) |
| ox_stoning_class | שׁוֹר הַנִּסְקָל כְּדִינֵי מָמוֹנוֹת (which capital‑law protections the stoned ox keeps) |
| murder_overrides | מֵעִם מִזְבְּחִי (what a murder trial overrides) |
| court_posture | וַיֵּשֶׁב מֹשֶׁה וַיַּעֲמֹד הָעָם (who stands and who sits in the courtroom) |
| judge_advocacy | מִדְּבַר שֶׁקֶר תִּרְחָק (the distancing cluster on the judge's own conduct) |
| litigant_ex_parte | לֹא תִשָּׂא שֵׁמַע שָׁוְא (hearing one litigant before the other arrives) |
| judge_for_payment | אֱלֹהֵי כֶסֶף (the judge appointed for silver and gold) |
| temperance_source | לֹא תַעֲלֶה בְמַעֲלֹת (the temperance‑in‑judgment juxtaposition) |
| forewarning_source | כִּי יָזִד (where the forewarning requirement is derived) |
| slave_year_semantics | שֵׁשׁ שָׁנִים (how the slave's six years are counted) |
| sick_slave_exit | חָלָה (whether sickness extends the slave's clock) |
| slave_resale | בִּגְנֵבָתוֹ (for what and how often the thief is sold) |
| designation_consent | יְעָדָהּ (whether designation needs the maidservant's consent) |
| designation_minor_son | לִבְנוֹ (whether the master designates for a minor son) |
| daughter_sale_power | כִי־יִמְכֹּר אִישׁ (who may sell a daughter as a maidservant) |
| maidservant_exit_money | אֵין כָּסֶף (what the without‑money exit clause seeds) |
| slave_lineage_reach | הָאִשָּׁה וִילָדֶיהָ (how far the child‑follows‑the‑mother rule reaches) |
| day_or_two_holder | יוֹם אוֹ יוֹמַיִם (which master holds the day‑or‑two exemption) |
| burglar_hostility | זָרְחָה הַשֶּׁמֶשׁ (when the burglar may be killed on doubt) |
| burglar_shabbat | בֵּין בְּחֹל בֵּין בְּשַׁבָּת (the burglar clauses on the Sabbath) |
| burglar_killer_scope | וְהֻכָּה (who may strike the burglar and by what death) |
| burglar_location_scope | בַּמַּחְתֶּרֶת (whether the license runs beyond the breach) |
| pursuer_limb_rule | יָכוֹל לְהַצִּיל בְּאֶחָד מֵאֵבָרָיו (killing a pursuer who could be stopped by a limb) |
| transferred_intent_liability | נִתְכַּוֵּן לַהֲרֹג אֶת זֶה (killing the wrong victim) |
| offspring_payment_recipient | בַּעַל הָאִשָּׁה (who receives the miscarried‑offspring payment) |
| condemned_pregnant_delay | יוֹשֶׁבֶת עַל הַמַּשְׁבֵּר (whether execution waits for the birth) |
| parent_striker_element | מַכֵּה אָבִיו (what act makes the parent‑striker liable) |
| slave_killer_mode | נָקֹם יִנָּקֵם (the slave‑killer's mode of execution) |
| unwitting_parent_wound | חוֹבֵל בְּאָבִיו בְּשׁוֹגֵג (exile for the unwitting parent‑wounder) |
| weapon_assessment | בְּאֶבֶן אוֹ בְאֶגְרֹף (whether the striking item must reach the court) |
| eased_then_died | הֵקֵל מִמַּה שֶּׁהָיָה (assessed to die, eased, then died) |
| ox_token_census | שׁוֹר שׁוֹר שִׁבְעָה (the seven ox tokens and their inclusions) |
| tereifa_ox_trial | שׁוֹר טְרֵפָה (the mortally‑flawed ox or owner at trial) |
| intermingled_ox_verdict | נִתְעָרֵב בַּאֲחֵרִים (the accused ox intermingled before verdict) |
| unintentional_kill_payments | שֶׁלֹּא בְּכַוָּנָה (the thirty and the ransom when the killing was unintentional) |
| half_freed_thirty | חֶצְיוֹ עֶבֶד (the thirty‑shekel penalty for the half‑freed slave) |
| pit_carcass_duty | וְהַמֵּת יִהְיֶה־לּוֹ (who raises the carcass from the pit) |
| theft_agency | וּטְבָחוֹ אוֹ מְכָרוֹ (liability when another slaughters or sells for the thief) |
| abduction_gender_scope | וְגֹנֵב אִישׁ (which abductor‑abductee combinations are liable) |
| abduction_exploitation_edge | נִשְׁתַּמֵּשׁ בּוֹ (the sleeping‑man and fetus exploitation edge) |
| decalogue_theft_object | לֹא תִגְנֹב (what the Decalogue's theft‑ban steals) |
| abduction_of_slave | מִבְּנֵי יִשְׂרָאֵל (abduction of a slave or half‑slave) |
| dead_parent_curse | וּמְקַלֵּל אָבִיו (cursing the father after his death) |
| false_oath_reach | שְׁבֻעַת ה׳ בֵּין שְׁנֵיהֶם (whom the false deposit‑oath punishes) |
| heirs_oath | וְלֹא בֵּין הַיּוֹרְשִׁים (the deposit oath between the parties' heirs) |
| oath_understanding | עַל דַּעַת בֵּית דִּין (on whose understanding the oath is administered) |
| oath_subject_scope | כֶּסֶף אוֹ־כֵלִים (what property the keeper's oath covers) |
| double_payment_scope | עַל־כָּל־דְּבַר־פֶּשַׁע (what property the double payment covers) |
| minor_claim_oath | כִּי־יִתֵּן אִישׁ (a court oath on a minor's claim) |
| undefined_claim_oath | דָּבָר שֶׁבְּמִדָּה (an oath on an undefined amount) |
| oath_suspect_accessory | לֹא תַנְאִיף (the accessory read into the adultery ban) |
| pesach_slaughter_order | בֵּין הָעַרְבַּיִם (where the paschal lamb falls in the day's offerings) |
| registration_indispensable | בְּמִכְסַת (whether slaughter for the unregistered merely errs or disqualifies) |
| takhosu_meaning | תָּכֹסּוּ (what the count‑verb itself says) |
| withdrawal_window | מִהְיוֹת מִשֶּׂה (until when a registrant may withdraw) |
| sustain_from_lamb | הַחֲיֵיהוּ מִשֶּׂה (selling shares in the lamb to fund the Festival) |
| household_registration | שֶׂה לַבָּיִת (who rides the household's lamb without consent) |
| women_pesach_duty | לְפִי נַפְשֹׁת (women at the first and second Passover) |
| intermingled_pesach | נִתְעָרְבוּ פִסְחֵיהֶן (the group that shrank to its late joiners) |
| uncircumcised_rite_scope | כׇּל־עָרֵל (which rites all‑uncircumcised disqualifies) |
| pesach_hu_assignments | זֶבַח־פֶּסַח הוּא (the for‑its‑name machinery's verse map) |
| leftover_pesach_fate | מוֹתַר הַפֶּסַח (what becomes of the unoffered paschal animal) |
| continuous_validity | תִּהְיֶה (through which rites the lamb must stand unblemished) |
| four_day_examination | לְמִשְׁמֶרֶת (the four‑day examination and its reach) |
| roast_liquid_route | בָּשֵׁל מְבֻשָּׁל (how the water‑ban reaches all liquids) |
| roast_lash_matrix | נָא וּמְבֻשָּׁל (the lash counts for raw, boiled, and both) |
| roast_time_scope | בִּשְׁעַת קוּם אֱכֹל (when the raw‑ban binds) |
| roast_fire_directness | צְלִי־אֵשׁ (fire itself, not heat through another) |
| spit_material | שַׁפּוּד שֶׁל רִמּוֹן (why the spit is pomegranate wood) |
| swept_oven_roast | גָּרַף אֶת הַתַּנּוּר (the swept oven against the doubled roasted‑in‑fire) |
| gravy_return | מָרָק שֶׁנָּטַף (the gravy that dripped and returned) |
| one_lamb_nation | קְהַל עֲדַת יִשְׂרָאֵל (the whole nation fulfilling with one lamb) |
| chagigah_overnight | זֶבַח חַג הַפָּסַח (the festival offering under the overnight ban) |
| chagigah_comparison_reach | הִקִּישׁ (how far ben Teima's comparison runs) |
| ben_dortai_reading | צֹאן וּבָקָר (the rejected flock‑and‑herd reading recorded) |
| bone_marrow_scope | עֶצֶם (the bone‑ban with or without marrow) |
| bone_valid_scope | בּוֹ (which lamb keeps the bone‑ban) |
| leftover_lash_reason | נִתָּק לַעֲשֵׂה (why leaving over draws no lashes) |
| carry_between_groups | אֶל־מִחוּץ (carrying the meat from group to group) |
| two_groups_one_lamb | עַל־הַבָּתִּים (one lamb eaten by two groups) |
| leftover_burn_day | עַד־בֹּקֶר עַד־בֹּקֶר (when the leftover burns) |
| burn_day_routes | בֹּקֶר שֵׁנִי (the three recorded routes past the Festival burn) |
| intent_to_leave | מַחְשֶׁבֶת נוֹתָר (intent to leave over as a disqualifier) |
| egypt_only_clauses | פֶּסַח מִצְרַיִם (which clauses were Egypt's alone) |
| second_pesach_includes | כְּכָל־חֻקַּת הַפֶּסַח (the second Passover's include and exclude) |
| pesach_hallel_at_eating | הַשִּׁיר יִהְיֶה לָכֶם (song over the eaten lamb) |
| forgot_essence_offering | שָׁכַח עִיקַּר שַׁבָּת (forgot the very principle of Shabbat — how many offerings) |
| forgot_days_offering | יוֹדֵעַ עִיקַּר שַׁבָּת (knew the principle, forgot the day — how many offerings) |
| forgot_labors_offering | הַיּוֹדֵעַ שֶׁהוּא שַׁבָּת (knew the day, forgot the labors — how many offerings) |
| desert_lost_count | הַמְהַלֵּךְ בַּמִּדְבָּר (lost track of the day in the desert — the protocol) |
| desert_partial_count | יוֹדֵעַ מִקְצָת הַיּוֹם (recalls the count of days since departure) |
| division_source | חִילּוּק מְלָאכוֹת (where the division of labors is written) |
| kindling_singled_out | הַבְעָרָה לְלַאו יָצָאת (why kindling alone is written — the recorded fork) |
| labor_count_39 | אֵלֶּה הַדְּבָרִים (the thirty‑nine from the assembly verse's own letters) |
| composite_liability | חֲבִיצָה וְתַנּוּר (liabilities in one crafted artifact — the census) |
| spin_on_animal | הַטּוֹוֶה עַל גַּבֵּי בְהֵמָה (spinning wool on the animal's back — liable or atypical) |
| feather_three | הַתּוֹלֵשׁ כָּנָף (pluck, snip, pull — which labors ride the wing) |
| carrying_out_source | הוֹצָאָה גּוּפָהּ הֵיכָא כְּתִיבָא (where carrying‑out itself is written) |
| proclamation_day | הַעֲבָרָה-הַעֲבָרָה (was the camp proclamation passed on Shabbat) |
| shofar_voice | וְהַעֲבַרְתָּ שׁוֹפַר (the shofar's passing learned to be a sound) |
| carry_above_ten | לְמַעְלָה מֵעֲשָׂרָה (carrying out above ten handbreadths) |
| carry_manner | כִּלְאַחַר יָד (the manner of carrying — typical or backhanded) |
| skill_not_labor | חָכְמָה וְאֵינָהּ מְלָאכָה (acts that are skill, not labor) |
| four_cubits_source | שְׁבוּ אִישׁ תַּחְתָּיו (where the four cubits are written) |
| two_thousand_source | אַל־יֵצֵא אִישׁ מִמְּקֹמוֹ (where the two thousand cubits are written) |
| boundary_verb_parse | אַל־יֵצֵא (go out is written, not carry out — the ink parse) |
| life_override_source | פִּקּוּחַ נֶפֶשׁ דּוֹחֶה שַׁבָּת (from where does saving a life override Shabbat) |
| rubble_check | בְּדִיקַת הַגַּל (how far into the rubble before stopping) |
| murderer_at_altar | מֵעִם מִזְבְּחִי (taken from the altar to die — or from atop it to save) |
| execution_on_shabbat | אֵין רְצִיחָה דּוֹחָה שַׁבָּת (does execution override Shabbat) |
| meal_count | שָׁלֹשׁ סְעוּדוֹת (how many Shabbat meals) |
| fire_rescue_cap | מַצִּילִין מְזוֹן שָׁלֹשׁ סְעוּדוֹת (how much food is rescued from the fire) |
| rescue_direction | מַצִּילִין לְיוֹם הַכִּפּוּרִים (rescue between holy days — which direction) |
| two_loaves | לֶחֶם מִשְׁנֶה (breaking bread over two loaves) |
| prepare_early | יַשְׁכִּים אָדָם (rising early on the sixth day) |
| preparation_doctrine | וְהֵכִינוּ (which day prepares for which) |
| muktzeh_source | מוּקְצֶה (set‑aside — its source and its warning) |
| animal_rest_scope | בְּהֶמְתֶּךָ (which animals rest — the two-Decalogue comparison) |
| laden_animal | מְחַמֵּר (the purse on the donkey — driving a laden beast) |
| cause_not_do | עֲשִׂיָּה הוּא דְּאָסוּר (doing barred, causing permitted) |
| parent_vs_shabbat | כִּבּוּד אָב וָאֵם (the parent's command against the Shabbat keeping) |
| vessel_rest | שְׁבִיתַת כֵּלִים (must one's vessels rest) |
| yk_shabbat_trimming | קְנִיבַת יָרָק (trimming vegetables when Yom Kippur falls on Shabbat) |
| yk_affliction_warning | שַׁבַּת שַׁבָּתוֹן (the affliction's warning learned by analogy) |
| shabbat_product | מַעֲשֵׂה שַׁבָּת (may the desecration's product be eaten) |
| product_benefit | קֹדֶשׁ הִיא לָכֶם (benefit from the desecration's product) |
| product_unwitting | מְחַלְלֶיהָ (the unwitting worker's product) |
| product_law_grade | דְּאוֹרָיְתָא אוֹ דְּרַבָּנַן (the product ban's grade — Torah or rabbinic) |
| gatherer_doubt | מְקוֹשֵׁשׁ (what Moses did not know about the wood gatherer) |
| circumcision_override_route | אוֹת-בְּרִית (why circumcision overrides Shabbat and phylacteries do not) |
| paschal_dusk | מְשַׁלְשְׁלִין אֶת הַפֶּסַח (lowering the paschal lamb into the oven at dusk) |
| hearth_chamber | בֵּית הַמּוֹקֵד (the Hearth Chamber's fire against the habitations clause) |
| lamp_timing | לֹא מַקְדִּימִין וְלֹא מְאַחֲרִין (the Shabbat lamp neither early nor late) |
| tosefet_fences | שַׁבָּתוֹן שַׁבַּת־קֹדֶשׁ (adding from the weekday at entry and exit) |
| nightfall_license | עִם חֲשֵׁכָה (work that runs by itself started before dark) |
| bonfire_measure | כְּדֵי שֶׁתֶּאֱחֹז הָאוּר (how much of the bonfire must catch before dark) |
| totafot_compartments | לְטֹטָפֹת (how many compartments — and from where) |
| tefillin_head_hides | לְזִכָּרוֹן (the head's four hides in one‑hide housing) |
| tefillin_arm_hides | לְאוֹת (the arm's one hide — one sign outside and in) |
| tefillin_arm_side | יָדְכָה (which arm — the heh‑spelling and its readings) |
| tefillin_positives_census | שְׁמוֹנֶה עֲשֵׂה (how many positive commands ride the four passages) |
| tefillin_material | בְּפִיךָ (what the passages may be written and sewn with) |
| tefillin_placement_height | קִבֹּרֶת (where on the arm — the hand‑word's registers) |
| tefillin_time_shabbat | יָמִים שֶׁהֵן עַצְמָן אוֹת (are Shabbat and festivals tefillin time) |
| women_timebound_engine | הֻקְּשָׁה כָּל הַתּוֹרָה לִתְפִלִּין (the women's‑exemption engine on the mouth clause) |
| severed_letter_test | תִּינוֹק לֹא חָכָם וְלֹא טִפֵּשׁ (the average child as the ink‑validity oracle) |
| matza_first_night | בָּעֶרֶב תֹּאכְלוּ מַצֹּת (the first night's obligation and its era grade) |
| matza_seven_days | שֵׁשֶׁת יָמִים (the six days optional — the singled‑seventh rule) |
| matza_impure_traveler | טָמֵא וְדֶרֶךְ רְחוֹקָה (the lamb‑barred still owe matza and herbs) |
| matza_post_temple | בַּעֲשֵׂה חָדָשׁ (the post-Temple obligation's two recorded routes) |
| matza_guarded | וּשְׁמַרְתֶּם אֶת הַמַּצּוֹת (guarded for‑its‑sake — the offering loaves excluded) |
| matza_guard_stage | לְתִיתָא מִצְוָה (guarding starts at the grain — soaking is a duty) |
| matza_first_fruits | בְּכָל מוֹשְׁבֹתֵיכֶם (first‑fruits wheat excluded from the obligation) |
| matza_dwellings_scope | מוֹשָׁב (the dwellings term — everywhere and past the Temple) |
| tefillin_coming_term | בִּיאָה (the coming term's reward reading) |
| herbs_species | מְרֹרִים (the plural licenses many species — the bounds) |
| herbs_planting | עֲרוּגָה אַחַת (the herb species share one bed — one class) |
| telling_self_view | בַּעֲבוּר זֶה עָשָׂה יְהוָה לִי (every generation views itself as leaving) |
| telling_pointing | זֶה (the this‑word needs pointing — the blind at the telling) |
| telling_lifting | מַגְבִּיהַּ (what is lifted at the naming — and what never) |
| eating_deadline_analogy | בַּלַּיְלָה הַזֶּה (the midnight deadline by the night‑night analogy) |
| watchings_night | לֵיל שִׁמֻּרִים (the guarded night suspends the pairs concern) |
| slaughter_whole_day | בֵּין הָעַרְבַּיִם (ben Beteira's whole‑day slaughter window) |
| lemor_frame | לֵאמֹר (the saying‑frame read as a prohibition marker) |
| permitted_hatred | שׂנַאֲךָ (the lone witness may hate — the unloading verse's reading) |
| era_clause_taking | בֶּעָשׂוֹר לַחֹדֶשׁ הַזֶּה (the tenth‑day taking clause tested for its era) |
| era_clause_examination | לְמִשְׁמֶרֶת עַד אַרְבָּעָה עָשָׂר (the keeping‑until‑the‑fourteenth clause — the four‑day examination's era) |
| era_clause_night_eating | בַּלַּיְלָה הַזֶּה (the eat‑on‑this‑night clause tested for its era) |
| era_clause_arel | וְכׇל עָרֵל לֹא יֹאכַל בּוֹ (the uncircumcised clause tested for its era) |
| era_clause_foreigner | כׇּל בֶּן נֵכָר לֹא יֹאכַל בּוֹ (the foreigner clause (and sojourner‑hireling) tested for its era) |
| era_clause_circumcision_gate | וּמַלְתָּה אֹתוֹ אָז יֹאכַל בּוֹ (the circumcise‑then‑eat gate tested for its era) |
| era_clause_bone | וְעֶצֶם לֹא יִשְׁבְּרוּ בוֹ (the bone clause tested for its era) |
| era_clause_raw | אַל תֹּאכְלוּ מִמֶּנּוּ נָא (the raw‑ban clause tested for its era) |
| era_clause_haste | וַאֲכַלְתֶּם אֹתוֹ בְּחִפָּזוֹן (the haste clause tested for its era) |
| era_clause_leaven_days | הַיּוֹם אַתֶּם יֹצְאִים (the leaven ban's day‑count per era) |
| second_pesach_criterion | כְּכׇל חֻקַּת הַפֶּסַח (the whole‑statute clause — which laws carry to the second Passover) |
| second_pesach_roast | צְלִי אֵשׁ (roast‑with‑fire at the second Passover) |
| second_pesach_carry_out | לֹא תוֹצִיא מִן הַבַּיִת (the carry‑out ban at the second Passover) |
| second_pesach_leaven_seen | בַּל יֵרָאֶה וּבַל יִמָּצֵא (the seen/found leaven bans at the second Passover) |
| second_pesach_leaven_removal | הַשְׁבָּתַת שְׂאוֹר (the leaven‑removal duty at the second Passover) |
| second_pesach_slaughter_over_leaven | לֹא תִשְׁחַט עַל חָמֵץ דַּם זִבְחִי (the slaughter‑over‑leaven ban at the second Passover) |
| second_pesach_individual | יַעֲשׂוּ אֹתוֹ (the second Passover not slaughtered for an individual) |
| second_pesach_shabbat | דּוֹחֶה אֶת הַשַּׁבָּת (the second Passover against the Sabbath) |
| second_pesach_impurity | דּוֹחֶה אֶת הַטּוּמְאָה (the second Passover against impurity) |
| second_pesach_lodging | טָעוּן לִינָה (the lodging requirement at the second Passover) |
| hallel_at_making | הַלֵּל בַּעֲשִׂיָּיתָן (hallel at the making, both eras) |
| impure_pesach_flux_eaters | זָבִין וְזָבוֹת נִדּוֹת וְיוֹלְדוֹת (flux‑bearers who ate of a Passover brought in impurity) |
| impure_pesach_temple_entry | בִּיאַת מִקְדָּשׁ (flux‑bearers who entered at a Passover brought in impurity) |
| impure_pesach_portions | אֵימוּרֵי פֶּסַח (the sacrificial portions' impurity at an impure Passover) |
| impure_pesach_part_camp | מִקְצָת מַחֲנֶה (the sanctuary hall pressed into at an impure Passover) |
| egypt_altars | שְׁלֹשָׁה מִזְבְּחוֹת הָיוּ שָׁם (Egypt's three altars — the lintel and the two doorposts) |
| egypt_portions_fate | שוויסקי (Egypt's portions perhaps roasted whole — no altar needed) |
| egypt_sprinkling | הַזָּאָה בַּאֲגוּדַּת אֵזוֹב (the hyssop‑bundle sprinkling — Egypt's rite alone) |
| mikra_masoret_scope | יֵשׁ אֵם לַמִּקְרָא / לַמָּסוֹרֶת (read‑form vs written‑skeleton authority — the dispute's final scope) |
| chalev_exemplar | בַּחֲלֵב אִמּוֹ (the milk/fat vowel pair and its way‑of‑cooking resolution) |
| sukka_walls_count | בסכת בסכת בסוכות (the booth‑walls count by spellings vs read forms) |
| yireh_counter_exemplar | יִרְאֶה / יֵרָאֶה (the see/be‑seen revocalization — the equal‑forms counter‑exemplar) |
| script_history | כְּתָב אַשּׁוּרִית (did the Torah's script change — the three recorded positions) |
| vav_pillars_witness | וָוֵי הָעַמֻּדִים (the hooks of the pillars — the letter's own name as the script witness) |
| adds_subtracts | כׇּל הַמּוֹסִיף גּוֹרֵעַ (whoever adds subtracts — the letter‑arithmetic exemplars) |
| undecided_census | אֵין לָהֶן הֶכְרֵעַ (the tradition's census of undecidable verses) |
| meshukkadim_parse | מְשֻׁקָּדִים (which noun the almond‑work modifies — undecided) |
| machar_parse | מָחָר (fight tomorrow or stand tomorrow — undecided) |
| young_men_parse | נַעֲרֵי בְּנֵי יִשְׂרָאֵל (the young men's offerings — the indeterminate antecedent) |
| tzevaot_erasure | צְבָאוֹת (is the Hosts‑name erasable — the dispute and its ruling) |
| name_suffix_letters | הַטָּפֵל לַשֵּׁם (prefix and suffix letters around the Name — erasable or sanctified) |
| le_alem_concealment | לְעֹלָם כתיב לְעַלֵּם (the defective forever‑word read as the concealment command) |
| name_compounds | הַלְלוּיָהּ כֵּסְיָהּ יְדִידְיָהּ (which compound words carry the divine Name) |
| verbal_analogy_license | גְּזֵרָה שָׁוָה (a verbal analogy may not be reasoned fresh — received only) |
| first_mention_rule | דִּבְּרָה תוֹרָה כִּלְשׁוֹן בְּנֵי אָדָם (a first mention serves the plain sense and is not counted) |
| song_recitation | וַיֹּאמְרוּ לֵאמֹר (how the Sea Song was recited — the two modes) |
| levites_language | קוֹל קוֹל מִמֹּשֶׁה (the Levites' holy tongue from Moses' voice at Sinai) |
| targum_voice | בְּקוֹלוֹ שֶׁל מֹשֶׁה (the translator may not out‑voice the reader) |
| name_blessing_site | בְּכׇל הַמָּקוֹם אֲשֶׁר אַזְכִּיר אֶת שְׁמִי (where the explicit Name is spoken in the blessing) |
| presence_at_study | אָבוֹא אֵלֶיךָ וּבֵרַכְתִּיךָ (the Presence with even one who studies — the clause's second job) |
| greeting_with_name | שְׁאֵילַת שָׁלוֹם בַּשֵּׁם (greeting a fellow with the Name — instituted) |
| kiddush_wine | זוֹכְרֵהוּ עַל הַיַּיִן (remember the Sabbath over wine — entry and day) |
| kiddush_exodus_mention | זְכִירָה זְכִירָה (the exodus mentioned in kiddush by the remember‑remember link) |
| women_kiddush | זָכוֹר וְשָׁמוֹר (women owe kiddush by Torah law — the keep‑remember pair) |
| women_grace | בְּתֵת ה׳ לָכֶם בָּעֶרֶב בָּשָׂר (women and the Grace — the time‑bound challenge and the open grading) |
| blessing_before_food | וּבֵרַךְ אֶת לַחְמְךָ (the blessing before eating — the three recorded routes) |
| torah_blessing_source | וְאֶתְּנָה לְךָ אֶת לֻחֹת הָאֶבֶן (the Torah‑blessing from the giving‑pair) |
| miracle_blessing_source | בָּרוּךְ ה׳ אֲשֶׁר הִצִּיל (the miracle blessing from Yitro's own words) |
| moses_stone_station | וַיִּקְחוּ אֶבֶן וַיָּשִׂימוּ תַחְתָּיו (the stone Moses sat on — a blessing station in the ink) |
| heal_license | וְרַפֹּא יְרַפֵּא (permission granted to the physician from the doubled verb) |
| temple_mount_conduct | שַׁל נְעָלֶיךָ (the mount's conduct list from remove‑your‑shoe) |
| farewell_formula | לֵךְ לְשָׁלוֹם (go TO peace for the living, IN peace for the dead) |
| ruling_jurisdiction | שָׁלֹשׁ פַּרְסָאוֹת כְּנֶגֶד מַחֲנֵה יִשְׂרָאֵל (the ruling license and the camp‑measured jurisdiction) |
| announced_gift | לָדַעַת כִּי אֲנִי ה׳ מְקַדִּשְׁכֶם (the giver must inform — the Shabbat gift announced) |
| added_soul | שָׁבַת וַיִּנָּפַשׁ (the added soul given and taken — the woe‑cry read) |
| kings_year_head | אֵין מוֹנִין לַמְּלָכִים אֶלָּא מִנִּיסָן (kings' years counted from Nisan — the verse ladder) |
| chain_exodus_rungs | הוּקַם הַמִּשְׁכָּן (the two Exodus rungs of the chronology chain) |
| only_adar_intercalated | אֵין מְעַבְּרִין אֶלָּא אֲדָר (only Adar is intercalated — this one is Nisan and no other) |
| equinox_rule | חַג הָאָסִיף תְּקוּפַת הַשָּׁנָה (the equinox trigger for intercalation — the three arms) |
| year_seam_third | בְּצֵאת הַשָּׁנָה (the year seam at the ingathering — the one‑third growth threshold) |
| month_add_vs_sanctify | כָּזֶה רְאֵה וְקַדֵּשׁ (the month added at need, sanctified only by sight) |
| day_boundary_source | עַד יוֹם הָאֶחָד וְעֶשְׂרִים לַחֹדֶשׁ בָּעָרֶב (the day follows the night — the two derivation arms) |
| calendar_authority | וְשִׁבְעִים מִזִּקְנֵי יִשְׂרָאֵל (every court stands as Moses' court — the unnamed seventy) |
| shekels_year_head | רִאשׁוֹן הוּא לָכֶם לְחׇדְשֵׁי הַשָּׁנָה (the shekels' new year from the head‑of‑months clause) |
| harvest_rest_assignment | בֶּחָרִישׁ וּבַקָּצִיר תִּשְׁבֹּת (the plowing‑and‑harvest rest — sabbatical edges or the omer carve) |
| ninth_av_computation | הוּקַם הַמִּשְׁכָּן (the Ninth of Av computed from the erection date) |
| sequester_source | וַיְכַסֵּהוּ הֶעָנָן שֵׁשֶׁת יָמִים (the sequestering principle — six days before entering the Presence's camp) |
| cloud_entry_contradiction | וַיָּבֹא מֹשֶׁה בְּתוֹךְ הֶעָנָן (could‑not‑enter against came‑into — the two resolutions) |
| cloud_purpose | וַיְכַסֵּהוּ הֶעָנָן (the covering's three recorded purposes) |
| call_before_speech | וַיִּקְרָא אֶל מֹשֶׁה וַיְדַבֵּר (call before speech — the manners and confidentiality rules) |
| giving_date | בְּשִׁשִּׁי בַּחֹדֶשׁ נִיתְּנוּ (the sixth or the seventh of Sivan — the date‑of‑giving dispute) |
| giving_date_agreements | זָכוֹר זָכוֹר (the two agreed pegs — New Moon arrival and Shabbat giving) |
| moses_three_reasonings | שְׁלֹשָׁה דְּבָרִים עָשָׂה מֹשֶׁה מִדַּעְתּוֹ (the three things Moses reasoned himself — day, separation, tablets) |
| ten_crowns | נָטַל עֶשֶׂר עֲטָרוֹת (the erection day's ten firsts) |
| stoning_procedure | סָקוֹל יִסָּקֵל אוֹ יָרֹה יִיָּרֶה (stoning includes pushing — the boundary's double verb) |
| sinai_beast_court | אִם בְּהֵמָה אִם אִישׁ לֹא יִחְיֶה (the boundary's beast tried by twenty‑three) |
| bound_release_rule | בִּמְשֹׁךְ הַיֹּבֵל (a counted matter needs a counted release — the horn and the tents) |
| attributes_covenant | הִנֵּה אָנֹכִי כֹּרֵת בְּרִית (the thirteen attributes' covenant — never returning empty) |
| confession_order | עָוִיתִי פָּשַׁעְתִּי וְחָטָאתִי (the confession's order — the two recorded arms) |
| confession_opener | אָנָּא (the confession opens with please — from Horeb) |
| canon_channel | וְאֶתְּנָה לְךָ אֶת לֻחֹת הָאֶבֶן וְהַתּוֹרָה וְהַמִּצְוָה (the whole canon enumerated from the one giving verse) |
| conversion_immersion | וְקִדַּשְׁתָּם הַיּוֹם וּמָחָר וְכִבְּסוּ שִׂמְלֹתָם (conversion's immersion from Sinai's sanctification) |
| blind_one_eye_appearance | הסומא באחת מעיניו (the blind in one of his eyes, at the appearing) |
| slave_appearance | מי שאין לו אלא אדון אחד (one who has only one Master) |
| repulsive_trade_appearance | המקמץ והמצרף נחשת והבורסי (the gatherer, the copper‑smelter, and the tanner) |
| split_household_appearance | לא ליסקו האידנא חמשה ולמחר חמשה (not five ascend today and five tomorrow) |
| appearance_requirement | ראיית פנים בעזרה (appearing in the courtyard — or with an offering) |
| prosthesis_appearance | רגלים פרט לבעלי קבין (regalim — excluding prosthesis‑wearers) |
| pilgrimage_protection | ולא יחמד איש את ארצך (no man shall covet your land when you go up) |
| sacred_baking_on_festival | לכם ולא לגבוה (for you — and not for the Most High) |
| burn_consecrated_on_festival | אין שורפין קדשים ביום טוב (consecrated things are not burned on the festival) |
| intermediate_days_labor | חולו של מועד שאסור בעשיית מלאכה (the intermediate days barred from labor) |
| tefillin_on_festival | מימים ולא כל ימים (from days — and not all days) |
| harvest_feast_naming | חג הבא בזמן קצירה (the feast that comes at harvest time) |
| chag_meaning | ולא ילין חלב חגי (the fat of My feast shall not remain overnight) |
| leaven_beside_scope | לא תשחט על חמץ (you shall not slaughter over leaven — anyone's) |
| tamid_leaven_ban | זבח המיוחד לי (the offering unique to Me — the daily offering) |
| fat_overnight_window | עד בקר הוא דלא ילין (until morning it may not remain — all night it may) |
| chagigah_overnight | בקר ראשון (the first morning — from the juxtaposed firstfruits) |
| wilderness_sanctification | קדשו בכורות במדבר (were the firstborn sanctified in the wilderness) |
| donkey_redemption_material | אלא בשה (only with a seh — the lamb's own parameters) |
| levite_firstborn_swap | נאמר כסף לדורות ונאמר שה לדורות (silver said for the generations, seh said for the generations) |
| caesarean_consecration | גמר לידה לידה מבכור (birth‑birth derived from the firstborn) |
| tithe_passing_export | עברה עברה מבכור (passing‑passing derived from the firstborn) |
| gift_order_advance | מלאתך ודמעך לא תאחר (your fullness and your outflow you shall not delay) |
| sabbatical_verbs_split | תשמטנה מלקשקש ונטשתה מלסקל (release it — from hoeing; let it lie — from stone‑clearing) |
| uncircumcised_slave_keeping | מקיימין עבדים שאינם מלין (may one keep uncircumcised slaves) |
| resident_stranger_identity | והגר זה גר תושב (and the stranger — this is the resident stranger) |
| idol_name_mention | ושם אלהים אחרים לא תזכירו (the name of other gods you shall not mention) |
| sabbatical_shabbat_error | אין שבת בשביעית (there is no Shabbat in the Sabbatical — the erring court) |
| witch_gender_scope | מכשפה אחד האיש ואחד האשה (the witch — whether man or woman) |
| witch_death_mode | מיתתן במה (their death — by which mode) |
| juxtaposition_validity | וכי מפני שסמכו ענין לו (because they placed the matter beside it?) |
| bestiality_passive | אם אינו ענין לשוכב תניהו ענין לנשכב (if not needed for the lier, apply it to the lain‑with) |
| idol_slaughter_scope | בזובח לעבודת כוכבים הכתוב מדבר (the verse speaks of idol‑service slaughter) |
| idol_service_extension | ריקן העבודות כולן לשם המיוחד (it emptied all the services to the Unique Name) |
| blemished_idol_offering | לא אסרה תורה אלא כעין פנים (the Torah forbade only inside‑style) |
| punished_bow_warning | כי לא תשתחוה לאל אחר (you shall not bow to another god — the warning) |
| bowing_verse_census | שלש השתחואות בעבודת כוכבים למה (three bowings in the idolatry file — why) |
| one_lapse_unification | הכתוב עשאן כולן עבודה אחת (the verse made them all one service) |
| love_fear_worship | והא המן מיראה הוה נעבד (but Haman was worshiped from fear) |
| self_deification_speech | כי פליגי בדיבורא בעלמא (they dispute over mere speech) |
| accepting_as_god | וישתחוו לו ויזבחו לו ויאמרו (they bowed, they sacrificed, they said — chained) |
| joining_names | כל המשתף שם שמים ודבר אחר (whoever joins Heaven's name with another thing) |
| blasphemy_verb | מה אקב לא קבה אל (how shall I curse whom God has not cursed) |
| blasphemy_elohim_referent | אלהים חול או קודש (elohim — profane or sacred) |
| parent_curser_warning | אזהרה מניין (the warning — from where) |
| ruler_curse_gate | בעושה מעשה עמך (one who does the deeds of your people) |
| calf_noahide_source | סרו מהר מן הדרך אשר צויתים (they turned quickly from the way I commanded them) |
| amram_aunt_scope | ויקח עמרם את יוכבד דודתו (and Amram took Jochebed his aunt) |
| gentile_strikes_israelite | וירא כי אין איש ויך את המצרי (he saw there was no man, and struck the Egyptian) |
| raised_hand | למה תכה רעך (why would you strike your fellow) |
| taking_funding | קח לך משלך ויקחו אליך משל צבור (take‑yourself from your own; they‑shall‑take from the public) |
| ark_verbs_harmonized | ועשית לך ארון עץ / ועשו ארון עצי שטים (you‑shall‑make against they‑shall‑make — the ark's two verbs) |
| crown_consonants | כתיב זר וקרינן זיר (written stranger, read crown) |
| staves_prohibitions | לא יזח ולא יסורו (it shall not detach; they shall not be removed) |
| manna_jar_location | אתיא שמה שמה ואתיא דורות דורות (derived there‑there and generations‑generations) |
| beam_taper | מלמעלן כלין והולכין עד כאצבע (tapering above to a fingerbreadth) |
| middle_bar | בנס היה עומד (by miracle it stood) |
| partition_count | והבדילה הפרכת לכם (the curtain shall divide for you) |
| cherub_faces | ומצודדים פניהם כתלמיד הנפטר מרבו (their faces angled, like a student taking leave of his teacher) |
| onyx_boundary | אבני שהם הפסיק הענין (onyx stones — the matter breaks) |
| candelabrum_method_fork | בכללי ופרטי או ברבויי ומיעוטי (by general‑and‑detail or by amplify‑and‑limit) |
| red_line | חוט של סיקרא חוגרו באמצע (a crimson thread girds it at the middle) |
| altar_indispensables | קרן וכבש ויסוד וריבוע מעכבין (corner, ramp, base, and square are indispensable) |
| altar_touch_scope | כל הנוגע במזבח יקדש (whatever touches the altar becomes holy) |
| sanctuary_maneh | מנה של קודש כפול היה (the sanctuary maneh was double) |
| craftsmen_payment | ועשו לי משלי (they shall make Me — from what is Mine) |
| table_promotion | מעלין בקודש ולא מורידין (promote in sanctity, never demote) |
| craft_words | מעשה רקם ומעשה חשב (embroiderer's work and designer's work) |
| plate_state_machine | בנשבר הציץ דכולי עלמא לא פליגי (with the plate broken, none dispute) |
| public_impurity_scope | טומאה הותרה בציבור (impurity permitted for the public — the lone arm) |
| plate_ordeal_use | לרצון ולא לפורענות (for acceptance and not for calamity) |
| attention_afortiori | שלא יסיח דעתו ממנו (that he not divert his attention from it) |
| shoulder_stones | ששה משמותם על האבן האחת (six of their names on the one stone) |
| garment_craft | מעשה ארג ולא מעשה מחט (woven work and not needle‑work) |
| tefillin_slot | שערו היה נראה בין ציץ למצנפת (his hair showed between plate and turban) |
| pan_sounding_ring | והיום היה לה ניאשתיק (and today it had a sounding ring) |
| private_altar_priest | בגדי שרת לשרת בקדש (service garments, to serve in the holy place) |
| unvested_priest | בזמן שבגדיהם עליהם כהונתם עליהם (while their vestments are on them, their priesthood is on them) |
| investiture_week | שבעת ימים ילבשם הכהן תחתיו מבניו (seven days shall the priest‑son wear them) |
| trousers_gap | מכנסים אין כתובין בפרשה (the trousers are not written in the portion) |
| blood_collection | בכהן כשר ובכלי שרת (by a fit priest and in a service vessel) |
| finger_placement | מקרא נדרש לפניו ולא לפני פניו (a verse is expounded on what precedes it, not before that) |
| doubled_it | תרי הוא כתיבי (two "it"s are written) |
| priests_eat_atonement | הכהנים אוכלים ובעלים מתכפרין (the priests eat and the owners are atoned) |
| vestment_personal_use | לא היו ישנים בבגדי קודש (they did not sleep in sacred garments) |
| disposal_sanctity | כשם שניסוכו בקדושה כך שריפתו בקדושה (as its pouring in sanctity, so its burning in sanctity) |
| leftover_excision | מה להלן נותר אף כאן נותר (as there the leftover, so here the leftover) |
| meal_offering_inclusion | לכל מנחתם לרבות מנחת עומר ומנחת הקנאות (every meal offering — including the omer and the jealousy offering) |
| self_ascending_flame | שתהא שלהבת עולה מאיליה (that the flame ascend by itself) |
| perpetual_fire_source | לא תהא אלא בראשו של מזבח החיצון (only on the head of the outer altar) |
| lamp_oil_quota | תן לה מדתה שתהא דולקת מערב עד בקר (give it its measure, to burn from evening to morning) |
| lamps_last | אתו מערב עד בקר ואין דבר אחר (it from evening to morning, and nothing else) |
| incense_first | אין לך דבר שקודם לתמיד של שחר אלא קטרת (nothing precedes the morning daily offering but the incense) |
| tend_burn_order | בבקר בבקר בהיטיבו את הנרות (in the morning, in the morning, when he tends the lamps) |
| daily_lambs_equality | שיהיו שניהן שוין (that the two of them be equal) |
| lambs_sun_position | שנים ליום כנגד היום (two for the day — against the day) |
| dress_wash_order | או בגשתם אל המזבח (or when they approach the altar) |
| unwashed_death | ירחצו מים ולא ימותו (they shall wash with water, that they die not) |
| corner_bloods | מזה בפני עצמו ומזה בפני עצמו (from this by itself and from this by itself) |
| once_tokens | אחת כפרה אחת מכפר (once — one atonement it atones) |
| sela_conversion | עשרים גרה השקל ומתרגמינן עשרין מעין (twenty gera the shekel — and we translate twenty ma'in) |
| anointing_inheritance | כהן גדול בן כהן גדול טעון משיחה (a High Priest son of a High Priest requires anointing) |
| two_bans_one_karet | שני לאוין וכרת אחד חלק חטאת ביניהן (two prohibitions and one karet — the sin‑offering divides) |
| hp_own_flesh | על בשר אדם לא ייסך (on man's flesh it shall not be poured — even his own) |
| eleven_spices | אחד עשר סממנין נאמרו לו למשה בסיני (eleven spices were stated to Moses at Sinai) |
| weighing_protocol | הקדוש ברוך הוא יודע הכרעות (the Holy One knows the tippings) |
| temple_furniture_replica | שלחן כנגד שלחן מנורה כנגד מנורה (a table matching the Table, a candelabrum matching the Candelabrum) |
| candelabrum_lamp_count | של חמשה ושל ששה ושל שמונה (of five, of six, or of eight lamps) |
| human_face_alone | כל הפרצופות מותרין חוץ מפרצוף אדם (all faces are permitted except the human face) |
| four_faces_together | דמות ארבעה פנים בהדי הדדי (the likeness of the four faces together) |
| celestial_making | כגון חמה ולבנה כוכבים ומזלות (such as the sun, the moon, stars and constellations) |
| image_serving_scope | מתחת לרבות שלשול קטן ("under" includes even the tiny worm) |
| moon_diagram_warrant | דמות צורות לבנה היו לו לרבן גמליאל בטבלא ובכותל (Rabban Gamliel had moon‑form diagrams on a tablet and on the wall) |
| seal_ring_states | חותמו בולט… חותמו שוקע (its seal protruding... its seal sunken) |
| forced_worship_setting | הא בצנעא והא בפרהסיא (this one in private, that one in public) |
| oath_clause_assignment | שוא ואזהרתיה מהכא לא תשא את שם ה׳ אלהיך לשוא (vain — and its warning is from here, "you shall not take the name of the LORD your God in vain") |
| vain_false_utterance | שוא ושקר בדיבור אחד נאמרו (vain and false were spoken in one utterance) |
| speech_lash_exception | חוץ מנשבע ומימר ומקלל את חבירו בשם (except the swearer, the exchanger, and one who curses his fellow by the Name) |
| guiltless_clause_split | בית דין של מעלה אין מנקין אותו אבל בית דין של מטה מלקין… (the court above does not clear him, but the court below flogs him and clears him) |
| oath_god_word_ambiguity | אלהי כסף ואלהי זהב ("gods of silver and gods of gold") |
| iniquity_transfer | כשאוחזין מעשה אבותיהם בידיהם (when they grasp their fathers' deeds in their hands) |
| anokhi_denier | זה המבזה דבור שנאמר לו למשה מסיני (this is one who despises the utterance said to Moses at Sinai) |
| covet_folk_scope | לא תחמוד לאינשי בלא דמי משמע להו ("you shall not covet" — to people it means taking without payment) |
| festival_eve_provision | זכרהו מאחר שבא להשכיחו (remember it in the face of another day that comes to make it forgotten) |
| contradicted_capital_witnesses | עדים שהוכחשו בנפש לוקין (witnesses contradicted in a capital case are flogged) |
| theft_utterance_scope | דבר הלמד מענינו (a matter derived from its context) |
| altar_build_method | מביאין מלבן… ומביא סיד וקוניא וזפת וממחה ושופך (they bring a frame... and he brings lime, quicklime and pitch, melts and pours) |
| altar_top_slaughter | וזבחת עליו את עולותיך ואת שלמיך ("and you shall sacrifice upon it your burnt‑offerings and your peace‑offerings") |
| damaged_altar_offerings | מזבח שנפגם כל הקדשים שנשחטו שם פסולין (an altar that was damaged — all offerings slaughtered there are invalid) |
| altar_material_history | אבנים אבנים אבנים שלש פעמים ("stones," "stones," "stones" — three times) |
| three_prayers_source | תפלות אבות תקנום… תפלות כנגד תמידין תקנום (the patriarchs instituted the prayers... the prayers were instituted against the daily offerings) |
| morning_prayer_founder | אברהם תקן תפלת שחרית (Abraham instituted the morning prayer) |
| afternoon_prayer_founder | יצחק תקן תפלת מנחה (Isaac instituted the afternoon prayer) |
| evening_prayer_founder | יעקב תקן תפלת ערבית (Jacob instituted the evening prayer) |
| prayer_time_limits | תמיד של שחר קרב והולך עד חצות (the morning daily offering is brought until midday) |
| heat_of_day_hours | כחם היום הרי שש שעות אמור ("as the heat of the day" — six hours is stated) |
| fixed_prayer_place | אל המקום אשר עמד שם ("to the place where he had stood") |
| missed_prayer_makeup | טעה ולא התפלל מנחה מתפלל ערבית שתים (one who erred and did not pray the afternoon prays the evening prayer twice) |
| shema_evening_first | יליף מברייתו של עולם (learned from the creation of the world) |
| blessed_name_silent | התקינו שיהו אומרים אותו בחשאי (they instituted saying it silently) |
| visited_sarah_status | פקדונות הרי הן כזכרונות (visitings are like remembrances) |
| abram_name_ban | כל הקורא לאברהם אברם עובר בעשה (whoever calls Abraham "Abram" transgresses a positive command) |
| amidah_patriarch_opening | אלהי אברהם אלהי יצחק ואלהי יעקב (God of Abraham, God of Isaac, and God of Jacob) |
| priests_return_blessing | ואברכה מברכיך ("and I will bless those who bless you") |
| shabbat_override_analogies | אות ברית ודורות (the sign, the covenant, and the generations — the three weighed analogies) |
| adult_covenant_challenge | גדול דכתיב ביה ברית (an adult — of whom "covenant" is written) |
| leprosy_override | בשר ואף על פי שיש שם בהרת ("flesh" — even though a bright spot is there) |
| in_between_derivation | אתיא מביניא (it is derived from between them — the common side of adult and minor) |
| dusk_wound_circumciser | ואישתכח דחבורה הוא דעבד וענוש כרת (and it turns out it was a wound he made — and he is liable to excision) |
| suction_requirement | האי אומנא דלא מייץ סכנה הוא ומעברינן ליה (a craftsman who does not suction is a danger, and we remove him) |
| circumciser_fitness | המול לכם כל זכר ("every MALE among you shall be circumcised") |
| circumcision_site | נאמר כאן ערלתו ונאמר להלן ערלתו ("his foreskin" is stated here and "its foreskin" is stated there) |
| mother_exempt | אותו ולא אותה ("him" — and not her) |
| drawn_foreskin | המול ימול אפילו מאה פעמים… את בריתי הפר לרבות את המשוך ("circumcised he shall be circumcised" — even a hundred times... "he broke My covenant" — to include the drawn one) |
| circumcision_cascade | מיד ולדורות (immediately and for the generations) |
| eighth_day_clause | בן שמנת ימים (at eight days old) |
| money_betrothal_source | גמר קיחה קיחה משדה עפרון (taking‑taking is derived from the field of Ephron) |
| taking_as_acquisition | וקיחה איקרי קניין דכתיב השדה אשר קנה אברהם (and taking is called acquisition, as it is written "the field that Abraham acquired") |
| betrothal_amount_floor | בית הלל אומרים בפרוטה ובשוה פרוטה (Beit Hillel say — with a peruta or a peruta's worth) |
| silver_grades | כל כסף קצוב האמור בתורה כסף צורי ושל דבריהם כסף מדינה (every fixed silver stated in the Torah is Tyrian silver, and that of the sages provincial silver) |
| bride_preparation_days | תשב הנערה אתנו ימים או עשור… מאי ימים שנה ("let the maiden remain with us days or ten"... what is "days"? a year) |
| rises_not_descends | עולה עמו ואינה יורדת עמו (she rises with him and does not descend with him) |
| orphan_groom_order | שוכרין לו בית ומציעין לו מטה… ואחר כך משיאין לו אשה (they rent him a house and arrange him a bed... and afterward marry him to a wife) |
| maiden_virgin_definition | אין בתולה אלא נערה ("virgin" means only a maiden) |
| famine_relations_ban | אסור לאדם לשמש מטתו בשני רעבון (it is forbidden to have marital relations in famine years) |
| marital_affliction_token | אם תענה את בנתי ("if you afflict my daughters") |
| levirate_name_meaning | נאמר כאן יקום על שם אחיו ונאמר להלן על שם אחיהם יקראו בנחלתם ("he shall arise on the name of his brother" is said here, and "on the name of their brothers they shall be called in their inheritance" is said there) |
| onan_act_source | ושחת ארצה ("and he destroyed on the ground") |
| er_act_source | וימת גם אתו — אף הוא באותו מיתה מת ("and He killed him TOO" — he too died the same death) |
| procreation_neglect_grade | כל מי שאין עוסק בפריה ורביה כאילו שופך דמים (whoever does not engage in procreation is as one who sheds blood) |
| remarriage_wait | להבחין בין זרעו של ראשון לזרעו של שני (to distinguish the first husband's seed from the second's) |
| union_ban | להיות לך לאלהים ולזרעך אחריך ("to be God to you and to your seed after you") |
| beard_recognition | ויכר יוסף את אחיו והם לא הכרהו ("and Joseph recognized his brothers, and they did not recognize him") |
| covenant_land_exclusion | לאפוקי קיני קניזי וקדמוני (to exclude the Kenite, the Kenizzite, and the Kadmonite) |
| deed_boundary_source | ויקם שדה עפרון אשר במכפלה ("and the field of Ephron which was in Machpelah arose") |
| walking_acquisition | קום התהלך בארץ ("arise, walk the land") |
| ephron_currency_exception | חוץ מן כספו של עפרון (except the silver of Ephron) |
| paternal_brotherhood | אתיא אחוה אחוה מבני יעקב (brotherhood‑brotherhood is derived from the sons of Jacob) |
| cleave_word_inheritance | ידבקו תרוייהו ידבקו כתיב בהו ("they shall cleave" — in both of them "they shall cleave" is written) |
| tribal_double_portion | אפרים ומנשה כראובן ושמעון יהיו לי ("Ephraim and Manasseh shall be to me like Reuben and Simeon") |
| bnei_canon | ובני דן חשים ("and the sons of Dan — Chushim") |
| guarantor_source | אנכי אערבנו מידי תבקשנו ("I will be surety for him — from my hand you shall require him") |
| unconditional_guarantor | תנה אתו על ידי ואני אשיבנו ("give him into my hand and I will return him") |
| slave_property_doctrine | עבד שקנה נכסים עבד למי ונכסים למי (a slave who acquired property — the slave to whom, and the property to whom?) |
| lifetime_gift_deeds | אב שנתן אגטין לבניו בחייו ושיגר זה מעל זה (a father who gave deeds to his sons in his lifetime and sent this one away from that one) |
| kahal_definition | הנני מפרך והרביתך ונתתיך לקהל עמים ("behold, I will make you fruitful and multiply you and make you a congregation of peoples") |
| levi_kahal_exclusion | כל שיש לו אחוזה איקרי קהל וכל שאין לו אחוזה לא איקרי קהל (whoever has a holding is called a congregation, and whoever has no holding is not called a congregation) |
| scepter_license | לא יסור שבט מיהודה — אלו ראשי גליות שבבבל ("the scepter shall not depart from Judah" — these are the exilarchs in Babylon) |
| eulogy_subject_question | הספידא יקרא דחיי הוי או יקרא דשכבי הוי (is the eulogy the honor of the living, or the honor of the dead?) |
| heaven_jurisdiction_token | מחטוא לי ("from sinning against ME") |
| conditional_ban_release | נידוי על תנאי צריך הפרה (a ban on condition requires release) |
| ason_analogy | נאמר אסון בידי אדם ונאמר אסון בידי שמים (calamity is said by the hand of man, and calamity is said by the hand of Heaven) |
| lips_covenant | ברית כרותה לשפתים (a covenant is cut to the lips) |
| idol_annulment_precedent | בית נמרוד הרי היא כעבודת כוכבים שהניחוה עובדיה בשעת שלום (the house of Nimrod is like an idol its worshipers abandoned in peacetime) |
| adds_subtracts_rule | כל המוסיף גורע (whoever adds, subtracts) |
| exile_half_atonement | נע ונד… וישב בארץ נוד ("wandering and roaming"... "and he dwelt in the land of Nod") |
| doubled_condition_form | אם תיטיב… ואם לא תיטיב ("if you do well... and if you do not do well") |
| abraham_names_exception | כל שמות האמורים בתורה באברהם קדש חוץ מזה שהוא חול (all the Names said of Abraham in the Torah are holy, except this one, which is profane) |
| lot_names_exception | כל שמות האמורים בלוט חול חוץ מזה שהוא קדש (all the Names said in the Lot passage are profane, except this one, which is holy) |
| no_is_oath | לאו שבועה הן שבועה ("no" is an oath, and "yes" is an oath) |
| oath_by_the_name | ואשביעך בה׳ אלהי השמים ("and I will make you swear by the LORD, God of heaven") |
| kedorlaomer_layout | בשתי תיבות פסיק להו בשני שיטין לא פסיק להו (in two words it may be split; in two lines it may not be split) |
| scribes_adornment | עיטור סופרים — אחר תעבורו (the scribes' adornment — "afterward you shall pass on") |
| operand_order_law | ובאת אל התבה אתה ובניך… צא מן התבה אתה ואשתך ("and you shall come into the ark, you and your sons..." — "go out of the ark, you and your wife") |
| found_found_chain | למדנו מציאה ממציאה ומציאה מחיפוש (we learned finding from finding, and finding from searching) |
| rivers_below_euphrates | כל הנהרות למטה משלש נהרות ושלש נהרות למטה מפרת (all the rivers are below the three rivers, and the three rivers are below the Euphrates) |
| clean_language_canon | עקם הכתוב שמנה אותיות (the verse bent eight letters) |
| notarikon_license | אב המון ("father of a multitude") |
| detached_blade | ויקח את המאכלת לשחט ("and he took the knife to slay") |
| standing_oath_bar | אם תשקר לי ולניני ולנכדי ("if you deal falsely with me, with my offspring, or with my posterity") |
| fitting_slaughter | גמר מטבח טבח והכן (derived from "slaughter a slaughtering and prepare") |
| consumed_robbery | קשה גזל הנאכל (consumed robbery is hard) |
| sinew_subject_scope | על כן לא יאכלו בני ישראל כתיב ("therefore the CHILDREN OF ISRAEL shall not eat" is what is written) |
| divination_paradigm | כל נחש שאינו כאליעזר עבד אברהם (any divination that is not like that of Eliezer, Abraham's servant) |
| three_time_chazakah | והוא דאיתחזק תלתא זימני (and that is when it is established three times) |
| kid_definition | וישלח יהודה את גדי העזים ("and Judah sent the kid of the goats") |
| bird_wing_tokens | כל צפור כל כנף ("every bird, every wing") |
| day_old_ram | ואילי צאנך לא אכלתי ("and the rams of your flock I have not eaten") |
| sea_kilayim | אתיא למינהו למינהו מיבשה (it is derived by its‑kind from its‑kind, from the dry land) |
| strip_of_benjamin | רצועה היתה יוצאה מחלקו של יהודה ונכנסת בחלקו של בנימין (a strip went out of Judah's portion and entered Benjamin's portion) |
| tunic_atonement | כתונת מכפרת על שפיכות דם (the tunic atones for bloodshed) |
| offering_vessel_source | וישלח אברהם את ידו ויקח את המאכלת ("and Abraham stretched out his hand and took the knife") |
| outside_slaughter_source | ויבן נח מזבח לה׳ ("and Noah built an altar to the LORD") |
| private_altar_species | ויקח מכל הבהמה הטהרה ומכל העוף הטהר ("and he took of every clean beast and of every clean fowl") |
| self_presenting_animals | והבאים זכר ונקבה — הבאין מאיליהן ("and those that came, male and female" — they came of themselves) |
| noahide_peace_offerings | והבל הביא גם הוא מבכרות צאנו ומחלבהן ("and Abel brought, he too, of the firstborn of his flock and of their fats") |
| priesthood_transfer | ביקש הקב״ה להוציא כהונה משם (the Holy One sought to bring the priesthood from Shem) |
| priest_seed_excluded | הוא כהן ואין זרעו כהן (HE is a priest — and his seed are not priests) |
| pregnancy_recognition | ויהי כמשלש חדשים ("and it came to pass, about three months later") |
| returned_hand | ויהי בלדתה ויתן יד ("and it came to pass in her birthing, that he put out a hand") |
| nose_firstborn_law | כל אשר נשמת רוח חיים באפיו ("all in whose nostrils was the breath of the spirit of life") |
| nose_corpse_law | לענין חיותא דכולי עלמא באפיה הוא (for the matter of life, all agree — it is in the nostrils) |
| sex_determination_ledger | תלה הזכרים בנקבות ונקבות בזכרים (he hung the males on the females and the females on the males) |
| salt_pillar_purity | מת מטמא ואין נציב מלח מטמא (a corpse defiles, and a pillar of salt does not defile) |
| fetus_damages_class | עם הדומה לחמור (a people like the donkey) |
| miscarriage_form_rule | יצירה יצירה (forming‑forming — the verbal analogy on the forming verb) |
| formed_skin_rule | עור ניתן רק לנוצר (skin is given only to the formed) |
| self_injury_ban | אך את דמכם לנפשתיכם אדרש ("but your own blood, of your souls, I will require") |
| self_affliction_limit | ויהי האדם לנפש חיה — החיה נפש שנתתי בך ("and the man became a living soul" — keep alive the soul I gave you) |
| travelers_ruse | ירחיב לו את הדרך כדרך שעשה יעקב אבינו לעשו (let him widen the road for him, as our father Jacob did to Esau) |
| famine_scatter | רעב בעיר פזר רגליך (famine in the city — scatter your feet) |
| road_engrossment_ban | אל תתעסקו בדבר הלכה שמא תרגזו עליכם הדרך (do not engross yourselves in a matter of law, lest the road rage upon you) |
| miracle_reliance_ban | אל יעמוד אדם במקום סכנה לומר שעושין לו נס (let a man never stand in a place of danger saying a miracle will be done for him) |
| host_refusal_ladder | מסרבין לקטן ואין מסרבין לגדול (one refuses the lesser, and one does not refuse the greater) |
| say_little_do_much | צדיקים אומרים מעט ועושים הרבה (the righteous say little and do much) |
| honor_your_wife | אין ברכה מצויה בתוך ביתו של אדם אלא בשביל אשתו (blessing is found in a man's house only for his wife's sake) |
| escort_duty | מלמד שנעשה הקב״ה שושבין לאדם הראשון (this teaches that the Holy One became best man to the first man) |
| riding_order | ותלכנה אחרי האיש — ולא לפני האיש ("and they went AFTER the man" — and not before the man) |
| praise_in_presence | מקצת שבחו של אדם אומרים בפניו וכולו שלא בפניו (part of a man's praise is said to his face, and all of it not to his face) |
| dreams_follow_mouth | כל החלומות הולכים אחר הפה (all dreams follow the mouth) |
| satiety_display_ban | למה תתראו ("why do you show yourselves?") |
| bowing_taxonomy | השתחואה זו פשוט ידים ורגלים (prostration — that is the spreading of hands and feet) |
| paid_keeper_standard | הייתי ביום אכלני חרב וקרח בלילה ("by day the heat consumed me, and the frost by night") |
| six_seasons | חצי תשרי מרחשון וחצי כסליו זרע (half Tishrei, Marcheshvan, and half Kislev — seedtime) |
| lodging_loyalty | אל המקום אשר היה שם אהלה בתחלה ("to the place where his tent had been at first") |
| nakedness_bars_shema | וערות אביהם לא ראו ("and their father's nakedness they did not see") |
| dread_grant_condition | ומוראכם וחתכם — כל זמן שהתינוק חי ("and the dread of you" — all the while the infant lives) |
| hair_plaiting_building | שבנאה הקב״ה לחוה — קליעת שער בשבת משום בונה (the Holy One built Eve — hair‑plaiting on Shabbat is liable as building) |
| imitatio_ladder | להלך אחר מדותיו של הקב״ה (to walk after the attributes of the Holy One) |
| shaming_furnace | נוח לו לאדם שיפיל עצמו לתוך כבשן האש (better for a man to throw himself into a fiery furnace) |
| hospitality_rank | גדולה הכנסת אורחין מהקבלת פני שכינה (hospitality is greater than receiving the face of the Presence) |
| mourning_duration | ויעש לאביו אבל שבעת ימים ("he made for his father a mourning of seven days") |
| pray_for_fellow_first | כל המבקש רחמים על חבירו והוא צריך לאותו דבר (whoever asks mercy for his fellow while needing that same thing) |
| invoking_heaven | המוסר דין על חבירו הוא נענש תחילה (who hands his fellow to Heaven''s judgment is punished first) |
| zealous_timing | זריזין מקדימין למצות (the zealous are early to commandments) |
| forgiveness_ask_limit | אל יבקש ממנו יותר משלש פעמים (ask of him no more than three times) |
| premourner_exemption | כיון שמוטל עליו לקוברו כמוטל לפניו דמי (since the burial lies upon him, it is as if the dead lies before him) |
| salt_pillar_blessing | ותהי נציב מלח — ברוך דיין האמת ("and she became a pillar of salt" — Blessed... the true Judge) |
| parting_from_dead | ואתה תבוא אל אבתיך בשלום ("and you shall come to your fathers in peace") |
| consolation_formula | המחזיקים בבריתו של אברהם אבינו (who hold the covenant of Abraham our father) |
| charity_cap | המבזבז אל יבזבז יותר מחומש (the spender may not spend more than a fifth) |
| blessing_regime_table | במקדש ברכה אחת (in the Temple one blessing) |
| temple_service_blessing | ברכו את העם ברכה אחת (they blessed the people one blessing) |
| wave_required_list | אלו טעונין תנופה ואין טעונין הגשה (these require waving and do not require presentation) |
| onen_priest_split | כהן גדול מקריב אונן ולא אוכל (the high priest offers as an acute mourner and does not eat) |
| onen_pesach_evening | אונן טובל ואוכל את פסחו לערב (the acute mourner immerses and eats his pesach at evening) |
| nazir_wine_measure | עד שישתה רביעית יין (until he drinks a quarter‑log of wine) |
| burning_execution_mode | ומדליק את הפתילה וזורקה לתוך פיו (he lights the wick and throws it into his mouth) |
| sign_correlations | כל שיש לו קשקשת יש לו סנפיר (whatever has a scale has a fin) |
| koy_class | וטעון שחיטה כזה וכזה (and it requires slaughter like this one and like that one) |
| locust_blessing | על הגובאי אומר שהכל (on the locust one says the shehakol blessing) |
| eight_have_hides | שמנה שרצים האמורים בתורה החובל בהן חייב (the eight swarmers said in the Torah — the wounder of them is liable) |
| dietary_lash_layer | והאוכל נבלות וטרפות שקצים ורמשים (and the eater of carcasses, terefot, detestables and swarmers) |
| chargol_egg_cure | יוצאין בביצת החרגול (one may go out with the chargol‑locust''s egg) |
| thigh_bone_grid | קולית נבלה וקולית השרץ הנוגע בהן סתומים טהורים (the carcass''s and the swarmer''s thigh‑bone — touching them sealed, pure) |
| third_loaf_yitma | אינו אומר טמא אלא יטמא (it does not say impure but shall‑render‑impure) |
| separated_piece_disputes | כזית בשר הפורש מאבר מן החי (an olive of flesh parting from the limb of the living) |
| cauldron_rim_testimony | מוסף היורה של שולקי זיתים (the rim‑addition of the olive‑cookers'' cauldron) |
| temple_swarmer_removal | שרץ שנמצא במקדש (a swarmer found in the Temple) |
| adding_impurity_practice | לא נמנעו מלשרוף את הבשר (they never refrained from burning the flesh together) |
| intent_gate_mishnah | עד שיתכוון ויתן (until one intends and gives) |
| olive_jar_piercing | חבית של זיתים מגלגלים (a jar of pickled olives) |
| eve_of_eighty_one | אור לשמונים ואחד (the eve of the eighty‑first) |
| eve81_in_leniency_list | מקולי בית שמאי (of Beth Shammai's leniencies) |
| one_offering_many_births | קרבן אחד על נגעים הרבה (one offering for many) |
| dove_or_turtledove_rank | ובן יונה או תר (a young pigeon or a turtledove) |
| miscarried_forms_grid | המפלת כמין (the one who miscarries a form) |
| caesarean_status | יוצא דופן (the wall‑emerged) |
| impure_ate_holy_lash | הטמא שאכל את הקדש (the impure who ate the holy) |
| benefactor_brings_kinim | קיני יולדות (the birthing mothers' bird‑pairs) |
| leper_purity_blood | דם טהרה של מצורעת (the leprous woman's purity blood) |
| doubtful_androgynous_shabbat | ספק ואנדרוגינוס (the doubtful and the androgynous) |
| milah_day_table | נמול לשמונה לתשעה (circumcised at eight, at nine) |
| milah_daylight_gate | עד שתנץ החמה (until the sun rises) |
| foreskin_name_scope | שאין הערלה קרויה אלא לשם הגוים (the foreskin named for the nations) |
| marks_two_that_are_four | מראות נגעים שנים שהם ארבעה (mark shades: two that are four) |
| dim_priest_dark_house | כהן הסומא באחת מעיניו (the priest blind in one eye) |
| yellow_hair_turned_dispute | שער צהוב דק (thin yellow hair) |
| akavya_four_things | שער הפקודה (the returning hair) |
| festival_mark_exam | רואין את הנגעים להקל (marks examined to be lenient) |
| doubtful_mark_nazirite | תגלחת הנגע דוחה (the mark's shave overrides) |
| seven_ways_zav_exam | בשבעה דרכים בודקין את הזב (in seven ways they examine the zav) |
| quarantine_decision_deltas | אין בין מצורע מוסגר למוחלט (between quarantined and decided) |
| bird_release_geography | אל מחוץ לעיר אל פני השדה (outside the city, over the field) |
| oil_on_blood_place | על מקום דם האשם (on the place of the asham's blood) |
| leper_four_species_withhold | ארבעה שבמצורע מעכבין (the leper's four withhold) |
| log_and_asham_waved | לג שמן של מצורע ואשמו (the leper's log and his asham) |
| asham_metzora_waving_grid | טעון סמיכה ותנופה חי (laying and live waving) |
| quarter_log_water_leper | רביעית מים למצורע (a quarter‑log of water for the leper) |
| log_per_minchah_dispute | למנחה ולג שמן (for a minchah and a log of oil) |
| asham_metzora_regime | אשם מצורע שחיטתן בצפון (the leper's asham in the north) |
| leper_offering_by_vower | קרבנו של מצורע זה עלי (this leper's offering is on me) |
| birds_then_remarked | הביא צפריו ונתנגע (brought his birds and was marked) |
| nicanor_station_shared | מטהרין את המצורעים (they purify the lepers) |
| festival_shave_list | ואלו מגלחין במועד (these shave on the festival) |
| leper_days_nazir_count | ימי הסגרו של מצורע עולין (the quarantine days count) |
| shave_sunset_offerings | מצורע טהרתו תלויה בתגלחתו (his purity hangs on his shave) |
| leper_birds_any_amount | צפרי מצורע (the leper's birds) |
| whole_day_leper_purification | ולטהרת המצורע (and for the leper's purification) |
| kenega_humility_row | כנגע נראה לי בבית (something like a mark appears to me) |
| lintel_quarantine_station | עומד על פתח הבית ומסגיר (stands at the door and shuts) |
| house_spread_grades | והחוזר בבתים כשני גריסין (the returning in houses: two beans) |
| inner_house_asymmetry | מטמאות בבית החיצון (defile in the inner house) |
| blood_not_stain | דם ולא כתם (blood and not a stain) |
| bridal_chair_midras | כסא של כלה (the bridal chair) |
| living_greater_than_dead | מרובה טומאת החיים (greater is the living's impurity) |
| childs_wagon_midras | עגלה של קטן (the child's wagon) |
| garments_midras_ladder | בגדי עם הארץ מדרס (garments as midras by grade) |
| court_partial_uprooting | לבטל מקצת ולקים מקצת (to void a part and keep a part) |
| idol_carried_like_niddah | תזרם כמו דוה (cast them away like a menstruous thing) |
| third_day_discharge_sinai | היו נכונים לשלשת ימים (be ready for three days) |
| day_watcher_immersion_hour | שומרת יום כנגד יום לא תטבל (the day‑watcher shall not immerse) |
| substitute_wife_condition | Substitute wife condition — a query row of the the Day of Atonement service docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| unequal_goats_validity | Unequal goats validity — a query row of the the Day of Atonement service docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| two_goats_indispensable | Two goats indispensable — a query row of the the Day of Atonement service docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| goat_died_after_lottery | Goat died after lottery — a query row of the the Day of Atonement service docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| blood_spilled_goat_link | Blood spilled goat link — a query row of the the Day of Atonement service docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| first_confession_formula | First confession formula — a query row of the the Day of Atonement service docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| second_confession_formula | Second confession formula — a query row of the the Day of Atonement service docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| third_confession_formula | Third confession formula — a query row of the the Day of Atonement service docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| bull_blood_holding | Bull blood holding — a query row of the the Day of Atonement service docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| coal_pan_today_vs_daily | Coal pan today vs daily — a query row of the the Day of Atonement service docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| sprinkle_geometry_count | Sprinkle geometry count — a query row of the the Day of Atonement service docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| inner_altar_corner_order | Inner altar corner order — a query row of the the Day of Atonement service docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| dispatcher_clothes_window | Dispatcher clothes window — a query row of the the Day of Atonement service docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| burner_clothes_window | Burner clothes window — a query row of the the Day of Atonement service docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| goat_defiles_dispatcher_not_itself | Goat defiles dispatcher not itself — a query row of the the Day of Atonement service docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| innermost_entry_gradient | Innermost entry gradient — a query row of the the Day of Atonement service docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| yk_reading_protocol | Yk reading protocol — a query row of the the Day of Atonement service docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| incense_start_warning | Incense start warning — a query row of the the Day of Atonement service docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| day_atones_fellow_sins | Day atones fellow sins — a query row of the the day's atonement docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| knowledge_end_only_route | Knowledge end only route — a query row of the the day's atonement docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| all_other_transgressions_route | All other transgressions route — a query row of the the day's atonement docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| karet_census_count | Karet census count — a query row of the the day's atonement docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| lashes_discharge_karet | Lashes discharge karet — a query row of the the day's atonement docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| dispatched_goat_offered_outside | Dispatched goat offered outside — a query row of the outside slaughter docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| unfit_animal_offered_outside | Unfit animal offered outside — a query row of the outside slaughter docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| dispatched_goat_benefit | Dispatched goat benefit — a query row of the outside slaughter docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| betrothal_by_banned_fruit | Betrothal by banned fruit — a query row of the outside slaughter docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| covering_blood_on_festival | Covering blood on festival — a query row of the outside slaughter docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| festival_cover_in_leniency_list | Festival cover in leniency list — a query row of the outside slaughter docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| beast_partner_court_size | Beast partner court size — a query row of the the court's death penalties docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| burning_procedure | Burning procedure — a query row of the the court's death penalties docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| strangulation_procedure | Strangulation procedure — a query row of the the court's death penalties docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| stoned_list_membership | Stoned list membership — a query row of the the court's death penalties docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| mother_double_count | Mother double count — a query row of the the court's death penalties docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| why_the_beast_dies | Why the beast dies — a query row of the the court's death penalties docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| molech_partial_acts | Molech partial acts — a query row of the the court's death penalties docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| woman_and_daughter_scope | Woman and daughter scope — a query row of the the court's death penalties docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| curser_vs_striker_after_death | Curser vs striker after death — a query row of the the court's death penalties docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| mother_in_law_name_count | Mother in law name count — a query row of the the court's death penalties docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| molech_verse_aramean_rendering | Molech verse aramean rendering — a query row of the the court's death penalties docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| gentile_suspicion_triad | Gentile suspicion triad — a query row of the the court's death penalties docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| fifteen_women_rivals | Fifteen women rivals — a query row of the the levirate docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| two_brothers_two_sisters | Two brothers two sisters — a query row of the the levirate docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| marrying_raped_womans_kin | Marrying raped womans kin — a query row of the the levirate docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| rivals_to_the_brothers | Rivals to the brothers — a query row of the the levirate docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| betrothing_woman_and_daughter_as_one | Betrothing woman and daughter as one — a query row of the the levirate docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| koy_mixture_status | Koy mixture status — a query row of the the levirate docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| double_sexed_male_duties | Double sexed male duties — a query row of the the levirate docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| vow_opened_by_our_verses | Vow opened by our verses — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| judge_reveals_split_vote | Judge reveals split vote — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| wage_collection_windows | Wage collection windows — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| unclaimed_wage_violation | Unclaimed wage violation — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| lender_stumbling_block | Lender stumbling block — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| wage_paid_in_kind_refused | Wage paid in kind refused — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| five_fifths_census | Five fifths census — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| oath_by_substitute_names | Oath by substitute names — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| amulet_conduct_class | Amulet conduct class — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| women_and_the_razor_bans | Women and the razor bans — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| father_mother_precedence | Father mother precedence — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| deliberate_as_error_census | Deliberate as error census — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| who_is_the_maidservant | Who is the maidservant — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| carcass_eater_lashes | Carcass eater lashes — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| gash_and_corner_multipliers | Gash and corner multipliers — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| tattoo_partial_acts | Tattoo partial acts — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| repeat_warning_multiplier | Repeat warning multiplier — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| one_furrow_ban_count | One furrow ban count — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| flogging_reader_verses | Flogging reader verses — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| ox_or_donkey_scope | Ox or donkey scope — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| maidservant_asham_in_table | Maidservant asham in table — a query row of the holy shall you be docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| basket_under_the_vine | Basket under the vine — a query row of the the poor gifts docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| fourth_year_vineyard_houses | Fourth year vineyard houses — a query row of the the poor gifts docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| all_small_clusters_vineyard | All small clusters vineyard — a query row of the the poor gifts docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| renunciation_to_poor_only | Renunciation to poor only — a query row of the the poor gifts docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| fourth_year_in_leniency_list | Fourth year in leniency list — a query row of the the poor gifts docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| peah_tithe_implication | Peah tithe implication — a query row of the the poor gifts docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| gentile_fourth_year | Gentile fourth year — a query row of the the poor gifts docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| orlah_lashes_on_juice | Orlah lashes on juice — a query row of the the poor gifts docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| orlah_kilayim_combination | Orlah kilayim combination — a query row of the the poor gifts docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| sukkah_covering_class | Sukkah covering class — a query row of the the poor gifts docket (round 44; the Hebrew of the row not carried, the stub cleared 2026-09-05) |
| priestess_defiles_for_dead | בְּנוֹת אַהֲרֹן מִטַּמְּאוֹת (the daughters of Aaron defile — the women exempt from the ban — round 45, the Emor docket) |
| gash_count_liability | שְׂרִיטָה אַחַת עַל חֲמִשָּׁה מֵתִים (one gash for five dead — the liability count — round 45, the Emor docket) |
| baldness_on_head_liable | קָרְחָה בְרֹאשׁוֹ (baldness on his head — the whole head — round 45, the Emor docket) |
| defiling_all_day_unwarned | מִטַּמֵּא לְמֵתִים כָּל הַיּוֹם (defiling for the dead all day, unwarned — round 45, the Emor docket) |
| defiling_all_day_warned_each | אַל תִּטַּמֵּא אַל תִּטַּמֵּא ("do not defile, do not defile" — warned each time — round 45, the Emor docket) |
| priest_in_cemetery_furrow | כֹּהֵן וְנָזִיר בְּבֵית הַטֻּמְאָה (a priest and a nazirite in the house of impurity — round 45, the Emor docket) |
| lost_object_in_cemetery | אֲבֵדָה בְּבֵית הַקְּבָרוֹת (a lost object in the cemetery — round 45, the Emor docket) |
| father_orders_defilement | אָמַר לוֹ אָבִיו הִטַּמֵּא (his father said to him "defile yourself" — round 45, the Emor docket) |
| high_priest_follows_bier | הֵן נִכְסִין וְהוּא נִגְלֶה (they hidden and he revealed — the high priest at a funeral — round 45, the Emor docket) |
| high_priest_levirate | חוֹלֵץ וְלֹא מְיַבֵּם (he releases but does not marry the levirate widow — round 45, the Emor docket) |
| many_garmented_priest_rules | מְרֻבֶּה בְגָדִים (the many‑garmented high priest — his rules — round 45, the Emor docket) |
| high_priest_widow_from_betrothal | אַלְמָנָה מִן הָאֵרוּסִין (a widow from betrothal — round 45, the Emor docket) |
| high_priest_bogeret | בּוֹגֶרֶת (the adult woman for the high priest — round 45, the Emor docket) |
| betrothed_widow_then_appointed | אֵרֵס אֶת הָאַלְמָנָה וְנִתְמַנָּה (betrothed the widow and was appointed high priest — round 45, the Emor docket) |
| yevamah_maamar_then_appointed | שׁוֹמֶרֶת יָבָם שֶׁעָשָׂה בָהּ מַאֲמָר (the levirate widow after the levirate betrothal — round 45, the Emor docket) |
| zonah_definition | אֵין זוֹנָה אֶלָּא (the zonah defined — round 45, the Emor docket) |
| husband_returned_after_second_betrothal | וְאַחַר כָּךְ בָּא בַעְלָהּ (and afterwards her husband came back — round 45, the Emor docket) |
| widow_and_divorcee_lashes | אַלְמָנָה וּגְרוּשָׁה (a widow who is also a divorcee — the lashes count — round 45, the Emor docket) |
| divorcee_and_chalutzah_lashes | גְּרוּשָׁה וַחֲלוּצָה (a divorcee who is also a released widow — the lashes count — round 45, the Emor docket) |
| widow_to_high_priest_war | אַלְמָנָה לְכֹהֵן גָּדוֹל (a widow married to a high priest — the war return — round 45, the Emor docket) |
| zomemim_son_of_divorcee | בֶּן גְּרוּשָׁה אוֹ בֶן חֲלוּצָה ("a son of a divorcee or of a released widow" — the perjured — round 45, the Emor docket) |
| priests_daughter_partner_and_zomemim | זוֹמְמֵי בַת כֹּהֵן וּבוֹעֲלָהּ (the priest's daughter's perjured witnesses and her partner — round 45, the Emor docket) |
| giben_definition | גִּבֵּן הָאָמוּר בַּתּוֹרָה (the giben of the Torah — defined — round 45, the Emor docket) |
| kereach_priest | הַקֵּרֵחַ פָּסוּל (the bald priest unfit — round 45, the Emor docket) |
| meroach_ashekh_definition | מְרוֹחַ אָשֶׁךְ הָאָמוּר בַּתּוֹרָה (the crushed‑testicle blemish of the Torah — defined — round 45, the Emor docket) |
| teeth_removed_priest | שֶׁנִּטְּלוּ שִׁנָּיו (whose teeth were removed — round 45, the Emor docket) |
| cut_wart_in_temple_sabbath | חוֹתְכִין יַבֶּלֶת בַּמִּקְדָּשׁ (cutting a wart in the Temple on the Sabbath — round 45, the Emor docket) |
| priests_terumah_entry_time | מִשָּׁעָה שֶׁהַכֹּהֲנִים נִכְנָסִים לֶאֱכֹל בִּתְרוּמָתָן (from when the priests enter to eat their terumah — round 45, the Emor docket) |
| onen_mechusar_kippurim_terumah | הָאוֹנֵן וּמְחֻסַּר כִּפּוּרִים (the onen and the one lacking atonement — terumah or kodesh — round 45, the Emor docket) |
| betrothed_time_arrived_unmarried | הִגִּיעַ זְמָן וְלֹא נִשָּׂאוּ (the time arrived and they did not marry — round 45, the Emor docket) |
| terumah_portion_for_betrothed | מֶחֱצָה חֻלִּין וּמֶחֱצָה תְרוּמָה (half common and half terumah — the portion — round 45, the Emor docket) |
| yavam_feeds_terumah | הַיָּבָם אֵינוֹ מַאֲכִיל בַּתְּרוּמָה (the levir does not feed terumah — round 45, the Emor docket) |
| betrothed_eats_terumah_when | עַד שֶׁתִּכָּנֵס לַחֻפָּה (until she enters the canopy — when the betrothed eats — round 45, the Emor docket) |
| day_old_son_terumah | תִּינוֹק בֶּן יוֹם אֶחָד (a day‑old boy — feeds and disqualifies — round 45, the Emor docket) |
| forbidden_union_from_betrothal_eats | מִן הָאֵרוּסִין לֹא יֹאכְלוּ בַתְּרוּמָה (from betrothal they do not eat terumah — the forbidden unions — round 45, the Emor docket) |
| widowed_from_forbidden_marriage | נִתְאַרְמְלוּ אוֹ נִתְגָּרְשׁוּ (widowed or divorced from the forbidden union — round 45, the Emor docket) |
| wife_brought_slaves_to_priest | הִכְנִיסָה לוֹ עֲבָדִים (she brought him slaves — the priest's wife — round 45, the Emor docket) |
| priests_daughter_brought_slaves_to_israelite | בַת כֹּהֵן שֶׁנִּסֵּת לְיִשְׂרָאֵל (a priest's daughter married to an Israelite — her slaves — round 45, the Emor docket) |
| rapist_seducer_fool_effect | הָאוֹנֵס וְהַמְפַתֶּה וְהַשּׁוֹטֶה (the rapist, the seducer, and the fool — their effect — round 45, the Emor docket) |
| slave_disqualifies_by | הָעֶבֶד פּוֹסֵל מִשּׁוּם בִּיאָה (the slave disqualifies by intercourse — round 45, the Emor docket) |
| mamzer_grandson_effect | מַמְזֵר פּוֹסֵל וּמַאֲכִיל (the mamzer disqualifies and feeds — round 45, the Emor docket) |
| israelite_woman_to_priest_widowed_with_son | מֵת וְלָהּ הֵימֶנּוּ בֵן (he died and she has a son by him — the Israelite woman — round 45, the Emor docket) |
| priests_daughter_son_by_israelite_died | וְשָׁבָה אֶל בֵּית אָבִיהָ (and she returns to her father's house — round 45, the Emor docket) |
| leavened_terumah_passover_in_error | תְּרוּמַת חָמֵץ בְּפֶסַח בְּשׁוֹגֵג (leavened terumah on Passover in error — round 45, the Emor docket) |
| leavened_terumah_passover_deliberate | תְּרוּמַת חָמֵץ בְּפֶסַח בְּמֵזִיד (leavened terumah on Passover deliberately — round 45, the Emor docket) |
| fifth_on_gentiles_terumah | תְּרוּמַת הַנָּכְרִי (the gentile's terumah — the fifth — round 45, the Emor docket) |
| restitution_kind | מְשַׁלְּמִין מִמִּין עַל מִינוֹ (paying kind for kind — the restitution — round 45, the Emor docket) |
| tevel_eating_measure | כַּמָּה יֹאכַל מִן הַטֶּבֶל (how much untithed produce to be liable — round 45, the Emor docket) |
| uncircumcised_eats_terumah | עָרֵל אֵינוֹ אוֹכֵל בַּתְּרוּמָה (the uncircumcised does not eat terumah — round 45, the Emor docket) |
| gentile_shekels | הַנָּכְרִי שֶׁשָּׁקַל (the gentile who gave shekels — round 45, the Emor docket) |
| gentile_vows_and_freewill | נְדָרִים וּנְדָבוֹת מְקַבְּלִין מִיָּדָן (vows and freewill offerings accepted from them — round 45, the Emor docket) |
| consecrated_property_altar_fit_items | דְּבָרִים רְאוּיִין עַל גַּבֵּי הַמִּזְבֵּחַ (things fit for the altar among consecrated property — round 45, the Emor docket) |
| gentile_olah_from_abroad_no_libations | נָכְרִי שֶׁשִּׁלַּח עוֹלָתוֹ מִמְּדִינַת הַיָּם (a gentile who sent his burnt offering from abroad — round 45, the Emor docket) |
| blemished_offered_outside | בַּעֲלֵי מוּמִין שֶׁהִקְרִיבָן בַּחוּץ (blemished animals offered outside — round 45, the Emor docket) |
| under_age_offered_outside | מְחֻסַּר זְמָן שֶׁהִקְרִיבוֹ בַּחוּץ (the under‑age offered outside — round 45, the Emor docket) |
| oto_veet_beno_common_outside | אוֹתוֹ וְאֶת בְּנוֹ חֻלִּין בַּחוּץ (it and its young — common animals outside — round 45, the Emor docket) |
| oto_veet_beno_consecrated_outside | אוֹתוֹ וְאֶת בְּנוֹ קָדָשִׁים בַּחוּץ (it and its young — consecrated animals outside — round 45, the Emor docket) |
| slaughtered_found_terefah_oto_veet_beno | הַשּׁוֹחֵט וְנִמְצָא טְרֵפָה (slaughtered and found torn — it and its young — round 45, the Emor docket) |
| failed_slaughter_oto_veet_beno | הַשּׁוֹחֵט וְנִתְנַבְּלָה בְיָדוֹ (slaughtered and it became a carcass in his hand — round 45, the Emor docket) |
| two_bought_cow_and_calf | שְׁנַיִם שֶׁלָּקְחוּ פָרָה וּבְנָהּ (two who bought a cow and her calf — round 45, the Emor docket) |
| cow_then_two_calves | שָׁחַט פָּרָה וְאַחַר כָּךְ שְׁנֵי בָנֶיהָ (slaughtered the cow and then her two calves — round 45, the Emor docket) |
| two_calves_then_cow | שָׁחַט שְׁנֵי בָנֶיהָ וְאַחַר כָּךְ שְׁחָטָהּ (slaughtered her two calves and then her — round 45, the Emor docket) |
| cow_granddaughter_then_daughter | שְׁחָטָהּ וְאֶת בַּת בִּתָּהּ (slaughtered her and her granddaughter, then her daughter — round 45, the Emor docket) |
| seller_must_inform_periods | בְּאַרְבָּעָה פְרָקִים בַּשָּׁנָה (in four periods of the year — the seller informs — round 45, the Emor docket) |
| seller_inform_condition | בִּזְמַן שֶׁאֵין לוֹ רֶוַח (when there is no time gap — the condition — round 45, the Emor docket) |
| mother_to_groom_daughter_to_bride | הָאֵם לֶחָתָן וְהַבַּת לַכַּלָּה (the mother to the groom and the daughter to the bride — round 45, the Emor docket) |
| one_day_boundary_oto_veet_beno | הַיּוֹם הוֹלֵךְ אַחַר הַלָּיְלָה (the day follows the night — the one‑day boundary — round 45, the Emor docket) |
| two_atzeret_lambs_block | שְׁנֵי כִבְשֵׂי עֲצֶרֶת מְעַכְּבִין (the two Atzeret lambs block each other — round 45, the Emor docket) |
| new_moon_witness_cannot_walk | מִי שֶׁרָאָה אֶת הַחֹדֶשׁ וְאֵינוֹ יָכוֹל לְהַלֵּךְ (one who saw the new moon and cannot walk — round 45, the Emor docket) |
| profane_sabbath_for_moon_testimony | מְחַלְּלִין אֶת הַשַּׁבָּת לְעֵדוּת הַחֹדֶשׁ (profaning the Sabbath for the new‑moon testimony — round 45, the Emor docket) |
| court_says_sanctified | רֹאשׁ בֵּית דִּין אוֹמֵר מְקֻדָּשׁ (the head of the court says "sanctified" — round 45, the Emor docket) |
| moon_not_seen_in_its_time | שֶׁלֹּא נִרְאָה בִזְמַנּוֹ (not seen in its time — the moon — round 45, the Emor docket) |
| court_erred_festival_binding | אֵין לִי מוֹעֲדוֹת אֶלָּא אֵלּוּ ("I have no festivals but these" — the court's error binds — round 45, the Emor docket) |
| court_authority_like_moses | כְּבֵית דִּינוֹ שֶׁל משֶׁה (as the court of Moses — every court's authority — round 45, the Emor docket) |
| atzeret_on_friday_slaughter_day | עֲצֶרֶת שֶׁחָל לִהְיוֹת בְּעֶרֶב שַׁבָּת (Atzeret falling on Friday — the slaughter day — round 45, the Emor docket) |
| atzeret_on_sabbath | עֲצֶרֶת שֶׁחָל לִהְיוֹת בְּשַׁבָּת (Atzeret falling on the Sabbath — round 45, the Emor docket) |
| passover_torah_reading | בְּפֶסַח קוֹרִין בְּפָרָשַׁת מוֹעֲדוֹת (on Passover they read the festivals section — round 45, the Emor docket) |
| festival_readings_rule | קוֹרִין כָּל אֶחָד וְאֶחָד בִּזְמַנּוֹ (each read in its time — the festival readings — round 45, the Emor docket) |
| omer_minchah_oil_frankincense | מִנְחַת הָעֹמֶר (the omer's grain offering — oil and frankincense — round 45, the Emor docket) |
| two_loaves_oil_frankincense | שְׁתֵּי הַלֶּחֶם (the two loaves — oil and frankincense — round 45, the Emor docket) |
| two_loaves_waving_placement | נוֹתֵן שְׁתֵּי הַלֶּחֶם עַל גַּבֵּי שְׁנֵי כְבָשִׂים (he puts the two loaves on the two lambs — the waving — round 45, the Emor docket) |
| omer_minchah_waving_presenting | טְעוּנוֹת תְּנוּפָה וְהַגָּשָׁה (requiring waving and presenting — the omer's grain offering — round 45, the Emor docket) |
| omer_sieve_count | הָעֹמֶר הָיָה מְנֻפֶּה בִּשְׁלשׁ עֶשְׂרֵה נָפָה (the omer sifted through thirteen sieves — round 45, the Emor docket) |
| flour_market_after_omer | שׁוּק יְרוּשָׁלַיִם מָלֵא קֶמַח וְקָלִי (the market of Jerusalem full of flour and parched grain — round 45, the Emor docket) |
| new_grain_after_omer | הֻתַּר הֶחָדָשׁ מִיָּד (the new grain permitted immediately — round 45, the Emor docket) |
| waving_day_after_destruction | יוֹם הָנֵף כֻּלּוֹ אָסוּר (the whole waving day forbidden — after the destruction — round 45, the Emor docket) |
| land_laws_abroad | מִצְוָה שֶׁהִיא תְלוּיָה בָאָרֶץ (a commandment dependent on the land — practiced abroad — round 45, the Emor docket) |
| lulav_in_provinces | לוּלָב נִטָּל בַּמְּדִינָה (the lulav taken in the provinces — round 45, the Emor docket) |
| watches_equal_at_atzeret | הֵילָךְ מַצָּה הֵילָךְ חָמֵץ ("here is matzah, here is leaven" — the watches at Atzeret — round 45, the Emor docket) |
| rosh_hashanah_blessing_order | סֵדֶר בְּרָכוֹת (the order of blessings — Rosh Hashanah — round 45, the Emor docket) |
| yom_kippur_forbidden_list | יוֹם הַכִּפּוּרִים אָסוּר בַּאֲכִילָה וּבִשְׁתִיָּה (Yom Kippur forbidden in eating and drinking — the list — round 45, the Emor docket) |
| king_and_bride_wash_faces | הַמֶּלֶךְ וְהַכַּלָּה יִרְחֲצוּ אֶת פְּנֵיהֶם (the king and the bride wash their faces — round 45, the Emor docket) |
| eating_measure_yom_kippur | כְּכוֹתֶבֶת הַגַּסָּה (a large date — the eating measure — round 45, the Emor docket) |
| drinking_measure_yom_kippur | מְלֹא לֻגְמָיו (a mouthful — the drinking measure — round 45, the Emor docket) |
| food_and_drink_combine | הָאוֹכֵל וְשׁוֹתֶה אֵין מִצְטָרְפִין (eating and drinking do not combine — round 45, the Emor docket) |
| sukkah_above_twenty_cubits | סֻכָּה שֶׁהִיא גְבוֹהָה לְמַעְלָה מֵעֶשְׂרִים אַמָּה (a sukkah higher than twenty cubits — round 45, the Emor docket) |
| old_sukkah | סֻכָּה יְשָׁנָה (an old sukkah — round 45, the Emor docket) |
| sukkah_among_trees_walls | סֻכָּתוֹ בֵּין הָאִילָנוֹת (his sukkah among the trees as walls — round 45, the Emor docket) |
| agents_of_mitzvah_sick | שְׁלוּחֵי מִצְוָה וְחוֹלִין (agents of a commandment and the sick — sukkah — round 45, the Emor docket) |
| sukkah_meal_count | אַרְבַּע עֶשְׂרֵה סְעוּדוֹת (fourteen meals — the sukkah meal count — round 45, the Emor docket) |
| missed_first_night_meal | מִי שֶׁלֹּא אָכַל לֵילֵי יוֹם טוֹב הָרִאשׁוֹן (one who did not eat on the first festival night — round 45, the Emor docket) |
| women_slaves_minors_sukkah | נָשִׁים וַעֲבָדִים וּקְטַנִּים פְּטוּרִים מִן הַסֻּכָּה (women, slaves, and minors exempt from the sukkah — round 45, the Emor docket) |
| stolen_or_dry_lulav | לוּלָב הַגָּזוּל וְהַיָּבֵשׁ (the stolen or dry lulav — round 45, the Emor docket) |
| lulav_leaves_split_or_spread | נִפְרְצוּ עָלָיו נִפְרְדוּ עָלָיו (its leaves split or spread apart — the lulav — round 45, the Emor docket) |
| willow_of_field | עֲרָבָה שֶׁל בַּעַל (a willow of the field — round 45, the Emor docket) |
| poplar_as_willow | הַצַּפְצָפָה (the poplar as a willow — round 45, the Emor docket) |
| etrog_of_pure_terumah | אֶתְרוֹג שֶׁל תְּרוּמָה טְהוֹרָה (an etrog of pure terumah — round 45, the Emor docket) |
| fellows_lulav_first_day | בְּלוּלָבוֹ שֶׁל חֲבֵרוֹ בְּיוֹם טוֹב הָרִאשׁוֹן (with a fellow's lulav on the first festival day — round 45, the Emor docket) |
| fellows_lulav_other_days | וּשְׁאָר יְמוֹת הֶחָג (and the other days of the festival — a fellow's lulav — round 45, the Emor docket) |
| lulav_seven_days_when | לוּלָב שִׁבְעָה כֵּיצַד (lulav seven days — when — round 45, the Emor docket) |
| willow_rite_on_sabbath | מְלַקְּטִין אוֹתָן מֵעֶרֶב שַׁבָּת (gathered from the Sabbath eve — the willow rite — round 45, the Emor docket) |
| three_olives_three_oils | שְׁלשָׁה זֵיתִים וּבָהֶן שְׁלשָׁה שְׁלשָׁה שְׁמָנִים (three olives with three oils each — round 45, the Emor docket) |
| olive_pressing_method | כוֹתֵשׁ וְנוֹתֵן לְתוֹךְ הַסַּל (crushes and puts into the basket — the pressing method — round 45, the Emor docket) |
| nine_grade_order | הָרִאשׁוֹן שֶׁבָּרִאשׁוֹן (the first of the first — the nine grades — round 45, the Emor docket) |
| beaten_oil_for_menachot | זָךְ כָּתִית לַמָּאוֹר וְלֹא לַמְּנָחוֹת (pure beaten for the light and not for the grain offerings — round 45, the Emor docket) |
| showbread_table_dimensions | הַשֻּׁלְחָן אָרְכּוֹ עֲשָׂרָה (the showbread table ten long — its dimensions — round 45, the Emor docket) |
| frankincense_dishes_place | שְׁנֵי בְזִיכֵי לְבוֹנָה (the two dishes of frankincense — their place — round 45, the Emor docket) |
| blasphemer_liability_condition | הַמְגַדֵּף אֵינוֹ חַיָּב עַד שֶׁיְּפָרֵשׁ הַשֵּׁם (the blasphemer not liable until he pronounces the Name — round 45, the Emor docket) |
| blasphemy_witness_procedure | יַכֶּה יוֹסֵי אֶת יוֹסֵי ("let Yosi strike Yosi" — the witness procedure — round 45, the Emor docket) |
| stoning_place_location | בֵּית הַסְּקִילָה הָיָה חוּץ לְבֵית דִּין (the stoning place was outside the court — round 45, the Emor docket) |
| herald_before_execution | וְכָרוֹז יוֹצֵא לְפָנָיו (and a herald goes out before him — round 45, the Emor docket) |
| stoned_clothing | מַפְשִׁיטִין אוֹתוֹ אֶת בְּגָדָיו (they strip him of his clothes — the stoned — round 45, the Emor docket) |
| monetary_and_capital_inquiry | בִּדְרִישָׁה וּבַחֲקִירָה (by inquiry and examination — monetary and capital — round 45, the Emor docket) |
| judge_count_monetary_vs_capital | דִּינֵי מָמוֹנוֹת בִּשְׁלֹשָׁה (monetary cases by three — the judge count — round 45, the Emor docket) |
| parent_striker_liability | הַמַּכֶּה אָבִיו וְאִמּוֹ (the striker of his father and mother — liability — round 45, the Emor docket) |
| parent_curser_vs_striker_after_death | הַמְקַלֵּל לְאַחַר מִיתָה חַיָּב (the parent‑curser after death liable — curser vs striker — round 45, the Emor docket) |
| cursing_with_substitute_names | הַמְקַלֵּל בְּכֻלָּן (one who curses with all the substitutes — round 45, the Emor docket) |
| parent_curser_substitute_names | הַמְקַלֵּל אָבִיו וְאִמּוֹ בְּכֻלָּן (one who curses his parents with the substitutes — round 45, the Emor docket) |
| zomemim_execution_timing | עַד שֶׁיִּגָּמֵר הַדִּין (until the verdict is finished — the perjured — round 45, the Emor docket) |
| ox_shamed_vs_man_shamed | שׁוֹרוֹ שֶׁבִּיֵּשׁ פָּטוּר (his ox that shamed — exempt; he who shamed — liable — round 45, the Emor docket) |
| ox_wounded_parents_vs_man | שׁוֹרוֹ שֶׁחָבַל בְּאָבִיו וְאִמּוֹ (his ox that wounded his father and mother — round 45, the Emor docket) |
| man_pays_for_injury | נֶזֶק צַעַר רִפּוּי שֶׁבֶת וּבֹשֶׁת (damage, pain, healing, idleness, and shame — round 45, the Emor docket) |
| ox_pays_for_injury | שׁוֹר אֵינוֹ מְשַׁלֵּם אֶלָּא נֶזֶק (the ox pays only damage — round 45, the Emor docket) |
| struck_parents_without_wound | וְלֹא עָשָׂה בָהֶם חַבּוּרָה (and made no wound in them — the parents struck — round 45, the Emor docket) |
| canaanite_slave_shame | אֵין לָעֲבָדִים בֹּשֶׁת (slaves have no shame payment — round 45, the Emor docket) |
| shemittah_plowing_in_seventh | הַחוֹרֵשׁ… וּבַשְּׁבִיעִית (one who plows in the seventh year — among the eight prohibitions — round 46, the Behar-Bechukotai docket) |
| shemittah_produce_trader_witness | סוֹחֲרֵי שְׁבִיעִית (traders in seventh‑year produce — as witnesses — round 46, the Behar-Bechukotai docket) |
| shemittah_trader_with_other_craft | יֵשׁ לָהֶן אֻמָּנוּת שֶׁלֹּא הִיא (he has another craft besides it — R. Yehuda's qualifier — round 46, the Behar-Bechukotai docket) |
| yovel_shofar_of_a_cow | חוּץ מִשֶּׁל פָּרָה (except the cow's — the disqualified shofar — round 46, the Behar-Bechukotai docket) |
| yovel_blast_order | סֵדֶר תְּקִיעוֹת (the order of blasts — round 46, the Behar-Bechukotai docket) |
| yovel_blast_obligation_scope | כָּךְ כָּל יָחִיד וְיָחִיד חַיָּב (so every individual is obligated — round 46, the Behar-Bechukotai docket) |
| onaah_measure | הָאוֹנָאָה אַרְבָּעָה כֶסֶף (overreaching is four silver — the measure — round 46, the Behar-Bechukotai docket) |
| onaah_return_window | עַד כְּדֵי שֶׁיַּרְאֶה לְתַגָּר (until he can show it to a merchant — round 46, the Behar-Bechukotai docket) |
| onaah_r_tarfon_at_lod | הוֹרָה רַבִּי טַרְפוֹן בְּלוֹד (R. Tarfon ruled at Lod — round 46, the Behar-Bechukotai docket) |
| onaah_slaves_documents_land_hekdesh | אֵלּוּ דְבָרִים שֶׁאֵין לָהֶם אוֹנָאָה (these things have no overreaching — round 46, the Behar-Bechukotai docket) |
| onaah_asking_price_without_buying | בְּכַמָּה חֵפֶץ זֶה (how much is this thing — with no wish to buy — round 46, the Behar-Bechukotai docket) |
| onaah_reminding_penitent | זְכֹר מַעֲשֶׂיךָ הָרִאשׁוֹנִים (remember your former deeds — to a penitent — round 46, the Behar-Bechukotai docket) |
| geulah_field_sold_in_jubilee_year | הַמּוֹכֵר אֶת שָׂדֵהוּ בִּשְׁעַת הַיּוֹבֵל (one who sells his field in the Jubilee year — round 46, the Behar-Bechukotai docket) |
| geulah_blight_year_count | שְׁנַת שִׁדָּפוֹן וְיֵרָקוֹן (a year of blight and mildew — round 46, the Behar-Bechukotai docket) |
| geulah_three_harvests_two_years | שָׁלשׁ תְּבוּאוֹת לִשְׁתֵּי שָׁנִים (three harvests in two years — round 46, the Behar-Bechukotai docket) |
| geulah_resold_dearer | מְכָרָהּ לָרִאשׁוֹן בְּמָנֶה (sold to the first at a maneh — resold dearer — round 46, the Behar-Bechukotai docket) |
| geulah_resold_cheaper | מְכָרָהּ לָרִאשׁוֹן בְּמָאתַיִם (sold to the first at two hundred — resold cheaper — round 46, the Behar-Bechukotai docket) |
| geulah_layman_borrow_or_halves | לֹא יִלְוֶה וְיִגְאַל (he shall not borrow and redeem — the layman — round 46, the Behar-Bechukotai docket) |
| geulah_hekdesh_borrow_or_halves | וּבַהֶקְדֵּשׁ מֻתָּר בְּכֻלָּן (and from the sanctuary all are permitted — round 46, the Behar-Bechukotai docket) |
| walled_city_house_redemption_window | גוֹאֵל מִיָּד וְגוֹאֵל כָּל שְׁנֵים עָשָׂר חֹדֶשׁ (redeems at once and through twelve months — round 46, the Behar-Bechukotai docket) |
| walled_city_year_count_start | מִשָּׁעָה שֶׁמָּכַר לוֹ (from the hour he sold it — round 46, the Behar-Bechukotai docket) |
| walled_city_intercalated_year | לְהָבִיא חֹדֶשׁ הָעִבּוּר (to include the intercalary month — round 46, the Behar-Bechukotai docket) |
| walled_city_buyer_hides | הִתְקִין הִלֵּל הַזָּקֵן (Hillel the Elder ordained — round 46, the Behar-Bechukotai docket) |
| walled_city_house_given_as_gift | וְאֶחָד שֶׁנִּתַּן לוֹ מַתָּנָה (and one to whom it was given as a gift — round 46, the Behar-Bechukotai docket) |
| village_house_status | בָּתֵּי הַחֲצֵרִים (the houses of the open villages — round 46, the Behar-Bechukotai docket) |
| village_house_definition | שְׁתֵּי חֲצֵרוֹת שֶׁל שְׁנֵי שְׁנֵי בָתִּים (two courtyards of two houses each — round 46, the Behar-Bechukotai docket) |
| israelite_heir_of_levite_grandfather | יִשְׂרָאֵל שֶׁיָּרַשׁ אֲבִי אִמּוֹ לֵוִי (an Israelite who inherited his Levite maternal grandfather — round 46, the Behar-Bechukotai docket) |
| levite_city_field_to_pasture | אֵין עוֹשִׂים שָׂדֶה מִגְרָשׁ (no field is made pasture — round 46, the Behar-Bechukotai docket) |
| israel_city_field_to_pasture | אֲבָל בְּעָרֵי יִשְׂרָאֵל (but in Israel's cities — R. Eliezer — round 46, the Behar-Bechukotai docket) |
| hekdesh_supplier_price_moved | שֶׁיַּד הֶקְדֵּשׁ עַל הָעֶלְיוֹנָה (for the sanctuary's hand is on top — round 46, the Behar-Bechukotai docket) |
| ribbit_sela_for_five_dinars | הַמַּלְוֶה סֶלַע בַּחֲמִשָּׁה דִינָרִין (one who lends a sela for five dinars — round 46, the Behar-Bechukotai docket) |
| ribbit_wheat_price_rise_wine | הַמַּרְבֶּה בְּפֵרוֹת (one who increases in produce — round 46, the Behar-Bechukotai docket) |
| ribbit_who_transgresses | הַמַּלְוֶה וְהַלֹּוֶה וְהֶעָרֵב וְהָעֵדִים (the lender, the borrower, the guarantor, and the witnesses — round 46, the Behar-Bechukotai docket) |
| ribbit_scribe_liability | אַף הַסּוֹפֵר (even the scribe — the Sages — round 46, the Behar-Bechukotai docket) |
| neder_opening_by_brother_live_with_you | וְחֵי אָחִיךָ עִמָּךְ (that your brother live with you — the vow's opening — round 46, the Behar-Bechukotai docket) |
| hebrew_slave_find | מְצִיאַת עַבְדּוֹ וְשִׁפְחָתוֹ הָעִבְרִים (the find of his Hebrew slave or maidservant — round 46, the Behar-Bechukotai docket) |
| canaanite_slave_find | מְצִיאַת עַבְדּוֹ וְשִׁפְחָתוֹ הַכְּנַעֲנִים (the find of his Canaanite slave or maidservant — round 46, the Behar-Bechukotai docket) |
| canaanite_slave_acquisition | עֶבֶד כְּנַעֲנִי נִקְנֶה (a Canaanite slave is acquired — round 46, the Behar-Bechukotai docket) |
| land_acquisition_modes | נְכָסִים שֶׁיֵּשׁ לָהֶם אַחֲרָיוּת (property with responsibility — land — round 46, the Behar-Bechukotai docket) |
| exile_returns_to_office | וְחוֹזֵר לַשְּׂרָרָה שֶׁהָיָה בָהּ (and he returns to the office he held — round 46, the Behar-Bechukotai docket) |
| ruined_synagogue_sanctity | בֵּית הַכְּנֶסֶת שֶׁחָרַב (a synagogue that was ruined — round 46, the Behar-Bechukotai docket) |
| tochacha_reading_interruption | אֵין מַפְסִיקִין בַּקְּלָלוֹת (no interruption in the curses — round 46, the Behar-Bechukotai docket) |
| fast_day_torah_reading | בַּתַּעֲנִיּוֹת בְּרָכוֹת וּקְלָלוֹת (on fast days — blessings and curses — round 46, the Behar-Bechukotai docket) |
| alarm_for_evil_beast | וְעַל הַחַיָּה רָעָה (and for the evil beast — the alarm — round 46, the Behar-Bechukotai docket) |
| alarm_for_passing_army | וְעַל הַחֶרֶב (and for the sword — the alarm — round 46, the Behar-Bechukotai docket) |
| erech_tumtum_androgynos | טֻמְטוּם וְאַנְדְּרוֹגִינוֹס (the tumtum and the androgynos — of doubtful sex — round 46, the Behar-Bechukotai docket) |
| erech_deaf_mute_imbecile_minor | חֵרֵשׁ שׁוֹטֶה וְקָטָן (the deaf‑mute, the imbecile, and the minor — round 46, the Behar-Bechukotai docket) |
| erech_under_a_month | פָּחוּת מִבֶּן חֹדֶשׁ (under a month old — round 46, the Behar-Bechukotai docket) |
| erech_handsome_vs_ugly | אֶת הַנָּאֶה שֶׁבְּיִשְׂרָאֵל וְאֶת הַכָּעוּר (the handsomest and the ugliest in Israel — round 46, the Behar-Bechukotai docket) |
| erech_worth_vow | הֲרֵי דָמָיו עָלָי (his worth is on me — round 46, the Behar-Bechukotai docket) |
| erech_field_sandy_vs_orchard | בְּחוֹלַת הַמָּחוֹז… בְּפַרְדְּסוֹת סְבַּסְטִי (in the sandy district... in the orchards of Sebaste — round 46, the Behar-Bechukotai docket) |
| erech_purchased_field_rate | וּבִשְׂדֵה מִקְנָה נוֹתֵן אֶת שָׁוְיוֹ (and for a purchased field he gives its worth — round 46, the Behar-Bechukotai docket) |
| erech_poor_values_rich | עָנִי שֶׁהֶעֱרִיךְ אֶת הֶעָשִׁיר (a poor man who valued a rich man — round 46, the Behar-Bechukotai docket) |
| erech_child_values_old | יֶלֶד שֶׁהֶעֱרִיךְ אֶת הַזָּקֵן (a child who valued an old man — round 46, the Behar-Bechukotai docket) |
| erech_man_values_woman | אִישׁ שֶׁהֶעֱרִיךְ אֶת הָאִשָּׁה (a man who valued a woman — round 46, the Behar-Bechukotai docket) |
| erech_age_crossed_before_payment | נוֹתֵן כִּזְמַן הָעֵרֶךְ (he gives as at the valuation's time — round 46, the Behar-Bechukotai docket) |
| erech_year_five_or_twenty_boundary | שְׁנַת חָמֵשׁ וּשְׁנַת עֶשְׂרִים כִּלְמַטָּה מִמֶּנּוּ (the fifth year and the twentieth year as below it — round 46, the Behar-Bechukotai docket) |
| erech_field_consecrated_near_jubilee | אֵין מַקְדִּישִׁין לִפְנֵי הַיּוֹבֵל (none consecrate before the Jubilee — the floor — round 46, the Behar-Bechukotai docket) |
| erech_months_reckoned | אֲבָל הַהֶקְדֵּשׁ מְחַשֵּׁב חֳדָשִׁים (but the sanctuary reckons months — round 46, the Behar-Bechukotai docket) |
| erech_field_crevices_ten_handbreadths | נְקָעִים עֲמֻקִּים עֲשָׂרָה טְפָחִים (crevices ten handbreadths deep — round 46, the Behar-Bechukotai docket) |
| erech_field_per_year_rate | נוֹתֵן סֶלַע וּפֻנְדְיוֹן לְשָׁנָה (he gives a sela and a pundion per year — round 46, the Behar-Bechukotai docket) |
| erech_field_pay_yearly | הֲרֵינִי נוֹתֵן דְּבַר שָׁנָה בְשָׁנָה (I will give year by year — round 46, the Behar-Bechukotai docket) |
| erech_field_bought_father_died_then_consecrated | מֵת אָבִיו וְאַחַר כָּךְ הִקְדִּישָׁהּ (his father died and then he consecrated it — round 46, the Behar-Bechukotai docket) |
| erech_field_consecrated_then_father_died | הִקְדִּישָׁהּ וְאַחַר כָּךְ מֵת אָבִיו (he consecrated it and then his father died — round 46, the Behar-Bechukotai docket) |
| erech_priests_levites_consecrate_redeem | כֹּהֲנִים וּלְוִיִּם מַקְדִּישִׁים לְעוֹלָם (priests and Levites consecrate always — round 46, the Behar-Bechukotai docket) |
| erech_land_assessors | וּבַקַּרְקָעוֹת תִּשְׁעָה וְכֹהֵן (and for land, nine and a priest — round 46, the Behar-Bechukotai docket) |
| erech_movable_assessors | הָעֲרָכִין הַמִּטַּלְטְלִין בִּשְׁלֹשָׁה (movable valuations by three — round 46, the Behar-Bechukotai docket) |
| hekdesh_redemption_owner_precedence | מִצְוַת גְּאֻלָּה בָּאָדוֹן (the redemption command — the owner first — round 46, the Behar-Bechukotai docket) |
| hekdesh_redeemer_adds_fifth | הַפּוֹדֶה אֶת הֶקְדֵּשׁוֹ מוֹסִיף חֹמֶשׁ (one who redeems his consecrated property adds a fifth — round 46, the Behar-Bechukotai docket) |
| temurah_who_substitutes | הַכֹּל מְמִירִים (all substitute — round 46, the Behar-Bechukotai docket) |
| temurah_penalty | מוּמָר וְסוֹפֵג אֶת הָאַרְבָּעִים (substituted, and he receives the forty — round 46, the Behar-Bechukotai docket) |
| temurah_priest_substitutes_firstborn | אֵין הַכֹּהֲנִים מְמִירִים… בִּבְכוֹר (the priests do not substitute the firstborn — round 46, the Behar-Bechukotai docket) |
| temurah_cattle_for_flock | מְמִירִין מִן הַבָּקָר עַל הַצֹּאן (they substitute cattle for flock — round 46, the Behar-Bechukotai docket) |
| temurah_whole_for_blemished | מִן הַתְּמִימִים עַל בַּעֲלֵי מוּמִין (the whole for the blemished — round 46, the Behar-Bechukotai docket) |
| temurah_one_for_a_hundred | אֶחָד בְּמֵאָה וּמֵאָה בְּאֶחָד (one for a hundred and a hundred for one — round 46, the Behar-Bechukotai docket) |
| temurah_birds_meal_offerings | הָעוֹפוֹת וְהַמְּנָחוֹת (the birds and the meal offerings — round 46, the Behar-Bechukotai docket) |
| temurah_public_or_partners | הַצִּבּוּר וְהַשֻּׁתָּפִים (the public and the partners — round 46, the Behar-Bechukotai docket) |
| temurah_temple_upkeep | קָרְבְּנוֹת בֶּדֶק הַבַּיִת (Temple‑upkeep offerings — round 46, the Behar-Bechukotai docket) |
| herem_son_or_hebrew_slave_or_purchased_field | הַמַּחֲרִים בְּנוֹ וּבִתּוֹ (one who devotes his son or daughter — round 46, the Behar-Bechukotai docket) |
| herem_by_priests_levites | כֹּהֲנִים וּלְוִיִּם אֵינָן מַחֲרִימִין (priests and Levites do not devote — round 46, the Behar-Bechukotai docket) |
| herem_unspecified_destination | סְתָם חֲרָמִים (unspecified devotions — round 46, the Behar-Bechukotai docket) |
| herem_given_to_which_priest | וְאֵלּוּ נִתָּנִין לְכָל כֹּהֵן הַחֲרָמִים (these are given to any priest — the devotions — round 46, the Behar-Bechukotai docket) |
| firstborn_consecration_type | מַקְדִּישׁוֹ אַתָּה הֶקְדֵּשׁ עִלּוּי (you consecrate it as a value‑consecration — round 46, the Behar-Bechukotai docket) |
| maaser_cattle_on_flock | וְאֵינָן מִתְעַשְּׂרִים מִזֶּה עַל זֶה (and they are not tithed one on the other — round 46, the Behar-Bechukotai docket) |
| maaser_sheep_on_goats | בַּכְּבָשִׂים וּבָעִזִּים וּמִתְעַשְּׂרִין (sheep and goats — tithed together — round 46, the Behar-Bechukotai docket) |
| maaser_new_on_old | בֶּחָדָשׁ וּבַיָּשָׁן (the new and the old — round 46, the Behar-Bechukotai docket) |
| maaser_counted_lying_or_standing | שֶׁמְּנָאָם רְבוּצִים אוֹ עוֹמְדִים (he counted them lying or standing — round 46, the Behar-Bechukotai docket) |
| maaser_took_ten_of_hundred | הָיָה לוֹ מֵאָה וְנָטַל עֲשָׂרָה (he had a hundred and took ten — round 46, the Behar-Bechukotai docket) |
| maaser_ninth_called_tenth | וְקָרָא לַתְּשִׁיעִי עֲשִׂירִי (and he called the ninth tenth — round 46, the Behar-Bechukotai docket) |
| sheviit_orchard_plow_cutoff_eve | עַד אֵימָתַי חוֹרְשִׁין בִּשְׂדֵה הָאִילָן (until when do they plow an orchard on the eve — round 47, the topic‑routed docket supplement) |
| sheviit_orchard_definition | שְׁלשָׁה אִילָנוֹת לְבֵית סְאָה (three trees to the standard plot — round 47, the topic‑routed docket supplement) |
| sheviit_barren_tree_threshold | רוֹאִין אוֹתָן כְּאִלּוּ הֵם תְּאֵנִים (they are viewed as if they were figs — round 47, the topic‑routed docket supplement) |
| sheviit_three_trees_three_owners | כְּדֵי שֶׁיְּהֵא הַבָּקָר עוֹבֵר בְּכֵלָיו (so that the ox passes with its gear — round 47, the topic‑routed docket supplement) |
| sheviit_ten_saplings_scattered | עֶשֶׂר נְטִיעוֹת מְפֻזָּרוֹת (ten saplings scattered — round 47, the topic‑routed docket supplement) |
| sheviit_saplings_and_gourds | הַנְּטִיעוֹת וְהַדְּלוּעִים מִצְטָרְפִין (the saplings and the gourds combine — round 47, the topic‑routed docket supplement) |
| sheviit_when_sapling_becomes_tree | עַד אֵימָתַי נִקְרְאוּ נְטִיעוֹת (until when are they called saplings — round 47, the topic‑routed docket supplement) |
| sheviit_grain_field_plow_cutoff_eve | עַד שֶׁתִּכְלֶה הַלֵּחָה (until the moisture ends — round 47, the topic‑routed docket supplement) |
| sheviit_r_shimon_fixed_cutoffs | בִּשְׂדֵה הַלָּבָן עַד הַפֶּסַח (in the grain field until Passover — round 47, the topic‑routed docket supplement) |
| sheviit_fertilize_hoe_beds_eve | מְזַבְּלִין וּמְעַדְּרִין עַד רֹאשׁ הַשָּׁנָה (they fertilize and hoe until the New Year — round 47, the topic‑routed docket supplement) |
| sheviit_remove_leaf_from_cluster_in_seventh | אַף נוֹטֵל הוּא אֶת הֶעָלֶה (he even removes the leaf — round 47, the topic‑routed docket supplement) |
| sheviit_trim_prune_shoots_eve | מְקַרְסְמִין מְזָרְדִין מְפַסְּלִין (trimming, pruning shoots, cutting dead wood — round 47, the topic‑routed docket supplement) |
| sheviit_water_saplings_eve | וּמַשְׁקִין אוֹתָן עַד רֹאשׁ הַשָּׁנָה (and water them until the New Year — round 47, the topic‑routed docket supplement) |
| sheviit_water_foliage_in_seventh | מַשְׁקֶה הוּא אֶת הַנּוֹף (he waters the foliage — round 47, the topic‑routed docket supplement) |
| sheviit_oil_unripe_figs_crossing_year | לֹא סָכִין וְלֹא מְנַקְּבִין (not oiled and not pierced — round 47, the topic‑routed docket supplement) |
| sheviit_plant_sink_graft_before_new_year | פָּחוֹת מִשְּׁלשִׁים יוֹם (less than thirty days — round 47, the topic‑routed docket supplement) |
| sheviit_graft_taking_time | כָּל הַרְכָּבָה שֶׁאֵינָהּ קוֹלֶטֶת (any graft that does not take — round 47, the topic‑routed docket supplement) |
| sheviit_rice_millet_rooted_before_new_year | שֶׁהִשְׁרִישׁוּ לִפְנֵי רֹאשׁ הַשָּׁנָה (that rooted before the New Year — round 47, the topic‑routed docket supplement) |
| sheviit_egyptian_bean_sown_for_seed | פּוֹל הַמִּצְרִי שֶׁזְּרָעוֹ לְזֶרַע (the Egyptian bean sown for seed — round 47, the topic‑routed docket supplement) |
| sheviit_seedless_onions_water_withheld | שֶׁמָּנַע מֵהֶם מַיִם שְׁלשִׁים יוֹם (denied water thirty days — round 47, the topic‑routed docket supplement) |
| sheviit_rainfed_water_withheld_seasons | שֶׁמָּנַע מֵהֶם מַיִם שְׁתֵּי עוֹנוֹת (denied water two seasons — round 47, the topic‑routed docket supplement) |
| sheviit_gourds_kept_for_seed_hardened | אִם הִקְשׁוּ לִפְנֵי רֹאשׁ הַשָּׁנָה (if they hardened before the New Year — round 47, the topic‑routed docket supplement) |
| sheviit_dung_carried_to_heaps_when | מֵאֵימָתַי מוֹצִיאִין זְבָלִים (from when do they carry out dung — round 47, the topic‑routed docket supplement) |
| sheviit_dung_heaps_measure | שָׁלשׁ שָׁלשׁ אַשְׁפַּתּוֹת לְבֵית סְאָה (three heaps to the standard plot — round 47, the topic‑routed docket supplement) |
| sheviit_more_than_three_heaps | יָתֵר מִכָּאן מַחְצִיב (more than this — quarrying — round 47, the topic‑routed docket supplement) |
| sheviit_penning_cattle_fold | עוֹשֶׂה סַהַר לְבֵית סָאתַיִם (he makes a fold of two seahs — round 47, the topic‑routed docket supplement) |
| sheviit_new_quarry_threshold | שִׁעוּרָן עֶשְׂרִים וְשֶׁבַע אֲבָנִים (their measure twenty‑seven stones — round 47, the topic‑routed docket supplement) |
| sheviit_fence_ten_two_man_stones | עֶשֶׂר אֲבָנִים שֶׁל מַשּׂאוֹי שְׁנַיִם שְׁנַיִם (ten stones of two‑man loads — round 47, the topic‑routed docket supplement) |
| sheviit_stones_turned_by_plow | נוֹטֵל אֶת הָעֶלְיוֹנוֹת (he takes the top ones — round 47, the topic‑routed docket supplement) |
| sheviit_steps_at_ravines_eve_after_rains | אֵין בּוֹנִין מַדְרֵגוֹת (no steps are built — round 47, the topic‑routed docket supplement) |
| sheviit_shoulder_stones | אַבְנֵי כָתֵף (shoulder stones — round 47, the topic‑routed docket supplement) |
| sheviit_fence_earth_public_domain | מַה יַּעֲשֶׂה בֶעָפָר (what does he do with the earth — round 47, the topic‑routed docket supplement) |
| sheviit_gather_wood_stones_own_field | מִשֶּׁרַבּוּ עוֹבְרֵי עֲבֵרָה הִתְקִינוּ (when transgressors multiplied they ordained — round 47, the topic‑routed docket supplement) |
| sheviit_thorn_cleared_field_after | שָׂדֶה שֶׁנִּתְקַוְּצָה (a field cleared of thorns — round 47, the topic‑routed docket supplement) |
| sheviit_produce_eaten_as_favor | פֵּרוֹת שְׁבִיעִית בְּטוֹבָה (seventh produce as a favor — round 47, the topic‑routed docket supplement) |
| sheviit_lease_plowed_from_gentiles | חוֹכְרִין נִירִין מִן הַנָּכְרִים (they lease plowed fields from gentiles — round 47, the topic‑routed docket supplement) |
| sheviit_thinning_olives | הַמֵּדֵל בְּזֵיתִים (one thinning olives — round 47, the topic‑routed docket supplement) |
| sheviit_virgin_sycamore_cut | אֵין קוֹצְצִין בְּתוּלַת שִׁקְמָה (no cutting a virgin sycamore — round 47, the topic‑routed docket supplement) |
| sheviit_trimming_vines_cutting_reeds | הַמְזַנֵּב בַּגְּפָנִים (one trimming vines — round 47, the topic‑routed docket supplement) |
| sheviit_cutting_fruit_tree_when_banned | מֵאֵימָתַי אֵין קוֹצְצִין אֶת הָאִילָן (from when may the tree not be cut — round 47, the topic‑routed docket supplement) |
| sheviit_derivative_labors_layer | מִדְּרַבָּנָן וּקְרָא אַסְמַכְתָּא בְּעָלְמָא (rabbinic, and the verse a mere support — round 47, the topic‑routed docket supplement) |
| sheviit_torah_labors | שָׂדְךָ לֹא תִזְרָע וְכַרְמְךָ לֹא תִזְמֹר (your field you shall not sow, your vineyard not prune — round 47, the topic‑routed docket supplement) |
| sheviit_plowing_lashes | הַחוֹרֵשׁ בַּשְּׁבִיעִית (one who plows in the seventh — round 47, the topic‑routed docket supplement) |
| sheviit_two_hoeings | תְּרֵי קִשְׁקוּשֵׁי הָווּ (there are two hoeings — round 47, the topic‑routed docket supplement) |
| sheviit_addition_layers | שְׁלשִׁים יוֹם לִפְנֵי רֹאשׁ הַשָּׁנָה (thirty days before the New Year — round 47, the topic‑routed docket supplement) |
| sheviit_cutoffs_abolished | נִמְנוּ עַל שְׁנֵי פְרָקִים הַלָּלוּ וּבִטְּלוּם (voted on these two periods and abolished them — round 47, the topic‑routed docket supplement) |
| sheviit_addition_temple_dependency | בִּזְמַן שֶׁבֵּית הַמִּקְדָּשׁ קַיָּם (while the Temple stands — round 47, the topic‑routed docket supplement) |
| sheviit_unripe_figs_eaten_when | הַפַּגִּים מִשֶּׁיַּזְרִיחוּ (unripe figs from when they glisten — round 47, the topic‑routed docket supplement) |
| sheviit_grapes_eaten_when | הַבֹּסֶר מִשֶּׁהֵבִיא מַיִם (unripe grapes from when they hold juice — round 47, the topic‑routed docket supplement) |
| sheviit_olives_eaten_when | מִשֶּׁיַּכְנִיסוּ רְבִיעִית לִסְאָה (from when they yield a quarter‑log to the seah — round 47, the topic‑routed docket supplement) |
| sheviit_other_fruit_season_rule | כְּעוֹנָתָן לְמַעַשְׂרוֹת (as their tithe season — round 47, the topic‑routed docket supplement) |
| sheviit_white_figs_year | בְּנוֹת שׁוּחַ שְׁבִיעִית שֶׁלָּהֶן שְׁנִיָּה (white figs — their seventh is the second — round 47, the topic‑routed docket supplement) |
| sheviit_burying_arum_measure | הַטּוֹמֵן אֶת הַלּוּף (one burying arum — round 47, the topic‑routed docket supplement) |
| sheviit_arum_after_seventh_poor | יַעֲשֶׂה חֶשְׁבּוֹן עִם הָעֲנִיִּים (he reckons with the poor — round 47, the topic‑routed docket supplement) |
| sheviit_arum_eve_uprooting_tool | בְּמַאֲרוּפוֹת שֶׁל עֵץ (with wooden rakes — round 47, the topic‑routed docket supplement) |
| sheviit_buying_arum_after | מִשֶּׁיִּרְבֶּה הֶחָדָשׁ (when the new is plentiful — round 47, the topic‑routed docket supplement) |
| sheviit_tools_sale_rule | כָּל שֶׁמְּלַאכְתּוֹ מְיֻחֶדֶת לַעֲבֵרָה (all whose work is specific to transgression — round 47, the topic‑routed docket supplement) |
| sheviit_potter_jars | חֲמִשָּׁה כַדֵּי שֶׁמֶן וַחֲמִשָּׁה עָשָׂר כַּדֵּי יַיִן (five oil jars and fifteen wine jars — round 47, the topic‑routed docket supplement) |
| sheviit_plowing_cow_to_suspect | לֹא יִמְכֹּר לוֹ פָרָה חוֹרֶשֶׁת (he may not sell him a plowing cow — round 47, the topic‑routed docket supplement) |
| sheviit_sale_to_suspect_explicit | וְכֻלָּן בְּפֵרוּשׁ אֲסוּרִין (all of them, explicitly, forbidden — round 47, the topic‑routed docket supplement) |
| sheviit_lending_sieve_to_suspect | מַשְׁאֶלֶת אִשָּׁה לַחֲבֶרְתָּהּ (a woman lends her neighbor — round 47, the topic‑routed docket supplement) |
| sheviit_helping_after_water_added | מִשֶּׁתַּטִּיל הַמַּיִם לֹא תִגַּע (once she adds water she may not touch — round 47, the topic‑routed docket supplement) |
| sheviit_three_lands | שָׁלשׁ אֲרָצוֹת לַשְּׁבִיעִית (three lands for the seventh — round 47, the topic‑routed docket supplement) |
| sheviit_syria_work | עוֹשִׂין בְּתָלוּשׁ בְּסוּרְיָא (they work detached produce in Syria — round 47, the topic‑routed docket supplement) |
| sheviit_onions_sprouted_after_rain | אִם הָיוּ הֶעָלִין שֶׁלָּהֶם שְׁחוֹרִין (if their leaves were black — round 47, the topic‑routed docket supplement) |
| sheviit_buying_greens_after | מִשֶּׁיַּעֲשֶׂה כַיּוֹצֵא בוֹ (when its like has grown — round 47, the topic‑routed docket supplement) |
| sheviit_export_abroad | אֵין מוֹצִיאִין מֵהָאָרֶץ לְחוּץ לָאָרֶץ (not exported from the land abroad — round 47, the topic‑routed docket supplement) |
| sheviit_great_rule_sanctity_removal | כְּלָל גָּדוֹל אָמְרוּ בַּשְּׁבִיעִית (a great rule they stated for the seventh — round 47, the topic‑routed docket supplement) |
| sheviit_enduring_in_ground | וּמִתְקַיֵּם בָּאָרֶץ (and endures in the ground — round 47, the topic‑routed docket supplement) |
| sheviit_commerce_in_produce | שֶׁאֵין עוֹשִׂין סְחוֹרָה בְּפֵרוֹת שְׁבִיעִית (no commerce in seventh produce — round 47, the topic‑routed docket supplement) |
| sheviit_gathered_greens_sold_by_son | הוּא לוֹקֵט וּבְנוֹ מוֹכֵר (he gathers and his son sells — round 47, the topic‑routed docket supplement) |
| sheviit_chanced_impure_kinds_sale | מִי שֶׁנִּתְמַנָּה לוֹ לְפִי דַרְכּוֹ (one who chanced on them casually — round 47, the topic‑routed docket supplement) |
| sheviit_sprouts_removal | לוּלְבֵי זְרָדִים וְהֶחָרוּבִין (sprouts of the shoot‑tree and carobs — round 47, the topic‑routed docket supplement) |
| sheviit_balsam_sanctity | אֵין לַקְּטָף שְׁבִיעִית (balsam has no seventh‑sanctity — round 47, the topic‑routed docket supplement) |
| sheviit_mixture_rule | כָּל שֶׁהוּא בְּנוֹתֵן טַעַם (whatever imparts taste — round 47, the topic‑routed docket supplement) |
| sheviit_poultice_rule | אֵין עוֹשִׂין מִמֶּנּוּ מְלוּגְמָא (no poultice is made from it — round 47, the topic‑routed docket supplement) |
| sheviit_produce_uses | נִתְּנָה לַאֲכִילָה וְלִשְׁתִיָּה וּלְסִיכָה (given for eating, drinking, and anointing — round 47, the topic‑routed docket supplement) |
| sheviit_sale_by_measure | לֹא בְמִדָּה וְלֹא בְמִשְׁקָל וְלֹא בְמִנְיָן (not by measure, weight, or number — round 47, the topic‑routed docket supplement) |
| sheviit_sale_in_bundles | אַף לֹא אֲגֻדּוֹת (not even in bundles — round 47, the topic‑routed docket supplement) |
| sheviit_wage_for_gathering | הֵא לְךָ אִסָּר זֶה וּלְקֹט לִי יָרָק הַיּוֹם (take this coin and gather me greens today — round 47, the topic‑routed docket supplement) |
| sheviit_debt_paid_from_produce_money | שֶׁאֵין פּוֹרְעִין חוֹב מִדְּמֵי שְׁבִיעִית (no debt is paid from seventh money — round 47, the topic‑routed docket supplement) |
| sheviit_paying_bath_attendant | לֹא לְבַלָּן וְלֹא לְסַפָּר (not to the bath‑attendant nor the barber — round 47, the topic‑routed docket supplement) |
| sheviit_changed_manner_processing | אֵין דּוֹרְכִין עֲנָבִים בַּגַּת (grapes not trodden in the press — round 47, the topic‑routed docket supplement) |
| sheviit_cooking_in_priestly_oil | אֵין מְבַשְּׁלִין יָרָק שֶׁל שְׁבִיעִית (no cooking seventh greens — round 47, the topic‑routed docket supplement) |
| sheviit_money_chain | וְאַחֲרוֹן אַחֲרוֹן נִתְפָּשׂ (and the last and last is seized — round 47, the topic‑routed docket supplement) |
| sheviit_buying_land_slaves_with_money | אֵין לוֹקְחִים עֲבָדִים וְקַרְקָעוֹת (no buying slaves and land — round 47, the topic‑routed docket supplement) |
| sheviit_hide_oiled | עוֹר שֶׁסָּכוֹ בְּשֶׁמֶן שֶׁל שְׁבִיעִית (a hide oiled with seventh oil — round 47, the topic‑routed docket supplement) |
| sheviit_bathhouse_heated_with_straw | מֶרְחָץ שֶׁהֻסְּקָה בְּתֶבֶן (a bathhouse heated with straw — round 47, the topic‑routed docket supplement) |
| sheviit_aftergrowth | כָּל הַסְּפִיחִין אֲסוּרִין (all aftergrowth forbidden — round 47, the topic‑routed docket supplement) |
| sheviit_unguarded_herbs_bought_from_anyone | שֶׁאֵין כַּיּוֹצֵא בָהֶם נִשְׁמָר (for their like is not guarded — round 47, the topic‑routed docket supplement) |
| sheviit_removal_three_lands | שָׁלשׁ אֲרָצוֹת לַבִּעוּר (three lands for the removal — round 47, the topic‑routed docket supplement) |
| sheviit_removal_why_three_lands | עַד שֶׁיִּכְלֶה הָאַחֲרוֹן שֶׁבָּהּ (until the last in it is gone — round 47, the topic‑routed docket supplement) |
| sheviit_removal_olives_dates | כְּאַחַת לַזֵּיתִים וְלַתְּמָרִים (as one for olives and dates — round 47, the topic‑routed docket supplement) |
| sheviit_eat_on_guarded | אוֹכְלִין עַל הַמֻּפְקָר אֲבָל לֹא עַל הַשָּׁמוּר (eat on the ownerless not the guarded — round 47, the topic‑routed docket supplement) |
| sheviit_three_pickled_one_jar | הַכּוֹבֵשׁ שְׁלשָׁה כְבָשִׁים (one pickling three kinds — round 47, the topic‑routed docket supplement) |
| sheviit_gathering_grass_until | עַד שֶׁיִּיבַשׁ הַמָּתוֹק (until the sweet dries — round 47, the topic‑routed docket supplement) |
| sheviit_until_the_rains_idiom | עַד שֶׁתֵּרֵד רְבִיעָה שְׁנִיָּה (until the second rain falls — round 47, the topic‑routed docket supplement) |
| sheviit_removal_protocol | מְחַלֵּק מְזוֹן שָׁלשׁ סְעֻדּוֹת (he distributes three meals' food — round 47, the topic‑routed docket supplement) |
| sheviit_eating_after_removal | עֲנִיִּים אוֹכְלִין אַחַר הַבִּעוּר (the poor eat after the removal — round 47, the topic‑routed docket supplement) |
| sheviit_produce_inherited | אֵין הַחוֹטֵא נִשְׂכָּר (the sinner does not profit — round 47, the topic‑routed docket supplement) |
| shemittah_money_release_loans | מְשַׁמֶּטֶת אֶת הַמִּלְוֶה (releases the loan — round 47, the topic‑routed docket supplement) |
| shemittah_shop_credit_wage | הַקָּפַת הַחֲנוּת אֵינָהּ מְשַׁמֶּטֶת (shop credit is not released — round 47, the topic‑routed docket supplement) |
| shemittah_court_acts_pledge | וְכָל מַעֲשֵׂה בֵית דִּין אֵין מְשַׁמְּטִין (and every court act is not released — round 47, the topic‑routed docket supplement) |
| shemittah_prosbul | פְּרוֹזְבּוּל אֵינוֹ מְשַׁמֵּט (a prosbul does not release — round 47, the topic‑routed docket supplement) |
| shemittah_prosbul_text | מוֹסֵר אֲנִי לָכֶם (I hand over to you — round 47, the topic‑routed docket supplement) |
| shemittah_prosbul_dating | פְּרוֹזְבּוּל הַמֻּקְדָּם כָּשֵׁר (an antedated prosbul is valid — round 47, the topic‑routed docket supplement) |
| shemittah_prosbul_on_land | אֵין כּוֹתְבִין פְּרוֹזְבּוּל אֶלָּא עַל הַקַּרְקַע (a prosbul is written only on land — round 47, the topic‑routed docket supplement) |
| shemittah_beehive_as_land | כַּוֶּרֶת דְּבוֹרִים (a beehive — round 47, the topic‑routed docket supplement) |
| shemittah_returning_debt_in_seventh | יֹאמַר לוֹ מְשַׁמֵּט אֲנִי (he says to him: I release — round 47, the topic‑routed docket supplement) |
| shemittah_sages_pleased | רוּחַ חֲכָמִים נוֹחָה הֵימֶנּוּ (the sages' spirit is pleased with him — round 47, the topic‑routed docket supplement) |
| arakhin_gentile_valuer_valued | הַנָּכְרִי (the gentile — round 47, the topic‑routed docket supplement) |
| arakhin_dying_and_condemned | הַגּוֹסֵס וְהַיּוֹצֵא לֵהָרֵג (the dying and the one going out to be executed — round 47, the topic‑routed docket supplement) |
| arakhin_floor_ceiling | אֵין בָּעֲרָכִין פָּחוֹת מִסֶּלַע (no valuation under a sela — round 47, the topic‑routed docket supplement) |
| arakhin_five_selas_in_hand | הָיָה בְיָדָיו חָמֵשׁ סְלָעִים (he had five selas in hand — round 47, the topic‑routed docket supplement) |
| arakhin_offering_means_windfall | אֵין לַהֶקְדֵּשׁ בָּהֶן כְּלוּם (the sanctuary has nothing of them — round 47, the topic‑routed docket supplement) |
| arakhin_my_weight_upon_me | מִשְׁקָלִי עָלַי (my weight upon me — round 47, the topic‑routed docket supplement) |
| arakhin_hand_weight | מִשְׁקַל יָדִי עָלַי (my hand's weight upon me — round 47, the topic‑routed docket supplement) |
| arakhin_limb_soul_depends | דָּבָר שֶׁהַנְּשָׁמָה תְלוּיָה בוֹ (a thing the soul depends on — round 47, the topic‑routed docket supplement) |
| arakhin_worth_of_dead | שֶׁאֵין דָּמִים לַמֵּתִים (for the dead have no worth — round 47, the topic‑routed docket supplement) |
| arakhin_half_valuation_vs_valuation_of_half | חֲצִי עֶרְכִּי עָלַי (half my valuation upon me — round 47, the topic‑routed docket supplement) |
| arakhin_vower_or_valued_died | מֵת הַנּוֹדֵר וְהַנִּדָּר יִתְּנוּ הַיּוֹרְשִׁין (the vower and the valued died — the heirs pay — round 47, the topic‑routed docket supplement) |
| arakhin_object_vow_vs_sum_vow | שׁוֹר זֶה עוֹלָה (this ox is an olah — round 47, the topic‑routed docket supplement) |
| arakhin_assessment_days | שׁוּם הַיְתוֹמִים שְׁלשִׁים יוֹם (the orphans' assessment thirty days — round 47, the topic‑routed docket supplement) |
| arakhin_consecrated_with_ketubah_creditor | מוֹסִיף עוֹד דִּינָר וּפוֹדֶה (he adds a dinar and redeems — round 47, the topic‑routed docket supplement) |
| arakhin_seizure_leaves | נוֹתְנִין לוֹ מְזוֹן שְׁלשִׁים יוֹם (they leave him thirty days' food — round 47, the topic‑routed docket supplement) |
| arakhin_craftsman_tools_left | שְׁנֵי כְלֵי אֻמָּנוּת מִכָּל מִין וָמִין (two tools of each kind — round 47, the topic‑routed docket supplement) |
| arakhin_many_of_one_kind_few_of_another | נוֹתְנִין לוֹ שְׁנֵי מִינִין מִן הַמְרֻבֶּה (they give him two of the many kind — round 47, the topic‑routed docket supplement) |
| arakhin_sanctuary_place_and_hour | אֵין לַהֶקְדֵּשׁ אֶלָּא מְקוֹמוֹ וְשַׁעְתּוֹ (the sanctuary has only its place and its hour — round 47, the topic‑routed docket supplement) |
| arakhin_fifth_owner_only | הַבְּעָלִים נוֹתְנִים חֹמֶשׁ (the owner gives a fifth — round 47, the topic‑routed docket supplement) |
| arakhin_field_redeemed_by_son | גְּאָלָהּ בְּנוֹ יוֹצְאָה לְאָבִיו בַּיּוֹבֵל (his son redeemed it — it leaves to the father at the Jubilee — round 47, the topic‑routed docket supplement) |
| arakhin_field_redeemed_by_priest | יוֹצְאָה לְכָל אֶחָיו הַכֹּהֲנִים (it leaves to all his brother priests — round 47, the topic‑routed docket supplement) |
| arakhin_jubilee_unredeemed_field | נִקְרֵאת שְׂדֵה רְטוּשִׁים (it is called the abandoned field — round 47, the topic‑routed docket supplement) |
| arakhin_owner_opens_first | פְּתַח אַתָּה רִאשׁוֹן (you open first — round 47, the topic‑routed docket supplement) |
| arakhin_bid_of_an_issar | הֲרֵי הִיא שֶׁלִּי בְּאִסָּר (it is mine for an issar — round 47, the topic‑routed docket supplement) |
| arakhin_bidder_retracts | מְמַשְׁכְּנִין מִנְּכָסָיו עַד עֶשֶׂר (his property seized to ten — round 47, the topic‑routed docket supplement) |
| arakhin_owner_and_all_at_twenty | הַבְּעָלִים קוֹדְמִים (the owners come first — round 47, the topic‑routed docket supplement) |
| arakhin_fifth_arithmetic_twenty_five | בַּחֲמִשָּׁה וְעֶשְׂרִים הַבְּעָלִים נוֹתְנִים שְׁלשִׁים (at twenty‑five the owners give thirty — round 47, the topic‑routed docket supplement) |
| arakhin_fifth_arithmetic_twenty_six | שְׁלשִׁים וְאַחַת וְדִינָר (thirty‑one and a dinar — round 47, the topic‑routed docket supplement) |
| arakhin_devoting_all_property | וְאִם הֶחֱרִים אֶת כֻּלָּן (and if he devoted all of them — round 47, the topic‑routed docket supplement) |
| arakhin_within_wall_fields | חוּץ מִן הַשָּׂדוֹת (except the fields — round 47, the topic‑routed docket supplement) |
| arakhin_house_built_in_wall | בַּיִת הַבָּנוּי בַּחוֹמָה (a house built in the wall — round 47, the topic‑routed docket supplement) |
| arakhin_walled_city_roster | מֻקָּפוֹת חוֹמָה מִימוֹת יְהוֹשֻׁעַ בִּן נוּן (walled since the days of Joshua son of Nun — round 47, the topic‑routed docket supplement) |
| temurah_limbs_embryos | אֵין מְמִירִין אֵבָרִים בְּעֻבָּרִים (no substituting limbs for embryos — round 47, the topic‑routed docket supplement) |
| temurah_substitute_makes_substitute | וְלֹא תְמוּרָה עוֹשָׂה תְמוּרָה (and no substitute makes a substitute — round 47, the topic‑routed docket supplement) |
| temurah_community_offerings | וְקָרְבְּנוֹת הַצִּבּוּר אֵינָם עוֹשִׂים תְּמוּרָה (and the community's offerings make no substitute — round 47, the topic‑routed docket supplement) |
| temurah_holiness_on_permanent_blemish | שֶׁהַקְּדֻשָּׁה חָלָה עַל בַּעֲלַת מוּם קָבוּעַ (the holiness lands on a permanent blemish — round 47, the topic‑routed docket supplement) |
| temurah_inadvertent_as_deliberate | עָשָׂה שׁוֹגֵג כְּמֵזִיד בַּתְּמוּרָה (inadvertent as deliberate in substitution — round 47, the topic‑routed docket supplement) |
| temurah_shelamim_offspring_class | וְלַד שְׁלָמִים (a peace offering's offspring — round 47, the topic‑routed docket supplement) |
| temurah_female_for_olah_bore_male | הַמַּפְרִישׁ נְקֵבָה לְעוֹלָה (one setting aside a female for an olah — round 47, the topic‑routed docket supplement) |
| temurah_firstborn_tithe_substitute | הֲרֵי אֵלּוּ כִּבְכוֹר וּכְמַעֲשֵׂר (these are as firstborn and as tithe — round 47, the topic‑routed docket supplement) |
| temurah_firstborn_tithe_redemption | חוּץ מִן הַבְּכוֹר וּמִן הַמַּעֲשֵׂר (except the firstborn and the tithe — round 47, the topic‑routed docket supplement) |
| temurah_outwitting_firstborn | כֵּיצַד מַעֲרִימִים עַל הַבְּכוֹר (how does one outwit the firstborn — round 47, the topic‑routed docket supplement) |
| temurah_two_males_born | יָלְדָה שְׁנֵי זְכָרִים (she bore two males — round 47, the topic‑routed docket supplement) |
| temurah_utterance_order | הָאוֹמֵר וְלָדָהּ שֶׁל זוֹ עוֹלָה (one saying: her offspring is an olah — round 47, the topic‑routed docket supplement) |
| temurah_substitute_of_olah_and_shelamim | תְּמוּרַת עוֹלָה וּתְמוּרַת שְׁלָמִים (the substitute of an olah and of a peace offering — round 47, the topic‑routed docket supplement) |
| temurah_formulas | הֲרֵי זוֹ תַחַת זוֹ (this instead of that — round 47, the topic‑routed docket supplement) |
| temurah_unnamed_object | תַּחַת חַטָּאת לֹא אָמַר כְּלוּם (instead of a sin offering — he said nothing — round 47, the topic‑routed docket supplement) |
| temurah_altar_holy_vs_upkeep | שֶׁקָּדְשֵׁי מִזְבֵּחַ עוֹשִׂים תְּמוּרָה (the altar's consecrations make substitutes — round 47, the topic‑routed docket supplement) |
| temurah_unspecified_consecration | שֶׁסְּתָם הֶקְדֵּשׁוֹת לְבֶדֶק הַבַּיִת (unspecified consecrations to the upkeep — round 47, the topic‑routed docket supplement) |
| temurah_consecrated_died | וְאִם מֵתוּ יִקָּבְרוּ (and if they died they are buried — round 47, the topic‑routed docket supplement) |
| maaser_behemah_joining_distance | שִׁשָּׁה עָשָׂר מִיל (sixteen mil — round 47, the topic‑routed docket supplement) |
| maaser_behemah_jordan_divides | הַיַּרְדֵּן מַפְסִיק (the Jordan divides — round 47, the topic‑routed docket supplement) |
| maaser_behemah_bought_or_gifted | הַלָּקוּחַ אוֹ שֶׁנִּתַּן לוֹ מַתָּנָה פָּטוּר (the bought or the gifted is exempt — round 47, the topic‑routed docket supplement) |
| maaser_behemah_partners_surcharge | שֶׁחַיָּבִין בַּקָּלְבּוֹן פְּטוּרִין מִמַּעְשַׂר בְּהֵמָה (liable to the surcharge, exempt from the tithe — round 47, the topic‑routed docket supplement) |
| maaser_behemah_excluded_kinds | חוּץ מִן הַכִּלְאַיִם וְהַטְּרֵפָה (except the mixed kinds and the torn — round 47, the topic‑routed docket supplement) |
| maaser_behemah_orphan_definition | אֵיזֶהוּ יָתוֹם (what is an orphan — round 47, the topic‑routed docket supplement) |
| maaser_behemah_threshing_seasons | שָׁלשׁ גְּרָנוֹת לְמַעְשַׂר בְּהֵמָה (three threshing seasons for the animal tithe — round 47, the topic‑routed docket supplement) |
| maaser_behemah_new_year | בְּאֶחָד בֶּאֱלוּל רֹאשׁ הַשָּׁנָה לְמַעְשַׂר בְּהֵמָה (the first of Elul is the new year for the animal tithe — round 47, the topic‑routed docket supplement) |
| maaser_behemah_year_boundary | כָּל הַנּוֹלָדִים מֵאֶחָד בְּתִשְׁרֵי (all born from the first of Tishrei — round 47, the topic‑routed docket supplement) |
| maaser_behemah_season_office | הִגִּיעַ הַגֹּרֶן לֹא יִשְׁחֹט (the season arrived — he may not slaughter — round 47, the topic‑routed docket supplement) |
| maaser_behemah_two_out_as_one | יָצְאוּ שְׁנַיִם כְּאֶחָד (two came out as one — round 47, the topic‑routed docket supplement) |
| maaser_behemah_error_ninth_tenth_eleventh | שְׁלָשְׁתָּן מְקֻדָּשִׁין (all three are sanctified — round 47, the topic‑routed docket supplement) |
| maaser_behemah_eleventh_status | וְאַחַד עָשָׂר קָרֵב שְׁלָמִים (and the eleventh is offered a peace offering — round 47, the topic‑routed docket supplement) |
| maaser_behemah_eleventh_rule | כָּל שֶׁלֹּא נֶעֱקַר שֵׁם עֲשִׂירִי מִמֶּנּוּ (wherever the name tenth was not uprooted from it — round 47, the topic‑routed docket supplement) |
| ribbit_lender_dwells_free | לֹא יָדוּר בַּחֲצֵרוֹ חִנָּם (he may not dwell in his courtyard free — round 47, the topic‑routed docket supplement) |
| ribbit_increase_on_rent_vs_sale | מַרְבִּין עַל הַשָּׂכָר וְאֵין מַרְבִּין עַל הַמֶּכֶר (increase on rent, no increase on sale — round 47, the topic‑routed docket supplement) |
| ribbit_field_forfeit_after_three_years | וְכָךְ הָיָה בַּיְתוֹס בֶּן זוֹנִין עוֹשֶׂה (and so Boethus b. Zonin did — round 47, the topic‑routed docket supplement) |
| ribbit_shopkeeper_half_profit | אֵין מוֹשִׁיבִין חֶנְוָנִי לְמַחֲצִית שָׂכָר (no shopkeeper set for half the profit — round 47, the topic‑routed docket supplement) |
| ribbit_calves_at_half | מְגַדְּלִין אוֹתָן עַד שֶׁיְּהוּ מְשַׁלְּשִׁין (raised until they reach a third — round 47, the topic‑routed docket supplement) |
| ribbit_appraise_working_animal | שָׁמִין פָּרָה וַחֲמוֹר (they appraise a cow and a donkey — round 47, the topic‑routed docket supplement) |
| ribbit_iron_sheep | אֵין מְקַבְּלִין צֹאן בַּרְזֶל מִיִּשְׂרָאֵל (iron sheep not accepted from an Israelite — round 47, the topic‑routed docket supplement) |
| ribbit_lending_gentiles_money | מִדַּעַת הַנָּכְרִי (with the gentile's knowledge — round 47, the topic‑routed docket supplement) |
| ribbit_forward_price | אֵין פּוֹסְקִין עַל הַפֵּרוֹת עַד שֶׁיֵּצֵא הַשַּׁעַר (no price is fixed on produce until the rate is out — round 47, the topic‑routed docket supplement) |
| ribbit_first_to_reapers | פּוֹסֵק עִמּוֹ עַל הַגָּדִישׁ (he fixes with him on the stack — round 47, the topic‑routed docket supplement) |
| ribbit_wheat_for_wheat_sharecroppers | חִטִּים בְּחִטִּין לְזֶרַע (wheat for wheat for seed — round 47, the topic‑routed docket supplement) |
| ribbit_lend_kor_until_threshing | הַלְוֵנִי כּוֹר חִטִּין (lend me a kor of wheat — round 47, the topic‑routed docket supplement) |
| ribbit_labor_exchange | נַכֵּשׁ עִמִּי וַאֲנַכֵּשׁ עִמָּךְ (weed with me and I will weed with you — round 47, the topic‑routed docket supplement) |
| ribbit_advance_and_after | יֵשׁ רִבִּית מֻקְדֶּמֶת וְיֵשׁ רִבִּית מְאֻחֶרֶת (there is advance interest and there is after‑interest — round 47, the topic‑routed docket supplement) |
| ribbit_of_words | יֵשׁ רִבִּית דְּבָרִים (there is interest of words — round 47, the topic‑routed docket supplement) |

## 3. The fixed phrases read as program parts

*Torah verses with the form* and *whole Bible* count the verses that contain the phrase by its consonants (the pattern in the script), in every sense — a count of the form, not a hand sort of its uses; the single words ("when", "if", "or") carry their everyday senses too. The example is the first verse that carries the form in the law's own territory where the first Torah hit is a story's lookalike (the seats in the script's HINT table), otherwise the first in the Torah, or the first in the Bible when the Torah has none.

| program part | Hebrew ("English") | what it does | Torah verses with the form | whole Bible | example | the verse, Hebrew first (each word glossed) | the shelf's English |
|---|---|---|---|---|---|---|---|
| HEADER — a law block opens | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה לֵּאמֹר ("and the LORD spoke to Moses, saying") | the header of a law block: who speaks, to whom, and that speech follows | 70 | 70 | Exodus 6:10 | וַ/יְדַבֵּר("and speak") יְהוָה("the LORD") אֶל("to") מֹשֶׁה("Moses") לֵּ/אמֹר("to say") | And the LORD spoke unto Moses, saying: |
| HEADER — speech frame | לֵאמֹר ("saying") | the frame between the narrator and the quoted words (law is speech) | 298 | 897 | Genesis 1:22 | וַ/יְבָרֶךְ("and to kneel") אֹתָ/ם("[object] their/them") אֱלֹהִים("God") לֵ/אמֹר("to say") פְּרוּ("to bear fruit") וּ/רְבוּ("and to increase") וּ/מִלְאוּ("and to fill or") אֶת("[object]") הַ/מַּיִם("the water") בַּ/יַּמִּים("in a sea") וְ/הָ/עוֹף("and the a bird") יִרֶב("to increase") בָּ/אָרֶץ("in land") | And God blessed them, saying: ‘Be fruitful, and multiply, and fill the waters in the seas, and let fowl multiply in the earth.' |
| HEADER — section title | זֹאת הַתּוֹרָה / זֹאת חֻקַּת ("this is the law of / this is the statute of") | a titled section: the law of the burnt offering, the statute of the Passover | 16 | 17 | Exodus 12:43 | וַ/יֹּאמֶר("and say") יְהוָה("the LORD") אֶל("to") מֹשֶׁה("Moses") וְ/אַהֲרֹן("and Aharon") זֹאת("this") חֻקַּת("{an enactment") הַ/פָּסַח("the a pretermissio") כָּל("all") בֶּן("son") נֵכָר("foreign") לֹא("not") יֹאכַל("to eat") בּ/וֹ("? his/him") | And the LORD said unto Moses and Aaron: ‘This is the ordinance of the passover: there shall no alien eat thereof; |
| HEADER — ledger of a line | אֵלֶּה תוֹלְדֹת ("these are the generations of") | a genealogy ledger opens | 3 | 3 | Genesis 2:4 | אֵלֶּה("these") תוֹלְדוֹת("plural only) d") הַ/שָּׁמַיִם("the the sky") וְ/הָ/אָרֶץ("and the land") בְּ/הִבָּרְאָ/ם("in absolutely) to their/them") בְּ/יוֹם("in day") עֲשׂוֹת("do/make") יְהוָה("the LORD") אֱלֹהִים("God") אֶרֶץ("land") וְ/שָׁמָיִם("and the sky") | These are the generations of the heaven and of the earth when they were created, in the day that the LORD God made earth and heaven. |
| HEADER — register of names | וְאֵלֶּה שְׁמוֹת ("and these are the names of") | a name register opens | 14 | 20 | Genesis 25:13 | וְ/אֵלֶּה("and these") שְׁמוֹת("name") בְּנֵי("son") יִשְׁמָעֵאל("Jishmael") בִּ/שְׁמֹתָ/ם("in name their/them") לְ/תוֹלְדֹתָ/ם("to plural only) d their/them") בְּכֹר("firstborn") יִשְׁמָעֵאל("Jishmael") נְבָיֹת("Nebajoth") וְ/קֵדָר("and Kedar") וְ/אַדְבְּאֵל("and Adbeel") וּ/מִבְשָׂם("and Mibsam") | And these are the names of the sons of Ishmael, by their names, according to their generations: the first‑born of Ishmael, Nebaioth; and Kedar, and Adbeel, and Mibsam, |
| HEADER — census total | אֵלֶּה פְּקוּדֵי ("these are the counted of") | a census table closes with its total | 7 | 7 | Exodus 38:21 | אֵלֶּה("these") פְקוּדֵי("to visit") הַ/מִּשְׁכָּן("the a residence") מִשְׁכַּן("a residence") הָ/עֵדֻת("the testimony") אֲשֶׁר("which") פֻּקַּד("to visit") עַל("on") פִּי("the mouth") מֹשֶׁה("Moses") עֲבֹדַת("work of any ki") הַ/לְוִיִּם("the a Levite or de") בְּ/יַד("in hand") אִיתָמָר("Ithamar") בֶּן("son") אַהֲרֹן("Aharon") הַ/כֹּהֵן("the literally one ") | These are the accounts of the tabernacle, even the tabernacle of the testimony, as they were rendered according to the commandment of Moses, through the service of the Levites, by the hand of Ithamar, the son of Aaron the priest. |
| CONDITION — case opener | כִּי (first word of the verse) ("when") | a law case opens: "when a man ..." | 231 | 1034 | Exodus 21:2 | כִּי("for/when") תִקְנֶה("to erect") עֶבֶד("a servant") עִבְרִי("an Eberite") שֵׁשׁ("six") שָׁנִים("year") יַעֲבֹד("to work") וּ/בַ/שְּׁבִעִת("and in seventh") יֵצֵא("go out") לַ/חָפְשִׁי("to exempt") חִנָּם("gratis") | If thou buy a Hebrew servant, six years he shall serve; and in the seventh he shall go out free for nothing. |
| CONDITION — the case's subject | אִישׁ / אָדָם / נֶפֶשׁ / אִשָּׁה + כִּי ("a man / a person / a soul / a woman, when") | the role the case is about, then its trigger | 25 | 36 | Leviticus 1:2 | דַּבֵּר("speak") אֶל("to") בְּנֵי("son") יִשְׂרָאֵל("Israel") וְ/אָמַרְתָּ("and say") אֲלֵ/הֶם("to their/them") אָדָם("ruddy i.e. a h") כִּי("for/when") יַקְרִיב("to approach") מִ/כֶּם("from from your/you(pl)") קָרְבָּן("something brou") לַ/יהוָה("to the LORD") מִן("from") הַ/בְּהֵמָה("the a dumb beast") מִן("from") הַ/בָּקָר("the beef cattle or") וּ/מִן("and from") הַ/צֹּאן("the a collective n") תַּקְרִיבוּ("to approach") אֶת("[object]") קָרְבַּנְ/כֶם("something brou your/you(pl)") | Speak unto the children of Israel, and say unto them: When any man of you bringeth an offering unto the LORD, ye shall bring your offering of the cattle, even of the herd or of the flock. |
| CONDITION — future case | וְהָיָה כִּי ("and it shall be, when") | a case set in a later phase | 19 | 38 | Deuteronomy 26:1 | וְ/הָיָה("and be") כִּי("for/when") תָבוֹא("come") אֶל("to") הָ/אָרֶץ("the land") אֲשֶׁר("which") יְהוָה("the LORD") אֱלֹהֶי/ךָ("God your/you") נֹתֵן("give") לְ/ךָ("? your/you") נַחֲלָה("something inhe") וִ/ירִשְׁתָּ/הּ("and to occupy her") וְ/יָשַׁבְתָּ("and to sit down") בָּ/הּ("? her") | And it shall be, when thou art come in unto the land which the LORD thy God giveth thee for an inheritance, and dost possess it, and dwell therein; |
| BRANCH — if | אִם ("if") | a branch inside the case | 272 | 824 | Exodus 21:3 | אִם("if") בְּ/גַפּ/וֹ("in the back his/him") יָבֹא("come") בְּ/גַפּ/וֹ("in the back his/him") יֵצֵא("go out") אִם("if") בַּעַל("a master") אִשָּׁה("woman") הוּא("he/it") וְ/יָצְאָה("and go out") אִשְׁתּ/וֹ("woman his/him") עִמּ/וֹ("adverb or prep his/him") | If he come in by himself, he shall go out by himself; if he be married, then his wife shall go out with him. |
| BRANCH — and if | וְאִם ("and if") | the next branch | 139 | 269 | Exodus 21:5 | וְ/אִם("and if") אָמֹר("say") יֹאמַר("say") הָ/עֶבֶד("the a servant") אָהַבְתִּי("to have affect") אֶת("[object]") אֲדֹנִ/י("sovereign my/me") אֶת("[object]") אִשְׁתִּ/י("woman my/me") וְ/אֶת("and [object]") בָּנָ/י("son my/me") לֹא("not") אֵצֵא("go out") חָפְשִׁי("exempt") | But if the servant shall plainly say: I love my master, my wife, and my children; I will not go out free; |
| BRANCH — or | אוֹ ("or") | alternatives inside one branch | 157 | 218 | Exodus 21:4 | אִם("if") אֲדֹנָי/ו("sovereign his/him") יִתֶּן("give") ל/וֹ("? his/him") אִשָּׁה("woman") וְ/יָלְדָה("and to bear young") ל/וֹ("? his/him") בָנִים("son") אוֹ("desire") בָנוֹת("a daughter") הָ/אִשָּׁה("the woman") וִ/ילָדֶי/הָ("and something born her") תִּהְיֶה("be") לַ/אדֹנֶי/הָ("to sovereign her") וְ/הוּא("and he/it") יֵצֵא("go out") בְ/גַפּ/וֹ("in the back his/him") | If his master give him a wife, and she bear him sons or daughters; the wife and her children shall be her master's, and he shall go out by himself. |
| TYPE LABEL — it is a ... | ... הוּא / הִוא ("it is a [burnt offering / sin offering / guilt offering / most holy / unclean ...]") | the text labels an item with its class | 75 | 93 | Leviticus 1:13 | וְ/הַ/קֶּרֶב("and the the nearest pa") וְ/הַ/כְּרָעַיִם("and the the leg") יִרְחַץ("to lave") בַּ/מָּיִם("in water") וְ/הִקְרִיב("and to approach") הַ/כֹּהֵן("the literally one ") אֶת("[object]") הַ/כֹּל("the all") וְ/הִקְטִיר("and to smoke") הַ/מִּזְבֵּחָ/ה("the an altar (directional)") עֹלָה("a step or") הוּא("he/it") אִשֵּׁה("a burnt‑offeri") רֵיחַ("odor") נִיחֹחַ("restful") לַ/יהוָה("to the LORD") | But the inwards and the legs shall he wash with water; and the priest shall offer the whole, and make it smoke upon the altar; it is a burnt‑offering, an offering made by fire, of a sweet savour unto the LORD. |
| DECLARATION — a name written | וַיִּקְרָא שֵׁם / וַיִּקְרָא אֶת שְׁמוֹ / וַתִּקְרָא ("and he called the name / and she called his name") | a name entered on the register, usually with its reason | 30 | 46 | Genesis 4:25 | וַ/יֵּדַע("and know") אָדָם("Adam the name ") עוֹד("again") אֶת("[object]") אִשְׁתּ/וֹ("woman his/him") וַ/תֵּלֶד("and to bear young") בֵּן("son") וַ/תִּקְרָא("and call") אֶת("[object]") שְׁמ/וֹ("name his/him") שֵׁת("Sheth") כִּי("for/when") שָׁת("to place") לִ/י("? my/me") אֱלֹהִים("God") זֶרַע("seed") אַחֵר("hinder") תַּחַת("the bottom") הֶבֶל("Hebel") כִּי("for/when") הֲרָג/וֹ("to smite with  his/him") קָיִן("Kajin") | And Adam knew his wife again; and she bore a son, and called his name Seth: ‘for God hath appointed me another seed instead of Abel; for Cain slew him.' |
| CONSTANT — a unit defined | עֶשְׂרִים גֵּרָה הַשֶּׁקֶל ("twenty gerah is the shekel") | one unit fixed in terms of another; no absolute size anywhere | 4 | 5 | Exodus 30:13 | זֶה("this") יִתְּנוּ("give") כָּל("all") הָ/עֹבֵר("the to cross over") עַל("on") הַ/פְּקֻדִים("the to visit") מַחֲצִית("a halving or t") הַ/שֶּׁקֶל("the probably a wei") בְּ/שֶׁקֶל("in probably a wei") הַ/קֹּדֶשׁ("the a sacred place") עֶשְׂרִים("twenty") גֵּרָה("a gerah or sma") הַ/שֶּׁקֶל("the probably a wei") מַחֲצִית("a halving or t") הַ/שֶּׁקֶל("the probably a wei") תְּרוּמָה("a present") לַ/יהוָה("to the LORD") | This they shall give, every one that passeth among them that are numbered, half a shekel after the shekel of the sanctuary - the shekel is twenty gerahs - half a shekel for an offering to the LORD. |
| SCOPE — permanent | חֻקַּת עוֹלָם ("a statute forever") | the law flagged permanent | 16 | 16 | Exodus 12:14 | וְ/הָיָה("and be") הַ/יּוֹם("the day") הַ/זֶּה("the this") לָ/כֶם("? your/you(pl)") לְ/זִכָּרוֹן("to a memento") וְ/חַגֹּתֶם("and to move in aci") אֹת/וֹ("[object] his/him") חַג("a festival") לַ/יהוָה("to the LORD") לְ/דֹרֹתֵי/כֶם("to a revolution o your/you(pl)") חֻקַּת("{an enactment") עוֹלָם("concealed") תְּחָגֻּ/הוּ("to move in aci his/him") | And this day shall be unto you for a memorial, and ye shall keep it a feast to the LORD; throughout your generations ye shall keep it a feast by an ordinance for ever. |
| SCOPE — every generation | לְדֹרֹתֵיכֶם / לְדֹרֹתָם ("throughout your / their generations") | the law flagged as binding every generation | 40 | 40 | Genesis 9:12 | וַ/יֹּאמֶר("and say") אֱלֹהִים("God") זֹאת("this") אוֹת("a signal") הַ/בְּרִית("the a compact") אֲשֶׁר("which") אֲנִי("I") נֹתֵן("give") בֵּינִ/י("between my/me") וּ/בֵינֵי/כֶם("and between your/you(pl)") וּ/בֵין("and between") כָּל("all") נֶפֶשׁ("a breathing cr") חַיָּה("alive") אֲשֶׁר("which") אִתְּ/כֶם("nearness your/you(pl)") לְ/דֹרֹת("to a revolution o") עוֹלָם("concealed") | And God said: ‘This is the token of the covenant which I make between Me and you and every living creature that is with you, for perpetual generations: |
| SCOPE — one law for all | תּוֹרָה אַחַת / מִשְׁפָּט אֶחָד / חֻקָּה אַחַת ("one law / one rule / one statute") | equal application: native and stranger alike | 7 | 7 | Exodus 12:49 | תּוֹרָה("law") אַחַת("one") יִהְיֶה("be") לָ/אֶזְרָח("to a spontaneous ") וְ/לַ/גֵּר("and to a guest") הַ/גָּר("the to turn aside ") בְּ/תוֹכְ/כֶם("in a bisection your/you(pl)") | One law shall be to him that is homeborn, and unto the stranger that sojourneth among you.' |
| SCOPE — everywhere | בְּכֹל מוֹשְׁבֹתֵיכֶם ("in all your dwellings") | the law's place scope: not only at the sanctuary | 6 | 6 | Exodus 12:20 | כָּל("all") מַחְמֶצֶת("ferment") לֹא("not") תֹאכֵלוּ("to eat") בְּ/כֹל("in all") מוֹשְׁבֹתֵי/כֶם("a seat your/you(pl)") תֹּאכְלוּ("to eat") מַצּוֹת("sweetness") | Ye shall eat nothing leavened; in all your habitations shall ye eat unleavened bread.' |
| CLOCK — the day tick | וַיְהִי עֶרֶב וַיְהִי בֹקֶר ("and there was evening and there was morning") | the day counter advances | 6 | 6 | Genesis 1:5 | וַ/יִּקְרָא("and call") אֱלֹהִים("God") לָ/אוֹר("to illumination o") יוֹם("day") וְ/לַ/חֹשֶׁךְ("and to the dark") קָרָא("call") לָיְלָה("a twist") וַ/יְהִי("and be") עֶרֶב("dusk") וַ/יְהִי("and be") בֹקֶר("dawn") יוֹם("day") אֶחָד("one") | And God called the light Day, and the darkness He called Night. And there was evening and there was morning, one day. |
| CLOCK — day of the month | לַחֹדֶשׁ ("of the month") | a date stamp's day field | 31 | 97 | Genesis 7:11 | בִּ/שְׁנַת("in year") שֵׁשׁ("six") מֵאוֹת("a hundred") שָׁנָה("year") לְ/חַיֵּי("to alive") נֹחַ("Noach") בַּ/חֹדֶשׁ("in month") הַ/שֵּׁנִי("the double") בְּ/שִׁבְעָה("in seven") עָשָׂר("ten") יוֹם("day") לַ/חֹדֶשׁ("to month") בַּ/יּוֹם("in day") הַ/זֶּה("the this") נִבְקְעוּ("to cleave") כָּל("all") מַעְיְנֹת("a fountain") תְּהוֹם("an abyss") רַבָּה("many") וַ/אֲרֻבֹּת("and a lattice") הַ/שָּׁמַיִם("the the sky") נִפְתָּחוּ("to open wide") | In the six hundredth year of Noah's life, in the second month, on the seventeenth day of the month, on the same day were all the fountains of the great deep broken up, and the windows of heaven were opened. |
| CLOCK — the year | בִּשְׁנַת ("in the year of") | a date stamp's year field | 5 | 77 | Genesis 7:11 | בִּ/שְׁנַת("in year") שֵׁשׁ("six") מֵאוֹת("a hundred") שָׁנָה("year") לְ/חַיֵּי("to alive") נֹחַ("Noach") בַּ/חֹדֶשׁ("in month") הַ/שֵּׁנִי("the double") בְּ/שִׁבְעָה("in seven") עָשָׂר("ten") יוֹם("day") לַ/חֹדֶשׁ("to month") בַּ/יּוֹם("in day") הַ/זֶּה("the this") נִבְקְעוּ("to cleave") כָּל("all") מַעְיְנֹת("a fountain") תְּהוֹם("an abyss") רַבָּה("many") וַ/אֲרֻבֹּת("and a lattice") הַ/שָּׁמַיִם("the the sky") נִפְתָּחוּ("to open wide") | In the six hundredth year of Noah's life, in the second month, on the seventeenth day of the month, on the same day were all the fountains of the great deep broken up, and the windows of heaven were opened. |
| TIMER — the eighth day | בַּיּוֹם הַשְּׁמִינִי ("on the eighth day") | a timer fires: circumcision, the leper's offering, the installation's end | 6 | 9 | Exodus 22:29 | כֵּן("so") תַּעֲשֶׂה("do/make") לְ/שֹׁרְ/ךָ("to a bullock your/you") לְ/צֹאנֶ/ךָ("to a collective n your/you") שִׁבְעַת("seven") יָמִים("day") יִהְיֶה("be") עִם("adverb or prep") אִמּ/וֹ("mother his/him") בַּ/יּוֹם("in day") הַ/שְּׁמִינִי("the eight") תִּתְּנ/וֹ("give his/him") לִ/י("? my/me") | Likewise shalt thou do with thine oxen, and with thy sheep; seven days it shall be with its dam; on the eighth day thou shalt give it Me. |
| TIMER — seven days | שִׁבְעַת יָמִים ("seven days") | a timer's length | 53 | 76 | Genesis 8:10 | וַ/יָּחֶל("and to twist or wh") עוֹד("again") שִׁבְעַת("seven") יָמִים("day") אֲחֵרִים("hinder") וַ/יֹּסֶף("and to add or augm") שַׁלַּח("to send away") אֶת("[object]") הַ/יּוֹנָה("the a dove") מִן("from") הַ/תֵּבָה("the a box") | And he stayed yet other seven days; and again he sent forth the dove out of the ark. |
| TIMER — status with an expiry | עַד הָעֶרֶב ("until the evening") | a status that clears at the day boundary | 31 | 42 | Leviticus 11:24 | וּ/לְ/אֵלֶּה("and to these") תִּטַּמָּאוּ("to be foul") כָּל("all") הַ/נֹּגֵעַ("the to touch") בְּ/נִבְלָתָ/ם("in a flabby thing their/them") יִטְמָא("to be foul") עַד("until") הָ/עָרֶב("the dusk") | And by these ye shall become unclean; whosoever toucheth the carcass of them shall be unclean until even. |
| GATE — the land | כִּי תָבֹא(וּ) אֶל הָאָרֶץ ("when you come into the land") | a law that waits for a phase | 6 | 6 | Exodus 12:25 | וְ/הָיָה("and be") כִּי("for/when") תָבֹאוּ("come") אֶל("to") הָ/אָרֶץ("the land") אֲשֶׁר("which") יִתֵּן("give") יְהוָה("the LORD") לָ/כֶם("? your/you(pl)") כַּ/אֲשֶׁר("as which") דִּבֵּר("speak") וּ/שְׁמַרְתֶּם("and to hedge about") אֶת("[object]") הָ/עֲבֹדָה("the work of any ki") הַ/זֹּאת("the this") | And it shall come to pass, when ye be come to the land which the LORD will give you, according as He hath promised, that ye shall keep this service. |
| GATE — the land (second form) | בְּבֹאֲכֶם אֶל הָאָרֶץ ("when you come into the land") | the same gate, infinitive form | 1 | 1 | Numbers 15:18 | דַּבֵּר("speak") אֶל("to") בְּנֵי("son") יִשְׂרָאֵל("Israel") וְ/אָמַרְתָּ("and say") אֲלֵ/הֶם("to their/them") בְּ/בֹאֲ/כֶם("in come your/you(pl)") אֶל("to") הָ/אָרֶץ("the land") אֲשֶׁר("which") אֲנִי("I") מֵבִיא("come") אֶתְ/כֶם("[object] your/you(pl)") שָׁמָּ/ה("there (directional)") | Speak unto the children of Israel, and say unto them: When ye come into the land whither I bring you, |
| GATE — the border enlarged | כִּי יַרְחִיב ("when He enlarges") | a rule switched on or off by the border's change | 1 | 1 | Deuteronomy 12:20 | כִּי("for/when") יַרְחִיב("to broaden") יְהוָה("the LORD") אֱלֹהֶי/ךָ("God your/you") אֶת("[object]") גְּבוּלְ/ךָ("a cord your/you") כַּ/אֲשֶׁר("as which") דִּבֶּר("speak") לָ/ךְ("? your/you") וְ/אָמַרְתָּ("and say") אֹכְלָה("to eat") בָשָׂר("flesh") כִּי("for/when") תְאַוֶּה("to wish for") נַפְשְׁ/ךָ("a breathing cr your/you") לֶ/אֱכֹל("to to eat") בָּשָׂר("flesh") בְּ/כָל("in all") אַוַּת("longing") נַפְשְׁ/ךָ("a breathing cr your/you") תֹּאכַל("to eat") בָּשָׂר("flesh") | When the LORD thy God shall enlarge thy border, as He hath promised thee, and thou shalt say: ‘I will eat flesh', because thy soul desireth to eat flesh; thou mayest eat flesh, after all the desire of thy soul. |
| RECEIPT — the full stamp | כַּאֲשֶׁר צִוָּה יְהוָה אֶת מֹשֶׁה ("as the LORD commanded Moses") | a performed step closed against its spec | 38 | 41 | Exodus 12:28 | וַ/יֵּלְכוּ("and to walk") וַ/יַּעֲשׂוּ("and do/make") בְּנֵי("son") יִשְׂרָאֵל("Israel") כַּ/אֲשֶׁר("as which") צִוָּה("command") יְהוָה("the LORD") אֶת("[object]") מֹשֶׁה("Moses") וְ/אַהֲרֹן("and Aharon") כֵּן("so") עָשׂוּ("do/make") | And the children of Israel went and did so; as the LORD had commanded Moses and Aaron, so did they. |
| RECEIPT — the short stamp | כַּאֲשֶׁר צִוָּה ("as [he] commanded") | the stamp in any form | 60 | 75 | Genesis 7:9 | שְׁנַיִם("two") שְׁנַיִם("two") בָּאוּ("come") אֶל("to") נֹחַ("Noach") אֶל("to") הַ/תֵּבָה("the a box") זָכָר("remembered") וּ/נְקֵבָה("and female") כַּ/אֲשֶׁר("as which") צִוָּה("command") אֱלֹהִים("God") אֶת("[object]") נֹחַ("Noach") | there went in two and two unto Noah into the ark, male and female, as God commanded Noah. |
| RECEIPT — so he did | כֵּן עָשָׂה / כֵּן עָשׂוּ ("so he did / so they did") | the receipt's second form | 19 | 28 | Genesis 6:22 | וַ/יַּעַשׂ("and do/make") נֹחַ("Noach") כְּ/כֹל("as all") אֲשֶׁר("which") צִוָּה("command") אֹת/וֹ("[object] his/him") אֱלֹהִים("God") כֵּן("so") עָשָׂה("do/make") | Thus did Noah; according to all that God commanded him, so did he. |
| RECEIPT — the world's | וַיְהִי כֵן ("and it was so") | the receipt when the world, not a person, performs the word | 6 | 9 | Genesis 1:7 | וַ/יַּעַשׂ("and do/make") אֱלֹהִים("God") אֶת("[object]") הָ/רָקִיעַ("the an expanse") וַ/יַּבְדֵּל("and to divide") בֵּין("between") הַ/מַּיִם("the water") אֲשֶׁר("which") מִ/תַּחַת("from the bottom") לָ/רָקִיעַ("to an expanse") וּ/בֵין("and between") הַ/מַּיִם("the water") אֲשֶׁר("which") מֵ/עַל("from on") לָ/רָקִיעַ("to an expanse") וַ/יְהִי("and be") כֵן("so") | And God made the firmament, and divided the waters which were under the firmament from the waters which were above the firmament; and it was so. |
| RECEIPT — the departure flag | אֲשֶׁר לֹא צִוָּה ("which He had not commanded") | the stamp's negative: a run that departed from its spec | 1 | 1 | Leviticus 10:1 | וַ/יִּקְחוּ("and take") בְנֵי("son") אַהֲרֹן("Aharon") נָדָב("Nadab") וַ/אֲבִיהוּא("and Abihu") אִישׁ("man") מַחְתָּת/וֹ("a pan for live his/him") וַ/יִּתְּנוּ("and give") בָ/הֵן("in they their/them") אֵשׁ("fire") וַ/יָּשִׂימוּ("and to put") עָלֶי/הָ("on her") קְטֹרֶת("a fumigation") וַ/יַּקְרִבוּ("and to approach") לִ/פְנֵי("to face") יְהוָה("the LORD") אֵשׁ("fire") זָרָה("to turn aside") אֲשֶׁר("which") לֹא("not") צִוָּה("command") אֹתָ/ם("[object] their/them") | And Nadab and Abihu, the sons of Aaron, took each of them his censer, and put fire therein, and laid incense thereon, and offered strange fire before the LORD, which He had not commanded them. |
| CALL — by rule | כַּמִּשְׁפָּט ("according to the rule") | a procedure called by its defined rule, not restated | 15 | 37 | Leviticus 5:10 | וְ/אֶת("and [object]") הַ/שֵּׁנִי("the double") יַעֲשֶׂה("do/make") עֹלָה("a step or") כַּ/מִּשְׁפָּט("as a verdict") וְ/כִפֶּר("and to cover") עָלָי/ו("on his/him") הַ/כֹּהֵן("the literally one ") מֵ/חַטָּאת/וֹ("from an offence his/him") אֲשֶׁר("which") חָטָא("to miss") וְ/נִסְלַח("and to forgive") ל/וֹ("? his/him") | And he shall prepare the second for a burnt‑offering, according to the ordinance; and the priest shall make atonement for him as concerning his sin which he hath sinned, and he shall be forgiven. |
| CALL — the whole spec | כְּכָל אֲשֶׁר ("according to all that") | a pointer to a whole earlier specification | 24 | 74 | Genesis 6:22 | וַ/יַּעַשׂ("and do/make") נֹחַ("Noach") כְּ/כֹל("as all") אֲשֶׁר("which") צִוָּה("command") אֹת/וֹ("[object] his/him") אֱלֹהִים("God") כֵּן("so") עָשָׂה("do/make") | Thus did Noah; according to all that God commanded him, so did he. |
| CALL — an earlier word | כַּאֲשֶׁר דִּבֶּר ("as He spoke") | a pointer to an earlier promise or command | 34 | 65 | Genesis 12:4 | וַ/יֵּלֶךְ("and to walk") אַבְרָם("Abram") כַּ/אֲשֶׁר("as which") דִּבֶּר("speak") אֵלָי/ו("to his/him") יְהוָה("the LORD") וַ/יֵּלֶךְ("and to walk") אִתּ/וֹ("nearness his/him") לוֹט("Lot") וְ/אַבְרָם("and Abram") בֶּן("son") חָמֵשׁ("five") שָׁנִים("year") וְ/שִׁבְעִים("and seventy") שָׁנָה("year") בְּ/צֵאת/וֹ("in go out his/him") מֵ/חָרָן("from Charan") | So Abram went, as the LORD had spoken unto him; and Lot went with him; and Abram was seventy and five years old when he departed out of Haran. |
| CALL — by statute | כְּחֻקַּת ("according to the statute of") | a call by the statute's name | 1 | 1 | Numbers 9:14 | וְ/כִי("and for/when") יָגוּר("to turn aside ") אִתְּ/כֶם("nearness your/you(pl)") גֵּר("a guest") וְ/עָשָׂה("and do/make") פֶסַח("a pretermissio") לַ/יהוָה("to the LORD") כְּ/חֻקַּת("as {an enactment") הַ/פֶּסַח("the a pretermissio") וּ/כְ/מִשְׁפָּט/וֹ("and as a verdict his/him") כֵּן("so") יַעֲשֶׂה("do/make") חֻקָּה("{an enactment") אַחַת("one") יִהְיֶה("be") לָ/כֶם("? your/you(pl)") וְ/לַ/גֵּר("and to a guest") וּ/לְ/אֶזְרַח("and to a spontaneous ") הָ/אָרֶץ("the land") | And if a stranger shall sojourn among you, and will keep the passover unto the LORD: according to the statute of the passover, and according to the ordinance thereof, so shall he do; ye shall have one statute, both for the stranger, and for him that is born in the land.' |
| CALL — by the law | כְּתוֹרַת / כַּתּוֹרָה ("according to the law of") | a call to the law as a whole | 0 | 1 | 2Chr 30:16 | וַ/יַּעַמְדוּ("and to stand") עַל("on") עָמְדָ/ם("a spot their/them") כְּ/מִשְׁפָּטָ/ם("as a verdict their/them") כְּ/תוֹרַת("as law") מֹשֶׁה("Moses") אִישׁ("man") הָ/אֱלֹהִים("the God") הַ/כֹּהֲנִים("the literally one ") זֹרְקִים("to sprinkle") אֶת("[object]") הַ/דָּם("the blood") מִ/יַּד("from hand") הַ/לְוִיִּם("the a Levite or de") | (no English edition of this book on the shelf) |
| CITATION — as it is written | כַּכָּתוּב ("as it is written") | the later books cite the Torah by address (none in the Torah itself) | 0 | 16 | Josh 8:31 | כַּ/אֲשֶׁר("as which") צִוָּה("command") מֹשֶׁה("Moses") עֶבֶד("a servant") יְהוָה("the LORD") אֶת("[object]") בְּנֵי("son") יִשְׂרָאֵל("Israel") כַּ/כָּתוּב("as write") בְּ/סֵפֶר("in book") תּוֹרַת("law") מֹשֶׁה("Moses") מִזְבַּח("an altar") אֲבָנִים("a stone") שְׁלֵמוֹת("complete") אֲשֶׁר("which") לֹא("not") הֵנִיף("to quiver") עֲלֵי/הֶן("on their/them") בַּרְזֶל("iron") וַ/יַּעֲלוּ("and to ascend") עָלָי/ו("on his/him") עֹלוֹת("a step or") לַ/יהוָה("to the LORD") וַ/יִּזְבְּחוּ("and to slaughter a") שְׁלָמִים("requital") | (no English edition of this book on the shelf) |
| CITATION — the book named | בְּסֵפֶר תּוֹרַת מֹשֶׁה ("in the book of the law of Moses") | the citation names its source | 0 | 3 | Josh 8:31 | כַּ/אֲשֶׁר("as which") צִוָּה("command") מֹשֶׁה("Moses") עֶבֶד("a servant") יְהוָה("the LORD") אֶת("[object]") בְּנֵי("son") יִשְׂרָאֵל("Israel") כַּ/כָּתוּב("as write") בְּ/סֵפֶר("in book") תּוֹרַת("law") מֹשֶׁה("Moses") מִזְבַּח("an altar") אֲבָנִים("a stone") שְׁלֵמוֹת("complete") אֲשֶׁר("which") לֹא("not") הֵנִיף("to quiver") עֲלֵי/הֶן("on their/them") בַּרְזֶל("iron") וַ/יַּעֲלוּ("and to ascend") עָלָי/ו("on his/him") עֹלוֹת("a step or") לַ/יהוָה("to the LORD") וַ/יִּזְבְּחוּ("and to slaughter a") שְׁלָמִים("requital") | (no English edition of this book on the shelf) |
| VERDICT — death | מוֹת יוּמָת ("shall surely be put to death") | a capital verdict | 22 | 24 | Exodus 21:12 | מַכֵּה("to strike") אִישׁ("man") וָ/מֵת("and to die") מוֹת("to die") יוּמָת("to die") | He that smiteth a man, so that he dieth, shall surely be put to death. |
| VERDICT — cut off | וְנִכְרְתָה / וְנִכְרַת ("shall be cut off") | the excision verdict | 23 | 29 | Genesis 17:14 | וְ/עָרֵל("and uncircumcised") זָכָר("remembered") אֲשֶׁר("which") לֹא("not") יִמּוֹל("to cut short") אֶת("[object]") בְּשַׂר("flesh") עָרְלָת/וֹ("the prepuce his/him") וְ/נִכְרְתָה("and to cut") הַ/נֶּפֶשׁ("the a breathing cr") הַ/הִוא("the he/it") מֵ/עַמֶּי/הָ("from a people her") אֶת("[object]") בְּרִיתִ/י("a compact my/me") הֵפַר("to break up") | And the uncircumcised male who is not circumcised in the flesh of his foreskin, that soul shall be cut off from his people; he hath broken My covenant.' |
| VERDICT — payment | יְשַׁלֵּם ("he shall pay") | a monetary verdict | 16 | 35 | Exodus 21:34 | בַּעַל("a master") הַ/בּוֹר("the a pit hole") יְשַׁלֵּם("to be safe") כֶּסֶף("silver") יָשִׁיב("to turn back") לִ/בְעָלָי/ו("to a master his/him") וְ/הַ/מֵּת("and the to die") יִהְיֶה("be") לּ/וֹ("? his/him") | the owner of the pit shall make it good; he shall give money unto the owner of them, and the dead beast shall be his. |
| VERDICT — forgiven | וְנִסְלַח לוֹ ("and he shall be forgiven") | the closing line of the sin and guilt offerings | 13 | 13 | Leviticus 4:20 | וְ/עָשָׂה("and do/make") לַ/פָּר("to a bullock") כַּ/אֲשֶׁר("as which") עָשָׂה("do/make") לְ/פַר("to a bullock") הַ/חַטָּאת("the an offence") כֵּן("so") יַעֲשֶׂה("do/make") לּ/וֹ("? his/him") וְ/כִפֶּר("and to cover") עֲלֵ/הֶם("on their/them") הַ/כֹּהֵן("the literally one ") וְ/נִסְלַח("and to forgive") לָ/הֶם("? their/them") | Thus shall he do with the bullock; as he did with the bullock of the sin‑offering, so shall he do with this; and the priest shall make atonement for them, and they shall be forgiven. |
| VERDICT — bears his sin | וְנָשָׂא עֲוֹנוֹ / חֶטְאוֹ ("he shall bear his iniquity / his sin") | the debt opens on the divine ledger, no court named | 6 | 7 | Leviticus 5:1 | וְ/נֶפֶשׁ("and a breathing cr") כִּי("for/when") תֶחֱטָא("to miss") וְ/שָׁמְעָה("and hear") קוֹל("voice") אָלָה("an imprecation") וְ/הוּא("and he/it") עֵד("concretely") אוֹ("desire") רָאָה("see") אוֹ("desire") יָדָע("know") אִם("if") לוֹא("not") יַגִּיד("to front") וְ/נָשָׂא("and lift") עֲוֺנ/וֹ("perversity his/him") | And if any one sin, in that he heareth the voice of adjuration, he being a witness, whether he hath seen or known, if he do not utter it, then he shall bear his iniquity; |
| VERDICT — cleared | וְנִקָּה ("and he shall be cleared") | acquittal | 4 | 8 | Exodus 21:19 | אִם("if") יָקוּם("to rise") וְ/הִתְהַלֵּךְ("and to walk") בַּ/חוּץ("in separate by aw") עַל("on") מִשְׁעַנְתּ/וֹ("support his/him") וְ/נִקָּה("and to be") הַ/מַּכֶּה("the to strike") רַק("leanness") שִׁבְתּ/וֹ("rest his/him") יִתֵּן("give") וְ/רַפֹּא("and to mend") יְרַפֵּא("to mend") | if he rise again, and walk abroad upon his staff, then shall he that smote him be quit; only he shall pay for the loss of his time, and shall cause him to be thoroughly healed. |
| VERDICT — clean / unclean | טָמֵא הוּא / טָהוֹר הוּא ("it is unclean / it is clean") | a status verdict | 25 | 27 | Leviticus 11:4 | אַךְ("a particle of ") אֶת("[object]") זֶה("this") לֹא("not") תֹאכְלוּ("to eat") מִ/מַּעֲלֵי("from to ascend") הַ/גֵּרָה("the the cud") וּ/מִ/מַּפְרִיסֵי("and from to break in pi") הַ/פַּרְסָה("the a claw or spli") אֶת("[object]") הַ/גָּמָל("the a camel") כִּי("for/when") מַעֲלֵה("to ascend") גֵרָה("the cud") הוּא("he/it") וּ/פַרְסָה("and a claw or spli") אֵינֶ/נּוּ("a non‑entity his/him") מַפְרִיס("to break in pi") טָמֵא("foul in a reli") הוּא("he/it") לָ/כֶם("? your/you(pl)") | Nevertheless these shall ye not eat of them that only chew the cud, or of them that only part the hoof: the camel, because he cheweth the cud but parteth not the hoof, he is unclean unto you. |
| VERDICT — atonement | וְכִפֶּר ("and he shall make atonement") | the priest's act that closes the entry | 34 | 38 | Exodus 30:10 | וְ/כִפֶּר("and to cover") אַהֲרֹן("Aharon") עַל("on") קַרְנֹתָי/ו("a horn his/him") אַחַת("one") בַּ/שָּׁנָה("in year") מִ/דַּם("from blood") חַטַּאת("an offence") הַ/כִּפֻּרִים("the expiation") אַחַת("one") בַּ/שָּׁנָה("in year") יְכַפֵּר("to cover") עָלָי/ו("on his/him") לְ/דֹרֹתֵי/כֶם("to a revolution o your/you(pl)") קֹדֶשׁ("a sacred place") קָדָשִׁים("a sacred place") הוּא("he/it") לַ/יהוָה("to the LORD") | And Aaron shall make atonement upon the horns of it once in the year; with the blood of the sin‑offering of atonement once in the year shall he make atonement for it throughout your generations; it is most holy unto the LORD.' |
| SIGNATURE — the law's close | אֲנִי יְהוָה ("I am the LORD (closing a law)") | a law block's signature at the verse's end | 49 | 88 | Leviticus 18:2 | דַּבֵּר("speak") אֶל("to") בְּנֵי("son") יִשְׂרָאֵל("Israel") וְ/אָמַרְתָּ("and say") אֲלֵ/הֶם("to their/them") אֲנִי("I") יְהוָה("the LORD") אֱלֹהֵי/כֶם("God your/you(pl)") | Speak unto the children of Israel, and say unto them: I am the LORD your God. |
| ITERATION — each | אִישׁ אִישׁ ("every man (each one)") | the law applied to each member | 16 | 18 | Leviticus 15:2 | דַּבְּרוּ("speak") אֶל("to") בְּנֵי("son") יִשְׂרָאֵל("Israel") וַ/אֲמַרְתֶּם("and say") אֲלֵ/הֶם("to their/them") אִישׁ("man") אִישׁ("man") כִּי("for/when") יִהְיֶה("be") זָב("to flow freely") מִ/בְּשָׂר/וֹ("from flesh his/him") זוֹב/וֹ("a seminal or m his/him") טָמֵא("foul in a reli") הוּא("he/it") | Speak unto the children of Israel, and say unto them: When any man hath an issue out of his flesh, his issue is unclean. |
| ITERATION — by families | לְמִשְׁפְּחֹתָם ("by their families") | the census's grouping key | 48 | 72 | Genesis 10:5 | מֵ/אֵלֶּה("from these") נִפְרְדוּ("to break throu") אִיֵּי("a habitable sp") הַ/גּוֹיִם("the a foreign nati") בְּ/אַרְצֹתָ/ם("in land their/them") אִישׁ("man") לִ/לְשֹׁנ/וֹ("to the tongue his/him") לְ/מִשְׁפְּחֹתָ/ם("to a family their/them") בְּ/גוֹיֵ/הֶם("in a foreign nati their/them") | Of these were the isles of the nations divided in their lands, every one after his tongue, after their families, in their nations. |

## 4. The type nouns in their verses — the same word, book after book

For each of the thirty-two technical nouns: its count in each book, then the first verse of each book that uses it, Hebrew first.

### עֹלָה (olah, the burnt offering) — dictionary no. 5930 a

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 7 | 17 | 62 | 56 | 6 | 148 | 287 |

- **Genesis 8:20** — וַ/יִּבֶן("and to build") נֹחַ("Noach") מִזְבֵּחַ("altar") לַ/יהוָה("to the LORD") וַ/יִּקַּח("and take") מִ/כֹּל("from all") הַ/בְּהֵמָה("the beast") הַ/טְּהוֹרָה("the clean") וּ/מִ/כֹּל("and from all") הָ/עוֹף("the bird") הַ/טָּהֹר("the clean") וַ/יַּעַל("and to ascend") עֹלֹת("burnt offering") בַּ/מִּזְבֵּחַ("in altar")  
  *And Noah builded an altar unto the LORD; and took of every clean beast, and of every clean fowl, and offered burnt‑offerings on the altar.*
- **Exodus 10:25** — וַ/יֹּאמֶר("and say") מֹשֶׁה("Moses") גַּם("also") אַתָּה("you") תִּתֵּן("give") בְּ/יָדֵ/נוּ("in hand our/us") זְבָחִים("sacrifice") וְ/עֹלוֹת("and burnt offering") וְ/עָשִׂינוּ("and do/make") לַ/יהוָה("to the LORD") אֱלֹהֵי/נוּ("God our/us")  
  *And Moses said: ‘Thou must also give into our hand sacrifices and burnt‑offerings, that we may sacrifice unto the LORD our God.*
- **Leviticus 1:3** — אִם("if") עֹלָה("burnt offering") קָרְבָּנ/וֹ("offering his/him") מִן("from") הַ/בָּקָר("the herd") זָכָר("remembered") תָּמִים("whole") יַקְרִיבֶ/נּוּ("bring near / offer his/him") אֶל("to") פֶּתַח("opening / door") אֹהֶל("tent") מוֹעֵד("appointed time") יַקְרִיב("bring near / offer") אֹת/וֹ("[object] his/him") לִ/רְצֹנ/וֹ("to delight his/him") לִ/פְנֵי("to face") יְהוָה("the LORD")  
  *If his offering be a burnt‑offering of the herd, he shall offer it a male without blemish; he shall bring it to the door of the tent of meeting, that he may be accepted before the LORD.*
- **Numbers 6:11** — וְ/עָשָׂה("and do/make") הַ/כֹּהֵן("the priest") אֶחָד("one") לְ/חַטָּאת("to sin offering") וְ/אֶחָד("and one") לְ/עֹלָה("to burnt offering") וְ/כִפֶּר("and atone") עָלָי/ו("on his/him") מֵ/אֲשֶׁר("from which") חָטָא("to miss") עַל("on") הַ/נָּפֶשׁ("the soul") וְ/קִדַּשׁ("and hallow") אֶת("[object]") רֹאשׁ/וֹ("the head his/him") בַּ/יּוֹם("in day") הַ/הוּא("the he/it")  
  *And the priest shall prepare one for a sin‑offering, and the other for a burnt‑offering, and make atonement for him, for that he sinned by reason of the dead; and he shall hallow his head that same day.*
- **Deuteronomy 12:6** — וַ/הֲבֵאתֶם("and come") שָׁמָּ/ה("there (directional)") עֹלֹתֵי/כֶם("burnt offering your/you(pl)") וְ/זִבְחֵי/כֶם("and sacrifice your/you(pl)") וְ/אֵת("and [object]") מַעְשְׂרֹתֵי/כֶם("tithe your/you(pl)") וְ/אֵת("and [object]") תְּרוּמַת("heave offering") יֶדְ/כֶם("hand your/you(pl)") וְ/נִדְרֵי/כֶם("and vow your/you(pl)") וְ/נִדְבֹתֵי/כֶם("and freewill offering your/you(pl)") וּ/בְכֹרֹת("and the firstling ") בְּקַרְ/כֶם("herd your/you(pl)") וְ/צֹאנְ/כֶם("and flock your/you(pl)")  
  *and thither ye shall bring your burnt‑offerings, and your sacrifices, and your tithes, and the offering of your hand, and your vows, and your freewill‑offerings, and the firstlings of your herd and of your flock;*

### חַטָּאת (chatat, the sin offering; also sin, the deed) — dictionary no. 2403 b

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 4 | 8 | 82 | 43 | 4 | 141 | 292 |

- **Genesis 4:7** — הֲ/לוֹא("? not") אִם("if") תֵּיטִיב("to be") שְׂאֵת("an elevation o") וְ/אִם("and if") לֹא("not") תֵיטִיב("to be") לַ/פֶּתַח("to opening / door") חַטָּאת("sin offering") רֹבֵץ("to crouch") וְ/אֵלֶי/ךָ("and to your/you") תְּשׁוּקָת/וֹ("a longing his/him") וְ/אַתָּה("and you") תִּמְשָׁל("to rule") בּ/וֹ("? his/him")  
  *If thou doest well, shall it not be lifted up? and if thou doest not well, sin coucheth at the door; and unto thee is its desire, but thou mayest rule over it.'*
- **Exodus 10:17** — וְ/עַתָּה("and at this time") שָׂא("bear") נָא("'I pray'") חַטָּאתִ/י("sin offering my/me") אַךְ("a particle of ") הַ/פַּעַם("the a stroke") וְ/הַעְתִּירוּ("and to burn incens") לַ/יהוָה("to the LORD") אֱלֹהֵי/כֶם("God your/you(pl)") וְ/יָסֵר("and to turn off") מֵ/עָלַ/י("from on my/me") רַק("leanness") אֶת("[object]") הַ/מָּוֶת("the death") הַ/זֶּה("the this")  
  *Now therefore forgive, I pray thee, my sin only this once, and entreat the LORD your God, that He may take away from me this death only.'*
- **Leviticus 4:3** — אִם("if") הַ/כֹּהֵן("the priest") הַ/מָּשִׁיחַ("the anointed") יֶחֱטָא("to miss") לְ/אַשְׁמַת("to guiltiness") הָ/עָם("the a people") וְ/הִקְרִיב("and bring near / offer") עַל("on") חַטָּאת/וֹ("sin offering his/him") אֲשֶׁר("which") חָטָא("to miss") פַּר("bull") בֶּן("son") בָּקָר("herd") תָּמִים("whole") לַ/יהוָה("to the LORD") לְ/חַטָּאת("to sin offering")  
  *if the anointed priest shall sin so as to bring guilt on the people, then let him offer for his sin, which he hath sinned, a young bullock without blemish unto the LORD for a sin‑offering.*
- **Numbers 5:6** — דַּבֵּר("speak") אֶל("to") בְּנֵי("son") יִשְׂרָאֵל("Israel") אִישׁ("man") אוֹ("desire") אִשָּׁה("woman") כִּי("for/when") יַעֲשׂוּ("do/make") מִ/כָּל("from all") חַטֹּאת("sin offering") הָ/אָדָם("the human") לִ/מְעֹל("to to cover up") מַעַל("treachery") בַּ/יהוָה("in the LORD") וְ/אָשְׁמָה("and to be guilty") הַ/נֶּפֶשׁ("the soul") הַ/הִוא("the he/it")  
  *Speak unto the children of Israel: When a man or woman shall commit any sin that men commit, to commit a trespass against the LORD, and that soul be guilty;*
- **Deuteronomy 9:18** — וָ/אֶתְנַפַּל("and to fall") לִ/פְנֵי("to face") יְהוָה("the LORD") כָּ/רִאשֹׁנָה("as first") אַרְבָּעִים("forty") יוֹם("day") וְ/אַרְבָּעִים("and forty") לַיְלָה("night") לֶחֶם("food") לֹא("not") אָכַלְתִּי("to eat") וּ/מַיִם("and water") לֹא("not") שָׁתִיתִי("to imbibe") עַל("on") כָּל("all") חַטַּאתְ/כֶם("sin offering your/you(pl)") אֲשֶׁר("which") חֲטָאתֶם("to miss") לַ/עֲשׂוֹת("to do/make") הָ/רַע("the bad or") בְּ/עֵינֵי("in eye") יְהוָה("the LORD") לְ/הַכְעִיס/וֹ("to to trouble his/him")  
  *And I fell down before the LORD, as at the first, forty days and forty nights; I did neither eat bread nor drink water; because of all your sin which ye sinned, in doing that which was evil in the sight of the LORD, to provoke Him.*

### אָשָׁם (asham, the guilt offering; also guilt) — dictionary no. 817

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 1 | 0 | 27 | 5 | 0 | 33 | 46 |

- **Genesis 26:10** — וַ/יֹּאמֶר("and say") אֲבִימֶלֶךְ("Abimelek") מַה("interrogative ") זֹּאת("this") עָשִׂיתָ("do/make") לָּ/נוּ("? our/us") כִּ/מְעַט("as a little or fe") שָׁכַב("to lie down") אַחַד("one") הָ/עָם("the a people") אֶת("nearness") אִשְׁתֶּ/ךָ("woman your/you") וְ/הֵבֵאתָ("and come") עָלֵי/נוּ("on our/us") אָשָׁם("guilt offering")  
  *And Abimelech said: ‘What is this thou hast done unto us? one of the people might easily have lain with thy wife, and thou wouldest have brought guiltiness upon us.'*
- **Leviticus 5:6** — וְ/הֵבִיא("and come") אֶת("[object]") אֲשָׁמ/וֹ("guilt offering his/him") לַ/יהוָה("to the LORD") עַל("on") חַטָּאת/וֹ("sin offering his/him") אֲשֶׁר("which") חָטָא("to miss") נְקֵבָה("female") מִן("from") הַ/צֹּאן("the flock") כִּשְׂבָּה("a young ewe") אוֹ("desire") שְׂעִירַת("a she‑goat") עִזִּים("goat") לְ/חַטָּאת("to sin offering") וְ/כִפֶּר("and atone") עָלָי/ו("on his/him") הַ/כֹּהֵן("the priest") מֵ/חַטָּאת/וֹ("from sin offering his/him")  
  *and he shall bring his forfeit unto the LORD for his sin which he hath sinned, a female from the flock, a lamb or a goat, for a sin‑offering; and the priest shall make atonement for him as concerning his sin.*
- **Numbers 5:7** — וְ/הִתְוַדּוּ("and physically") אֶת("[object]") חַטָּאתָ/ם("sin offering their/them") אֲשֶׁר("which") עָשׂוּ("do/make") וְ/הֵשִׁיב("and restore") אֶת("[object]") אֲשָׁמ/וֹ("guilt offering his/him") בְּ/רֹאשׁ/וֹ("in the head his/him") וַ/חֲמִישִׁת/וֹ("and fifth part his/him") יֹסֵף("to add or augm") עָלָי/ו("on his/him") וְ/נָתַן("and give") לַ/אֲשֶׁר("to which") אָשַׁם("to be guilty") ל/וֹ("? his/him")  
  *then they shall confess their sin which they have done; and he shall make restitution for his guilt in full, and add unto it the fifth part thereof, and give it unto him in respect of whom he hath been guilty.*

### שְׁלָמִים (shelamim, the peace offerings) — dictionary no. 8002

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 0 | 4 | 30 | 19 | 1 | 54 | 87 |

- **Exodus 20:24** — מִזְבַּח("altar") אֲדָמָה("soil") תַּעֲשֶׂה("do/make") לִּ/י("? my/me") וְ/זָבַחְתָּ("and to slaughter a") עָלָי/ו("on his/him") אֶת("[object]") עֹלֹתֶי/ךָ("burnt offering your/you") וְ/אֶת("and [object]") שְׁלָמֶי/ךָ("peace offerings your/you") אֶת("[object]") צֹאנְ/ךָ("flock your/you") וְ/אֶת("and [object]") בְּקָרֶ/ךָ("herd your/you") בְּ/כָל("in all") הַ/מָּקוֹם("the the place") אֲשֶׁר("which") אַזְכִּיר("to mark") אֶת("[object]") שְׁמִ/י("name my/me") אָבוֹא("come") אֵלֶי/ךָ("to your/you") וּ/בֵרַכְתִּי/ךָ("and to kneel your/you")  
  *An altar of earth thou shalt make unto Me, and shalt sacrifice thereon thy burnt‑offerings, and thy peace‑offerings, thy sheep, and thine oxen; in every place where I cause My name to be mentioned I will come unto thee and bless thee.*
- **Leviticus 3:1** — וְ/אִם("and if") זֶבַח("sacrifice") שְׁלָמִים("peace offerings") קָרְבָּנ/וֹ("offering his/him") אִם("if") מִן("from") הַ/בָּקָר("the herd") הוּא("he/it") מַקְרִיב("bring near / offer") אִם("if") זָכָר("remembered") אִם("if") נְקֵבָה("female") תָּמִים("whole") יַקְרִיבֶ/נּוּ("bring near / offer his/him") לִ/פְנֵי("to face") יְהוָה("the LORD")  
  *And if his offering be a sacrifice of peace‑offerings: if he offer of the herd, whether male or female, he shall offer it without blemish before the LORD.*
- **Numbers 6:14** — וְ/הִקְרִיב("and bring near / offer") אֶת("[object]") קָרְבָּנ/וֹ("offering his/him") לַ/יהוָה("to the LORD") כֶּבֶשׂ("lamb") בֶּן("son") שְׁנָת/וֹ("year his/him") תָמִים("whole") אֶחָד("one") לְ/עֹלָה("to burnt offering") וְ/כַבְשָׂה("and a ewe") אַחַת("one") בַּת("daughter") שְׁנָתָ/הּ("year her") תְּמִימָה("whole") לְ/חַטָּאת("to sin offering") וְ/אַיִל("and ram") אֶחָד("one") תָּמִים("whole") לִ/שְׁלָמִים("to peace offerings")  
  *and he shall present his offering unto the LORD, one he‑lamb of the first year without blemish for a burnt‑offering, and one ewe‑lamb of the first year without blemish for a sin‑offering, and one ram without blemish for peace‑offerings,*
- **Deuteronomy 27:7** — וְ/זָבַחְתָּ("and to slaughter a") שְׁלָמִים("peace offerings") וְ/אָכַלְתָּ("and to eat") שָּׁם("there") וְ/שָׂמַחְתָּ("and probably to br") לִ/פְנֵי("to face") יְהוָה("the LORD") אֱלֹהֶי/ךָ("God your/you")  
  *And thou shalt sacrifice peace‑offerings, and shalt eat there; and thou shalt rejoice before the LORD thy God.*

### מִנְחָה (minchah, the meal offering; also a gift (Genesis)) — dictionary no. 4503

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 12 | 3 | 36 | 62 | 0 | 113 | 211 |

- **Genesis 4:3** — וַ/יְהִי("and be") מִ/קֵּץ("from an extremity") יָמִים("day") וַ/יָּבֵא("and come") קַיִן("Kajin") מִ/פְּרִי("from fruit") הָ/אֲדָמָה("the soil") מִנְחָה("meal offering") לַ/יהוָה("to the LORD")  
  *And in process of time it came to pass, that Cain brought of the fruit of the ground an offering unto the LORD.*
- **Exodus 29:41** — וְ/אֵת("and [object]") הַ/כֶּבֶשׂ("the lamb") הַ/שֵּׁנִי("the double") תַּעֲשֶׂה("do/make") בֵּין("between") הָ/עַרְבָּיִם("the evening") כְּ/מִנְחַת("as meal offering") הַ/בֹּקֶר("the morning") וּ/כְ/נִסְכָּ/הּ("and as drink offering her") תַּעֲשֶׂה("do/make") לָּ/הּ("? her") לְ/רֵיחַ("to odor") נִיחֹחַ("restful") אִשֶּׁה("a burnt‑offeri") לַ/יהוָה("to the LORD")  
  *And the other lamb thou shalt offer at dusk, and shalt do thereto according to the meal‑offering of the morning, and according to the drink‑offering thereof, for a sweet savour, an offering made by fire unto the LORD.*
- **Leviticus 2:1** — וְ/נֶפֶשׁ("and soul") כִּי("for/when") תַקְרִיב("bring near / offer") קָרְבַּן("offering") מִנְחָה("meal offering") לַ/יהוָה("to the LORD") סֹלֶת("flour") יִהְיֶה("be") קָרְבָּנ/וֹ("offering his/him") וְ/יָצַק("and to pour out") עָלֶי/הָ("on her") שֶׁמֶן("grease") וְ/נָתַן("and give") עָלֶי/הָ("on her") לְבֹנָה("frankincense")  
  *And when any one bringeth a meal‑offering unto the LORD, his offering shall be of fine flour; and he shall pour oil upon it, and put frankincense thereon.*
- **Numbers 4:16** — וּ/פְקֻדַּת("and visitation") אֶלְעָזָר("Elazar") בֶּן("son") אַהֲרֹן("Aharon") הַ/כֹּהֵן("the priest") שֶׁמֶן("grease") הַ/מָּאוֹר("the a luminous bod") וּ/קְטֹרֶת("and incense") הַ/סַּמִּים("the an aroma") וּ/מִנְחַת("and meal offering") הַ/תָּמִיד("the continuance") וְ/שֶׁמֶן("and grease") הַ/מִּשְׁחָה("the unction") פְּקֻדַּת("visitation") כָּל("all") הַ/מִּשְׁכָּן("the tabernacle") וְ/כָל("and all") אֲשֶׁר("which") בּ/וֹ("? his/him") בְּ/קֹדֶשׁ("in holy place") וּ/בְ/כֵלָי/ו("and in something prep his/him")  
  *And the charge of Eleazar the son of Aaron the priest shall be the oil for the light, and the sweet incense, and the continual meal‑offering, and the anointing oil: he shall have the charge of all the tabernacle, and of all that therein is, whether it be the sanctuary, or the furniture thereof.'*

### תּוֹדָה (todah, the thanksgiving offering) — dictionary no. 8426

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 0 | 0 | 5 | 0 | 0 | 5 | 32 |

- **Leviticus 7:12** — אִם("if") עַל("on") תּוֹדָה("thanksgiving") יַקְרִיבֶ/נּוּ("bring near / offer his/him") וְ/הִקְרִיב("and bring near / offer") עַל("on") זֶבַח("sacrifice") הַ/תּוֹדָה("the thanksgiving") חַלּוֹת("a cake") מַצּוֹת("unleavened bread") בְּלוּלֹת("to overflow") בַּ/שֶּׁמֶן("in grease") וּ/רְקִיקֵי("and a thin cake") מַצּוֹת("unleavened bread") מְשֻׁחִים("to rub with oi") בַּ/שָּׁמֶן("in grease") וְ/סֹלֶת("and flour") מֻרְבֶּכֶת("to soak") חַלֹּת("a cake") בְּלוּלֹת("to overflow") בַּ/שָּׁמֶן("in grease")  
  *If he offer it for a thanksgiving, then he shall offer with the sacrifice of thanksgiving unleavened cakes mingled with oil, and unleavened wafers spread with oil, and cakes mingled with oil, of fine flour soaked.*

### נְדָבָה (nedavah, the freewill offering) — dictionary no. 5071

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 0 | 2 | 5 | 2 | 4 | 13 | 26 |

- **Exodus 35:29** — כָּל("all") אִישׁ("man") וְ/אִשָּׁה("and woman") אֲשֶׁר("which") נָדַב("to impel") לִבָּ/ם("the heart their/them") אֹתָ/ם("[object] their/them") לְ/הָבִיא("to come") לְ/כָל("to all") הַ/מְּלָאכָה("the deputyship") אֲשֶׁר("which") צִוָּה("command") יְהוָה("the LORD") לַ/עֲשׂוֹת("to do/make") בְּ/יַד("in hand") מֹשֶׁה("Moses") הֵבִיאוּ("come") בְנֵי("son") יִשְׂרָאֵל("Israel") נְדָבָה("freewill offering") לַ/יהוָה("to the LORD")  
  *The children of Israel brought a freewill‑offering unto the LORD; every man and woman, whose heart made them willing to bring for all the work, which the LORD had commanded by the hand of Moses to be made.*
- **Leviticus 7:16** — וְ/אִם("and if") נֶדֶר("vow") אוֹ("desire") נְדָבָה("freewill offering") זֶבַח("sacrifice") קָרְבָּנ/וֹ("offering his/him") בְּ/יוֹם("in day") הַקְרִיב/וֹ("bring near / offer his/him") אֶת("[object]") זִבְח/וֹ("sacrifice his/him") יֵאָכֵל("to eat") וּ/מִ/מָּחֳרָת("and from the morrow or") וְ/הַ/נּוֹתָר("and the to jut over or") מִמֶּ/נּוּ("from our/us") יֵאָכֵל("to eat")  
  *But if the sacrifice of his offering be a vow, or a freewill‑offering, it shall be eaten on the day that he offereth his sacrifice; and on the morrow that which remaineth of it may be eaten.*
- **Numbers 15:3** — וַ/עֲשִׂיתֶם("and do/make") אִשֶּׁה("a burnt‑offeri") לַ/יהוָה("to the LORD") עֹלָה("burnt offering") אוֹ("desire") זֶבַח("sacrifice") לְ/פַלֵּא("to perhaps to sep") נֶדֶר("vow") אוֹ("desire") בִ/נְדָבָה("in freewill offering") אוֹ("desire") בְּ/מֹעֲדֵי/כֶם("in appointed time your/you(pl)") לַ/עֲשׂוֹת("to do/make") רֵיחַ("odor") נִיחֹחַ("restful") לַ/יהוָה("to the LORD") מִן("from") הַ/בָּקָר("the herd") אוֹ("desire") מִן("from") הַ/צֹּאן("the flock")  
  *and will make an offering by fire unto the LORD, a burnt‑offering, or a sacrifice, in fulfilment of a vow clearly uttered, or as a freewill‑offering, or in your appointed seasons, to make a sweet savour unto the LORD, of the herd, or of the flock;*
- **Deuteronomy 12:6** — וַ/הֲבֵאתֶם("and come") שָׁמָּ/ה("there (directional)") עֹלֹתֵי/כֶם("burnt offering your/you(pl)") וְ/זִבְחֵי/כֶם("and sacrifice your/you(pl)") וְ/אֵת("and [object]") מַעְשְׂרֹתֵי/כֶם("tithe your/you(pl)") וְ/אֵת("and [object]") תְּרוּמַת("heave offering") יֶדְ/כֶם("hand your/you(pl)") וְ/נִדְרֵי/כֶם("and vow your/you(pl)") וְ/נִדְבֹתֵי/כֶם("and freewill offering your/you(pl)") וּ/בְכֹרֹת("and the firstling ") בְּקַרְ/כֶם("herd your/you(pl)") וְ/צֹאנְ/כֶם("and flock your/you(pl)")  
  *and thither ye shall bring your burnt‑offerings, and your sacrifices, and your tithes, and the offering of your hand, and your vows, and your freewill‑offerings, and the firstlings of your herd and of your flock;*

### נֶדֶר (neder, a vow) — dictionary no. 5088

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 2 | 0 | 6 | 20 | 6 | 34 | 60 |

- **Genesis 28:20** — וַ/יִּדַּר("and to promise") יַעֲקֹב("Jaakob") נֶדֶר("vow") לֵ/אמֹר("to say") אִם("if") יִהְיֶה("be") אֱלֹהִים("God") עִמָּדִ/י("along with my/me") וּ/שְׁמָרַ/נִי("and to hedge about my/me") בַּ/דֶּרֶךְ("in a road") הַ/זֶּה("the this") אֲשֶׁר("which") אָנֹכִי("I") הוֹלֵךְ("to walk") וְ/נָתַן("and give") לִ/י("? my/me") לֶחֶם("food") לֶ/אֱכֹל("to to eat") וּ/בֶגֶד("and a covering") לִ/לְבֹּשׁ("to wrap around")  
  *And Jacob vowed a vow, saying: ‘If God will be with me, and will keep me in this way that I go, and will give me bread to eat, and raiment to put on,*
- **Leviticus 7:16** — וְ/אִם("and if") נֶדֶר("vow") אוֹ("desire") נְדָבָה("freewill offering") זֶבַח("sacrifice") קָרְבָּנ/וֹ("offering his/him") בְּ/יוֹם("in day") הַקְרִיב/וֹ("bring near / offer his/him") אֶת("[object]") זִבְח/וֹ("sacrifice his/him") יֵאָכֵל("to eat") וּ/מִ/מָּחֳרָת("and from the morrow or") וְ/הַ/נּוֹתָר("and the to jut over or") מִמֶּ/נּוּ("from our/us") יֵאָכֵל("to eat")  
  *But if the sacrifice of his offering be a vow, or a freewill‑offering, it shall be eaten on the day that he offereth his sacrifice; and on the morrow that which remaineth of it may be eaten.*
- **Numbers 6:2** — דַּבֵּר("speak") אֶל("to") בְּנֵי("son") יִשְׂרָאֵל("Israel") וְ/אָמַרְתָּ("and say") אֲלֵ/הֶם("to their/them") אִישׁ("man") אוֹ("desire") אִשָּׁה("woman") כִּי("for/when") יַפְלִא("perhaps to sep") לִ/נְדֹּר("to to promise") נֶדֶר("vow") נָזִיר("nazirite") לְ/הַזִּיר("to to hold aloof") לַ/יהוָה("to the LORD")  
  *Speak unto the children of Israel, and say unto them: When either man or woman shall clearly utter a vow, the vow of a Nazirite, to consecrate himself unto the LORD,*
- **Deuteronomy 12:6** — וַ/הֲבֵאתֶם("and come") שָׁמָּ/ה("there (directional)") עֹלֹתֵי/כֶם("burnt offering your/you(pl)") וְ/זִבְחֵי/כֶם("and sacrifice your/you(pl)") וְ/אֵת("and [object]") מַעְשְׂרֹתֵי/כֶם("tithe your/you(pl)") וְ/אֵת("and [object]") תְּרוּמַת("heave offering") יֶדְ/כֶם("hand your/you(pl)") וְ/נִדְרֵי/כֶם("and vow your/you(pl)") וְ/נִדְבֹתֵי/כֶם("and freewill offering your/you(pl)") וּ/בְכֹרֹת("and the firstling ") בְּקַרְ/כֶם("herd your/you(pl)") וְ/צֹאנְ/כֶם("and flock your/you(pl)")  
  *and thither ye shall bring your burnt‑offerings, and your sacrifices, and your tithes, and the offering of your hand, and your vows, and your freewill‑offerings, and the firstlings of your herd and of your flock;*

### תְּרוּמָה (terumah, the heave offering, the contribution) — dictionary no. 8641

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 0 | 17 | 6 | 18 | 3 | 44 | 76 |

- **Exodus 25:2** — דַּבֵּר("speak") אֶל("to") בְּנֵי("son") יִשְׂרָאֵל("Israel") וְ/יִקְחוּ("and take") לִ/י("? my/me") תְּרוּמָה("heave offering") מֵ/אֵת("from nearness") כָּל("all") אִישׁ("man") אֲשֶׁר("which") יִדְּבֶ/נּוּ("to impel his/him") לִבּ/וֹ("the heart his/him") תִּקְחוּ("take") אֶת("[object]") תְּרוּמָתִ/י("heave offering my/me")  
  *'Speak unto the children of Israel, that they take for Me an offering; of every man whose heart maketh him willing ye shall take My offering.*
- **Leviticus 7:14** — וְ/הִקְרִיב("and bring near / offer") מִמֶּ/נּוּ("from our/us") אֶחָד("one") מִ/כָּל("from all") קָרְבָּן("offering") תְּרוּמָה("heave offering") לַ/יהוָה("to the LORD") לַ/כֹּהֵן("to priest") הַ/זֹּרֵק("the throw / sprinkle") אֶת("[object]") דַּם("blood") הַ/שְּׁלָמִים("the peace offerings") ל/וֹ("? his/him") יִהְיֶה("be")  
  *And of it he shall present one out of each offering for a gift unto the LORD; it shall be the priest's that dasheth the blood of the peace‑offerings against the altar.*
- **Numbers 5:9** — וְ/כָל("and all") תְּרוּמָה("heave offering") לְ/כָל("to all") קָדְשֵׁי("holy place") בְנֵי("son") יִשְׂרָאֵל("Israel") אֲשֶׁר("which") יַקְרִיבוּ("bring near / offer") לַ/כֹּהֵן("to priest") ל/וֹ("? his/him") יִהְיֶה("be")  
  *And every heave‑offering of all the holy things of the children of Israel, which they present unto the priest, shall be his.*
- **Deuteronomy 12:6** — וַ/הֲבֵאתֶם("and come") שָׁמָּ/ה("there (directional)") עֹלֹתֵי/כֶם("burnt offering your/you(pl)") וְ/זִבְחֵי/כֶם("and sacrifice your/you(pl)") וְ/אֵת("and [object]") מַעְשְׂרֹתֵי/כֶם("tithe your/you(pl)") וְ/אֵת("and [object]") תְּרוּמַת("heave offering") יֶדְ/כֶם("hand your/you(pl)") וְ/נִדְרֵי/כֶם("and vow your/you(pl)") וְ/נִדְבֹתֵי/כֶם("and freewill offering your/you(pl)") וּ/בְכֹרֹת("and the firstling ") בְּקַרְ/כֶם("herd your/you(pl)") וְ/צֹאנְ/כֶם("and flock your/you(pl)")  
  *and thither ye shall bring your burnt‑offerings, and your sacrifices, and your tithes, and the offering of your hand, and your vows, and your freewill‑offerings, and the firstlings of your herd and of your flock;*

### מַעֲשֵׂר (maaser, the tithe (of produce; of animals)) — dictionary no. 4643

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 1 | 0 | 3 | 6 | 7 | 17 | 32 |

- **Genesis 14:20** — וּ/בָרוּךְ("and to kneel") אֵל("strength") עֶלְיוֹן("an elevation") אֲשֶׁר("which") מִגֵּן("to shield") צָרֶי/ךָ("narrow your/you") בְּ/יָדֶ/ךָ("in hand your/you") וַ/יִּתֶּן("and give") ל/וֹ("? his/him") מַעֲשֵׂר("tithe") מִ/כֹּל("from all")  
  *and blessed be God the Most High, who hath delivered thine enemies into thy hand.' And he gave him a tenth of all.*
- **Leviticus 27:30** — וְ/כָל("and all") מַעְשַׂר("tithe") הָ/אָרֶץ("the land") מִ/זֶּרַע("from seed") הָ/אָרֶץ("the land") מִ/פְּרִי("from fruit") הָ/עֵץ("the a tree") לַ/יהוָה("to the LORD") הוּא("he/it") קֹדֶשׁ("holy place") לַ/יהוָה("to the LORD")  
  *And all the tithe of the land, whether of the seed of the land, or of the fruit of the tree, is the LORD'S; it is holy unto the LORD.*
- **Numbers 18:21** — וְ/לִ/בְנֵי("and to son") לֵוִי("Levite") הִנֵּה("lo!") נָתַתִּי("give") כָּל("all") מַעֲשֵׂר("tithe") בְּ/יִשְׂרָאֵל("in Israel") לְ/נַחֲלָה("to inheritance") חֵלֶף("exchange") עֲבֹדָתָ/ם("work of any ki their/them") אֲשֶׁר("which") הֵם("they") עֹבְדִים("to work") אֶת("[object]") עֲבֹדַת("work of any ki") אֹהֶל("tent") מוֹעֵד("appointed time")  
  *And unto the children of Levi, behold, I have given all the tithe in Israel for an inheritance, in return for their service which they serve, even the service of the tent of meeting.*
- **Deuteronomy 12:6** — וַ/הֲבֵאתֶם("and come") שָׁמָּ/ה("there (directional)") עֹלֹתֵי/כֶם("burnt offering your/you(pl)") וְ/זִבְחֵי/כֶם("and sacrifice your/you(pl)") וְ/אֵת("and [object]") מַעְשְׂרֹתֵי/כֶם("tithe your/you(pl)") וְ/אֵת("and [object]") תְּרוּמַת("heave offering") יֶדְ/כֶם("hand your/you(pl)") וְ/נִדְרֵי/כֶם("and vow your/you(pl)") וְ/נִדְבֹתֵי/כֶם("and freewill offering your/you(pl)") וּ/בְכֹרֹת("and the firstling ") בְּקַרְ/כֶם("herd your/you(pl)") וְ/צֹאנְ/כֶם("and flock your/you(pl)")  
  *and thither ye shall bring your burnt‑offerings, and your sacrifices, and your tithes, and the offering of your hand, and your vows, and your freewill‑offerings, and the firstlings of your herd and of your flock;*

### בְּכוֹר (bekhor, the firstborn (a son; a firstling animal)) — dictionary no. 1060

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 15 | 20 | 1 | 25 | 8 | 69 | 118 |

- **Genesis 10:15** — וּ/כְנַעַן("and Kenaan") יָלַד("to bear young") אֶת("[object]") צִידֹן("Tsidon") בְּכֹר/וֹ("firstborn his/him") וְ/אֶת("and [object]") חֵת("Cheth")  
  *And Canaan begot Zidon his firstborn, and Heth;*
- **Exodus 4:22** — וְ/אָמַרְתָּ("and say") אֶל("to") פַּרְעֹה("Paroh") כֹּה("thus") אָמַר("say") יְהוָה("the LORD") בְּנִ/י("son my/me") בְכֹרִ/י("firstborn my/me") יִשְׂרָאֵל("Israel")  
  *And thou shalt say unto Pharaoh: Thus saith the LORD: Israel is My son, My first‑born.*
- **Leviticus 27:26** — אַךְ("a particle of ") בְּכוֹר("firstborn") אֲשֶׁר("which") יְבֻכַּר("to give the bi") לַ/יהוָה("to the LORD") בִּ/בְהֵמָה("in beast") לֹא("not") יַקְדִּישׁ("hallow") אִישׁ("man") אֹת/וֹ("[object] his/him") אִם("if") שׁוֹר("ox") אִם("if") שֶׂה("one of the flock") לַ/יהוָה("to the LORD") הוּא("he/it")  
  *Howbeit the firstling among beasts, which is born as a firstling to the LORD, no man shall sanctify it; whether it be ox or sheep, it is the LORD'S.*
- **Numbers 1:20** — וַ/יִּהְיוּ("and be") בְנֵי("son") רְאוּבֵן("Reuben") בְּכֹר("firstborn") יִשְׂרָאֵל("Israel") תּוֹלְדֹתָ/ם("plural only) d their/them") לְ/מִשְׁפְּחֹתָ/ם("to family their/them") לְ/בֵית("to house") אֲבֹתָ/ם("father their/them") בְּ/מִסְפַּר("in a number") שֵׁמוֹת("name") לְ/גֻלְגְּלֹתָ/ם("to a skull their/them") כָּל("all") זָכָר("remembered") מִ/בֶּן("from son") עֶשְׂרִים("twenty") שָׁנָה("year") וָ/מַעְלָ/ה("and the upper part (directional)") כֹּל("all") יֹצֵא("go out") צָבָא("a mass of pers")  
  *And the children of Reuben, Israel's first‑born, their generations, by their families, by their fathers'houses, according to the number of names, by their polls, every male from twenty years old and upward, all that were able to go forth to war;*
- **Deuteronomy 15:19** — כָּל("all") הַ/בְּכוֹר("the firstborn") אֲשֶׁר("which") יִוָּלֵד("to bear young") בִּ/בְקָרְ/ךָ("in herd your/you") וּ/בְ/צֹאנְ/ךָ("and in flock your/you") הַ/זָּכָר("the remembered") תַּקְדִּישׁ("hallow") לַ/יהוָה("to the LORD") אֱלֹהֶי/ךָ("God your/you") לֹא("not") תַעֲבֹד("to work") בִּ/בְכֹר("in firstborn") שׁוֹרֶ/ךָ("ox your/you") וְ/לֹא("and not") תָגֹז("to cut off") בְּכוֹר("firstborn") צֹאנֶ/ךָ("flock your/you")  
  *All the firstling males that are born of thy herd and of thy flock thou shalt sanctify unto the LORD thy God; thou shalt do no work with the firstling of thine ox, nor shear the firstling of thy flock.*

### בִּכּוּרִים (bikkurim, the first fruits; also the first-ripe) — dictionary no. 1061

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 0 | 4 | 4 | 3 | 0 | 11 | 18 |

- **Exodus 23:16** — וְ/חַג("and a festival") הַ/קָּצִיר("the severed") בִּכּוּרֵי("first fruits") מַעֲשֶׂי/ךָ("an action your/you") אֲשֶׁר("which") תִּזְרַע("to sow") בַּ/שָּׂדֶה("in field") וְ/חַג("and a festival") הָ/אָסִף("the gathered") בְּ/צֵאת("in go out") הַ/שָּׁנָה("the year") בְּ/אָסְפְּ/ךָ("in to gather for  your/you") אֶת("[object]") מַעֲשֶׂי/ךָ("an action your/you") מִן("from") הַ/שָּׂדֶה("the field")  
  *and the feast of harvest, the first‑fruits of thy labours, which thou sowest in the field; and the feast of ingathering, at the end of the year, when thou gatherest in thy labours out of the field.*
- **Leviticus 2:14** — וְ/אִם("and if") תַּקְרִיב("bring near / offer") מִנְחַת("meal offering") בִּכּוּרִים("first fruits") לַ/יהוָה("to the LORD") אָבִיב("green") קָלוּי("to toast") בָּ/אֵשׁ("in fire") גֶּרֶשׂ("a kernel") כַּרְמֶל("a planted fiel") תַּקְרִיב("bring near / offer") אֵת("[object]") מִנְחַת("meal offering") בִּכּוּרֶי/ךָ("first fruits your/you")  
  *And if thou bring a meal‑offering of first‑fruits unto the LORD, thou shalt bring for the meal‑offering of thy first‑fruits corn in the ear parched with fire, even groats of the fresh ear.*
- **Numbers 13:20** — וּ/מָה("and interrogative ") הָ/אָרֶץ("the land") הַ/שְּׁמֵנָה("the greasy") הִוא("he/it") אִם("if") רָזָה("thin") הֲ/יֵשׁ("? there is or ar") בָּ/הּ("? her") עֵץ("a tree") אִם("if") אַיִן("a non‑entity") וְ/הִתְחַזַּקְתֶּם("and to fasten upon") וּ/לְקַחְתֶּם("and take") מִ/פְּרִי("from fruit") הָ/אָרֶץ("the land") וְ/הַ/יָּמִים("and the day") יְמֵי("day") בִּכּוּרֵי("first fruits") עֲנָבִים("a grape")  
  *and what the land is, whether it is fat or lean, whether there is wood therein, or not. And be ye of good courage, and bring of the fruit of the land.' - Now the time was the time of the first‑ripe grapes. -*

### קָרְבָּן (korban, an offering) — dictionary no. 7133 a

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 0 | 0 | 40 | 38 | 0 | 78 | 80 |

- **Leviticus 1:2** — דַּבֵּר("speak") אֶל("to") בְּנֵי("son") יִשְׂרָאֵל("Israel") וְ/אָמַרְתָּ("and say") אֲלֵ/הֶם("to their/them") אָדָם("human") כִּי("for/when") יַקְרִיב("bring near / offer") מִ/כֶּם("from from your/you(pl)") קָרְבָּן("offering") לַ/יהוָה("to the LORD") מִן("from") הַ/בְּהֵמָה("the beast") מִן("from") הַ/בָּקָר("the herd") וּ/מִן("and from") הַ/צֹּאן("the flock") תַּקְרִיבוּ("bring near / offer") אֶת("[object]") קָרְבַּנְ/כֶם("offering your/you(pl)")  
  *Speak unto the children of Israel, and say unto them: When any man of you bringeth an offering unto the LORD, ye shall bring your offering of the cattle, even of the herd or of the flock.*
- **Numbers 5:15** — וְ/הֵבִיא("and come") הָ/אִישׁ("the man") אֶת("[object]") אִשְׁתּ/וֹ("woman his/him") אֶל("to") הַ/כֹּהֵן("the priest") וְ/הֵבִיא("and come") אֶת("[object]") קָרְבָּנָ/הּ("offering her") עָלֶי/הָ("on her") עֲשִׂירִת("tenth") הָ/אֵיפָה("the ephah") קֶמַח("flour") שְׂעֹרִים("barley") לֹא("not") יִצֹק("to pour out") עָלָי/ו("on his/him") שֶׁמֶן("grease") וְ/לֹא("and not") יִתֵּן("give") עָלָי/ו("on his/him") לְבֹנָה("frankincense") כִּי("for/when") מִנְחַת("meal offering") קְנָאֹת("jealousy or en") הוּא("he/it") מִנְחַת("meal offering") זִכָּרוֹן("a memento") מַזְכֶּרֶת("to mark") עָוֺן("iniquity")  
  *then shall the man bring his wife unto the priest, and shall bring her offering for her, the tenth part of an ephah of barley meal; he shall pour no oil upon it, nor put frankincense thereon; for it is a meal‑offering of jealousy, a meal‑offering of memorial, bringing iniquity to remembrance.*

### זֶבַח (zevach, a sacrifice) — dictionary no. 2077

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 2 | 9 | 35 | 20 | 6 | 72 | 162 |

- **Genesis 31:54** — וַ/יִּזְבַּח("and to slaughter a") יַעֲקֹב("Jaakob") זֶבַח("sacrifice") בָּ/הָר("in a mountain or ") וַ/יִּקְרָא("and call") לְ/אֶחָי/ו("to brother his/him") לֶ/אֱכָל("to to eat") לָחֶם("food") וַ/יֹּאכְלוּ("and to eat") לֶחֶם("food") וַ/יָּלִינוּ("and to stop") בָּ/הָר("in a mountain or ")  
  *And Jacob offered a sacrifice in the mountain, and called his brethren to eat bread; and they did eat bread, and tarried all night in the mountain.*
- **Exodus 10:25** — וַ/יֹּאמֶר("and say") מֹשֶׁה("Moses") גַּם("also") אַתָּה("you") תִּתֵּן("give") בְּ/יָדֵ/נוּ("in hand our/us") זְבָחִים("sacrifice") וְ/עֹלוֹת("and burnt offering") וְ/עָשִׂינוּ("and do/make") לַ/יהוָה("to the LORD") אֱלֹהֵי/נוּ("God our/us")  
  *And Moses said: ‘Thou must also give into our hand sacrifices and burnt‑offerings, that we may sacrifice unto the LORD our God.*
- **Leviticus 3:1** — וְ/אִם("and if") זֶבַח("sacrifice") שְׁלָמִים("peace offerings") קָרְבָּנ/וֹ("offering his/him") אִם("if") מִן("from") הַ/בָּקָר("the herd") הוּא("he/it") מַקְרִיב("bring near / offer") אִם("if") זָכָר("remembered") אִם("if") נְקֵבָה("female") תָּמִים("whole") יַקְרִיבֶ/נּוּ("bring near / offer his/him") לִ/פְנֵי("to face") יְהוָה("the LORD")  
  *And if his offering be a sacrifice of peace‑offerings: if he offer of the herd, whether male or female, he shall offer it without blemish before the LORD.*
- **Numbers 6:17** — וְ/אֶת("and [object]") הָ/אַיִל("the ram") יַעֲשֶׂה("do/make") זֶבַח("sacrifice") שְׁלָמִים("peace offerings") לַ/יהוָה("to the LORD") עַל("on") סַל("a willow twig") הַ/מַּצּוֹת("the unleavened bread") וְ/עָשָׂה("and do/make") הַ/כֹּהֵן("the priest") אֶת("[object]") מִנְחָת/וֹ("meal offering his/him") וְ/אֶת("and [object]") נִסְכּ/וֹ("drink offering his/him")  
  *And he shall offer the ram for a sacrifice of peace‑offerings unto the LORD, with the basket of unleavened bread; the priest shall offer also the meal‑offering thereof, and the drink‑offering thereof.*
- **Deuteronomy 12:6** — וַ/הֲבֵאתֶם("and come") שָׁמָּ/ה("there (directional)") עֹלֹתֵי/כֶם("burnt offering your/you(pl)") וְ/זִבְחֵי/כֶם("and sacrifice your/you(pl)") וְ/אֵת("and [object]") מַעְשְׂרֹתֵי/כֶם("tithe your/you(pl)") וְ/אֵת("and [object]") תְּרוּמַת("heave offering") יֶדְ/כֶם("hand your/you(pl)") וְ/נִדְרֵי/כֶם("and vow your/you(pl)") וְ/נִדְבֹתֵי/כֶם("and freewill offering your/you(pl)") וּ/בְכֹרֹת("and the firstling ") בְּקַרְ/כֶם("herd your/you(pl)") וְ/צֹאנְ/כֶם("and flock your/you(pl)")  
  *and thither ye shall bring your burnt‑offerings, and your sacrifices, and your tithes, and the offering of your hand, and your vows, and your freewill‑offerings, and the firstlings of your herd and of your flock;*

### קֹדֶשׁ (kodesh, holiness, a holy thing) — dictionary no. 6944

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 0 | 70 | 92 | 55 | 4 | 221 | 466 |

- **Exodus 3:5** — וַ/יֹּאמֶר("and say") אַל("not") תִּקְרַב("bring near / offer") הֲלֹם("hither") שַׁל("to pluck off") נְעָלֶי/ךָ("a sandal tongu your/you") מֵ/עַל("from on") רַגְלֶי/ךָ("a foot your/you") כִּי("for/when") הַ/מָּקוֹם("the the place") אֲשֶׁר("which") אַתָּה("you") עוֹמֵד("to stand") עָלָי/ו("on his/him") אַדְמַת("soil") קֹדֶשׁ("holy place") הוּא("he/it")  
  *And He said: ‘Draw not nigh hither; put off thy shoes from off thy feet, for the place whereon thou standest is holy ground.'*
- **Leviticus 2:3** — וְ/הַ/נּוֹתֶרֶת("and the to jut over or") מִן("from") הַ/מִּנְחָה("the meal offering") לְ/אַהֲרֹן("to Aharon") וּ/לְ/בָנָי/ו("and to son his/him") קֹדֶשׁ("holy place") קָדָשִׁים("holy place") מֵ/אִשֵּׁי("from a burnt‑offeri") יְהוָה("the LORD")  
  *But that which is left of the meal‑offering shall be Aaron's and his sons'; it is a thing most holy of the offerings of the LORD made by fire.*
- **Numbers 3:28** — בְּ/מִסְפַּר("in a number") כָּל("all") זָכָר("remembered") מִ/בֶּן("from son") חֹדֶשׁ("month") וָ/מָעְלָ/ה("and the upper part (directional)") שְׁמֹנַת("a cardinal num") אֲלָפִים("hence") וְ/שֵׁשׁ("and six") מֵאוֹת("a hundred") שֹׁמְרֵי("to hedge about") מִשְׁמֶרֶת("watch") הַ/קֹּדֶשׁ("the holy place")  
  *according to the number of all the males, from a month old and upward, eight thousand and six hundred, keepers of the charge of the sanctuary.*
- **Deuteronomy 12:26** — רַק("leanness") קָדָשֶׁי/ךָ("holy place your/you") אֲשֶׁר("which") יִהְיוּ("be") לְ/ךָ("? your/you") וּ/נְדָרֶי/ךָ("and vow your/you") תִּשָּׂא("bear") וּ/בָאתָ("and come") אֶל("to") הַ/מָּקוֹם("the the place") אֲשֶׁר("which") יִבְחַר("to try") יְהוָה("the LORD")  
  *Only thy holy things which thou hast, and thy vows, thou shalt take, and go unto the place which the LORD shall choose;*

### טָמֵא (tame, unclean) — dictionary no. 2931

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 0 | 0 | 47 | 11 | 8 | 66 | 88 |

- **Leviticus 5:2** — אוֹ("desire") נֶפֶשׁ("soul") אֲשֶׁר("which") תִּגַּע("to touch") בְּ/כָל("in all") דָּבָר("word") טָמֵא("unclean") אוֹ("desire") בְ/נִבְלַת("in carcass") חַיָּה("living creature") טְמֵאָה("unclean") אוֹ("desire") בְּ/נִבְלַת("in carcass") בְּהֵמָה("beast") טְמֵאָה("unclean") אוֹ("desire") בְּ/נִבְלַת("in carcass") שֶׁרֶץ("swarming thing") טָמֵא("unclean") וְ/נֶעְלַם("and to veil from s") מִמֶּ/נּוּ("from our/us") וְ/הוּא("and he/it") טָמֵא("unclean") וְ/אָשֵׁם("and to be guilty")  
  *or if any one touch any unclean thing, whether it be the carcass of an unclean beast, or the carcass of unclean cattle, or the carcass of unclean swarming things, and be guilty, it being hidden from him that he is unclean;*
- **Numbers 5:2** — צַו("command") אֶת("[object]") בְּנֵי("son") יִשְׂרָאֵל("Israel") וִ/ישַׁלְּחוּ("and to send away") מִן("from") הַ/מַּחֲנֶה("the camp") כָּל("all") צָרוּעַ("to scourge") וְ/כָל("and all") זָב("to flow freely") וְ/כֹל("and all") טָמֵא("unclean") לָ/נָפֶשׁ("to soul")  
  *'Command the children of Israel, that they put out of the camp every leper, and every one that hath an issue, and whosoever is unclean by the dead;*
- **Deuteronomy 12:15** — רַק("leanness") בְּ/כָל("in all") אַוַּת("longing") נַפְשְׁ/ךָ("soul your/you") תִּזְבַּח("to slaughter a") וְ/אָכַלְתָּ("and to eat") בָשָׂר("flesh") כְּ/בִרְכַּת("as benediction") יְהוָה("the LORD") אֱלֹהֶי/ךָ("God your/you") אֲשֶׁר("which") נָתַן("give") לְ/ךָ("? your/you") בְּ/כָל("in all") שְׁעָרֶי/ךָ("gate your/you") הַ/טָּמֵא("the unclean") וְ/הַ/טָּהוֹר("and the clean") יֹאכְלֶ/נּוּ("to eat his/him") כַּ/צְּבִי("as splendor") וְ/כָ/אַיָּל("and as a stag or male")  
  *Notwithstanding thou mayest kill and eat flesh within all thy gates, after all the desire of thy soul, according to the blessing of the LORD thy God which He hath given thee; the unclean and the clean may eat thereof, as of the gazelle, and as of the hart.*

### טָהוֹר (tahor, clean, pure) — dictionary no. 2889

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 6 | 28 | 21 | 8 | 6 | 69 | 93 |

- **Genesis 7:2** — מִ/כֹּל("from all") הַ/בְּהֵמָה("the beast") הַ/טְּהוֹרָה("the clean") תִּקַּח("take") לְ/ךָ("? your/you") שִׁבְעָה("seven") שִׁבְעָה("seven") אִישׁ("man") וְ/אִשְׁתּ/וֹ("and woman his/him") וּ/מִן("and from") הַ/בְּהֵמָה("the beast") אֲשֶׁר("which") לֹא("not") טְהֹרָה("clean") הִוא("he/it") שְׁנַיִם("two") אִישׁ("man") וְ/אִשְׁתּ/וֹ("and woman his/him")  
  *Of every clean beast thou shalt take to thee seven and seven, each with his mate; and of the beasts that are not clean two [and two], each with his mate;*
- **Exodus 25:11** — וְ/צִפִּיתָ("and to sheet over") אֹת/וֹ("[object] his/him") זָהָב("gold") טָהוֹר("clean") מִ/בַּיִת("from house") וּ/מִ/חוּץ("and from separate by aw") תְּצַפֶּ/נּוּ("to sheet over his/him") וְ/עָשִׂיתָ("and do/make") עָלָי/ו("on his/him") זֵר("a chaplet") זָהָב("gold") סָבִיב("as noun) a cir")  
  *And thou shalt overlay it with pure gold, within and without shalt thou overlay it, and shalt make upon it a crown of gold round about.*
- **Leviticus 4:12** — וְ/הוֹצִיא("and go out") אֶת("[object]") כָּל("all") הַ/פָּר("the bull") אֶל("to") מִ/חוּץ("from separate by aw") לַ/מַּחֲנֶה("to camp") אֶל("to") מָקוֹם("the place") טָהוֹר("clean") אֶל("to") שֶׁפֶךְ("an emptying pl") הַ/דֶּשֶׁן("the the fat") וְ/שָׂרַף("and burn") אֹת/וֹ("[object] his/him") עַל("on") עֵצִים("a tree") בָּ/אֵשׁ("in fire") עַל("on") שֶׁפֶךְ("an emptying pl") הַ/דֶּשֶׁן("the the fat") יִשָּׂרֵף("burn")  
  *even the whole bullock shall he carry forth without the camp unto a clean place, where the ashes are poured out, and burn it on wood with fire; where the ashes are poured out shall it be burnt.*
- **Numbers 5:28** — וְ/אִם("and if") לֹא("not") נִטְמְאָה("to be foul") הָ/אִשָּׁה("the woman") וּ/טְהֹרָה("and clean") הִוא("he/it") וְ/נִקְּתָה("and cleared") וְ/נִזְרְעָה("and to sow") זָרַע("seed")  
  *And if the woman be not defiled, but be clean; then she shall be cleared, and shall conceive seed.*
- **Deuteronomy 12:15** — רַק("leanness") בְּ/כָל("in all") אַוַּת("longing") נַפְשְׁ/ךָ("soul your/you") תִּזְבַּח("to slaughter a") וְ/אָכַלְתָּ("and to eat") בָשָׂר("flesh") כְּ/בִרְכַּת("as benediction") יְהוָה("the LORD") אֱלֹהֶי/ךָ("God your/you") אֲשֶׁר("which") נָתַן("give") לְ/ךָ("? your/you") בְּ/כָל("in all") שְׁעָרֶי/ךָ("gate your/you") הַ/טָּמֵא("the unclean") וְ/הַ/טָּהוֹר("and the clean") יֹאכְלֶ/נּוּ("to eat his/him") כַּ/צְּבִי("as splendor") וְ/כָ/אַיָּל("and as a stag or male")  
  *Notwithstanding thou mayest kill and eat flesh within all thy gates, after all the desire of thy soul, according to the blessing of the LORD thy God which He hath given thee; the unclean and the clean may eat thereof, as of the gazelle, and as of the hart.*

### חֵרֶם (cherem, a devoted thing, the ban) — dictionary no. 2764 a

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 0 | 0 | 4 | 1 | 3 | 8 | 29 |

- **Leviticus 27:21** — וְ/הָיָה("and be") הַ/שָּׂדֶה("the field") בְּ/צֵאת/וֹ("in go out his/him") בַ/יֹּבֵל("in jubilee") קֹדֶשׁ("holy place") לַ/יהוָה("to the LORD") כִּ/שְׂדֵה("as field") הַ/חֵרֶם("the devoted") לַ/כֹּהֵן("to priest") תִּהְיֶה("be") אֲחֻזָּת/וֹ("holding his/him")  
  *But the field, when it goeth out in the jubilee, shall be holy unto the LORD, as a field devoted; the possession thereof shall be the priest's.*
- **Numbers 18:14** — כָּל("all") חֵרֶם("devoted") בְּ/יִשְׂרָאֵל("in Israel") לְ/ךָ("? your/you") יִהְיֶה("be")  
  *Every thing devoted in Israel shall be thine.*
- **Deuteronomy 7:26** — וְ/לֹא("and not") תָבִיא("come") תוֹעֵבָה("abomination") אֶל("to") בֵּיתֶ/ךָ("house your/you") וְ/הָיִיתָ("and be") חֵרֶם("devoted") כָּמֹ/הוּ("a form of the  his/him") שַׁקֵּץ("to be filthy") תְּשַׁקְּצֶ/נּוּ("to be filthy his/him") וְ/תַעֵב("and to loathe") תְּתַעֲבֶ/נּוּ("to loathe his/him") כִּי("for/when") חֵרֶם("devoted") הוּא("he/it")  
  *And thou shalt not bring an abomination into thy house, and be accursed like unto it; thou shalt utterly detest it, and thou shalt utterly abhor it; for it is a devoted thing.*

### נִדָּה (niddah, the menstruant; the water of separation) — dictionary no. 5079

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 0 | 0 | 13 | 6 | 0 | 19 | 29 |

- **Leviticus 12:2** — דַּבֵּר("speak") אֶל("to") בְּנֵי("son") יִשְׂרָאֵל("Israel") לֵ/אמֹר("to say") אִשָּׁה("woman") כִּי("for/when") תַזְרִיעַ("to sow") וְ/יָלְדָה("and to bear young") זָכָר("remembered") וְ/טָמְאָה("and to be foul") שִׁבְעַת("seven") יָמִים("day") כִּ/ימֵי("as day") נִדַּת("menstruant") דְּוֺתָ/הּ("to be sick her") תִּטְמָא("to be foul")  
  *Speak unto the children of Israel, saying: If a woman be delivered, and bear a man‑child, then she shall be unclean seven days; as in the days of the impurity of her sickness shall she be unclean.*
- **Numbers 19:9** — וְ/אָסַף("and to gather for ") אִישׁ("man") טָהוֹר("clean") אֵת("[object]") אֵפֶר("ashes") הַ/פָּרָה("the cow") וְ/הִנִּיחַ("and to deposit") מִ/חוּץ("from separate by aw") לַ/מַּחֲנֶה("to camp") בְּ/מָקוֹם("in the place") טָהוֹר("clean") וְ/הָיְתָה("and be") לַ/עֲדַת("to a stated assem") בְּנֵי("son") יִשְׂרָאֵל("Israel") לְ/מִשְׁמֶרֶת("to watch") לְ/מֵי("to water") נִדָּה("menstruant") חַטָּאת("sin offering") הִוא("he/it")  
  *And a man that is clean shall gather up the ashes of the heifer, and lay them up without the camp in a clean place, and it shall be kept for the congregation of the children of Israel for a water of sprinkling; it is a purification from sin.*

### צָרַעַת (tzaraat, the leprous mark) — dictionary no. 6883

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 0 | 0 | 29 | 0 | 1 | 30 | 35 |

- **Leviticus 13:2** — אָדָם("human") כִּי("for/when") יִהְיֶה("be") בְ/עוֹר("in skin") בְּשָׂר/וֹ("flesh his/him") שְׂאֵת("an elevation o") אוֹ("desire") סַפַּחַת("the mange") אוֹ("desire") בַהֶרֶת("a whitish spot") וְ/הָיָה("and be") בְ/עוֹר("in skin") בְּשָׂר/וֹ("flesh his/him") לְ/נֶגַע("to a blow") צָרָעַת("leprous mark") וְ/הוּבָא("and come") אֶל("to") אַהֲרֹן("Aharon") הַ/כֹּהֵן("the priest") אוֹ("desire") אֶל("to") אַחַד("one") מִ/בָּנָי/ו("from son his/him") הַ/כֹּהֲנִים("the priest")  
  *When a man shall have in the skin of his flesh a rising, or a scab, or a bright spot, and it become in the skin of his flesh the plague of leprosy, then he shall be brought unto Aaron the priest, or unto one of his sons the priests.*
- **Deuteronomy 24:8** — הִשָּׁמֶר("to hedge about") בְּ/נֶגַע("in a blow") הַ/צָּרַעַת("the leprous mark") לִ/שְׁמֹר("to to hedge about") מְאֹד("vehemence") וְ/לַ/עֲשׂוֹת("and to do/make") כְּ/כֹל("as all") אֲשֶׁר("which") יוֹרוּ("to flow as wat") אֶתְ/כֶם("[object] your/you(pl)") הַ/כֹּהֲנִים("the priest") הַ/לְוִיִּם("the a Levite or de") כַּ/אֲשֶׁר("as which") צִוִּיתִ/ם("command their/them") תִּשְׁמְרוּ("to hedge about") לַ/עֲשׂוֹת("to do/make")  
  *Take heed in the plague of leprosy, that thou observe diligently, and do according to all that the priests the Levites shall teach you, as I commanded them, so ye shall observe to do.*

### נָזִיר (nazir, the nazirite) — dictionary no. 5139

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 1 | 0 | 2 | 6 | 1 | 10 | 16 |

- **Genesis 49:26** — בִּרְכֹת("benediction") אָבִי/ךָ("father your/you") גָּבְרוּ("to be strong") עַל("on") בִּרְכֹת("benediction") הוֹרַ/י("to be my/me") עַד("until") תַּאֲוַת("a limit") גִּבְעֹת("a hillock") עוֹלָם("forever") תִּהְיֶין("be") לְ/רֹאשׁ("to the head") יוֹסֵף("Joseph") וּ/לְ/קָדְקֹד("and to the crown of t") נְזִיר("nazirite") אֶחָי/ו("brother his/him")  
  *The blessings of thy father Are mighty beyond the blessings of my progenitors Unto the utmost bound of the everlasting hills; They shall be on the head of Joseph, And on the crown of the head of the prince among his brethren.*
- **Leviticus 25:5** — אֵת("[object]") סְפִיחַ("something") קְצִירְ/ךָ("severed your/you") לֹא("not") תִקְצוֹר("to dock off") וְ/אֶת("and [object]") עִנְּבֵי("a grape") נְזִירֶ/ךָ("nazirite your/you") לֹא("not") תִבְצֹר("to gather grap") שְׁנַת("year") שַׁבָּתוֹן("a sabbatism or") יִהְיֶה("be") לָ/אָרֶץ("to land")  
  *That which groweth of itself of thy harvest thou shalt not reap, and the grapes of thy undressed vine thou shalt not gather; it shall be a year of solemn rest for the land.*
- **Numbers 6:2** — דַּבֵּר("speak") אֶל("to") בְּנֵי("son") יִשְׂרָאֵל("Israel") וְ/אָמַרְתָּ("and say") אֲלֵ/הֶם("to their/them") אִישׁ("man") אוֹ("desire") אִשָּׁה("woman") כִּי("for/when") יַפְלִא("perhaps to sep") לִ/נְדֹּר("to to promise") נֶדֶר("vow") נָזִיר("nazirite") לְ/הַזִּיר("to to hold aloof") לַ/יהוָה("to the LORD")  
  *Speak unto the children of Israel, and say unto them: When either man or woman shall clearly utter a vow, the vow of a Nazirite, to consecrate himself unto the LORD,*
- **Deuteronomy 33:16** — וּ/מִ/מֶּגֶד("and from a distinguishe") אֶרֶץ("land") וּ/מְלֹאָ/הּ("and fulness her") וּ/רְצוֹן("and delight") שֹׁכְנִי("to reside or p") סְנֶה("a bramble") תָּבוֹאתָ/ה("come (paragogic)") לְ/רֹאשׁ("to the head") יוֹסֵף("Joseph") וּ/לְ/קָדְקֹד("and to the crown of t") נְזִיר("nazirite") אֶחָי/ו("brother his/him")  
  *And for the precious things of the earth and the fulness thereof, And the good will of Him that dwelt in the bush; Let the blessing come upon the head of Joseph, And upon the crown of the head of him that is prince among his brethren.*

### שַׁבָּת (shabbat, the sabbath; also a week; also the seventh year) — dictionary no. 7676

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 0 | 15 | 25 | 4 | 3 | 47 | 111 |

- **Exodus 16:23** — וַ/יֹּאמֶר("and say") אֲלֵ/הֶם("to their/them") הוּא("he/it") אֲשֶׁר("which") דִּבֶּר("speak") יְהוָה("the LORD") שַׁבָּתוֹן("a sabbatism or") שַׁבַּת("sabbath") קֹדֶשׁ("holy place") לַ/יהוָה("to the LORD") מָחָר("the morrow") אֵת("[object]") אֲשֶׁר("which") תֹּאפוּ("to cook") אֵפוּ("to cook") וְ/אֵת("and [object]") אֲשֶׁר("which") תְּבַשְּׁלוּ("to boil up") בַּשֵּׁלוּ("to boil up") וְ/אֵת("and [object]") כָּל("all") הָ/עֹדֵף("the to be") הַנִּיחוּ("to deposit") לָ/כֶם("? your/you(pl)") לְ/מִשְׁמֶרֶת("to watch") עַד("until") הַ/בֹּקֶר("the morning")  
  *And he said unto them: ‘This is that which the LORD hath spoken: To‑morrow is a solemn rest, a holy sabbath unto the LORD. Bake that which ye will bake, and seethe that which ye will seethe; and all that remaineth over lay up for you to be kept until the morning.'*
- **Leviticus 16:31** — שַׁבַּת("sabbath") שַׁבָּתוֹן("a sabbatism or") הִיא("he/it") לָ/כֶם("? your/you(pl)") וְ/עִנִּיתֶם("and to depress lit") אֶת("[object]") נַפְשֹׁתֵי/כֶם("soul your/you(pl)") חֻקַּת("statute") עוֹלָם("forever")  
  *It is a sabbath of solemn rest unto you, and ye shall afflict your souls; it is a statute for ever.*
- **Numbers 15:32** — וַ/יִּהְיוּ("and be") בְנֵי("son") יִשְׂרָאֵל("Israel") בַּ/מִּדְבָּר("in wilderness") וַ/יִּמְצְאוּ("and to come forth ") אִישׁ("man") מְקֹשֵׁשׁ("to forage for ") עֵצִים("a tree") בְּ/יוֹם("in day") הַ/שַּׁבָּת("the sabbath")  
  *And while the children of Israel were in the wilderness, they found a man gathering sticks upon the sabbath day.*
- **Deuteronomy 5:12** — שָׁמוֹר("to hedge about") אֶת("[object]") יוֹם("day") הַ/שַׁבָּת("the sabbath") לְ/קַדְּשׁ/וֹ("to hallow his/him") כַּ/אֲשֶׁר("as which") צִוְּ/ךָ("command your/you") יְהוָה("the LORD") אֱלֹהֶי/ךָ("God your/you")  
  *Observe the sabbath day, to keep it holy, as the LORD thy God commanded thee.*

### מוֹעֵד (moed, the appointed time; the tent of meeting) — dictionary no. 4150

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 4 | 38 | 49 | 65 | 4 | 160 | 223 |

- **Genesis 1:14** — וַ/יֹּאמֶר("and say") אֱלֹהִים("God") יְהִי("be") מְאֹרֹת("a luminous bod") בִּ/רְקִיעַ("in an expanse") הַ/שָּׁמַיִם("the the sky") לְ/הַבְדִּיל("to to divide") בֵּין("between") הַ/יּוֹם("the day") וּ/בֵין("and between") הַ/לָּיְלָה("the night") וְ/הָיוּ("and be") לְ/אֹתֹת("to a signal") וּ/לְ/מוֹעֲדִים("and to appointed time") וּ/לְ/יָמִים("and to day") וְ/שָׁנִים("and year")  
  *And God said: ‘Let there be lights in the firmament of the heaven to divide the day from the night; and let them be for signs, and for seasons, and for days and years;*
- **Exodus 9:5** — וַ/יָּשֶׂם("and to put") יְהוָה("the LORD") מוֹעֵד("appointed time") לֵ/אמֹר("to say") מָחָר("the morrow") יַעֲשֶׂה("do/make") יְהוָה("the LORD") הַ/דָּבָר("the word") הַ/זֶּה("the this") בָּ/אָרֶץ("in land")  
  *And the LORD appointed a set time, saying: ‘Tomorrow the LORD shall do this thing in the land.'*
- **Leviticus 1:1** — וַ/יִּקְרָא("and call") אֶל("to") מֹשֶׁה("Moses") וַ/יְדַבֵּר("and speak") יְהוָה("the LORD") אֵלָי/ו("to his/him") מֵ/אֹהֶל("from tent") מוֹעֵד("appointed time") לֵ/אמֹר("to say")  
  *And the LORD called unto Moses, and spoke unto him out of the tent of meeting, saying:*
- **Numbers 1:1** — וַ/יְדַבֵּר("and speak") יְהוָה("the LORD") אֶל("to") מֹשֶׁה("Moses") בְּ/מִדְבַּר("in wilderness") סִינַי("Sinai") בְּ/אֹהֶל("in tent") מוֹעֵד("appointed time") בְּ/אֶחָד("in one") לַ/חֹדֶשׁ("to month") הַ/שֵּׁנִי("the double") בַּ/שָּׁנָה("in year") הַ/שֵּׁנִית("the double") לְ/צֵאתָ/ם("to go out their/them") מֵ/אֶרֶץ("from land") מִצְרַיִם("Mitsrajim") לֵ/אמֹר("to say")  
  *AND THE LORD spoke unto Moses in the wilderness of Sinai, in the tent of meeting, on the first day of the second month, in the second year after they were come out of the land of Egypt, saying:*
- **Deuteronomy 16:6** — כִּי("for/when") אִם("if") אֶל("to") הַ/מָּקוֹם("the the place") אֲשֶׁר("which") יִבְחַר("to try") יְהוָה("the LORD") אֱלֹהֶי/ךָ("God your/you") לְ/שַׁכֵּן("to to reside or p") שְׁמ/וֹ("name his/him") שָׁם("there") תִּזְבַּח("to slaughter a") אֶת("[object]") הַ/פֶּסַח("the Passover") בָּ/עָרֶב("in evening") כְּ/בוֹא("as come") הַ/שֶּׁמֶשׁ("the the sun") מוֹעֵד("appointed time") צֵאתְ/ךָ("go out your/you") מִ/מִּצְרָיִם("from Mitsrajim")  
  *but at the place which the LORD thy God shall choose to cause His name to dwell in, there thou shalt sacrifice the passover‑offering at even, at the going down of the sun, at the season that thou camest forth out of Egypt.*

### פֶּסַח (pesach, the Passover) — dictionary no. 6453

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 0 | 6 | 1 | 11 | 4 | 22 | 49 |

- **Exodus 12:11** — וְ/כָכָה("and just so") תֹּאכְלוּ("to eat") אֹת/וֹ("[object] his/him") מָתְנֵי/כֶם("the waist or s your/you(pl)") חֲגֻרִים("to gird on") נַעֲלֵי/כֶם("a sandal tongu your/you(pl)") בְּ/רַגְלֵי/כֶם("in a foot your/you(pl)") וּ/מַקֶּלְ/כֶם("and a shoot your/you(pl)") בְּ/יֶדְ/כֶם("in hand your/you(pl)") וַ/אֲכַלְתֶּם("and to eat") אֹת/וֹ("[object] his/him") בְּ/חִפָּזוֹן("in hasty flight") פֶּסַח("Passover") הוּא("he/it") לַ/יהוָה("to the LORD")  
  *And thus shall ye eat it: with your loins girded, your shoes on your feet, and your staff in your hand; and ye shall eat it in haste - it is the LORD's passover.*
- **Leviticus 23:5** — בַּ/חֹדֶשׁ("in month") הָ/רִאשׁוֹן("the first") בְּ/אַרְבָּעָה("in four") עָשָׂר("ten") לַ/חֹדֶשׁ("to month") בֵּין("between") הָ/עַרְבָּיִם("the evening") פֶּסַח("Passover") לַ/יהוָה("to the LORD")  
  *In the first month, on the fourteenth day of the month at dusk, is the LORD'S passover.*
- **Numbers 9:2** — וְ/יַעֲשׂוּ("and do/make") בְנֵי("son") יִשְׂרָאֵל("Israel") אֶת("[object]") הַ/פָּסַח("the Passover") בְּ/מוֹעֲד/וֹ("in appointed time his/him")  
  *'Let the children of Israel keep the passover in its appointed season.*
- **Deuteronomy 16:1** — שָׁמוֹר("to hedge about") אֶת("[object]") חֹדֶשׁ("month") הָ/אָבִיב("the green") וְ/עָשִׂיתָ("and do/make") פֶּסַח("Passover") לַ/יהוָה("to the LORD") אֱלֹהֶי/ךָ("God your/you") כִּי("for/when") בְּ/חֹדֶשׁ("in month") הָ/אָבִיב("the green") הוֹצִיאֲ/ךָ("go out your/you") יְהוָה("the LORD") אֱלֹהֶי/ךָ("God your/you") מִ/מִּצְרַיִם("from Mitsrajim") לָיְלָה("night")  
  *Observe the month of Abib, and keep the passover unto the LORD thy God; for in the month of Abib the LORD thy God brought thee forth out of Egypt by night.*

### מַצָּה (matzah, unleavened bread) — dictionary no. 4682

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 1 | 16 | 12 | 7 | 3 | 39 | 53 |

- **Genesis 19:3** — וַ/יִּפְצַר("and to peck at") בָּ/ם("? their/them") מְאֹד("vehemence") וַ/יָּסֻרוּ("and to turn off") אֵלָי/ו("to his/him") וַ/יָּבֹאוּ("and come") אֶל("to") בֵּית/וֹ("house his/him") וַ/יַּעַשׂ("and do/make") לָ/הֶם("? their/them") מִשְׁתֶּה("drink") וּ/מַצּוֹת("and unleavened bread") אָפָה("to cook") וַ/יֹּאכֵלוּ("and to eat")  
  *And he urged them greatly; and they turned in unto him, and entered into his house; and he made them a feast, and did bake unleavened bread, and they did eat.*
- **Exodus 12:8** — וְ/אָכְלוּ("and to eat") אֶת("[object]") הַ/בָּשָׂר("the flesh") בַּ/לַּיְלָה("in night") הַ/זֶּה("the this") צְלִי("roasted") אֵשׁ("fire") וּ/מַצּוֹת("and unleavened bread") עַל("on") מְרֹרִים("a bitter herb") יֹאכְלֻ/הוּ("to eat his/him")  
  *And they shall eat the flesh in that night, roast with fire, and unleavened bread; with bitter herbs they shall eat it.*
- **Leviticus 2:4** — וְ/כִי("and for/when") תַקְרִב("bring near / offer") קָרְבַּן("offering") מִנְחָה("meal offering") מַאֲפֵה("something bake") תַנּוּר("a fire‑pot") סֹלֶת("flour") חַלּוֹת("a cake") מַצֹּת("unleavened bread") בְּלוּלֹת("to overflow") בַּ/שֶּׁמֶן("in grease") וּ/רְקִיקֵי("and a thin cake") מַצּוֹת("unleavened bread") מְשֻׁחִים("to rub with oi") בַּ/שָּׁמֶן("in grease")  
  *And when thou bringest a meal‑offering baked in the oven, it shall be unleavened cakes of fine flour mingled with oil, or unleavened wafers spread with oil.*
- **Numbers 6:15** — וְ/סַל("and a willow twig") מַצּוֹת("unleavened bread") סֹלֶת("flour") חַלֹּת("a cake") בְּלוּלֹת("to overflow") בַּ/שֶּׁמֶן("in grease") וּ/רְקִיקֵי("and a thin cake") מַצּוֹת("unleavened bread") מְשֻׁחִים("to rub with oi") בַּ/שָּׁמֶן("in grease") וּ/מִנְחָתָ/ם("and meal offering their/them") וְ/נִסְכֵּי/הֶם("and drink offering their/them")  
  *and a basket of unleavened bread, cakes of fine flour mingled with oil, and unleavened wafers spread with oil, and their meal‑offering, and their drink‑offerings.*
- **Deuteronomy 16:3** — לֹא("not") תֹאכַל("to eat") עָלָי/ו("on his/him") חָמֵץ("leaven") שִׁבְעַת("seven") יָמִים("day") תֹּאכַל("to eat") עָלָי/ו("on his/him") מַצּוֹת("unleavened bread") לֶחֶם("food") עֹנִי("depression") כִּי("for/when") בְ/חִפָּזוֹן("in hasty flight") יָצָאתָ("go out") מֵ/אֶרֶץ("from land") מִצְרַיִם("Mitsrajim") לְמַעַן("heed") תִּזְכֹּר("to mark") אֶת("[object]") יוֹם("day") צֵאתְ/ךָ("go out your/you") מֵ/אֶרֶץ("from land") מִצְרַיִם("Mitsrajim") כֹּל("all") יְמֵי("day") חַיֶּי/ךָ("living creature your/you")  
  *Thou shalt eat no leavened bread with it; seven days shalt thou eat unleavened bread therewith, even the bread of affliction; for in haste didst thou come forth out of the land of Egypt; that thou mayest remember the day when thou camest forth out of the land of Egypt all the days of thy life.*

### יוֹבֵל (yovel, the jubilee; also the ram's horn) — dictionary no. 3104

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 0 | 1 | 20 | 1 | 0 | 22 | 27 |

- **Exodus 19:13** — לֹא("not") תִגַּע("to touch") בּ/וֹ("? his/him") יָד("hand") כִּי("for/when") סָקוֹל("stone") יִסָּקֵל("stone") אוֹ("desire") יָרֹה("to flow as wat") יִיָּרֶה("to flow as wat") אִם("if") בְּהֵמָה("beast") אִם("if") אִישׁ("man") לֹא("not") יִחְיֶה("to live") בִּ/מְשֹׁךְ("in to draw") הַ/יֹּבֵל("the jubilee") הֵמָּה("they") יַעֲלוּ("to ascend") בָ/הָר("in a mountain or ")  
  *no hand shall touch him, but he shall surely be stoned, or shot through; whether it be beast or man, it shall not live; when the ram's horn soundeth long, they shall come up to the mount.'*
- **Leviticus 25:10** — וְ/קִדַּשְׁתֶּם("and hallow") אֵת("[object]") שְׁנַת("year") הַ/חֲמִשִּׁים("the fifty") שָׁנָה("year") וּ/קְרָאתֶם("and call") דְּרוֹר("freedom") בָּ/אָרֶץ("in land") לְ/כָל("to all") יֹשְׁבֶי/הָ("to sit down her") יוֹבֵל("jubilee") הִוא("he/it") תִּהְיֶה("be") לָ/כֶם("? your/you(pl)") וְ/שַׁבְתֶּם("and restore") אִישׁ("man") אֶל("to") אֲחֻזָּת/וֹ("holding his/him") וְ/אִישׁ("and man") אֶל("to") מִשְׁפַּחְתּ/וֹ("family his/him") תָּשֻׁבוּ("restore")  
  *And ye shall hallow the fiftieth year, and proclaim liberty throughout the land unto all the inhabitants thereof; it shall be a jubilee unto you; and ye shall return every man unto his possession, and ye shall return every man unto his family.*
- **Numbers 36:4** — וְ/אִם("and if") יִהְיֶה("be") הַ/יֹּבֵל("the jubilee") לִ/בְנֵי("to son") יִשְׂרָאֵל("Israel") וְ/נוֹסְפָה("and to add or augm") נַחֲלָתָ/ן("inheritance their/them") עַל("on") נַחֲלַת("inheritance") הַ/מַּטֶּה("the tribe") אֲשֶׁר("which") תִּהְיֶינָה("be") לָ/הֶם("? their/them") וּ/מִ/נַּחֲלַת("and from inheritance") מַטֵּה("tribe") אֲבֹתֵי/נוּ("father our/us") יִגָּרַע("to scrape off") נַחֲלָתָ/ן("inheritance their/them")  
  *And when the jubilee of the children of Israel shall be, then will their inheritance be added unto the inheritance of the tribe whereunto they shall belong; so will their inheritance be taken away from the inheritance of the tribe of our fathers.'*

### אֲחֻזָּה (achuzzah, a holding (of land)) — dictionary no. 272

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 9 | 0 | 20 | 9 | 1 | 39 | 66 |

- **Genesis 17:8** — וְ/נָתַתִּי("and give") לְ/ךָ("? your/you") וּ/לְ/זַרְעֲ/ךָ("and to seed your/you") אַחֲרֶי/ךָ("the hind part your/you") אֵת("[object]") אֶרֶץ("land") מְגֻרֶי/ךָ("a temporary ab your/you") אֵת("[object]") כָּל("all") אֶרֶץ("land") כְּנַעַן("Kenaan") לַ/אֲחֻזַּת("to holding") עוֹלָם("forever") וְ/הָיִיתִי("and be") לָ/הֶם("? their/them") לֵ/אלֹהִים("to God")  
  *And I will give unto thee, and to thy seed after thee, the land of thy sojournings, all the land of Canaan, for an everlasting possession; and I will be their God.'*
- **Leviticus 14:34** — כִּי("for/when") תָבֹאוּ("come") אֶל("to") אֶרֶץ("land") כְּנַעַן("Kenaan") אֲשֶׁר("which") אֲנִי("I") נֹתֵן("give") לָ/כֶם("? your/you(pl)") לַ/אֲחֻזָּה("to holding") וְ/נָתַתִּי("and give") נֶגַע("a blow") צָרַעַת("leprous mark") בְּ/בֵית("in house") אֶרֶץ("land") אֲחֻזַּתְ/כֶם("holding your/you(pl)")  
  *When ye are come into the land of Canaan, which I give to you for a possession, and I put the plague of leprosy in a house of the land of your possession;*
- **Numbers 27:4** — לָ/מָּה("to interrogative ") יִגָּרַע("to scrape off") שֵׁם("name") אָבִי/נוּ("father our/us") מִ/תּוֹךְ("from a bisection") מִשְׁפַּחְתּ/וֹ("family his/him") כִּי("for/when") אֵין("a non‑entity") ל/וֹ("? his/him") בֵּן("son") תְּנָ/ה("give (paragogic)") לָּ/נוּ("? our/us") אֲחֻזָּה("holding") בְּ/תוֹךְ("in a bisection") אֲחֵי("brother") אָבִי/נוּ("father our/us")  
  *Why should the name of our father be done away from among his family, because he had no son? Give unto us a possession among the brethren of our father.'*
- **Deuteronomy 32:49** — עֲלֵה("to ascend") אֶל("to") הַר("a mountain or ") הָ/עֲבָרִים("the Abarim") הַ/זֶּה("the this") הַר("a mountain or ") נְבוֹ("Nebo") אֲשֶׁר("which") בְּ/אֶרֶץ("in land") מוֹאָב("Moab") אֲשֶׁר("which") עַל("on") פְּנֵי("face") יְרֵחוֹ("Jericho or Jer") וּ/רְאֵה("and see") אֶת("[object]") אֶרֶץ("land") כְּנַעַן("Kenaan") אֲשֶׁר("which") אֲנִי("I") נֹתֵן("give") לִ/בְנֵי("to son") יִשְׂרָאֵל("Israel") לַ/אֲחֻזָּה("to holding")  
  *'Get thee up into this mountain of Abarim, unto mount Nebo, which is in the land of Moab, that is over against Jericho; and behold the land of Canaan, which I give unto the children of Israel for a possession;*

### נַחֲלָה (nachalah, an inheritance (the estate; the land)) — dictionary no. 5159

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 2 | 1 | 0 | 46 | 25 | 74 | 222 |

- **Genesis 31:14** — וַ/תַּעַן("and to eye or") רָחֵל("Rachel") וְ/לֵאָה("and Leah") וַ/תֹּאמַרְנָה("and say") ל/וֹ("? his/him") הַ/עוֹד("? again") לָ/נוּ("? our/us") חֵלֶק("smoothness") וְ/נַחֲלָה("and inheritance") בְּ/בֵית("in house") אָבִי/נוּ("father our/us")  
  *And Rachel and Leah answered and said unto him: ‘Is there yet any portion or inheritance for us in our father's house?*
- **Exodus 15:17** — תְּבִאֵ/מוֹ("come their/them") וְ/תִטָּעֵ/מוֹ("and to strike in their/them") בְּ/הַר("in a mountain or ") נַחֲלָתְ/ךָ("inheritance your/you") מָכוֹן("a fixture") לְ/שִׁבְתְּ/ךָ("to to sit down your/you") פָּעַלְתָּ("to do or make") יְהוָה("the LORD") מִקְּדָשׁ("sanctuary") אֲדֹנָ/י("the Lord my/me") כּוֹנְנוּ("to be erect") יָדֶי/ךָ("hand your/you")  
  *Thou bringest them in, and plantest them in the mountain of Thine inheritance, The place, O LORD, which Thou hast made for Thee to dwell in, The sanctuary, O Lord, which Thy hands have established.*
- **Numbers 16:14** — אַף("meaning access") לֹא("not") אֶל("to") אֶרֶץ("land") זָבַת("to flow freely") חָלָב("milk") וּ/דְבַשׁ("and honey") הֲבִיאֹתָ/נוּ("come our/us") וַ/תִּתֶּן("and give") לָ/נוּ("? our/us") נַחֲלַת("inheritance") שָׂדֶה("field") וָ/כָרֶם("and vineyard") הַ/עֵינֵי("? eye") הָ/אֲנָשִׁים("the man") הָ/הֵם("the they") תְּנַקֵּר("to bore") לֹא("not") נַעֲלֶה("to ascend")  
  *Moreover thou hast not brought us into a land flowing with milk and honey, nor given us inheritance of fields and vineyards; wilt thou put out the eyes of these men? we will not come up.'*
- **Deuteronomy 4:20** — וְ/אֶתְ/כֶם("and [object] your/you(pl)") לָקַח("take") יְהוָה("the LORD") וַ/יּוֹצִא("and go out") אֶתְ/כֶם("[object] your/you(pl)") מִ/כּוּר("from a pot or furna") הַ/בַּרְזֶל("the iron") מִ/מִּצְרָיִם("from Mitsrajim") לִ/הְיוֹת("to be") ל/וֹ("? his/him") לְ/עַם("to a people") נַחֲלָה("inheritance") כַּ/יּוֹם("as day") הַ/זֶּה("the this")  
  *But you hath the LORD taken and brought forth out of the iron furnace, out of Egypt, to be unto Him a people of inheritance, as ye are this day.*

### מֶלֶךְ (melekh, a king (Israel's; a foreign one)) — dictionary no. 4428

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 41 | 14 | 0 | 20 | 26 | 101 | 2522 |

- **Genesis 14:1** — וַ/יְהִי("and be") בִּ/ימֵי("in day") אַמְרָפֶל("Amraphel") מֶלֶךְ("king") שִׁנְעָר("Shinar") אַרְיוֹךְ("Arjok") מֶלֶךְ("king") אֶלָּסָר("Ellasar") כְּדָרְלָעֹמֶר("Kedorlaomer") מֶלֶךְ("king") עֵילָם("Elam") וְ/תִדְעָל("and Tidal") מֶלֶךְ("king") גּוֹיִם("a foreign nati")  
  *And it came to pass in the days of Amraphel king of Shinar, Arioch king of Ellasar, Chedorlaomer king of Elam, and Tidal king of Goiim,*
- **Exodus 1:8** — וַ/יָּקָם("and to rise") מֶלֶךְ("king") חָדָשׁ("new") עַל("on") מִצְרָיִם("Mitsrajim") אֲשֶׁר("which") לֹא("not") יָדַע("know") אֶת("[object]") יוֹסֵף("Joseph")  
  *Now there arose a new king over Egypt, who knew not Joseph.*
- **Numbers 20:14** — וַ/יִּשְׁלַח("and to send away") מֹשֶׁה("Moses") מַלְאָכִים("a messenger") מִ/קָּדֵשׁ("from Kadesh") אֶל("to") מֶלֶךְ("king") אֱדוֹם("Edom") כֹּה("thus") אָמַר("say") אָחִי/ךָ("brother your/you") יִשְׂרָאֵל("Israel") אַתָּה("you") יָדַעְתָּ("know") אֵת("[object]") כָּל("all") הַ/תְּלָאָה("the distress") אֲשֶׁר("which") מְצָאָתְ/נוּ("to come forth  our/us")  
  *And Moses sent messengers from Kadesh unto the king of Edom: ‘Thus saith thy brother Israel: Thou knowest all the travail that hath befallen us;*
- **Deuteronomy 1:4** — אַחֲרֵי("the hind part") הַכֹּת/וֹ("to strike his/him") אֵת("[object]") סִיחֹן("Sichon") מֶלֶךְ("king") הָ/אֱמֹרִי("the an Emorite") אֲשֶׁר("which") יוֹשֵׁב("to sit down") בְּ/חֶשְׁבּוֹן("in Cheshbon") וְ/אֵת("and [object]") עוֹג("Og") מֶלֶךְ("king") הַ/בָּשָׁן("the Bashan") אֲשֶׁר("which") יוֹשֵׁב("to sit down") בְּ/עַשְׁתָּרֹת("in Ashtaroth") בְּ/אֶדְרֶעִי("in Edrei")  
  *after he had smitten Sihon the king of the Amorites, who dwelt in Heshbon, and Og the king of Bashan, who dwelt in Ashtaroth, at Edrei;*

### תַּחַת (tachat, under; in place of (the talion's word)) — dictionary no. 8478

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 31 | 52 | 12 | 15 | 27 | 137 | 505 |

- **Genesis 1:7** — וַ/יַּעַשׂ("and do/make") אֱלֹהִים("God") אֶת("[object]") הָ/רָקִיעַ("the an expanse") וַ/יַּבְדֵּל("and to divide") בֵּין("between") הַ/מַּיִם("the water") אֲשֶׁר("which") מִ/תַּחַת("from under; in place of") לָ/רָקִיעַ("to an expanse") וּ/בֵין("and between") הַ/מַּיִם("the water") אֲשֶׁר("which") מֵ/עַל("from on") לָ/רָקִיעַ("to an expanse") וַ/יְהִי("and be") כֵן("so")  
  *And God made the firmament, and divided the waters which were under the firmament from the waters which were above the firmament; and it was so.*
- **Exodus 6:6** — לָ/כֵן("to so") אֱמֹר("say") לִ/בְנֵי("to son") יִשְׂרָאֵל("Israel") אֲנִי("I") יְהוָה("the LORD") וְ/הוֹצֵאתִי("and go out") אֶתְ/כֶם("[object] your/you(pl)") מִ/תַּחַת("from under; in place of") סִבְלֹת("porterage") מִצְרַיִם("Mitsrajim") וְ/הִצַּלְתִּי("and to snatch away") אֶתְ/כֶם("[object] your/you(pl)") מֵ/עֲבֹדָתָ/ם("from work of any ki their/them") וְ/גָאַלְתִּי("and redeemer") אֶתְ/כֶם("[object] your/you(pl)") בִּ/זְרוֹעַ("in the arm") נְטוּיָה("to stretch or ") וּ/בִ/שְׁפָטִים("and in a sentence") גְּדֹלִים("great")  
  *Wherefore say unto the children of Israel: I am the LORD, and I will bring you out from under the burdens of the Egyptians, and I will deliver you from their bondage, and I will redeem you with an outstretched arm, and with great judgments;*
- **Leviticus 6:15** — וְ/הַ/כֹּהֵן("and the priest") הַ/מָּשִׁיחַ("the anointed") תַּחְתָּי/ו("under; in place of his/him") מִ/בָּנָי/ו("from son his/him") יַעֲשֶׂה("do/make") אֹתָ/הּ("[object] her") חָק("an enactment") עוֹלָם("forever") לַ/יהוָה("to the LORD") כָּלִיל("complete") תָּקְטָר("to smoke")  
  *And the anointed priest that shall be in his stead from among his sons shall offer it, it is a due for ever; it shall be wholly made to smoke unto the LORD.*
- **Numbers 3:12** — וַ/אֲנִי("and I") הִנֵּה("lo!") לָקַחְתִּי("take") אֶת("[object]") הַ/לְוִיִּם("the a Levite or de") מִ/תּוֹךְ("from a bisection") בְּנֵי("son") יִשְׂרָאֵל("Israel") תַּחַת("under; in place of") כָּל("all") בְּכוֹר("firstborn") פֶּטֶר("a fissure") רֶחֶם("the womb") מִ/בְּנֵי("from son") יִשְׂרָאֵל("Israel") וְ/הָיוּ("and be") לִ/י("? my/me") הַ/לְוִיִּם("the a Levite or de")  
  *'And I, behold, I have taken the Levites from among the children of Israel instead of every first‑born that openeth the womb among the children of Israel; and the Levites shall be Mine;*
- **Deuteronomy 2:12** — וּ/בְ/שֵׂעִיר("and in Seir") יָשְׁבוּ("to sit down") הַ/חֹרִים("the a Chorite or a") לְ/פָנִים("to face") וּ/בְנֵי("and son") עֵשָׂו("Esav") יִירָשׁוּ/ם("to occupy their/them") וַ/יַּשְׁמִידוּ/ם("and to desolate their/them") מִ/פְּנֵי/הֶם("from face their/them") וַ/יֵּשְׁבוּ("and to sit down") תַּחְתָּ/ם("under; in place of their/them") כַּ/אֲשֶׁר("as which") עָשָׂה("do/make") יִשְׂרָאֵל("Israel") לְ/אֶרֶץ("to land") יְרֻשָּׁת/וֹ("something occu his/him") אֲשֶׁר("which") נָתַן("give") יְהוָה("the LORD") לָ/הֶם("? their/them")  
  *And in Seir dwelt the Horites aforetime, but the children of Esau succeeded them; and they destroyed them from before them, and dwelt in their stead; as Israel did unto the land of his possession, which the LORD gave unto them. -*

### עִבְרִי (ivri, a Hebrew (the people; the Hebrew slave)) — dictionary no. 5680

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 6 | 14 | 0 | 0 | 2 | 22 | 34 |

- **Genesis 14:13** — וַ/יָּבֹא("and come") הַ/פָּלִיט("the a refugee") וַ/יַּגֵּד("and to front") לְ/אַבְרָם("to Abram") הָ/עִבְרִי("the a Hebrew") וְ/הוּא("and he/it") שֹׁכֵן("to reside or p") בְּ/אֵלֹנֵי("in an oak or othe") מַמְרֵא("Mamre") הָ/אֱמֹרִי("the an Emorite") אֲחִי("brother") אֶשְׁכֹּל("Eshcol") וַ/אֲחִי("and brother") עָנֵר("Aner") וְ/הֵם("and they") בַּעֲלֵי("husband") בְרִית("a compact") אַבְרָם("Abram")  
  *And there came one that had escaped, and told Abram the Hebrew - now he dwelt by the terebinths of Mamre the Amorite, brother of Eshcol, and brother of Aner; and these were confederate with Abram.*
- **Exodus 1:15** — וַ/יֹּאמֶר("and say") מֶלֶךְ("king") מִצְרַיִם("Mitsrajim") לַ/מְיַלְּדֹת("to to bear young") הָ/עִבְרִיֹּת("the a Hebrew") אֲשֶׁר("which") שֵׁם("name") הָ/אַחַת("the one") שִׁפְרָה("Shiphrah") וְ/שֵׁם("and name") הַ/שֵּׁנִית("the double") פּוּעָה("Puah")  
  *And the king of Egypt spoke to the Hebrew midwives, of whom the name of the one was Shiphrah, and the name of the other Puah;*
- **Deuteronomy 15:12** — כִּי("for/when") יִמָּכֵר("to sell") לְ/ךָ("? your/you") אָחִי/ךָ("brother your/you") הָ/עִבְרִי("the a Hebrew") אוֹ("desire") הָ/עִבְרִיָּה("the a Hebrew") וַ/עֲבָדְ/ךָ("and to work your/you") שֵׁשׁ("six") שָׁנִים("year") וּ/בַ/שָּׁנָה("and in year") הַ/שְּׁבִיעִת("the seventh") תְּשַׁלְּחֶ/נּוּ("to send away his/him") חָפְשִׁי("exempt") מֵ/עִמָּ/ךְ("from adverb or prep your/you")  
  *If thy brother, a Hebrew man, or a Hebrew woman, be sold unto thee, he shall serve thee six years; and in the seventh year thou shalt let him go free from thee.*

### עֶבֶד (eved, a slave, a servant) — dictionary no. 5650

| Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah | whole Bible |
|---|---|---|---|---|---|---|
| 88 | 43 | 9 | 11 | 29 | 180 | 800 |

- **Genesis 9:25** — וַ/יֹּאמֶר("and say") אָרוּר("to execrate") כְּנָעַן("Kenaan") עֶבֶד("slave") עֲבָדִים("slave") יִהְיֶה("be") לְ/אֶחָי/ו("to brother his/him")  
  *And he said: Cursed be Canaan; a servant of servants shall he be unto his brethren.*
- **Exodus 4:10** — וַ/יֹּאמֶר("and say") מֹשֶׁה("Moses") אֶל("to") יְהוָה("the LORD") בִּי("oh that!") אֲדֹנָ/י("the Lord my/me") לֹא("not") אִישׁ("man") דְּבָרִים("word") אָנֹכִי("I") גַּם("also") מִ/תְּמוֹל("from ago") גַּם("also") מִ/שִּׁלְשֹׁם("from trebly") גַּם("also") מֵ/אָז("from at that time o") דַּבֶּרְ/ךָ("speak your/you") אֶל("to") עַבְדֶּ/ךָ("slave your/you") כִּי("for/when") כְבַד("heavy") פֶּה("the mouth") וּ/כְבַד("and heavy") לָשׁוֹן("the tongue") אָנֹכִי("I")  
  *And Moses said unto the LORD: ‘Oh Lord, I am not a man of words, neither heretofore, nor since Thou hast spoken unto Thy servant; for I am slow of speech, and of a slow tongue.'*
- **Leviticus 25:6** — וְ/הָיְתָה("and be") שַׁבַּת("sabbath") הָ/אָרֶץ("the land") לָ/כֶם("? your/you(pl)") לְ/אָכְלָה("to food") לְ/ךָ("? your/you") וּ/לְ/עַבְדְּ/ךָ("and to slave your/you") וְ/לַ/אֲמָתֶ/ךָ("and to maidservant your/you") וְ/לִ/שְׂכִירְ/ךָ("and to hired worker your/you") וּ/לְ/תוֹשָׁבְ/ךָ("and to resident alien your/you") הַ/גָּרִים("the to turn aside ") עִמָּ/ךְ("adverb or prep your/you")  
  *And the sabbath‑produce of the land shall be for food for you: for thee, and for thy servant and for thy maid, and for thy hired servant and for the settler by thy side that sojourn with thee;*
- **Numbers 11:11** — וַ/יֹּאמֶר("and say") מֹשֶׁה("Moses") אֶל("to") יְהוָה("the LORD") לָ/מָה("to interrogative ") הֲרֵעֹתָ("to spoil") לְ/עַבְדֶּ/ךָ("to slave your/you") וְ/לָ/מָּה("and to interrogative ") לֹא("not") מָצָתִי("to come forth ") חֵן("graciousness") בְּ/עֵינֶי/ךָ("in eye your/you") לָ/שׂוּם("to to put") אֶת("[object]") מַשָּׂא("a burden") כָּל("all") הָ/עָם("the a people") הַ/זֶּה("the this") עָלָ/י("on my/me")  
  *And Moses said unto the LORD: ‘Wherefore hast Thou dealt ill with Thy servant? and wherefore have I not found favour in Thy sight, that Thou layest the burden of all this people upon me?*
- **Deuteronomy 3:24** — אֲדֹנָ/י("the Lord my/me") יְהוִה("{YHWH}") אַתָּה("you") הַחִלּוֹתָ("to bore") לְ/הַרְאוֹת("to see") אֶת("[object]") עַבְדְּ/ךָ("slave your/you") אֶת("[object]") גָּדְלְ/ךָ("magnitude your/you") וְ/אֶת("and [object]") יָדְ/ךָ("hand your/you") הַ/חֲזָקָה("the strong") אֲשֶׁר("which") מִי("who?") אֵל("strength") בַּ/שָּׁמַיִם("in the sky") וּ/בָ/אָרֶץ("and in land") אֲשֶׁר("which") יַעֲשֶׂה("do/make") כְ/מַעֲשֶׂי/ךָ("as an action your/you") וְ/כִ/גְבוּרֹתֶ/ךָ("and as force your/you")  
  *'O Lord GOD, Thou hast begun to show Thy servant Thy greatness, and Thy strong hand; for what god is there in heaven or on earth, that can do according to Thy works, and according to Thy mighty acts?*

## 5. The engine's names and the text's words behind them

Every verdict the engine can write (an *effect*) and every happening it can receive (an *event kind*) is a name of ours; beside each is the Hebrew clause of the text it was taken from, with its English, as the registers record it.

### 5a. The effects

| effect | ledger op | the text's words (English) |
|---|---|---|
| impure_until_evening | status | וְטָמֵא עַד־הָעֶרֶב (and he shall be impure until the evening — Lev 11:24, the clause's own ink) |
| dispatched_to_wilderness | transfer | וְנָשָׂא הַשָּׂעִיר עָלָיו אֶת־כָּל־עֲוֺנֹתָם אֶל־אֶרֶץ… (and the goat shall bear upon it all their iniquities to a cut‑off land — Lev 16:22; Onkelos renders it a land NOT INHABITED) |
| suspends | status | תּוֹלֶה עַד שֶׁיִּוָּדַע לוֹ (suspends until it becomes known to him — Sifra, Acharei Mot, Chapter 5 1; the word of Mishnah Shevuot 1:2) |
| bears_sin | status | וְנָשָׂא חֶטְאוֹ (and he shall bear his sin — Lev 24:15) |
| isolated_outside_camp | status | בָּדָד יֵשֵׁב מִחוּץ לַמַּחֲנֶה מוֹשָׁבוֹ (alone shall he dwell; outside the camp is his dwelling — Lev 13:46) |
| burned_in_fire | destroy | בָּאֵשׁ תִּשָּׂרֵף (in fire shall it be burned — Lev 13:52) |
| demolished | destroy | וְנָתַץ אֶת הַבַּיִת (and he shall demolish the house — Lev 14:45) |
| pays | debit | יְשַׁלֵּם (he shall pay) |
| restores | transfer | יָשִׁיב (he shall restore) |
| adds_fifth | debit | וַחֲמִשִׁתָיו יֹסֵף עָלָיו (and its fifths he shall add upon it) |
| pays_double | debit | שְׁנַיִם יְשַׁלֵּם (two he shall pay) |
| pays_four_five | debit | חֲמִשָּׁה בָקָר… וְאַרְבַּע צֹאן (five oxen… and four sheep) |
| fined_by_assessment | debit | עָנוֹשׁ יֵעָנֵשׁ… וְנָתַן בִּפְלִלִים (fined he shall be fined… and give by the judges) |
| gives_fixed_sum | debit | כֶּסֶף שְׁלֹשִׁים שְׁקָלִים יִתֵּן (thirty shekels of silver he shall give) |
| ransom_imposed | debit | אִם כֹּפֶר יוּשַׁת עָלָיו (if a ransom is placed upon him) |
| goes_free | status | יֵצֵא לַחָפְשִׁי (he shall go out to freedom) |
| released | status | לַחָפְשִׁי יְשַׁלְּחֶנּוּ (to freedom he shall send him) |
| sold_for_theft | status | וְנִמְכַּר בִּגְנֵבָתוֹ (and he is sold for his theft) |
| term_clock | timer | שֵׁשׁ שָׁנִים יַעֲבֹד וּבַשְּׁבִעִת יֵצֵא (six years he shall serve and in the seventh he goes out) |
| oath_imposed | status | שְׁבֻעַת יְהוָה תִּהְיֶה בֵּין שְׁנֵיהֶם… וְלֹא יְשַׁלֵּם (the oath of the LORD shall be between the two of them… and he shall not pay) |
| exempt | status | נָקִי (clear) |
| put_to_death | body | מוֹת יוּמָת (die he shall die) |
| stoned | body | סָקוֹל יִסָּקֵל (stoned he shall be stoned) |
| avenged | body | נָקֹם יִנָּקֵם (avenged he shall be avenged) |
| destroyed | body | יָחֳרָם (he shall be destroyed) |
| lashes | body | אַרְבָּעִים יַכֶּנּוּ (forty he shall strike him — Deut 25:3, the count's own ink) |
| flees_to_refuge | status | וְשַׂמְתִּי לְךָ מָקוֹם אֲשֶׁר יָנוּס שָׁמָּה (I will appoint you a place where he shall flee) |
| substitution | debit | תַּחַת (in place of) |
| redeem_or_break | transfer | תִּפְדֶה בְשֶׂה וְאִם לֹא תִפְדֶּה וַעֲרַפְתּוֹ (redeem with a lamb; and if you do not redeem, break its neck) |
| atoned_forgiven | heaven | וְכִפֶּר עָלָיו הַכֹּהֵן… וְנִסְלַח לוֹ (and the priest shall make atonement for him… and he shall be forgiven) |
| accepted | heaven | וְנִרְצָה לוֹ לְכַפֵּר עָלָיו (and it shall be accepted for him to atone for him) |
| disqualified | block | — (the exam shelf's word; the ink states each ground in place) |
| forewarned | status | וְאִם שׁוֹר נַגָּח הוּא מִתְּמֹל שִׁלְשֹׁם וְהוּעַד… (and if it was a goring ox from yesterday and before, and warning was given to its owner) |
| jubilee_release | timer | וּקְרָאתֶם דְּרוֹר בָּאָרֶץ (and you shall proclaim liberty in the land) |
| karet_cut_off | heaven | וְנִכְרְתָה הַנֶּפֶשׁ הַהִוא מִיִּשְׂרָאֵל (and that soul shall be cut off from Israel) |
| purge_deadline | timer | אַךְ בַּיּוֹם הָרִאשׁוֹן תַּשְׁבִּיתוּ שְּׂאֹר מִבָּתֵּיכֶם (yet on the FIRST day you shall remove leaven from your houses) |
| burn_remainder | transfer | וְהַנֹּתָר מִמֶּנּוּ עַד בֹּקֶר בָּאֵשׁ תִּשְׂרֹפוּ (and that which remains of it until morning you shall burn with fire) |
| barred_from_it | block | כָּל בֶּן נֵכָר לֹא יֹאכַל בּוֹ (no stranger shall eat of it) |
| registered_to_lamb | status | אִישׁ לְפִי אָכְלוֹ תָּכֹסּוּ עַל הַשֶּׂה (each man according to his eating shall you make your count for the lamb) |
| eating_window | timer | וְאָכְלוּ אֶת הַבָּשָׂר בַּלַּיְלָה הַזֶּה (and they shall eat the flesh on THIS night) |
| consecrated_firstborn | status | קַדֶּשׁ לִי כָל בְּכוֹר פֶּטֶר כָּל רֶחֶם (sanctify to Me every firstborn, opener of every womb) |
| land_release | timer | וְהַשְּׁבִיעִת תִּשְׁמְטֶנָּה וּנְטַשְׁתָּהּ (but the seventh you shall release it and let it lie) |
| rest_required | timer | וּבַיּוֹם הַשְּׁבִיעִי תִּשְׁבֹּת (and on the seventh day you shall rest) |
| appearance_owed | heaven | שָׁלֹשׁ רְגָלִים תָּחֹג לִי בַּשָּׁנָה (three times you shall keep festival to Me in the year) |
| sanctify_day | heaven | זָכוֹר אֶת יוֹם הַשַּׁבָּת לְקַדְּשׁוֹ (remember the Sabbath day TO SANCTIFY IT) |
| labor_barred | block | לֹא תַעֲשֶׂה כָל מְלָאכָה (you shall not do ANY LABOR) |
| launder_blood_spot | status | תְּכַבֵּס (you shall wash) |
| break_earthen_vessel | status | יִשָּׁבֵר (it shall be broken) |
| scour_and_rinse | status | וּמֹרַק וְשֻׁטַּף (it shall be scoured and rinsed) |
| perpetual_fire_duty | timer | אֵשׁ תָּמִיד תּוּקַד … לֹא תִכְבֶּה (a continual fire shall burn — it shall not go out) |
| due_to_priest | transfer | לַכֹּהֵן … לוֹ תִהְיֶה (to the priest — his shall it be) |
| not_accepted | block | לֹא יֵרָצֶה … פִּגּוּל יִהְיֶה (it shall not be accepted — rejected shall it be) |
| sanctified_by_contact | status | כֹּל אֲשֶׁר יִגַּע … יִקְדָּשׁ (whatever touches them shall become holy) |
| invested_office | status | יְמַלֵּא אֶת יֶדְכֶם (he shall fill your hands) |
| confined_seven_days | timer | וּמִפֶּתַח אֹהֶל מוֹעֵד לֹא תֵצְאוּ שִׁבְעַת יָמִים (from the door of the tent you shall not go out seven days) |
| counts_omer | timer | וּסְפַרְתֶּם לָכֶם (and you shall count for yourselves) |
| dwells_in_booths | timer | בַּסֻּכֹּת תֵּשְׁבוּ שִׁבְעַת יָמִים (in booths you shall dwell seven days) |
| takes_four_species | status | וּלְקַחְתֶּם לָכֶם בַּיּוֹם הָרִאשׁוֹן (and you shall take for yourselves on the first day) |
| returns_to_holding | transfer | וְשַׁבְתֶּם אִישׁ אֶל־אֲחֻזָּתוֹ (and you shall return each to his holding — Lev 25:10) |
| sold_in_perpetuity | status | לַצְּמִיתֻת לַקֹּנֶה אֹתוֹ לְדֹרֹתָיו לֹא יֵצֵא בַּיֹּבֵל (in perpetuity to its buyer for his generations, it shall not go out in the Jubilee — Lev 25:30) |
| redemption_right | status | גְּאֻלָּה תִּתְּנוּ לָאָרֶץ (redemption you shall give to the land — Lev 25:24) |
| interest_barred | block | אַל־תִּקַּח מֵאִתּוֹ נֶשֶׁךְ וְתַרְבִּית (take from him no bite and no increase — Lev 25:36) |
| covenant_upheld | status | וַהֲקִימֹתִי אֶת־בְּרִיתִי אִתְּכֶם (and I will establish My covenant with you — Lev 26:9) |
| chastised_sevenfold | status | וְיָסַפְתִּי לְיַסְּרָה אֶתְכֶם שֶׁבַע עַל־חַטֹּאתֵיכֶם (and I will add to chastise you seven for your sins — Lev 26:18) |
| land_desolate | status | וַהֲשִׁמֹּתִי אֲנִי אֶת־הָאָרֶץ (and I will desolate the land — Lev 26:32) |
| scattered_among_nations | transfer | וְאֶתְכֶם אֱזָרֶה בַגּוֹיִם (and you I will scatter among the nations — Lev 26:33) |
| sabbath_debt | debit | אֵת אֲשֶׁר לֹא־שָׁבְתָה בְּשַׁבְּתֹתֵיכֶם בְּשִׁבְתְּכֶם… (that which it did not rest in your sabbaths when you dwelt on it — Lev 26:35) |
| land_repays_sabbaths | timer | אָז תִּרְצֶה הָאָרֶץ אֶת־שַׁבְּתֹתֶיהָ כֹּל יְמֵי הָשַּׁמָּה (then the land shall be paid its sabbaths all the days of desolation — Lev 26:34) |
| confessed | status | וְהִתְוַדּוּ אֶת־עֲוֺנָם וְאֶת־עֲוֺן אֲבֹתָם (and they shall confess their iniquity and the iniquity of their fathers — Lev 26:40) |
| iniquity_paid | debit | וְאָז יִרְצוּ אֶת־עֲוֺנָם (and then they shall pay their iniquity — Lev 26:41; again 26:43) |
| covenant_remembered | status | וְזָכַרְתִּי אֶת־בְּרִיתִי יַעֲקוֹב (and I will remember My covenant with Jacob — Lev 26:42) |
| azkarah_to_fire | heaven | וְהִקְטִיר הַכֹּהֵן אֶת־אַזְכָּרָתָהּ הַמִּזְבֵּחָה (and the priest shall burn its memorial on the altar — Lev 2:2, 2:9, 2:16) |
| most_holy | status | קֹדֶשׁ קָדָשִׁים מֵאִשֵּׁי יְהוָה (most holy of the fire‑offerings of the LORD — Lev 2:3, 2:10) |
| salted | body | בַּמֶּלַח תִּמְלָח… עַל כָּל־קָרְבָּנְךָ תַּקְרִיב מֶלַח (with salt you shall salt… on all your offerings you shall offer salt — Lev 2:13) |
| presented | body | וְהִגִּישָׁהּ אֶל־הַמִּזְבֵּחַ (and he shall present it to the altar — Lev 2:8) |
| pinched | body | וּמָלַק אֶת־רֹאשׁוֹ (and he shall pinch off its head — Lev 1:15; Lev 5:8) |
| crop_cast_to_ash_place | destroy | וְהֵסִיר אֶת־מֻרְאָתוֹ בְּנֹצָתָהּ וְהִשְׁלִיךְ אֹתָהּ… (and he shall remove its crop with its feathers and cast it beside the altar eastward, to the place of the ashes — Lev 1:16) |
| supports_kinsman | debit | וְהֶחֱזַקְתָּ בּוֹ (and you shall strengthen him — Lev 25:35) |
| consecrated | status | כֹּל אֲשֶׁר יִתֵּן מִמֶּנּוּ לַיהוָה יִהְיֶה־קֹּדֶשׁ (all that he gives of it to the LORD shall be holy — Lev 27:9) |
| burned_outside_camp | destroy | וְהוֹצִיא אֶת־כָּל־הַפָּר אֶל־מִחוּץ לַמַּחֲנֶה… וְשָׂרַף… (and he shall carry the whole bull outside the camp… and burn it — Lev 4:12) |
| defiles_garments | status | וְהַשֹּׂרֵף אֹתָם יְכַבֵּס בְּגָדָיו (and he that burns them shall wash his clothes — Lev 16:28) |
| eaten_to_atone | heaven | וְאֹתָהּ נָתַן לָכֶם לָשֵׂאת אֶת־עֲוֺן הָעֵדָה לְכַפֵּר… (and He gave it to you to bear the iniquity of the congregation, to atone for them — Lev 10:17) |
| death_by_heaven | heaven | יַיִן וְשֵׁכָר אַל־תֵּשְׁתְּ… וְלֹא תָמֻתוּ (wine and strong drink do not drink… and you shall not die — Lev 10:9) |
| service_profaned | block | וּלְהַבְדִּיל בֵּין הַקֹּדֶשׁ וּבֵין הַחֹל (and to distinguish between the holy and the profane — Lev 10:10) |
| teaching_barred | block | וּלְהוֹרֹת אֶת־בְּנֵי יִשְׂרָאֵל (and to teach the children of Israel — Lev 10:11) |
| niddah_seven | timer | שִׁבְעַת יָמִים תִּהְיֶה בְנִדָּתָהּ (seven days she shall be in her separation — Lev 15:19) |
| blood_of_purity | timer | תֵּשֵׁב בִּדְמֵי טָהֳרָה (she shall sit in the blood of purity — Lev 12:4) |
| counts_seven_clean | timer | וְסָפַר לוֹ שִׁבְעַת יָמִים לְטָהֳרָתוֹ (and he shall count for himself seven days for his cleansing — Lev 15:13) |
| bed_and_seat_defile | status | כָּל־הַמִּשְׁכָּב אֲשֶׁר יִשְׁכַּב עָלָיו הַזָּב יִטְמָא (every bed the zav lies on shall be impure — Lev 15:4) |
| washes_and_bathes | status | יְכַבֵּס בְּגָדָיו וְרָחַץ בַּמַּיִם וְטָמֵא עַד־הָעָרֶב (he shall wash his garments and bathe in water and be impure until evening — Lev 15:5) |
| immersed | status | וְרָחַץ בְּשָׂרוֹ בְּמַיִם חַיִּים וְטָהֵר (and he shall bathe his flesh in living water and be clean — Lev 15:13) |
| pair_owed | debit | אֶחָד לְעֹלָה וְאֶחָד לְחַטָּאת (one for a burnt offering and one for a sin offering — Lev 12:8) |
| barred_from_holies | block | בְּכָל־קֹדֶשׁ לֹא־תִגָּע וְאֶל־הַמִּקְדָּשׁ לֹא תָבֹא (no holy thing shall she touch and to the sanctuary she shall not come — Lev 12:4) |
| birds_die | destroy | יָמוּתוּ כֻלָּם (they shall all die — Mishnah Kinnim 1:2, on the constraint of Lev 12:8's one‑and‑one) |
| burned_by_court | body | בָּאֵשׁ יִשְׂרְפוּ אֹתוֹ וְאֶתְהֶן (in fire they shall burn him and them — Lev 20:14; Onkelos renders the object plural, both women) |
| beast_killed | destroy | וְאֶת הַבְּהֵמָה תַּהֲרֹגוּ (and the beast you shall kill — Lev 20:15) |
| childless | heaven | עֲרִירִים יָמֻתוּ (childless they shall die — Lev 20:20) |
| face_set_against | heaven | וְנָתַתִּי פָנַי בַּנֶּפֶשׁ הָאֹכֶלֶת אֶת הַדָּם (and I will set My face against the soul that eats the blood — Lev 17:10) |
| cover_owed | debit | וְשָׁפַךְ אֶת דָּמוֹ וְכִסָּהוּ בֶּעָפָר (and he shall pour out its blood and cover it with dust — Lev 17:13) |
| land_vomits | transfer | וַתָּקִא הָאָרֶץ אֶת יֹשְׁבֶיהָ (and the land vomited out its inhabitants — Lev 18:25) |
| blood_reckoned | status | דָּם יֵחָשֵׁב לָאִישׁ הַהוּא דָּם שָׁפָךְ (blood shall be reckoned to that man, blood he has shed — Lev 17:4; Onkelos keeps the shedding verb) |
| left_for_the_poor | transfer | לֶעָנִי וְלַגֵּר תַּעֲזֹב אֹתָם (for the poor and for the convert you shall LEAVE them — Lev 19:10; again at 23:22) |
| wage_due_by_morning | timer | לֹא תָלִין פְּעֻלַּת שָׂכִיר אִתְּךָ עַד בֹּקֶר (the wage of a hired man shall not stay overnight with you until morning — Lev 19:13; Deut 24:15 the day‑worker's sunset) |
| name_profaned | heaven | וְחִלַּלְתָּ אֶת שֵׁם אֱלֹהֶיךָ (and you shall have profaned the Name of your God — Lev 19:12; the same verb at 18:21, 20:3, 21:6, 22:2, 22:32) |
| judgment_perverted | heaven | לֹא תַעֲשׂוּ עָוֶל בַּמִּשְׁפָּט (you shall do no wrong in judgment — Lev 19:15; the identical clause at 19:35 over the measures) |
| rebuke_owed | debit | הוֹכֵחַ תּוֹכִיחַ אֶת עֲמִיתֶךָ וְלֹא תִשָּׂא עָלָיו חֵטְא (rebuke, you shall rebuke your fellow, and bear no sin upon him — Lev 19:17) |
| love_owed | debit | וְאָהַבְתָּ לְרֵעֲךָ כָּמוֹךָ (and you shall love your neighbor as yourself — Lev 19:18) |
| given_to_the_heart | heaven | דָּבָר הַמָּסוּר לַלֵּב (a matter given to the heart — Sifra Kedoshim Section 2 14 and Chapter 7 14, on וְיָרֵאתָ מֵּאֱלֹהֶיךָ, 'and you shall fear your God' — Lev 19:14, 19:32) |
| rescue_owed | debit | לֹא תַעֲמֹד עַל דַּם רֵעֶךָ (you shall not stand on your fellow's blood — Lev 19:16) |
| smoked_to_the_lord | heaven | וְהִקְטִירוּ אֹתוֹ בְּנֵי אַהֲרֹן הַמִּזְבֵּחָה (and the sons of Aaron shall turn it to smoke on the altar — Lev 3:5) |
| sprinkled_seven | body | וְהִזָּה עַל הַמִּטַּהֵר מִן־הַצָּרַעַת שֶׁבַע פְּעָמִים (and he shall sprinkle on the one being cleansed from the leprosy seven times — Lev 14:7) |
| sent_over_the_field | transfer | וְשִׁלַּח אֶת־הַצִּפֹּר הַחַיָּה עַל־פְּנֵי הַשָּׂדֶה (and he shall send the living bird over the face of the field — Lev 14:7) |
| shaved_whole | body | וְגִלַּח אֶת־כָּל־שְׂעָרוֹ (and he shall shave all his hair — Lev 14:8) |
| outside_his_tent | timer | וְיָשַׁב מִחוּץ לְאָהֳלוֹ שִׁבְעַת יָמִים (and he shall dwell outside his tent seven days — Lev 14:8) |
| declared_pure | status | וְטִהֲרוֹ (and he shall purify him — Lev 14:7) |
| oil_on_the_blood | body | עַל תְּנוּךְ אֹזֶן הַמִּטַּהֵר הַיְמָנִית וְעַל־בֹּהֶן… (on the ridge of the right ear of the one being cleansed and on the thumb of his right hand and on the big toe of his right foot, on the blood of the guilt offering — Lev 14:17) |
| waved | status | וְהֵנִיף אֹתָם תְּנוּפָה לִפְנֵי יְהוָה (and he shall wave them as a waving before the LORD — Lev 14:12) |
| mixture_barred | block | בְּהֶמְתְּךָ לֹא תַרְבִּיעַ כִּלְאַיִם שָׂדְךָ לֹא תִזְרַע… (your beast you shall not breed as a mixture, your field you shall not sow as a mixture, and a garment of mixture, shaatnez, shall not come upon you — Lev 19:19) |
| orlah_years | timer | עֵץ מַאֲכָל וַעֲרַלְתֶּם עָרְלָתוֹ אֶת פִּרְיוֹ שָׁלֹשׁ… (and you shall treat its fruit as uncircumcised — three years it shall be to you uncircumcised, it shall not be eaten — Lev 19:23) |
| fourth_year_holy | status | וּבַשָּׁנָה הָרְבִיעִת יִהְיֶה כָּל פִּרְיוֹ קֹדֶשׁ… (and in the fourth year all its fruit shall be holy, praises to the LORD — Lev 19:24) |
| rise_owed | debit | מִפְּנֵי שֵׂיבָה תָּקוּם (before the hoary head you shall rise — Lev 19:32) |
| honor_owed | debit | וְהָדַרְתָּ פְּנֵי זָקֵן וְיָרֵאתָ (and you shall honor the face of the elder, and you shall fear your God — Lev 19:32) |
| defiled_for_kin | status | לָהּ יִטַּמָּֽא (for her he shall defile himself — Lev 21:3) |
| profaned_seed | status | וְלֹֽא יְחַלֵּל זַרְעוֹ בְּעַמָּיו (and he shall not profane his seed among his people — Lev 21:15) |
| blemish_barred | block | אִישׁ מִֽזַּרְעֲךָ לְדֹרֹתָם אֲשֶׁר יִהְיֶה בוֹ מוּם לֹא… (a man of your seed to their generations in whom is a blemish shall not approach to offer the bread of his God — Lev 21:17) |
| stranger_barred | block | וְכָל זָר לֹא יֹאכַל קֹדֶשׁ (and every stranger shall not eat holy — Lev 22:10) |
| terumah_fed | status | וְכֹהֵן כִּֽי יִקְנֶה נֶפֶשׁ קִנְיַן כַּסְפּוֹ הוּא יֹאכַל… (and a priest, when he acquires a soul, the purchase of his money — he may eat of it, and one born in his house, they may eat of his bread — Lev 22:11) |
| eighth_day_fit | timer | וְהָיָה שִׁבְעַת יָמִים תַּחַת אִמּוֹ וּמִיּוֹם… (and it shall be seven days under its mother, and from the eighth day onward it shall be accepted as an offering, a fire offering to the LORD — Lev 22:27) |
| same_day_slaughter_barred | block | וְשׁוֹר אוֹ שֶׂה אֹתוֹ וְאֶת בְּנוֹ לֹא תִשְׁחֲטוּ בְּיוֹם… (and an ox or a sheep — it and its young you shall not slaughter on one day — Lev 22:28) |
| lamp_arranged | timer | מִחוּץ לְפָרֹכֶת הָעֵדֻת בְּאֹהֶל מוֹעֵד יַעֲרֹךְ אֹתוֹ… (outside the veil of the testimony in the tent of meeting Aaron shall arrange it from evening to morning before the LORD continually — Lev 24:3) |
| bread_set_weekly | timer | בְּיוֹם הַשַּׁבָּת בְּיוֹם הַשַּׁבָּת יַֽעַרְכֶנּוּ לִפְנֵי… (on the Sabbath day, on the Sabbath day he shall arrange it before the LORD continually, from the children of Israel, an eternal covenant — Lev 24:8) |
| fire_from_before_the_lord | status | וַתֵּצֵא אֵשׁ מִלִּפְנֵי יְהוָה וַתֹּאכַל עַל הַמִּזְבֵּחַ… (and fire went out from before the LORD and consumed on the altar the burnt offering and the fats — Lev 9:24) |
| glory_appeared | heaven | וַיֵּרָא כְבוֹד יְהוָה אֶל כָּל (and the glory of the LORD appeared to all the people — Lev 9:23) |
| blessed_the_people | heaven | וַיִּשָּׂא אַהֲרֹן אֶת ידו אֶל הָעָם וַֽיְבָרְכֵם (and Aaron lifted his hands to the people and blessed them — Lev 9:22) |
| high_places_banned | block | וְאֶל פֶּתַח אֹהֶל מוֹעֵד לֹא הֱבִיאוֹ (and to the door of the tent of meeting he did not bring it — Lev 17:4) |
| pledge_returned_by_sunset | timer | אִם חָבֹל תַּחְבֹּל שַׂלְמַת רֵעֶךָ עַד בֹּא הַשֶּׁמֶשׁ… (if you take your fellow's garment in pledge, until the sun sets you shall return it to him — Exod 22:25) |
| cry_heard | heaven | כִּי אִם צָעֹק יִצְעַק אֵלַי שָׁמֹעַ אֶשְׁמַע צַעֲקָתֽוֹ (if he cries to Me I will surely hear his cry — Exod 22:22) |
| gift_order_barred | block | מְלֵאָתְךָ וְדִמְעֲךָ לֹא תְאַחֵר (your fullness and your outflow you shall not delay — Exod 22:28) |
| torn_flesh_to_dogs | transfer | וּבָשָׂר בַּשָּׂדֶה טְרֵפָה לֹא תֹאכֵלוּ לַכֶּלֶב… (and flesh torn in the field you shall not eat; to the dog you shall throw it — Exod 22:30) |
| majority_decides | status | לֹֽא תִהְיֶה אַחֲרֵֽי רַבִּים לְרָעֹת (you shall not follow the many for evil — Exod 23:2) |
| unloading_owed | debit | עָזֹב תַּעֲזֹב עִמּֽוֹ (you shall surely unload with him — Exod 23:5) |
| bribe_barred | block | וְשֹׁחַד לֹא תִקָּח (and a bribe you shall not take — Exod 23:8) |
| false_report_barred | block | לֹא תִשָּׂא שֵׁמַע שָׁוְא (you shall not raise a false report — Exod 23:1) |
| covenant_barred | block | לֹֽא תִכְרֹת לָהֶם וְלֵאלֹֽהֵיהֶם בְּרִֽית (you shall not cut a covenant with them or with their gods — Exod 23:32) |
| bread_and_water_blessed | heaven | וַעֲבַדְתֶּם אֵת יְהוָה אֱלֹֽהֵיכֶם וּבֵרַךְ אֶֽת לַחְמְךָ… (and you shall serve the LORD your God and He will bless your bread and your water — Exod 23:25) |
| set_apart_before_me | transfer | וְיִקְחוּ לִי תְּרוּמָה (let them take Me an offering — Exod 25:2) |
| presence_dwells | heaven | וְעָשׂוּ לִי מִקְדָּשׁ וְשָׁכַנְתִּי בְּתוֹכָֽם (and they shall make Me a sanctuary and I will dwell among them — Exod 25:8) |
| meeting_appointed | heaven | וְנוֹעַדְתִּי לְךָ שָׁם וְדִבַּרְתִּי אִתְּךָ מֵעַל… (and I will meet with you there and speak with you from above the cover from between the two cherubim — Exod 25:22) |
| staves_fixed | block | בְּטַבְּעֹת הָאָרֹן יִהְיוּ הַבַּדִּים לֹא יָסֻרוּ… (in the rings of the ark shall the staves be; they shall not be removed from it — Exod 25:15) |
| made_one | status | וְהָיָה הַמִּשְׁכָּן אֶחָֽד (and the tabernacle shall be one — Exod 26:6) |
| veil_divides | status | וְהִבְדִּילָה הַפָּרֹכֶת לָכֶם בֵּין הַקֹּדֶשׁ וּבֵין… (and the veil shall divide for you between the Holy and the Holy of Holies — Exod 26:33) |
| bringing_halted | block | וַיַּעֲבִירוּ קוֹל בַּֽמַּחֲנֶה (and they proclaimed through the camp — Exod 36:6) |
| surplus_to_the_house | transfer | וְהַמְּלָאכָה הָיְתָה דַיָּם לְכָל הַמְּלָאכָה לַעֲשׂוֹת… (and the work was enough for all the work to do it, and there was left over — Exod 36:7) |
| accounts_rendered | status | אֵלֶּה פְקוּדֵי הַמִּשְׁכָּן מִשְׁכַּן הָעֵדֻת אֲשֶׁר… (these are the accounts of the tabernacle, the tabernacle of the testimony, which were counted at the word of Moses — Exod 38:21) |
| names_borne | status | וְנָשָׂא אַהֲרֹן אֶת שְׁמוֹתָם לִפְנֵי יְהוָה עַל שְׁתֵּי… (and Aaron shall bear their names before the LORD on his two shoulders for a remembrance — Exod 28:12) |
| judgment_borne | status | וְנָשָׂא אַהֲרֹן אֶת מִשְׁפַּט בְּנֵי יִשְׂרָאֵל עַל לִבּוֹ… (and Aaron shall bear the judgment of the children of Israel on his heart before the LORD continually — Exod 28:30) |
| entry_announced | status | וְנִשְׁמַע קוֹלוֹ בְּבֹאוֹ אֶל הַקֹּדֶשׁ לִפְנֵי יְהוָה… (and its sound shall be heard when he enters the Holy before the LORD and when he goes out, that he not die — Exod 28:35) |
| plate_propitiates | status | וְנָשָׂא אַהֲרֹן אֶת עֲוֺן הַקֳּדָשִׁים (and Aaron shall bear the iniquity of the holy things — Exod 28:38) |
| breastplate_fixed | block | וְלֹֽא יִזַּח הַחֹשֶׁן מֵעַל הָאֵפֽוֹד (that the breastplate not be detached from the ephod — Exod 28:28) |
| robe_uncut | block | מַעֲשֵׂה אֹרֵג כְּפִי תַחְרָא יִֽהְיֶה לּוֹ לֹא יִקָּרֵֽעַ (woven work, like the opening of a coat of mail it shall have, it shall not be torn — Exod 28:32) |
| nakedness_covered | status | מִכְנְסֵי בָד לְכַסּוֹת בְּשַׂר עֶרְוָה (linen breeches to cover the flesh of nakedness — Exod 28:42) |
| work_completed | status | וַתֵּכֶל כָּל עֲבֹדַת מִשְׁכַּן אֹהֶל מוֹעֵד (and all the work of the tabernacle of the tent of meeting was completed — Exod 39:32) |
| inspected_as_commanded | status | וַיַּרְא מֹשֶׁה אֶת כָּל הַמְּלָאכָה וְהִנֵּה עָשׂוּ אֹתָהּ… (and Moses saw all the work and behold they had done it as the LORD commanded — Exod 39:43) |
| hand_laid | body | וְסָמַךְ אַהֲרֹן וּבָנָיו אֶת יְדֵיהֶם עַל רֹאשׁ הַפָּֽר (and Aaron and his sons shall lay their hands on the head of the bull — Exod 29:10) |
| blood_on_extremities | body | וְנָֽתַתָּה עַל תְּנוּךְ אֹזֶן אַהֲרֹן וְעַל תְּנוּךְ אֹזֶן… (and put it on the ridge of Aaron's ear and on the ridge of his sons' right ear and on the thumb of their right hand and on the big toe of their right foot — Exod 29:20) |
| garments_inherited | status | וּבִגְדֵי הַקֹּדֶשׁ אֲשֶׁר לְאַהֲרֹן יִהְיוּ לְבָנָיו… (and the holy garments of Aaron shall be his sons' after him, to be anointed in them and to fill their hand in them — Exod 29:29) |
| altar_purged | status | וְחִטֵּאתָ עַל הַמִּזְבֵּחַ בְּכַפֶּרְךָ עָלָיו (and you shall purge the altar when you atone upon it — Exod 29:36) |
| tamid_owed | debit | כְּבָשִׂים בְּנֵֽי שָׁנָה שְׁנַיִם לַיּוֹם תָּמִֽיד (two yearling lambs each day, continually — Exod 29:38) |
| incense_continual | timer | וְהִקְטִיר עָלָיו אַהֲרֹן קְטֹרֶת סַמִּים בַּבֹּקֶר… (and Aaron shall burn on it incense of spices morning by morning, when he tends the lamps he shall burn it — Exod 30:7) |
| strange_offering_barred | block | לֹא תַעֲלוּ עָלָיו קְטֹרֶת זָרָה וְעֹלָה וּמִנְחָה וְנֵסֶךְ… (you shall not offer on it strange incense, nor a burnt offering, nor a meal offering, and a libation you shall not pour on it — Exod 30:9) |
| horns_atoned_yearly | timer | וְכִפֶּר אַהֲרֹן עַל קַרְנֹתָיו אַחַת בַּשָּׁנָה מִדַּם… (and Aaron shall atone on its horns once a year from the blood of the sin offering of atonements; once a year he shall atone on it for your generations — Exod 30:10) |
| half_shekel_owed | debit | זֶה יִתְּנוּ כָּל הָעֹבֵר עַל הַפְּקֻדִים מַחֲצִית… (this they shall give, everyone passing over to the counted: half the shekel by the shekel of the sanctuary, twenty gerah the shekel; half the shekel a terumah to the LORD — Exod 30:13) |
| no_plague_at_counting | status | וְנָתְנוּ אִישׁ כֹּפֶר נַפְשׁוֹ לַיהוָה בִּפְקֹד אֹתָם… (and they shall give each a ransom for his soul to the LORD when you count them, that there be no plague among them when you count them — Exod 30:12) |
| hands_feet_sanctified | status | וְרָחֲצוּ אַהֲרֹן וּבָנָיו מִמֶּנּוּ אֶת יְדֵיהֶם וְאֶת… (and Aaron and his sons shall wash from it their hands and their feet — Exod 30:19) |
| anointed | status | וְלָֽקַחְתָּ אֶת שֶׁמֶן הַמִּשְׁחָה וְיָצַקְתָּ עַל רֹאשׁוֹ… (and you shall take the anointing oil and pour it on his head and anoint him — Exod 29:7) |
| compounding_barred | block | עַל בְּשַׂר אָדָם לֹא יִיסָךְ וּבְמַתְכֻּנְתּוֹ לֹא… (on the flesh of a man it shall not be poured, and in its formula you shall not make like it — Exod 30:32) |
| sign_between | status | אַךְ אֶת שַׁבְּתֹתַי תִּשְׁמֹרוּ כִּי אוֹת הִוא בֵּינִי… (but My Sabbaths you shall keep, for it is a sign between Me and you for your generations, to know that I am the LORD who sanctifies you — Exod 31:13) |
| kindling_barred | block | לֹא תְבַעֲרוּ אֵשׁ בְּכֹל מֹשְׁבֹֽתֵיכֶם בְּיוֹם הַשַּׁבָּֽת (you shall not kindle fire in all your dwellings on the Sabbath day — Exod 35:3) |
| entered_the_covenant | status | וַיֹּאמֶר הִנֵּה דַֽם הַבְּרִית אֲשֶׁר כָּרַת יְהוָה… (and he said: behold the blood of the covenant which the LORD has cut with you — Exod 24:8) |
| covenant_cut | status | הִנֵּה אָנֹכִי כֹּרֵת בְּרִית (behold I cut a covenant — Exod 34:10) |
| tablets_delivered | transfer | וַיִּתֵּן אֶל מֹשֶׁה כְּכַלֹּתוֹ לְדַבֵּר אִתּוֹ בְּהַר… (and He gave to Moses when He finished speaking with him on Mount Sinai two tablets of the testimony, tablets of stone written with the finger of God — Exod 31:18) |
| appointed_by_name | status | רְאֵה קָרָאתִֽי בְשֵׁם בְּצַלְאֵל בֶּן (see, I have called by name Bezalel son of Uri — Exod 31:2) |
| spirit_filled | status | וָאֲמַלֵּא אֹתוֹ רוּחַ אֱלֹהִים בְּחָכְמָה וּבִתְבוּנָה… (and I have filled him with the spirit of God in wisdom and in understanding and in knowledge and in all workmanship — Exod 31:3) |
| given_by_the_heart | transfer | כֹּל נְדִיב לִבּוֹ יְבִיאֶהָ אֵת תְּרוּמַת יְהוָה (everyone willing of heart shall bring it, the set‑apart offering of the LORD — Exod 35:5) |
| decree_relented | heaven | וַיִּנָּחֶם יְהוָה עַל הָרָעָה אֲשֶׁר דִּבֶּר לַעֲשׂוֹת… (and the LORD relented of the evil which He had said to do to His people — Exod 32:14) |
| made_to_drink | body | וַיִּזֶר עַל פְּנֵי הַמַּיִם וַיַּשְׁקְ אֶת בְּנֵי… (and he scattered it on the water and made the children of Israel drink — Exod 32:20) |
| ground_and_scattered | destroy | וַיִּשְׂרֹף בָּאֵשׁ וַיִּטְחַן עַד אֲשֶׁר דָּק וַיִּזֶר עַל… (and he burned it in fire and ground it until it was fine and scattered it on the water — Exod 32:20) |
| slain_by_sword | body | שִׂימוּ אִישׁ חַרְבּוֹ עַל יְרֵכוֹ (put every man his sword on his thigh — Exod 32:27) |
| blotted_from_the_book | heaven | מִי אֲשֶׁר חָֽטָא לִי אֶמְחֶנּוּ מִסִּפְרִֽי (whoever has sinned against Me, him I will blot from My book — Exod 32:33) |
| plague_struck | heaven | וַיִּגֹּף יְהוָה אֶת הָעָם (and the LORD plagued the people — Exod 32:35) |
| attributes_proclaimed | heaven | וַיַּעֲבֹר יְהוָה עַל פָּנָיו וַיִּקְרָא יְהוָה יְהוָה אֵל… (and the LORD passed before him and proclaimed: the LORD, the LORD, God merciful and gracious, long of anger and abundant in kindness and truth — Exod 34:6) |
| nations_driven_out | transfer | הִנְנִי גֹרֵשׁ מִפָּנֶיךָ אֶת הָאֱמֹרִי וְהַֽכְּנַעֲנִי… (behold I drive out before you the Amorite and the Canaanite and the Hittite and the Perizzite and the Hivite and the Jebusite — Exod 34:11) |
| intermarriage_barred | block | וְלָקַחְתָּ מִבְּנֹתָיו לְבָנֶיךָ וְזָנוּ בְנֹתָיו אַחֲרֵי… (and you take of their daughters for your sons, and their daughters whore after their gods — Exod 34:16) |
| molten_image_barred | block | אֱלֹהֵי מַסֵּכָה לֹא תַעֲשֶׂה לָּֽךְ (molten gods you shall not make for yourself — Exod 34:17) |
| appearance_gift_owed | debit | וְלֹֽא יֵרָאוּ פָנַי רֵיקָֽם (and they shall not appear before Me empty — Exod 34:20) |
| pilgrim_land_guarded | heaven | וְלֹא יַחְמֹד אִישׁ אֶֽת אַרְצְךָ בַּעֲלֹֽתְךָ לֵרָאוֹת אֶת… (and no man shall covet your land when you go up to appear before the LORD your God — Exod 34:24) |
| oral_law_unwritten | block | כִּי עַל פִּי הַדְּבָרִים הָאֵלֶּה כָּרַתִּי אִתְּךָ בְּרִית (for by the mouth of these words I have cut a covenant with you — Exod 34:27) |
| face_radiant | status | וּמֹשֶׁה לֹֽא יָדַע כִּי קָרַן עוֹר פָּנָיו בְּדַבְּרוֹ… (and Moses did not know that the skin of his face shone when He spoke with him — Exod 34:29) |
| tabernacle_erected | status | וַיְהִי בַּחֹדֶשׁ הָרִאשׁוֹן בַּשָּׁנָה הַשֵּׁנִית בְּאֶחָד… (and it was in the first month of the second year, on the first of the month, the tabernacle was erected — Exod 40:17) |
| camp_moves_by_the_cloud | status | וּבְהֵעָלוֹת הֶֽעָנָן מֵעַל הַמִּשְׁכָּן יִסְעוּ בְּנֵי… (and when the cloud lifted from over the tabernacle the children of Israel journeyed in all their journeys — Exod 40:36) |
| day_counted | status | וַֽיְהִי עֶרֶב וַֽיְהִי בֹקֶר יוֹם אֶחָֽד (and there was evening and there was morning, one day — Gen 1:5) |
| seventh_day_blessed | status | וַיְבָרֶךְ אֱלֹהִים אֶת יוֹם הַשְּׁבִיעִי וַיְקַדֵּשׁ אֹתוֹ (and God blessed the seventh day and sanctified it — Gen 2:3) |
| fruitfulness_blessed | heaven | וַיְבָרֶךְ אֹתָם אֱלֹהִים וַיֹּאמֶר לָהֶם אֱלֹהִים פְּרוּ… (and God blessed them and God said to them: be fruitful and multiply and fill the earth — Gen 1:28) |
| dominion_granted | transfer | וּרְדוּ בִּדְגַת הַיָּם וּבְעוֹף הַשָּׁמַיִם וּבְכָל חַיָּה… (and have dominion over the fish of the sea and over the fowl of the sky and over every living thing that creeps on the earth — Gen 1:28) |
| fear_on_beasts | status | וּמוֹרַאֲכֶם וְחִתְּכֶם יִֽהְיֶה עַל כָּל חַיַּת הָאָרֶץ (and the fear of you and the dread of you shall be upon every beast of the earth — Gen 9:2) |
| meat_permitted | status | כָּל רֶמֶשׂ אֲשֶׁר הוּא חַי לָכֶם יִהְיֶה לְאָכְלָה… (every moving thing that lives shall be food for you; as the green herb I have given you everything — Gen 9:3) |
| limb_from_living_barred | block | אַךְ בָּשָׂר בְּנַפְשׁוֹ דָמוֹ לֹא תֹאכֵֽלוּ (but flesh with its life, its blood, you shall not eat — Gen 9:4) |
| blood_required | heaven | וְאַךְ אֶת דִּמְכֶם לְנַפְשֹֽׁתֵיכֶם אֶדְרֹשׁ (and surely your blood of your lives I will require — Gen 9:5) |
| flood_barred | block | וְלֹֽא יִכָּרֵת כָּל בָּשָׂר עוֹד מִמֵּי הַמַּבּוּל וְלֹֽא… (and all flesh shall not be cut off any more by the waters of the flood, and there shall not any more be a flood to destroy the earth — Gen 9:11) |
| bow_set | status | אֶת קַשְׁתִּי נָתַתִּי בֶּֽעָנָן וְהָֽיְתָה לְאוֹת בְּרִית… (My bow I have set in the cloud, and it shall be for a sign of a covenant between Me and the earth — Gen 9:13) |
| name_changed | status | וְלֹא יִקָּרֵא עוֹד אֶת שִׁמְךָ אַבְרָם וְהָיָה שִׁמְךָ… (and your name shall no more be called Abram, but your name shall be Abraham — Gen 17:5) |
| sign_in_the_flesh | status | וּנְמַלְתֶּם אֵת בְּשַׂר עָרְלַתְכֶם וְהָיָה לְאוֹת בְּרִית… (and you shall circumcise the flesh of your foreskin, and it shall be a sign of a covenant between Me and you — Gen 17:11) |
| circumcision_due | debit | וּבֶן שְׁמֹנַת יָמִים יִמּוֹל לָכֶם כָּל זָכָר (and eight days old every male among you shall be circumcised — Gen 17:12) |
| wholeness_owed | debit | שַׁדַּי הִתְהַלֵּךְ לְפָנַי וֶהְיֵה (walk before Me and be whole — Gen 17:1) |
| field_acquired | transfer | וַיָּקָם הַשָּׂדֶה וְהַמְּעָרָה אֲשֶׁר בּוֹ לְאַבְרָהָם… (and the field and the cave in it were established to Abraham for a holding of a grave from the sons of Heth — Gen 23:20) |
| grave_holding | status | תְּנוּ לִי אֲחֻזַּת קֶבֶר עִמָּכֶם (give me a holding of a grave among you — Gen 23:4) |
| buried | status | קָבַר אַבְרָהָם אֶת שָׂרָה אִשְׁתּוֹ (Abraham buried Sarah his wife — Gen 23:19) |
| dead_before_him | status | וַיָּקָם אַבְרָהָם מֵעַל פְּנֵי מֵתוֹ (and Abraham rose from before his dead — Gen 23:3) |
| sworn_by_the_name | status | וְאַשְׁבִּיעֲךָ בַּֽיהוָה אֱלֹהֵי הַשָּׁמַיִם וֵֽאלֹהֵי… (and I will make you swear by the LORD, the God of heaven and the God of the earth — Gen 24:3) |
| agent_commissioned | status | כִּי אֶל אַרְצִי וְאֶל מוֹלַדְתִּי תֵּלֵךְ וְלָקַחְתָּ… (but to my land and to my birthplace you shall go, and you shall take a wife for my son, for Isaac — Gen 24:4) |
| gifts_given | transfer | וַיּוֹצֵא הָעֶבֶד כְּלֵי כֶסֶף וּכְלֵי זָהָב וּבְגָדִים… (and the servant brought out vessels of silver and vessels of gold and garments and gave them to Rebekah, and precious things he gave to her brother and to her mother — Gen 24:53) |
| consent_given | status | וַיֹּאמְרוּ נִקְרָא לַֽנַּעֲרָ וְנִשְׁאֲלָה אֶת פִּֽיהָ (and they said: we will call the girl and ask her mouth — Gen 24:57) |
| handed_to_the_agent | transfer | וַֽיְשַׁלְּחוּ אֶת רִבְקָה אֲחֹתָם וְאֶת מֵנִקְתָּהּ וְאֶת… (and they sent Rebekah their sister and her nurse and Abraham's servant and his men — Gen 24:59) |
| wife_taken | status | אִמּוֹ וַיִּקַּח אֶת רִבְקָה וַתְּהִי לוֹ (and he took Rebekah and she became his wife and he loved her — Gen 24:67) |
| comforted | status | וַיִּנָּחֵם יִצְחָק אַחֲרֵי אִמּֽוֹ (and Isaac was comforted after his mother — Gen 24:67) |
| sinew_barred | block | עַל כֵּן לֹֽא יֹאכְלוּ בְנֵֽי יִשְׂרָאֵל אֶת גִּיד… (therefore the sons of Israel do not eat the sinew of the thigh‑vein which is on the hollow of the thigh — Gen 32:33) |
| levirate_owed | debit | בֹּא אֶל אֵשֶׁת אָחִיךָ וְיַבֵּם אֹתָהּ וְהָקֵם זֶרַע… (come to your brother's wife and perform the levir's duty to her and raise up seed for your brother — Gen 38:8) |
| slain_by_heaven | heaven | וַיְהִי עֵר בְּכוֹר יְהוּדָה רַע בְּעֵינֵי יְהוָה… (and Er, Judah's firstborn, was evil in the eyes of the LORD, and the LORD killed him — Gen 38:7) |
| waits_for_the_levir | debit | כַּלָּתוֹ שְׁבִי אַלְמָנָה בֵית אָבִיךְ עַד יִגְדַּל שֵׁלָה (remain a widow in your father's house until Shelah my son grows — Gen 38:11) |
| pledge_held | status | וַתֹּאמֶר חֹתָֽמְךָ וּפְתִילֶךָ וּמַטְּךָ אֲשֶׁר בְּיָדֶךָ… (and she said: your seal and your cord and your staff that is in your hand — and he gave them to her — Gen 38:18) |
| sentence_pronounced | status | וַיֹּאמֶר יְהוּדָה הוֹצִיאוּהָ וְתִשָּׂרֵֽף (and Judah said: bring her out and let her be burned — Gen 38:24) |
| acquitted | status | וַיַּכֵּר יְהוּדָה וַיֹּאמֶר צָֽדְקָה מִמֶּנִּי (and Judah recognized and said: she is more righteous than I — Gen 38:26) |
| firstborn_by_the_head | status | וַיְהִי כְּמֵשִׁיב יָדוֹ וְהִנֵּה יָצָא אָחִיו (and it was, as he drew back his hand, behold his brother came out — Gen 38:29) |
| adopted_as_sons | status | בֹּאִי אֵלֶיךָ מִצְרַיְמָה לִי הֵם אֶפְרַיִם וּמְנַשֶּׁה… (they are mine: Ephraim and Manasseh, as Reuben and Simeon they shall be mine — Gen 48:5) |
| portion_added | transfer | וַאֲנִי נָתַתִּֽי לְךָ שְׁכֶם אַחַד עַל אַחֶיךָ (and I have given you one portion above your brothers — Gen 48:22) |
| younger_set_first | status | וַיָּשֶׂם אֶת אֶפְרַיִם לִפְנֵי מְנַשֶּֽׁה (and he set Ephraim before Manasseh — Gen 48:20) |
| birthright_transferred | transfer | נִתְּנָה בְּכֹרָתוֹ לִבְנֵי יוֹסֵף (his birthright was given to the sons of Joseph — 1 Chr 5:1) |
| demoted | status | פַּחַז כַּמַּיִם אַל תּוֹתַר (unstable as water, you shall not excel — Gen 49:4) |
| scattered_in_israel | status | אֲחַלְּקֵם בְּיַעֲקֹב וַאֲפִיצֵם בְּיִשְׂרָאֵֽל (I will divide them in Jacob and scatter them in Israel — Gen 49:7) |
| scepter_held | status | לֹֽא יָסוּר שֵׁבֶט מִֽיהוּדָה וּמְחֹקֵק מִבֵּין רַגְלָיו (the scepter shall not depart from Judah nor the lawgiver from between his feet — Gen 49:10) |
| burial_owed | debit | אֶל עַמִּי קִבְרוּ אֹתִי אֶל אֲבֹתָי (bury me with my fathers in the cave that is in the field of Ephron the Hittite — Gen 49:29) |
| gathered_to_his_people | status | וַיִּגְוַע וַיֵּאָסֶף אֶל עַמָּֽיו (and he expired and was gathered to his people — Gen 49:33) |
| sabbath_of_the_land | status | וְהָיְתָה שַׁבַּת הָאָרֶץ לָכֶם לְאָכְלָה (and the sabbath of the land shall be for you for food — Lev 25:6) |
| jubilee_year | status | בִּשְׁנַת הַיּוֹבֵל הַזֹּאת (in this year of the jubilee — Lev 25:13) |
| goes_out_in_the_jubilee | status | וְיָצָא בַּיֹּבֵל וְשָׁב לַאֲחֻזָּתוֹ (and it shall go out in the jubilee and he shall return to his holding — Lev 25:28) |
| jubilee_holds | status | יוֹבֵל הִוא (it is a jubilee — Lev 25:10, 25:11, 25:12: the word the Sifra's two arms both read) |
| abandoned_field | status | שְׂדֵה רְטוּשִׁים (an abandoned field — Mishnah Arakhin 7:4) |
| taken_from_altar | body | מֵעִם מִזְבְּחִי תִּקָּחֶנּוּ לָמוּת (from My altar you shall take him to die — Exod 21:14) |
| beheaded | body | סַיִף (the sword — Mishnah Sanhedrin 7:1) |
| not_diminished | status | שְׁאֵרָהּ כְּסוּתָהּ וְעֹנָתָהּ לֹא יִגְרָע (her food, her clothing and her conjugal right he shall not diminish — Exod 21:10) |
| has_blood | status | אֵין לוֹ דָּמִים (he has no blood — Exod 22:1) |
| enslaved | status | וַיַּעֲבִדוּ מִצְרַיִם אֶת בְּנֵי יִשְׂרָאֵל בְּפָֽרֶךְ (and Egypt made the sons of Israel serve with rigor — Exod 1:13) |
| embittered | status | וַיְמָרְרוּ אֶת חַיֵּיהֶם (and they embittered their lives — Exod 1:14) |
| decree_issued | debit | וַיְצַו פַּרְעֹה לְכָל עַמּוֹ לֵאמֹר כָּל הַבֵּן הַיִּלּוֹד… (and Pharaoh commanded all his people saying: every son born, into the river you shall cast him — Exod 1:22) |
| feared_god | status | וַתִּירֶאןָ הַֽמְיַלְּדֹת אֶת הָאֱלֹהִים (and the midwives feared God — Exod 1:17) |
| houses_made | status | וַיַּעַשׂ לָהֶם בָּתִּֽים (and He made them houses — Exod 1:21) |
| hidden_three_months | timer | וַֽתִּצְפְּנֵהוּ שְׁלֹשָׁה יְרָחִֽים (and she hid him three months — Exod 2:2) |
| drawn_out | status | כִּי מִן הַמַּיִם מְשִׁיתִֽהוּ (for from the water I drew him — Exod 2:10) |
| name_given | status | וַתִּקְרָא שְׁמוֹ מֹשֶׁה (and she called his name Moses — Exod 2:10) |
| sought_to_kill | body | וַיְבַקֵּשׁ לַהֲרֹג אֶת מֹשֶׁה וַיִּבְרַח מֹשֶׁה מִפְּנֵי (and he sought to kill Moses, and Moses fled from Pharaoh — Exod 2:15) |
| holy_ground | status | כִּי הַמָּקוֹם אֲשֶׁר אַתָּה עוֹמֵד עָלָיו אַדְמַת קֹדֶשׁ… (for the place on which you stand is holy ground — Exod 3:5) |
| sent_to_pharaoh | debit | לְכָה וְאֶֽשְׁלָחֲךָ אֶל פַּרְעֹה וְהוֹצֵא אֶת עַמִּי (go, and I will send you to Pharaoh, and bring out My people — Exod 3:10) |
| name_declared | status | אֶֽהְיֶה אֲשֶׁר אֶֽהְיֶה (I will be what I will be — Exod 3:14) |
| signs_in_hand | status | וְהָיָה אִם לֹא יַאֲמִינוּ גַּם לִשְׁנֵי הָאֹתוֹת הָאֵלֶּה (and if they do not believe even these two signs — Exod 4:9) |
| staff_of_god | status | וַיִּקַּח מֹשֶׁה אֶת מַטֵּה הָאֱלֹהִים בְּיָדֽוֹ (and Moses took the staff of God in his hand — Exod 4:20) |
| mouth_appointed | status | וְהָיָה הוּא יִֽהְיֶה לְּךָ לְפֶה וְאַתָּה תִּֽהְיֶה לּוֹ… (and he shall be to you a mouth, and you shall be to him as God — Exod 4:16) |
| mark_of_anger | status | וַיִּֽחַר אַף יְהוָה בְּמֹשֶׁה וַיֹּאמֶר הֲלֹא אַהֲרֹן… (and the anger of the LORD burned against Moses, and He said: is there not Aaron your brother the Levite — Exod 4:14) |
| firstborn_death_decreed | heaven | הִנֵּה אָנֹכִי הֹרֵג אֶת בִּנְךָ בְּכֹרֶֽךָ (behold I kill your son, your firstborn — Exod 4:23) |
| believed | status | וַֽיַּאֲמֵן הָעָם (and the people believed — Exod 4:31) |
| release_demanded | debit | שַׁלַּח אֶת עַמִּי וְיָחֹגּוּ לִי בַּמִּדְבָּֽר (let My people go that they may hold a feast to Me in the wilderness — Exod 5:1) |
| straw_withheld | status | לֹא תֹאסִפוּן לָתֵת תֶּבֶן לָעָם לִלְבֹּן הַלְּבֵנִים (you shall no longer give the people straw to make the bricks — Exod 5:7) |
| beaten | body | וַיֻּכּוּ שֹֽׁטְרֵי בְּנֵי יִשְׂרָאֵל אֲשֶׁר שָׂמוּ עֲלֵהֶם… (and the officers of the sons of Israel were beaten, whom Pharaoh's taskmasters had set over them — Exod 5:14) |
| now_you_will_see | heaven | עַתָּה תִרְאֶה אֲשֶׁר אֶֽעֱשֶׂה לְפַרְעֹה (now you will see what I do to Pharaoh — Exod 6:1) |
| to_be_brought_out | heaven | וְהוֹצֵאתִי אֶתְכֶם מִתַּחַת סִבְלֹת מִצְרַיִם (and I will bring you out from under the burdens of Egypt — Exod 6:6) |
| to_be_delivered | heaven | וְהִצַּלְתִּי אֶתְכֶם מֵעֲבֹדָתָם (and I will deliver you from their service — Exod 6:6) |
| to_be_redeemed | heaven | וְגָאַלְתִּי אֶתְכֶם בִּזְרוֹעַ נְטוּיָה וּבִשְׁפָטִים… (and I will redeem you with an outstretched arm and with great judgments — Exod 6:6) |
| to_be_taken_as_a_people | heaven | וְלָקַחְתִּי אֶתְכֶם לִי לְעָם (and I will take you to Me for a people — Exod 6:7) |
| to_be_brought_to_the_land | heaven | וְהֵבֵאתִי אֶתְכֶם אֶל הָאָרֶץ (and I will bring you to the land — Exod 6:8) |
| not_heard | status | וְלֹא שָֽׁמְעוּ אֶל מֹשֶׁה מִקֹּצֶר רוּחַ וּמֵעֲבֹדָה (and they did not hear Moses from shortness of spirit and from hard labor — Exod 6:9) |
| heart_hardened | status | וַיְחַזֵּק יְהוָה אֶת לֵב פַּרְעֹה (and the LORD strengthened the heart of Pharaoh — Exod 9:12) |
| plague_removed | status | וַיָּסַר הֶעָרֹב מִפַּרְעֹה מֵעֲבָדָיו וּמֵעַמּוֹ לֹא… (and He removed the swarms from Pharaoh, from his servants and from his people, not one remained — Exod 8:27) |
| barred_from_the_face | block | אֶל תֹּסֶף רְאוֹת פָּנַי כִּי בְּיוֹם רְאֹתְךָ פָנַי (do not again see my face, for on the day you see my face you shall die — Exod 10:28) |
| sent_out | transfer | קוּמוּ צְּאוּ מִתּוֹךְ עַמִּי (rise, go out from among my people — Exod 12:31) |
| egypt_emptied | transfer | וַיַּשְׁאִלוּם וַֽיְנַצְּלוּ אֶת מִצְרָֽיִם (and they let them ask, and they emptied Egypt — Exod 12:36) |
| brought_out | transfer | הוֹצִיא יְהוָה אֶת בְּנֵי יִשְׂרָאֵל מֵאֶרֶץ מִצְרַיִם (the LORD brought out the sons of Israel from the land of Egypt — Exod 12:51) |
| encamped_at | status | וַיִּסְעוּ בְנֵֽי יִשְׂרָאֵל מֵרַעְמְסֵס סֻכֹּתָה (and the sons of Israel journeyed from Rameses to Succoth — Exod 12:37) |
| bones_carried | status | וַיִּקַּח מֹשֶׁה אֶת עַצְמוֹת יוֹסֵף עִמּוֹ (and Moses took the bones of Joseph with him — Exod 13:19) |
| pillar_leads | status | וַֽיהוָה הֹלֵךְ לִפְנֵיהֶם יוֹמָם בְּעַמּוּד עָנָן (and the LORD went before them by day in a pillar of cloud — Exod 13:21) |
| pursued_by_egypt | body | וַיִּרְדְּפוּ מִצְרַיִם אַחֲרֵיהֶם וַיַּשִּׂיגוּ אוֹתָם… (and Egypt pursued after them and overtook them encamped by the sea — Exod 14:9) |
| sea_split | status | וַיּוֹלֶךְ יְהוָה אֶת הַיָּם בְּרוּחַ קָדִים עַזָּה כָּל… (and the LORD led the sea with a strong east wind all the night and made the sea dry land, and the waters were split — Exod 14:21) |
| egypt_drowned | destroy | וַיָּשֻׁבוּ הַמַּיִם וַיְכַסּוּ אֶת הָרֶכֶב וְאֶת… (and the waters returned and covered the chariots and the horsemen, all the host of Pharaoh that came after them into the sea, not one of them remained — Exod 14:28) |
| saved | status | וַיּוֹשַׁע יְהוָה בַּיּוֹם הַהוּא אֶת יִשְׂרָאֵל מִיַּד… (and the LORD saved Israel that day from the hand of Egypt — Exod 14:30) |
| song_sung | status | אָז יָשִֽׁיר מֹשֶׁה וּבְנֵי יִשְׂרָאֵל אֶת הַשִּׁירָה… (then sang Moses and the sons of Israel this song to the LORD — Exod 15:1) |
| waters_sweetened | status | וַיּוֹרֵהוּ יְהוָה עֵץ וַיַּשְׁלֵךְ אֶל הַמַּיִם… (and the LORD showed him a tree and he cast it into the waters, and the waters were sweetened — Exod 15:25) |
| statute_set_at_marah | status | שָׁם שָׂם לוֹ חֹק וּמִשְׁפָּט (there He set for him a statute and an ordinance — Exod 15:25) |
| healer_promised | heaven | כִּי אֲנִי יְהוָה רֹפְאֶֽךָ (for I am the LORD your healer — Exod 15:26) |
| tested_the_lord | status | מַה תְּנַסּוּן אֶת יְהוָֽה (why do you test the LORD — Exod 17:2) |
| manna_provided | status | הִנְנִי מַמְטִיר לָכֶם לֶחֶם מִן הַשָּׁמָיִם וְיָצָא הָעָם… (behold I rain for you bread from the heavens, the people shall go out and gather a day's portion each day — Exod 16:4) |
| omer_kept | status | קַח צִנְצֶנֶת אַחַת וְתֶן שָׁמָּה מְלֹֽא הָעֹמֶר מָן… (take one jar and put there the fill of the omer of manna, and lay it before the LORD in keeping for your generations — Exod 16:33) |
| water_from_the_rock | status | וְהִכִּיתָ בַצּוּר וְיָצְאוּ מִמֶּנּוּ מַיִם וְשָׁתָה (and you shall strike the rock and water shall come out of it, and the people shall drink — Exod 17:6) |
| prevailed | status | וְהָיָה כַּאֲשֶׁר יָרִים מֹשֶׁה יָדוֹ וְגָבַר יִשְׂרָאֵל (and it was, when Moses raised his hand, Israel prevailed — Exod 17:11) |
| amalek_weakened | body | וַיַּחֲלֹשׁ יְהוֹשֻׁעַ אֶת עֲמָלֵק וְאֶת עַמּוֹ לְפִי חָֽרֶב (and Joshua weakened Amalek and his people by the mouth of the sword — Exod 17:13) |
| amalek_to_be_blotted | heaven | כִּֽי מָחֹה אֶמְחֶה אֶת זֵכֶר עֲמָלֵק מִתַּחַת (for I will surely blot out the memory of Amalek from under the heavens — Exod 17:14) |
| offered_burnt_and_sacrifices | status | וַיִּקַּח יִתְרוֹ חֹתֵן מֹשֶׁה עֹלָה וּזְבָחִים לֵֽאלֹהִים (and Jethro, Moses' father‑in‑law, took a burnt offering and sacrifices for God — Exod 18:12) |
| courts_established | status | שָׂרֵי אֲלָפִים שָׂרֵי מֵאוֹת שָׂרֵי חֲמִשִּׁים וְשָׂרֵי… (rulers of thousands, rulers of hundreds, rulers of fifties and rulers of tens — Exod 18:25) |
| hard_cases_to_moses | status | אֶת הַדָּבָר הַקָּשֶׁה יְבִיאוּן אֶל מֹשֶׁה וְכָל הַדָּבָר… (the hard matter they brought to Moses, and every small matter they judged themselves — Exod 18:26) |
| treasured_people | heaven | וִהְיִיתֶם לִי סְגֻלָּה מִכָּל (you shall be to Me a treasure from all the peoples — Exod 19:5) |
| undertook_to_do | status | כֹּל אֲשֶׁר דִּבֶּר יְהוָה נַעֲשֶׂה (all that the LORD has spoken we will do — Exod 19:8) |
| sanctified_for_the_third_day | timer | לֵךְ אֶל הָעָם וְקִדַּשְׁתָּם הַיּוֹם וּמָחָר (go to the people and sanctify them today and tomorrow — Exod 19:10) |
| mountain_barred | block | וְהִגְבַּלְתָּ אֶת הָעָם סָבִיב לֵאמֹר הִשָּׁמְרוּ לָכֶם… (and you shall set bounds for the people round about saying: guard yourselves against going up the mountain or touching its edge, whoever touches the mountain shall surely die — Exod 19:12) |
| descended_on_the_mountain | status | וַיֵּרֶד יְהוָה עַל הַר סִינַי (and the LORD descended on Mount Sinai — Exod 19:20) |
| living_soul | status | וַֽיְהִי הָֽאָדָם לְנֶפֶשׁ חַיָּֽה (and the man became a living soul — Gen 2:7) |
| to_work_and_keep | status | לְעָבְדָהּ וּלְשָׁמְרָֽהּ (to work it and to keep it — Gen 2:15) |
| helper_made | status | וַיִּבֶן יְהוָה אֱלֹהִים אֶֽת הַצֵּלָע (and the LORD God built the side — Gen 2:22) |
| deep_sleep_fell | status | וַיַּפֵּל יְהוָה אֱלֹהִים תַּרְדֵּמָה עַל הָאָדָם (and the LORD God caused a deep sleep to fall on the man — Gen 2:21) |
| breached_the_first_rule | status | וַתִּקַּח מִפִּרְיוֹ וַתֹּאכַל וַתִּתֵּן גַּם לְאִישָׁהּ… (and she took of its fruit and ate, and gave also to her husband with her, and he ate — Gen 3:6) |
| eyes_opened | status | וַתִּפָּקַחְנָה עֵינֵי שְׁנֵיהֶם (and the eyes of both of them were opened — Gen 3:7) |
| girdles_made | status | וַֽיִּתְפְּרוּ עֲלֵה תְאֵנָה וַיַּעֲשׂוּ לָהֶם חֲגֹרֹֽת (and they sewed fig leaves and made themselves girdles — Gen 3:7) |
| deceived | status | הַנָּחָשׁ הִשִּׁיאַנִי וָאֹכֵֽל (the serpent deceived me and I ate — Gen 3:13) |
| serpent_cursed | status | אָרוּר אַתָּה מִכָּל הַבְּהֵמָה וּמִכֹּל חַיַּת הַשָּׂדֶה (cursed are you above all cattle and above every beast of the field — Gen 3:14) |
| enmity_set | status | וְאֵיבָה אָשִׁית בֵּֽינְךָ וּבֵין הָֽאִשָּׁה (and I will put enmity between you and the woman — Gen 3:15) |
| pain_multiplied | status | הַרְבָּה אַרְבֶּה עִצְּבוֹנֵךְ וְהֵֽרֹנֵךְ (I will greatly multiply your pain and your travail — Gen 3:16) |
| ruled_by_the_husband | status | וְאֶל אִישֵׁךְ תְּשׁוּקָתֵךְ וְהוּא יִמְשָׁל בָּֽךְ (and to your husband shall be your desire, and he shall rule over you — Gen 3:16) |
| ground_cursed | status | אֲרוּרָה הָֽאֲדָמָה בַּֽעֲבוּרֶךָ (cursed is the ground for your sake — Gen 3:17) |
| sweat_bread | status | בְּזֵעַת אַפֶּיךָ תֹּאכַל לֶחֶם (by the sweat of your face you shall eat bread — Gen 3:19) |
| return_to_dust | heaven | כִּֽי עָפָר אַתָּה וְאֶל עָפָר תָּשֽׁוּב (for dust you are and to dust you shall return — Gen 3:19) |
| clothed_in_skins | status | כָּתְנוֹת עוֹר וַיַּלְבִּשֵֽׁם (garments of skin and clothed them — Gen 3:21) |
| expelled | status | וַיְגָרֶשׁ אֶת הָֽאָדָם (and He drove out the man — Gen 3:24) |
| way_guarded | block | לִשְׁמֹר אֶת דֶּרֶךְ עֵץ הַֽחַיִּֽים (to guard the way to the tree of life — Gen 3:24) |
| begotten | status | וַתַּהַר וַתֵּלֶד אֶת קַיִן (and she conceived and bore Cain — Gen 4:1) |
| regarded | heaven | וַיִּשַׁע יְהוָה אֶל הֶבֶל וְאֶל מִנְחָתֽוֹ (and the LORD regarded Abel and his offering — Gen 4:4) |
| not_regarded | status | וְאֶל קַיִן וְאֶל מִנְחָתוֹ לֹא שָׁעָה (but to Cain and to his offering He did not regard — Gen 4:5) |
| sin_at_the_door | status | לַפֶּתַח חַטָּאת רֹבֵץ (sin couches at the door — Gen 4:7) |
| slain | destroy | וַיָּקָם קַיִן אֶל הֶבֶל אָחִיו וַיַּהַרְגֵֽהוּ (and Cain rose up against Abel his brother and killed him — Gen 4:8) |
| bloods_cry | heaven | קוֹל דְּמֵי אָחִיךָ צֹעֲקִים אֵלַי מִן הָֽאֲדָמָֽה (the voice of your brother's bloods cries to Me from the ground — Gen 4:10) |
| cursed_from_the_ground | status | אָרוּר אָתָּה מִן הָֽאֲדָמָה (cursed are you from the ground — Gen 4:11) |
| fugitive_and_wanderer | status | נָע וָנָד תִּֽהְיֶה בָאָֽרֶץ (a fugitive and a wanderer you shall be on the earth — Gen 4:12) |
| mark_set | status | וַיָּשֶׂם יְהוָה לְקַיִן אוֹת (and the LORD set a mark for Cain — Gen 4:15) |
| sevenfold_vengeance | heaven | כָּל הֹרֵג קַיִן שִׁבְעָתַיִם יֻקָּם (whoever slays Cain, sevenfold shall he be avenged — Gen 4:15) |
| settled_in_nod | status | וַיֵּשֶׁב בְּאֶֽרֶץ נוֹד קִדְמַת עֵֽדֶן (and he dwelt in the land of Nod, east of Eden — Gen 4:16) |
| city_built | status | וַֽיְהִי בֹּנֶה עִיר (and he was building a city — Gen 4:17) |
| seventy_sevenfold_claimed | status | כִּי שִׁבְעָתַיִם יֻקַּם קָיִן וְלֶמֶךְ שִׁבְעִים… (if Cain shall be avenged sevenfold, then Lamech seventy and sevenfold — Gen 4:24) |
| idolatry_begun | status | אָז הוּחַל לִקְרֹא בְּשֵׁם יְהוָֽה (then it was begun to call on the name of the LORD — Gen 4:26) |
| taken_by_god | status | וְאֵינֶנּוּ כִּֽי לָקַח אֹתוֹ אֱלֹהִֽים (and he was not, for God took him — Gen 5:24) |
| comfort_named | status | זֶה יְנַחֲמֵנוּ מִֽמַּעֲשֵׂנוּ וּמֵעִצְּבוֹן יָדֵינוּ (this one shall comfort us from our work and from the toil of our hands — Gen 5:29) |
| multiplied_on_the_earth | status | כִּֽי הֵחֵל הָֽאָדָם לָרֹב עַל פְּנֵי הָֽאֲדָמָה (when man began to multiply on the face of the ground — Gen 6:1) |
| reprieve_of_a_hundred_and_twenty | timer | וְהָיוּ יָמָיו מֵאָה וְעֶשְׂרִים שָׁנָֽה (and his days shall be a hundred and twenty years — Gen 6:3) |
| wickedness_great | status | כִּי רַבָּה רָעַת הָאָדָם בָּאָרֶץ (that the wickedness of man was great on the earth — Gen 6:5) |
| regretted_making_man | status | וַיִּנָּחֶם יְהוָה כִּֽי עָשָׂה אֶת הָֽאָדָם בָּאָרֶץ (and the LORD regretted that He had made man on the earth — Gen 6:6) |
| to_be_wiped | heaven | אֶמְחֶה אֶת הָאָדָם אֲשֶׁר בָּרָאתִי (I will wipe out man whom I have created — Gen 6:7) |
| found_favor | status | וְנֹחַ מָצָא חֵן בְּעֵינֵי יְהוָֽה (but Noah found favor in the eyes of the LORD — Gen 6:8) |
| earth_corrupted | status | וַתִּשָּׁחֵת הָאָרֶץ לִפְנֵי הָֽאֱלֹהִים וַתִּמָּלֵא… (and the earth was corrupt before God, and the earth was filled with violence — Gen 6:11) |
| sealed_for_violence | status | קֵץ כָּל בָּשָׂר בָּא לְפָנַי (the end of all flesh has come before Me — Gen 6:13) |
| ark_owed | debit | עֲשֵׂה לְךָ תֵּבַת עֲצֵי גֹפֶר (make yourself an ark of gopher wood — Gen 6:14) |
| ark_spec | status | שְׁלֹשׁ מֵאוֹת אַמָּה אֹרֶךְ הַתֵּבָה חֲמִשִּׁים אַמָּה… (three hundred cubits the length of the ark, fifty cubits its breadth, and thirty cubits its height — Gen 6:15) |
| covenant_promised | heaven | וַהֲקִמֹתִי אֶת בְּרִיתִי אִתָּךְ (and I will establish My covenant with you — Gen 6:18) |
| ark_built | status | וַיַּעַשׂ נֹחַ כְּכֹל אֲשֶׁר צִוָּה אֹתוֹ אֱלֹהִים כֵּן… (and Noah did according to all that God commanded him, so he did — Gen 6:22) |
| boarding_owed | debit | בֹּֽא אַתָּה וְכָל בֵּיתְךָ אֶל הַתֵּבָה (come, you and all your house, into the ark — Gen 7:1) |
| seven_days_reprieve | timer | כִּי לְיָמִים עוֹד שִׁבְעָה (for in yet seven days — Gen 7:4) |
| in_the_ark | status | וַיָּבֹא נֹחַ וּבָנָיו וְאִשְׁתּוֹ וּנְשֵֽׁי בָנָיו אִתּוֹ… (and Noah came, and his sons and his wife and his sons' wives with him, into the ark — Gen 7:7) |
| ark_intercourse_barred | block | אַתָּה וּבָנֶיךָ וְאִשְׁתְּךָ וּנְשֵֽׁי בָנֶיךָ אִתָּֽךְ (you and your sons, and your wife and your sons' wives with you — Gen 6:18) |
| shut_in | status | וַיִּסְגֹּר יְהוָה בַּֽעֲדֽוֹ (and the LORD shut him in — Gen 7:16) |
| fountains_split | status | נִבְקְעוּ כָּֽל מַעְיְנֹת תְּהוֹם רַבָּה וַאֲרֻבֹּת… (all the fountains of the great deep were split, and the windows of the heavens were opened — Gen 7:11) |
| wiped_out | destroy | וַיִּמַח אֶֽת כָּל הַיְקוּם אֲשֶׁר עַל פְּנֵי הָֽאֲדָמָה (and He wiped out every living thing that was on the face of the ground — Gen 7:23) |
| only_noah_remained | status | וַיִשָּׁאֶר אַךְ נֹחַ (and only Noah remained — Gen 7:23) |
| no_share_in_the_world_to_come | heaven | וַיִּמָּחוּ מִן הָאָרֶץ (and they were wiped from the earth — Gen 7:23) |
| waters_prevailed_a_hundred_and_fifty | status | וַיִּגְבְּרוּ הַמַּיִם עַל הָאָרֶץ חֲמִשִּׁים וּמְאַת יֽוֹם (and the waters prevailed on the earth a hundred and fifty days — Gen 7:24) |
| remembered_by_god | status | וַיִּזְכֹּר אֱלֹהִים אֶת נֹחַ (and God remembered Noah — Gen 8:1) |
| waters_receding | status | וַיָּשֹׁכּוּ הַמָּֽיִם (and the waters subsided — Gen 8:1) |
| rested_on_ararat | status | וַתָּנַח הַתֵּבָה (and the ark rested — Gen 8:4) |
| raven_sent | status | וַיְשַׁלַּח אֶת הָֽעֹרֵב (and he sent out the raven — Gen 8:7) |
| dove_returned | status | וְהִנֵּה עֲלֵה זַיִת טָרָף בְּפִיהָ (and behold, an olive leaf plucked in her mouth — Gen 8:11) |
| ground_seen_dry | status | וַיָּסַר נֹחַ אֶת מִכְסֵה הַתֵּבָה וַיַּרְא וְהִנֵּה… (and Noah removed the covering of the ark and looked, and behold, the face of the ground was dry — Gen 8:13) |
| exit_owed | debit | צֵא מִן הַתֵּבָה (go out from the ark — Gen 8:16) |
| intercourse_permitted | status | אַתָּה וְאִשְׁתְּךָ וּבָנֶיךָ וּנְשֵֽׁי בָנֶיךָ אִתָּֽךְ (you and your wife, and your sons and your sons' wives with you — Gen 8:16) |
| out_of_the_ark | status | וַיֵּצֵא נֹחַ וּבָנָיו וְאִשְׁתּוֹ וּנְשֵֽׁי בָנָיו אִתּֽוֹ (and Noah went out, and his sons and his wife and his sons' wives with him — Gen 8:18) |
| altar_built | status | וַיִּבֶן נֹחַ מִזְבֵּחַ לַֽיהוָה (and Noah built an altar to the LORD — Gen 8:20) |
| olah_offered | status | וַיַּעַל עֹלֹת בַּמִּזְבֵּֽחַ (and offered burnt offerings on the altar — Gen 8:20) |
| savor_smelled | status | וַיָּרַח יְהוָה אֶת רֵיחַ הַנִּיחֹחַ (and the LORD smelled the pleasing savor — Gen 8:21) |
| ground_not_cursed_again | status | לֹֽא אֹסִף לְקַלֵּל עוֹד אֶת הָֽאֲדָמָה בַּעֲבוּר הָֽאָדָם (I will not again curse the ground for man's sake — Gen 8:21) |
| seasons_pledged | status | זֶרַע וְקָצִיר וְקֹר וָחֹם וְקַיִץ וָחֹרֶף וְיוֹם וָלַיְלָה… (seedtime and harvest, cold and heat, summer and winter, day and night shall not cease — Gen 8:22) |
| vineyard_planted | status | וַיָּחֶל נֹחַ אִישׁ הָֽאֲדָמָה וַיִּטַּע כָּֽרֶם (and Noah the man of the ground began, and planted a vineyard — Gen 9:20) |
| drunk | status | וַיֵּשְׁתְּ מִן הַיַּיִן וַיִּשְׁכָּר (and he drank of the wine and became drunk — Gen 9:21) |
| uncovered | status | וַיִּתְגַּל בְּתוֹךְ אָהֳלֹֽה (and he was uncovered within his tent — Gen 9:21) |
| saw_and_told | status | וַיַּרְא חָם אֲבִי כְנַעַן אֵת עֶרְוַת אָבִיו וַיַּגֵּד… (and Ham the father of Canaan saw the nakedness of his father and told his two brothers outside — Gen 9:22) |
| covered_the_father | status | וַיִּקַּח שֵׁם וָיֶפֶת אֶת הַשִּׂמְלָה (and Shem and Japheth took the garment — Gen 9:23) |
| canaan_cursed | status | אָרוּר כְּנָעַן עֶבֶד עֲבָדִים יִֽהְיֶה לְאֶחָֽיו (cursed be Canaan, a slave of slaves shall he be to his brothers — Gen 9:25) |
| shem_blessed | status | בָּרוּךְ יְהֹוָה אֱלֹהֵי שֵׁם (blessed be the LORD, the God of Shem — Gen 9:26) |
| japheth_enlarged | heaven | יַפְתְּ אֱלֹהִים לְיֶפֶת וְיִשְׁכֹּן בְּאָֽהֳלֵי שֵׁם (God enlarge Japheth, and he shall dwell in the tents of Shem — Gen 9:27) |
| kingdom_founded | status | וַתְּהִי רֵאשִׁית מַמְלַכְתּוֹ בָּבֶל (and the beginning of his kingdom was Babel — Gen 10:10) |
| cities_built | status | וַיִּבֶן אֶת נִינְוֵה (and built Nineveh — Gen 10:11) |
| peleg_named_for_the_division | status | שֵׁם הָֽאֶחָד פֶּלֶג כִּי בְיָמָיו נִפְלְגָה הָאָרֶץ (the name of the one was Peleg, for in his days the earth was divided — Gen 10:25) |
| tower_undertaken | status | הָבָה נִבְנֶה לָּנוּ עִיר וּמִגְדָּל וְרֹאשׁוֹ בַשָּׁמַיִם… (come, let us build us a city and a tower with its top in the heavens, and make us a name — Gen 11:4) |
| descended_to_see | status | וַיֵּרֶד יְהוָה לִרְאֹת אֶת הָעִיר וְאֶת הַמִּגְדָּל (and the LORD came down to see the city and the tower — Gen 11:5) |
| language_confounded | status | הָבָה נֵֽרְדָה וְנָבְלָה שָׁם שְׂפָתָם (come, let us go down and there confound their language — Gen 11:7) |
| scattered | status | וַיָּפֶץ יְהוָה אֹתָם מִשָּׁם עַל פְּנֵי כָל הָאָרֶץ (and the LORD scattered them from there over the face of all the earth — Gen 11:8) |
| building_ceased | status | וַֽיַּחְדְּלוּ לִבְנֹת הָעִֽיר (and they ceased building the city — Gen 11:8) |
| died_before_his_father | status | וַיָּמָת הָרָן עַל פְּנֵי תֶּרַח אָבִיו (and Haran died in the presence of Terah his father — Gen 11:28) |
| barren | status | וַתְּהִי שָׂרַי עֲקָרָה אֵין לָהּ וָלָֽד (and Sarai was barren, she had no child — Gen 11:30) |
| go_owed | debit | לֶךְ לְךָ מֵאַרְצְךָ וּמִמּֽוֹלַדְתְּךָ וּמִבֵּית אָבִיךָ (go you from your land and from your birthplace and from your father's house — Gen 12:1) |
| great_nation_promised | heaven | וְאֶֽעֶשְׂךָ לְגוֹי גָּדוֹל (and I will make you a great nation — Gen 12:2) |
| blessing_promised | heaven | וַאֲבָרֶכְךָ וַאֲגַדְּלָה שְׁמֶךָ וֶהְיֵה בְּרָכָֽה (and I will bless you and make your name great, and be a blessing — Gen 12:2) |
| land_promised | heaven | לְזַרְעֲךָ אֶתֵּן אֶת הָאָרֶץ הַזֹּאת (to your seed I will give this land — Gen 12:7) |
| land_granted | status | לְזַרְעֲךָ נָתַתִּי אֶת הָאָרֶץ הַזֹּאת (to your seed I have given this land — Gen 15:18) |
| called_on_the_name | status | וַיִּקְרָא בְּשֵׁם יְהוָֽה (and called on the name of the LORD — Gen 12:8) |
| famine | status | וַיְהִי רָעָב בָּאָרֶץ (and there was a famine in the land — Gen 12:10) |
| presented_as_sister | status | אִמְרִי נָא אֲחֹתִי אָתְּ (say, I pray you, that you are my sister — Gen 12:13) |
| taken_to_pharaohs_house | body | וַתֻּקַּח הָאִשָּׁה בֵּית פַּרְעֹֽה (and the woman was taken to Pharaoh's house — Gen 12:15) |
| enriched_for_her_sake | transfer | וּלְאַבְרָם הֵיטִיב בַּעֲבוּרָהּ (and he dealt well with Abram for her sake — Gen 12:16) |
| very_rich | status | וְאַבְרָם כָּבֵד מְאֹד בַּמִּקְנֶה בַּכֶּסֶף וּבַזָּהָֽב (and Abram was very rich in cattle, in silver and in gold — Gen 13:2) |
| strife_between_herdsmen | status | וַֽיְהִי רִיב בֵּין רֹעֵי מִקְנֵֽה אַבְרָם וּבֵין רֹעֵי… (and there was strife between the herdsmen of Abram's cattle and the herdsmen of Lot's cattle — Gen 13:7) |
| chose_the_plain | status | וַיִּבְחַר לוֹ לוֹט אֵת כָּל כִּכַּר הַיַּרְדֵּן (and Lot chose him all the plain of the Jordan — Gen 13:11) |
| parted | status | וַיִּפָּרְדוּ אִישׁ מֵעַל אָחִֽיו (and they separated each from his brother — Gen 13:11) |
| seed_as_dust | heaven | וְשַׂמְתִּי אֶֽת זַרְעֲךָ כַּעֲפַר הָאָרֶץ (and I will make your seed as the dust of the earth — Gen 13:16) |
| land_walk_commanded | debit | קוּם הִתְהַלֵּךְ בָּאָרֶץ לְאָרְכָּהּ וּלְרָחְבָּהּ (arise, walk through the land in its length and in its breadth — Gen 13:17) |
| rebelled | status | שְׁתֵּים עֶשְׂרֵה שָׁנָה עָבְדוּ אֶת כְּדָרְלָעֹמֶר… (twelve years they served Chedorlaomer, and in the thirteenth year they rebelled — Gen 14:4) |
| defeated | status | וַיָּנֻסוּ מֶֽלֶךְ סְדֹם וַעֲמֹרָה וַיִּפְּלוּ שָׁמָּה (and the king of Sodom and Gomorrah fled and fell there — Gen 14:10) |
| taken_captive | body | וַיִּקְחוּ אֶת לוֹט וְאֶת רְכֻשׁוֹ בֶּן אֲחִי אַבְרָם… (and they took Lot, Abram's brother's son, and his goods, and went — Gen 14:12) |
| called_the_hebrew | status | וַיָּבֹא הַפָּלִיט וַיַּגֵּד לְאַבְרָם הָעִבְרִי (and the escapee came and told Abram the Hebrew — Gen 14:13) |
| muster_of_three_hundred_and_eighteen | status | וַיָּרֶק אֶת חֲנִיכָיו יְלִידֵי בֵיתוֹ שְׁמֹנָה עָשָׂר… (and he led out his trained men, born in his house, three hundred and eighteen — Gen 14:14) |
| night_divided | status | וַיֵּחָלֵק עֲלֵיהֶם לַיְלָה (and he divided himself against them by night — Gen 14:15) |
| kings_smitten | status | וַיַּכֵּם וַֽיִּרְדְּפֵם (and smote them, and pursued them — Gen 14:15) |
| goods_brought_back | transfer | וַיָּשֶׁב אֵת כָּל הָרְכֻשׁ וְגַם אֶת לוֹט אָחִיו… (and he brought back all the goods, and also Lot his brother and his goods he brought back — Gen 14:16) |
| bread_and_wine | status | וּמַלְכִּי צֶדֶק מֶלֶךְ שָׁלֵם הוֹצִיא לֶחֶם וָיָיִן וְהוּא… (and Melchizedek king of Salem brought out bread and wine, and he was priest of God Most High — Gen 14:18) |
| blessed_by_the_priest | status | וַֽיְבָרְכֵהוּ וַיֹּאמַר בָּרוּךְ אַבְרָם לְאֵל עֶלְיוֹן (and he blessed him and said: blessed be Abram of God Most High — Gen 14:19) |
| priesthood_removed | status | וּבָרוּךְ אֵל עֶלְיוֹן (and blessed be God Most High — Gen 14:20) |
| tithe_given | transfer | וַיִּתֶּן לוֹ מַעֲשֵׂר מִכֹּֽל (and he gave him a tenth of all — Gen 14:20) |
| sworn_to_take_nothing | status | הֲרִימֹתִי יָדִי אֶל יְהוָה (I have lifted my hand to the LORD — Gen 14:22) |
| portion_reserved | status | עָנֵר אֶשְׁכֹּל וּמַמְרֵא הֵם יִקְחוּ חֶלְקָֽם (Aner, Eshcol and Mamre, let them take their portion — Gen 14:24) |
| shield_promised | heaven | אָנֹכִי מָגֵן לָךְ שְׂכָרְךָ הַרְבֵּה מְאֹֽד (I am a shield to you, your reward is very great — Gen 15:1) |
| heir_from_the_loins | heaven | לֹא יִֽירָשְׁךָ זֶה כִּי אִם אֲשֶׁר יֵצֵא מִמֵּעֶיךָ הוּא… (this one shall not be your heir, but he who shall come out of your own loins shall be your heir — Gen 15:4) |
| seed_as_stars | heaven | הַבֶּט נָא הַשָּׁמַיְמָה וּסְפֹר הַכּוֹכָבִים (look now toward the heavens and count the stars — Gen 15:5) |
| reckoned_righteousness | status | וְהֶאֱמִן בַּֽיהוָה וַיַּחְשְׁבֶהָ לּוֹ צְדָקָֽה (and he believed in the LORD, and He reckoned it to him as righteousness — Gen 15:6) |
| brought_out_of_ur | status | אֲנִי יְהוָה אֲשֶׁר הוֹצֵאתִיךָ מֵאוּר כַּשְׂדִּים (I am the LORD who brought you out of Ur of the Chaldeans — Gen 15:7) |
| pieces_owed | debit | קְחָה לִי עֶגְלָה מְשֻׁלֶּשֶׁת וְעֵז מְשֻׁלֶּשֶׁת וְאַיִל… (take Me a three‑year‑old heifer, a three‑year‑old she‑goat, a three‑year‑old ram, a turtledove and a young pigeon — Gen 15:9) |
| pieces_cut | status | וַיְבַתֵּר אֹתָם בַּתָּוֶךְ (and cut them in the middle — Gen 15:10) |
| dread_and_darkness | status | וְהִנֵּה אֵימָה חֲשֵׁכָה גְדֹלָה נֹפֶלֶת עָלָֽיו (and behold, a dread of great darkness fell on him — Gen 15:12) |
| seed_to_serve_four_hundred | heaven | וַעֲבָדוּם וְעִנּוּ אֹתָם אַרְבַּע מֵאוֹת שָׁנָֽה (and they shall serve them, and they shall afflict them four hundred years — Gen 15:13) |
| nation_to_be_judged | heaven | וְגַם אֶת הַגּוֹי אֲשֶׁר יַעֲבֹדוּ דָּן אָנֹכִי (and also that nation whom they shall serve I will judge — Gen 15:14) |
| to_go_out_with_substance | heaven | וְאַחֲרֵי כֵן יֵצְאוּ בִּרְכֻשׁ גָּדֽוֹל (and afterward they shall go out with great substance — Gen 15:14) |
| buried_in_peace | heaven | תִּקָּבֵר בְּשֵׂיבָה טוֹבָֽה (you shall be buried in a good old age — Gen 15:15) |
| fourth_generation_return | heaven | וְדוֹר רְבִיעִי יָשׁוּבוּ הֵנָּה (and in the fourth generation they shall return here — Gen 15:16) |
| amorite_not_full | status | כִּי לֹא שָׁלֵם עֲוֺן הָאֱמֹרִי עַד הֵֽנָּה (for the iniquity of the Amorite is not yet full — Gen 15:16) |
| passed_between_the_pieces | status | וְהִנֵּה תַנּוּר עָשָׁן וְלַפִּיד אֵשׁ אֲשֶׁר עָבַר בֵּין… (and behold, a smoking furnace and a torch of fire that passed between these pieces — Gen 15:17) |
| ten_years_childless | status | מִקֵּץ עֶשֶׂר שָׁנִים לְשֶׁבֶת אַבְרָם בְּאֶרֶץ כְּנָעַן (at the end of ten years of Abram's dwelling in the land of Canaan — Gen 16:3) |
| conceived | status | וַיָּבֹא אֶל הָגָר וַתַּהַר (and he went in to Hagar, and she conceived — Gen 16:4) |
| mistress_despised | status | וַתֵּקַל גְּבִרְתָּהּ בְּעֵינֶֽיהָ (her mistress was despised in her eyes — Gen 16:4) |
| judgment_invoked | heaven | יִשְׁפֹּט יְהוָה בֵּינִי וּבֵינֶֽיׄךָ (the LORD judge between me and you — Gen 16:5) |
| afflicted | body | וַתְּעַנֶּהָ שָׂרַי וַתִּבְרַח מִפָּנֶֽיהָ (and Sarai afflicted her, and she fled from before her — Gen 16:6) |
| fled_from_the_mistress | status | מִפְּנֵי שָׂרַי גְּבִרְתִּי אָנֹכִי בֹּרַֽחַת (from before Sarai my mistress I am fleeing — Gen 16:8) |
| return_owed | debit | שׁוּבִי אֶל גְּבִרְתֵּךְ וְהִתְעַנִּי תַּחַת יָדֶֽיהָ (return to your mistress and submit yourself under her hands — Gen 16:9) |
| seed_multiplied | heaven | הַרְבָּה אַרְבֶּה אֶת זַרְעֵךְ וְלֹא יִסָּפֵר מֵרֹֽב (I will greatly multiply your seed, that it shall not be counted for multitude — Gen 16:10) |
| ishmael_announced | heaven | הִנָּךְ הָרָה וְיֹלַדְתְּ בֵּן וְקָרָאת שְׁמוֹ יִשְׁמָעֵאל (behold, you are with child and shall bear a son, and you shall call his name Ishmael — Gen 16:11) |
| wild_ass_of_a_man | status | וְהוּא יִהְיֶה פֶּרֶא אָדָם (and he shall be a wild ass of a man — Gen 16:12) |
| visitors_received | status | וַיָּרָץ לִקְרָאתָם מִפֶּתַח הָאֹהֶל וַיִּשְׁתַּחוּ אָֽרְצָה (and he ran to meet them from the tent door and bowed to the earth — Gen 18:2) |
| son_promised_at_the_season | heaven | שׁוֹב אָשׁוּב אֵלֶיךָ כָּעֵת חַיָּה וְהִנֵּה בֵן לְשָׂרָה… (I will surely return to you at this living season, and behold, a son for Sarah your wife — Gen 18:10) |
| laughed_within | status | וַתִּצְחַק שָׂרָה בְּקִרְבָּהּ לֵאמֹר (and Sarah laughed within herself, saying — Gen 18:12) |
| laugh_denied | status | וַתְּכַחֵשׁ שָׂרָה לֵאמֹר לֹא צָחַקְתִּי כִּי יָרֵאָה… (and Sarah denied, saying: I did not laugh, for she was afraid, and He said: no, but you did laugh — Gen 18:15) |
| house_charged | status | וְשָֽׁמְרוּ דֶּרֶךְ יְהוָה לַעֲשׂוֹת צְדָקָה וּמִשְׁפָּט (and they will keep the way of the LORD to do righteousness and justice — Gen 18:19) |
| outcry_to_be_seen | heaven | אֵֽרֲדָה נָּא וְאֶרְאֶה (I will go down now and see — Gen 18:21) |
| stood_before_the_lord | status | וְאַבְרָהָם עוֹדֶנּוּ עֹמֵד לִפְנֵי יְהוָֽה (and Abraham was still standing before the LORD — Gen 18:22) |
| righteous_count_pleaded | status | אוּלַי יֵשׁ חֲמִשִּׁים צַדִּיקִם בְּתוֹךְ הָעִיר (perhaps there are fifty righteous within the city — Gen 18:24) |
| spared_for_the_ten | heaven | לֹא אַשְׁחִית בַּעֲבוּר הָעֲשָׂרָֽה (I will not destroy it for the sake of the ten — Gen 18:32) |
| angels_lodged | status | וַיִּפְצַר בָּם מְאֹד וַיָּסֻרוּ אֵלָיו וַיָּבֹאוּ אֶל… (and he urged them greatly, and they turned in to him and came into his house — Gen 19:3) |
| matzot_made | status | וּמַצּוֹת אָפָה וַיֹּאכֵֽלוּ (and baked unleavened bread, and they ate — Gen 19:3) |
| house_surrounded | status | וְאַנְשֵׁי הָעִיר אַנְשֵׁי סְדֹם נָסַבּוּ עַל הַבַּיִת (the men of the city, the men of Sodom, surrounded the house — Gen 19:4) |
| daughters_offered | status | הִנֵּה נָא לִי שְׁתֵּי בָנוֹת אֲשֶׁר לֹֽא יָדְעוּ אִישׁ (behold now, I have two daughters who have not known a man — Gen 19:8) |
| struck_with_blindness | body | הִכּוּ בַּסַּנְוֵרִים מִקָּטֹן וְעַד גָּדוֹל (they struck with blindness, from small to great — Gen 19:11) |
| evacuation_owed | debit | הוֹצֵא מִן הַמָּקֽוֹם (bring out of the place — Gen 19:12) |
| mocked | status | וַיְהִי כִמְצַחֵק בְּעֵינֵי חֲתָנָֽיו (and he was as one jesting in the eyes of his sons‑in‑law — Gen 19:14) |
| lingered | status | וַֽיִּתְמַהְמָהּ (and he lingered — Gen 19:16) |
| led_out_of_sodom | transfer | וַיַּחֲזִקוּ הָאֲנָשִׁים בְּיָדוֹ וּבְיַד אִשְׁתּוֹ וּבְיַד… (and the men seized his hand and his wife's hand and the hand of his two daughters — Gen 19:16) |
| looking_back_barred | block | הִמָּלֵט עַל נַפְשֶׁךָ אַל תַּבִּיט אַחֲרֶיךָ וְאַֽל… (escape for your life, do not look behind you, and do not stand anywhere in the plain — Gen 19:17) |
| zoar_spared | status | לְבִלְתִּי הָפְכִּי אֶת הָעִיר אֲשֶׁר דִּבַּֽרְתָּ (not to overthrow the city of which you have spoken — Gen 19:21) |
| overthrown | destroy | וַֽיהוָה הִמְטִיר עַל סְדֹם וְעַל עֲמֹרָה גָּפְרִית וָאֵשׁ (and the LORD rained on Sodom and on Gomorrah brimstone and fire — Gen 19:24) |
| pillar_of_salt | status | וַתַּבֵּט אִשְׁתּוֹ מֵאַחֲרָיו וַתְּהִי נְצִיב מֶֽלַח (and his wife looked back from behind him, and she became a pillar of salt — Gen 19:26) |
| morning_prayer_founded | status | וַיַּשְׁכֵּם אַבְרָהָם בַּבֹּקֶר אֶל הַמָּקוֹם אֲשֶׁר עָמַד… (and Abraham rose early in the morning to the place where he had stood before the LORD — Gen 19:27) |
| cave_dwelt | status | וַיֵּשֶׁב בַּמְּעָרָה הוּא וּשְׁתֵּי בְנֹתָֽיו (and he dwelt in the cave, he and his two daughters — Gen 19:30) |
| made_drunk | status | וַתַּשְׁקֶיןָ אֶת אֲבִיהֶן יַיִן בַּלַּיְלָה הוּא (and they made their father drink wine that night — Gen 19:33) |
| daughters_conceived | status | וַֽתַּהֲרֶיןָ שְׁתֵּי בְנֽוֹת לוֹט מֵאֲבִיהֶֽן (and the two daughters of Lot conceived by their father — Gen 19:36) |
| taken_by_the_king | body | וַיִּשְׁלַח אֲבִימֶלֶךְ מֶלֶךְ גְּרָר וַיִּקַּח אֶת שָׂרָֽה (and Abimelech king of Gerar sent and took Sarah — Gen 20:2) |
| death_decreed_over_the_woman | heaven | הִנְּךָ מֵת עַל הָאִשָּׁה אֲשֶׁר לָקַחְתָּ וְהִוא בְּעֻלַת… (behold, you are a dead man because of the woman you have taken, for she is a married woman — Gen 20:3) |
| integrity_pleaded | status | בְּתָם לְבָבִי וּבְנִקְיֹן כַּפַּי עָשִׂיתִי זֹֽאת (in the integrity of my heart and the cleanness of my hands I did this — Gen 20:5) |
| withheld_from_sin | status | וָאֶחְשֹׂךְ גַּם אָנֹכִי אֽוֹתְךָ מֵחֲטוֹ לִי (I also withheld you from sinning against Me — Gen 20:6) |
| prophet_declared | status | כִּֽי נָבִיא הוּא וְיִתְפַּלֵּל בַּֽעַדְךָ וֶֽחְיֵה (for he is a prophet, and he will pray for you, and you shall live — Gen 20:7) |
| servants_feared | status | וַיִּֽירְאוּ הָאֲנָשִׁים מְאֹֽד (and the men feared greatly — Gen 20:8) |
| great_sin_charged | status | כִּֽי הֵבֵאתָ עָלַי וְעַל מַמְלַכְתִּי חֲטָאָה גְדֹלָה (that you have brought on me and on my kingdom a great sin — Gen 20:9) |
| fear_of_god_doubted | status | רַק אֵין יִרְאַת אֱלֹהִים בַּמָּקוֹם הַזֶּה (surely there is no fear of God in this place — Gen 20:11) |
| half_sister_claimed | status | וְגַם אָמְנָה אֲחֹתִי בַת אָבִי הִוא אַךְ לֹא בַת אִמִּי (and indeed she is my sister, the daughter of my father but not the daughter of my mother — Gen 20:12) |
| restored_with_gifts | transfer | וַיִּתֵּן לְאַבְרָהָם וַיָּשֶׁב לוֹ אֵת שָׂרָה אִשְׁתּֽוֹ (and gave to Abraham, and returned him Sarah his wife — Gen 20:14) |
| dwelling_granted | status | הִנֵּה אַרְצִי לְפָנֶיךָ בַּטּוֹב בְּעֵינֶיךָ שֵֽׁב (behold, my land is before you, dwell where it is good in your eyes — Gen 20:15) |
| thousand_silver_covering | transfer | הִנֵּה נָתַתִּי אֶלֶף כֶּסֶף לְאָחִיךְ הִנֵּה הוּא לָךְ… (behold, I have given a thousand pieces of silver to your brother, behold, it is for you a covering of eyes — Gen 20:16) |
| prayed_for_abimelech | status | וַיִּתְפַּלֵּל אַבְרָהָם אֶל הָאֱלֹהִים וַיִּרְפָּא… (and Abraham prayed to God, and God healed Abimelech — Gen 20:17) |
| healed | status | וַיִּרְפָּא אֱלֹהִים אֶת אֲבִימֶלֶךְ וְאֶת אִשְׁתּוֹ… (and God healed Abimelech and his wife and his maidservants, and they bore — Gen 20:17) |
| wombs_shut | status | כִּֽי עָצֹר עָצַר יְהוָה בְּעַד כָּל רֶחֶם לְבֵית… (for the LORD had fast shut every womb of the house of Abimelech — Gen 20:18) |
| tried | heaven | וְהָאֱלֹהִים נִסָּה אֶת אַבְרָהָם (that God tested Abraham — Gen 22:1) |
| offering_of_the_son_owed | debit | קַח נָא אֶת בִּנְךָ אֶת יְחִֽידְךָ אֲשֶׁר אָהַבְתָּ אֶת… (take now your son, your only one, whom you love, Isaac — Gen 22:2) |
| went_to_moriah | status | וַיַּשְׁכֵּם אַבְרָהָם בַּבֹּקֶר וַֽיַּחֲבֹשׁ אֶת חֲמֹרוֹ (and Abraham rose early in the morning and saddled his donkey — Gen 22:3) |
| place_seen_on_the_third_day | status | בַּיּוֹם הַשְּׁלִישִׁי וַיִּשָּׂא אַבְרָהָם אֶת עֵינָיו… (on the third day Abraham lifted his eyes and saw the place from afar — Gen 22:4) |
| lads_left | status | שְׁבוּ לָכֶם פֹּה עִֽם הַחֲמוֹר (stay here with the donkey — Gen 22:5) |
| wood_laid | status | וַיִּקַּח אַבְרָהָם אֶת עֲצֵי הָעֹלָה וַיָּשֶׂם עַל יִצְחָק… (and Abraham took the wood of the burnt offering and laid it on Isaac his son — Gen 22:6) |
| lamb_asked | status | וְאַיֵּה הַשֶּׂה לְעֹלָֽה (but where is the lamb for the burnt offering — Gen 22:7) |
| bound_on_the_altar | body | וַֽיַּעֲקֹד אֶת יִצְחָק בְּנוֹ וַיָּשֶׂם אֹתוֹ עַל… (and bound Isaac his son and set him on the altar — Gen 22:9) |
| knife_taken | status | וַיִּשְׁלַח אַבְרָהָם אֶת יָדוֹ וַיִּקַּח אֶת הַֽמַּאֲכֶלֶת… (and Abraham sent his hand and took the knife to slaughter his son — Gen 22:10) |
| hand_stayed | status | אַל תִּשְׁלַח יָֽדְךָ אֶל הַנַּעַר וְאַל תַּעַשׂ לוֹ… (do not send your hand against the lad, and do nothing to him — Gen 22:12) |
| god_fearing_known | status | כִּי עַתָּה יָדַעְתִּי כִּֽי יְרֵא אֱלֹהִים אַתָּה (for now I know that you fear God — Gen 22:12) |
| ram_caught | status | וְהִנֵּה אַיִל אַחַר נֶאֱחַז בַּסְּבַךְ בְּקַרְנָיו (and behold, a ram behind, caught in the thicket by its horns — Gen 22:13) |
| gate_of_enemies_promised | heaven | וְיִרַשׁ זַרְעֲךָ אֵת שַׁעַר אֹיְבָֽיו (and your seed shall possess the gate of its enemies — Gen 22:17) |
| sworn_by_himself | status | בִּי נִשְׁבַּעְתִּי נְאֻם יְהוָה (by Myself I have sworn, says the LORD — Gen 22:16) |
| births_told | status | הִנֵּה יָלְדָה מִלְכָּה גַם הִוא בָּנִים לְנָחוֹר אָחִֽיךָ (behold, Milcah, she also has borne sons to Nahor your brother — Gen 22:20) |
| all_given_to_isaac | transfer | וַיִּתֵּן אַבְרָהָם אֶת כָּל אֲשֶׁר לוֹ לְיִצְחָֽק (and Abraham gave all that he had to Isaac — Gen 25:5) |
| died_in_good_old_age | status | וַיָּמָת אַבְרָהָם בְּשֵׂיבָה טוֹבָה זָקֵן וְשָׂבֵעַ (and Abraham died in a good old age, old and full — Gen 25:8) |
| blessed_by_the_lord | status | וַיְבָרֶךְ אֱלֹהִים אֶת יִצְחָק בְּנוֹ (God blessed Isaac his son — Gen 25:11) |
| twelve_princes | status | שְׁנֵים עָשָׂר נְשִׂיאִם לְאֻמֹּתָֽם (twelve princes by their nations — Gen 25:16) |
| fell_before_his_brothers | status | עַל פְּנֵי כָל אֶחָיו נָפָֽל (before all his brothers he fell — Gen 25:18) |
| prayed_for_the_wife | status | וַיֶּעְתַּר יִצְחָק לַֽיהוָה לְנֹכַח אִשְׁתּוֹ כִּי עֲקָרָה… (and Isaac entreated the LORD opposite his wife, for she was barren — Gen 25:21) |
| struggled_in_the_womb | status | וַיִּתְרֹֽצֲצוּ הַבָּנִים בְּקִרְבָּהּ (and the children struggled within her — Gen 25:22) |
| inquired_of_the_lord | status | וַתֵּלֶךְ לִדְרֹשׁ אֶת יְהוָֽה (and she went to inquire of the LORD — Gen 25:22) |
| two_nations_in_the_womb | heaven | שְׁנֵי גיים בְּבִטְנֵךְ (two nations are in your womb — Gen 25:23) |
| elder_to_serve_the_younger | heaven | וְרַב יַעֲבֹד צָעִֽיר (and the elder shall serve the younger — Gen 25:23) |
| heel_held | status | וְיָדוֹ אֹחֶזֶת בַּעֲקֵב עֵשָׂו וַיִּקְרָא שְׁמוֹ יַעֲקֹב (and his hand was holding Esau's heel, and he called his name Jacob — Gen 25:26) |
| hunter_of_the_field | status | וַיְהִי עֵשָׂו אִישׁ יֹדֵעַ צַיִד אִישׁ שָׂדֶה (and Esau was a man who knew hunting, a man of the field — Gen 25:27) |
| dweller_in_tents | status | וְיַעֲקֹב אִישׁ תָּם יֹשֵׁב אֹהָלִֽים (and Jacob was a whole man, dwelling in tents — Gen 25:27) |
| loved_by_the_father | status | וַיֶּאֱהַב יִצְחָק אֶת עֵשָׂו כִּי צַיִד בְּפִיו (and Isaac loved Esau, for game was in his mouth — Gen 25:28) |
| loved_by_the_mother | status | וְרִבְקָה אֹהֶבֶת אֶֽת יַעֲקֹֽב (and Rebekah loved Jacob — Gen 25:28) |
| stew_boiled | status | וַיָּזֶד יַעֲקֹב נָזִיד (and Jacob boiled a stew — Gen 25:29) |
| came_in_weary | status | וַיָּבֹא עֵשָׂו מִן הַשָּׂדֶה וְהוּא עָיֵֽף (and Esau came in from the field, and he was weary — Gen 25:29) |
| gulp_demanded | status | הַלְעִיטֵנִי נָא מִן הָאָדֹם הָאָדֹם הַזֶּה (let me gulp, please, of this red, this red — Gen 25:30) |
| sale_demanded | status | מִכְרָה כַיּוֹם אֶת בְּכֹֽרָתְךָ לִֽי (sell me as of this day your birthright — Gen 25:31) |
| birthright_dismissed | status | הִנֵּה אָנֹכִי הוֹלֵךְ לָמוּת וְלָמָּה זֶּה לִי בְּכֹרָֽה (behold, I am going to die, and what is this birthright to me? — Gen 25:32) |
| oath_sworn | status | הִשָּׁבְעָה לִּי כַּיּוֹם וַיִּשָּׁבַע לוֹ (swear to me as of this day, and he swore to him — Gen 25:33) |
| bread_and_lentils_given | transfer | וְיַעֲקֹב נָתַן לְעֵשָׂו לֶחֶם וּנְזִיד עֲדָשִׁים (and Jacob gave Esau bread and a stew of lentils — Gen 25:34) |
| birthright_despised | status | וַיִּבֶז עֵשָׂו אֶת הַבְּכֹרָֽה (and Esau despised the birthright — Gen 25:34) |
| descent_to_egypt_barred | block | אַל תֵּרֵד מִצְרָיְמָה שְׁכֹן בָּאָרֶץ אֲשֶׁר אֹמַר אֵלֶֽיךָ (do not go down to Egypt, dwell in the land which I tell you — Gen 26:2) |
| sojourn_commanded | status | גּוּר בָּאָרֶץ הַזֹּאת וְאֶֽהְיֶה עִמְּךָ וַאֲבָרְכֶךָּ (sojourn in this land, and I will be with you and bless you — Gen 26:3) |
| oath_to_abraham_upheld | status | וַהֲקִֽמֹתִי אֶת הַשְּׁבֻעָה אֲשֶׁר נִשְׁבַּעְתִּי… (and I will establish the oath which I swore to Abraham your father — Gen 26:3) |
| charge_kept | status | וַיִּשְׁמֹר מִשְׁמַרְתִּי מִצְוֺתַי חֻקּוֹתַי וְתוֹרֹתָֽי (and kept My charge, My commandments, My statutes and My teachings — Gen 26:5) |
| seen_sporting | status | וְהִנֵּה יִצְחָק מְצַחֵק אֵת רִבְקָה אִשְׁתּֽוֹ (and behold, Isaac was sporting with Rebekah his wife — Gen 26:8) |
| wife_acknowledged | status | אַךְ הִנֵּה אִשְׁתְּךָ הִוא וְאֵיךְ אָמַרְתָּ אֲחֹתִי הִוא (behold, surely she is your wife, and how did you say: she is my sister? — Gen 26:9) |
| hundredfold_found | status | וַיִּמְצָא בַּשָּׁנָה הַהִוא מֵאָה שְׁעָרִים וַֽיְבָרֲכֵהוּ… (and found in that year a hundredfold, and the LORD blessed him — Gen 26:12) |
| grew_very_great | status | וַיִּגְדַּל הָאִישׁ וַיֵּלֶךְ הָלוֹךְ וְגָדֵל עַד כִּֽי… (and the man grew great, and went on growing until he was very great — Gen 26:13) |
| envied | status | וַיְקַנְאוּ אֹתוֹ פְּלִשְׁתִּֽים (and the Philistines envied him — Gen 26:14) |
| wells_stopped | status | סִתְּמוּם פְּלִשְׁתִּים וַיְמַלְאוּם עָפָֽר (the Philistines stopped them and filled them with earth — Gen 26:15) |
| living_water_found | status | וַיִּמְצְאוּ שָׁם בְּאֵר מַיִם חַיִּֽים (and found there a well of living water — Gen 26:19) |
| quarreled_over | status | וַיָּרִיבוּ רֹעֵי גְרָר עִם רֹעֵי יִצְחָק לֵאמֹר לָנוּ… (and the herdsmen of Gerar quarreled with Isaac's herdsmen, saying: the water is ours — Gen 26:20) |
| room_made | status | כִּֽי עַתָּה הִרְחִיב יְהוָה לָנוּ וּפָרִינוּ בָאָֽרֶץ (for now the LORD has made room for us, and we shall be fruitful in the land — Gen 26:22) |
| fear_not_promised | heaven | אַל תִּירָא כִּֽי אִתְּךָ אָנֹכִי (do not fear, for I am with you — Gen 26:24) |
| well_dug | status | וַיִּכְרוּ שָׁם עַבְדֵי יִצְחָק בְּאֵֽר (and Isaac's servants dug a well there — Gen 26:25) |
| covenant_proposed | status | תְּהִי נָא אָלָה בֵּינוֹתֵינוּ (let there be an oath between us — Gen 26:28) |
| feast_made | status | וַיַּעַשׂ לָהֶם מִשְׁתֶּה וַיֹּאכְלוּ וַיִּשְׁתּֽוּ (and he made them a feast, and they ate and drank — Gen 26:30) |
| covenant_between_men | status | וַיִּשָּׁבְעוּ אִישׁ לְאָחִיו (and swore each to his brother — Gen 26:31) |
| bitterness_of_spirit | status | וַתִּהְיֶיןָ מֹרַת רוּחַ לְיִצְחָק וּלְרִבְקָֽה (and they were a bitterness of spirit to Isaac and to Rebekah — Gen 26:35) |
| eyes_dim | status | וַיְהִי כִּֽי זָקֵן יִצְחָק וַתִּכְהֶיןָ עֵינָיו מֵרְאֹת (and it was, when Isaac was old, that his eyes were dim from seeing — Gen 27:1) |
| death_day_unknown | status | הִנֵּה נָא זָקַנְתִּי לֹא יָדַעְתִּי יוֹם מוֹתִֽי (behold now, I am old, I do not know the day of my death — Gen 27:2) |
| hunt_owed | debit | וַעֲשֵׂה לִי מַטְעַמִּים כַּאֲשֶׁר אָהַבְתִּי וְהָבִיאָה… (and make me delicacies as I love, and bring them to me that I may eat — Gen 27:4) |
| overheard | status | וְרִבְקָה שֹׁמַעַת בְּדַבֵּר יִצְחָק אֶל עֵשָׂו בְּנוֹ (and Rebekah was listening when Isaac spoke to Esau his son — Gen 27:5) |
| two_kids_counselled | status | וְקַֽח לִי מִשָּׁם שְׁנֵי גְּדָיֵי עִזִּים טֹבִים (and take me from there two good kids of the goats — Gen 27:9) |
| objection_hairy_smooth | status | הֵן עֵשָׂו אָחִי אִישׁ שָׂעִר וְאָנֹכִי אִישׁ חָלָֽק (behold, Esau my brother is a hairy man and I am a smooth man — Gen 27:11) |
| curse_taken_upon_herself | status | עָלַי קִלְלָתְךָ בְּנִי (upon me be your curse, my son — Gen 27:13) |
| disguised_in_esaus_garments | status | וַתַּלְבֵּשׁ אֶֽת יַעֲקֹב בְּנָהּ הַקָּטָֽן (and clothed Jacob her younger son — Gen 27:15) |
| delicacies_brought | status | וַיָּבֹא אֶל אָבִיו וַיֹּאמֶר אָבִי (and he came to his father and said: my father — Gen 27:18) |
| identity_falsely_claimed | status | אָנֹכִי עֵשָׂו בְּכֹרֶךָ (I am Esau your firstborn — Gen 27:19) |
| not_recognized | status | הַקֹּל קוֹל יַעֲקֹב וְהַיָּדַיִם יְדֵי עֵשָֽׂו (the voice is Jacob's voice, but the hands are Esau's hands — Gen 27:22) |
| blessed_with_dew_and_fat | heaven | וְיִֽתֶּן לְךָ הָאֱלֹהִים מִטַּל הַשָּׁמַיִם וּמִשְׁמַנֵּי… (and may God give you of the dew of heaven and of the fat places of the earth, and abundance of grain and new wine — Gen 27:28) |
| peoples_to_serve | heaven | יַֽעַבְדוּךָ עַמִּים וישתחו לְךָ לְאֻמִּים (may peoples serve you and nations bow to you — Gen 27:29) |
| blessing_ratified | status | גַּם בָּרוּךְ יִהְיֶֽה (indeed, he shall be blessed — Gen 27:33) |
| trembled | status | וַיֶּחֱרַד יִצְחָק חֲרָדָה גְּדֹלָה עַד מְאֹד (and Isaac trembled a very great trembling — Gen 27:33) |
| great_and_bitter_cry | status | וַיִּצְעַק צְעָקָה גְּדֹלָה וּמָרָה עַד מְאֹד (he cried a great and very bitter cry — Gen 27:34) |
| supplanted_twice | status | וַֽיַּעְקְבֵנִי זֶה פַעֲמַיִם אֶת בְּכֹרָתִי לָקָח וְהִנֵּה… (and he has supplanted me these two times: my birthright he took, and behold, now he has taken my blessing — Gen 27:36) |
| master_made | status | הֵן גְּבִיר שַׂמְתִּיו לָךְ (behold, I have made him master over you — Gen 27:37) |
| blessed_by_the_sword | heaven | וְעַל חַרְבְּךָ תִֽחְיֶה וְאֶת אָחִיךָ תַּעֲבֹד (and by your sword you shall live, and your brother you shall serve — Gen 27:40) |
| grudge_held | status | וַיִּשְׂטֹם עֵשָׂו אֶֽת יַעֲקֹב (and Esau bore a grudge against Jacob — Gen 27:41) |
| kill_intent_after_the_mourning | heaven | יִקְרְבוּ יְמֵי אֵבֶל אָבִי וְאַֽהַרְגָה אֶת יַעֲקֹב אָחִֽי (the days of mourning for my father draw near, and I will kill Jacob my brother — Gen 27:41) |
| flight_owed | debit | וְקוּם בְּרַח לְךָ אֶל לָבָן אָחִי חָרָֽנָה (arise, flee for yourself to Laban my brother, to Haran — Gen 27:43) |
| few_days_promised | heaven | וְשָׁלַחְתִּי וּלְקַחְתִּיךָ מִשָּׁם (then I will send and take you from there — Gen 27:45) |
| loathing_stated | status | קַצְתִּי בְחַיַּי מִפְּנֵי בְּנוֹת חֵת (I loathe my life because of the daughters of Heth — Gen 27:46) |
| canaanite_wife_barred | block | לֹֽא תִקַּח אִשָּׁה מִבְּנוֹת כְּנָֽעַן (you shall not take a wife from the daughters of Canaan — Gen 28:1) |
| wife_from_paddan_owed | debit | וְקַח לְךָ מִשָּׁם אִשָּׁה מִבְּנוֹת לָבָן אֲחִי אִמֶּֽךָ (and take yourself from there a wife from the daughters of Laban your mother's brother — Gen 28:2) |
| blessing_of_abraham_given | heaven | וְיִֽתֶּן לְךָ אֶת בִּרְכַּת אַבְרָהָם לְךָ וּלְזַרְעֲךָ… (and may He give you the blessing of Abraham, to you and to your seed with you — Gen 28:4) |
| esau_saw_the_command | status | וַיַּרְא עֵשָׂו כִּי רָעוֹת בְּנוֹת כְּנָעַן בְּעֵינֵי… (and Esau saw that the daughters of Canaan were evil in the eyes of Isaac his father — Gen 28:8) |
| sun_set_at_the_place | status | וַיִּפְגַּע בַּמָּקוֹם וַיָּלֶן שָׁם כִּי בָא הַשֶּׁמֶשׁ (and he lit upon the place and lodged there, for the sun had set — Gen 28:11) |
| stone_pillow | status | וַיִּקַּח מֵאַבְנֵי הַמָּקוֹם וַיָּשֶׂם מְרַֽאֲשֹׁתָיו (and he took of the stones of the place and set them at his head — Gen 28:11) |
| ladder_dreamed | status | וַֽיַּחֲלֹם וְהִנֵּה סֻלָּם מֻצָּב אַרְצָה וְרֹאשׁוֹ… (and he dreamed, and behold, a ladder set on the earth, and its top reached to heaven — Gen 28:12) |
| with_you_promised | heaven | וְהִנֵּה אָנֹכִי עִמָּךְ וּשְׁמַרְתִּיךָ בְּכֹל אֲשֶׁר… (and behold, I am with you, and I will keep you wherever you go — Gen 28:15) |
| return_promised | heaven | וַהֲשִׁבֹתִיךָ אֶל הָאֲדָמָה הַזֹּאת (and I will bring you back to this ground — Gen 28:15) |
| house_of_god_recognized | status | אָכֵן יֵשׁ יְהוָה בַּמָּקוֹם הַזֶּה וְאָנֹכִי לֹא… (surely the LORD is in this place, and I did not know — Gen 28:16) |
| pillar_anointed | status | וַיָּשֶׂם אֹתָהּ מַצֵּבָה וַיִּצֹק שֶׁמֶן עַל רֹאשָֽׁהּ (and set it as a pillar, and poured oil on its top — Gen 28:18) |
| vow_of_bethel | debit | וַיִּדַּר יַעֲקֹב נֶדֶר לֵאמֹר אִם יִהְיֶה אֱלֹהִים עִמָּדִי (and Jacob vowed a vow, saying: if God will be with me — Gen 28:20) |
| tithe_vowed | debit | וְכֹל אֲשֶׁר תִּתֶּן לִי עַשֵּׂר אֲעַשְּׂרֶנּוּ לָֽךְ (and all that You give me I will surely tithe to You — Gen 28:22) |
| well_with_the_stone | status | וְהָאֶבֶן גְּדֹלָה עַל פִּי הַבְּאֵֽר (and the stone was great on the mouth of the well — Gen 29:2) |
| shepherds_questioned | status | וַיֹּאמֶר לָהֶם יַעֲקֹב אַחַי מֵאַיִן אַתֶּם (and Jacob said to them: my brothers, from where are you? — Gen 29:4) |
| shepherds_rebuked | status | הֵן עוֹד הַיּוֹם גָּדוֹל לֹא עֵת הֵאָסֵף הַמִּקְנֶה (behold, the day is still great, it is not the time for the cattle to be gathered — Gen 29:7) |
| stone_rolled_alone | status | וַיִּגַּשׁ יַעֲקֹב וַיָּגֶל אֶת הָאֶבֶן מֵעַל פִּי הַבְּאֵר (and Jacob drew near and rolled the stone from the mouth of the well — Gen 29:10) |
| kissed_and_wept | status | וַיִּשַּׁק יַעֲקֹב לְרָחֵל וַיִּשָּׂא אֶת קֹלוֹ וַיֵּֽבְךְּ (and Jacob kissed Rachel, and lifted his voice and wept — Gen 29:11) |
| kin_told | status | וַתָּרָץ וַתַּגֵּד לְאָבִֽיהָ (and she ran and told her father — Gen 29:12) |
| embraced_and_housed | status | וַיָּרָץ לִקְרָאתוֹ וַיְחַבֶּק לוֹ וַיְנַשֶּׁק לוֹ… (that he ran to meet him and embraced him and kissed him and brought him to his house — Gen 29:13) |
| bone_and_flesh | status | אַךְ עַצְמִי וּבְשָׂרִי אָתָּה (surely you are my bone and my flesh — Gen 29:14) |
| month_dwelt | status | וַיֵּשֶׁב עִמּוֹ חֹדֶשׁ יָמִֽים (and he dwelt with him a month of days — Gen 29:14) |
| wage_asked | status | הַגִּידָה לִּי מַה מַּשְׂכֻּרְתֶּֽךָ (tell me, what is your wage? — Gen 29:15) |
| two_daughters | status | וּלְלָבָן שְׁתֵּי בָנוֹת (and Laban had two daughters — Gen 29:16) |
| loved_rachel | status | וַיֶּאֱהַב יַעֲקֹב אֶת רָחֵל (and Jacob loved Rachel — Gen 29:18) |
| seven_years_owed | debit | אֶֽעֱבָדְךָ שֶׁבַע שָׁנִים בְּרָחֵל בִּתְּךָ הַקְּטַנָּֽה (I will serve you seven years for Rachel your younger daughter — Gen 29:18) |
| seven_years_service | timer | וַיַּעֲבֹד יַעֲקֹב בְּרָחֵל שֶׁבַע שָׁנִים וַיִּהְיוּ… (and Jacob served seven years for Rachel, and they were in his eyes as a few days — Gen 29:20) |
| contract_accepted | status | טוֹב תִּתִּי אֹתָהּ לָךְ מִתִּתִּי אֹתָהּ לְאִישׁ אַחֵר… (better that I give her to you than that I give her to another man, dwell with me — Gen 29:19) |
| wife_demanded | status | הָבָה אֶת אִשְׁתִּי כִּי מָלְאוּ יָמָי (give my wife, for my days are fulfilled — Gen 29:21) |
| bride_switched | status | וַיְהִי בַבֹּקֶר וְהִנֵּה הִוא לֵאָה (and it was in the morning, and behold, she was Leah — Gen 29:25) |
| maid_given | transfer | וַיִּתֵּן לָבָן לָהּ אֶת זִלְפָּה שִׁפְחָתוֹ לְלֵאָה בִתּוֹ… (and Laban gave her Zilpah his maid, to Leah his daughter as a maid — Gen 29:24) |
| deceit_charged | status | וְלָמָּה רִמִּיתָֽנִי (and why have you deceived me? — Gen 29:25) |
| custom_of_the_place | status | לֹא יֵעָשֶׂה כֵן בִּמְקוֹמֵנוּ לָתֵת הַצְּעִירָה לִפְנֵי… (it is not done so in our place, to give the younger before the firstborn — Gen 29:26) |
| week_of_the_feast | timer | מַלֵּא שְׁבֻעַ זֹאת (fulfill the week of this one — Gen 29:27) |
| second_seven_owed | debit | וַיַּעֲבֹד עִמּוֹ עוֹד שֶֽׁבַע שָׁנִים אֲחֵרֽוֹת (and he served with him yet seven other years — Gen 29:30) |
| second_seven_service | timer | וַיָּבֹא גַּם אֶל רָחֵל וַיֶּאֱהַב גַּֽם אֶת רָחֵל מִלֵּאָה (and he went in also to Rachel, and loved Rachel more than Leah — Gen 29:30) |
| loved_more | status | וַיֶּאֱהַב גַּֽם אֶת רָחֵל מִלֵּאָה (and loved Rachel more than Leah — Gen 29:30) |
| hated_seen | status | וַיַּרְא יְהוָה כִּֽי שְׂנוּאָה לֵאָה (and the LORD saw that Leah was hated — Gen 29:31) |
| womb_opened | status | וַיִּפְתַּח אֶת רַחְמָהּ (and He opened her womb — Gen 29:31) |
| ceased_bearing | status | וַֽתַּעֲמֹד מִלֶּֽדֶת (and she ceased bearing — Gen 29:35) |
| envied_her_sister | status | וַתְּקַנֵּא רָחֵל בַּאֲחֹתָהּ (and Rachel envied her sister — Gen 30:1) |
| children_demanded | status | הָֽבָה לִּי בָנִים וְאִם אַיִן מֵתָה אָנֹֽכִי (give me children, and if not, I die — Gen 30:1) |
| in_gods_place_refused | status | הֲתַחַת אֱלֹהִים אָנֹכִי (am I in God's place — Gen 30:2) |
| maid_offered_as_wife | status | הִנֵּה אֲמָתִי בִלְהָה בֹּא אֵלֶיהָ (behold my maid Bilhah, go in to her — Gen 30:3) |
| mandrakes_found | status | וַיֵּלֶךְ רְאוּבֵן בִּימֵי קְצִיר חִטִּים וַיִּמְצָא… (and Reuben went in the days of the wheat harvest and found mandrakes in the field — Gen 30:14) |
| night_hired_for_mandrakes | transfer | כִּי שָׂכֹר שְׂכַרְתִּיךָ בְּדוּדָאֵי בְּנִי (for I have surely hired you with my son's mandrakes — Gen 30:16) |
| heard_by_god | status | וַיִּשְׁמַע אֱלֹהִים אֶל לֵאָה (and God heard Leah — Gen 30:17) |
| daughter_born | status | וְאַחַר יָלְדָה בַּת וַתִּקְרָא אֶת שְׁמָהּ דִּינָֽה (and afterward she bore a daughter, and called her name Dinah — Gen 30:21) |
| reproach_gathered | status | אָסַף אֱלֹהִים אֶת חֶרְפָּתִֽי (God has gathered away my reproach — Gen 30:23) |
| another_son_asked | heaven | יֹסֵף יְהוָה לִי בֵּן אַחֵֽר (may the LORD add to me another son — Gen 30:24) |
| wives_and_children_claimed | status | תְּנָה אֶת נָשַׁי וְאֶת יְלָדַי אֲשֶׁר עָבַדְתִּי אֹֽתְךָ… (give my wives and my children for whom I have served you — Gen 30:26) |
| divined_blessing | status | נִחַשְׁתִּי וַיְבָרֲכֵנִי יְהוָה בִּגְלָלֶֽךָ (I have divined that the LORD has blessed me for your sake — Gen 30:27) |
| speckled_wage_agreed | debit | הָסֵר מִשָּׁם כָּל שֶׂה נָקֹד וְטָלוּא (removing from there every speckled and spotted sheep — Gen 30:32) |
| flock_removed | status | וַיָּשֶׂם דֶּרֶךְ שְׁלֹשֶׁת יָמִים בֵּינוֹ וּבֵין יַעֲקֹב (and he set a way of three days between himself and Jacob — Gen 30:36) |
| rods_peeled | status | וַיִּֽקַּֽח לוֹ יַעֲקֹב מַקַּל לִבְנֶה לַח וְלוּז וְעֶרְמוֹן (and Jacob took himself fresh rods of poplar and almond and plane — Gen 30:37) |
| flock_bore_striped | status | וַתֵּלַדְןָ הַצֹּאן עֲקֻדִּים נְקֻדִּים וּטְלֻאִֽים (and the flock bore striped, speckled and spotted — Gen 30:39) |
| flocks_separated | status | וְהָיָה הָעֲטֻפִים לְלָבָן וְהַקְּשֻׁרִים לְיַעֲקֹֽב (so the feeble were Laban's and the stronger Jacob's — Gen 30:42) |
| broke_out_exceedingly | status | וַיִּפְרֹץ הָאִישׁ מְאֹד מְאֹד (and the man broke out exceedingly, exceedingly — Gen 30:43) |
| sons_words_heard | status | לָקַח יַעֲקֹב אֵת כָּל אֲשֶׁר לְאָבִינוּ (Jacob has taken all that was our father's — Gen 31:1) |
| god_with_me | status | וֵֽאלֹהֵי אָבִי הָיָה עִמָּדִֽי (but the God of my father has been with me — Gen 31:5) |
| strength_served | status | כִּי בְּכָל כֹּחִי עָבַדְתִּי אֶת אֲבִיכֶֽן (that with all my strength I have served your father — Gen 31:6) |
| wages_changed_ten_times | status | וַאֲבִיכֶן הֵתֶל בִּי וְהֶחֱלִף אֶת מַשְׂכֻּרְתִּי עֲשֶׂרֶת… (and your father has mocked me and changed my wages ten times — Gen 31:7) |
| wage_flip | status | אִם כֹּה יֹאמַר נְקֻדִּים יִהְיֶה שְׂכָרֶךָ וְיָלְדוּ כָל… (if he said thus: the speckled shall be your wage, then all the flock bore speckled — Gen 31:8) |
| livestock_rescued | transfer | וַיַּצֵּל אֱלֹהִים אֶת מִקְנֵה אֲבִיכֶם וַיִּתֶּן לִֽי (and God has rescued your father's livestock and given it to me — Gen 31:9) |
| he_goats_dreamed | status | וָאֶשָּׂא עֵינַי וָאֵרֶא בַּחֲלוֹם (that I lifted my eyes and saw in a dream — Gen 31:10) |
| god_of_bethel_recalled | status | אָנֹכִי הָאֵל בֵּֽית אֵל אֲשֶׁר מָשַׁחְתָּ שָּׁם מַצֵּבָה… (I am the God of Bethel, where you anointed a pillar, where you vowed to Me a vow — Gen 31:13) |
| inheritance_questioned | status | הַעוֹד לָנוּ חֵלֶק וְנַחֲלָה בְּבֵית אָבִֽינוּ (have we still a portion and an inheritance in our father's house? — Gen 31:14) |
| rose_and_loaded | status | וַיָּקָם יַעֲקֹב וַיִּשָּׂא אֶת בָּנָיו וְאֶת נָשָׁיו עַל… (and Jacob arose and lifted his sons and his wives onto the camels — Gen 31:17) |
| teraphim_stolen | transfer | וַתִּגְנֹב רָחֵל אֶת הַתְּרָפִים אֲשֶׁר לְאָבִֽיהָ (and Rachel stole the teraphim that were her father's — Gen 31:19) |
| heart_stolen | status | וַיִּגְנֹב יַעֲקֹב אֶת לֵב לָבָן הָאֲרַמִּי (and Jacob stole the heart of Laban the Aramean — Gen 31:20) |
| fled_from_laban | status | וַיִּבְרַח הוּא וְכָל אֲשֶׁר לוֹ וַיָּקָם וַיַּעֲבֹר אֶת… (and he fled, he and all that was his, and he arose and crossed the river — Gen 31:21) |
| told_on_the_third_day | status | וַיֻּגַּד לְלָבָן בַּיּוֹם הַשְּׁלִישִׁי כִּי בָרַח יַעֲקֹֽב (and it was told to Laban on the third day that Jacob had fled — Gen 31:22) |
| pursued_seven_days | status | וַיִּרְדֹּף אַחֲרָיו דֶּרֶךְ שִׁבְעַת יָמִים וַיַּדְבֵּק… (and pursued after him a seven days' journey, and overtook him in the mountain of Gilead — Gen 31:23) |
| speech_restrained | debit | הִשָּׁמֶר לְךָ פֶּן תְּדַבֵּר עִֽם יַעֲקֹב מִטּוֹב עַד רָֽע (guard yourself, lest you speak with Jacob either good or bad — Gen 31:24) |
| overtaken_at_gilead | status | וַיַּשֵּׂג לָבָן אֶֽת יַעֲקֹב (and Laban overtook Jacob — Gen 31:25) |
| charges_laid | status | וַיֹּאמֶר לָבָן לְיַעֲקֹב מֶה עָשִׂיתָ וַתִּגְנֹב אֶת… (and Laban said to Jacob: what have you done, that you stole my heart — Gen 31:26) |
| fear_answered | status | וַיַּעַן יַעֲקֹב וַיֹּאמֶר לְלָבָן כִּי יָרֵאתִי (and Jacob answered and said to Laban: because I was afraid — Gen 31:31) |
| death_oath_on_the_thief | heaven | עִם אֲשֶׁר תִּמְצָא אֶת אֱלֹהֶיךָ לֹא יִֽחְיֶה (with whomever you find your gods, he shall not live — Gen 31:32) |
| tents_searched | status | וַיְחַפֵּשׂ וְלֹא מָצָא אֶת הַתְּרָפִֽים (and he searched and did not find the teraphim — Gen 31:35) |
| quarreled_with_laban | status | וַיִּחַר לְיַעֲקֹב וַיָּרֶב בְּלָבָן (and it burned for Jacob, and he quarreled with Laban — Gen 31:36) |
| keeper_account | status | טְרֵפָה לֹא הֵבֵאתִי אֵלֶיךָ אָנֹכִי אֲחַטֶּנָּה מִיָּדִי… (a torn beast I did not bring to you, I bore its loss, from my hand you would require it, stolen by day or stolen by night — Gen 31:39) |
| torn_borne_beyond_duty | status | הָיִיתִי בַיּוֹם אֲכָלַנִי חֹרֶב וְקֶרַח בַּלָּיְלָה (I was, by day the heat consumed me and the frost by night — Gen 31:40) |
| twenty_years_served | status | עֲבַדְתִּיךָ אַרְבַּֽע עֶשְׂרֵה שָׁנָה בִּשְׁתֵּי בְנֹתֶיךָ… (I served you fourteen years for your two daughters and six years for your flock — Gen 31:41) |
| adjudicated_last_night | status | אֶת עָנְיִי וְאֶת יְגִיעַ כַּפַּי רָאָה אֱלֹהִים וַיּוֹכַח… (God has seen my affliction and the labor of my hands, and rebuked you last night — Gen 31:42) |
| all_is_mine_claimed | status | הַבָּנוֹת בְּנֹתַי וְהַבָּנִים בָּנַי וְהַצֹּאן צֹאנִי (the daughters are my daughters and the sons are my sons and the flock is my flock — Gen 31:43) |
| pillar_raised | status | וַיִּקַּח יַעֲקֹב אָבֶן וַיְרִימֶהָ מַצֵּבָֽה (and Jacob took a stone and raised it up as a pillar — Gen 31:45) |
| heap_made | status | וַיִּקְחוּ אֲבָנִים וַיַּֽעֲשׂוּ גָל וַיֹּאכְלוּ שָׁם עַל… (and they took stones and made a heap, and they ate there on the heap — Gen 31:46) |
| witness_declared | status | הַגַּל הַזֶּה עֵד בֵּינִי וּבֵינְךָ הַיּוֹם (this heap is witness between me and you today — Gen 31:48) |
| watch_between_us | heaven | יִצֶף יְהוָה בֵּינִי וּבֵינֶךָ (may the LORD watch between me and you — Gen 31:49) |
| covenant_terms | status | אִם תְּעַנֶּה אֶת בְּנֹתַי וְאִם תִּקַּח נָשִׁים עַל… (if you afflict my daughters, and if you take wives over my daughters — Gen 31:50) |
| boundary_witnessed | status | עֵד הַגַּל הַזֶּה וְעֵדָה הַמַּצֵּבָה (witness is this heap and witness the pillar — Gen 31:52) |
| sacrifice_offered | status | וַיִּזְבַּח יַעֲקֹב זֶבַח בָּהָר וַיִּקְרָא לְאֶחָיו… (and Jacob sacrificed a sacrifice on the mountain, and called his kinsmen to eat bread — Gen 31:54) |
| ate_and_lodged | status | וַיֹּאכְלוּ לֶחֶם וַיָּלִינוּ בָּהָֽר (and they ate bread and lodged on the mountain — Gen 31:54) |
| wells_redug | status | וַיָּשָׁב יִצְחָק וַיַּחְפֹּר אֶת בְּאֵרֹת הַמַּיִם (and Isaac dug again the wells of water — Gen 26:18) |
| wept | status | וַיִּשָּׂא עֵשָׂו קֹלוֹ וַיֵּֽבְךְּ (and Esau lifted his voice and wept — Gen 27:38) |
| words_told_to_rebekah | status | וַיֻּגַּד לְרִבְקָה אֶת דִּבְרֵי עֵשָׂו בְּנָהּ הַגָּדֹל (and the words of Esau her elder son were told to Rebekah — Gen 27:42) |
| righteousness_to_answer | status | וְעָֽנְתָה בִּי צִדְקָתִי בְּיוֹם מָחָר (and my righteousness shall answer for me on a day to come — Gen 30:33) |
| served_as_few_days | status | וַיִּהְיוּ בְעֵינָיו כְּיָמִים אֲחָדִים בְּאַהֲבָתוֹ אֹתָֽהּ (and they were in his eyes as a few days in his love for her — Gen 29:20) |
| service_audited | status | אַתָּה יָדַעְתָּ אֵת אֲשֶׁר עֲבַדְתִּיךָ (you know how I have served you — Gen 30:29) |
| face_changed | status | וַיַּרְא יַעֲקֹב אֶת פְּנֵי לָבָן וְהִנֵּה אֵינֶנּוּ עִמּוֹ… (and Jacob saw the face of Laban, and behold, it was not toward him as yesterday and the day before — Gen 31:2) |
| wives_summoned_to_the_field | status | וַיִּשְׁלַח יַעֲקֹב וַיִּקְרָא לְרָחֵל וּלְלֵאָה הַשָּׂדֶה… (and Jacob sent and called Rachel and Leah to the field, to his flock — Gen 31:4) |
| do_all_god_said | status | וְעַתָּה כֹּל אֲשֶׁר אָמַר אֱלֹהִים אֵלֶיךָ עֲשֵֽׂה (and now, all that God has said to you, do — Gen 31:16) |
| river_crossed | status | וַיָּקָם וַיַּעֲבֹר אֶת הַנָּהָר וַיָּשֶׂם אֶת פָּנָיו הַר… (and he arose and crossed the river, and set his face toward the mountain of Gilead — Gen 31:21) |
| tribunal_demanded | status | שִׂים כֹּה נֶגֶד אַחַי וְאַחֶיךָ וְיוֹכִיחוּ בֵּין… (set it here before my kinsmen and your kinsmen, and let them decide between the two of us — Gen 31:37) |
| return_at_the_season | timer | לַמּוֹעֵד אָשׁוּב אֵלֶיךָ כָּעֵת חַיָּה (at the set time I will return to you, at this living season — Gen 18:14) |
| camp_of_god_seen | status | מַחֲנֵה אֱלֹהִים זֶה (this is the camp of God — Gen 32:3) |
| esau_approaching | status | וְגַם הֹלֵךְ לִקְרָֽאתְךָ וְאַרְבַּע מֵאוֹת אִישׁ עִמּֽוֹ (and he is also going to meet you, and four hundred men with him — Gen 32:7) |
| two_camps_made | status | וַיִּירָא יַעֲקֹב מְאֹד וַיֵּצֶר לוֹ וַיַּחַץ אֶת הָעָם (and Jacob feared greatly and was distressed, and he divided the people — Gen 32:8) |
| deliverance_prayed | status | הַצִּילֵנִי נָא מִיַּד אָחִי מִיַּד עֵשָׂו (deliver me, I pray, from the hand of my brother, from the hand of Esau — Gen 32:12) |
| gift_sent_ahead | transfer | וַיִּקַּח מִן הַבָּא בְיָדוֹ מִנְחָה לְעֵשָׂו אָחִֽיו (and he took from what came to his hand a gift for Esau his brother — Gen 32:14) |
| thigh_dislocated | body | וַתֵּקַע כַּף יֶרֶךְ יַעֲקֹב בְּהֵֽאָבְקוֹ עִמּֽוֹ (and the socket of Jacob's thigh was dislocated in his wrestling with him — Gen 32:26) |
| blessing_demanded | status | לֹא אֲשַֽׁלֵּחֲךָ כִּי אִם בֵּרַכְתָּֽנִי (I will not let you go unless you have blessed me — Gen 32:27) |
| blessed_at_the_ford | status | לָמָּה זֶּה תִּשְׁאַל לִשְׁמִי וַיְבָרֶךְ אֹתוֹ שָֽׁם (why is it that you ask my name, and he blessed him there — Gen 32:30) |
| limping | status | וְהוּא צֹלֵעַ עַל יְרֵכֽוֹ (and he limped on his thigh — Gen 32:32) |
| children_divided | status | וְאֶת רָחֵל וְאֶת יוֹסֵף אַחֲרֹנִֽים (and Rachel and Joseph last — Gen 33:2) |
| bowed_seven_times | status | וַיִּשְׁתַּחוּ אַרְצָה שֶׁבַע פְּעָמִים (and bowed to the ground seven times — Gen 33:3) |
| gift_declined | status | יֶשׁ לִי רָב אָחִי יְהִי לְךָ אֲשֶׁר לָֽךְ (I have much, my brother, let what is yours be yours — Gen 33:9) |
| blessing_returned | transfer | קַח נָא אֶת בִּרְכָתִי אֲשֶׁר הֻבָאת לָךְ (take, please, my blessing that was brought to you — Gen 33:11) |
| seir_promised | heaven | עַד אֲשֶׁר אָבֹא אֶל אֲדֹנִי שֵׂעִֽירָה (until I come to my lord to Seir — Gen 33:14) |
| convoy_declined | status | לָמָּה זֶּה אֶמְצָא חֵן בְּעֵינֵי אֲדֹנִֽי (why so, let me find grace in the eyes of my lord — Gen 33:15) |
| booths_made | status | וּלְמִקְנֵהוּ עָשָׂה סֻכֹּת עַל כֵּן קָרָא שֵׁם הַמָּקוֹם… (and for his cattle he made booths, therefore he called the name of the place Sukkot — Gen 33:17) |
| came_whole | status | וַיָּבֹא יַעֲקֹב שָׁלֵם עִיר שְׁכֶם (and Jacob came whole to the city of Shechem — Gen 33:18) |
| violated | body | וַיִּקַּח אֹתָהּ וַיִּשְׁכַּב אֹתָהּ וַיְעַנֶּֽהָ (and he took her and lay with her and violated her — Gen 34:2) |
| defiled | status | כִּי טִמֵּא אֶת דִּינָה בִתּוֹ (that he had defiled Dinah his daughter — Gen 34:5) |
| marriage_demanded | status | קַֽח לִי אֶת הַיַּלְדָּה הַזֹּאת לְאִשָּֽׁה (take me this girl as a wife — Gen 34:4) |
| silence_kept | status | וְהֶחֱרִשׁ יַעֲקֹב עַד בֹּאָֽם (and Jacob kept silent until they came — Gen 34:5) |
| outrage_in_israel | status | כִּֽי נְבָלָה עָשָׂה בְיִשְׂרָאֵל (for he had done an outrage in Israel — Gen 34:7) |
| intermarriage_proposed | status | וְהִֽתְחַתְּנוּ אֹתָנוּ בְּנֹֽתֵיכֶם תִּתְּנוּ לָנוּ וְאֶת… (and intermarry with us, your daughters you shall give to us and our daughters you shall take for yourselves — Gen 34:9) |
| mohar_offered_unbounded | status | הַרְבּוּ עָלַי מְאֹד מֹהַר וּמַתָּן (multiply upon me exceedingly bride‑price and gift — Gen 34:12) |
| circumcision_conditioned | status | לְהִמֹּל לָכֶם כָּל זָכָֽר (to have every male circumcised — Gen 34:15) |
| terms_accepted | status | וְלֹֽא אֵחַר הַנַּעַר לַעֲשׂוֹת הַדָּבָר (and the youth did not delay to do the thing — Gen 34:19) |
| city_persuaded | status | וַיָּבֹא חֲמוֹר וּשְׁכֶם בְּנוֹ אֶל שַׁעַר עִירָם (and Hamor and Shechem his son came to the gate of their city — Gen 34:20) |
| circumcised_by_the_condition | status | וַיִּמֹּלוּ כָּל זָכָר כָּל יֹצְאֵי שַׁעַר עִירֽוֹ (and every male was circumcised, all who went out of the gate of his city — Gen 34:24) |
| hamor_and_shechem_slain | body | וְאֶת חֲמוֹר וְאֶת שְׁכֶם בְּנוֹ הָרְגוּ לְפִי חָרֶב (and Hamor and Shechem his son they killed by the mouth of the sword — Gen 34:26) |
| dinah_taken_back | transfer | וַיִּקְחוּ אֶת דִּינָה מִבֵּית שְׁכֶם וַיֵּצֵֽאוּ (and they took Dinah from the house of Shechem and went out — Gen 34:26) |
| spoil_taken | transfer | וַיָּבֹזּוּ הָעִיר אֲשֶׁר טִמְּאוּ אֲחוֹתָֽם (and plundered the city, because they had defiled their sister — Gen 34:27) |
| troubled_charged | status | עֲכַרְתֶּם אֹתִי לְהַבְאִישֵׁנִי בְּיֹשֵׁב הָאָרֶץ (you have troubled me, making me stink among the dwellers of the land — Gen 34:30) |
| question_unanswered | status | הַכְזוֹנָה יַעֲשֶׂה אֶת אֲחוֹתֵֽנוּ (should he treat our sister like a whore — Gen 34:31) |
| ascent_to_bethel_owed | debit | קוּם עֲלֵה בֵֽית אֵל וְשֶׁב שָׁם (arise, go up to Bethel and dwell there — Gen 35:1) |
| altar_owed | debit | וַעֲשֵׂה שָׁם מִזְבֵּחַ לָאֵל הַנִּרְאֶה אֵלֶיךָ (and make there an altar to the God who appeared to you — Gen 35:1) |
| foreign_gods_removal_owed | debit | הָסִרוּ אֶת אֱלֹהֵי הַנֵּכָר אֲשֶׁר בְּתֹכְכֶם (remove the foreign gods that are in your midst — Gen 35:2) |
| foreign_gods_buried | status | וַיִּטְמֹן אֹתָם יַעֲקֹב תַּחַת הָאֵלָה אֲשֶׁר עִם שְׁכֶֽם (and Jacob hid them under the terebinth that is by Shechem — Gen 35:4) |
| terror_of_god | status | וַיְהִי חִתַּת אֱלֹהִים עַל הֶֽעָרִים אֲשֶׁר סְבִיבֹתֵיהֶם (and a terror of God was upon the cities that were around them — Gen 35:5) |
| kings_promised | heaven | וּמְלָכִים מֵחֲלָצֶיךָ יֵצֵֽאוּ (and kings shall come out of your loins — Gen 35:11) |
| assembly_of_nations_promised | heaven | גּוֹי וּקְהַל גּוֹיִם יִהְיֶה מִמֶּךָּ (a nation and an assembly of nations shall be from you — Gen 35:11) |
| libation_poured | status | וַיַּסֵּךְ עָלֶיהָ נֶסֶךְ וַיִּצֹק עָלֶיהָ שָֽׁמֶן (and he poured on it a libation, and poured on it oil — Gen 35:14) |
| nurse_died | status | וַתָּמָת דְּבֹרָה מֵינֶקֶת רִבְקָה (and Deborah, Rebekah's nurse, died — Gen 35:8) |
| midwife_comforted | status | אַל תִּירְאִי כִּֽי גַם זֶה לָךְ בֵּֽן (fear not, for this one too is a son for you — Gen 35:17) |
| died_in_childbirth | status | וַיְהִי בְּצֵאת נַפְשָׁהּ כִּי מֵתָה (and it was, as her soul went out, for she died — Gen 35:18) |
| grave_marked | status | הִוא מַצֶּבֶת קְבֻֽרַת רָחֵל עַד הַיּֽוֹם (it is the pillar of Rachel's grave to this day — Gen 35:20) |
| concubine_lain_with | status | וַיֵּלֶךְ רְאוּבֵן וַיִּשְׁכַּב אֶת בִּלְהָה פִּילֶגֶשׁ… (and Reuben went and lay with Bilhah, his father's concubine — Gen 35:22) |
| israel_heard | status | וַיִּשְׁמַע יִשְׂרָאֵל וַיִּֽהְיוּ בְנֵֽי יַעֲקֹב שְׁנֵים… (and Israel heard, and the sons of Jacob were twelve — Gen 35:22) |
| twelve_sons_listed | status | בְּנֵי לֵאָה בְּכוֹר יַעֲקֹב רְאוּבֵן (the sons of Leah: Jacob's firstborn Reuben — Gen 35:23) |
| full_of_days | status | זָקֵן וּשְׂבַע יָמִים (old and full of days — Gen 35:29) |
| buried_by_both_sons | status | וַיִּקְבְּרוּ אֹתוֹ עֵשָׂו וְיַעֲקֹב בָּנָֽיו (and Esau and Jacob his sons buried him — Gen 35:29) |
| dwelt_in_seir | status | וַיֵּשֶׁב עֵשָׂו בְּהַר שֵׂעִיר עֵשָׂו הוּא אֱדֽוֹם (and Esau dwelt in the hill country of Seir, Esau, he is Edom — Gen 36:8) |
| sons_of_esau_listed | status | וְאֵלֶּה תֹּלְדוֹת עֵשָׂו אֲבִי אֱדוֹם בְּהַר שֵׂעִֽיר (and these are the generations of Esau, father of Edom, in the hill country of Seir — Gen 36:9) |
| horites_listed | status | אֵלֶּה בְנֵֽי שֵׂעִיר הַחֹרִי יֹשְׁבֵי הָאָרֶץ (these are the sons of Seir the Horite, the dwellers of the land — Gen 36:20) |
| reigned_in_edom | status | לִפְנֵי מְלָךְ מֶלֶךְ לִבְנֵי יִשְׂרָאֵֽל (before a king reigned for the sons of Israel — Gen 36:31) |
| chiefs_by_places_listed | status | וְאֵלֶּה שְׁמוֹת אַלּוּפֵי עֵשָׂו לְמִשְׁפְּחֹתָם… (and these are the names of the chiefs of Esau, by their families, by their places, by their names — Gen 36:40) |
| evil_report_brought | status | וַיָּבֵא יוֹסֵף אֶת דִּבָּתָם רָעָה אֶל אֲבִיהֶֽם (and Joseph brought their evil report to their father — Gen 37:2) |
| coat_of_stripes_made | status | וְעָשָׂה לוֹ כְּתֹנֶת פַּסִּֽים (and he made him a coat of stripes — Gen 37:3) |
| hated | status | וַֽיִּשְׂנְאוּ אֹתוֹ וְלֹא יָכְלוּ דַּבְּרוֹ לְשָׁלֹֽם (and they hated him, and could not speak to him toward peace — Gen 37:4) |
| dream_of_sheaves | status | וְהִנֵּה קָמָה אֲלֻמָּתִי וְגַם נִצָּבָה (and behold, my sheaf arose and stood upright — Gen 37:7) |
| dream_of_sun_moon_stars | status | וְהִנֵּה הַשֶּׁמֶשׁ וְהַיָּרֵחַ וְאַחַד עָשָׂר כּֽוֹכָבִים… (and behold, the sun and the moon and eleven stars bowing to me — Gen 37:9) |
| word_kept | status | וְאָבִיו שָׁמַר אֶת הַדָּבָֽר (and his father kept the word — Gen 37:11) |
| errand_given | status | לֶךְ נָא רְאֵה אֶת שְׁלוֹם אַחֶיךָ וְאֶת שְׁלוֹם הַצֹּאן… (go now, see the peace of your brothers and the peace of the flock, and bring me back word — Gen 37:14) |
| found_wandering | status | וַיִּמְצָאֵהוּ אִישׁ וְהִנֵּה תֹעֶה בַּשָּׂדֶה (and a man found him, and behold, wandering in the field — Gen 37:15) |
| conspired_to_kill | status | וַיִּֽתְנַכְּלוּ אֹתוֹ לַהֲמִיתֽוֹ (and they conspired against him to put him to death — Gen 37:18) |
| rescue_urged | status | לְמַעַן הַצִּיל אֹתוֹ מִיָּדָם לַהֲשִׁיבוֹ אֶל אָבִֽיו (in order to rescue him from their hand, to return him to his father — Gen 37:22) |
| stripped_of_the_coat | status | וַיַּפְשִׁיטוּ אֶת יוֹסֵף אֶת כֻּתָּנְתּוֹ (that they stripped Joseph of his coat — Gen 37:23) |
| in_the_pit | body | וְהַבּוֹר רֵק אֵין בּוֹ מָֽיִם (and the pit was empty, no water in it — Gen 37:24) |
| sale_proposed | status | מַה בֶּצַע כִּי נַהֲרֹג אֶת אָחִינוּ וְכִסִּינוּ אֶת דָּמֽוֹ (what profit if we kill our brother and cover his blood — Gen 37:26) |
| sold_into_egypt | transfer | וַיִּמְכְּרוּ אֶת יוֹסֵף לַיִּשְׁמְעֵאלִים בְּעֶשְׂרִים… (and sold Joseph to the Ishmaelites for twenty pieces of silver — Gen 37:28) |
| garments_torn | status | וַיִּקְרַע אֶת בְּגָדָֽיו (and he tore his garments — Gen 37:29) |
| coat_dipped | status | וַֽיִּשְׁחֲטוּ שְׂעִיר עִזִּים וַיִּטְבְּלוּ אֶת… (and slaughtered a goat of the goats, and dipped the coat in the blood — Gen 37:31) |
| coat_recognized | status | חַיָּה רָעָה אֲכָלָתְהוּ טָרֹף טֹרַף יוֹסֵֽף (an evil beast devoured him, torn, torn is Joseph — Gen 37:33) |
| mourned_many_days | status | וַיִּתְאַבֵּל עַל בְּנוֹ יָמִים רַבִּֽים (and mourned his son many days — Gen 37:34) |
| comfort_refused | status | וַיְמָאֵן לְהִתְנַחֵם (and he refused to be comforted — Gen 37:35) |
| sold_to_potiphar | transfer | וְהַמְּדָנִים מָכְרוּ אֹתוֹ אֶל מִצְרָיִם לְפֽוֹטִיפַר (and the Medanites sold him to Egypt, to Potiphar — Gen 37:36) |
| bought_by_potiphar | transfer | וַיִּקְנֵהוּ פּוֹטִיפַר סְרִיס פַּרְעֹה שַׂר הַטַּבָּחִים (and Potiphar, Pharaoh's officer, the chief of the slaughterers, bought him — Gen 39:1) |
| prospering | status | וַיְהִי יְהוָה אֶת יוֹסֵף וַיְהִי אִישׁ מַצְלִיחַ (and the LORD was with Joseph, and he was a prospering man — Gen 39:2) |
| appointed_over_the_house | status | וַיַּפְקִדֵהוּ עַל בֵּיתוֹ וְכָל יֶשׁ לוֹ נָתַן בְּיָדֽוֹ (and he appointed him over his house, and all he had he gave into his hand — Gen 39:4) |
| house_blessed_for_joseph | status | וַיְבָרֶךְ יְהוָה אֶת בֵּית הַמִּצְרִי בִּגְלַל יוֹסֵף (and the LORD blessed the Egyptian's house for Joseph's sake — Gen 39:5) |
| lie_with_me_demanded | status | וַתִּשָּׂא אֵֽשֶׁת אֲדֹנָיו אֶת עֵינֶיהָ אֶל יוֹסֵף… (and his master's wife lifted her eyes to Joseph, and said: lie with me — Gen 39:7) |
| refused | status | וַיְמָאֵן וַיֹּאמֶר אֶל אֵשֶׁת אֲדֹנָיו (and he refused, and said to his master's wife — Gen 39:8) |
| garment_left | status | וַתִּתְפְּשֵׂהוּ בְּבִגְדוֹ לֵאמֹר שִׁכְבָה עִמִּי… (and she seized him by his garment, saying: lie with me, and he left his garment in her hand — Gen 39:12) |
| fled_outside | status | וַיָּנָס וַיֵּצֵא הַחֽוּצָה (and fled and went outside — Gen 39:12) |
| accused_falsely | status | רְאוּ הֵבִיא לָנוּ אִישׁ עִבְרִי לְצַחֶק בָּנוּ (see, he brought us a Hebrew man to mock us — Gen 39:14) |
| imprisoned | body | וַֽיִּתְּנֵהוּ אֶל בֵּית הַסֹּהַר (and gave him to the prison‑house — Gen 39:20) |
| favor_in_the_keepers_eyes | status | וַיֵּט אֵלָיו חָסֶד וַיִּתֵּן חִנּוֹ בְּעֵינֵי שַׂר בֵּית… (and extended kindness to him, and gave his favor in the eyes of the chief of the prison‑house — Gen 39:21) |
| appointed_over_the_prisoners | status | וַיִּתֵּן שַׂר בֵּית הַסֹּהַר בְּיַד יוֹסֵף אֵת כָּל… (and the chief of the prison‑house gave into Joseph's hand all the prisoners — Gen 39:22) |
| offended_the_king | status | חָֽטְאוּ מַשְׁקֵה מֶֽלֶךְ מִצְרַיִם וְהָאֹפֶה לַאֲדֹנֵיהֶם (the cupbearer of the king of Egypt and the baker offended their lord — Gen 40:1) |
| in_custody | body | וַיִּתֵּן אֹתָם בְּמִשְׁמַר בֵּית שַׂר הַטַבָּחִים (and he gave them into custody, the house of the chief of the slaughterers — Gen 40:3) |
| appointed_to_serve | status | וַיִּפְקֹד שַׂר הַטַּבָּחִים אֶת יוֹסֵף אִתָּם וַיְשָׁרֶת… (and the chief of the slaughterers appointed Joseph with them, and he served them — Gen 40:4) |
| dreams_in_one_night | status | וַיַּֽחַלְמוּ חֲלוֹם שְׁנֵיהֶם אִישׁ חֲלֹמוֹ בְּלַיְלָה… (and they dreamed a dream, the two of them, each his dream in one night — Gen 40:5) |
| faces_downcast | status | וַיַּרְא אֹתָם וְהִנָּם זֹעֲפִֽים (and saw them, and behold, they were downcast — Gen 40:6) |
| interpretation_given | status | זֶה פִּתְרֹנוֹ שְׁלֹשֶׁת הַשָּׂרִגִים שְׁלֹשֶׁת יָמִים הֵֽם (this is its interpretation, the three branches, three days are they — Gen 40:12) |
| head_lifted_up_due | timer | בְּעוֹד שְׁלֹשֶׁת יָמִים יִשָּׂא פַרְעֹה אֶת רֹאשֶׁךָ… (in yet three days Pharaoh will lift your head and restore you to your post — Gen 40:13) |
| head_lifted_off_due | timer | יִשָּׂא פַרְעֹה אֶת רֹֽאשְׁךָ מֵֽעָלֶיךָ וְתָלָה אוֹתְךָ… (Pharaoh will lift your head from off you, and hang you on a tree — Gen 40:19) |
| remembrance_asked | status | כִּֽי גֻנֹּב גֻּנַּבְתִּי מֵאֶרֶץ הָעִבְרִים (for stolen, I was stolen from the land of the Hebrews — Gen 40:15) |
| restored_to_the_cup | status | וַיָּשֶׁב אֶת שַׂר הַמַּשְׁקִים עַל מַשְׁקֵהוּ (and he restored the chief of the cupbearers to his cupbearing — Gen 40:21) |
| hanged | body | וְאֵת שַׂר הָאֹפִים תָּלָה כַּאֲשֶׁר פָּתַר לָהֶם יוֹסֵֽף (and the chief of the bakers he hanged, as Joseph had interpreted to them — Gen 40:22) |
| petition_forgotten | status | וְלֹֽא זָכַר שַֽׂר הַמַּשְׁקִים אֶת יוֹסֵף וַיִּשְׁכָּחֵֽהוּ (and the chief of the cupbearers did not remember Joseph, and he forgot him — Gen 40:23) |
| pharaohs_dream_doubled | status | וַיִּיקַץ פַּרְעֹה וְהִנֵּה חֲלֽוֹם (and Pharaoh awoke, and behold, a dream — Gen 41:7) |
| spirit_troubled | status | וַיְהִי בַבֹּקֶר וַתִּפָּעֶם רוּחוֹ (and it was in the morning, and his spirit was troubled — Gen 41:8) |
| no_interpreter | status | וְאֵין פּוֹתֵר אוֹתָם לְפַרְעֹֽה (and none could interpret them for Pharaoh — Gen 41:8) |
| offenses_recalled | status | אֶת חֲטָאַי אֲנִי מַזְכִּיר הַיּֽוֹם (my offenses I remember today — Gen 41:9) |
| rushed_from_the_pit | status | וַיְרִיצֻהוּ מִן הַבּוֹר וַיְגַלַּח וַיְחַלֵּף שִׂמְלֹתָיו (and they rushed him from the pit, and he shaved and changed his garments — Gen 41:14) |
| not_i_god | status | בִּלְעָדָי אֱלֹהִים יַעֲנֶה אֶת שְׁלוֹם פַּרְעֹֽה (not I, God will answer the peace of Pharaoh — Gen 41:16) |
| one_dream | status | חֲלוֹם פַּרְעֹה אֶחָד הוּא (the dream of Pharaoh is one — Gen 41:25) |
| counsel_of_the_fifth | status | וְחִמֵּשׁ אֶת אֶרֶץ מִצְרַיִם בְּשֶׁבַע שְׁנֵי הַשָּׂבָֽע (and take the fifth of the land of Egypt in the seven years of plenty — Gen 41:34) |
| counsel_accepted | status | הֲנִמְצָא כָזֶה אִישׁ אֲשֶׁר רוּחַ אֱלֹהִים בּֽוֹ (shall we find such a one, a man in whom is the spirit of God — Gen 41:38) |
| set_over_the_house | status | אַתָּה תִּהְיֶה עַל בֵּיתִי וְעַל פִּיךָ יִשַּׁק כָּל עַמִּי (you shall be over my house, and on your mouth all my people shall kiss — Gen 41:40) |
| ring_given | transfer | וַיָּסַר פַּרְעֹה אֶת טַבַּעְתּוֹ מֵעַל יָדוֹ וַיִּתֵּן… (and Pharaoh removed his ring from his hand and put it on Joseph's hand — Gen 41:42) |
| set_over_egypt | status | וּבִלְעָדֶיךָ לֹֽא יָרִים אִישׁ אֶת יָדוֹ וְאֶת רַגְלוֹ… (and without you no man shall lift his hand or his foot in all the land of Egypt — Gen 41:44) |
| asenath_given | status | וַיִּתֶּן לוֹ אֶת אָֽסְנַת בַּת פּוֹטִי פֶרַע כֹּהֵן אֹן… (and gave him Asenath, daughter of Poti‑phera priest of On, as a wife — Gen 41:45) |
| thirty_at_the_standing | status | וְיוֹסֵף בֶּן שְׁלֹשִׁים שָׁנָה בְּעָמְדוֹ לִפְנֵי פַּרְעֹה (and Joseph was thirty years old when he stood before Pharaoh — Gen 41:46) |
| food_gathered_as_sand | status | וַיִּצְבֹּר יוֹסֵף בָּר כְּחוֹל הַיָּם הַרְבֵּה מְאֹד (and Joseph piled up grain as the sand of the sea, very much — Gen 41:49) |
| plenty_seven_years | timer | וַתִּכְלֶינָה שֶׁבַע שְׁנֵי הַשָּׂבָע (and the seven years of plenty ended — Gen 41:53) |
| two_sons_before_the_famine | status | וּלְיוֹסֵף יֻלַּד שְׁנֵי בָנִים בְּטֶרֶם תָּבוֹא שְׁנַת… (and to Joseph were born two sons before the year of famine came — Gen 41:50) |
| famine_seven_years | timer | וַתְּחִלֶּינָה שֶׁבַע שְׁנֵי הָרָעָב לָבוֹא כַּאֲשֶׁר אָמַר… (and the seven years of famine began to come, as Joseph had said — Gen 41:54) |
| famine_in_all_lands | status | וְכָל הָאָרֶץ בָּאוּ מִצְרַיְמָה לִשְׁבֹּר אֶל יוֹסֵף (and all the earth came to Egypt to buy, to Joseph — Gen 41:57) |
| storehouses_opened | status | וַיִּפְתַּח יוֹסֵף אֶֽת כָּל אֲשֶׁר בָּהֶם וַיִּשְׁבֹּר… (and Joseph opened all that was in them, and sold to Egypt — Gen 41:56) |
| descent_commanded | status | רְדוּ שָׁמָּה וְשִׁבְרוּ לָנוּ מִשָּׁם וְנִחְיֶה וְלֹא… (go down there and buy for us from there, that we may live and not die — Gen 42:2) |
| ten_went_down | status | וַיֵּרְדוּ אֲחֵֽי יוֹסֵף עֲשָׂרָה לִשְׁבֹּר בָּר… (and the ten brothers of Joseph went down to buy grain from Egypt — Gen 42:3) |
| benjamin_withheld | status | כִּי אָמַר פֶּן יִקְרָאֶנּוּ אָסֽוֹן (for he said: lest harm befall him — Gen 42:4) |
| bowed_as_the_sheaves | status | וַיָּבֹאוּ אֲחֵי יוֹסֵף וַיִּשְׁתַּֽחֲווּ לוֹ אַפַּיִם… (and Joseph's brothers came and bowed down to him with their faces to the earth — Gen 42:6) |
| recognized_one_way | status | וַיַּכֵּר יוֹסֵף אֶת אֶחָיו וְהֵם לֹא הִכִּרֻֽהוּ (and Joseph recognized his brothers, but they did not recognize him — Gen 42:8) |
| dreams_remembered | status | וַיִּזְכֹּר יוֹסֵף אֵת הַחֲלֹמוֹת אֲשֶׁר חָלַם לָהֶם (and Joseph remembered the dreams which he dreamed of them — Gen 42:9) |
| spies_charged | status | מְרַגְּלִים אַתֶּם לִרְאוֹת אֶת עֶרְוַת הָאָרֶץ בָּאתֶֽם (you are spies, to see the nakedness of the land you have come — Gen 42:9) |
| honesty_pleaded | status | שְׁנֵים עָשָׂר עֲבָדֶיךָ אַחִים אֲנַחְנוּ (your servants are twelve brothers — Gen 42:13) |
| test_set | status | בְּזֹאת תִּבָּחֵנוּ חֵי פַרְעֹה (by this you shall be tested, by the life of Pharaoh — Gen 42:15) |
| custody_three_days | timer | וַיֶּאֱסֹף אֹתָם אֶל מִשְׁמָר שְׁלֹשֶׁת יָמִֽים (and he gathered them into custody three days — Gen 42:17) |
| plan_revised | status | זֹאת עֲשׂוּ וִֽחְיוּ אֶת הָאֱלֹהִים אֲנִי יָרֵֽא (this do, and live, I fear God — Gen 42:18) |
| guilt_acknowledged | status | אֲבָל אֲשֵׁמִים אֲנַחְנוּ עַל אָחִינוּ (truly we are guilty concerning our brother — Gen 42:21) |
| interpreter_between | status | כִּי הַמֵּלִיץ בֵּינֹתָֽם (for the interpreter was between them — Gen 42:23) |
| held_in_custody | body | וַיִּקַּח מֵֽאִתָּם אֶת שִׁמְעוֹן וַיֶּאֱסֹר אֹתוֹ… (and he took Simeon from them and bound him before their eyes — Gen 42:24) |
| silver_returned_in_the_sacks | status | וּלְהָשִׁיב כַּסְפֵּיהֶם אִישׁ אֶל שַׂקּוֹ (and to return their silver each to his sack — Gen 42:25) |
| report_given | status | וַיַּגִּידוּ לוֹ אֵת כָּל הַקֹּרֹת אֹתָם לֵאמֹֽר (and they told him all that had befallen them, saying — Gen 42:29) |
| bereavement_charged | status | יוֹסֵף אֵינֶנּוּ וְשִׁמְעוֹן אֵינֶנּוּ וְאֶת בִּנְיָמִן… (Joseph is not, and Simeon is not, and Benjamin you would take — Gen 42:36) |
| pledge_offered | status | תְּנָה אֹתוֹ עַל יָדִי וַאֲנִי אֲשִׁיבֶנּוּ אֵלֶֽיךָ (give him into my hand, and I will return him to you — Gen 42:37) |
| descent_refused | status | לֹֽא יֵרֵד בְּנִי עִמָּכֶם כִּֽי אָחִיו מֵת וְהוּא לְבַדּוֹ… (my son shall not go down with you, for his brother is dead, and he alone is left — Gen 42:38) |
| famine_heavy | status | וְהָרָעָב כָּבֵד בָּאָֽרֶץ (and the famine was heavy in the land — Gen 43:1) |
| warning_cited | status | לֹֽא תִרְאוּ פָנַי בִּלְתִּי אֲחִיכֶם אִתְּכֶֽם (you shall not see my face without your brother with you — Gen 43:3) |
| surety_undertaken | debit | אָֽנֹכִי אֶֽעֶרְבֶנּוּ מִיָּדִי תְּבַקְשֶׁנּוּ (I will be surety for him, from my hand you shall require him — Gen 43:9) |
| mercy_prayed | status | וְאֵל שַׁדַּי יִתֵּן לָכֶם רַחֲמִים לִפְנֵי הָאִישׁ (and El Shaddai give you mercy before the man — Gen 43:14) |
| double_silver_taken | status | וְכֶסֶף מִשְׁנֶה קְחוּ בְיֶדְכֶם (and double silver take in your hand — Gen 43:12) |
| house_ordered | status | וּטְבֹחַ טֶבַח וְהָכֵן כִּי אִתִּי יֹאכְלוּ הָאֲנָשִׁים… (and slaughter a slaughtering and prepare, for the men shall eat with me at noon — Gen 43:16) |
| feared_at_the_door | status | וַיִּֽירְאוּ הָֽאֲנָשִׁים כִּי הֽוּבְאוּ בֵּית יוֹסֵף (and the men feared, for they were brought to Joseph's house — Gen 43:18) |
| peace_given | status | שָׁלוֹם לָכֶם אַל תִּירָאוּ (peace to you, fear not — Gen 43:23) |
| feet_washed | status | וַיִּתֶּן מַיִם וַיִּרְחֲצוּ רַגְלֵיהֶם (and he gave water, and they washed their feet — Gen 43:24) |
| gift_presented | transfer | וַיָּבִיאּוּ לוֹ אֶת הַמִּנְחָה אֲשֶׁר בְּיָדָם הַבָּיְתָה… (and they brought him the gift which was in their hand, into the house, and they bowed down to him to the earth — Gen 43:26) |
| welfare_asked | status | וַֽיִּקְּדוּ וישתחו (and they bowed their heads and prostrated themselves — Gen 43:28) |
| benjamin_seen | status | וַיַּרְא אֶת בִּנְיָמִין אָחִיו בֶּן אִמּוֹ (and saw Benjamin his brother, his mother's son — Gen 43:29) |
| egyptians_eat_apart | status | כִּי לֹא יוּכְלוּן הַמִּצְרִים לֶאֱכֹל אֶת הָֽעִבְרִים… (for the Egyptians may not eat bread with the Hebrews, for it is an abomination to Egypt — Gen 43:32) |
| seated_by_birth_order | status | וַיֵּשְׁבוּ לְפָנָיו הַבְּכֹר כִּבְכֹרָתוֹ וְהַצָּעִיר… (and they sat before him, the firstborn according to his birthright and the youngest according to his youth — Gen 43:33) |
| five_hands | status | וַתֵּרֶב מַשְׂאַת בִּנְיָמִן מִמַּשְׂאֹת כֻּלָּם חָמֵשׁ… (and Benjamin's portion was greater than the portions of them all, five hands — Gen 43:34) |
| cup_planted | status | וְאֶת גְּבִיעִי גְּבִיעַ הַכֶּסֶף תָּשִׂים בְּפִי… (and my cup, the silver cup, you shall put in the mouth of the youngest one's bag — Gen 44:2) |
| overtaken_with_the_cup | status | קוּם רְדֹף אַחֲרֵי הָֽאֲנָשִׁים וְהִשַּׂגְתָּם (arise, pursue after the men, and overtake them — Gen 44:4) |
| theft_denied | status | וְאֵיךְ נִגְנֹב מִבֵּית אֲדֹנֶיךָ כֶּסֶף אוֹ זָהָֽב (and how should we steal from your master's house silver or gold — Gen 44:8) |
| death_and_slavery_offered | status | אֲשֶׁר יִמָּצֵא אִתּוֹ מֵעֲבָדֶיךָ וָמֵת וְגַם אֲנַחְנוּ… (with whomever of your servants it be found, let him die, and we also will be my lord's slaves — Gen 44:9) |
| finder_a_slave_ruled | status | אֲשֶׁר יִמָּצֵא אִתּוֹ יִהְיֶה לִּי עָבֶד וְאַתֶּם תִּהְיוּ… (with whom it is found shall be my slave, and you shall be clean — Gen 44:10) |
| cup_found | status | וַיְחַפֵּשׂ בַּגָּדוֹל הֵחֵל וּבַקָּטֹן כִּלָּה וַיִּמָּצֵא… (and he searched, at the eldest he began and at the youngest he ended, and the cup was found in Benjamin's bag — Gen 44:12) |
| fell_before_him | status | וַיִּפְּלוּ לְפָנָיו אָֽרְצָה (and they fell before him to the earth — Gen 44:14) |
| divination_claimed | status | הֲלוֹא יְדַעְתֶּם כִּֽי נַחֵשׁ יְנַחֵשׁ אִישׁ אֲשֶׁר… (did you not know that a man like me surely divines — Gen 44:15) |
| slavery_of_the_finder_ruled | status | הָאִישׁ אֲשֶׁר נִמְצָא הַגָּבִיעַ בְּיָדוֹ הוּא יִהְיֶה… (the man in whose hand the cup was found, he shall be my slave — Gen 44:17) |
| surety_invoked | status | כִּי עַבְדְּךָ עָרַב אֶת הַנַּעַר מֵעִם אָבִי (for your servant became surety for the lad from my father — Gen 44:32) |
| substitution_offered | status | יֵֽשֶׁב נָא עַבְדְּךָ תַּחַת הַנַּעַר עֶבֶד לַֽאדֹנִי (let your servant stay instead of the lad, a slave to my lord — Gen 44:33) |
| restraint_failed | status | וְלֹֽא יָכֹל יוֹסֵף לְהִתְאַפֵּק לְכֹל הַנִּצָּבִים עָלָיו (and Joseph could not restrain himself before all who stood by him — Gen 45:1) |
| revealed_to_his_brothers | status | אֲנִי יוֹסֵף הַעוֹד אָבִי חָי (I am Joseph, is my father yet alive — Gen 45:3) |
| terrified | status | וְלֹֽא יָכְלוּ אֶחָיו לַעֲנוֹת אֹתוֹ כִּי נִבְהֲלוּ… (and his brothers could not answer him, for they were terrified before him — Gen 45:3) |
| sent_by_god_declared | status | לֹֽא אַתֶּם שְׁלַחְתֶּם אֹתִי הֵנָּה כִּי הָאֱלֹהִים (it was not you who sent me here, but God — Gen 45:8) |
| goshen_promised | heaven | וְיָשַׁבְתָּ בְאֶֽרֶץ גֹּשֶׁן וְהָיִיתָ קָרוֹב אֵלַי (and you shall dwell in the land of Goshen, and you shall be near to me — Gen 45:10) |
| sustenance_promised | heaven | וְכִלְכַּלְתִּי אֹֽתְךָ שָׁם כִּי עוֹד חָמֵשׁ שָׁנִים רָעָב (and I will sustain you there, for there are yet five years of famine — Gen 45:11) |
| good_in_pharaohs_eyes | status | וַיִּיטַב בְּעֵינֵי פַרְעֹה וּבְעֵינֵי עֲבָדָֽיו (and it was good in the eyes of Pharaoh and in the eyes of his servants — Gen 45:16) |
| good_of_egypt_promised | heaven | וְאֶתְּנָה לָכֶם אֶת טוּב אֶרֶץ מִצְרַיִם וְאִכְלוּ אֶת… (and I will give you the good of the land of Egypt, and eat the fat of the land — Gen 45:18) |
| wagons_given | transfer | וַיִּתֵּן לָהֶם יוֹסֵף עֲגָלוֹת עַל פִּי פַרְעֹה (and Joseph gave them wagons according to the mouth of Pharaoh — Gen 45:21) |
| three_hundred_silver | transfer | וּלְבִנְיָמִן נָתַן שְׁלֹשׁ מֵאוֹת כֶּסֶף וְחָמֵשׁ חֲלִפֹת… (and to Benjamin he gave three hundred pieces of silver, and five changes of garments — Gen 45:22) |
| ten_donkeys_sent | transfer | עֲשָׂרָה חֲמֹרִים נֹשְׂאִים מִטּוּב מִצְרָיִם (ten donkeys carrying of the good of Egypt — Gen 45:23) |
| quarrel_barred | block | אַֽל תִּרְגְּזוּ בַּדָּֽרֶךְ (do not quarrel on the way — Gen 45:24) |
| heart_numb | status | וַיָּפָג לִבּוֹ כִּי לֹא הֶאֱמִין לָהֶֽם (and his heart went numb, for he did not believe them — Gen 45:26) |
| spirit_revived | status | וַתְּחִי רוּחַ יַעֲקֹב אֲבִיהֶֽם (and the spirit of Jacob their father revived — Gen 45:27) |
| resolved_to_go | status | רַב עוֹד יוֹסֵף בְּנִי חָי אֵֽלְכָה וְאֶרְאֶנּוּ בְּטֶרֶם… (enough, Joseph my son still lives, I will go and see him before I die — Gen 45:28) |
| brought_up_promised | heaven | אָנֹכִי אֵרֵד עִמְּךָ מִצְרַיְמָה וְאָנֹכִי אַֽעַלְךָ גַם… (I will go down with you to Egypt, and I will also surely bring you up — Gen 46:4) |
| josephs_hand_on_the_eyes | heaven | וְיוֹסֵף יָשִׁית יָדוֹ עַל עֵינֶֽיךָ (and Joseph shall set his hand upon your eyes — Gen 46:4) |
| came_to_egypt | status | וַיָּבֹאוּ מִצְרָיְמָה יַעֲקֹב וְכָל זַרְעוֹ אִתּֽוֹ (and came to Egypt, Jacob and all his seed with him — Gen 46:6) |
| souls_counted | status | כָּל הַנֶּפֶשׁ לְבֵֽית יַעֲקֹב הַבָּאָה מִצְרַיְמָה… (every soul of the house of Jacob coming to Egypt, seventy — Gen 46:27) |
| judah_sent_ahead | status | וְאֶת יְהוּדָה שָׁלַח לְפָנָיו אֶל יוֹסֵף לְהוֹרֹת לְפָנָיו… (and Judah he sent before him to Joseph, to point the way before him to Goshen — Gen 46:28) |
| let_me_die_said | status | אָמוּתָה הַפָּעַם אַחֲרֵי רְאוֹתִי אֶת פָּנֶיךָ כִּי… (let me die this time, after I have seen your face, that you are yet alive — Gen 46:30) |
| shepherds_abhorred | status | כִּֽי תוֹעֲבַת מִצְרַיִם כָּל רֹעֵה צֹֽאן (for every shepherd of flocks is an abomination to Egypt — Gen 46:34) |
| audience_prepared | status | וַאֲמַרְתֶּם אַנְשֵׁי מִקְנֶה הָיוּ עֲבָדֶיךָ… (then you shall say: your servants have been men of livestock from our youth even until now — Gen 46:34) |
| told_pharaoh | status | וַיָּבֹא יוֹסֵף וַיַּגֵּד לְפַרְעֹה (and Joseph came and told Pharaoh — Gen 47:1) |
| five_presented | status | וּמִקְצֵה אֶחָיו לָקַח חֲמִשָּׁה אֲנָשִׁים וַיַּצִּגֵם… (and from the edge of his brothers he took five men, and presented them before Pharaoh — Gen 47:2) |
| work_asked | status | לָגוּר בָּאָרֶץ בָּאנוּ כִּי אֵין מִרְעֶה לַצֹּאן אֲשֶׁר… (to sojourn in the land we have come, for there is no pasture for the flock of your servants — Gen 47:4) |
| pharaoh_blessed | status | וַיַּֽעֲמִדֵהוּ לִפְנֵי פַרְעֹה וַיְבָרֶךְ יַעֲקֹב אֶת… (and stood him before Pharaoh, and Jacob blessed Pharaoh — Gen 47:7) |
| years_confessed | status | מְעַט וְרָעִים הָיוּ יְמֵי שְׁנֵי חַיַּי (few and evil have been the days of the years of my life — Gen 47:9) |
| holding_given | transfer | וַיִּתֵּן לָהֶם אֲחֻזָּה בְּאֶרֶץ מִצְרַיִם בְּמֵיטַב… (and gave them a holding in the land of Egypt, in the best of the land, in the land of Rameses — Gen 47:11) |
| sustained_by_the_mouth | status | וַיְכַלְכֵּל יוֹסֵף אֶת אָבִיו וְאֶת אֶחָיו וְאֵת כָּל… (and Joseph sustained his father, and his brothers, and all his father's house, with bread, by the mouth of the little ones — Gen 47:12) |
| silver_gathered_to_pharaoh | transfer | וַיָּבֵא יוֹסֵף אֶת הַכֶּסֶף בֵּיתָה פַרְעֹֽה (and Joseph brought the silver into Pharaoh's house — Gen 47:14) |
| livestock_to_pharaoh | transfer | וַיְנַהֲלֵם בַּלֶּחֶם בְּכָל מִקְנֵהֶם בַּשָּׁנָה הַהִֽוא (and he led them with bread for all their livestock in that year — Gen 47:17) |
| bodies_and_ground_offered | status | לֹא נִשְׁאַר לִפְנֵי אֲדֹנִי בִּלְתִּי אִם גְּוִיָּתֵנוּ… (there is nothing left before my lord but our bodies and our ground — Gen 47:18) |
| ground_of_egypt_acquired | transfer | וַיִּקֶן יוֹסֵף אֶת כָּל אַדְמַת מִצְרַיִם לְפַרְעֹה (and Joseph bought all the ground of Egypt for Pharaoh — Gen 47:20) |
| people_moved_to_cities | status | וְאֶת הָעָם הֶעֱבִיר אֹתוֹ לֶעָרִים (and the people, he moved them to the cities — Gen 47:21) |
| priests_ground_exempt | status | רַק אַדְמַת הַכֹּהֲנִים לֹא קָנָה כִּי חֹק לַכֹּהֲנִים… (only the ground of the priests he did not buy, for the priests had a statute‑portion from Pharaoh — Gen 47:22) |
| seed_given | transfer | הֵֽא לָכֶם זֶרַע וּזְרַעְתֶּם אֶת הָאֲדָמָֽה (here is seed for you, and you shall sow the ground — Gen 47:23) |
| fifth_to_pharaoh | status | וַיָּשֶׂם אֹתָהּ יוֹסֵף לְחֹק עַד הַיּוֹם הַזֶּה עַל… (and Joseph set it as a statute to this day upon the ground of Egypt, to Pharaoh a fifth — Gen 47:26) |
| servants_to_pharaoh | status | הֶחֱיִתָנוּ נִמְצָא חֵן בְּעֵינֵי אֲדֹנִי וְהָיִינוּ… (you have kept us alive, let us find favor in the eyes of my lord, and we will be servants to Pharaoh — Gen 47:25) |
| fruitful_in_goshen | status | וַיֵּאָחֲזוּ בָהּ וַיִּפְרוּ וַיִּרְבּוּ מְאֹֽד (and they took holding in it, and were fruitful, and multiplied greatly — Gen 47:27) |
| burial_in_canaan_sworn | debit | אַל נָא תִקְבְּרֵנִי בְּמִצְרָֽיִם (bury me not, please, in Egypt — Gen 47:29) |
| bowed_on_the_bed | status | וַיִּשְׁתַּחוּ יִשְׂרָאֵל עַל רֹאשׁ הַמִּטָּֽה (and Israel bowed upon the head of the bed — Gen 47:31) |
| face_fallen_on | status | וַיִּפֹּל יוֹסֵף עַל פְּנֵי אָבִיו וַיֵּבְךְּ עָלָיו… (and Joseph fell on his father's face, and wept on him, and kissed him — Gen 50:1) |
| embalming_forty_days | timer | וַיִּמְלְאוּ לוֹ אַרְבָּעִים יוֹם כִּי כֵּן יִמְלְאוּ יְמֵי… (and forty days were fulfilled for him, for so are fulfilled the days of the embalmed — Gen 50:3) |
| egypt_wept_seventy | timer | וַיִּבְכּוּ אֹתוֹ מִצְרַיִם שִׁבְעִים יֽוֹם (and Egypt wept for him seventy days — Gen 50:3) |
| burial_leave_asked | status | וְעַתָּה אֶֽעֱלֶה נָּא וְאֶקְבְּרָה אֶת אָבִי וְאָשֽׁוּבָה (and now let me go up, please, and bury my father, and I will return — Gen 50:5) |
| leave_granted | status | עֲלֵה וּקְבֹר אֶת אָבִיךָ כַּאֲשֶׁר הִשְׁבִּיעֶֽךָ (go up and bury your father, as he made you swear — Gen 50:6) |
| funeral_ascended | status | וַיַּעַל יוֹסֵף לִקְבֹּר אֶת אָבִיו (and Joseph went up to bury his father — Gen 50:7) |
| seven_days_mourning | timer | וַיַּעַשׂ לְאָבִיו אֵבֶל שִׁבְעַת יָמִֽים (and he made a mourning for his father seven days — Gen 50:10) |
| abel_mizraim_named | status | עַל כֵּן קָרָא שְׁמָהּ אָבֵל מִצְרַיִם (therefore its name was called Abel‑mizraim — Gen 50:11) |
| returned_to_egypt | status | וַיָּשָׁב יוֹסֵף מִצְרַיְמָה הוּא וְאֶחָיו (and Joseph returned to Egypt, he and his brothers — Gen 50:14) |
| feared_joseph | status | לוּ יִשְׂטְמֵנוּ יוֹסֵף וְהָשֵׁב יָשִׁיב לָנוּ אֵת כָּל… (perhaps Joseph will hate us, and will surely repay us all the evil — Gen 50:15) |
| forgiveness_asked | status | אָנָּא שָׂא נָא פֶּשַׁע אַחֶיךָ וְחַטָּאתָם (forgive, please, the transgression of your brothers and their sin — Gen 50:17) |
| forgiven | status | אַל תִּירָאוּ כִּי הֲתַחַת אֱלֹהִים אָֽנִי (fear not, for am I in God's place — Gen 50:19) |
| dwelt_in_egypt | status | וַיְחִי יוֹסֵף מֵאָה וָעֶשֶׂר שָׁנִֽים (and Joseph lived a hundred and ten years — Gen 50:22) |
| born_on_the_knees | status | גַּם בְּנֵי מָכִיר בֶּן מְנַשֶּׁה יֻלְּדוּ עַל בִּרְכֵּי… (also the sons of Machir son of Manasseh were born on Joseph's knees — Gen 50:23) |
| visitation_promised | heaven | וֵֽאלֹהִים פָּקֹד יִפְקֹד אֶתְכֶם וְהֶעֱלָה אֶתְכֶם מִן… (and God will surely visit you, and bring you up from this land — Gen 50:24) |
| bones_oath | debit | וַיַּשְׁבַּע יוֹסֵף אֶת בְּנֵי יִשְׂרָאֵל לֵאמֹר (and Joseph made the sons of Israel swear, saying — Gen 50:25) |
| embalmed_and_coffined | status | וַיַּחַנְטוּ אֹתוֹ וַיִּישֶׂם בָּאָרוֹן בְּמִצְרָֽיִם (and they embalmed him, and he was placed in a coffin in Egypt — Gen 50:26) |
| five_years_of_famine_left | timer | וְעוֹד חָמֵשׁ שָׁנִים אֲשֶׁר אֵין חָרִישׁ וְקָצִּֽיר (and there are yet five years in which there will be no plowing and harvest — Gen 45:6) |
| in_force | status | הִנֵּה דַֽם הַבְּרִית אֲשֶׁר כָּרַת יְהוָה עִמָּכֶם עַל… (behold the blood of the covenant which the LORD has cut with you upon all these words — Exod 24:8; the ink binding the words to the act) |
| rule_installed | status | וְֽהָיְתָה לִבְנֵי יִשְׂרָאֵל לְחֻקַּת מִשְׁפָּט (and it shall be to the children of Israel a statute of judgment — Num 27:11) |
| declaration_owed | debit | לִפְרֹשׁ לָהֶם עַל פִּי יְהוָֽה (to be declared to them by the mouth of the LORD — Lev 24:12) |
| passover_in_its_time | status | אֶת הַפָּסַח בְּמוֹעֲדֽוֹ (the Passover in its appointed time — Num 9:2) |
| waits_for_the_word | body | עִמְדוּ וְאֶשְׁמְעָה (stand, and I will hear — Num 9:8; Onkelos: wait until I hear) |
| second_passover_due | debit | וְעָשָׂה פֶסַח לַיהוָֽה (he shall keep a Passover to the LORD — Num 9:10) |
| warned_specifying_the_labor | status | הַמֹּצְאִים אֹתוֹ מְקֹשֵׁשׁ עֵצִים (those who found him gathering wood — Num 15:33; the Sifrei: they warned him, of the kind of his labor) |
| holding_owed | debit | תְּנָה לָּנוּ אֲחֻזָּה בְּתוֹךְ אֲחֵי אָבִֽינוּ (give us a holding among our father's brothers — Num 27:4) |
| marries_within_tribe | status | לַטּוֹב בְּעֵינֵיהֶם תִּהְיֶינָה לְנָשִׁים אַךְ… (to whom is good in their eyes they shall be wives, only to the family of the tribe of their father — Num 36:6) |
| inheritance_stayed_in_tribe | status | וַתְּהִי נַחֲלָתָן עַל מַטֵּה מִשְׁפַּחַת אֲבִיהֶֽן (and their inheritance remained on the tribe of the family of their father — Num 36:12) |
| commanded | debit | כַּאֲשֶׁר צִוָּה יְהוָה אֶת מֹשֶׁה וַֽיִּפְקְדֵם (as the LORD commanded Moses, and he counted them — Num 1:19) |
| counted | status | וַיִּֽהְיוּ כָּל הַפְּקֻדִים שֵׁשׁ מֵאוֹת אֶלֶף וּשְׁלֹשֶׁת… (and all the counted were six hundred thousand and three thousand and five hundred and fifty — Num 1:46) |
| arrayed_by_banners | status | כֵּֽן חָנוּ לְדִגְלֵיהֶם וְכֵן נָסָעוּ (so they camped by their banners and so they journeyed — Num 2:34) |
| given_to_aaron | status | וְנָתַתָּה אֶת הַלְוִיִּם לְאַהֲרֹן וּלְבָנָיו נְתוּנִם… (and you shall give the Levites to Aaron and his sons: given, given are they to him from among the children of Israel — Num 3:9) |
| substituted_for_the_firstborn | status | תַּחַת כָּל בְּכוֹר פֶּטֶר רֶחֶם מִבְּנֵי יִשְׂרָאֵל (instead of every firstborn, opener of the womb, of the children of Israel — Num 3:12) |
| redeemed | status | וַיִּקַּח מֹשֶׁה אֵת כֶּסֶף הַפִּדְיוֹם מֵאֵת הָעֹדְפִים… (and Moses took the redemption money from those who exceeded the redeemed of the Levites — Num 3:49) |
| work_counted | status | וַיִּהְיוּ פְּקֻדֵיהֶם שְׁמֹנַת אֲלָפִים וַחֲמֵשׁ מֵאוֹת… (and their counted were eight thousand five hundred and eighty — Num 4:48) |
| sent_outside_the_camp | status | וַיְשַׁלְּחוּ אוֹתָם אֶל מִחוּץ לַֽמַּחֲנֶה (and sent them out, outside the camp — Num 5:4) |
| wagons_assigned | transfer | וַיִּתֵּן אוֹתָם אֶל הַלְוִיִּֽם (and gave them to the Levites — Num 7:6) |
| dedication_brought | debit | וַיַּקְרִיבוּ הַנְּשִׂאִים אֵת חֲנֻכַּת הַמִּזְבֵּחַ… (and the princes brought near the dedication of the altar on the day it was anointed — Num 7:10) |
| dedication_offered | status | וַיְהִי הַמַּקְרִיב בַּיּוֹם הָרִאשׁוֹן אֶת קָרְבָּנוֹ… (and he who brought near his offering on the first day was Nahshon son of Amminadab of the tribe of Judah — Num 7:12) |
| tested_by_the_waters | status | וְהִשְׁקָהּ אֶת הַמַּיִם וְהָיְתָה אִֽם נִטְמְאָה… (and he shall make her drink the water… and the woman shall be a curse among her people — Num 5:27) |
| forbidden_to_her_husband | status | זֹאת תּוֹרַת הַקְּנָאֹת אֲשֶׁר תִּשְׂטֶה אִשָּׁה תַּחַת… (this is the law of jealousies, when a wife goes aside under her husband and is defiled — Num 5:29) |
| ketubah_forfeited | transfer | וְהָאִשָּׁה הַהִוא תִּשָּׂא אֶת עֲוֺנָֽהּ (and that woman shall bear her iniquity — Num 5:31) |
| nazirite_vow_bound | status | כִּי יַפְלִא לִנְדֹּר נֶדֶר נָזִיר לְהַזִּיר לַֽיהוָֽה (when a man or woman shall clearly utter a vow, the vow of a nazirite, to separate himself to the LORD — Num 6:2) |
| nazirite_term_fulfilled | status | וְזֹאת תּוֹרַת הַנָּזִיר בְּיוֹם מְלֹאת יְמֵי נִזְרוֹ… (and this is the law of the nazirite on the day the days of his separation are fulfilled — Num 6:13) |
| count_voided | status | וְהַיָּמִים הָרִאשֹׁנִים יִפְּלוּ כִּי טָמֵא נִזְרֽוֹ (and the former days shall fall, for his separation was defiled — Num 6:12) |
| blessed_by_the_priests | status | וְשָׂמוּ אֶת שְׁמִי עַל בְּנֵי יִשְׂרָאֵל וַאֲנִי אֲבָרֲכֵֽם (and they shall put My name upon the children of Israel, and I will bless them — Num 6:27) |
| spoken_to_from_the_ark | status | וַיִּשְׁמַע אֶת הַקּוֹל מִדַּבֵּר אֵלָיו מֵעַל הַכַּפֹּרֶת… (and he heard the Voice speaking itself to him from above the ark‑cover that is upon the ark of the testimony, from between the two cherubim — Num 7:89) |
| wagons_brought | status | וַיָּבִיאוּ אֶת קָרְבָּנָם לִפְנֵי יְהוָה שֵׁשׁ עֶגְלֹת צָב… (and they brought their offering before the LORD: six covered wagons and twelve oxen… and they brought them before the tabernacle — Num 7:3) |
| plea_made | status | וַיֹּאמֶר אַל נָא תַּעֲזֹב אֹתָנוּ (and he said: leave us not, I pray — Num 10:31) |
| journey_of_three_days | timer | וַיִּסְעוּ מֵהַר יְהוָה דֶּרֶךְ שְׁלֹשֶׁת יָמִים וַאֲרוֹן… (and they journeyed from the mountain of the LORD three days' journey — Num 10:33) |
| fire_sank | status | וַיִּצְעַק הָעָם אֶל מֹשֶׁה וַיִּתְפַּלֵּל מֹשֶׁה אֶל… (and the people cried to Moses, and Moses prayed to the LORD, and the fire sank — Num 11:2) |
| lusted | status | וְהָֽאסַפְסֻף אֲשֶׁר בְּקִרְבּוֹ הִתְאַוּוּ תַּאֲוָה (and the rabble that was among them lusted a lust — Num 11:4) |
| flesh_for_a_month | timer | לֹא יוֹם אֶחָד תֹּאכְלוּן וְלֹא יוֹמָיִם וְלֹא חֲמִשָּׁה… (not one day you shall eat, nor two days, nor five days, nor ten days, nor twenty days — Num 11:19) |
| spirit_rested | status | וַיְהִי כְּנוֹחַ עֲלֵיהֶם הָרוּחַ וַיִּֽתְנַבְּאוּ וְלֹא… (and it was, when the spirit rested on them, they prophesied, and did not continue — Num 11:25) |
| evil_speech_spoken | status | וַתְּדַבֵּר מִרְיָם וְאַהֲרֹן בְּמֹשֶׁה (and Miriam spoke, and Aaron, against Moses — Num 12:1) |
| stricken_with_leprosy | status | וְהִנֵּה מִרְיָם מְצֹרַעַת כַּשָּׁלֶג (and behold Miriam was leprous as snow — Num 12:10) |
| journey_halted | debit | וְהָעָם לֹא נָסַע עַד הֵאָסֵף מִרְיָֽם (and the people did not journey until Miriam was gathered in — Num 12:15) |
| sent_to_spy | status | וַיִּשְׁלַח אֹתָם מֹשֶׁה מִמִּדְבַּר פָּארָן עַל פִּי… (and Moses sent them from the wilderness of Paran by the mouth of the LORD, all of them men, heads of the children of Israel — Num 13:3) |
| spied_forty_days | timer | וַיָּשֻׁבוּ מִתּוּר הָאָרֶץ מִקֵּץ אַרְבָּעִים יֽוֹם (and they returned from spying out the land at the end of forty days — Num 13:25) |
| evil_report_spread | status | וַיּוֹצִיאוּ דִּבַּת הָאָרֶץ אֲשֶׁר תָּרוּ אֹתָהּ אֶל… (and they brought out an evil report of the land which they had spied to the children of Israel, saying — Num 13:32) |
| pardoned | status | וַיֹּאמֶר יְהוָה סָלַחְתִּי כִּדְבָרֶֽךָ (and the LORD said: I have pardoned according to your word — Num 14:20) |
| carcasses_fall_in_the_wilderness | timer | וּבְנֵיכֶם יִהְיוּ רֹעִים בַּמִּדְבָּר אַרְבָּעִים שָׁנָה… (and your sons shall be shepherds in the wilderness forty years and bear your faithlessness until your carcasses are consumed in the wilderness — Num 14:33) |
| presumed_to_go_up | status | וַיַּעְפִּלוּ לַעֲלוֹת אֶל רֹאשׁ הָהָר וַאֲרוֹן בְּרִית… (and they presumed to go up to the top of the mountain, but the ark of the covenant of the LORD and Moses did not depart from the midst of the camp — Num 14:44) |
| libation_owed | debit | וְהִקְרִיב הַמַּקְרִיב קָרְבָּנוֹ לַֽיהוָה מִנְחָה סֹלֶת… (and he who brings his offering to the LORD shall bring a meal offering of a tenth of fine flour mixed with a quarter of the hin of oil — Num 15:4) |
| gathered_against | status | וַיִּֽקָּהֲלוּ עַל מֹשֶׁה וְעַֽל אַהֲרֹן וַיֹּאמְרוּ… (and they gathered against Moses and against Aaron and said to them: too much for you — Num 16:3) |
| censers_test_awaited | timer | וּתְנוּ בָהֵן אֵשׁ וְשִׂימוּ עֲלֵיהֶן קְטֹרֶת לִפְנֵי… (and put fire in them and put incense on them before the LORD tomorrow; and the man whom the LORD chooses, he is the holy one — Num 16:7) |
| altar_plated | status | אֵת מַחְתּוֹת הַֽחַטָּאִים הָאֵלֶּה בְּנַפְשֹׁתָם וְעָשׂוּ… (the censers of these sinners against their own souls; and let them be made beaten plates, a covering for the altar — Num 17:3) |
| staff_budding_awaited | timer | וַיַּנַּח מֹשֶׁה אֶת הַמַּטֹּת לִפְנֵי יְהוָה בְּאֹהֶל… (and Moses laid the staffs before the LORD in the tent of the testimony — Num 17:22) |
| staff_budded | status | וַיְהִי מִֽמָּחֳרָת וַיָּבֹא מֹשֶׁה אֶל אֹהֶל הָעֵדוּת… (and it was on the morrow, Moses came into the tent of the testimony, and behold, the staff of Aaron for the house of Levi had budded — Num 17:23) |
| kept_for_a_sign | status | וַיֹּאמֶר יְהוָה אֶל מֹשֶׁה הָשֵׁב אֶת מַטֵּה אַהֲרֹן… (and the LORD said to Moses: return Aaron's staff before the testimony for a keeping, for a sign to the sons of rebellion — Num 17:25) |
| watch_owed | status | וּשְׁמַרְתֶּם אֵת מִשְׁמֶרֶת הַקֹּדֶשׁ וְאֵת מִשְׁמֶרֶת… (and you shall keep the watch of the holy and the watch of the altar, and there shall be no more wrath upon the children of Israel — Num 18:5) |
| priestly_dues_granted | status | וַיְדַבֵּר יְהוָה אֶֽל אַהֲרֹן וַאֲנִי הִנֵּה נָתַתִּֽי… (and the LORD spoke to Aaron: and I, behold, I have given you the watch of My terumot, of all the hallowed things of the children of Israel; to you I have given them for anointing and to your sons, an everlasting statute — Num 18:8) |
| covenant_of_salt | status | כֹּל תְּרוּמֹת הַקֳּדָשִׁים אֲשֶׁר יָרִימוּ בְנֵֽי… (all the terumot of the holy things which the children of Israel lift to the LORD I have given you and your sons and your daughters with you, an everlasting statute: a covenant of salt forever — Num 18:19) |
| inheritance_barred | block | וַיֹּאמֶר יְהוָה אֶֽל אַהֲרֹן בְּאַרְצָם לֹא תִנְחָל… (and the LORD said to Aaron: in their land you shall not inherit, and you shall have no portion among them; I am your portion and your inheritance among the children of Israel — Num 18:20) |
| tithe_granted | status | וְלִבְנֵי לֵוִי הִנֵּה נָתַתִּי כָּל מַֽעֲשֵׂר… (and to the sons of Levi, behold, I have given all the tithe in Israel for an inheritance in exchange for their service which they serve, the service of the tent of meeting — Num 18:21) |
| terumah_of_the_tithe_owed | status | וְאֶל הַלְוִיִּם תְּדַבֵּר וְאָמַרְתָּ אֲלֵהֶם כִּֽי… (and to the Levites you shall speak and say to them: when you take from the children of Israel the tithe which I have given you from them for your inheritance, you shall lift from it a terumah of the LORD, a tithe from the tithe — Num 18:26) |
| barred_from_the_land | heaven | לָכֵן לֹא תָבִיאוּ אֶת הַקָּהָל הַזֶּה אֶל הָאָרֶץ (therefore you shall not bring this assembly into the land — Num 20:12) |
| garments_transferred | transfer | וַיַּפְשֵׁט מֹשֶׁה אֶת אַהֲרֹן אֶת בְּגָדָיו וַיַּלְבֵּשׁ… (and Moses stripped Aaron of his garments and put them on Eleazar his son — Num 20:28) |
| mourned_thirty_days | timer | וַיִּבְכּוּ אֶת אַהֲרֹן שְׁלֹשִׁים יוֹם כֹּל בֵּית… (and they wept for Aaron thirty days, all the house of Israel — Num 20:29) |
| cherem_vowed | debit | וַיִּדַּר יִשְׂרָאֵל נֶדֶר לַיהוָה (and Israel vowed a vow to the LORD — Num 21:2) |
| hormah_named | status | וַיִּקְרָא שֵׁם הַמָּקוֹם חָרְמָה (and he called the name of the place Hormah — Num 21:3) |
| spoke_against_god_and_moses | status | וַיְדַבֵּר הָעָם בֵּאלֹהִים וּבְמֹשֶׁה (and the people spoke against God and against Moses — Num 21:5) |
| serpents_sent | heaven | וַיְשַׁלַּח יְהוָה בָּעָם אֵת הַנְּחָשִׁים הַשְּׂרָפִים (and the LORD sent among the people the fiery serpents — Num 21:6) |
| set_on_the_pole | status | וַיַּעַשׂ מֹשֶׁה נְחַשׁ נְחֹשֶׁת וַיְשִׂמֵהוּ עַל הַנֵּס (and Moses made a serpent of copper and set it on the pole — Num 21:9) |
| well_given | status | הִוא הַבְּאֵר אֲשֶׁר אָמַר יְהוָה לְמֹשֶׁה אֱסֹף אֶת הָעָם… (that is the well of which the LORD said to Moses: assemble the people and I will give them water — Num 21:16) |
| land_possessed | status | וַיִּירַשׁ אֶת אַרְצוֹ מֵאַרְנֹן עַד יַבֹּק (and possessed his land from Arnon to Jabbok — Num 21:24) |
| corpse_unclean_seven_days | timer | הַנֹּגֵעַ בְּמֵת לְכָל נֶפֶשׁ אָדָם וְטָמֵא שִׁבְעַת יָמִים (he who touches the dead of any human soul shall be unclean seven days — Num 19:11) |
| sprinkling_due_third_day | timer | הוּא יִתְחַטָּא בוֹ בַּיּוֹם הַשְּׁלִישִׁי (he shall purify himself with it on the third day — Num 19:12) |
| sprinkling_due_seventh_day | timer | וְעַל הַטָּמֵא בַּיּוֹם הַשְּׁלִישִׁי וּבַיּוֹם… (on the unclean on the third day and on the seventh day, and he shall purify him on the seventh day — Num 19:19) |
| not_purified | status | וְאִם לֹא יִתְחַטָּא בַּיּוֹם הַשְּׁלִישִׁי וּבַיּוֹם… (if he does not purify himself on the third day and on the seventh day he shall not be clean — Num 19:12) |
| tent_unclean | status | אָדָם כִּי יָמוּת בְּאֹהֶל כָּל הַבָּא אֶל הָאֹהֶל וְכָל… (a man who dies in a tent: everyone who comes into the tent and everything in the tent shall be unclean seven days — Num 19:14) |
| open_vessel_unclean | status | וְכֹל כְּלִי פָתוּחַ אֲשֶׁר אֵין צָמִיד פָּתִיל עָלָיו… (and every open vessel that has no cord‑bound cover upon it is unclean — Num 19:15) |
| ashes_kept_for_niddah_water | status | וְהָיְתָה לַעֲדַת בְּנֵי יִשְׂרָאֵל לְמִשְׁמֶרֶת לְמֵי… (and it shall be for the congregation of the children of Israel for a keeping, for waters of niddah: it is a sin offering — Num 19:9) |
| feared | status | וַיָּגָר מוֹאָב מִפְּנֵי הָעָם מְאֹד (and Moab feared greatly before the people — Num 22:3) |
| loathed | status | וַיָּקָץ מוֹאָב מִפְּנֵי בְּנֵי יִשְׂרָאֵל (and Moab loathed the children of Israel — Num 22:3) |
| cursing_barred | block | לֹא תָאֹר אֶת הָעָם כִּי בָרוּךְ הוּא (you shall not curse the people, for it is blessed — Num 22:12) |
| bound_to_the_word | status | אַךְ אֶת הַדָּבָר אֲשֶׁר אֲדַבֵּר אֵלֶיךָ אֹתוֹ תַעֲשֶׂה (only the word that I speak to you, that you shall do — Num 22:20) |
| adversary_in_the_way | heaven | וַיִּתְיַצֵּב מַלְאַךְ יְהוָה בַּדֶּרֶךְ לְשָׂטָן לוֹ (and the angel of the LORD stationed himself in the way as an adversary to him — Num 22:22) |
| mouth_opened | heaven | וַיִּפְתַּח יְהוָה אֶת פִּי הָאָתוֹן (and the LORD opened the mouth of the she‑ass — Num 22:28) |
| eyes_uncovered | status | וַיְגַל יְהוָה אֶת עֵינֵי בִלְעָם (and the LORD uncovered Balaam's eyes — Num 22:31) |
| altars_built | status | בְּנֵה לִי בָזֶה שִׁבְעָה מִזְבְּחֹת (build me here seven altars — Num 23:1) |
| word_put_in_mouth | heaven | וַיָּשֶׂם יְהוָה דָּבָר בְּפִי בִלְעָם (and the LORD put a word in Balaam's mouth — Num 23:5) |
| oracle_blessed | heaven | הִנֵּה בָרֵךְ לָקָחְתִּי וּבֵרֵךְ וְלֹא אֲשִׁיבֶנָּה (behold, to bless I have received; He has blessed, and I cannot turn it back — Num 23:20) |
| counsel_given | status | לְכָה אִיעָצְךָ אֲשֶׁר יַעֲשֶׂה הָעָם הַזֶּה לְעַמְּךָ… (come, I will counsel you what this people will do to your people in the end of days — Num 24:14) |
| whored_after | status | וַיָּחֶל הָעָם לִזְנוֹת אֶל בְּנוֹת מוֹאָב (and the people began to whore after the daughters of Moab — Num 25:1) |
| bowed_to_their_gods | status | וַיֹּאכַל הָעָם וַיִּשְׁתַּחֲווּ לֵאלֹהֵיהֶן (and the people ate and bowed to their gods — Num 25:2) |
| yoked_to_baal_peor | status | וַיִּצָּמֶד יִשְׂרָאֵל לְבַעַל פְּעוֹר (and Israel yoked itself to Baal‑peor — Num 25:3) |
| cohabits_with_an_aramean | body | וַיַּקְרֵב אֶל אֶחָיו אֶת הַמִּדְיָנִית לְעֵינֵי מֹשֶׁה (and brought near to his brothers the Midianite woman before the eyes of Moses — Num 25:6) |
| covenant_of_peace | heaven | הִנְנִי נֹתֵן לוֹ אֶת בְּרִיתִי שָׁלוֹם (behold, I give him My covenant of peace — Num 25:12) |
| musaf_owed | debit | עֹלַת שַׁבַּת בְּשַׁבַּתּוֹ עַל עֹלַת הַתָּמִיד וְנִסְכָּֽהּ (the burnt offering of the Sabbath on its Sabbath, beside the continual burnt offering and its libation — Num 28:10) |
| vow_bound | debit | לֹא יַחֵל דְּבָרוֹ כְּכָל הַיֹּצֵא מִפִּיו יַעֲשֶֽׂה (he shall not profane his word; according to all that proceeds out of his mouth he shall do — Num 30:3) |
| vow_confirmed | status | וְקָמוּ כָּל נְדָרֶיהָ (then all her vows shall stand — Num 30:5) |
| vow_annulled | heaven | וַֽיהוָה יִֽסְלַח לָהּ כִּי הֵנִיא אָבִיהָ אֹתָֽהּ (and the LORD will forgive her, because her father restrained her — Num 30:6) |
| iniquity_borne | heaven | וְנָשָׂא אֶת עֲוֺנָֽהּ (then he shall bear her iniquity — Num 30:16) |
| heave_offering_given | transfer | וַיִּתֵּן מֹשֶׁה אֶת מֶכֶס תְּרוּמַת יְהוָה לְאֶלְעָזָר… (and Moses gave the tribute, the LORD's heave‑offering, to Eleazar the priest — Num 31:41) |
| levites_portion_given | transfer | וְנָתַתָּה אֹתָם לַלְוִיִּם שֹׁמְרֵי מִשְׁמֶרֶת מִשְׁכַּן… (and you shall give them to the Levites who keep the charge of the tabernacle of the LORD — Num 31:30) |
| memorial_before_the_lord | status | זִכָּרוֹן לִבְנֵֽי יִשְׂרָאֵל לִפְנֵי יְהוָֽה (a memorial for the children of Israel before the LORD — Num 31:54) |
| clear_before_the_lord_and_israel | status | וִהְיִיתֶם נְקִיִּים מֵיְהוָה וּמִיִּשְׂרָאֵל (and you shall be clear before the LORD and before Israel — Num 32:22) |
| journeys_recorded | status | וַיִּכְתֹּב מֹשֶׁה אֶת מוֹצָאֵיהֶם לְמַסְעֵיהֶם (and Moses wrote their goings out by their journeys — Num 33:2) |
| judgments_executed_on_their_gods | status | וּבֵאלֹהֵיהֶם עָשָׂה יְהוָה שְׁפָטִֽים (and on their gods the LORD executed judgments — Num 33:4) |
| borders_declared | status | זֹאת הָאָרֶץ אֲשֶׁר תִּפֹּל לָכֶם בְּֽנַחֲלָה אֶרֶץ… (this is the land that shall fall to you as an inheritance, the land of Canaan by its borders — Num 34:2) |
| dividers_named | status | אֵלֶּה שְׁמוֹת הָֽאֲנָשִׁים אֲשֶׁר יִנְחֲלוּ לָכֶם אֶת… (these are the names of the men who shall divide the land for you — Num 34:17) |
| dwells_in_refuge | body | וְיָשַׁב בָּהּ עַד מוֹת הַכֹּהֵן הַגָּדֹל אֲשֶׁר מָשַׁח… (and he shall dwell in it until the death of the high priest who was anointed with the holy oil — Num 35:25) |
| returns_to_his_possession | status | וְאַחֲרֵי מוֹת הַכֹּהֵן הַגָּדֹל יָשׁוּב הָרֹצֵחַ אֶל אֶרֶץ… (and after the death of the high priest the manslayer shall return to the land of his possession — Num 35:28) |
| land_polluted_by_blood | status | כִּי הַדָּם הוּא יַחֲנִיף אֶת הָאָרֶץ (for the blood, it pollutes the land — Num 35:33) |
| judges_charged | status | וָאֲצַוֶּה אֶת שֹׁפְטֵיכֶם בָּעֵת הַהִוא לֵאמֹר שָׁמֹעַ… (and I charged your judges at that time, saying: hear between your brothers and judge righteously — Deut 1:16) |
| torah_expounded | status | הוֹאִיל מֹשֶׁה בֵּאֵר אֶת הַתּוֹרָה הַזֹּאת (Moses undertook to expound this Torah — Deut 1:5) |
| contending_barred | block | אַל תִּתְגָּרוּ בָם (do not contend with them — Deut 2:5) |
| adding_barred | block | לֹא תֹסִפוּ עַל הַדָּבָר אֲשֶׁר אָנֹכִי מְצַוֶּה אֶתְכֶם… (you shall not add to the word which I command you, nor diminish from it — Deut 4:2) |
| covenant_declared | status | וַיַּגֵּד לָכֶם אֶת בְּרִיתוֹ אֲשֶׁר צִוָּה אֶתְכֶם… (and he declared to you his covenant which he commanded you to do, the ten words — Deut 4:13) |
| heaven_and_earth_witness | status | הַעִידֹתִי בָכֶם הַיּוֹם אֶת הַשָּׁמַיִם וְאֶת הָאָרֶץ (I call heaven and earth to witness against you this day — Deut 4:26) |
| cities_set_apart | status | אָז יַבְדִּיל מֹשֶׁה שָׁלֹשׁ עָרִים (then Moses set apart three cities — Deut 4:41) |
| other_gods_barred | block | לֹא יִהְיֶה לְךָ אֱלֹהִים אֲחֵרִים עַל פָּנָֽיַ (you shall have no other gods before me — Deut 5:7) |
| coveting_barred | block | וְלֹא תַחְמֹד אֵשֶׁת רֵעֶךָ (and you shall not covet your neighbor's wife — Deut 5:21) |
| torah_through_moses | status | וְאַתְּ תְּדַבֵּר אֵלֵינוּ אֵת כָּל אֲשֶׁר יְדַבֵּר יְהוָה… (and you speak to us all that the LORD our God speaks to you, and we will hear and do — Deut 5:27) |
| returned_to_tents | status | לֵךְ אֱמֹר לָהֶם שׁוּבוּ לָכֶם לְאָהֳלֵיכֶֽם (go say to them: return to your tents — Deut 5:30) |
| shema_commanded | status | שְׁמַע יִשְׂרָאֵל יְהוָה אֱלֹהֵינוּ יְהוָה אֶחָֽד (hear, O Israel: the LORD our God, the LORD is one — Deut 6:4) |
| test_barred | block | לֹא תְנַסּוּ אֶת יְהוָה אֱלֹהֵיכֶם (you shall not test the LORD your God — Deut 6:16) |
| favor_barred | block | וְלֹא תְחָנֵּֽם (and show them no favor — Deut 7:2) |
| pity_barred | block | לֹא תָחֹס עֵֽינְךָ עֲלֵיהֶם (your eye shall not pity them — Deut 7:16) |
| house_abomination_barred | block | וְלֹא תָבִיא תֽוֹעֵבָה אֶל בֵּיתֶךָ (and you shall not bring an abomination into your house — Deut 7:26) |
| blessings_for_hearing | heaven | וְשָׁמַר יְהוָה אֱלֹהֶיךָ לְךָ אֶֽת הַבְּרִית וְאֶת הַחֶסֶד (the LORD your God will keep for you the covenant and the kindness — Deut 7:12) |
| bless_after_eating_commanded | status | וְאָכַלְתָּ וְשָׂבָעְתָּ וּבֵֽרַכְתָּ (and you shall eat and be satisfied and bless — Deut 8:10) |
| forgetting_barred | block | הִשָּׁמֶר לְךָ פֶּן תִּשְׁכַּח (take heed to yourself lest you forget — Deut 8:11) |
| destruction_halved | status | הִתְאַנַּף יְהוָה מְאֹד לְהַשְׁמִידוֹ (the LORD was very angry, to destroy him — Deut 9:20) |
| fragments_in_the_ark | status | וְשַׂמְתָּם בָּאָרֽוֹן (and you shall put them in the ark — Deut 10:2) |
| fear_of_heaven_asked | status | לְיִרְאָה אֶת יְהוָה אֱלֹהֶיךָ (to fear the LORD your God — Deut 10:12) |
| heart_circumcision_commanded | status | וּמַלְתֶּם אֵת עָרְלַת לְבַבְכֶם (and you shall circumcise the foreskin of your heart — Deut 10:16) |
| stiffening_barred | block | וְעָרְפְּכֶם לֹא תַקְשׁוּ עֽוֹד (and your neck you shall not stiffen any more — Deut 10:16) |
| cleaving_commanded | status | וּבוֹ תִדְבָּק (and to Him you shall cleave — Deut 10:20) |
| rain_in_its_season | heaven | וְנָתַתִּי מְטַֽר אַרְצְכֶם בְּעִתּוֹ (and I will give the rain of your land in its season — Deut 11:14) |
| heavens_shut_for_turning | heaven | וְעָצַר אֶת הַשָּׁמַיִם וְלֹֽא יִהְיֶה מָטָר (and He will shut up the heavens and there will be no rain — Deut 11:17) |
| yoke_of_the_commandments_accepted | status | וְהָיָה אִם שָׁמֹעַ תִּשְׁמְעוּ אֶל מִצְוֺתַי (and it shall be, if you hearken, hearken to My commandments — Deut 11:13) |
| blessing_and_curse_set | status | רְאֵה אָנֹכִי נֹתֵן לִפְנֵיכֶם הַיּוֹם בְּרָכָה וּקְלָלָֽה (see, I set before you today a blessing and a curse — Deut 11:26) |
| gerizim_ebal_ceremony_owed | debit | וְנָתַתָּה אֶת הַבְּרָכָה עַל הַר גְּרִזִים וְאֶת… (and you shall set the blessing on Mount Gerizim and the curse on Mount Ebal — Deut 11:29) |
| name_erasure_barred | block | לֹֽא תַעֲשׂוּן כֵּן לַיהוָה אֱלֹהֵיכֶֽם (you shall not do so to the LORD your God — Deut 12:4) |
| place_chosen_required | status | אֶל הַמָּקוֹם אֲשֶׁר יִבְחַר יְהוָה אֱלֹֽהֵיכֶם מִכָּל… (to the place which the LORD your God will choose from all your tribes to put His name there — Deut 12:5) |
| rejoicing_before_the_lord_commanded | status | וַאֲכַלְתֶּם שָׁם לִפְנֵי יְהוָה אֱלֹֽהֵיכֶם וּשְׂמַחְתֶּם (and you shall eat there before the LORD your God, and you shall rejoice — Deut 12:7) |
| profane_slaughter_permitted | status | רַק בְּכָל אַוַּת נַפְשְׁךָ תִּזְבַּח וְאָכַלְתָּ בָשָׂר (only, with all the desire of your soul you may slaughter and eat flesh — Deut 12:15) |
| holy_things_in_the_gates_barred | block | לֹֽא תוּכַל לֶאֱכֹל בִּשְׁעָרֶיךָ (you may not eat within your gates — Deut 12:17) |
| levite_forsaking_barred | block | הִשָּׁמֶר לְךָ פֶּֽן תַּעֲזֹב אֶת הַלֵּוִי (take heed to yourself lest you forsake the Levite — Deut 12:19) |
| foreign_rite_inquiry_barred | block | וּפֶן תִּדְרֹשׁ לֵֽאלֹהֵיהֶם (and lest you inquire after their gods — Deut 12:30) |
| false_prophet_hearing_barred | block | לֹא תִשְׁמַע אֶל דִּבְרֵי הַנָּבִיא הַהוּא (you shall not hearken to the words of that prophet — Deut 13:4) |
| tested_by_the_lord | status | כִּי מְנַסֶּה יְהוָה אֱלֹֽהֵיכֶם אֶתְכֶם (for the LORD your God is testing you — Deut 13:4) |
| israel_hears_and_fears | status | וְכָל יִשְׂרָאֵל יִשְׁמְעוּ וְיִֽרָאוּן (and all Israel shall hear and fear — Deut 13:12) |
| condemned_city_inquiry_required | status | וְדָרַשְׁתָּ וְחָקַרְתָּ וְשָׁאַלְתָּ הֵיטֵב (then you shall inquire and search and ask diligently — Deut 13:15) |
| devoted_thing_cleaving_barred | block | וְלֹֽא יִדְבַּק בְּיָדְךָ מְאוּמָה מִן הַחֵרֶם (and nothing of the devoted thing shall cleave to your hand — Deut 13:18) |
| evil_purged_from_the_midst | body | וּבִֽעַרְתָּ הָרָע מִקִּרְבֶּֽךָ (and you shall purge the evil from your midst — Deut 13:6) |
| city_devoted | destroy | הַחֲרֵם אֹתָהּ וְאֶת כָּל אֲשֶׁר בָּהּ (devoting it and all that is in it — Deut 13:16) |
| cuttings_for_the_dead_barred | block | לֹא תִתְגֹּֽדְדוּ וְלֹֽא תָשִׂימוּ קָרְחָה בֵּין עֵינֵיכֶם… (you shall not cut yourselves nor make baldness between your eyes for the dead — Deut 14:1) |
| abomination_eating_barred | block | לֹא תֹאכַל כָּל תּוֹעֵבָֽה (you shall not eat any abomination — Deut 14:3) |
| carcass_eating_barred | block | לֹא תֹאכְלוּ כָל נְבֵלָה (you shall not eat any carcass — Deut 14:21) |
| second_tithe_owed | status | עַשֵּׂר תְּעַשֵּׂר (tithe, you shall tithe — Deut 14:22) |
| poor_tithe_owed | status | מִקְצֵה שָׁלֹשׁ שָׁנִים (at the end of three years — Deut 14:28) |
| debt_release_owed | status | תַּעֲשֶׂה שְׁמִטָּֽה (you shall make a release — Deut 15:1) |
| exaction_barred | block | לֹֽא יִגֹּשׂ אֶת רֵעֵהוּ וְאֶת אָחִיו (he shall not exact it of his neighbor and his brother — Deut 15:2) |
| hand_opening_commanded | status | פָתֹחַ תִּפְתַּח אֶת יָדְךָ לוֹ (open, you shall open your hand to him — Deut 15:8) |
| hand_shutting_barred | block | לֹא תְאַמֵּץ אֶת לְבָבְךָ וְלֹא תִקְפֹּץ אֶת יָדְךָ (you shall not harden your heart nor shut your hand — Deut 15:7) |
| base_thought_barred | block | הִשָּׁמֶר לְךָ פֶּן יִהְיֶה דָבָר עִם לְבָבְךָ בְלִיַּעַל (beware lest there be a base thought in your heart — Deut 15:9) |
| work_of_the_hand_blessed | heaven | יְבָרֶכְךָ יְהוָה אֱלֹהֶיךָ בְּכָֽל מַעֲשֶׂךָ וּבְכֹל… (the LORD your God will bless you in all your work and in all you put your hand to — Deut 15:10) |
| furnishing_commanded | status | הַעֲנֵיק תַּעֲנִיק לוֹ מִצֹּאנְךָ וּמִֽגָּרְנְךָ… (furnish, you shall furnish him from your flock, your threshing floor and your winepress — Deut 15:14) |
| empty_sending_barred | block | לֹא תְשַׁלְּחֶנּוּ רֵיקָֽם (you shall not send him away empty — Deut 15:13) |
| severance_gift_owed | debit | אֲשֶׁר בֵּרַכְךָ יְהוָה אֱלֹהֶיךָ תִּתֶּן לֽוֹ (of that with which the LORD your God has blessed you, you shall give him — Deut 15:14) |
| serves_for_ever | status | וְהָיָה לְךָ עֶבֶד עוֹלָם (and he shall be your servant for ever — Deut 15:17) |
| firstling_sanctification_commanded | status | הַזָּכָר תַּקְדִּישׁ לַיהוָה אֱלֹהֶיךָ (the male you shall sanctify to the LORD your God — Deut 15:19) |
| firstling_work_and_shearing_barred | block | לֹא תַעֲבֹד בִּבְכֹר שׁוֹרֶךָ וְלֹא תָגֹז בְּכוֹר צֹאנֶֽךָ (you shall do no work with the firstling of your ox nor shear the firstling of your flock — Deut 15:19) |
| passover_at_the_place_commanded | status | תִּזְבַּח אֶת הַפֶּסַח בָּעָרֶב (you shall sacrifice the Passover at evening — Deut 16:6) |
| passover_in_the_gates_barred | block | לֹא תוּכַל לִזְבֹּחַ אֶת הַפָּסַח בְּאַחַד שְׁעָרֶיךָ (you may not sacrifice the Passover within one of your gates — Deut 16:5) |
| leaven_with_the_passover_barred | block | לֹא תֹאכַל עָלָיו חָמֵץ (you shall not eat leaven with it — Deut 16:3) |
| flesh_till_morning_barred | block | וְלֹא יָלִין מִן הַבָּשָׂר (none of the flesh shall remain overnight — Deut 16:4) |
| seventh_day_assembly_commanded | status | וּבַיּוֹם הַשְּׁבִיעִי עֲצֶרֶת לַיהוָה אֱלֹהֶיךָ לֹא… (and on the seventh day a solemn assembly to the LORD your God, you shall do no work — Deut 16:8) |
| weeks_at_the_place_commanded | status | וְעָשִׂיתָ חַג שָׁבֻעוֹת לַיהוָה אֱלֹהֶיךָ (and you shall keep the feast of weeks to the LORD your God — Deut 16:10) |
| booths_at_the_place_commanded | status | חַג הַסֻּכֹּת תַּעֲשֶׂה לְךָ שִׁבְעַת יָמִים (the feast of booths you shall keep for yourself seven days — Deut 16:13) |
| three_pilgrimages_commanded | status | שָׁלוֹשׁ פְּעָמִים בַּשָּׁנָה יֵרָאֶה כָל זְכוּרְךָ (three times a year all your males shall appear — Deut 16:16) |
| empty_appearance_barred | block | וְלֹא יֵרָאֶה אֶת פְּנֵי יְהוָה רֵיקָֽם (and none shall appear before the LORD empty — Deut 16:16) |
| judges_and_officers_commanded | status | שֹׁפְטִים וְשֹֽׁטְרִים תִּֽתֶּן לְךָ בְּכָל שְׁעָרֶיךָ (judges and officers you shall set for yourself in all your gates — Deut 16:18) |
| judgment_wresting_barred | block | לֹא תַטֶּה מִשְׁפָּט (you shall not wrest judgment — Deut 16:19) |
| person_respecting_barred | block | לֹא תַכִּיר פָּנִים (you shall not respect persons — Deut 16:19) |
| justice_pursuit_commanded | status | צֶדֶק צֶדֶק תִּרְדֹּף (justice, justice you shall pursue — Deut 16:20) |
| asherah_beside_the_altar_barred | block | לֹֽא תִטַּע לְךָ אֲשֵׁרָה כָּל עֵץ אֵצֶל מִזְבַּח (you shall not plant for yourself an asherah of any tree beside the altar — Deut 16:21) |
| pillar_barred | block | וְלֹֽא תָקִים לְךָ מַצֵּבָה (and you shall not set up for yourself a pillar — Deut 16:22) |
| blemished_offering_barred | block | לֹא תִזְבַּח לַיהוָה אֱלֹהֶיךָ שׁוֹר וָשֶׂה אֲשֶׁר יִהְיֶה… (you shall not sacrifice to the LORD your God an ox or a sheep which has a blemish — Deut 17:1) |
| idolater_inquiry_required | status | וְשָׁמָעְתָּ וְדָרַשְׁתָּ הֵיטֵב (and you hear and inquire well — Deut 17:4) |
| two_witnesses_required | status | עַל פִּי שְׁנַיִם עֵדִים אוֹ שְׁלֹשָׁה עֵדִים יוּמַת הַמֵּת (by the mouth of two witnesses or three witnesses shall the dead die — Deut 17:6) |
| one_witness_barred | block | לֹא יוּמַת עַל פִּי עֵד אֶחָֽד (he shall not die by the mouth of one witness — Deut 17:6) |
| witnesses_hand_first_commanded | status | יַד הָעֵדִים תִּֽהְיֶה בּוֹ בָרִאשֹׁנָה (the hand of the witnesses shall be on him first — Deut 17:7) |
| high_court_at_the_place_commanded | status | וְקַמְתָּ וְעָלִיתָ אֶל הַמָּקוֹם (and you shall rise and go up to the place — Deut 17:8) |
| sentence_binding_commanded | status | וְעָשִׂיתָ עַל פִּי הַדָּבָר אֲשֶׁר יַגִּידֽוּ לְךָ (and you shall do according to the word which they tell you — Deut 17:10) |
| turning_from_the_word_barred | block | לֹא תָסוּר מִן הַדָּבָר אֲשֶׁר יַגִּידֽוּ לְךָ יָמִין… (you shall not turn from the word which they tell you, right or left — Deut 17:11) |
| king_from_the_brothers_commanded | status | שׂוֹם תָּשִׂים עָלֶיךָ מֶלֶךְ (set, you shall set a king over you — Deut 17:15) |
| foreign_king_barred | block | לֹא תוּכַל לָתֵת עָלֶיךָ אִישׁ נָכְרִי (you may not set over you a foreigner — Deut 17:15) |
| horses_multiplying_barred | block | רַק לֹא יַרְבֶּה לּוֹ סוּסִים (only he shall not multiply horses for himself — Deut 17:16) |
| return_to_egypt_barred | block | וְלֹֽא יָשִׁיב אֶת הָעָם מִצְרַיְמָה (nor return the people to Egypt — Deut 17:16) |
| wives_multiplying_barred | block | וְלֹא יַרְבֶּה לּוֹ נָשִׁים (and he shall not multiply wives for himself — Deut 17:17) |
| silver_and_gold_multiplying_barred | block | וְכֶסֶף וְזָהָב לֹא יַרְבֶּה לּוֹ מְאֹֽד (and silver and gold he shall not multiply greatly for himself — Deut 17:17) |
| law_copy_commanded | status | וְכָתַב לוֹ אֶת מִשְׁנֵה הַתּוֹרָה הַזֹּאת עַל סֵפֶר (and he shall write for himself a copy of this law on a book — Deut 17:18) |
| heart_lifting_barred | block | לְבִלְתִּי רוּם לְבָבוֹ מֵֽאֶחָיו (that his heart be not lifted above his brothers — Deut 17:20) |
| shoulder_cheeks_maw_owed | status | וְנָתַן לַכֹּהֵן הַזְּרֹעַ וְהַלְּחָיַיִם וְהַקֵּבָֽה (and he shall give the priest the shoulder and the cheeks and the maw — Deut 18:3) |
| first_fleece_owed | status | וְרֵאשִׁית גֵּז צֹאנְךָ תִּתֶּן לּֽוֹ (and the first of the fleece of your flock you shall give him — Deut 18:4) |
| priests_standing_chosen | status | כִּי בוֹ בָּחַר יְהוָה אֱלֹהֶיךָ מִכָּל שְׁבָטֶיךָ לַעֲמֹד… (for the LORD your God chose him of all your tribes to stand and minister — Deut 18:5) |
| levite_service_at_the_place_permitted | status | וְשֵׁרֵת בְּשֵׁם יְהוָה אֱלֹהָיו (and he shall minister in the name of the LORD his God — Deut 18:7) |
| equal_portions_commanded | status | חֵלֶק כְּחֵלֶק יֹאכֵלוּ (portion as portion they shall eat — Deut 18:8) |
| abominations_learning_barred | block | לֹֽא תִלְמַד לַעֲשׂוֹת כְּתוֹעֲבֹת הַגּוֹיִם הָהֵֽם (you shall not learn to do the abominations of those nations — Deut 18:9) |
| passing_through_fire_barred | block | מַעֲבִיר בְּנֽוֹ וּבִתּוֹ בָּאֵשׁ (one who passes his son or his daughter through the fire — Deut 18:10) |
| diviner_barred | block | קֹסֵם קְסָמִים (a diviner of divinations — Deut 18:10) |
| soothsayer_barred | block | מְעוֹנֵן (a soothsayer — Deut 18:10) |
| augur_barred | block | וּמְנַחֵשׁ (and an augur — Deut 18:10) |
| sorcerer_barred | block | וּמְכַשֵּֽׁף (and a sorcerer — Deut 18:10) |
| charmer_barred | block | וְחֹבֵר חָבֶר (and a charmer of charms — Deut 18:11) |
| ghost_consulting_barred | block | וְשֹׁאֵל אוֹב (and one who asks a ghost — Deut 18:11) |
| familiar_spirit_barred | block | וְיִדְּעֹנִי (or a familiar spirit — Deut 18:11) |
| necromancer_barred | block | וְדֹרֵשׁ אֶל הַמֵּתִֽים (or one who inquires of the dead — Deut 18:11) |
| wholeness_commanded | status | תָּמִים תִּֽהְיֶה עִם יְהוָה אֱלֹהֶֽיךָ (whole shall you be with the LORD your God — Deut 18:13) |
| prophet_like_moses_promised | heaven | נָבִיא מִקִּרְבְּךָ מֵאַחֶיךָ כָּמֹנִי יָקִים לְךָ יְהוָה… (a prophet from your midst, of your brothers, like me, the LORD your God will raise up for you — Deut 18:15) |
| prophet_hearkening_commanded | status | אֵלָיו תִּשְׁמָעֽוּן (to him you shall hearken — Deut 18:15) |
| word_required_of_the_hearer | heaven | אָנֹכִי אֶדְרֹשׁ מֵעִמּֽוֹ (I will require it of him — Deut 18:19) |
| false_word_test_declared | status | וְלֹֽא יִהְיֶה הַדָּבָר וְלֹא יָבוֹא הוּא הַדָּבָר אֲשֶׁר… (and the thing does not come to pass — that is the word the LORD has not spoken — Deut 18:22) |
| false_prophet_fear_barred | block | לֹא תָגוּר מִמֶּֽנּוּ (you shall not fear him — Deut 18:22) |
| three_cities_separated_commanded | status | שָׁלוֹשׁ עָרִים תַּבְדִּיל לָךְ (three cities you shall separate for yourself — Deut 19:2) |
| way_prepared_commanded | status | תָּכִין לְךָ הַדֶּרֶךְ (you shall prepare the way for yourself — Deut 19:3) |
| land_divided_in_three_commanded | status | וְשִׁלַּשְׁתָּ אֶת גְּבוּל אַרְצְךָ (and divide into three the border of your land — Deut 19:3) |
| three_more_cities_conditioned | status | וְיָסַפְתָּ לְךָ עוֹד שָׁלֹשׁ עָרִים עַל הַשָּׁלֹשׁ… (you shall add three more cities to these three — Deut 19:9) |
| manslayer_flight_permitted | status | וְזֶה דְּבַר הָרֹצֵחַ אֲשֶׁר יָנוּס שָׁמָּה וָחָי (and this is the word of the manslayer who flees there and lives — Deut 19:4) |
| murderer_extradition_commanded | status | וְשָֽׁלְחוּ זִקְנֵי עִירוֹ וְלָקְחוּ אֹתוֹ מִשָּׁם (the elders of his city shall send and take him from there — Deut 19:12) |
| murderer_pity_barred | block | לֹא תָחוֹס עֵֽינְךָ עָלָיו (your eye shall not pity him — Deut 19:13) |
| innocent_blood_purge_commanded | status | וּבִֽעַרְתָּ דַֽם הַנָּקִי מִיִּשְׂרָאֵל (and you shall purge the innocent blood from Israel — Deut 19:13) |
| landmark_removal_barred | block | לֹא תַסִּיג גְּבוּל רֵֽעֲךָ (you shall not move your neighbor's landmark — Deut 19:14) |
| two_or_three_witnesses_required | status | עַל פִּי שְׁנֵי עֵדִים אוֹ עַל פִּי שְׁלֹשָֽׁה עֵדִים… (by the mouth of two witnesses or by the mouth of three witnesses a matter shall stand — Deut 19:15) |
| witnesses_inquiry_commanded | status | וְדָרְשׁוּ הַשֹּׁפְטִים הֵיטֵב (and the judges shall inquire well — Deut 19:18) |
| plotting_witness_talion_commanded | status | וַעֲשִׂיתֶם לוֹ כַּאֲשֶׁר זָמַם לַעֲשׂוֹת לְאָחִיו (you shall do to him as he plotted to do to his brother — Deut 19:19) |
| talion_pity_barred | block | וְלֹא תָחוֹס עֵינֶךָ נֶפֶשׁ בְּנֶפֶשׁ (and your eye shall not pity: life in life — Deut 19:21) |
| war_fear_barred | block | לֹא תִירָא מֵהֶם (you shall not fear them — Deut 20:1) |
| priest_war_speech_commanded | status | וְנִגַּשׁ הַכֹּהֵן וְדִבֶּר אֶל הָעָֽם (the priest shall approach and speak to the people — Deut 20:2) |
| officers_exemptions_commanded | status | וְדִבְּרוּ הַשֹּֽׁטְרִים אֶל הָעָם לֵאמֹר (and the officers shall speak to the people, saying — Deut 20:5) |
| fearful_exemption_commanded | status | מִי הָאִישׁ הַיָּרֵא וְרַךְ הַלֵּבָב (what man is fearful and faint of heart — Deut 20:8) |
| captains_appointed_commanded | status | וּפָֽקְדוּ שָׂרֵי צְבָאוֹת בְּרֹאשׁ הָעָֽם (and captains of hosts shall be appointed at the head of the people — Deut 20:9) |
| peace_call_commanded | status | וְקָרָאתָ אֵלֶיהָ לְשָׁלֽוֹם (you shall call to it for peace — Deut 20:10) |
| tribute_service_commanded | status | יִהְיוּ לְךָ לָמַס וַעֲבָדֽוּךָ (shall be tribute to you and serve you — Deut 20:11) |
| siege_males_smitten_commanded | status | וְהִכִּיתָ אֶת כָּל זְכוּרָהּ לְפִי חָֽרֶב (you shall smite every male by the sword — Deut 20:13) |
| spoil_permitted | status | כָּל שְׁלָלָהּ תָּבֹז לָךְ (all its spoil you shall take — Deut 20:14) |
| far_cities_scope_declared | status | כֵּן תַּעֲשֶׂה לְכָל הֶעָרִים הָרְחֹקֹת מִמְּךָ מְאֹד (so shall you do to all the cities very far from you — Deut 20:15) |
| nothing_alive_left_commanded | status | לֹא תְחַיֶּה כָּל נְשָׁמָֽה (you shall let no breath live — Deut 20:16) |
| abominations_teaching_barred | block | לְמַעַן אֲשֶׁר לֹֽא יְלַמְּדוּ אֶתְכֶם לַעֲשׂוֹת כְּכֹל… (so that they teach you not to do all their abominations — Deut 20:18) |
| fruit_tree_cutting_barred | block | לֹֽא תַשְׁחִית אֶת עֵצָהּ לִנְדֹּחַ עָלָיו גַּרְזֶן (you shall not destroy its trees by swinging an ax against them — Deut 20:19) |
| siege_works_permitted | status | וּבָנִיתָ מָצוֹר עַל הָעִיר (and build a siege‑work against the city — Deut 20:20) |
| slain_found_measuring_commanded | status | וְיָצְאוּ זְקֵנֶיךָ וְשֹׁפְטֶיךָ וּמָדְדוּ אֶל הֶעָרִים (your elders and your judges shall go out and measure to the cities — Deut 21:2) |
| heifer_neck_broken_commanded | status | וְעָֽרְפוּ שָׁם אֶת הָעֶגְלָה בַּנָּֽחַל (and break the heifer's neck there in the valley — Deut 21:4) |
| priests_approach_commanded | status | וְנִגְּשׁוּ הַכֹּהֲנִים בְּנֵי לֵוִי (and the priests the sons of Levi shall approach — Deut 21:5) |
| elders_hands_washed_commanded | status | יִרְחֲצוּ אֶת יְדֵיהֶם עַל הָעֶגְלָה הָעֲרוּפָה בַנָּֽחַל (shall wash their hands over the heifer whose neck was broken in the valley — Deut 21:6) |
| elders_declaration_commanded | status | וְעָנוּ וְאָמְרוּ יָדֵינוּ לֹא שפכה אֶת הַדָּם הַזֶּה (and they shall answer and say: our hands have not shed this blood — Deut 21:7) |
| innocent_blood_atoned | heaven | וְנִכַּפֵּר לָהֶם הַדָּֽם (and the blood shall be atoned for them — Deut 21:8) |
| captive_wife_permitted | status | וְחָשַׁקְתָּ בָהּ וְלָקַחְתָּ לְךָ לְאִשָּֽׁה (and desire her and take her for a wife — Deut 21:11) |
| captive_mourning_month_commanded | status | וּבָֽכְתָה אֶת אָבִיהָ וְאֶת אִמָּהּ יֶרַח יָמִים (and bewail her father and her mother a month of days — Deut 21:13) |
| captive_sale_barred | block | וּמָכֹר לֹא תִמְכְּרֶנָּה בַּכָּסֶף (you shall surely not sell her for money — Deut 21:14) |
| captive_release_commanded | status | וְשִׁלַּחְתָּהּ לְנַפְשָׁהּ (you shall send her away for herself — Deut 21:14) |
| firstborn_double_portion_commanded | status | לָתֶת לוֹ פִּי שְׁנַיִם בְּכֹל אֲשֶׁר יִמָּצֵא לוֹ (to give him double of all that he has — Deut 21:17) |
| firstborn_right_transfer_barred | block | לֹא יוּכַל לְבַכֵּר אֶת בֶּן הָאֲהוּבָה עַל פְּנֵי בֶן… (he may not make the loved one's son the firstborn over the hated one's son, the firstborn — Deut 21:16) |
| rebellious_son_seized_commanded | status | וְתָפְשׂוּ בוֹ אָבִיו וְאִמּוֹ וְהוֹצִיאוּ אֹתוֹ אֶל… (his father and his mother shall seize him and bring him out to the elders of his city — Deut 21:19) |
| rebellious_son_stoning_commanded | status | וּרְגָמֻהוּ כָּל אַנְשֵׁי עִירוֹ בָֽאֲבָנִים וָמֵת (and all the men of his city shall stone him with stones and he shall die — Deut 21:21) |
| hanging_after_death_commanded | status | וְהוּמָת וְתָלִיתָ אֹתוֹ עַל עֵֽץ (and is put to death, and you hang him on a tree — Deut 21:22) |
| corpse_overnight_barred | block | לֹא תָלִין נִבְלָתוֹ עַל הָעֵץ (his corpse shall not stay the night on the tree — Deut 21:23) |
| same_day_burial_commanded | status | כִּֽי קָבוֹר תִּקְבְּרֶנּוּ בַּיּוֹם הַהוּא (but you shall surely bury him that day — Deut 21:23) |
| land_defilement_barred | block | וְלֹא תְטַמֵּא אֶת אַדְמָתְךָ (and you shall not defile your land — Deut 21:23) |
| lost_thing_return_commanded | status | הָשֵׁב תְּשִׁיבֵם לְאָחִֽיךָ (return, you shall return them to your brother — Deut 22:1) |
| hiding_from_lost_thing_barred | block | לֹא תוּכַל לְהִתְעַלֵּֽם (you may not hide yourself — Deut 22:3) |
| fallen_beast_raising_commanded | status | הָקֵם תָּקִים עִמּֽוֹ (raise, you shall raise with him — Deut 22:4) |
| cross_dressing_barred | block | לֹא יִהְיֶה כְלִי גֶבֶר עַל אִשָּׁה (a man's gear shall not be on a woman — Deut 22:5) |
| mother_bird_sending_commanded | status | שַׁלֵּחַ תְּשַׁלַּח אֶת הָאֵם (send, you shall send the mother — Deut 22:7) |
| parapet_commanded | status | וְעָשִׂיתָ מַעֲקֶה לְגַגֶּךָ (you shall make a parapet for your roof — Deut 22:8) |
| house_bloodguilt_barred | block | וְלֹֽא תָשִׂים דָּמִים בְּבֵיתֶךָ (and you shall not put blood in your house — Deut 22:8) |
| vineyard_mixed_seed_barred | block | לֹא תִזְרַע כַּרְמְךָ כִּלְאָיִם (you shall not sow your vineyard with two kinds — Deut 22:9) |
| ox_ass_plowing_barred | block | לֹֽא תַחֲרֹשׁ בְּשׁוֹר וּבַחֲמֹר יַחְדָּֽו (you shall not plow with an ox and an ass together — Deut 22:10) |
| wool_linen_barred | block | לֹא תִלְבַּשׁ שַֽׁעַטְנֵז צֶמֶר וּפִשְׁתִּים יַחְדָּֽו (you shall not wear mingled stuff, wool and linen together — Deut 22:11) |
| tassels_commanded | status | גְּדִלִים תַּעֲשֶׂה לָּךְ עַל אַרְבַּע כַּנְפוֹת כְּסוּתְךָ (tassels you shall make for yourself on the four corners of your covering — Deut 22:12) |
| slander_fine_commanded | status | וְעָנְשׁוּ אֹתוֹ מֵאָה כֶסֶף (and fine him a hundred of silver — Deut 22:19) |
| slanderer_divorce_barred | block | לֹא יוּכַל לְשַּׁלְּחָהּ כָּל יָמָֽיו (he may not send her away all his days — Deut 22:19) |
| unchaste_bride_stoning_commanded | status | וּסְקָלוּהָ אַנְשֵׁי עִירָהּ בָּאֲבָנִים וָמֵתָה (the men of her city shall stone her with stones and she shall die — Deut 22:21) |
| adulterers_death_commanded | status | וּמֵתוּ גַּם שְׁנֵיהֶם (they shall both die — Deut 22:22) |
| betrothed_girl_city_field_declared | status | וּמְצָאָהּ אִישׁ בָּעִיר וְשָׁכַב עִמָּֽהּ (and a man finds her in the city and lies with her — Deut 22:23) |
| rapist_fifty_commanded | status | חֲמִשִּׁים כָּסֶף (fifty of silver — Deut 22:29) |
| rapist_divorce_barred | block | לֹא יוּכַל שַׁלְּחָה כָּל יָמָֽיו (he may not send her away all his days — Deut 22:29) |
| fathers_wife_barred | block | לֹא יִקַּח אִישׁ אֶת אֵשֶׁת אָבִיו (a man shall not take his father's wife — Deut 23:1) |
| crushed_barred_from_assembly | status | לֹֽא יָבֹא פְצֽוּעַ דַּכָּא וּכְרוּת שָׁפְכָה (he that is crushed or cut shall not enter — Deut 23:2) |
| forbidden_union_offspring_barred | status | לֹא יָבֹא מַמְזֵר בִּקְהַל יְהוָה (a mamzer shall not enter the assembly of the LORD — Deut 23:3) |
| ammon_moab_barred_forever | status | לֹֽא יָבֹא עַמּוֹנִי וּמוֹאָבִי בִּקְהַל יְהוָה (an Ammonite or a Moabite shall not enter the assembly of the LORD — Deut 23:4) |
| ammon_moab_peace_barred | block | לֹא תִדְרֹשׁ שְׁלֹמָם וְטֹבָתָם (you shall not seek their peace nor their good — Deut 23:7) |
| edom_egypt_third_generation_admitted | status | דּוֹר שְׁלִישִׁי יָבֹא לָהֶם בִּקְהַל יְהוָֽה (the third generation shall enter the assembly of the LORD — Deut 23:9) |
| camp_evil_thing_guarded | status | וְנִשְׁמַרְתָּ מִכֹּל דָּבָר רָֽע (you shall keep yourself from every evil thing — Deut 23:10) |
| nocturnal_unclean_exit_commanded | status | וְיָצָא אֶל מִחוּץ לַֽמַּחֲנֶה (he shall go out of the camp — Deut 23:11) |
| camp_latrine_commanded | status | וְיָד תִּהְיֶה לְךָ מִחוּץ לַֽמַּחֲנֶה (and you shall have a place outside the camp — Deut 23:13) |
| camp_holiness_required | status | וְהָיָה מַחֲנֶיךָ קָדוֹשׁ (and your camp shall be holy — Deut 23:15) |
| escaped_slave_return_barred | block | לֹא תַסְגִּיר עֶבֶד אֶל אֲדֹנָיו (you shall not deliver a slave to his master — Deut 23:16) |
| slave_oppression_barred | block | לֹא תּוֹנֶֽנּוּ (you shall not oppress him — Deut 23:17) |
| cult_prostitution_barred | block | לֹא תִהְיֶה קְדֵשָׁה מִבְּנוֹת יִשְׂרָאֵל (there shall be no cult harlot of the daughters of Israel — Deut 23:18) |
| harlots_hire_dogs_price_barred | block | לֹא תָבִיא אֶתְנַן זוֹנָה וּמְחִיר כֶּלֶב (you shall not bring the hire of a harlot or the price of a dog — Deut 23:19) |
| interest_to_brother_barred | block | לֹא תַשִּׁיךְ לְאָחִיךָ נֶשֶׁךְ כֶּסֶף (you shall not lend on interest to your brother, interest of silver — Deut 23:20) |
| interest_to_foreigner_permitted | status | לַנָּכְרִי תַשִּׁיךְ (to the foreigner you may lend on interest — Deut 23:21) |
| vow_delay_barred | block | לֹא תְאַחֵר לְשַׁלְּמוֹ (you shall not delay to pay it — Deut 23:22) |
| vow_refraining_permitted | status | וְכִי תֶחְדַּל לִנְדֹּר לֹֽא יִהְיֶה בְךָ חֵֽטְא (but if you refrain from vowing, there shall be no sin in you — Deut 23:23) |
| lips_utterance_binding | status | מוֹצָא שְׂפָתֶיךָ תִּשְׁמֹר וְעָשִׂיתָ (what goes out of your lips you shall keep and do — Deut 23:24) |
| laborer_eating_permitted | status | וְאָכַלְתָּ עֲנָבִים כְּנַפְשְׁךָ שָׂבְעֶךָ (you may eat grapes to your fill as you desire — Deut 23:25) |
| laborer_vessel_barred | block | וְאֶֽל כֶּלְיְךָ לֹא תִתֵּֽן (but into your vessel you shall not put — Deut 23:25) |
| sickle_swinging_barred | block | וְחֶרְמֵשׁ לֹא תָנִיף עַל קָמַת רֵעֶֽךָ (but a sickle you shall not swing over your neighbor's standing grain — Deut 23:26) |
| bill_of_divorce_commanded | status | וְכָתַב לָהּ סֵפֶר כְּרִיתֻת וְנָתַן בְּיָדָהּ וְשִׁלְּחָהּ… (he shall write her a bill of cutting‑off and give it in her hand and send her from his house — Deut 24:1) |
| divorced_wife_remarriage_permitted | status | וְיָצְאָה מִבֵּיתוֹ וְהָלְכָה וְהָיְתָה לְאִישׁ אַחֵֽר (and she goes out of his house and goes and becomes another man's — Deut 24:2) |
| first_husband_retaking_barred | block | לֹא יוּכַל בַּעְלָהּ הָרִאשׁוֹן אֲשֶֽׁר שִׁלְּחָהּ לָשׁוּב… (her first husband who sent her away may not take her again — Deut 24:4) |
| land_caused_to_sin_barred | block | וְלֹא תַחֲטִיא אֶת הָאָרֶץ (and you shall not cause the land to sin — Deut 24:4) |
| newlywed_year_exemption_commanded | status | נָקִי יִהְיֶה לְבֵיתוֹ שָׁנָה אֶחָת (he shall be free for his house one year — Deut 24:5) |
| millstone_pledge_barred | block | לֹא יַחֲבֹל רֵחַיִם וָרָכֶב (he shall not take in pledge the mill or the upper stone — Deut 24:6) |
| kidnapper_death_commanded | status | וּמֵת הַגַּנָּב הַהוּא (that thief shall die — Deut 24:7) |
| leprosy_priests_teaching_commanded | status | כְּכֹל אֲשֶׁר יוֹרוּ אֶתְכֶם הַכֹּהֲנִים הַלְוִיִּם (according to all that the Levite priests teach you — Deut 24:8) |
| miriam_remembrance_commanded | status | זָכוֹר אֵת אֲשֶׁר עָשָׂה יְהוָה אֱלֹהֶיךָ לְמִרְיָם (remember what the LORD your God did to Miriam — Deut 24:9) |
| pledge_entry_barred | block | לֹא תָבֹא אֶל בֵּיתוֹ לַעֲבֹט עֲבֹטֽוֹ (you shall not go into his house to take his pledge — Deut 24:10) |
| poor_mans_pledge_return_commanded | status | הָשֵׁב תָּשִׁיב לוֹ אֶֽת הַעֲבוֹט כְּבֹא הַשֶּׁמֶשׁ (return, you shall return him the pledge when the sun sets — Deut 24:13) |
| righteousness_before_the_lord | heaven | וּלְךָ תִּהְיֶה צְדָקָה לִפְנֵי יְהוָה אֱלֹהֶֽיךָ (and it shall be righteousness to you before the LORD your God — Deut 24:13) |
| hireling_oppression_barred | block | לֹא תַעֲשֹׁק שָׂכִיר עָנִי וְאֶבְיוֹן (you shall not oppress a hired man, poor and needy — Deut 24:14) |
| hireling_wage_same_day_commanded | status | בְּיוֹמוֹ תִתֵּן שְׂכָרוֹ (on his day you shall give his wage — Deut 24:15) |
| fathers_for_sons_death_barred | block | לֹֽא יוּמְתוּ אָבוֹת עַל בָּנִים (fathers shall not be put to death for sons — Deut 24:16) |
| stranger_orphan_justice_commanded | status | לֹא תַטֶּה מִשְׁפַּט גֵּר יָתוֹם (you shall not wrest the judgment of a sojourner or an orphan — Deut 24:17) |
| widows_garment_pledge_barred | block | וְלֹא תַחֲבֹל בֶּגֶד אַלְמָנָֽה (and you shall not take the widow's garment in pledge — Deut 24:17) |
| forgotten_sheaf_commanded | status | וְשָֽׁכַחְתָּ עֹמֶר בַּשָּׂדֶה לֹא תָשׁוּב לְקַחְתּוֹ (and forget a sheaf in the field, you shall not turn back to take it — Deut 24:19) |
| olive_second_beating_barred | block | כִּי תַחְבֹּט זֵֽיתְךָ לֹא תְפָאֵר אַחֲרֶיךָ (when you beat your olive tree, you shall not go over the boughs after you — Deut 24:20) |
| vineyard_gleaning_barred | block | כִּי תִבְצֹר כַּרְמְךָ לֹא תְעוֹלֵל אַחֲרֶיךָ (when you gather your vineyard, you shall not glean after you — Deut 24:21) |
| court_justification_commanded | status | וְהִצְדִּיקוּ אֶת הַצַּדִּיק וְהִרְשִׁיעוּ אֶת הָרָשָֽׁע (and they justify the righteous and condemn the wicked — Deut 25:1) |
| lashes_by_number_commanded | status | וְהִכָּהוּ לְפָנָיו כְּדֵי רִשְׁעָתוֹ בְּמִסְפָּֽר (and strike him before him by number according to his wickedness — Deut 25:2) |
| lashes_forty_cap_declared | status | אַרְבָּעִים יַכֶּנּוּ לֹא יֹסִיף (forty he shall strike him, he shall not add — Deut 25:3) |
| brother_degradation_barred | block | וְנִקְלָה אָחִיךָ לְעֵינֶֽיךָ (and your brother be degraded before your eyes — Deut 25:3) |
| ox_muzzling_barred | block | לֹא תַחְסֹם שׁוֹר בְּדִישֽׁוֹ (you shall not muzzle an ox in its treading — Deut 25:4) |
| widow_outsider_marriage_barred | block | לֹֽא תִהְיֶה אֵֽשֶׁת הַמֵּת הַחוּצָה לְאִישׁ זָר (the wife of the dead shall not be outside to a stranger's man — Deut 25:5) |
| levirate_marriage_commanded | status | יְבָמָהּ יָבֹא עָלֶיהָ וּלְקָחָהּ לוֹ לְאִשָּׁה וְיִבְּמָֽהּ (her husband's brother shall come upon her and take her to him as a wife and perform the levir's duty — Deut 25:5) |
| firstborn_on_dead_name_commanded | status | יָקוּם עַל שֵׁם אָחִיו הַמֵּת (shall stand on the name of his dead brother — Deut 25:6) |
| refusal_at_gate_declared | status | וְעָלְתָה יְבִמְתּוֹ הַשַּׁעְרָה אֶל הַזְּקֵנִים (his brother's wife shall go up to the gate to the elders — Deut 25:7) |
| shoe_loosening_rite_declared | status | וְחָלְצָה נַעֲלוֹ מֵעַל רַגְלוֹ וְיָרְקָה בְּפָנָיו (and draw off his shoe from his foot and spit in his face — Deut 25:9) |
| house_of_unshod_named | status | וְנִקְרָא שְׁמוֹ בְּיִשְׂרָאֵל בֵּית חֲלוּץ הַנָּֽעַל (and his name shall be called in Israel: the house of him whose shoe was drawn off — Deut 25:10) |
| wife_seizing_hand_cut_commanded | status | וְקַצֹּתָה אֶת כַּפָּהּ (you shall cut off her hand — Deut 25:12) |
| hand_cutting_pity_barred | block | לֹא תָחוֹס עֵינֶֽךָ (your eye shall not pity — Deut 25:12) |
| diverse_weights_barred | block | לֹֽא יִהְיֶה לְךָ בְּכִֽיסְךָ אֶבֶן וָאָבֶן (you shall not have in your bag a stone and a stone — Deut 25:13) |
| diverse_measures_barred | block | לֹא יִהְיֶה לְךָ בְּבֵיתְךָ אֵיפָה וְאֵיפָה (you shall not have in your house a measure and a measure — Deut 25:14) |
| whole_just_weight_commanded | status | אֶבֶן שְׁלֵמָה וָצֶדֶק יִֽהְיֶה לָּךְ (a whole and just weight you shall have — Deut 25:15) |
| amalek_remembrance_commanded | status | זָכוֹר אֵת אֲשֶׁר עָשָׂה לְךָ עֲמָלֵק (remember what Amalek did to you — Deut 25:17) |
| amalek_memory_blotting_commanded | status | תִּמְחֶה אֶת זֵכֶר עֲמָלֵק מִתַּחַת הַשָּׁמָיִם (you shall blot out the memory of Amalek from under heaven — Deut 25:19) |
| amalek_forgetting_barred | block | לֹא תִּשְׁכָּֽח (you shall not forget — Deut 25:19) |
| first_fruits_basket_commanded | status | וְלָקַחְתָּ מֵרֵאשִׁית כָּל פְּרִי הָאֲדָמָה (you shall take of the first of all the fruit of the ground — Deut 26:2) |
| first_fruits_declaration_commanded | status | הִגַּדְתִּי הַיּוֹם לַיהוָה אֱלֹהֶיךָ (I declare this day to the LORD your God — Deut 26:3) |
| first_fruits_recital_commanded | status | וְעָנִיתָ וְאָמַרְתָּ לִפְנֵי יְהוָה אֱלֹהֶיךָ (and you shall answer and say before the LORD your God — Deut 26:5) |
| first_fruits_set_before_altar_commanded | status | וְהִנִּיחוֹ לִפְנֵי מִזְבַּח יְהוָה אֱלֹהֶֽיךָ (and set it down before the altar of the LORD your God — Deut 26:4) |
| tithe_removal_commanded | status | בִּעַרְתִּי הַקֹּדֶשׁ מִן הַבַּיִת (I have removed the holy from the house — Deut 26:13) |
| tithe_confession_commanded | status | וְאָמַרְתָּ לִפְנֵי יְהוָה אֱלֹהֶיךָ (and you shall say before the LORD your God — Deut 26:13) |
| tithe_in_mourning_barred | block | לֹא אָכַלְתִּי בְאֹנִי מִמֶּנּוּ (I have not eaten of it in my mourning — Deut 26:14) |
| tithe_in_uncleanness_barred | block | וְלֹא בִעַרְתִּי מִמֶּנּוּ בְּטָמֵא (and I have not removed of it in uncleanness — Deut 26:14) |
| tithe_for_the_dead_barred | block | וְלֹא נָתַתִּי מִמֶּנּוּ לְמֵת (and I have not given of it for the dead — Deut 26:14) |
| statutes_this_day_commanded | status | הַיּוֹם הַזֶּה יְהוָה אֱלֹהֶיךָ מְצַוְּךָ לַעֲשׂוֹת (this day the LORD your God commands you to do — Deut 26:16) |
| israel_declared_the_lord_god | status | אֶת יְהוָה הֶאֱמַרְתָּ הַיּוֹם (the LORD you have declared this day — Deut 26:17) |
| lord_declared_israel_treasure_people | status | וַֽיהוָה הֶאֱמִֽירְךָ הַיּוֹם לִהְיוֹת לוֹ לְעַם סְגֻלָּה (and the LORD has declared you this day to be His treasured people — Deut 26:18) |
| high_above_all_nations_promised | heaven | וּֽלְתִתְּךָ עֶלְיוֹן עַל כָּל הַגּוֹיִם (and to set you high above all the nations — Deut 26:19) |
| holy_people_promised | heaven | וְלִֽהְיֹתְךָ עַם קָדֹשׁ לַיהוָה אֱלֹהֶיךָ (and that you be a holy people to the LORD your God — Deut 26:19) |
| great_stones_commanded | status | וַהֲקֵמֹתָ לְךָ אֲבָנִים גְּדֹלוֹת (you shall set up great stones — Deut 27:2) |
| stones_plastered_written_commanded | status | וְכָתַבְתָּ עֲלֵיהֶן אֶֽת כָּל דִּבְרֵי הַתּוֹרָה הַזֹּאת (and you shall write on them all the words of this law — Deut 27:3) |
| whole_stones_altar_commanded | status | אֲבָנִים שְׁלֵמוֹת תִּבְנֶה אֶת מִזְבַּח יְהוָה אֱלֹהֶיךָ (of whole stones you shall build the altar of the LORD your God — Deut 27:6) |
| iron_on_altar_barred | block | לֹא תָנִיף עֲלֵיהֶם בַּרְזֶֽל (you shall not lift iron upon them — Deut 27:5) |
| ebal_offerings_commanded | status | וְהַעֲלִיתָ עָלָיו עוֹלֹת לַיהוָה אֱלֹהֶֽיךָ (and you shall offer burnt offerings on it to the LORD your God — Deut 27:6) |
| law_written_very_plainly_commanded | status | בַּאֵר הֵיטֵֽב (very plainly — Deut 27:8) |
| became_the_lords_people_this_day | status | הַיּוֹם הַזֶּה נִהְיֵיתָֽ לְעָם לַיהוָה אֱלֹהֶֽיךָ (this day you have become a people to the LORD your God — Deut 27:9) |
| hearken_and_do_commanded | status | וְשָׁמַעְתָּ בְּקוֹל יְהוָה אֱלֹהֶיךָ וְעָשִׂיתָ (and you shall hearken to the voice of the LORD your God and do — Deut 27:10) |
| six_tribes_on_gerizim_to_bless | status | אֵלֶּה יַֽעַמְדוּ לְבָרֵךְ אֶת הָעָם עַל הַר גְּרִזִים (these shall stand to bless the people on Mount Gerizim — Deut 27:12) |
| six_tribes_on_ebal_for_the_curse | status | וְאֵלֶּה יַֽעַמְדוּ עַל הַקְּלָלָה בְּהַר עֵיבָל (and these shall stand for the curse on Mount Ebal — Deut 27:13) |
| levites_loud_voice_commanded | status | וְעָנוּ הַלְוִיִּם וְאָֽמְרוּ אֶל כָּל אִישׁ יִשְׂרָאֵל… (and the Levites shall answer and say to every man of Israel with a loud voice — Deut 27:14) |
| image_maker_cursed | status | אָרוּר הָאִישׁ אֲשֶׁר יַעֲשֶׂה פֶסֶל וּמַסֵּכָה (cursed be the man who makes a graven or molten image — Deut 27:15) |
| parent_dishonorer_cursed | status | אָרוּר מַקְלֶה אָבִיו וְאִמּוֹ (cursed be he who dishonors his father or his mother — Deut 27:16) |
| landmark_mover_cursed | status | אָרוּר מַסִּיג גְּבוּל רֵעֵהוּ (cursed be he who moves his neighbor's landmark — Deut 27:17) |
| blind_misleader_cursed | status | אָרוּר מַשְׁגֶּה עִוֵּר בַּדָּרֶךְ (cursed be he who misleads the blind on the way — Deut 27:18) |
| judgment_perverter_cursed | status | אָרוּר מַטֶּה מִשְׁפַּט גֵּר יָתוֹם וְאַלְמָנָה (cursed be he who perverts the judgment of the stranger, the orphan and the widow — Deut 27:19) |
| fathers_wife_lier_cursed | status | אָרוּר שֹׁכֵב עִם אֵשֶׁת אָבִיו (cursed be he who lies with his father's wife — Deut 27:20) |
| beast_lier_cursed | status | אָרוּר שֹׁכֵב עִם כָּל בְּהֵמָה (cursed be he who lies with any beast — Deut 27:21) |
| sister_lier_cursed | status | אָרוּר שֹׁכֵב עִם אֲחֹתוֹ (cursed be he who lies with his sister — Deut 27:22) |
| mother_in_law_lier_cursed | status | אָרוּר שֹׁכֵב עִם חֹֽתַנְתּוֹ (cursed be he who lies with his mother‑in‑law — Deut 27:23) |
| secret_smiter_cursed | status | אָרוּר מַכֵּה רֵעֵהוּ בַּסָּתֶר (cursed be he who smites his neighbor in secret — Deut 27:24) |
| bribe_for_blood_taker_cursed | status | אָרוּר לֹקֵחַ שֹׁחַד לְהַכּוֹת נֶפֶשׁ דָּם נָקִי (cursed be he who takes a bribe to smite a life, innocent blood — Deut 27:25) |
| law_non_upholder_cursed | status | אָרוּר אֲשֶׁר לֹא יָקִים אֶת דִּבְרֵי הַתּוֹרָֽה הַזֹּאת (cursed be he who does not uphold the words of this law — Deut 27:26) |
| amen_answered_commanded | status | וְעָנוּ כָל הָעָם וְאָמְרוּ אָמֵֽן (and all the people shall answer and say Amen — Deut 27:15) |
| blessed_in_city_and_field | heaven | בָּרוּךְ אַתָּה בָּעִיר וּבָרוּךְ אַתָּה בַּשָּׂדֶֽה (blessed shall you be in the city and blessed shall you be in the field — Deut 28:3) |
| blessed_fruit_of_womb_ground_beast | heaven | בָּרוּךְ פְּרִֽי בִטְנְךָ וּפְרִי אַדְמָתְךָ וּפְרִי… (blessed the fruit of your womb and the fruit of your ground and the fruit of your beast — Deut 28:4) |
| blessed_basket_and_trough | heaven | בָּרוּךְ טַנְאֲךָ וּמִשְׁאַרְתֶּֽךָ (blessed your basket and your kneading trough — Deut 28:5) |
| blessed_coming_in_and_going_out | heaven | בָּרוּךְ אַתָּה בְּבֹאֶךָ וּבָרוּךְ אַתָּה בְּצֵאתֶֽךָ (blessed shall you be in your coming in and blessed shall you be in your going out — Deut 28:6) |
| enemies_flee_seven_ways | heaven | בְּדֶרֶךְ אֶחָד יֵצְאוּ אֵלֶיךָ וּבְשִׁבְעָה דְרָכִים… (by one way they shall come out against you and by seven ways they shall flee before you — Deut 28:7) |
| storehouses_blessed | heaven | יְצַו יְהוָה אִתְּךָ אֶת הַבְּרָכָה בַּאֲסָמֶיךָ (the LORD will command the blessing upon you in your storehouses — Deut 28:8) |
| established_holy_people | heaven | יְקִֽימְךָ יְהוָה לוֹ לְעַם קָדוֹשׁ (the LORD will establish you as a holy people to Himself — Deut 28:9) |
| peoples_fear_israel | heaven | וְרָאוּ כָּל עַמֵּי הָאָרֶץ כִּי שֵׁם יְהוָה נִקְרָא… (and all the peoples of the earth shall see that the name of the LORD is called upon you, and they shall fear you — Deut 28:10) |
| heavens_good_treasure_opened | heaven | יִפְתַּח יְהוָה לְךָ אֶת אוֹצָרוֹ הַטּוֹב אֶת הַשָּׁמַיִם (the LORD will open to you His good treasure, the heavens — Deut 28:12) |
| lend_not_borrow | heaven | וְהִלְוִיתָ גּוֹיִם רַבִּים וְאַתָּה לֹא תִלְוֶֽה (and you shall lend to many nations and you shall not borrow — Deut 28:12) |
| head_not_tail | heaven | וּנְתָֽנְךָ יְהוָה לְרֹאשׁ וְלֹא לְזָנָב (the LORD will make you the head and not the tail — Deut 28:13) |
| turning_aside_barred | block | וְלֹא תָסוּר מִכָּל הַדְּבָרִים (and you shall not turn aside from all the words — Deut 28:14) |
| curses_for_not_hearkening | heaven | וְהָיָה אִם לֹא תִשְׁמַע בְּקוֹל יְהוָה אֱלֹהֶיךָ (and it shall be, if you will not hearken to the voice of the LORD your God — Deut 28:15) |
| cursed_in_city_and_field | heaven | אָרוּר אַתָּה בָּעִיר וְאָרוּר אַתָּה בַּשָּׂדֶֽה (cursed shall you be in the city and cursed shall you be in the field — Deut 28:16) |
| cursed_basket_and_trough | heaven | אָרוּר טַנְאֲךָ וּמִשְׁאַרְתֶּֽךָ (cursed your basket and your kneading trough — Deut 28:17) |
| cursed_fruit_of_womb_ground_beast | heaven | אָרוּר פְּרִֽי בִטְנְךָ וּפְרִי אַדְמָתֶךָ (cursed the fruit of your womb and the fruit of your ground — Deut 28:18) |
| cursed_coming_in_and_going_out | heaven | אָרוּר אַתָּה בְּבֹאֶךָ וְאָרוּר אַתָּה בְּצֵאתֶֽךָ (cursed shall you be in your coming in and cursed shall you be in your going out — Deut 28:19) |
| curse_confusion_rebuke_sent | heaven | יְשַׁלַּח יְהוָה בְּךָ אֶת הַמְּאֵרָה אֶת הַמְּהוּמָה וְאֶת… (the LORD will send upon you the curse, the confusion and the rebuke — Deut 28:20) |
| pestilence_cleaving | heaven | יַדְבֵּק יְהוָה בְּךָ אֶת הַדָּבֶר (the LORD will make the pestilence cleave to you — Deut 28:21) |
| consumption_fever_inflammation_sent | heaven | יַכְּכָה יְהוָה בַּשַּׁחֶפֶת וּבַקַּדַּחַת וּבַדַּלֶּקֶת (the LORD will smite you with consumption and with fever and with inflammation — Deut 28:22) |
| sword_blight_mildew_sent | heaven | וּבַחֶרֶב וּבַשִּׁדָּפוֹן וּבַיֵּרָקוֹן (and with the sword and with blight and with mildew — Deut 28:22) |
| heavens_brass_earth_iron | heaven | וְהָיוּ שָׁמֶיךָ אֲשֶׁר עַל רֹאשְׁךָ נְחֹשֶׁת (and your heavens over your head shall be brass and the earth under you iron — Deut 28:23) |
| rain_turned_to_dust | heaven | יִתֵּן יְהוָה אֶת מְטַר אַרְצְךָ אָבָק וְעָפָר (the LORD will make the rain of your land powder and dust — Deut 28:24) |
| smitten_before_enemies_seven_ways | heaven | יִתֶּנְךָ יְהוָה נִגָּף לִפְנֵי אֹיְבֶיךָ (the LORD will cause you to be smitten before your enemies — Deut 28:25) |
| carcass_food_for_birds | heaven | וְהָיְתָה נִבְלָֽתְךָ לְמַאֲכָל לְכָל עוֹף הַשָּׁמַיִם (and your carcass shall be food for all the birds of the heavens — Deut 28:26) |
| boil_of_egypt_hemorrhoids_scab_itch | heaven | יַכְּכָה יְהוָה בִּשְׁחִין מִצְרַיִם ובעפלים וּבַגָּרָב… (the LORD will smite you with the boil of Egypt and with hemorrhoids and with the scab and with the itch — Deut 28:27) |
| madness_blindness_astonishment | heaven | יַכְּכָה יְהוָה בְּשִׁגָּעוֹן וּבְעִוָּרוֹן וּבְתִמְהוֹן… (the LORD will smite you with madness and with blindness and with astonishment of heart — Deut 28:28) |
| wife_house_vineyard_taken | heaven | אִשָּׁה תְאָרֵשׂ וְאִישׁ אַחֵר ישגלנה (a wife you shall betroth and another man shall lie with her — Deut 28:30) |
| ox_ass_flock_taken | heaven | שׁוֹרְךָ טָבוּחַ לְעֵינֶיךָ (your ox slain before your eyes — Deut 28:31) |
| sons_daughters_given_to_another_people | heaven | בָּנֶיךָ וּבְנֹתֶיךָ נְתֻנִים לְעַם אַחֵר (your sons and your daughters given to another people — Deut 28:32) |
| fruit_eaten_by_unknown_nation | heaven | פְּרִי אַדְמָֽתְךָ וְכָל יְגִיעֲךָ יֹאכַל עַם אֲשֶׁר לֹא… (the fruit of your ground and all your labor a people you know not shall eat — Deut 28:33) |
| sore_boils_sole_to_crown | heaven | יַכְּכָה יְהוָה בִּשְׁחִין רָע (the LORD will smite you with sore boils — Deut 28:35) |
| exiled_with_king_to_serve_wood_and_stone | heaven | יוֹלֵךְ יְהוָה אֹֽתְךָ וְאֶֽת מַלְכְּךָ (the LORD will carry you and your king — Deut 28:36) |
| astonishment_proverb_byword | heaven | וְהָיִיתָ לְשַׁמָּה לְמָשָׁל וְלִשְׁנִינָה (and you shall be an astonishment, a proverb and a byword — Deut 28:37) |
| seed_vines_olives_lost | heaven | זֶרַע רַב תּוֹצִיא הַשָּׂדֶה וּמְעַט תֶּאֱסֹף (much seed you shall carry out to the field and little gather in — Deut 28:38) |
| sons_daughters_into_captivity | heaven | בָּנִים וּבָנוֹת תּוֹלִיד וְלֹא יִהְיוּ לָךְ כִּי יֵלְכוּ… (sons and daughters you shall beget, but they shall not be yours, for they shall go into captivity — Deut 28:41) |
| stranger_head_israel_tail | heaven | הוּא יִהְיֶה לְרֹאשׁ וְאַתָּה תִּֽהְיֶה לְזָנָֽב (he shall be the head and you the tail — Deut 28:44) |
| curses_pursue_until_destroyed | heaven | וּבָאוּ עָלֶיךָ כָּל הַקְּלָלוֹת הָאֵלֶּה וּרְדָפוּךָ… (and all these curses shall come upon you and pursue you and overtake you until you are destroyed — Deut 28:45) |
| iron_yoke_on_neck | heaven | וְנָתַן עֹל בַּרְזֶל עַל צַוָּארֶךָ (and He shall put an iron yoke upon your neck — Deut 28:48) |
| enemies_served_in_want | heaven | בְּרָעָב וּבְצָמָא וּבְעֵירֹם וּבְחֹסֶר כֹּל (in hunger and in thirst and in nakedness and in want of all things — Deut 28:48) |
| eagle_nation_devours | heaven | יִשָּׂא יְהוָה עָלֶיךָ גּוֹי מֵרָחוֹק מִקְצֵה הָאָרֶץ… (the LORD will bring a nation against you from afar, from the end of the earth, as the eagle flies — Deut 28:49) |
| siege_in_all_gates_walls_fall | heaven | וְהֵצַר לְךָ בְּכָל שְׁעָרֶיךָ עַד רֶדֶת חֹמֹתֶיךָ… (and it shall besiege you in all your gates until your high and fortified walls fall — Deut 28:52) |
| sons_flesh_eaten_in_siege | heaven | וְאָכַלְתָּ פְרִֽי בִטְנְךָ בְּשַׂר בָּנֶיךָ וּבְנֹתֶיךָ (and you shall eat the fruit of your own womb, the flesh of your sons and your daughters — Deut 28:53) |
| plagues_made_wonderful | heaven | וְהִפְלָא יְהוָה אֶת מַכֹּתְךָ וְאֵת מַכּוֹת זַרְעֶךָ (the LORD will make your plagues wonderful and the plagues of your seed — Deut 28:59) |
| diseases_of_egypt_returned | heaven | וְהֵשִׁיב בְּךָ אֵת כָּל מַדְוֵה מִצְרַיִם (and He will bring back upon you all the diseases of Egypt — Deut 28:60) |
| few_in_number_left | heaven | וְנִשְׁאַרְתֶּם בִּמְתֵי מְעָט (and you shall be left few in number — Deut 28:62) |
| scattered_among_all_peoples | heaven | וֶהֱפִֽיצְךָ יְהוָה בְּכָל הָעַמִּים מִקְצֵה הָאָרֶץ וְעַד… (and the LORD will scatter you among all peoples, from the end of the earth to the end of the earth — Deut 28:64) |
| serving_wood_and_stone_among_nations | heaven | וְעָבַדְתָּ שָּׁם אֱלֹהִים אֲחֵרִים אֲשֶׁר לֹא יָדַעְתָּ… (and there you shall serve other gods which you have not known, you nor your fathers, wood and stone — Deut 28:64) |
| trembling_heart_no_rest | heaven | וְנָתַן יְהוָה לְךָ שָׁם לֵב רַגָּז (and the LORD will give you there a trembling heart — Deut 28:65) |
| life_hanging_in_doubt | heaven | וְהָיוּ חַיֶּיךָ תְּלֻאִים לְךָ מִנֶּגֶד (and your life shall hang in doubt before you — Deut 28:66) |
| returned_to_egypt_in_ships | heaven | וֶֽהֱשִֽׁיבְךָ יְהוָה מִצְרַיִם בָּאֳנִיּוֹת (and the LORD will bring you back to Egypt in ships — Deut 28:68) |
| sold_and_none_buys | heaven | וְהִתְמַכַּרְתֶּם שָׁם לְאֹיְבֶיךָ לַעֲבָדִים וְלִשְׁפָחוֹת… (and there you shall be sold to your enemies for bondmen and bondwomen, and none shall buy — Deut 28:68) |
| covenant_words_in_moab_declared | status | אֵלֶּה דִבְרֵי הַבְּרִית אֲֽשֶׁר צִוָּה יְהוָה אֶת מֹשֶׁה (these are the words of the covenant which the LORD commanded Moses — Deut 28:69) |
| covenant_words_keeping_commanded | status | וּשְׁמַרְתֶּם אֶת דִּבְרֵי הַבְּרִית הַזֹּאת (and you shall keep the words of this covenant — Deut 29:8) |
| standing_before_the_lord_this_day | status | אַתֶּם נִצָּבִים הַיּוֹם כֻּלְּכֶם לִפְנֵי יְהוָה אֱלֹהֵיכֶם (you stand this day, all of you, before the LORD your God — Deut 29:9) |
| covenant_oath_sworn_this_day | status | לְעָבְרְךָ בִּבְרִית יְהוָה אֱלֹהֶיךָ וּבְאָלָתוֹ (to enter into the covenant of the LORD your God and into His oath — Deut 29:11) |
| covenant_with_those_not_here | status | וְאֵת אֲשֶׁר אֵינֶנּוּ פֹּה עִמָּנוּ הַיּֽוֹם (and with him who is not here with us this day — Deut 29:14) |
| heart_turning_to_other_gods_barred | block | אֲשֶׁר לְבָבוֹ פֹנֶה הַיּוֹם מֵעִם יְהוָה אֱלֹהֵינוּ (whose heart turns this day from the LORD our God — Deut 29:17) |
| stubborn_self_blessing_barred | block | וְהִתְבָּרֵךְ בִּלְבָבוֹ לֵאמֹר שָׁלוֹם יִֽהְיֶה לִּי (and blesses himself in his heart saying: I shall have peace — Deut 29:18) |
| hidden_idolater_unpardoned | heaven | לֹא יֹאבֶה יְהוָה סְלֹחַֽ לוֹ (the LORD will not be willing to pardon him — Deut 29:19) |
| curses_of_the_book_on_the_idolater | heaven | וְרָבְצָה בּוֹ כָּל הָאָלָה הַכְּתוּבָה בַּסֵּפֶר הַזֶּה (and all the curse written in this book shall lie upon him — Deut 29:19) |
| name_blotted_from_under_heaven | heaven | וּמָחָה יְהוָה אֶת שְׁמוֹ מִתַּחַת הַשָּׁמָֽיִם (and the LORD will blot out his name from under heaven — Deut 29:19) |
| separated_for_evil_from_all_tribes | heaven | וְהִבְדִּילוֹ יְהוָה לְרָעָה מִכֹּל שִׁבְטֵי יִשְׂרָאֵל (and the LORD will separate him for evil from all the tribes of Israel — Deut 29:20) |
| land_brimstone_salt_like_sodom | heaven | גָּפְרִית וָמֶלַח שְׂרֵפָה כָל אַרְצָהּ (brimstone and salt, a burning is all its land — Deut 29:22) |
| nations_question_answered_covenant_forsaken | heaven | וְאָמְרוּ עַל אֲשֶׁר עָֽזְבוּ אֶת בְּרִית יְהוָה (and they shall say: because they forsook the covenant of the LORD — Deut 29:24) |
| uprooted_and_cast_into_another_land | heaven | וַיִּתְּשֵׁם יְהוָה מֵעַל אַדְמָתָם (and the LORD uprooted them from their land — Deut 29:27) |
| hidden_things_the_lords | status | הַנִּסְתָּרֹת לַיהוָה אֱלֹהֵינוּ (the hidden things are the LORD our God's — Deut 29:28) |
| revealed_things_ours_to_do | status | וְהַנִּגְלֹת לָׄנׄוּׄ וּׄלְׄבָׄנֵׄיׄנׄוּׄ עַד עוֹלָם (and the revealed are ours and our children's forever — Deut 29:28) |
| return_to_the_lord_the_condition | status | וְשַׁבְתָּ עַד יְהוָה אֱלֹהֶיךָ וְשָׁמַעְתָּ בְקֹלוֹ (and you return to the LORD your God and hearken to His voice — Deut 30:2) |
| captivity_returned_on_return | heaven | וְשָׁב יְהוָה אֱלֹהֶיךָ אֶת שְׁבוּתְךָ וְרִחֲמֶךָ (and the LORD your God will return your captivity and have compassion on you — Deut 30:3) |
| gathered_from_all_the_peoples | heaven | וְשָׁב וְקִבֶּצְךָ מִכָּל הָעַמִּים (and will return and gather you from all the peoples — Deut 30:3) |
| gathered_from_the_end_of_heaven | heaven | אִם יִהְיֶה נִֽדַּחֲךָ בִּקְצֵה הַשָּׁמָיִם (if your outcasts be at the end of heaven — Deut 30:4) |
| brought_into_the_fathers_land_again | heaven | וֶהֱבִֽיאֲךָ יְהוָה אֱלֹהֶיךָ אֶל הָאָרֶץ אֲשֶׁר יָרְשׁוּ… (and the LORD your God will bring you into the land which your fathers possessed — Deut 30:5) |
| multiplied_above_the_fathers | heaven | וְהֵיטִֽבְךָ וְהִרְבְּךָ מֵאֲבֹתֶֽיךָ (and He will do you good and multiply you above your fathers — Deut 30:5) |
| heart_circumcised_by_the_lord | heaven | וּמָל יְהוָה אֱלֹהֶיךָ אֶת לְבָבְךָ (and the LORD your God will circumcise your heart — Deut 30:6) |
| curses_put_on_the_enemies | heaven | וְנָתַן יְהוָה אֱלֹהֶיךָ אֵת כָּל הָאָלוֹת הָאֵלֶּה עַל… (and the LORD your God will put all these curses upon your enemies — Deut 30:7) |
| return_and_hearken_and_do_commanded | status | וְאַתָּה תָשׁוּב וְשָׁמַעְתָּ בְּקוֹל יְהוָה (and you shall return and hearken to the voice of the LORD — Deut 30:8) |
| abounding_in_fruit_of_body_cattle_ground | heaven | וְהוֹתִֽירְךָ יְהוָה אֱלֹהֶיךָ בְּכֹל מַעֲשֵׂה יָדֶךָ (and the LORD your God will make you abound in all the work of your hand — Deut 30:9) |
| rejoiced_over_as_over_the_fathers | heaven | כִּי יָשׁוּב יְהוָה לָשׂוּשׂ עָלֶיךָ לְטוֹב (for the LORD will again rejoice over you for good — Deut 30:9) |
| commandment_not_too_hard_nor_far | status | לֹֽא נִפְלֵאת הִוא מִמְּךָ וְלֹא רְחֹקָה הִֽוא (it is not too hard for you, nor is it far off — Deut 30:11) |
| commandment_not_in_heaven_nor_beyond_the_sea | status | לֹא בַשָּׁמַיִם הִוא (it is not in heaven — Deut 30:12) |
| commandment_in_mouth_and_heart_to_do | status | כִּֽי קָרוֹב אֵלֶיךָ הַדָּבָר מְאֹד בְּפִיךָ וּבִֽלְבָבְךָ… (but the word is very near to you, in your mouth and in your heart, to do it — Deut 30:14) |
| life_and_death_set_before_israel | status | רְאֵה נָתַתִּי לְפָנֶיךָ הַיּוֹם אֶת הַֽחַיִּים וְאֶת… (see, I have set before you this day life and good, and death and evil — Deut 30:15) |
| choose_life_commanded | status | וּבָֽחַרְתָּ בַּֽחַיִּים לְמַעַן תִּחְיֶה אַתָּה וְזַרְעֶֽךָ (therefore choose life, that you may live, you and your seed — Deut 30:19) |
| living_and_multiplying_for_hearkening | heaven | וְחָיִיתָ וְרָבִיתָ וּבֵֽרַכְךָ יְהוָה אֱלֹהֶיךָ (that you may live and multiply, and the LORD your God bless you — Deut 30:16) |
| perishing_for_turning_away | heaven | הִגַּדְתִּי לָכֶם הַיּוֹם כִּי אָבֹד תֹּאבֵדוּן (I declare to you this day that you shall surely perish — Deut 30:18) |
| length_of_days_on_the_land_promised | heaven | כִּי הוּא חַיֶּיךָ וְאֹרֶךְ יָמֶיךָ (for He is your life and the length of your days — Deut 30:20) |
| joshua_to_cross_before_israel | status | יְהוֹשֻׁעַ הוּא עֹבֵר לְפָנֶיךָ כַּאֲשֶׁר דִּבֶּר יְהוָֽה (Joshua, he shall cross before you, as the LORD has spoken — Deut 31:3) |
| nations_dispossessed_as_sihon_and_og_promised | heaven | וְעָשָׂה יְהוָה לָהֶם כַּאֲשֶׁר עָשָׂה לְסִיחוֹן וּלְעוֹג (and the LORD will do to them as He did to Sihon and to Og — Deut 31:4) |
| be_strong_and_courageous_commanded | status | חִזְקוּ וְאִמְצוּ אַל תִּֽירְאוּ וְאַל תַּעַרְצוּ… (be strong and of good courage, fear not nor be dismayed at them — Deut 31:6) |
| joshua_charged_to_bring_israel_in | status | כִּי אַתָּה תָּבוֹא אֶת הָעָם הַזֶּה אֶל הָאָרֶץ (for you shall go with this people into the land — Deut 31:7) |
| law_written_and_given_to_priests_and_elders | status | וַיִּכְתֹּב מֹשֶׁה אֶת הַתּוֹרָה הַזֹּאת וַֽיִּתְּנָהּ אֶל… (and Moses wrote this law and gave it to the priests the sons of Levi — Deut 31:9) |
| hakhel_reading_commanded | status | תִּקְרָא אֶת הַתּוֹרָה הַזֹּאת נֶגֶד כָּל יִשְׂרָאֵל… (you shall read this law before all Israel in their ears — Deut 31:11) |
| hakhel_assembly_of_all_commanded | status | הַקְהֵל אֶת הָעָם הָֽאֲנָשִׁים וְהַנָּשִׁים וְהַטַּף… (assemble the people, the men and the women and the children, and your stranger who is within your gates — Deut 31:12) |
| hakhel_children_hear_and_learn_commanded | status | וּבְנֵיהֶם אֲשֶׁר לֹֽא יָדְעוּ יִשְׁמְעוּ וְלָמְדוּ (and their children who have not known shall hear and learn — Deut 31:13) |
| moses_days_approach_to_die | status | הֵן קָרְבוּ יָמֶיךָ לָמוּת (behold, your days approach to die — Deut 31:14) |
| moses_to_sleep_with_the_fathers | status | הִנְּךָ שֹׁכֵב עִם אֲבֹתֶיךָ (behold, you shall sleep with your fathers — Deut 31:16) |
| future_whoring_after_foreign_gods_foretold | heaven | וְקָם הָעָם הַזֶּה וְזָנָה אַחֲרֵי אֱלֹהֵי נֵֽכַר הָאָרֶץ (and this people will rise and whore after the gods of the land — Deut 31:16) |
| covenant_breaking_foretold | heaven | וַעֲזָבַנִי וְהֵפֵר אֶת בְּרִיתִי אֲשֶׁר כָּרַתִּי אִתּֽוֹ (and will forsake Me and break My covenant which I cut with them — Deut 31:16) |
| face_hidden_and_forsaken_foretold | heaven | וַעֲזַבְתִּים וְהִסְתַּרְתִּי פָנַי מֵהֶם (and I will forsake them and hide My face from them — Deut 31:17) |
| evils_and_troubles_befall_foretold | heaven | וּמְצָאֻהוּ רָעוֹת רַבּוֹת וְצָרוֹת (and many evils and troubles shall find them — Deut 31:17) |
| song_writing_commanded | status | וְעַתָּה כִּתְבוּ לָכֶם אֶת הַשִּׁירָה הַזֹּאת (now therefore write this song for yourselves — Deut 31:19) |
| song_taught_and_put_in_mouths_commanded | status | וְלַמְּדָהּ אֶת בְּנֵי יִשְׂרָאֵל שִׂימָהּ בְּפִיהֶם (and teach it to the children of Israel, put it in their mouths — Deut 31:19) |
| song_a_witness_against_israel | status | לְמַעַן תִּהְיֶה לִּי הַשִּׁירָה הַזֹּאת לְעֵד בִּבְנֵי… (that this song may be for Me a witness against the children of Israel — Deut 31:19) |
| song_written_and_taught_by_moses | status | וַיִּכְתֹּב מֹשֶׁה אֶת הַשִּׁירָה הַזֹּאת בַּיּוֹם הַהוּא… (and Moses wrote this song the same day and taught it to the children of Israel — Deut 31:22) |
| joshua_commissioned_to_bring_israel_in | status | כִּי אַתָּה תָּבִיא אֶת בְּנֵי יִשְׂרָאֵל אֶל הָאָרֶץ… (for you shall bring the children of Israel into the land which I swore to them — Deut 31:23) |
| lord_with_joshua_promised | heaven | וְאָנֹכִי אֶֽהְיֶה עִמָּֽךְ (and I will be with you — Deut 31:23) |
| book_of_the_law_beside_the_ark_commanded | status | לָקֹחַ אֵת סֵפֶר הַתּוֹרָה הַזֶּה וְשַׂמְתֶּם אֹתוֹ מִצַּד… (take this book of the law and put it beside the ark of the covenant of the LORD your God — Deut 31:26) |
| book_a_witness_against_israel | status | וְהָֽיָה שָׁם בְּךָ לְעֵֽד (that it may be there for a witness against you — Deut 31:26) |
| elders_and_officers_assembled_commanded | status | הַקְהִילוּ אֵלַי אֶת כָּל זִקְנֵי שִׁבְטֵיכֶם וְשֹׁטְרֵיכֶם (assemble to me all the elders of your tribes and your officers — Deut 31:28) |
| corruption_after_moses_death_foretold | heaven | כִּי יָדַעְתִּי אַחֲרֵי מוֹתִי כִּֽי הַשְׁחֵת תַּשְׁחִתוּן (for I know that after my death you will surely corrupt yourselves — Deut 31:29) |
| song_spoken_to_the_assembly_to_its_end | status | וַיְדַבֵּר מֹשֶׁה בְּאָזְנֵי כָּל קְהַל יִשְׂרָאֵל אֶת… (and Moses spoke in the ears of all the assembly of Israel the words of this song, until they were finished — Deut 31:30) |
| doctrine_as_rain_and_dew_likened | status | יַעֲרֹף כַּמָּטָר לִקְחִי תִּזַּל כַּטַּל אִמְרָתִי (my doctrine shall drop as the rain, my speech distil as the dew — Deut 32:2) |
| name_of_the_lord_proclaimed_greatness_ascribed | status | כִּי שֵׁם יְהוָה אֶקְרָא הָבוּ גֹדֶל לֵאלֹהֵֽינוּ (for I will proclaim the Name of the LORD — ascribe greatness to our God — Deut 32:3) |
| the_rock_perfect_and_just_declared | status | הַצּוּר תָּמִים פָּעֳלוֹ כִּי כָל דְּרָכָיו מִשְׁפָּט (the Rock, His work is perfect, for all His ways are justice — Deut 32:4) |
| generation_crooked_not_his_children | status | שִׁחֵת לוֹ לֹא בָּנָיו מוּמָם דּוֹר עִקֵּשׁ וּפְתַלְתֹּֽל (is corruption His? no — His children's is the blemish; a perverse and crooked generation — Deut 32:5) |
| father_who_acquired_you_requited | status | הֲלוֹא הוּא אָבִיךָ קָּנֶךָ הוּא עָֽשְׂךָ וַֽיְכֹנְנֶֽךָ (do you thus requite the LORD, O foolish people and unwise? is He not your Father who acquired you? — Deut 32:6) |
| days_of_old_remember_commanded | status | זְכֹר יְמוֹת עוֹלָם בִּינוּ שְׁנוֹת דּוֹר וָדוֹר (remember the days of old, consider the years of many generations; ask your father and he will tell you — Deut 32:7) |
| nations_bounds_set_by_number_of_israel | status | יַצֵּב גְּבֻלֹת עַמִּים לְמִסְפַּר בְּנֵי יִשְׂרָאֵֽל (when the Most High gave the nations their inheritance, when He separated the sons of man, He set the borders of the peoples by the number of the children of Israel — Deut 32:8) |
| lords_portion_his_people_jacob | status | כִּי חֵלֶק יְהֹוָה עַמּוֹ יַעֲקֹב חֶבֶל נַחֲלָתֽוֹ (for the LORD's portion is His people, Jacob the lot of His inheritance — Deut 32:9) |
| found_in_the_desert_encircled_and_kept | status | יִמְצָאֵהוּ בְּאֶרֶץ מִדְבָּר וּבְתֹהוּ יְלֵל יְשִׁמֹן… (He found him in a desert land, and in the waste, the howling wilderness; He compassed him about, He cared for him — Deut 32:10) |
| apple_of_his_eye_kept | status | יִצְּרֶנְהוּ כְּאִישׁוֹן עֵינֽוֹ (He kept him as the apple of His eye — Deut 32:10) |
| as_an_eagle_stirring_its_nest_borne | status | כְּנֶשֶׁר יָעִיר קִנּוֹ עַל גּוֹזָלָיו יְרַחֵף (as an eagle stirs up her nest, hovers over her young, spreads her wings, takes them, bears them on her pinions — Deut 32:11) |
| the_lord_alone_led_no_foreign_god | status | יְהוָה בָּדָד יַנְחֶנּוּ וְאֵין עִמּוֹ אֵל נֵכָֽר (the LORD alone led him, and there was no strange god with him — Deut 32:12) |
| heights_of_the_land_ridden_honey_from_the_rock | status | וַיֵּנִקֵהֽוּ דְבַשׁ מִסֶּלַע וְשֶׁמֶן מֵחַלְמִישׁ צֽוּר (He made him ride on the high places of the earth; and He made him suck honey out of the crag and oil out of the flinty rock — Deut 32:13) |
| feast_of_curd_milk_fat_and_wine_given | status | חֶמְאַת בָּקָר וַחֲלֵב צֹאן עִם חֵלֶב כָּרִים (curd of kine and milk of sheep, with fat of lambs and rams of Bashan — Deut 32:14) |
| jeshurun_fat_kicked_forsook_god | status | וַיִּשְׁמַן יְשֻׁרוּן וַיִּבְעָט שָׁמַנְתָּ עָבִיתָ… (but Jeshurun grew fat and kicked — you grew fat, you grew thick, you became gross — and he forsook God who made him — Deut 32:15) |
| demons_and_new_gods_sacrificed | status | יִזְבְּחוּ לַשֵּׁדִים לֹא אֱלֹהַ אֱלֹהִים לֹא יְדָעוּם (they sacrificed to demons, no‑gods, gods they knew not, new ones that came up of late — Deut 32:17) |
| rock_that_begot_you_forgotten | status | צוּר יְלָדְךָ תֶּשִׁי וַתִּשְׁכַּח אֵל מְחֹלְלֶֽךָ (of the Rock that begot you you were unmindful, and forgot God who bore you — Deut 32:18) |
| jealousy_by_no_people_foolish_nation | heaven | וַאֲנִי אַקְנִיאֵם בְּלֹא עָם בְּגוֹי נָבָל אַכְעִיסֵֽם (and I will rouse them to jealousy with a no‑people, with a vile nation I will provoke them — Deut 32:21) |
| fire_kindled_to_the_lowest_sheol | heaven | כִּי אֵשׁ קָדְחָה בְאַפִּי וַתִּיקַד עַד שְׁאוֹל תַּחְתִּית (for a fire is kindled in My nostril and burns to the depths of Sheol — Deut 32:22) |
| evils_heaped_arrows_spent | heaven | אַסְפֶּה עָלֵימוֹ רָעוֹת חִצַּי אֲכַלֶּה בָּֽם (I will heap evils upon them, I will spend My arrows upon them — Deut 32:23) |
| hunger_beasts_serpents_sword_terror_sent | heaven | וְשֶׁן בְּהֵמוֹת אֲשַׁלַּח בָּם עִם חֲמַת זֹחֲלֵי עָפָֽר (the teeth of beasts I will send upon them, with the venom of crawling things of the dust — Deut 32:24) |
| blotting_out_stayed_by_the_enemys_boast | heaven | לוּלֵי כַּעַס אוֹיֵב אָגוּר פֶּֽן יְנַכְּרוּ צָרֵימוֹ (were it not that I dreaded the enemy's provocation, lest they say: our hand is exalted — Deut 32:27) |
| nation_void_of_counsel | status | כִּי גוֹי אֹבַד עֵצוֹת הֵמָּה וְאֵין בָּהֶם תְּבוּנָֽה (for they are a nation void of counsel, and there is no understanding in them — Deut 32:28) |
| one_chasing_a_thousand_rock_sold_them | status | אֵיכָה יִרְדֹּף אֶחָד אֶלֶף וּשְׁנַיִם יָנִיסוּ רְבָבָה (how should one chase a thousand, and two put ten thousand to flight, except their Rock had sold them — Deut 32:30) |
| vine_of_sodom_gall_grapes | status | כִּֽי מִגֶּפֶן סְדֹם גַּפְנָם וּמִשַּׁדְמֹת עֲמֹרָה (for their vine is of the vine of Sodom, and of the fields of Gomorrah — Deut 32:32) |
| vengeance_laid_up_in_store_sealed | heaven | הֲלֹא הוּא כָּמֻס עִמָּדִי חָתֻם בְּאוֹצְרֹתָֽי (is not this laid up in store with Me, sealed up in My treasuries? vengeance is Mine, and recompense — Deut 32:34) |
| lord_judges_his_people_repents_himself | heaven | כִּֽי יָדִין יְהוָה עַמּוֹ וְעַל עֲבָדָיו יִתְנֶחָם (for the LORD will judge His people, and repent Himself for His servants — Deut 32:36) |
| where_are_their_gods_asked | status | וְאָמַר אֵי אֱלֹהֵימוֹ צוּר חָסָיוּ בֽוֹ (and He will say: where are their gods, the Rock in whom they trusted — Deut 32:37) |
| i_i_am_he_no_god_beside_me | status | רְאוּ עַתָּה כִּי אֲנִי אֲנִי הוּא וְאֵין אֱלֹהִים עִמָּדִי (see now that I, even I, am He, and there is no god with Me — Deut 32:39) |
| i_kill_and_make_alive_none_delivers | status | אֲנִי אָמִית וַאֲחַיֶּה מָחַצְתִּי וַאֲנִי אֶרְפָּא וְאֵין… (I kill and I make alive, I have wounded and I heal, and there is none that can deliver out of My hand — Deut 32:39) |
| hand_lifted_to_heaven_live_forever_sworn | status | כִּֽי אֶשָּׂא אֶל שָׁמַיִם יָדִי וְאָמַרְתִּי חַי אָנֹכִי… (for I lift up My hand to heaven and say: as I live forever — Deut 32:40) |
| sword_whetted_vengeance_rendered | heaven | אִם שַׁנּוֹתִי בְּרַק חַרְבִּי וְתֹאחֵז בְּמִשְׁפָּט יָדִי… (if I whet My glittering sword, and My hand take hold on judgment, I will render vengeance to My adversaries — Deut 32:41) |
| nations_sing_with_his_people_land_atones | heaven | הַרְנִינוּ גוֹיִם עַמּוֹ כִּי דַם עֲבָדָיו יִקּוֹם (sing aloud, O nations, of His people, for He avenges the blood of His servants — Deut 32:43) |
| song_spoken_in_the_ears_of_the_people | status | וַיָּבֹא מֹשֶׁה וַיְדַבֵּר אֶת כָּל דִּבְרֵי הַשִּׁירָֽה… (and Moses came and spoke all the words of this song in the ears of the people — Deut 32:44) |
| hoshea_speaks_the_song_beside_moses | status | הוּא וְהוֹשֵׁעַ בִּן נֽוּן (he and Hoshea the son of Nun — Deut 32:44) |
| set_your_heart_to_these_words_commanded | status | שִׂימוּ לְבַבְכֶם לְכָל הַדְּבָרִים אֲשֶׁר אָנֹכִי מֵעִיד… (set your heart to all the words which I testify against you this day, that you may command your children to observe to do all the words of this law — Deut 32:46) |
| it_is_your_life_no_empty_matter | status | כִּי לֹֽא דָבָר רֵק הוּא מִכֶּם כִּי הוּא חַיֵּיכֶם (for it is no vain thing for you, because it is your life — Deut 32:47) |
| go_up_to_nebo_see_the_land_commanded | status | עֲלֵה אֶל הַר הָעֲבָרִים הַזֶּה הַר נְבוֹ (go up into this mountain of Abarim, Mount Nebo — Deut 32:49) |
| die_in_the_mountain_gathered_to_your_people_commanded | status | וּמֻת בָּהָר אֲשֶׁר אַתָּה עֹלֶה שָׁמָּה וְהֵאָסֵף אֶל… (and die in the mount where you go up, and be gathered to your people — Deut 32:50) |
| as_aaron_died_in_hor_and_was_gathered | status | כַּֽאֲשֶׁר מֵת אַהֲרֹן אָחִיךָ בְּהֹר הָהָר וַיֵּאָסֶף אֶל… (as Aaron your brother died in Mount Hor and was gathered to his people — Deut 32:50) |
| trespassed_at_meribath_kadesh_not_sanctified | status | עַל אֲשֶׁר מְעַלְתֶּם בִּי בְּתוֹךְ בְּנֵי יִשְׂרָאֵל… (because you trespassed against Me in the midst of the children of Israel at the waters of Meribath‑kadesh, in the wilderness of Zin — Deut 32:51) |
| see_the_land_from_afar_not_go_there | heaven | כִּי מִנֶּגֶד תִּרְאֶה אֶת הָאָרֶץ וְשָׁמָּה לֹא תָבוֹא (for you shall see the land before you, but there you shall not go — Deut 32:52) |
| blessing_given_before_moses_death | status | וְזֹאת הַבְּרָכָה אֲשֶׁר בֵּרַךְ מֹשֶׁה אִישׁ הָאֱלֹהִים (and this is the blessing which Moses the man of God blessed the children of Israel before his death — Deut 33:1) |
| the_lord_came_from_sinai_seir_paran_declared | status | יְהוָה מִסִּינַי בָּא וְזָרַח מִשֵּׂעִיר לָמוֹ (the LORD came from Sinai, and rose from Seir unto them; He shone from mount Paran — Deut 33:2) |
| fiery_law_from_his_right_hand_declared | status | מִֽימִינוֹ אשדת לָֽמוֹ (at His right hand a fiery law unto them — Deut 33:2) |
| lover_of_the_peoples_holy_ones_in_his_hand_declared | status | אַף חֹבֵב עַמִּים כָּל קְדֹשָׁיו בְּיָדֶךָ (yea, He loves the peoples, all His holy ones are in Your hand — Deut 33:3) |
| law_commanded_the_inheritance_of_jacob_declared | status | תּוֹרָה צִוָּה לָנוּ מֹשֶׁה מוֹרָשָׁה קְהִלַּת יַעֲקֹֽב (Moses commanded us a law, an inheritance of the congregation of Jacob — Deut 33:4) |
| king_in_jeshurun_when_the_heads_gathered_declared | status | וַיְהִי בִישֻׁרוּן מֶלֶךְ בְּהִתְאַסֵּף רָאשֵׁי עָם (and there was a king in Jeshurun when the heads of the people gathered — Deut 33:5) |
| reuben_to_live_and_not_die_blessed | status | יְחִי רְאוּבֵן וְאַל יָמֹת (let Reuben live, and not die — Deut 33:6) |
| judahs_voice_heard_brought_to_his_people_blessed | status | שְׁמַע יְהוָה קוֹל יְהוּדָה וְאֶל עַמּוֹ תְּבִיאֶנּוּ (hear, LORD, the voice of Judah, and bring him in unto his people — Deut 33:7) |
| levi_thummim_and_urim_proved_at_massah_blessed | status | תֻּמֶּיךָ וְאוּרֶיךָ לְאִישׁ חֲסִידֶךָ אֲשֶׁר נִסִּיתוֹ… (Your Thummim and Your Urim be with Your pious man, whom You proved at Massah — Deut 33:8) |
| levi_father_and_mother_unseen_covenant_kept | status | הָאֹמֵר לְאָבִיו וּלְאִמּוֹ לֹא רְאִיתִיו (who said of his father and of his mother: I have not seen him — Deut 33:9) |
| levi_teaches_jacob_incense_and_whole_offering | status | יוֹרוּ מִשְׁפָּטֶיךָ לְיַעֲקֹב וְתוֹרָתְךָ לְיִשְׂרָאֵל (they shall teach Jacob Your ordinances, and Israel Your law — Deut 33:10) |
| levi_substance_blessed_loins_of_his_foes_smitten | status | בָּרֵךְ יְהוָה חֵילוֹ וּפֹעַל יָדָיו תִּרְצֶה (bless, LORD, his substance, and accept the work of his hands — Deut 33:11) |
| benjamin_beloved_dwells_in_safety_between_his_shoulders_blessed | status | יְדִיד יְהֹוָה יִשְׁכֹּן לָבֶטַח עָלָיו (the beloved of the LORD shall dwell in safety by Him — Deut 33:12) |
| joseph_land_blessed_with_the_precious_things | status | מְבֹרֶכֶת יְהֹוָה אַרְצוֹ מִמֶּגֶד שָׁמַיִם מִטָּל (blessed of the LORD be his land; for the precious things of heaven, for the dew — Deut 33:13) |
| joseph_the_bush_dweller_favor_on_the_crown_separate_from_his_brethren | status | וּרְצוֹן שֹׁכְנִי סְנֶה תָּבוֹאתָה לְרֹאשׁ יוֹסֵף (and the good will of Him that dwelt in the bush; let the blessing come upon the head of Joseph — Deut 33:16) |
| joseph_firstling_ox_horns_ephraim_myriads_manasseh_thousands | status | בְּכוֹר שׁוֹרוֹ הָדָר לוֹ וְקַרְנֵי רְאֵם קַרְנָיו (his firstling bullock, majesty is his, and his horns are the horns of the wild ox — Deut 33:17) |
| zebulun_going_out_issachar_in_tents_blessed | status | שְׂמַח זְבוּלֻן בְּצֵאתֶךָ וְיִשָּׂשכָר בְּאֹהָלֶֽיךָ (rejoice, Zebulun, in your going out, and Issachar, in your tents — Deut 33:18) |
| peoples_called_to_the_mountain_sacrifices_of_righteousness | status | עַמִּים הַר יִקְרָאוּ שָׁם יִזְבְּחוּ זִבְחֵי צֶדֶק (they shall call peoples unto the mountain; there shall they offer sacrifices of righteousness — Deut 33:19) |
| gad_enlarged_lioness_first_part_lawgivers_portion_blessed | status | בָּרוּךְ מַרְחִיב גָּד כְּלָבִיא שָׁכֵן (blessed be He that enlarges Gad; he dwells as a lioness — Deut 33:20) |
| gad_came_with_the_heads_righteousness_of_the_lord_executed | status | וַיֵּתֵא רָאשֵׁי עָם צִדְקַת יְהוָה עָשָׂה (and there came the heads of the people; he executed the righteousness of the LORD — Deut 33:21) |
| dan_lions_whelp_leaps_from_bashan_blessed | status | דָּן גּוּר אַרְיֵה יְזַנֵּק מִן הַבָּשָֽׁן (Dan is a lion's whelp, that leaps forth from Bashan — Deut 33:22) |
| naphtali_sated_with_favor_sea_and_south_blessed | status | נַפְתָּלִי שְׂבַע רָצוֹן וּמָלֵא בִּרְכַּת יְהוָה (O Naphtali, satisfied with favor, and full with the blessing of the LORD — Deut 33:23) |
| asher_blessed_above_sons_foot_dipped_in_oil | status | בָּרוּךְ מִבָּנִים אָשֵׁר יְהִי רְצוּי אֶחָיו (blessed be Asher above sons; let him be the favored of his brethren — Deut 33:24) |
| iron_and_brass_bars_strength_as_your_days_blessed | status | בַּרְזֶל וּנְחֹשֶׁת מִנְעָלֶיךָ וּכְיָמֶיךָ דָּבְאֶֽךָ (iron and brass shall be your bars; and as your days, so shall your strength be — Deut 33:25) |
| none_like_the_god_of_jeshurun_rider_of_the_heaven_declared | status | אֵין כָּאֵל יְשֻׁרוּן רֹכֵב שָׁמַיִם בְעֶזְרֶךָ (there is none like the God of Jeshurun, who rides upon the heaven as your help — Deut 33:26) |
| eternal_god_dwelling_everlasting_arms_enemy_driven_out_declared | status | מְעֹנָה אֱלֹהֵי קֶדֶם וּמִתַּחַת זְרֹעֹת עוֹלָם (the eternal God is a dwelling place, and underneath are the everlasting arms — Deut 33:27) |
| israel_dwells_in_safety_alone_fountain_of_jacob_declared | status | וַיִּשְׁכֹּן יִשְׂרָאֵל בֶּטַח בָּדָד עֵין יַעֲקֹב (and Israel dwells in safety, the fountain of Jacob alone — Deut 33:28) |
| happy_are_you_israel_shield_and_sword_high_places_trodden_declared | status | אַשְׁרֶיךָ יִשְׂרָאֵל מִי כָמוֹךָ עַם נוֹשַׁע בַּֽיהוָה (happy are you, O Israel, who is like unto you, a people saved by the LORD — Deut 33:29) |
| moses_went_up_to_nebo_as_commanded | status | וַיַּעַל מֹשֶׁה מֵֽעַרְבֹת מוֹאָב אֶל הַר נְבוֹ (and Moses went up from the plains of Moab to Mount Nebo — Deut 34:1) |
| the_whole_land_shown_to_moses_gilead_to_zoar | status | וַיַּרְאֵהוּ יְהוָה אֶת כָּל הָאָרֶץ (and the LORD showed him all the land — Deut 34:1) |
| land_sworn_to_the_fathers_shown_at_the_end_declared | status | זֹאת הָאָרֶץ אֲשֶׁר נִשְׁבַּעְתִּי לְאַבְרָהָם לְיִצְחָק… (this is the land which I swore to Abraham, to Isaac and to Jacob — Deut 34:4) |
| moses_died_by_the_mouth_of_the_lord | status | וַיָּמָת שָׁם מֹשֶׁה עֶֽבֶד יְהוָה (and Moses the servant of the LORD died there — Deut 34:5) |
| buried_by_the_lord_grave_unknown | status | וְלֹֽא יָדַע אִישׁ אֶת קְבֻרָתוֹ (and no man knows his grave — Deut 34:6) |
| three_gifts_merits_withdrawn_at_the_third_death | status | בְּאֶרֶץ מוֹאָב עַל פִּי יְהוָֽה (in the land of Moab by the mouth of the LORD — Deut 34:5) |
| died_at_a_hundred_and_twenty_eye_undimmed | status | וּמֹשֶׁה בֶּן מֵאָה וְעֶשְׂרִים שָׁנָה בְּמֹתוֹ (and Moses was a hundred and twenty years old when he died — Deut 34:7) |
| days_of_weeping_for_moses_ended | status | וַֽיִּתְּמוּ יְמֵי בְכִי אֵבֶל מֹשֶֽׁה (and the days of weeping in the mourning for Moses were ended — Deut 34:8) |
| spirit_of_wisdom_by_the_hands_laid | status | וִֽיהוֹשֻׁעַ בִּן נוּן מָלֵא רוּחַ חָכְמָה (and Joshua the son of Nun was full of the spirit of wisdom — Deut 34:9) |
| israel_hearkened_to_joshua_as_the_lord_commanded_moses | status | וַיִּשְׁמְעוּ אֵלָיו בְּנֵֽי יִשְׂרָאֵל (and the children of Israel hearkened to him — Deut 34:9) |
| no_prophet_like_moses_face_to_face_declared | status | וְלֹֽא קָם נָבִיא עוֹד בְּיִשְׂרָאֵל כְּמֹשֶׁה (and there arose not a prophet since in Israel like Moses — Deut 34:10) |
| signs_mighty_hand_great_terror_in_the_sight_of_all_israel_declared | status | וּלְכֹל הַיָּד הַחֲזָקָה וּלְכֹל הַמּוֹרָא הַגָּדוֹל (and all the mighty hand and all the great terror — Deut 34:12) |

### 5b. The event kinds

| event kind | form | the text's words (English) |
|---|---|---|
| installation_commanded | speech | קַח אֶת אַהֲרֹן וְאֶת בָּנָיו אִתּוֹ וְאֵת הַבְּגָדִים (take Aaron and his sons with him, and the garments — Lev 8:2) |
| milluim_blood_sprinkled | act | וַיַּז עַל אַהֲרֹן עַל בְּגָדָיו וְעַל בָּנָיו (and he sprinkled on Aaron, on his garments, and on his sons — Lev 8:30) |
| milluim_leftover | speech | וְהַנּוֹתָר בַּבָּשָׂר וּבַלָּחֶם בָּאֵשׁ תִּשְׂרֹפוּ (and what remains of the flesh and of the bread you shall burn in fire — Lev 8:32) |
| erected | act | הוּקַם הַמִּשְׁכָּן (the tabernacle was erected — Exod 40:17) |
| testimony_placed | act | וַיִּתֵּן אֶת הָעֵדֻת אֶל הָאָרֹן (and he put the testimony into the ark — Exod 40:20) |
| veil_hung | act | וַיָּשֶׂם אֵת פָּרֹכֶת הַמָּסָךְ וַיָּסֶךְ עַל אֲרוֹן… (and he set the veil of the screen and screened the ark of the testimony — Exod 40:21) |
| bread_arranged | act | וַיַּעֲרֹךְ עָלָיו עֵרֶךְ לֶחֶם לִפְנֵי יְהוָה (and he arranged on it the row of bread before the LORD — Exod 40:23) |
| lamps_raised | act | וַיַּעַל הַנֵּרֹת לִפְנֵי יְהוָה (and he raised the lamps before the LORD — Exod 40:25) |
| incense_burned | act | וַיַּקְטֵר עָלָיו קְטֹרֶת סַמִּים (and he burned on it incense of spices — Exod 40:27) |
| tamid_offered | act | וַיַּעַל עָלָיו אֶת הָעֹלָה וְאֶת הַמִּנְחָה (and he offered on it the burnt offering and the meal offering — Exod 40:29) |
| hands_feet_washed | act | וְרָחֲצוּ מִמֶּנּוּ מֹשֶׁה וְאַהֲרֹן וּבָנָיו אֶת יְדֵיהֶם… (and Moses and Aaron and his sons washed from it their hands and their feet — Exod 40:31) |
| work_finished | act | וַיְכַל מֹשֶׁה אֶת הַמְּלָאכָה (and Moses finished the work — Exod 40:33) |
| glory_filled | act | וּכְבוֹד יְהוָה מָלֵא אֶת הַמִּשְׁכָּן (and the glory of the LORD filled the tabernacle — Exod 40:34) |
| could_not_enter | act | וְלֹא יָכֹל מֹשֶׁה לָבוֹא אֶל אֹהֶל מוֹעֵד (and Moses could not enter the tent of meeting — Exod 40:35) |
| called_from_the_tent | speech | וַיִּקְרָא אֶל מֹשֶׁה וַיְדַבֵּר יְהוָה אֵלָיו מֵאֹהֶל… (and He called to Moses, and the LORD spoke to him from the tent of meeting — Lev 1:1) |
| cloud_lifted | act | וּבְהֵעָלוֹת הֶעָנָן מֵעַל הַמִּשְׁכָּן יִסְעוּ בְּנֵי… (and when the cloud was taken up from over the tabernacle the sons of Israel journeyed — Exod 40:36) |
| died | act | וַתָּמָת שָׂרָה (and Sarah died — Gen 23:2) |
| purchased | act | וַיִּשְׁקֹל אַבְרָהָם לְעֶפְרֹן אֶת הַכֶּסֶף (and Abraham weighed to Ephron the silver — Gen 23:16) |
| buried | act | קָבַר אַבְרָהָם אֶת שָׂרָה אִשְׁתּוֹ (Abraham buried Sarah his wife — Gen 23:19) |
| commissioned | speech | שִׂים נָא יָדְךָ תַּחַת יְרֵכִי (put, please, your hand under my thigh — Gen 24:2) |
| gifts_given | act | וַיִּקַּח הָאִישׁ נֶזֶם זָהָב (and the man took a gold ring — Gen 24:22) |
| consented | speech | קַח וָלֵךְ (take and go — Gen 24:51) |
| handed | act | וַיְשַׁלְּחוּ אֶת רִבְקָה (and they sent Rebekah — Gen 24:59) |
| married | act | וַיִּקַּח אֶת רִבְקָה וַתְּהִי לוֹ לְאִשָּׁה (and he took Rebekah and she became his wife — Gen 24:67) |
| sinew_barred | statute | לֹא יֹאכְלוּ בְנֵי יִשְׂרָאֵל אֶת גִּיד הַנָּשֶׁה (the sons of Israel shall not eat the sinew of the thigh‑vein — Gen 32:33) |
| renamed | speech | וְהָיָה שִׁמְךָ אַבְרָהָם (and your name shall be Abraham — Gen 17:5) |
| slain | act | וַיְמִתֵהוּ יְהוָה (and the LORD put him to death — Gen 38:7) |
| levirate_commanded | speech | בֹּא אֶל אֵשֶׁת אָחִיךָ וְיַבֵּם אֹתָהּ וְהָקֵם זֶרַע… (go in to your brother's wife and perform the levir's duty to her and raise seed for your brother — Gen 38:8) |
| rival_wife_taken | case | וְאִשָּׁה אֶל אֲחֹתָהּ לֹא תִקָּח לִצְרֹר לְגַלּוֹת… (and a woman to her sister you shall not take as a rival, to uncover her nakedness beside her in her lifetime — Lev 18:18) |
| widow_sent | speech | שְׁבִי אַלְמָנָה בֵית אָבִיךְ עַד יִגְדַּל שֵׁלָה בְנִי (sit as a widow in your father's house until Shelah my son grows — Gen 38:11) |
| shelah_grown | act | כִּי רָאֲתָה כִּי גָדַל שֵׁלָה (for she saw that Shelah had grown — Gen 38:14) |
| pledge_given | act | אִם תִּתֵּן עֵרָבוֹן (if you give a pledge — Gen 38:17) |
| sentenced | speech | הוֹצִיאוּהָ וְתִשָּׂרֵף (bring her out and let her be burned — Gen 38:24) |
| recognized | act | וַיַּכֵּר יְהוּדָה (and Judah recognized — Gen 38:26) |
| born_twins | act | וְהִנֵּה תְאוֹמִים בְּבִטְנָהּ (and behold, twins in her womb — Gen 38:27) |
| adopted | speech | אֶפְרַיִם וּמְנַשֶּׁה כִּרְאוּבֵן וְשִׁמְעוֹן יִהְיוּ לִי (Ephraim and Manasseh shall be mine like Reuben and Simeon — Gen 48:5) |
| crossed | act | שִׂכֵּל אֶת יָדָיו (he crossed his hands — Gen 48:14) |
| portion_given | speech | וַאֲנִי נָתַתִּי לְךָ שְׁכֶם אַחַד עַל אַחֶיךָ (and I have given you one portion above your brothers — Gen 48:22) |
| testament | speech | רְאוּבֵן בְּכֹרִי אַתָּה (Reuben, you are my firstborn — Gen 49:3) |
| burial_commanded | speech | קִבְרוּ אֹתִי אֶל אֲבֹתָי (bury me with my fathers — Gen 49:29) |
| gathered | act | וַיִּגְוַע וַיֵּאָסֶף אֶל עַמָּיו (and he expired and was gathered to his people — Gen 49:33) |
| washed | act | וַיִּרְחַץ אֹתָם בַּמָּיִם (and he washed them with water — Lev 8:6) |
| dressed | act | וַיִּתֵּן עָלָיו אֶת הַכֻּתֹּנֶת וַיַּחְגֹּר אֹתוֹ… (and he put on him the tunic and girded him with the sash and clothed him with the robe — Lev 8:7) |
| vessels_anointed | act | וַיִּמְשַׁח אֶת הַמִּשְׁכָּן וְאֶת כָּל אֲשֶׁר בּוֹ… (and he anointed the tabernacle and all that was in it and sanctified them — Lev 8:10) |
| head_anointed | act | וַיִּצֹק מִשֶּׁמֶן הַמִּשְׁחָה עַל רֹאשׁ אַהֲרֹן (and he poured of the anointing oil on Aaron's head — Lev 8:12) |
| sons_dressed | act | וַיַּלְבִּשֵׁם כֻּתֳּנֹת וַיַּחְגֹּר אֹתָם אַבְנֵט… (and he clothed them with tunics and girded them with sashes and bound caps on them — Lev 8:13) |
| hands_laid | act | וַיִּסְמֹךְ אַהֲרֹן וּבָנָיו אֶת יְדֵיהֶם עַל רֹאשׁ פַּר… (and Aaron and his sons laid their hands on the head of the sin‑offering bull — Lev 8:14) |
| bull_offered | act | וַיִּשְׁחָט וַיִּקַּח מֹשֶׁה אֶת הַדָּם (and he slaughtered, and Moses took the blood — Lev 8:15) |
| ram_olah | act | וַיַּקְרֵב אֵת אֵיל הָעֹלָה (and he brought near the ram of the burnt offering — Lev 8:18) |
| ram_miluim | act | וַיַּקְרֵב אֶת הָאַיִל הַשֵּׁנִי אֵיל הַמִּלֻּאִים (and he brought near the second ram, the ram of installation — Lev 8:22) |
| confined | speech | וּמִפֶּתַח אֹהֶל מוֹעֵד לֹא תֵצְאוּ שִׁבְעַת יָמִים (and from the door of the tent of meeting you shall not go out seven days — Lev 8:33) |
| did_all | act | וַיַּעַשׂ אַהֲרֹן וּבָנָיו אֵת כָּל הַדְּבָרִים אֲשֶׁר… (and Aaron and his sons did all the things that the LORD commanded — Lev 8:36) |
| evening_and_morning | act | וַיְהִי עֶרֶב וַיְהִי בֹקֶר יוֹם אֶחָד (and there was evening and there was morning, one day — Gen 1:5) |
| ceased_and_blessed | act | וַיִּשְׁבֹּת בַּיּוֹם הַשְּׁבִיעִי (and He ceased on the seventh day — Gen 2:2) |
| blessed_be_fruitful | speech | וַיְבָרֶךְ אֹתָם אֱלֹהִים וַיֹּאמֶר לָהֶם אֱלֹהִים פְּרוּ… (and God blessed them and God said to them: be fruitful and multiply — Gen 1:28) |
| fear_set | speech | וּמוֹרַאֲכֶם וְחִתְּכֶם יִהְיֶה עַל כָּל חַיַּת הָאָרֶץ (and the fear of you and the dread of you shall be on every beast of the earth — Gen 9:2) |
| meat_granted | speech | כָּל רֶמֶשׂ אֲשֶׁר הוּא חַי לָכֶם יִהְיֶה לְאָכְלָה (every moving thing that lives shall be food for you — Gen 9:3) |
| limb_barred | speech | אַךְ בָּשָׂר בְּנַפְשׁוֹ דָמוֹ לֹא תֹאכֵלוּ (but flesh with its life, its blood, you shall not eat — Gen 9:4) |
| blood_required | speech | וְאַךְ אֶת דִּמְכֶם לְנַפְשֹׁתֵיכֶם אֶדְרֹשׁ (and surely your blood of your lives I will require — Gen 9:5) |
| flood_sworn_off | speech | וְלֹא יִהְיֶה עוֹד מַבּוּל לְשַׁחֵת הָאָרֶץ (and there shall not be a flood again to destroy the earth — Gen 9:11) |
| bow_set | speech | אֶת קַשְׁתִּי נָתַתִּי בֶּעָנָן (My bow I have set in the cloud — Gen 9:13) |
| walk_commanded | speech | הִתְהַלֵּךְ לְפָנַי וֶהְיֵה תָמִים (walk before Me and be whole — Gen 17:1) |
| circumcision_commanded | speech | הִמּוֹל לָכֶם כָּל זָכָר (every male among you shall be circumcised — Gen 17:10) |
| circumcised | act | וַיָּמָל אֶת בְּשַׂר עָרְלָתָם (and he circumcised the flesh of their foreskin — Gen 17:23) |
| born | act | וַתַּהַר וַתֵּלֶד שָׂרָה לְאַבְרָהָם בֵּן (and Sarah conceived and bore Abraham a son — Gen 21:2) |
| offering_brought | act | הֵבִיאוּ אֵלָיו עוֹד נְדָבָה בַּבֹּקֶר בַּבֹּקֶר (they brought to him still more freewill offering morning by morning — Exod 36:3) |
| overflow_reported | speech | מַרְבִּים הָעָם לְהָבִיא (the people bring much more than enough — Exod 36:5) |
| halt_proclaimed | speech | וַיְצַו מֹשֶׁה וַיַּעֲבִירוּ קוֹל בַּמַּחֲנֶה (and Moses commanded and they made a voice pass through the camp — Exod 36:6) |
| vessel_made | act | וַיַּעֲשׂוּ כָל חֲכַם לֵב (and every wise‑hearted one made — Exod 36:8) |
| accounts_rendered | act | אֵלֶּה פְקוּדֵי הַמִּשְׁכָּן (these are the accounts of the tabernacle — Exod 38:21) |
| offering_done | act | וַיִּשְׁחַט אֶת עֵגֶל הַחַטָּאת (and he slaughtered the calf of the sin offering — Lev 9:8) |
| blessing_lifted | act | וַיִּשָּׂא אַהֲרֹן אֶת ידו אֶל הָעָם וַיְבָרְכֵם (and Aaron lifted his hands toward the people and blessed them — Lev 9:22) |
| glory_seen | act | וַיֵּרָא כְבוֹד יְהוָה אֶל כָּל הָעָם (and the glory of the LORD appeared to all the people — Lev 9:23) |
| fire_descended | act | וַתֵּצֵא אֵשׁ מִלִּפְנֵי יְהוָה וַתֹּאכַל עַל הַמִּזְבֵּחַ (and fire came out from before the LORD and consumed on the altar — Lev 9:24) |
| garment_made | act | וַיַּעַשׂ אֶת הָאֵפֹד (and he made the ephod — Exod 39:2) |
| work_completed | act | וַתֵּכֶל כָּל עֲבֹדַת מִשְׁכַּן אֹהֶל מוֹעֵד (and all the work of the tabernacle of the tent of meeting was completed — Exod 39:32) |
| delivered | act | וַיָּבִיאוּ אֶת הַמִּשְׁכָּן אֶל מֹשֶׁה (and they brought the tabernacle to Moses — Exod 39:33) |
| inspected | act | וַיַּרְא מֹשֶׁה אֶת כָּל הַמְּלָאכָה (and Moses saw all the work — Exod 39:43) |
| acquire_hebrew_slave | case | כִּי תִקְנֶה עֶבֶד עִבְרִי (when you buy a Hebrew slave — Exod 21:2) |
| slave_pierced | case | וְאִם אָמֹר יֹאמַר הָעֶבֶד (and if the slave says — Exod 21:5) |
| jubilee_proclaimed | case | וּקְרָאתֶם דְּרוֹר בָּאָרֶץ (and you shall proclaim liberty in the land — Lev 25:10) |
| ox_gores | case | וְכִי יִגַּח שׁוֹר אֶת אִישׁ אוֹ אֶת אִשָּׁה (and when an ox gores a man or a woman — Exod 21:28) |
| bailment_claim | case | כִּי יִתֵּן אִישׁ אֶל רֵעֵהוּ כֶּסֶף אוֹ כֵלִים לִשְׁמֹר (when a man gives to his neighbor silver or vessels to keep — Exod 22:6) |
| sworn_denial_admitted | case | וְכִחֵשׁ בַּעֲמִיתוֹ בְּפִקָּדוֹן (and he denies to his fellow a deposit — Lev 5:21) |
| men_quarrel | case | וְכִי יְרִיבֻן אֲנָשִׁים וְהִכָּה אִישׁ אֶת רֵעֵהוּ (and when men quarrel and a man strikes his fellow — Exod 21:18) |
| pit_opened | case | וְכִי יִפְתַּח אִישׁ בּוֹר (and when a man opens a pit — Exod 21:33) |
| field_grazed | case | כִּי יַבְעֶר אִישׁ שָׂדֶה אוֹ כֶרֶם (when a man causes a field or a vineyard to be grazed — Exod 22:4) |
| fire_spread | case | כִּי תֵצֵא אֵשׁ וּמָצְאָה קֹצִים (when fire goes out and finds thorns — Exod 22:5) |
| animal_stolen | case | כִּי יִגְנֹב אִישׁ שׁוֹר אוֹ שֶׂה וּטְבָחוֹ אוֹ מְכָרוֹ (when a man steals an ox or a sheep and slaughters it or sells it — Exod 21:37) |
| redeemed_by_deduction | case | וְהֶפְדָּהּ (and he shall let her be redeemed — Exod 21:8) |
| virgin_seduced | case | וְכִי יְפַתֶּה אִישׁ בְּתוּלָה אֲשֶׁר לֹא אֹרָשָׂה (and when a man seduces a virgin who is not betrothed — Exod 22:15) |
| slave_maimed | case | וְכִי יַכֶּה אִישׁ אֶת עֵין עַבְדּוֹ (and when a man strikes the eye of his slave — Exod 21:26) |
| pregnant_woman_struck | case | וְכִי יִנָּצוּ אֲנָשִׁים וְנָגְפוּ אִשָּׁה הָרָה (and when men fight and strike a pregnant woman — Exod 21:22) |
| altar_built | case | מִזְבַּח אֲדָמָה תַּעֲשֶׂה לִּי (an altar of earth you shall make for Me — Exod 20:24) |
| offered_on_altar | case | וְזָבַחְתָּ עָלָיו אֶת עֹלֹתֶיךָ וְאֶת שְׁלָמֶיךָ (and you shall sacrifice on it your burnt offerings and your peace offerings — Exod 20:24) |
| sorcery_done | case | מְכַשֵּׁפָה לֹא תְחַיֶּה (a sorceress you shall not let live — Exod 22:17) |
| lay_with_beast | case | כָּל שֹׁכֵב עִם בְּהֵמָה מוֹת יוּמָת (whoever lies with a beast shall surely be put to death — Exod 22:18) |
| sacrificed_to_gods | case | זֹבֵחַ לָאֱלֹהִים יָחֳרָם (he who sacrifices to gods shall be devoted to destruction — Exod 22:19) |
| stranger_wronged | case | וְגֵר לֹא תוֹנֶה וְלֹא תִלְחָצֶנּוּ (and a stranger you shall not wrong nor oppress — Exod 22:20) |
| silver_lent | case | אִם כֶּסֶף תַּלְוֶה אֶת עַמִּי (if silver you lend to My people — Exod 22:24) |
| garment_pledged | case | אִם חָבֹל תַּחְבֹּל שַׂלְמַת רֵעֶךָ עַד בֹּא הַשֶּׁמֶשׁ… (if you take in pledge the garment of your fellow, until the sun sets you shall return it to him — Exod 22:25) |
| god_or_ruler_cursed | case | אֱלֹהִים לֹא תְקַלֵּל וְנָשִׂיא בְעַמְּךָ לֹא תָאֹר (a judge you shall not curse, and a ruler among your people you shall not execrate — Exod 22:27) |
| fullness_delayed | case | מְלֵאָתְךָ וְדִמְעֲךָ לֹא תְאַחֵר (your fullness and your outflow you shall not delay — Exod 22:28) |
| firstborn_son | case | בְּכוֹר בָּנֶיךָ תִּתֶּן לִּי (the firstborn of your sons you shall give to Me — Exod 22:28) |
| firstling_born | case | שִׁבְעַת יָמִים יִהְיֶה עִם אִמּוֹ בַּיּוֹם הַשְּׁמִינִי… (seven days it shall be with its mother, on the eighth day you shall give it to Me — Exod 22:29) |
| flesh_torn | case | וּבָשָׂר בַּשָּׂדֶה טְרֵפָה לֹא תֹאכֵלוּ לַכֶּלֶב… (and flesh in the field, torn, you shall not eat, to the dog you shall throw it — Exod 22:30) |
| false_report_carried | case | לֹא תִשָּׂא שֵׁמַע שָׁוְא (you shall not carry a false report — Exod 23:1) |
| court_split | case | אַחֲרֵי רַבִּים לְהַטֹּת (after the many to incline — Exod 23:2) |
| enemys_animal_met | case | כִּי תִפְגַּע שׁוֹר אֹיִבְךָ אוֹ חֲמֹרוֹ תֹּעֶה הָשֵׁב… (when you meet the ox of your enemy or his donkey straying, you shall surely return it to him — Exod 23:4) |
| donkey_under_burden | case | כִּי תִרְאֶה חֲמוֹר שֹׂנַאֲךָ רֹבֵץ תַּחַת מַשָּׂאוֹ (when you see the donkey of one who hates you lying under its burden — Exod 23:5) |
| acquitted_retried | case | וְנָקִי וְצַדִּיק אַל תַּהֲרֹג (and the innocent and the righteous you shall not slay — Exod 23:7) |
| bribe_offered | case | וְשֹׁחַד לֹא תִקָּח (and a bribe you shall not take — Exod 23:8) |
| entered_the_land | case | כִּי יֵלֵךְ מַלְאָכִי לְפָנֶיךָ וֶהֱבִיאֲךָ (when My angel goes before you and brings you — Exod 23:23) |
| served_the_lord | case | וַעֲבַדְתֶּם אֵת יְהוָה אֱלֹהֵיכֶם וּבֵרַךְ אֶת לַחְמְךָ… (and you shall serve the LORD your God, and He will bless your bread and your water — Exod 23:25) |
| name_sworn_in_vain | case | לֹא תִשָּׂא אֶת שֵׁם יְהוָה אֱלֹהֶיךָ לַשָּׁוְא (you shall not take the name of the LORD your God in vain — Exod 20:7) |
| sabbath_remembered | case | זָכוֹר אֶת יוֹם הַשַּׁבָּת לְקַדְּשׁוֹ (remember the Sabbath day to sanctify it — Exod 20:8) |
| sabbath_labor | case | לֹא תַעֲשֶׂה כָל מְלָאכָה (you shall not do any labor — Exod 20:10) |
| person_stolen | case | לֹא תִּגְנֹב (you shall not steal — Exod 20:15) |
| cursed_the_name | case | אִישׁ אִישׁ כִּי יְקַלֵּל אֱלֹהָיו וְנָשָׂא חֶטְאוֹ (any man, when he curses his God, shall bear his sin — Lev 24:15) |
| man_struck_dead | case | וְאִישׁ כִּי יַכֶּה כָּל נֶפֶשׁ אָדָם מוֹת יוּמָת (and a man, when he strikes any human life, shall surely be put to death — Lev 24:17) |
| beast_struck_dead | case | וּמַכֵּה נֶפֶשׁ בְּהֵמָה יְשַׁלְּמֶנָּה (and he who strikes a beast's life shall pay for it — Lev 24:18) |
| blemish_given | case | וְאִישׁ כִּי יִתֵּן מוּם בַּעֲמִיתוֹ (and a man, when he gives a blemish in his fellow — Lev 24:19) |
| first_month_begun | case | הַחֹדֶשׁ הַזֶּה לָכֶם רֹאשׁ חֳדָשִׁים (this month shall be for you the beginning of months — Exod 12:2) |
| lamb_taken | case | בֶּעָשֹׂר לַחֹדֶשׁ הַזֶּה וְיִקְחוּ לָהֶם אִישׁ שֶׂה לְבֵית… (on the tenth of this month they shall take for themselves each man a lamb for a father's house — Exod 12:3) |
| withdrew_from_lamb | case | לְפִי אָכְלוֹ תָּכֹסּוּ עַל הַשֶּׂה (according to his eating you shall count for the lamb — Exod 12:4) |
| sought_to_eat | case | כָּל בֶּן נֵכָר לֹא יֹאכַל בּוֹ (no stranger shall eat of it — Exod 12:43) |
| lamb_slaughtered | case | וְשָׁחֲטוּ אֹתוֹ כֹּל קְהַל עֲדַת יִשְׂרָאֵל בֵּין… (and all the assembly of the congregation of Israel shall slaughter it between the evenings — Exod 12:6) |
| lamb_eaten | case | וְאָכְלוּ אֶת הַבָּשָׂר בַּלַּיְלָה הַזֶּה צְלִי אֵשׁ (and they shall eat the flesh on this night, roasted with fire — Exod 12:8) |
| leaven_eaten | case | כִּי כָּל אֹכֵל חָמֵץ וְנִכְרְתָה הַנֶּפֶשׁ הַהִוא… (for whoever eats leaven, that soul shall be cut off from Israel — Exod 12:15) |
| leaven_found | case | שִׁבְעַת יָמִים שְׂאֹר לֹא יִמָּצֵא בְּבָתֵּיכֶם (seven days leaven shall not be found in your houses — Exod 12:19) |
| firstborn_born | case | קַדֶּשׁ לִי כָל בְּכוֹר פֶּטֶר כָּל רֶחֶם (sanctify to Me every firstborn, opener of every womb — Exod 13:2) |
| land_sown | case | וְשֵׁשׁ שָׁנִים תִּזְרַע אֶת אַרְצֶךָ (and six years you shall sow your land — Exod 23:10) |
| feast_of_matzot_kept | case | אֶת חַג הַמַּצּוֹת תִּשְׁמֹר שִׁבְעַת יָמִים תֹּאכַל… (the feast of unleavened bread you shall keep: seven days you shall eat unleavened bread as I commanded you — Exod 23:15) |
| seventh_day_rest | case | שֵׁשֶׁת יָמִים תַּעֲשֶׂה מַעֲשֶׂיךָ וּבַיּוֹם הַשְּׁבִיעִי… (six days you shall do your deeds and on the seventh day you shall cease — Exod 23:12) |
| appeared_at_the_feast | case | שָׁלֹשׁ רְגָלִים תָּחֹג לִי בַּשָּׁנָה (three pilgrim‑feasts you shall keep to Me in the year — Exod 23:14) |
| offering_slaughtered_over_leaven | case | לֹא תִזְבַּח עַל חָמֵץ דַּם זִבְחִי (you shall not slaughter the blood of My offering over leaven — Exod 23:18) |
| first_fruits_brought | case | רֵאשִׁית בִּכּוּרֵי אַדְמָתְךָ תָּבִיא בֵּית יְהוָה… (the first of the first fruits of your land you shall bring to the house of the LORD your God — Exod 23:19) |
| kid_boiled_in_milk | case | לֹא תְבַשֵּׁל גְּדִי בַּחֲלֵב אִמּוֹ (you shall not boil a kid in its mother's milk — Exod 23:19) |
| sabbath_profaned | case | מְחַלְלֶיהָ מוֹת יוּמָת (its profaners shall surely be put to death — Exod 31:14) |
| sabbath_kept_as_sign | case | אַךְ אֶת שַׁבְּתֹתַי תִּשְׁמֹרוּ כִּי אוֹת הִוא בֵּינִי… (but My Sabbaths you shall keep, for it is a sign between Me and you — Exod 31:13) |
| holy_convocation_proclaimed | case | מוֹעֲדֵי יְהוָה אֲשֶׁר תִּקְרְאוּ אֹתָם מִקְרָאֵי קֹדֶשׁ (the appointed times of the LORD, which you shall proclaim as holy convocations — Lev 23:2) |
| paschal_offered | case | בַּחֹדֶשׁ הָרִאשׁוֹן בְּאַרְבָּעָה עָשָׂר לַחֹדֶשׁ בֵּין… (in the first month, on the fourteenth of the month, between the evenings, is the LORD's Passover — Lev 23:5) |
| yom_kippur_kept | case | וְעִנִּיתֶם אֶת נַפְשֹׁתֵיכֶם (and you shall afflict your souls — Lev 23:27) |
| harvest_reaped | case | כִּי תָבֹאוּ אֶל הָאָרֶץ אֲשֶׁר אֲנִי נֹתֵן לָכֶם… (when you come into the land which I give you and reap its harvest — Lev 23:10) |
| omer_brought | case | וַהֲבֵאתֶם אֶת עֹמֶר רֵאשִׁית קְצִירְכֶם אֶל הַכֹּהֵן (and you shall bring the sheaf, the first of your harvest, to the priest — Lev 23:10) |
| two_loaves_brought | case | מִמּוֹשְׁבֹתֵיכֶם תָּבִיאּוּ לֶחֶם תְּנוּפָה שְׁתַּיִם (from your dwellings you shall bring two loaves of waving — Lev 23:17) |
| booths_dwelt | case | בַּחֲמִשָּׁה עָשָׂר יוֹם לַחֹדֶשׁ הַשְּׁבִיעִי הַזֶּה חַג… (on the fifteenth day of this seventh month is the feast of booths, seven days to the LORD — Lev 23:34) |
| four_species_taken | case | וּלְקַחְתֶּם לָכֶם בַּיּוֹם הָרִאשׁוֹן פְּרִי עֵץ הָדָר… (and you shall take for yourselves on the first day the fruit of a beautiful tree, branches of palm trees, boughs of leafy trees, and willows of the brook — Lev 23:40) |
| offering_slaughtered | case | אָדָם כִּי יַקְרִיב מִכֶּם קָרְבָּן לַיהוָה (when a man of you brings an offering to the LORD — Lev 1:2) |
| fat_eaten | case | כָּל חֵלֶב וְכָל דָּם לֹא תֹאכֵלוּ (all fat and all blood you shall not eat — Lev 3:17) |
| meal_offering_brought | case | וְנֶפֶשׁ כִּי תַקְרִיב קָרְבַּן מִנְחָה לַיהוָה (and when a soul brings a meal offering to the LORD — Lev 2:1) |
| fistful_scooped | case | וְקָמַץ מִשָּׁם מְלֹא קֻמְצוֹ מִסָּלְתָּהּ וּמִשַּׁמְנָהּ… (and he shall scoop from there his full fist of its flour and of its oil with all its frankincense — Lev 2:2) |
| meal_offering_leavened | case | כָּל הַמִּנְחָה אֲשֶׁר תַּקְרִיבוּ לַיהוָה לֹא תֵעָשֶׂה… (any meal offering that you bring to the LORD shall not be made leavened — Lev 2:11) |
| bird_offering_brought | case | וְאִם מִן הָעוֹף עֹלָה קָרְבָּנוֹ לַיהוָה (and if his offering to the LORD is a burnt offering of birds — Lev 1:14) |
| altar_fire_tended | case | זֹאת תּוֹרַת הָעֹלָה הִוא הָעֹלָה עַל מוֹקְדָה עַל… (this is the law of the burnt offering: it is the burnt offering on its pyre on the altar all the night until the morning — Lev 6:2) |
| holy_absorbed | case | כֹּל אֲשֶׁר יִגַּע בִּבְשָׂרָהּ יִקְדָּשׁ (whatever touches its flesh shall become holy — Lev 6:20) |
| perpetual_griddle_brought | case | זֶה קָרְבַּן אַהֲרֹן וּבָנָיו אֲשֶׁר יַקְרִיבוּ לַיהוָה… (this is the offering of Aaron and his sons which they shall offer to the LORD on the day he is anointed — Lev 6:13) |
| holy_flesh_eaten | case | וּבְשַׂר זֶבַח תּוֹדַת שְׁלָמָיו בְּיוֹם קָרְבָּנוֹ יֵאָכֵל (and the flesh of his thanksgiving peace offering shall be eaten on the day of its offering — Lev 7:15) |
| blood_eaten | case | וְכָל דָּם לֹא תֹאכְלוּ בְּכֹל מוֹשְׁבֹתֵיכֶם לָעוֹף… (and you shall eat no blood in all your dwellings, of fowl or of beast — Lev 7:26) |
| priestly_due_claimed | case | וְהַכֹּהֵן הַמַּקְרִיב אֶת עֹלַת אִישׁ עוֹר הָעֹלָה אֲשֶׁר… (and the priest that offers any man's burnt offering, the skin of the burnt offering which he has offered shall be the priest's — Lev 7:8) |
| guilt_offering_brought | case | וְזֹאת תּוֹרַת הָאָשָׁם קֹדֶשׁ קָדָשִׁים הוּא (and this is the law of the guilt offering: it is most holy — Lev 7:1) |
| sinned_unwittingly | case | נֶפֶשׁ כִּי תֶחֱטָא בִשְׁגָגָה מִכֹּל מִצְוֺת יְהוָה אֲשֶׁר… (a soul, when it sins unwittingly of all the commandments of the LORD which shall not be done, and does of one of them — Lev 4:2) |
| court_ruled_in_error | case | וְאִם כָּל עֲדַת יִשְׂרָאֵל יִשְׁגּוּ וְנֶעְלַם דָּבָר… (and if the whole congregation of Israel errs and a thing be hidden from the eyes of the assembly — Lev 4:13) |
| acted_on_ruling | case | בַּעֲשֹׂתָהּ אַחַת מִמִּצְוֺת יְהוָה אֲשֶׁר לֹא תֵעָשֶׂינָה… (in his doing one of the commandments of the LORD which shall not be done, and is guilty — Lev 4:27) |
| sin_became_known | case | אוֹ הוֹדַע אֵלָיו חַטָּאתוֹ אֲשֶׁר חָטָא בָּהּ (or his sin wherein he sinned be made known to him — Lev 4:23) |
| doubtful_sin | case | וְאִם נֶפֶשׁ כִּי תֶחֱטָא וְעָשְׂתָה אַחַת מִכָּל מִצְוֺת… (and if a soul sins and does one of all the commandments of the LORD which shall not be done, and knew it not, and is guilty — Lev 5:17) |
| sin_offering_designated | case | וְהֵבִיא קָרְבָּנוֹ שְׂעִירַת עִזִּים תְּמִימָה נְקֵבָה עַל… (and he shall bring his offering, a she‑goat without blemish, a female, for his sin which he sinned — Lev 4:28) |
| priest_ate_holy | case | קְחוּ אֶת הַמִּנְחָה הַנּוֹתֶרֶת מֵאִשֵּׁי יְהוָה… (take the meal offering that remains of the fire‑offerings of the LORD and eat it unleavened beside the altar, for it is most holy — Lev 10:12) |
| sin_offering_inquired | case | וְאֵת שְׂעִיר הַחַטָּאת דָּרֹשׁ דָּרַשׁ מֹשֶׁה וְהִנֵּה… (and the goat of the sin offering Moses diligently inquired, and behold it was burned — Lev 10:16) |
| wine_drunk_before_service | case | יַיִן וְשֵׁכָר אַל תֵּשְׁתְּ אַתָּה וּבָנֶיךָ אִתָּךְ… (wine and strong drink do not drink, you and your sons with you, when you come into the tent of meeting, that you die not — Lev 10:9) |
| witness_oath_heard | case | וְנֶפֶשׁ כִּי תֶחֱטָא וְשָׁמְעָה קוֹל אָלָה וְהוּא עֵד אוֹ… (and a soul, when it sins, and hears the voice of adjuration, and he is a witness, whether he has seen or known, if he does not tell, then he shall bear his iniquity — Lev 5:1) |
| impurity_hidden | case | אוֹ נֶפֶשׁ אֲשֶׁר תִּגַּע בְּכָל דָּבָר טָמֵא (or a soul that touches any unclean thing — Lev 5:2) |
| oath_uttered | case | אוֹ נֶפֶשׁ כִּי תִשָּׁבַע לְבַטֵּא בִשְׂפָתַיִם לְהָרַע אוֹ… (or a soul, when it swears, speaking with the lips, to do evil or to do good — Lev 5:4) |
| sacrilege_committed | case | נֶפֶשׁ כִּי תִמְעֹל מַעַל וְחָטְאָה בִּשְׁגָגָה מִקָּדְשֵׁי… (a soul, when it commits a trespass and sins unwittingly in the holy things of the LORD — Lev 5:15) |
| forbidden_kind_eaten | case | אַךְ אֶת זֶה לֹא תֹאכְלוּ מִמַּעֲלֵי הַגֵּרָה… (but these you shall not eat of those that chew the cud or of those that part the hoof — Lev 11:4) |
| carcass_touched | case | כָּל הַנֹּגֵעַ בְּנִבְלָתָם יִטְמָא עַד הָעָרֶב (whoever touches their carcass shall be unclean until evening — Lev 11:24) |
| woman_gave_birth | case | אִשָּׁה כִּי תַזְרִיעַ וְיָלְדָה זָכָר וְטָמְאָה שִׁבְעַת… (a woman, when she conceives and bears a male, she shall be impure seven days — Lev 12:2) |
| purification_offering_brought | case | וּבִמְלֹאת יְמֵי טָהֳרָהּ לְבֵן אוֹ לְבַת תָּבִיא כֶּבֶשׂ… (and when the days of her purity are fulfilled, for a son or for a daughter, she shall bring a lamb of its first year for a burnt offering and a young pigeon or a turtledove for a sin offering — Lev 12:6) |
| man_had_discharge | case | אִישׁ אִישׁ כִּי יִהְיֶה זָב מִבְּשָׂרוֹ זוֹבוֹ טָמֵא הוּא (a man, a man, when there is a discharge from his flesh, his discharge is impure — Lev 15:2) |
| discharge_ceased | case | וְכִי יִטְהַר הַזָּב מִזּוֹבוֹ וְסָפַר לוֹ שִׁבְעַת יָמִים… (and when the man with the discharge is clean of his discharge, he shall count for himself seven days for his cleansing — Lev 15:13) |
| bird_pair_brought | case | וּבַיּוֹם הַשְּׁמִינִי יִקַּח לוֹ שְׁתֵּי תֹרִים אוֹ שְׁנֵי… (and on the eighth day he shall take for himself two turtledoves or two young pigeons — Lev 15:14) |
| discharge_source_touched | case | וְאִישׁ אֲשֶׁר יִגַּע בְּמִשְׁכָּבוֹ יְכַבֵּס בְּגָדָיו… (and a man who touches his bed shall wash his garments and bathe in water and be impure until evening — Lev 15:5) |
| seed_emitted | case | וְאִישׁ כִּי תֵצֵא מִמֶּנּוּ שִׁכְבַת זָרַע וְרָחַץ… (and a man, when seed goes out from him, he shall bathe all his flesh in water and be impure until evening — Lev 15:16) |
| woman_menstruated | case | וְאִשָּׁה כִּי תִהְיֶה זָבָה דָּם יִהְיֶה זֹבָהּ… (and a woman, when she has a discharge, blood shall be her discharge in her flesh, seven days she shall be in her separation — Lev 15:19) |
| lay_with_menstruant | case | וְאִם שָׁכֹב יִשְׁכַּב אִישׁ אֹתָהּ וּתְהִי נִדָּתָהּ… (and if a man lies with her, and her separation is upon him, he shall be impure seven days, and every bed he lies on shall be impure — Lev 15:24) |
| woman_had_flux | case | וְאִשָּׁה כִּי יָזוּב זוֹב דָּמָהּ יָמִים רַבִּים בְּלֹא… (and a woman, when her blood flows a discharge many days outside the time of her separation, or when she discharges beyond her separation — Lev 15:25) |
| skin_mark_seen | case | אָדָם כִּי יִהְיֶה בְעוֹר בְּשָׂרוֹ שְׂאֵת אוֹ סַפַּחַת אוֹ… (a man, when there is in the skin of his flesh a rising or a scab or a bright spot — Lev 13:2) |
| garment_mark_seen | case | וְהַבֶּגֶד כִּי יִהְיֶה בוֹ נֶגַע צָרָעַת בְּבֶגֶד צֶמֶר… (and the garment, when there is in it a mark of leprosy, in a garment of wool or in a garment of linen — Lev 13:47) |
| house_mark_seen | case | וְנָתַתִּי נֶגַע צָרַעַת בְּבֵית אֶרֶץ אֲחֻזַּתְכֶם (and I put a mark of leprosy in a house of the land of your possession — Lev 14:34) |
| shut_house_entered | case | וְהַבָּא אֶל הַבַּיִת כָּל יְמֵי הִסְגִּיר אֹתוֹ יִטְמָא… (and he who comes into the house all the days it is shut up shall be impure until evening — Lev 14:46) |
| leper_cleansing_begun | case | זֹאת תִּהְיֶה תּוֹרַת הַמְּצֹרָע בְּיוֹם טָהֳרָתוֹ (this shall be the law of the leper on the day of his cleansing — Lev 14:2) |
| leper_shaved_seventh | case | וְהָיָה בַיּוֹם הַשְּׁבִיעִי יְגַלַּח אֶת כָּל שְׂעָרוֹ אֶת… (and it shall be on the seventh day, he shall shave all his hair, his head and his beard and his eyebrows — Lev 14:9) |
| leper_offering_brought | case | וּבַיּוֹם הַשְּׁמִינִי יִקַּח שְׁנֵי כְבָשִׂים תְּמִימִים… (and on the eighth day he shall take two lambs without blemish and one ewe of its first year without blemish — Lev 14:10) |
| sanctuary_defiled | case | וְכִפֶּר עַל הַקֹּדֶשׁ מִטֻּמְאֹת בְּנֵי יִשְׂרָאֵל… (and he shall atone for the holy place from the impurities of the children of Israel and from their transgressions, for all their sins — Lev 16:16) |
| goat_dispatched | case | וְהַשָּׂעִיר אֲשֶׁר עָלָה עָלָיו הַגּוֹרָל לַעֲזָאזֵל… (and the goat on which the lot fell for Azazel shall be stood alive before the LORD to atone upon it, to send it to Azazel to the wilderness — Lev 16:10) |
| inner_service_performed | case | בְּזֹאת יָבֹא אַהֲרֹן אֶל הַקֹּדֶשׁ בְּפַר בֶּן בָּקָר… (with this shall Aaron come into the holy place, with a bull son of the herd for a sin offering and a ram for a burnt offering — Lev 16:3) |
| shelamim_slaughtered_for_acceptance | case | וְכִי תִזְבְּחוּ זֶבַח שְׁלָמִים לַיהוָה לִרְצֹנְכֶם… (and when you slaughter a peace offering to the LORD, to your acceptance you shall slaughter it — Lev 19:5) |
| neighbor_robbed | case | לֹא תַעֲשֹׁק אֶת רֵעֲךָ וְלֹא תִגְזֹל (you shall not oppress your neighbor and you shall not rob — Lev 19:13) |
| wage_withheld | case | לֹא תָלִין פְּעֻלַּת שָׂכִיר אִתְּךָ עַד בֹּקֶר (the work of a hired one shall not stay overnight with you until morning — Lev 19:13) |
| judgment_rendered | case | לֹא תַעֲשׂוּ עָוֶל בַּמִּשְׁפָּט לֹא תִשָּׂא פְנֵי דָל… (you shall do no wrong in judgment, you shall not lift the face of the poor nor honor the face of the great — Lev 19:15) |
| neighbor_endangered | case | וְלִפְנֵי עִוֵּר לֹא תִתֵּן מִכְשֹׁל (and before the blind you shall not put a stumbling block — Lev 19:14) |
| kinds_mixed | case | בְּהֶמְתְּךָ לֹא תַרְבִּיעַ כִּלְאַיִם שָׂדְךָ לֹא תִזְרַע… (your cattle you shall not breed as mixed kinds, your field you shall not sow as mixed kinds, and a garment of mixed kinds, shaatnez, shall not come upon you — Lev 19:19) |
| maidservant_lain_with | case | וְאִישׁ כִּי יִשְׁכַּב אֶת אִשָּׁה שִׁכְבַת זֶרַע וְהִוא… (and a man, when he lies with a woman with seed, and she is a maidservant designated to a man, and she was not redeemed at all nor was freedom given to her — Lev 19:20) |
| tree_planted | case | וְכִי תָבֹאוּ אֶל הָאָרֶץ וּנְטַעְתֶּם כָּל עֵץ מַאֲכָל… (and when you come into the land and plant any food tree, you shall treat its fruit as uncircumcised, three years it shall be to you uncircumcised, it shall not be eaten — Lev 19:23) |
| body_marked | case | לֹא תַקִּפוּ פְּאַת רֹאשְׁכֶם וְלֹא תַשְׁחִית אֵת פְּאַת… (you shall not round the corner of your head, and you shall not destroy the corner of your beard — Lev 19:27) |
| daughter_profaned | case | אַל תְּחַלֵּל אֶת בִּתְּךָ לְהַזְנוֹתָהּ וְלֹא תִזְנֶה… (you shall not profane your daughter to make her a harlot, lest the land go astray and the land fill with scheme — Lev 19:29) |
| sanctuary_built_on_sabbath | case | אֶת שַׁבְּתֹתַי תִּשְׁמֹרוּ וּמִקְדָּשִׁי תִּירָאוּ (My Sabbaths you shall keep and My sanctuary you shall fear — Lev 19:30) |
| ghost_pit_consulted | case | אַל תִּפְנוּ אֶל הָאֹבֹת וְאֶל הַיִּדְּעֹנִים (do not turn to the ghost‑pits and to the familiar spirits — Lev 19:31) |
| elder_approached | case | מִפְּנֵי שֵׂיבָה תָּקוּם וְהָדַרְתָּ פְּנֵי זָקֵן וְיָרֵאתָ… (before the hoary head you shall rise, and you shall honor the face of an elder, and you shall fear your God — Lev 19:32) |
| offering_slaughtered_outside | case | אִישׁ אִישׁ מִבֵּית יִשְׂרָאֵל אֲשֶׁר יִשְׁחַט שׁוֹר אוֹ… (a man, a man of the house of Israel who slaughters an ox or a lamb or a goat in the camp, or who slaughters outside the camp — Lev 17:3) |
| platform_offering_brought | case | אֲשֶׁר הֵם זֹבְחִים עַל פְּנֵי הַשָּׂדֶה וֶהֱבִיאֻם לַיהוָה… (which they sacrifice on the face of the field, and bring them to the LORD to the door of the tent of meeting — Lev 17:5) |
| game_blood_poured | case | אֲשֶׁר יָצוּד צֵיד חַיָּה אוֹ עוֹף אֲשֶׁר יֵאָכֵל וְשָׁפַךְ… (who hunts a catch of wild animal or bird which may be eaten, he shall pour out its blood and cover it with dust — Lev 17:13) |
| carcass_eaten | case | וְכָל נֶפֶשׁ אֲשֶׁר תֹּאכַל נְבֵלָה וּטְרֵפָה בָּאֶזְרָח… (and every soul that eats a carcass or torn flesh, citizen or convert, shall wash his garments and bathe in water and be impure until evening, and be pure — Lev 17:15) |
| forbidden_union | case | אִישׁ אִישׁ אֶל כָּל שְׁאֵר בְּשָׂרוֹ לֹא תִקְרְבוּ… (a man, a man, to any near kin of his flesh you shall not approach to uncover nakedness — Lev 18:6) |
| seed_given_to_molech | case | וּמִזַּרְעֲךָ לֹא תִתֵּן לְהַעֲבִיר לַמֹּלֶךְ (and of your seed you shall not give to pass to Molech — Lev 18:21) |
| parent_cursed | case | כִּי אִישׁ אִישׁ אֲשֶׁר יְקַלֵּל אֶת אָבִיו וְאֶת אִמּוֹ… (for a man, a man who curses his father and his mother shall surely be put to death — Lev 20:9) |
| land_defiled | case | אַל תִּטַּמְּאוּ בְּכָל אֵלֶּה כִּי בְכָל אֵלֶּה נִטְמְאוּ… (do not defile yourselves in any of these, for in all these the nations were defiled — Lev 18:24) |
| priest_defiled_for_dead | case | אֱמֹר אֶל הַכֹּהֲנִים בְּנֵי אַהֲרֹן וְאָמַרְתָּ אֲלֵהֶם… (say to the priests the sons of Aaron and say to them: for a soul he shall not be defiled among his people — Lev 21:1) |
| priest_body_marked | case | לֹא יקרחה קָרְחָה בְּרֹאשָׁם וּפְאַת זְקָנָם לֹא יְגַלֵּחוּ… (they shall not make a baldness on their head, and the corner of their beard they shall not shave, and in their flesh they shall not gash a gash — Lev 21:5) |
| priest_married | case | אִשָּׁה זֹנָה וַחֲלָלָה לֹא יִקָּחוּ וְאִשָּׁה גְּרוּשָׁה… (a harlot or a profaned woman they shall not take, and a woman divorced from her husband they shall not take — Lev 21:7) |
| priest_daughter_whored | case | וּבַת אִישׁ כֹּהֵן כִּי תֵחֵל לִזְנוֹת אֶת אָבִיהָ הִיא… (and the daughter of a priest, when she profanes herself by harlotry, her father she profanes, in fire she shall be burned — Lev 21:9) |
| blemished_priest_approached | case | אִישׁ מִזַּרְעֲךָ לְדֹרֹתָם אֲשֶׁר יִהְיֶה בוֹ מוּם לֹא… (a man of your seed for their generations in whom is a blemish shall not approach to offer the bread of his God — Lev 21:17) |
| priest_impure_approached_holy | case | כָּל אִישׁ אֲשֶׁר יִקְרַב מִכָּל זַרְעֲכֶם אֶל הַקֳּדָשִׁים… (any man who approaches, of all your seed, to the holy things which the children of Israel sanctify to the LORD, with his impurity upon him, that soul shall be cut off from before Me — Lev 22:3) |
| terumah_eaten | case | וְכָל זָר לֹא יֹאכַל קֹדֶשׁ תּוֹשַׁב כֹּהֵן וְשָׂכִיר לֹא… (and no stranger shall eat a holy thing, a priest's tenant or a hired man shall not eat a holy thing — Lev 22:10) |
| offering_vowed | case | אִישׁ אִישׁ מִבֵּית יִשְׂרָאֵל וּמִן הַגֵּר בְּיִשְׂרָאֵל… (a man, a man of the house of Israel and of the stranger in Israel who brings his offering for all their vows and for all their freewill offerings — Lev 22:18) |
| mother_and_young_slaughtered | case | וְשׁוֹר אוֹ שֶׂה אֹתוֹ וְאֶת בְּנוֹ לֹא תִשְׁחֲטוּ בְּיוֹם… (and an ox or a sheep, it and its young you shall not slaughter on one day — Lev 22:28) |
| covenant_kept | case | אִם בְּחֻקֹּתַי תֵּלֵכוּ וְאֶת מִצְוֺתַי תִּשְׁמְרוּ… (if in My statutes you walk and My commandments you keep and do them — Lev 26:3) |
| warning_refused | case | וְאִם לֹא תִשְׁמְעוּ לִי וְלֹא תַעֲשׂוּ אֵת כָּל הַמִּצְוֺת… (and if you do not listen to Me and do not do all these commandments — Lev 26:14) |
| people_exiled | case | וְאֶתְכֶם אֱזָרֶה בַגּוֹיִם וַהֲרִיקֹתִי אַחֲרֵיכֶם חָרֶב… (and you I will scatter among the nations and draw out the sword after you, and your land shall be a desolation — Lev 26:33) |
| iniquity_confessed | case | וְהִתְוַדּוּ אֶת עֲוֺנָם וְאֶת עֲוֺן אֲבֹתָם (and they shall confess their iniquity and the iniquity of their fathers — Lev 26:40) |
| thing_consecrated | case | וְאִם בְּהֵמָה אֲשֶׁר יַקְרִיבוּ מִמֶּנָּה קָרְבָּן לַיהוָה… (and if a beast of which they bring an offering to the LORD, all that he gives of it to the LORD shall be holy — Lev 27:9) |
| substitute_declared | case | לֹא יַחֲלִיפֶנּוּ וְלֹא יָמִיר אֹתוֹ טוֹב בְּרָע אוֹ רַע… (he shall not exchange it nor substitute it, good for bad or bad for good, and if he does substitute beast for beast, it and its substitute shall be holy — Lev 27:10) |
| consecrated_redeemed | case | וְאִם גָּאֹל יִגְאָלֶנָּה וְיָסַף חֲמִישִׁתוֹ עַל עֶרְכֶּךָ (and if he redeems it, he shall add its fifth to the valuation — Lev 27:13) |
| thing_devoted | case | אַךְ כָּל חֵרֶם אֲשֶׁר יַחֲרִם אִישׁ לַיהוָה מִכָּל אֲשֶׁר… (only every devoted thing that a man devotes to the LORD, of all that he has, of man and beast and of the field of his holding, shall not be sold and shall not be redeemed, every devoted thing is most holy to the LORD — Lev 27:28) |
| herd_tithed | case | וְכָל מַעְשַׂר הָאָרֶץ מִזֶּרַע הָאָרֶץ מִפְּרִי הָעֵץ… (and all the tithe of the land, of the seed of the land, of the fruit of the tree, it is the LORD's, holy to the LORD — Lev 27:30) |
| field_sold | case | וְכִי תִמְכְּרוּ מִמְכָּר לַעֲמִיתֶךָ אוֹ קָנֹה מִיַּד… (and when you sell a sale to your fellow or buy from your fellow's hand, do not wrong one another — Lev 25:14) |
| house_sold | case | וְאִישׁ כִּי יִמְכֹּר בֵּית מוֹשַׁב עִיר חוֹמָה וְהָיְתָה… (and a man, when he sells a dwelling house in a walled city, its redemption shall be until the end of the year of its sale — Lev 25:29) |
| brother_grew_poor | case | וְכִי יָמוּךְ אָחִיךָ וּמָטָה יָדוֹ עִמָּךְ וְהֶחֱזַקְתָּ… (and when your brother grows poor and his hand falters with you, you shall strengthen him — Lev 25:35) |
| brother_sold_as_slave | case | וְכִי יָמוּךְ אָחִיךָ עִמָּךְ וְנִמְכַּר לָךְ לֹא תַעֲבֹד… (and when your brother grows poor with you and is sold to you, you shall not work him with a slave's work — Lev 25:39) |
| person_valued | case | אִישׁ כִּי יַפְלִא נֶדֶר בְּעֶרְכְּךָ נְפָשֹׁת לַיהוָה (a man, when he utters a vow of the valuation of souls to the LORD — Lev 27:2) |
| field_consecrated | case | וְאִם מִשְּׂדֵה אֲחֻזָּתוֹ יַקְדִּישׁ אִישׁ לַיהוָה וְהָיָה… (and if a man sanctifies to the LORD of the field of his holding, the valuation shall be by its seed, a homer of barley seed at fifty shekels of silver — Lev 27:16) |
| daughter_sold | case | וְכִי יִמְכֹּר אִישׁ אֶת בִּתּוֹ לְאָמָה (and when a man sells his daughter as a maidservant — Exod 21:7) |
| parent_struck | case | וּמַכֵּה אָבִיו וְאִמּוֹ מוֹת יוּמָת (and he who strikes his father and his mother shall surely be put to death — Exod 21:15) |
| slave_struck_by_master | case | וְכִי יַכֶּה אִישׁ אֶת עַבְדּוֹ אוֹ אֶת אֲמָתוֹ בַּשֵּׁבֶט… (and when a man strikes his slave or his maidservant with the rod and he dies under his hand, he shall surely be avenged — Exod 21:20) |
| burglar_found | case | אִם בַּמַּחְתֶּרֶת יִמָּצֵא הַגַּנָּב וְהֻכָּה וָמֵת אֵין… (if in the tunnel the thief is found and is struck and dies, he has no blood — Exod 22:1) |
| priest_succeeded | case | וּבִגְדֵי הַקֹּדֶשׁ אֲשֶׁר לְאַהֲרֹן יִהְיוּ לְבָנָיו… (and the holy garments of Aaron shall be his sons' after him — Exod 29:29) |
| strange_input_offered | case | לֹא תַעֲלוּ עָלָיו קְטֹרֶת זָרָה וְעֹלָה וּמִנְחָה וְנֵסֶךְ… (you shall not offer on it strange incense, nor a burnt offering, nor a meal offering, and a libation you shall not pour on it — Exod 30:9) |
| horns_atoned | case | וְכִפֶּר אַהֲרֹן עַל קַרְנֹתָיו אַחַת בַּשָּׁנָה מִדַּם… (and Aaron shall atone on its horns once a year from the blood of the sin offering of atonements — Exod 30:10) |
| head_counted | case | כִּי תִשָּׂא אֶת רֹאשׁ בְּנֵי יִשְׂרָאֵל לִפְקֻדֵיהֶם… (when you lift the head of the children of Israel for their count, each shall give a ransom for his soul to the LORD — Exod 30:12) |
| atonement_silver_given | case | וְלָקַחְתָּ אֶת כֶּסֶף הַכִּפֻּרִים מֵאֵת בְּנֵי יִשְׂרָאֵל… (and you shall take the silver of the atonements from the children of Israel and give it to the service of the tent of meeting — Exod 30:16) |
| anointing_oil_misused | case | עַל בְּשַׂר אָדָם לֹא יִיסָךְ וּבְמַתְכֻּנְתּוֹ לֹא… (on the flesh of a man it shall not be poured, and in its formula you shall not make like it — Exod 30:32) |
| incense_compounded | case | וְהַקְּטֹרֶת אֲשֶׁר תַּעֲשֶׂה בְּמַתְכֻּנְתָּהּ לֹא… (and the incense which you shall make, in its formula you shall not make for yourselves — Exod 30:37) |
| craftsman_called | speech | רְאֵה קָרָאתִי בְשֵׁם בְּצַלְאֵל בֶּן אוּרִי בֶן חוּר… (see, I have called by name Bezalel son of Uri son of Hur of the tribe of Judah — Exod 31:2) |
| elders_ascended | act | עֲלֵה אֶל יְהוָה אַתָּה וְאַהֲרֹן נָדָב וַאֲבִיהוּא… (come up to the LORD, you and Aaron, Nadab and Abihu, and seventy of the elders of Israel — Exod 24:1) |
| people_answered | speech | וַיַּעַן כָּל הָעָם קוֹל אֶחָד וַיֹּאמְרוּ כָּל הַדְּבָרִים… (and all the people answered with one voice and said: all the words which the LORD has spoken we will do — Exod 24:3) |
| youths_offered | act | וַיִּשְׁלַח אֶת נַעֲרֵי בְּנֵי יִשְׂרָאֵל וַיַּעֲלוּ עֹלֹת… (and he sent the youths of the children of Israel, and they offered burnt offerings and slaughtered sacrifices, peace offerings, to the LORD, bulls — Exod 24:5) |
| covenant_blood_thrown | act | וַיִּקַּח מֹשֶׁה חֲצִי הַדָּם וַיָּשֶׂם בָּאַגָּנֹת וַחֲצִי… (and Moses took half the blood and put it in basins, and half the blood he threw on the altar — Exod 24:6) |
| case_brought_to_deputies | case | וְהִנֵּה אַהֲרֹן וְחוּר עִמָּכֶם מִי בַעַל דְּבָרִים… (and behold Aaron and Hur are with you, whoever has a case shall approach them — Exod 24:14) |
| moses_ascended | act | וַיְהִי מֹשֶׁה בָּהָר אַרְבָּעִים יוֹם וְאַרְבָּעִים לָיְלָה (and Moses was on the mountain forty days and forty nights — Exod 24:18) |
| ascent_barred | case | וְאִישׁ לֹא יַעֲלֶה עִמָּךְ וְגַם אִישׁ אַל יֵרָא בְּכָל… (and no man shall go up with you, nor let any man be seen in all the mountain — Exod 34:3) |
| attributes_proclaimed_at_sinai | speech | וַיִּקְרָא יְהוָה יְהוָה אֵל רַחוּם וְחַנּוּן אֶרֶךְ… (and proclaimed: the LORD, the LORD, God merciful and gracious, long of anger and abundant in kindness and truth — Exod 34:6) |
| covenant_cut_at_sinai | speech | וַיֹּאמֶר הִנֵּה אָנֹכִי כֹּרֵת בְּרִית נֶגֶד כָּל עַמְּךָ… (and He said: behold I cut a covenant, before all your people I will do wonders — Exod 34:10) |
| sacrifice_of_inhabitant_eaten | case | וְקָרָא לְךָ וְאָכַלְתָּ מִזִּבְחוֹ (and he will call you and you will eat of his sacrifice — Exod 34:15) |
| daughters_taken | case | וְלָקַחְתָּ מִבְּנֹתָיו לְבָנֶיךָ וְזָנוּ בְנֹתָיו אַחֲרֵי… (and you take of their daughters for your sons, and their daughters whore after their gods — Exod 34:16) |
| calf_made | act | וַיַּעֲשֵׂהוּ עֵגֶל מַסֵּכָה וַיֹּאמְרוּ אֵלֶּה אֱלֹהֶיךָ… (and made it a molten calf, and they said: these are your gods, Israel, who brought you up from the land of Egypt — Exod 32:4) |
| bowed_to_another_god | case | וַיִּשְׁתַּחֲווּ לוֹ וַיִּזְבְּחוּ לוֹ (and bowed to it and sacrificed to it — Exod 32:8) |
| moses_interceded | speech | וַיְחַל מֹשֶׁה אֶת פְּנֵי יְהוָה אֱלֹהָיו (and Moses beseeched the face of the LORD his God — Exod 32:11) |
| tablets_broken | act | וַיַּשְׁלֵךְ מידו אֶת הַלֻּחֹת וַיְשַׁבֵּר אֹתָם תַּחַת… (and he threw the tablets from his hands and broke them under the mountain — Exod 32:19) |
| calf_destroyed | act | וַיִּקַּח אֶת הָעֵגֶל אֲשֶׁר עָשׂוּ וַיִּשְׂרֹף בָּאֵשׁ… (and he took the calf which they had made and burned it in fire and ground it until it was fine, and scattered it on the face of the water, and made the children of Israel drink — Exod 32:20) |
| levites_gathered | act | וַיֹּאמֶר מִי לַיהוָה אֵלָי וַיֵּאָסְפוּ אֵלָיו כָּל בְּנֵי… (and said: whoever is for the LORD, to me — and all the sons of Levi gathered to him — Exod 32:26) |
| tent_pitched_outside | act | וּמֹשֶׁה יִקַּח אֶת הָאֹהֶל וְנָטָה לוֹ מִחוּץ לַמַּחֲנֶה… (and Moses took the tent and pitched it for himself outside the camp, far from the camp — Exod 33:7) |
| king_arose | act | וַיָּקָם מֶֽלֶךְ חָדָשׁ עַל מִצְרָיִם (and there arose a new king over Egypt who did not know Joseph — Exod 1:8) |
| taskmasters_set | act | וַיָּשִׂימוּ עָלָיו שָׂרֵי מִסִּים (and they set over him taskmasters of levies to afflict him with their burdens — Exod 1:11) |
| made_to_serve | act | וַיַּעֲבִדוּ מִצְרַיִם אֶת בְּנֵי יִשְׂרָאֵל בְּפָֽרֶךְ (and Egypt made the sons of Israel serve with rigor — Exod 1:13) |
| lives_embittered | act | וַיְמָרְרוּ אֶת חַיֵּיהֶם בַּעֲבֹדָה קָשָׁה (and they embittered their lives with hard labor — Exod 1:14) |
| decree_issued | speech | אִם בֵּן הוּא וַהֲמִתֶּן אֹתוֹ (the king's word to the midwives — Exod 1:16) |
| decree_refused | act | וְלֹא עָשׂוּ כַּאֲשֶׁר דִּבֶּר אֲלֵיהֶן מֶלֶךְ מִצְרָיִם (and the midwives feared God and did not do as the king of Egypt spoke, and they kept the children alive — Exod 1:17) |
| houses_made | act | וַיַּעַשׂ לָהֶם בָּתִּֽים (and it was, because the midwives feared God, that He made them houses — Exod 1:21) |
| hidden | act | וַֽתִּצְפְּנֵהוּ שְׁלֹשָׁה יְרָחִֽים (and she hid him three months — Exod 2:2) |
| placed_in_the_ark | act | וַתָּשֶׂם בָּהּ אֶת הַיֶּלֶד וַתָּשֶׂם בַּסּוּף עַל שְׂפַת… (and she took for him an ark of bulrushes … and put the child in it, and put it in the reeds by the bank of the river — Exod 2:3) |
| drawn_from_the_water | act | וַתִּשְׁלַח אֶת אֲמָתָהּ וַתִּקָּחֶֽהָ (the daughter of Pharaoh sent her maid and took the ark — Exod 2:5) |
| named | act | וַתִּקְרָא שְׁמוֹ מֹשֶׁה (and she called his name Moses — Exod 2:10) |
| egyptian_struck | act | וַיַּךְ אֶת הַמִּצְרִי וַֽיִּטְמְנֵהוּ בַּחֽוֹל (and he struck the Egyptian and hid him in the sand — Exod 2:12) |
| fled | act | וַיִּבְרַח מֹשֶׁה מִפְּנֵי פַרְעֹה (and Pharaoh heard this thing and sought to kill Moses, and Moses fled from Pharaoh and dwelt in the land of Midian — Exod 2:15) |
| king_died | act | וַיָּמָת מֶלֶךְ מִצְרַיִם (and it was in those many days that the king of Egypt died — Exod 2:23) |
| cry_went_up | act | וַתַּעַל שַׁוְעָתָם אֶל הָאֱלֹהִים (and the sons of Israel groaned from the labor and cried out, and their cry went up to God … and God heard their groaning and remembered His covenant — Exod 2:23) |
| appeared_in_the_bush | act | וַיֵּרָא מַלְאַךְ יְהֹוָה אֵלָיו בְּלַבַּת אֵשׁ מִתּוֹךְ… (and the angel of the LORD appeared to him in a flame of fire from the midst of the bush — Exod 3:2) |
| holy_ground_declared | speech | שַׁל נְעָלֶיךָ מֵעַל רַגְלֶיךָ כִּי הַמָּקוֹם אֲשֶׁר אַתָּה… (remove your sandals from your feet, for the place on which you stand is holy ground — Exod 3:5) |
| sent_to_pharaoh | speech | וְאֶֽשְׁלָחֲךָ אֶל פַּרְעֹה וְהוֹצֵא אֶת עַמִּי בְנֵֽי… (go, and I will send you to Pharaoh, and bring out My people the sons of Israel from Egypt — Exod 3:10) |
| name_declared | speech | אֶֽהְיֶה אֲשֶׁר אֶֽהְיֶה (I will be what I will be — Exod 3:14) |
| wealth_promised | speech | לֹא תֵלְכוּ רֵיקָֽם (you shall not go empty — Exod 3:21) |
| signs_shown | act | וַיַּשְׁלִיכֵהוּ אַרְצָה וַיְהִי לְנָחָשׁ (the staff cast down — Exod 4:3) |
| mouth_appointed | speech | וַיִּֽחַר אַף יְהוָה בְּמֹשֶׁה וַיֹּאמֶר הֲלֹא אַהֲרֹן… (is there not Aaron your brother the Levite — Exod 4:14) |
| returned_to_egypt | act | וַיִּקַּח מֹשֶׁה אֶת מַטֵּה הָאֱלֹהִים בְּיָדֽוֹ (and Moses took his wife and his sons … and returned to the land of Egypt, and Moses took the staff of God in his hand — Exod 4:20) |
| firstborn_death_decreed | speech | בְּנִי בְכֹרִי יִשְׂרָאֵֽל (My son, My firstborn, Israel — Exod 4:22) |
| believed | act | וַֽיַּאֲמֵן הָעָם (and the people believed — Exod 4:31) |
| release_refused | speech | שַׁלַּח אֶת עַמִּי וְיָחֹגּוּ לִי בַּמִּדְבָּֽר (let My people go — Exod 5:1) |
| straw_withheld | speech | לֹא תֹאסִפוּן לָתֵת תֶּבֶן לָעָם (you shall no longer give the people straw — Exod 5:7) |
| officers_beaten | act | וַיֻּכּוּ שֹֽׁטְרֵי בְּנֵי יִשְׂרָאֵל (and the officers of the sons of Israel were beaten, whom Pharaoh's taskmasters had set over them — Exod 5:14) |
| now_you_will_see | speech | עַתָּה תִרְאֶה אֲשֶׁר אֶֽעֱשֶׂה לְפַרְעֹה (now you will see what I do to Pharaoh — Exod 6:1) |
| redemption_promised | speech | וְהוֹצֵאתִי אֶתְכֶם מִתַּחַת סִבְלֹת מִצְרַיִם… (the five expressions of 6:6-8: I will bring out, deliver, redeem, take, bring in — Exod 6:6) |
| not_heard | act | וְלֹא שָֽׁמְעוּ אֶל מֹשֶׁה מִקֹּצֶר רוּחַ וּמֵעֲבֹדָה… (and they did not hear Moses from shortness of spirit and from hard labor — Exod 6:9) |
| staff_swallowed | act | וַיִּבְלַע מַטֵּֽה אַהֲרֹן אֶת מַטֹּתָֽם (and Aaron's staff swallowed their staffs — Exod 7:12) |
| plague_struck | act | וַיַּךְ אֶת הַמַּיִם אֲשֶׁר בַּיְאֹר (the ten plagues on Egypt: the water to blood — Exod 7:20) |
| heart_hardened | act | וַיֶּחֱזַק לֵב פַּרְעֹה (the fifteen seats of the ink census — Exod 7:13) |
| plague_removed | act | וַיָּמֻתוּ הַֽצְפַרְדְּעִים מִן הַבָּתִּים (the frogs died — Exod 8:9) |
| driven_from_court | act | וַיְגָרֶשׁ אֹתָם מֵאֵת פְּנֵי פַרְעֹֽה (and he drove them out from before Pharaoh — Exod 10:11) |
| face_barred | speech | אֶל תֹּסֶף רְאוֹת פָּנַי כִּי בְּיוֹם רְאֹתְךָ פָנַי… (go from me, guard yourself, do not again see my face, for on the day you see my face you shall die — Exod 10:28) |
| sent_out | act | קוּמוּ צְּאוּ מִתּוֹךְ עַמִּי (rise, go out from among my people — Exod 12:31) |
| vessels_asked | act | וַֽיִּשְׁאֲלוּ מִמִּצְרַיִם כְּלֵי כֶסֶף וּכְלֵי זָהָב… (and they asked of Egypt vessels of silver and vessels of gold and garments — Exod 12:35) |
| journeyed | act | וַיִּסְעוּ בְנֵֽי יִשְׂרָאֵל מֵרַעְמְסֵס סֻכֹּתָה (and the sons of Israel journeyed from Rameses to Succoth' and the stations after it — Exod 12:37) |
| brought_out | act | הוֹצִיא יְהוָה אֶת בְּנֵי יִשְׂרָאֵל מֵאֶרֶץ מִצְרַיִם עַל… (and it was on this very day that the LORD brought out the sons of Israel from the land of Egypt by their hosts — Exod 12:51) |
| bones_taken | act | וַיִּקַּח מֹשֶׁה אֶת עַצְמוֹת יוֹסֵף עִמּוֹ (and Moses took the bones of Joseph with him, for he had surely sworn the sons of Israel — Exod 13:19) |
| pillar_set | act | וַֽיהוָה הֹלֵךְ לִפְנֵיהֶם יוֹמָם בְּעַמּוּד עָנָן (and the LORD went before them by day in a pillar of cloud … and by night in a pillar of fire — Exod 13:21) |
| pursued | act | וַיִּרְדֹּף אַחֲרֵי בְּנֵי יִשְׂרָאֵל (and he pursued after the sons of Israel — Exod 14:8) |
| sea_split | act | וַיּוֹלֶךְ יְהוָה אֶת הַיָּם בְּרוּחַ קָדִים עַזָּה כָּל… (and the LORD led the sea with a strong east wind all the night, and made the sea dry land, and the waters were split — Exod 14:21) |
| sea_returned | act | וַיָּשָׁב הַיָּם לִפְנוֹת בֹּקֶר לְאֵיתָנוֹ (and the sea returned at the turn of morning to its strength — Exod 14:27) |
| saved_at_the_sea | act | וַיּוֹשַׁע יְהוָה בַּיּוֹם הַהוּא אֶת יִשְׂרָאֵל מִיַּד… (and the LORD saved Israel that day from the hand of Egypt — Exod 14:30) |
| sang | act | אָז יָשִֽׁיר מֹשֶׁה וּבְנֵי יִשְׂרָאֵל אֶת הַשִּׁירָה… (then sang Moses and the sons of Israel this song to the LORD — Exod 15:1) |
| waters_sweetened | act | וַיּוֹרֵהוּ יְהוָה עֵץ וַיַּשְׁלֵךְ אֶל הַמַּיִם… (and the LORD showed him a tree, and he cast it into the waters, and the waters were sweetened — Exod 15:25) |
| statute_set | statute | שָׁם שָׂם לוֹ חֹק וּמִשְׁפָּט וְשָׁם נִסָּֽהוּ (the narrator's clause 'there He set for him a statute and an ordinance, and there He tested him — Exod 15:25) |
| healer_promised | speech | כָּֽל הַמַּֽחֲלָה אֲשֶׁר שַׂמְתִּי בְמִצְרַיִם לֹא אָשִׂים… (if you will diligently listen … for I am the LORD your healer — Exod 15:26) |
| murmured | act | הַֽמִבְּלִי אֵין קְבָרִים בְּמִצְרַיִם (the trials the ink narrates: 'were there no graves in Egypt — Exod 14:11) |
| manna_fell | act | וּבַבֹּקֶר הָֽיְתָה שִׁכְבַת הַטַּל סָבִיב לַֽמַּחֲנֶֽה (and in the morning there was a layer of dew round the camp — Exod 16:13) |
| double_gathered | act | וַיְהִי בַּיּוֹם הַשִּׁשִּׁי לָֽקְטוּ לֶחֶם מִשְׁנֶה (and it was on the sixth day that they gathered double bread, two omers for one — Exod 16:22) |
| rested_on_the_seventh | act | וַיִּשְׁבְּתוּ הָעָם בַּיּוֹם הַשְּׁבִעִֽי (and the people rested on the seventh day — Exod 16:30) |
| omer_kept | act | קַח צִנְצֶנֶת אַחַת וְתֶן שָׁמָּה מְלֹֽא הָעֹמֶר מָן (take one jar and put there the fill of the omer of manna — Exod 16:33) |
| rock_struck | act | וְהִכִּיתָ בַצּוּר וְיָצְאוּ מִמֶּנּוּ מַיִם וְשָׁתָה הָעָם… (and you shall strike the rock and water shall come out of it, and the people shall drink, and Moses did so — Exod 17:6) |
| amalek_came | act | וַיָּבֹא עֲמָלֵק וַיִּלָּחֶם עִם יִשְׂרָאֵל בִּרְפִידִֽם (and Amalek came and fought with Israel in Rephidim — Exod 17:8) |
| hands_raised | act | כַּאֲשֶׁר יָרִים מֹשֶׁה יָדוֹ וְגָבַר יִשְׂרָאֵל (when Moses raised his hand Israel prevailed — Exod 17:11) |
| amalek_weakened | act | וַיַּחֲלֹשׁ יְהוֹשֻׁעַ אֶת עֲמָלֵק וְאֶת עַמּוֹ לְפִי חָֽרֶב (and Joshua weakened Amalek and his people by the mouth of the sword — Exod 17:13) |
| blotting_sworn | speech | כִּֽי מָחֹה אֶמְחֶה אֶת זֵכֶר עֲמָלֵק מִתַּחַת הַשָּׁמָֽיִם (write this a memorial in the book … for I will surely blot out the memory of Amalek — Exod 17:14) |
| jethro_came | act | וַיָּבֹא יִתְרוֹ חֹתֵן מֹשֶׁה וּבָנָיו וְאִשְׁתּוֹ אֶל… (and Jethro, Moses' father‑in‑law, came with his sons and his wife to Moses, to the wilderness where he was encamped — Exod 18:5) |
| jethro_sacrificed | act | וַיִּקַּח יִתְרוֹ חֹתֵן מֹשֶׁה עֹלָה וּזְבָחִים לֵֽאלֹהִים (and Jethro, Moses' father‑in‑law, took a burnt offering and sacrifices for God — Exod 18:12) |
| judges_appointed | act | וַיִּבְחַר מֹשֶׁה אַנְשֵׁי חַיִל מִכָּל יִשְׂרָאֵל… (and Moses chose men of valor from all Israel and set them heads over the people, rulers of thousands … — Exod 18:25) |
| moses_went_up | act | וּמֹשֶׁה עָלָה אֶל הָאֱלֹהִים (and Moses went up to God — Exod 19:3) |
| covenant_offered | speech | וּשְׁמַרְתֶּם אֶת בְּרִיתִי וִהְיִיתֶם לִי סְגֻלָּה מִכָּל… (if you will surely hear My voice and keep My covenant, you shall be to Me a treasure — Exod 19:5) |
| people_sanctified | act | וְקִדַּשְׁתָּם הַיּוֹם וּמָחָר (sanctify them today and tomorrow — Exod 19:10) |
| bounds_set | act | וְהִגְבַּלְתָּ אֶת הָעָם סָבִיב (and you shall set bounds for the people round about — Exod 19:12) |
| thunder_and_horn | act | וַיְהִי קֹלֹת וּבְרָקִים וְעָנָן כָּבֵד עַל הָהָר וְקֹל… (and it was on the third day, when it was morning, that there were thunders and lightnings and a heavy cloud on the mountain, and the sound of a horn very strong — Exod 19:16) |
| lord_descended | act | מִפְּנֵי אֲשֶׁר יָרַד עָלָיו יְהוָה בָּאֵשׁ (because the LORD descended on it in fire — Exod 19:18) |
| formed_from_dust | act | וַיִּיצֶר יְהוָה אֱלֹהִים אֶת הָֽאָדָם עָפָר מִן הָאֲדָמָה (and the LORD God formed the man of dust from the ground and breathed into his nostrils the breath of life, and the man became a living soul — Gen 2:7) |
| placed_in_the_garden | act | וַיָּשֶׂם שָׁם אֶת הָֽאָדָם אֲשֶׁר יָצָֽר (and He put there the man whom He had formed — Gen 2:8) |
| woman_built | act | וַיִּקַּח אַחַת מִצַּלְעֹתָיו וַיִּסְגֹּר בָּשָׂר… (and He took one of his sides and closed up the flesh in its place — Gen 2:21) |
| deep_sleep_fell | act | וַיַּפֵּל יְהוָה אֱלֹהִים תַּרְדֵּמָה עַל הָאָדָם וַיִּישָׁן (and the LORD God caused a deep sleep to fall on the man, and he slept — Gen 2:21) |
| serpent_spoke | speech | וַיֹּאמֶר אֶל הָאִשָּׁה אַף כִּֽי אָמַר אֱלֹהִים (and he said to the woman: has God indeed said, you shall not eat of every tree of the garden? — Gen 3:1) |
| ate_of_the_tree | act | וַתִּקַּח מִפִּרְיוֹ וַתֹּאכַל וַתִּתֵּן גַּם לְאִישָׁהּ… (and she took of its fruit and ate, and gave also to her husband with her, and he ate — Gen 3:6) |
| eyes_opened | act | וַתִּפָּקַחְנָה עֵינֵי שְׁנֵיהֶם וַיֵּדְעוּ כִּי עֵֽירֻמִּם… (and the eyes of both of them were opened, and they knew that they were naked, and they sewed fig leaves and made themselves girdles — Gen 3:7) |
| hid_from_the_voice | act | וַיִּתְחַבֵּא הָֽאָדָם וְאִשְׁתּוֹ מִפְּנֵי יְהוָה אֱלֹהִים (and they heard the voice of the LORD God walking in the garden in the breeze of the day, and the man and his wife hid from before the LORD God among the trees of the garden — Gen 3:8) |
| interrogated | speech | וַיִּקְרָא יְהוָה אֱלֹהִים אֶל הָֽאָדָם וַיֹּאמֶר לוֹ… (where are you? — Gen 3:9) |
| clothed_in_skins | act | וַיַּעַשׂ יְהוָה אֱלֹהִים לְאָדָם וּלְאִשְׁתּוֹ כָּתְנוֹת… (and the LORD God made for the man and for his wife garments of skin, and clothed them — Gen 3:21) |
| expelled | act | וַֽיְשַׁלְּחֵהוּ יְהוָה אֱלֹהִים מִגַּן עֵדֶן (and the LORD God sent him out of the garden of Eden to work the ground from which he was taken — Gen 3:23) |
| bore | act | וַתַּהַר וַתֵּלֶד אֶת קַיִן (the mother's verb at the stretch's births: Cain — Gen 4:1) |
| begot | act | וַיּוֹלֶד בִּדְמוּתוֹ כְּצַלְמוֹ וַיִּקְרָא אֶת שְׁמוֹ שֵֽׁת (the father's verb of the ledgers: Adam begot Seth — Gen 5:3) |
| first_offerings_brought | act | וַיָּבֵא קַיִן מִפְּרִי הָֽאֲדָמָה מִנְחָה לַֽיהוָֽה (and Cain brought of the fruit of the ground an offering to the LORD — Gen 4:3) |
| anger_burned | act | וַיִּחַר לְקַיִן מְאֹד וַֽיִּפְּלוּ פָּנָֽיו (and Cain was very angry, and his face fell — Gen 4:5) |
| counsel_given | speech | וַיֹּאמֶר יְהוָה אֶל קָיִן לָמָּה חָרָה לָךְ (the corpus's first IF: 'why are you angry? if you do well, is there not lifting up? and if you do not do well, sin couches at the door, and to you is its desire, but you shall rule over it — Gen 4:6) |
| killed | act | וַיָּקָם קַיִן אֶל הֶבֶל אָחִיו וַיַּהַרְגֵֽהוּ (and it was, when they were in the field, that Cain rose up against Abel his brother and killed him — Gen 4:8) |
| mark_promised | speech | לָכֵן כָּל הֹרֵג קַיִן שִׁבְעָתַיִם יֻקָּם וַיָּשֶׂם יְהוָה… (therefore whoever slays Cain, sevenfold shall he be avenged, and the LORD set a mark for Cain, that whoever found him should not smite him — Gen 4:15) |
| went_out_from_the_presence | act | וַיֵּצֵא קַיִן מִלִּפְנֵי יְהוָה וַיֵּשֶׁב בְּאֶֽרֶץ נוֹד… (and Cain went out from before the LORD and dwelt in the land of Nod, east of Eden — Gen 4:16) |
| city_built | act | וַֽיְהִי בֹּנֶה עִיר וַיִּקְרָא שֵׁם הָעִיר כְּשֵׁם בְּנוֹ… (and he was building a city, and called the city's name after his son's name, Enoch — Gen 4:17) |
| lamech_sang | speech | וַיֹּאמֶר לֶמֶךְ לְנָשָׁיו עָדָה וְצִלָּה שְׁמַעַן קוֹלִי (and Lamech said to his wives: Adah and Zillah, hear my voice … for I have killed a man for my wound, and a young man for my bruise, if Cain shall be avenged sevenfold, then Lamech seventy and sevenfold — Gen 4:23) |
| profanation_begun | act | אָז הוּחַל לִקְרֹא בְּשֵׁם יְהוָֽה (then it was begun to call on the name of the LORD — Gen 4:26) |
| enoch_taken | act | וַיִּתְהַלֵּךְ חֲנוֹךְ אֶת הָֽאֱלֹהִים וְאֵינֶנּוּ כִּֽי… (and Enoch walked with God, and he was not, for God took him — Gen 5:24) |
| multiplied | act | וַֽיְהִי כִּֽי הֵחֵל הָֽאָדָם לָרֹב עַל פְּנֵי הָֽאֲדָמָה (and it was, when man began to multiply on the face of the ground, and daughters were born to them — Gen 6:1) |
| decree_of_the_reprieve | speech | וַיֹּאמֶר יְהוָה לֹֽא יָדוֹן רוּחִי בָֽאָדָם לְעֹלָם (and the LORD said: My spirit shall not abide in man forever, for he too is flesh, and his days shall be a hundred and twenty years — Gen 6:3) |
| wickedness_seen | act | וַיַּרְא יְהוָה כִּי רַבָּה רָעַת הָאָדָם בָּאָרֶץ (and the LORD saw that the wickedness of man was great on the earth — Gen 6:5) |
| regretted | act | וַיִּנָּחֶם יְהוָה כִּֽי עָשָׂה אֶת הָֽאָדָם בָּאָרֶץ… (and the LORD regretted that He had made man on the earth, and He was grieved to His heart — Gen 6:6) |
| wipe_resolved | speech | וַיֹּאמֶר יְהוָה אֶמְחֶה אֶת הָאָדָם אֲשֶׁר בָּרָאתִי מֵעַל… (and the LORD said: I will wipe out man whom I have created from the face of the ground, from man to beast to creeping thing to the fowl of the heavens, for I regret that I made them — Gen 6:7) |
| favor_found | act | וְנֹחַ מָצָא חֵן בְּעֵינֵי יְהוָֽה (but Noah found favor in the eyes of the LORD — Gen 6:8) |
| end_decreed | speech | וַיֹּאמֶר אֱלֹהִים לְנֹחַ קֵץ כָּל בָּשָׂר בָּא לְפָנַי (and God said to Noah: the end of all flesh has come before Me, for the earth is filled with violence through them, and behold, I will destroy them with the earth — Gen 6:13) |
| ark_commanded | speech | עֲשֵׂה לְךָ תֵּבַת עֲצֵי גֹפֶר (make yourself an ark of gopher wood — Gen 6:14) |
| ark_made | act | וַיַּעַשׂ נֹחַ כְּכֹל אֲשֶׁר צִוָּה אֹתוֹ אֱלֹהִים כֵּן… (and Noah did according to all that God commanded him, so he did — Gen 6:22) |
| boarding_commanded | speech | וַיֹּאמֶר יְהוָה לְנֹחַ בֹּֽא אַתָּה וְכָל בֵּיתְךָ אֶל… (and the LORD said to Noah: come, you and all your house, into the ark — Gen 7:1) |
| entered_the_ark | act | וַיָּבֹא נֹחַ וּבָנָיו וְאִשְׁתּוֹ וּנְשֵֽׁי בָנָיו אִתּוֹ… (and Noah came, and his sons and his wife and his sons' wives with him, into the ark, because of the waters of the flood — Gen 7:7) |
| flood_came | act | בַּיּוֹם הַזֶּה נִבְקְעוּ כָּֽל מַעְיְנֹת תְּהוֹם רַבָּה… (on this day all the fountains of the great deep were split, and the windows of the heavens were opened — Gen 7:11) |
| all_flesh_expired | act | וַיִּגְוַע כָּל בָּשָׂר הָרֹמֵשׂ עַל הָאָרֶץ (and all flesh expired that moved on the earth — Gen 7:21) |
| waters_prevailed | act | וַיִּגְבְּרוּ הַמַּיִם עַל הָאָרֶץ חֲמִשִּׁים וּמְאַת יֽוֹם (and the waters prevailed on the earth a hundred and fifty days — Gen 7:24) |
| remembered | act | וַיִּזְכֹּר אֱלֹהִים אֶת נֹחַ וְאֵת כָּל הַֽחַיָּה וְאֶת… (and God remembered Noah and every living thing and all the cattle that were with him in the ark — Gen 8:1) |
| waters_receded | act | וַיַּעֲבֵר אֱלֹהִים רוּחַ עַל הָאָרֶץ וַיָּשֹׁכּוּ הַמָּֽיִם (and God passed a wind over the earth, and the waters subsided — Gen 8:1) |
| ark_rested | act | וַתָּנַח הַתֵּבָה בַּחֹדֶשׁ הַשְּׁבִיעִי בְּשִׁבְעָה עָשָׂר… (and the ark rested in the seventh month, on the seventeenth day of the month, on the mountains of Ararat — Gen 8:4) |
| bird_sent | act | וַיְשַׁלַּח אֶת הָֽעֹרֵב (the raven — Gen 8:7) |
| cover_removed | act | וַיָּסַר נֹחַ אֶת מִכְסֵה הַתֵּבָה וַיַּרְא וְהִנֵּה… (and Noah removed the covering of the ark and looked, and behold, the face of the ground was dry — Gen 8:13) |
| exit_commanded | speech | וַיְדַבֵּר אֱלֹהִים אֶל נֹחַ לֵאמֹֽר (and God spoke to Noah saying: go out from the ark, you and your wife and your sons and your sons' wives with you — Gen 8:15) |
| exited_the_ark | act | וַיֵּצֵא נֹחַ וּבָנָיו וְאִשְׁתּוֹ וּנְשֵֽׁי בָנָיו אִתּֽוֹ (and Noah went out, and his sons and his wife and his sons' wives with him — Gen 8:18) |
| olah_offered | act | וַיִּקַּח מִכֹּל הַבְּהֵמָה הַטְּהוֹרָה וּמִכֹּל הָעוֹף… (and he took of every clean beast and of every clean fowl and offered burnt offerings on the altar — Gen 8:20) |
| savor_smelled | act | וַיָּרַח יְהוָה אֶת רֵיחַ הַנִּיחֹחַ (and the LORD smelled the pleasing savor — Gen 8:21) |
| never_again_resolved | speech | וַיֹּאמֶר יְהוָה אֶל לִבּוֹ לֹֽא אֹסִף לְקַלֵּל עוֹד אֶת… (and the LORD said to His heart: I will not again curse the ground for man's sake … nor will I again smite every living thing — Gen 8:21) |
| vineyard_planted | act | וַיָּחֶל נֹחַ אִישׁ הָֽאֲדָמָה וַיִּטַּע כָּֽרֶם (and Noah the man of the ground began, and planted a vineyard — Gen 9:20) |
| drunk_and_uncovered | act | וַיֵּשְׁתְּ מִן הַיַּיִן וַיִּשְׁכָּר וַיִּתְגַּל בְּתוֹךְ… (and he drank of the wine and became drunk, and he was uncovered within his tent — Gen 9:21) |
| nakedness_seen_and_told | act | וַיַּרְא חָם אֲבִי כְנַעַן אֵת עֶרְוַת אָבִיו וַיַּגֵּד… (and Ham the father of Canaan saw the nakedness of his father, and told his two brothers outside — Gen 9:22) |
| covered_backward | act | וַיִּקַּח שֵׁם וָיֶפֶת אֶת הַשִּׂמְלָה וַיָּשִׂימוּ עַל… (and Shem and Japheth took the garment and laid it on both their shoulders, and went backward and covered the nakedness of their father — Gen 9:23) |
| awoke_and_knew | act | וַיִּיקֶץ נֹחַ מִיֵּינוֹ וַיֵּדַע אֵת אֲשֶׁר עָשָׂה לוֹ… (and Noah awoke from his wine, and knew what his youngest son had done to him — Gen 9:24) |
| cursed_canaan | speech | וַיֹּאמֶר אָרוּר כְּנָעַן עֶבֶד עֲבָדִים יִֽהְיֶה לְאֶחָֽיו (and he said: cursed be Canaan, a slave of slaves shall he be to his brothers — Gen 9:25) |
| blessed_shem_and_japheth | speech | וַיֹּאמֶר בָּרוּךְ יְהֹוָה אֱלֹהֵי שֵׁם וִיהִי כְנַעַן… (blessed be the LORD, the God of Shem, and let Canaan be a slave to them — Gen 9:26) |
| kingdom_begun | act | וַתְּהִי רֵאשִׁית מַמְלַכְתּוֹ בָּבֶל וְאֶרֶךְ וְאַכַּד… (and the beginning of his kingdom was Babel and Erech and Accad and Calneh, in the land of Shinar — Gen 10:10) |
| cities_built | act | וַיִּבֶן אֶת נִינְוֵה וְאֶת רְחֹבֹת עִיר וְאֶת כָּֽלַח (from that land Asshur went out and built Nineveh and Rehoboth‑ir and Calah — Gen 10:11) |
| tower_proposed | speech | וַיֹּאמְרוּ אִישׁ אֶל רֵעֵהוּ הָבָה נִלְבְּנָה לְבֵנִים… (and they said one to another: come, let us make bricks and burn them thoroughly — Gen 11:3) |
| confounded_and_scattered | act | הָבָה נֵֽרְדָה וְנָבְלָה שָׁם שְׂפָתָם (come, let us go down and there confound their language — Gen 11:7) |
| barren | act | וַתְּהִי שָׂרַי עֲקָרָה אֵין לָהּ וָלָֽד (and Sarai was barren, she had no child — Gen 11:30) |
| call_given | speech | וַיֹּאמֶר יְהוָה אֶל אַבְרָם לֶךְ לְךָ מֵאַרְצְךָ… (and the LORD said to Abram: go you from your land and from your birthplace and from your father's house to the land that I will show you — Gen 12:1) |
| went | act | וַיֵּלֶךְ אַבְרָם כַּאֲשֶׁר דִּבֶּר אֵלָיו יְהוָה וַיֵּלֶךְ… (and Abram went as the LORD had spoken to him, and Lot went with him — Gen 12:4) |
| appeared | act | וַיֵּרָא יְהוָה אֶל אַבְרָם (and the LORD appeared to Abram — Gen 12:7) |
| land_promised | speech | וַיֹּאמֶר לְזַרְעֲךָ אֶתֵּן אֶת הָאָרֶץ הַזֹּאת (to your seed I will give this land — Gen 12:7) |
| called_on_the_name | act | וַיִּקְרָא בְּשֵׁם יְהוָֽה (and he built there an altar to the LORD and called on the name of the LORD — Gen 12:8) |
| famine_came | act | וַיְהִי רָעָב בָּאָרֶץ וַיֵּרֶד אַבְרָם מִצְרַיְמָה לָגוּר… (and there was a famine in the land, and Abram went down to Egypt to sojourn there, for the famine was heavy in the land — Gen 12:10) |
| sister_asked | speech | וַיֹּאמֶר אֶל שָׂרַי אִשְׁתּוֹ הִנֵּה נָא יָדַעְתִּי כִּי… (behold now, I know that you are a woman of beautiful appearance — Gen 12:11) |
| woman_taken | act | וַיִּרְאוּ אֹתָהּ שָׂרֵי פַרְעֹה וַיְהַֽלְלוּ אֹתָהּ אֶל… (and the princes of Pharaoh saw her and praised her to Pharaoh, and the woman was taken to Pharaoh's house — Gen 12:15) |
| dealt_well | act | וּלְאַבְרָם הֵיטִיב בַּעֲבוּרָהּ וַֽיְהִי לוֹ צֹאן וּבָקָר… (and he dealt well with Abram for her sake, and he had sheep and oxen and he‑asses and men‑servants and maid‑servants and she‑asses and camels — Gen 12:16) |
| plagued | act | וַיְנַגַּע יְהוָה אֶת פַּרְעֹה נְגָעִים גְּדֹלִים וְאֶת… (and the LORD plagued Pharaoh with great plagues, and his house, because of Sarai, Abram's wife — Gen 12:17) |
| pharaoh_protested | speech | וַיִּקְרָא פַרְעֹה לְאַבְרָם וַיֹּאמֶר מַה זֹּאת עָשִׂיתָ… (and Pharaoh called Abram and said: what is this you have done to me? why did you not tell me that she is your wife? — Gen 12:18) |
| sent_away | act | וַיְצַו עָלָיו פַּרְעֹה אֲנָשִׁים וַֽיְשַׁלְּחוּ אֹתוֹ… (and Pharaoh commanded men concerning him, and they sent him away, and his wife and all that he had — Gen 12:20) |
| strife_arose | act | וַֽיְהִי רִיב בֵּין רֹעֵי מִקְנֵֽה אַבְרָם וּבֵין רֹעֵי… (and there was strife between the herdsmen of Abram's cattle and the herdsmen of Lot's cattle — Gen 13:7) |
| separation_proposed | speech | וַיֹּאמֶר אַבְרָם אֶל לוֹט אַל נָא תְהִי מְרִיבָה בֵּינִי… (and Abram said to Lot: let there be no strife, I pray you, between me and you … for we are brothers — Gen 13:8) |
| lot_chose | act | וַיִּשָּׂא לוֹט אֶת עֵינָיו וַיַּרְא אֶת כָּל כִּכַּר… (and Lot lifted up his eyes and saw all the plain of the Jordan, that it was well watered everywhere — Gen 13:10) |
| separated | act | וַיִּפָּרְדוּ אִישׁ מֵעַל אָחִֽיו (and they separated each from his brother, Abram dwelt in the land of Canaan, and Lot dwelt in the cities of the plain and pitched his tent as far as Sodom — Gen 13:11) |
| sodom_wicked | act | וְאַנְשֵׁי סְדֹם רָעִים וְחַטָּאִים לַיהוָה מְאֹֽד (the narrator's verdict clause, the Mishnah's own proof‑text — Gen 13:13) |
| war_waged | act | עָשׂוּ מִלְחָמָה אֶת בֶּרַע מֶלֶךְ סְדֹם (they made war with Bera king of Sodom — Gen 14:2) |
| lot_taken | act | וַיִּקְחוּ אֶת לוֹט וְאֶת רְכֻשׁוֹ בֶּן אֲחִי אַבְרָם… (and they took Lot, Abram's brother's son, and his goods, and went, and he was dwelling in Sodom — Gen 14:12) |
| escapee_told | act | וַיָּבֹא הַפָּלִיט וַיַּגֵּד לְאַבְרָם הָעִבְרִי (and the escapee came and told Abram the Hebrew, and he was dwelling by the terebinths of Mamre the Amorite — Gen 14:13) |
| mustered_and_pursued | act | וַיִּשְׁמַע אַבְרָם כִּי נִשְׁבָּה אָחִיו וַיָּרֶק אֶת… (and Abram heard that his brother was taken captive, and he led out his trained men, born in his house, three hundred and eighteen, and pursued as far as Dan — Gen 14:14) |
| brought_back | act | וַיָּשֶׁב אֵת כָּל הָרְכֻשׁ וְגַם אֶת לוֹט אָחִיו… (and he brought back all the goods, and also Lot his brother and his goods he brought back, and also the women and the people — Gen 14:16) |
| bread_and_wine_brought | act | וּמַלְכִּי צֶדֶק מֶלֶךְ שָׁלֵם הוֹצִיא לֶחֶם וָיָיִן וְהוּא… (and Melchizedek king of Salem brought out bread and wine, and he was priest of God Most High — Gen 14:18) |
| tithe_given | act | וַיִּתֶּן לוֹ מַעֲשֵׂר מִכֹּֽל (and he gave him a tenth of all — Gen 14:20) |
| kings_demand_refused | speech | וַיֹּאמֶר מֶֽלֶךְ סְדֹם אֶל אַבְרָם תֶּן לִי הַנֶּפֶשׁ… (and the king of Sodom said to Abram: give me the persons, and take the goods for yourself — Gen 14:21) |
| word_came | speech | הָיָה דְבַר יְהוָה אֶל אַבְרָם בַּֽמַּחֲזֶה לֵאמֹר אַל… (after these things the word of the LORD came to Abram in a vision saying: fear not, Abram, I am a shield to you, your reward is very great — Gen 15:1) |
| heir_questioned | speech | וַיֹּאמֶר אַבְרָם אֲדֹנָי יֱהוִה מַה תִּתֶּן לִי וְאָנֹכִי… (and Abram said: Lord GOD, what will You give me, seeing I go childless, and the steward of my house is Eliezer of Damascus? — Gen 15:2) |
| heir_declared | speech | לֹא יִֽירָשְׁךָ זֶה כִּי אִם אֲשֶׁר יֵצֵא מִמֵּעֶיךָ הוּא… (and behold, the word of the LORD came to him saying: this one shall not be your heir, but he who shall come out of your own loins shall be your heir — Gen 15:4) |
| stars_shown | act | וַיּוֹצֵא אֹתוֹ הַחוּצָה וַיֹּאמֶר הַבֶּט נָא הַשָּׁמַיְמָה… (and He brought him outside and said: look now toward the heavens and count the stars, if you can count them, and He said to him: so shall your seed be — Gen 15:5) |
| sign_asked | speech | וַיֹּאמַר אֲדֹנָי יֱהוִה בַּמָּה אֵדַע כִּי אִֽירָשֶֽׁנָּה (and he said: Lord GOD, whereby shall I know that I shall inherit it? — Gen 15:8) |
| pieces_commanded | speech | וַיֹּאמֶר אֵלָיו קְחָה לִי עֶגְלָה מְשֻׁלֶּשֶׁת וְעֵז… (and He said to him: take Me a three‑year‑old heifer, a three‑year‑old she‑goat, a three‑year‑old ram, a turtledove and a young pigeon — Gen 15:9) |
| pieces_cut | act | וַיִּֽקַּֽח לוֹ אֶת כָּל אֵלֶּה וַיְבַתֵּר אֹתָם בַּתָּוֶךְ… (and he took him all these and cut them in the middle, and laid each piece against its fellow, but the bird he did not cut — Gen 15:10) |
| decree_of_the_sojourn | speech | וַיֹּאמֶר לְאַבְרָם יָדֹעַ תֵּדַע כִּי גֵר יִהְיֶה זַרְעֲךָ… (know surely that your seed shall be a stranger in a land not theirs, and shall serve them, and they shall afflict them four hundred years — Gen 15:13) |
| passed_between_the_pieces | act | וְהִנֵּה תַנּוּר עָשָׁן וְלַפִּיד אֵשׁ אֲשֶׁר עָבַר בֵּין… (and it was, when the sun went down and it was dark, that behold, a smoking furnace and a torch of fire that passed between these pieces — Gen 15:17) |
| covenant_cut_with_abram | act | בַּיּוֹם הַהוּא כָּרַת יְהוָה אֶת אַבְרָם בְּרִית לֵאמֹר… (on that day the LORD cut a covenant with Abram saying: to your seed I have given this land, from the river of Egypt to the great river, the river Euphrates — Gen 15:18) |
| hagar_offered | speech | וַתֹּאמֶר שָׂרַי אֶל אַבְרָם הִנֵּה נָא עֲצָרַנִי יְהוָה… (and Sarai said to Abram: behold now, the LORD has restrained me from bearing, go in, I pray you, to my maid, perhaps I shall be built up from her, and Abram listened to the voice of Sarai — Gen 16:2) |
| conceived_and_despised | act | וַיָּבֹא אֶל הָגָר וַתַּהַר וַתֵּרֶא כִּי הָרָתָה וַתֵּקַל… (and he went in to Hagar, and she conceived, and when she saw that she had conceived, her mistress was despised in her eyes — Gen 16:4) |
| wrong_claimed | speech | וַתֹּאמֶר שָׂרַי אֶל אַבְרָם חֲמָסִי עָלֶיךָ אָנֹכִי… (and Sarai said to Abram: my wrong be on you, I gave my maid into your bosom, and when she saw that she had conceived I was despised in her eyes: the LORD judge between me and you — Gen 16:5) |
| maid_released | speech | וַיֹּאמֶר אַבְרָם אֶל שָׂרַי הִנֵּה שִׁפְחָתֵךְ בְּיָדֵךְ… (and Abram said to Sarai: behold, your maid is in your hand, do to her what is good in your eyes — Gen 16:6) |
| afflicted | act | וַתְּעַנֶּהָ שָׂרַי וַתִּבְרַח מִפָּנֶֽיהָ (and Sarai afflicted her, and she fled from before her — Gen 16:6) |
| angel_found | act | וַֽיִּמְצָאָהּ מַלְאַךְ יְהוָה עַל עֵין הַמַּיִם… (and the angel of the LORD found her by a spring of water in the wilderness, by the spring on the way to Shur — Gen 16:7) |
| return_commanded | speech | וַיֹּאמֶר לָהּ מַלְאַךְ יְהוָה שׁוּבִי אֶל גְּבִרְתֵּךְ… (and the angel of the LORD said to her: return to your mistress and submit yourself under her hands — Gen 16:9) |
| seed_promised_to_hagar | speech | וַיֹּאמֶר לָהּ מַלְאַךְ יְהוָה הַרְבָּה אַרְבֶּה אֶת… (and the angel of the LORD said to her: I will greatly multiply your seed, that it shall not be counted for multitude — Gen 16:10) |
| ishmael_announced | speech | הִנָּךְ הָרָה וְיֹלַדְתְּ בֵּן וְקָרָאת שְׁמוֹ יִשְׁמָעֵאל… (and the angel of the LORD said to her: behold, you are with child and shall bear a son, and you shall call his name Ishmael, for the LORD has heard your affliction — Gen 16:11) |
| altar_erected | act | וַיִּבֶן נֹחַ מִזְבֵּחַ לַֽיהוָה (and Noah built an altar to the LORD — Gen 8:20) |
| ran_and_bowed | act | וַיָּרָץ לִקְרָאתָם מִפֶּתַח הָאֹהֶל וַיִּשְׁתַּחוּ אָֽרְצָה (and he saw, and ran to meet them from the tent door, and bowed to the earth — Gen 18:2) |
| hospitality_offered | speech | וַיֹּאמַר אֲדֹנָי אִם נָא מָצָאתִי חֵן בְּעֵינֶיךָ (my lord, if now I have found favor in your eyes, pass not away, I pray, from your servant, let a little water be fetched and wash your feet, and recline under the tree, and I will fetch a morsel of bread and stay your hearts — Gen 18:3) |
| cakes_ordered | speech | מַהֲרִי שְׁלֹשׁ סְאִים קֶמַח סֹלֶת לוּשִׁי וַעֲשִׂי עֻגֽוֹת (and Abraham hastened into the tent to Sarah and said: hurry, three measures of fine flour, knead and make cakes — Gen 18:6) |
| calf_prepared | act | וְאֶל הַבָּקָר רָץ אַבְרָהָם וַיִּקַּח בֶּן בָּקָר רַךְ… (and Abraham ran to the herd and took a calf tender and good and gave it to the lad, and he hastened to prepare it — Gen 18:7) |
| meal_served | act | וַיִּקַּח חֶמְאָה וְחָלָב וּבֶן הַבָּקָר אֲשֶׁר עָשָׂה… (and he took curd and milk and the calf which he had prepared and set it before them, and he stood by them under the tree, and they ate — Gen 18:8) |
| son_promised | speech | שׁוֹב אָשׁוּב אֵלֶיךָ כָּעֵת חַיָּה וְהִנֵּה בֵן לְשָׂרָה… (I will surely return to you at this living season, and behold, a son for Sarah your wife — Gen 18:10) |
| laughed_within | act | וַתִּצְחַק שָׂרָה בְּקִרְבָּהּ לֵאמֹר (and Sarah laughed within herself, saying: after I am worn out shall I have pleasure, and my lord old? — Gen 18:12) |
| laugh_denied | speech | וַתְּכַחֵשׁ שָׂרָה לֵאמֹר לֹא צָחַקְתִּי כִּי יָרֵאָה… (and Sarah denied, saying: I did not laugh — Gen 18:15) |
| escorted | act | וְאַבְרָהָם הֹלֵךְ עִמָּם לְשַׁלְּחָֽם (and the men rose up from there and looked out toward Sodom, and Abraham went with them to send them off — Gen 18:16) |
| house_charged | speech | וַֽיהֹוָה אָמָר הַֽמְכַסֶּה אֲנִי מֵֽאַבְרָהָם אֲשֶׁר אֲנִי… (shall I hide from Abraham what I am doing? Abraham shall surely become a great and mighty nation, and all the nations of the earth shall be blessed in him, for I have known him, so that he will command his children and his house after him, and they will keep the way of the LORD to do righteousness and justice — Gen 18:17) |
| outcry_declared | speech | זַעֲקַת סְדֹם וַעֲמֹרָה כִּי רָבָּה וְחַטָּאתָם כִּי… (the cry of Sodom and Gomorrah is great, and their sin is very heavy, I will go down now and see whether they have done altogether according to its cry that has come to Me, and if not, I will know — Gen 18:20) |
| stood_before_the_lord | act | וְאַבְרָהָם עוֹדֶנּוּ עֹמֵד לִפְנֵי יְהוָֽה (and the men turned from there and went toward Sodom, and Abraham was still standing before the LORD — Gen 18:22) |
| pleaded_for_the_righteous | speech | וַיִּגַּשׁ אַבְרָהָם וַיֹּאמַר (and Abraham drew near and said: will You indeed sweep away the righteous with the wicked? perhaps there are fifty righteous within the city — Gen 18:23) |
| lord_departed | act | וַיֵּלֶךְ יְהוָה כַּאֲשֶׁר כִּלָּה לְדַבֵּר אֶל אַבְרָהָם (and the LORD went when He had finished speaking to Abraham, and Abraham returned to his place — Gen 18:33) |
| lodging_urged | act | וַיִּפְצַר בָּם מְאֹד וַיָּסֻרוּ אֵלָיו וַיָּבֹאוּ אֶל… (and he urged them greatly, and they turned in to him and came into his house — Gen 19:3) |
| matzot_baked | act | וַיַּעַשׂ לָהֶם מִשְׁתֶּה וּמַצּוֹת אָפָה וַיֹּאכֵֽלוּ (and he made them a feast, and baked unleavened bread, and they ate — Gen 19:3) |
| house_surrounded | act | וְאַנְשֵׁי הָעִיר אַנְשֵׁי סְדֹם נָסַבּוּ עַל הַבַּיִת (before they lay down, the men of the city, the men of Sodom, surrounded the house, from young to old, all the people from every quarter — Gen 19:4) |
| men_demanded | speech | הוֹצִיאֵם אֵלֵינוּ וְנֵדְעָה אֹתָֽם (and they called to Lot and said to him: where are the men who came to you tonight? bring them out to us, that we may know them — Gen 19:5) |
| daughters_offered | speech | הִנֵּה נָא לִי שְׁתֵּי בָנוֹת אֲשֶׁר לֹֽא יָדְעוּ אִישׁ (behold now, I have two daughters who have not known a man, let me bring them out to you, and do to them as is good in your eyes, only to these men do nothing, for they have come under the shadow of my roof — Gen 19:8) |
| pressed_at_the_door | act | וַיִּפְצְרוּ בָאִישׁ בְּלוֹט מְאֹד וַֽיִּגְּשׁוּ לִשְׁבֹּר… (and they said: stand back, this one came to sojourn and he will surely judge, now we will do worse to you than to them, and they pressed hard on the man, on Lot, and drew near to break the door — Gen 19:9) |
| pulled_in | act | וַיִּשְׁלְחוּ הָֽאֲנָשִׁים אֶת יָדָם וַיָּבִיאוּ אֶת לוֹט… (and the men put out their hand and brought Lot in to them into the house, and shut the door — Gen 19:10) |
| struck_blind | act | הִכּוּ בַּסַּנְוֵרִים מִקָּטֹן וְעַד גָּדוֹל (and the men at the door of the house they struck with blindness, from small to great, and they wearied themselves to find the door — Gen 19:11) |
| evacuation_commanded | speech | הוֹצֵא מִן הַמָּקֽוֹם (whoever you have here — Gen 19:12) |
| mocked_by_sons_in_law | act | וַיְהִי כִמְצַחֵק בְּעֵינֵי חֲתָנָֽיו (and Lot went out and spoke to his sons‑in‑law who were to take his daughters, and said: arise, get out of this place, for the LORD is destroying the city, and he was as one jesting in the eyes of his sons‑in‑law — Gen 19:14) |
| lingered | act | וַֽיִּתְמַהְמָהּ (and he lingered — Gen 19:16) |
| led_out | act | וַיַּחֲזִקוּ הָאֲנָשִׁים בְּיָדוֹ וּבְיַד אִשְׁתּוֹ וּבְיַד… (and the men seized his hand and his wife's hand and the hand of his two daughters, in the LORD's compassion on him, and they brought him out and set him outside the city — Gen 19:16) |
| escape_commanded | speech | הִמָּלֵט עַל נַפְשֶׁךָ אַל תַּבִּיט אַחֲרֶיךָ וְאַֽל… (and it was, when they had brought them outside, that he said: escape for your life, do not look behind you, and do not stand anywhere in the plain, escape to the hills, lest you be swept away — Gen 19:17) |
| little_city_pleaded | speech | וַיֹּאמֶר לוֹט אֲלֵהֶם אַל נָא אֲדֹנָֽי (oh, not so, my lord, behold now, your servant has found favor in your eyes … but I cannot escape to the hills, lest the evil overtake me and I die, behold now, this city is near to flee to, and it is little, let me escape there — Gen 19:18) |
| city_spared | speech | הִנֵּה נָשָׂאתִי פָנֶיךָ גַּם לַדָּבָר הַזֶּה לְבִלְתִּי… (behold, I have accepted you in this thing also, not to overthrow the city of which you have spoken, hurry, escape there, for I cannot do anything until you come there — Gen 19:21) |
| fire_rained | act | וַֽיהוָה הִמְטִיר עַל סְדֹם וְעַל עֲמֹרָה גָּפְרִית וָאֵשׁ (the sun had risen over the earth when Lot came to Zoar, and the LORD rained on Sodom and on Gomorrah brimstone and fire from the LORD out of heaven — Gen 19:24) |
| overturned | act | וַֽיַּהֲפֹךְ אֶת הֶעָרִים הָאֵל וְאֵת כָּל הַכִּכָּר (and He overthrew those cities and all the plain and all the dwellers of the cities and the growth of the ground — Gen 19:25) |
| looked_back | act | וַתַּבֵּט אִשְׁתּוֹ מֵאַחֲרָיו וַתְּהִי נְצִיב מֶֽלַח (and his wife looked back from behind him, and she became a pillar of salt — Gen 19:26) |
| rose_to_the_place | act | וַיַּשְׁכֵּם אַבְרָהָם בַּבֹּקֶר אֶל הַמָּקוֹם אֲשֶׁר עָמַד… (and Abraham rose early in the morning to the place where he had stood before the LORD, and he looked down on the face of Sodom and Gomorrah and all the land of the plain, and saw, and behold, the smoke of the land went up as the smoke of a kiln — Gen 19:27) |
| dwelt_in_the_cave | act | וַיֵּשֶׁב בַּמְּעָרָה הוּא וּשְׁתֵּי בְנֹתָֽיו (and Lot went up from Zoar and dwelt in the hills, and his two daughters with him, for he feared to dwell in Zoar, and he dwelt in the cave, he and his two daughters — Gen 19:30) |
| made_the_father_drink | act | וַתַּשְׁקֶיןָ אֶת אֲבִיהֶן יַיִן בַּלַּיְלָה הוּא (and they made their father drink wine that night, and the firstborn came and lay with her father — Gen 19:33) |
| came_in_a_dream | speech | וַיָּבֹא אֱלֹהִים אֶל אֲבִימֶלֶךְ בַּחֲלוֹם הַלָּיְלָה… (and God came to Abimelech in a dream of the night and said to him: behold, you are a dead man because of the woman you have taken — Gen 20:3) |
| king_pleaded | speech | אֲדֹנָי הֲגוֹי גַּם צַדִּיק תַּהֲרֹֽג (Lord, will You slay even a righteous nation? did he not say to me: she is my sister? and she, she too said: he is my brother, in the integrity of my heart and the cleanness of my hands I did this — Gen 20:4) |
| prophet_declared | speech | וָאֶחְשֹׂךְ גַּם אָנֹכִי אֽוֹתְךָ מֵחֲטוֹ לִי (I also know that in the integrity of your heart you did this, and I also withheld you from sinning against Me, therefore I did not let you touch her, and now return the man's wife, for he is a prophet, and he will pray for you, and you shall live, and if you do not return her, know that you shall surely die, you and all that is yours — Gen 20:6) |
| servants_told | act | וַיַּשְׁכֵּם אֲבִימֶלֶךְ בַּבֹּקֶר וַיִּקְרָא לְכָל עֲבָדָיו (and Abimelech rose early in the morning and called all his servants and told all these things in their ears, and the men feared greatly — Gen 20:8) |
| rebuked | speech | וַיִּקְרָא אֲבִימֶלֶךְ לְאַבְרָהָם וַיֹּאמֶר לוֹ מֶֽה… (Abimelech to Abraham: 'what have you done to us, and how have I sinned against you, that you have brought on me and on my kingdom a great sin? deeds that are not done you have done with me, what did you see, that you did this thing? — Gen 20:9) |
| answered_the_king | speech | וַיֹּאמֶר אַבְרָהָם כִּי אָמַרְתִּי רַק אֵין יִרְאַת… (because I said: surely there is no fear of God in this place, and they will kill me because of my wife, and indeed she is my sister, the daughter of my father but not the daughter of my mother, and she became my wife, and it was, when God caused me to wander from my father's house, that I said to her: this is your kindness which you shall do me: at every place we come, say of me: he is my brother — Gen 20:11) |
| restored | act | וַיִּקַּח אֲבִימֶלֶךְ צֹאן וּבָקָר וַעֲבָדִים וּשְׁפָחֹת… (and Abimelech took flock and herd and menservants and maidservants and gave to Abraham, and returned him Sarah his wife — Gen 20:14) |
| dwelling_granted | speech | הִנֵּה אַרְצִי לְפָנֶיךָ בַּטּוֹב בְּעֵינֶיךָ שֵֽׁב (behold, my land is before you, dwell where it is good in your eyes — Gen 20:15) |
| silver_given | speech | הִנֵּה נָתַתִּי אֶלֶף כֶּסֶף לְאָחִיךְ הִנֵּה הוּא לָךְ… (and to Sarah he said: behold, I have given a thousand pieces of silver to your brother, behold, it is for you a covering of eyes to all who are with you, and before all you are righted — Gen 20:16) |
| prayed | act | וַיִּתְפַּלֵּל אַבְרָהָם אֶל הָאֱלֹהִים (and Abraham prayed to God — Gen 20:17) |
| healed | act | וַיִּרְפָּא אֱלֹהִים אֶת אֲבִימֶלֶךְ וְאֶת אִשְׁתּוֹ… (and God healed Abimelech and his wife and his maidservants, and they bore — Gen 20:17) |
| wombs_shut | act | כִּֽי עָצֹר עָצַר יְהוָה בְּעַד כָּל רֶחֶם לְבֵית… (for the LORD had fast shut every womb of the house of Abimelech because of Sarah, Abraham's wife — Gen 20:18) |
| tested | act | וְהָאֱלֹהִים נִסָּה אֶת אַבְרָהָם (and it was after these things, that God tested Abraham, and said to him: Abraham, and he said: here I am — Gen 22:1) |
| offering_commanded | speech | קַח נָא אֶת בִּנְךָ אֶת יְחִֽידְךָ אֲשֶׁר אָהַבְתָּ אֶת… (take now your son, your only one, whom you love, Isaac, and go to the land of Moriah, and offer him up there for a burnt offering on one of the mountains which I will tell you — Gen 22:2) |
| rose_early_and_went | act | וַיַּשְׁכֵּם אַבְרָהָם בַּבֹּקֶר וַֽיַּחֲבֹשׁ אֶת חֲמֹרוֹ (and Abraham rose early in the morning and saddled his donkey and took his two lads with him and Isaac his son, and split the wood of the burnt offering, and rose and went to the place which God had told him — Gen 22:3) |
| place_seen_on_the_third_day | act | בַּיּוֹם הַשְּׁלִישִׁי וַיִּשָּׂא אַבְרָהָם אֶת עֵינָיו… (on the third day Abraham lifted his eyes and saw the place from afar — Gen 22:4) |
| lads_left | speech | שְׁבוּ לָכֶם פֹּה עִֽם הַחֲמוֹר (and Abraham said to his lads: stay here with the donkey, and I and the lad will go yonder, and we will worship, and we will return to you — Gen 22:5) |
| wood_laid | act | וַיִּקַּח אַבְרָהָם אֶת עֲצֵי הָעֹלָה וַיָּשֶׂם עַל יִצְחָק… (and Abraham took the wood of the burnt offering and laid it on Isaac his son, and he took in his hand the fire and the knife, and the two of them went together — Gen 22:6) |
| lamb_asked | speech | וְאַיֵּה הַשֶּׂה לְעֹלָֽה (and Isaac spoke to Abraham his father and said: my father, and he said: here I am, my son, and he said: here is the fire and the wood, but where is the lamb for the burnt offering? and Abraham said: God will see to the lamb for the burnt offering, my son, and the two of them went together — Gen 22:7) |
| bound | act | וַֽיַּעֲקֹד אֶת יִצְחָק בְּנוֹ וַיָּשֶׂם אֹתוֹ עַל… (and they came to the place which God had told him, and Abraham built the altar there and arranged the wood, and bound Isaac his son and set him on the altar on top of the wood — Gen 22:9) |
| knife_taken | act | וַיִּשְׁלַח אַבְרָהָם אֶת יָדוֹ וַיִּקַּח אֶת הַֽמַּאֲכֶלֶת… (and Abraham sent his hand and took the knife to slaughter his son — Gen 22:10) |
| called_from_heaven | speech | וַיִּקְרָא אֵלָיו מַלְאַךְ יְהוָה מִן הַשָּׁמַיִם וַיֹּאמֶר… (and the angel of the LORD called to him from heaven and said: Abraham, Abraham, and he said: here I am, and he said: do not send your hand against the lad, and do nothing to him, for now I know that you fear God — Gen 22:11) |
| ram_seen | act | וְהִנֵּה אַיִל אַחַר נֶאֱחַז בַּסְּבַךְ בְּקַרְנָיו (and Abraham lifted his eyes and saw, and behold, a ram behind, caught in the thicket by its horns, and Abraham went and took the ram and offered it up as a burnt offering in place of his son — Gen 22:13) |
| sworn_by_himself | speech | בִּי נִשְׁבַּעְתִּי נְאֻם יְהוָה (by Myself I have sworn, says the LORD, because you have done this thing and have not withheld your son, your only one: that in blessing I will bless you and in multiplying I will multiply your seed as the stars of heaven and as the sand on the seashore, and your seed shall possess the gate of its enemies, and in your seed all the nations of the earth shall bless themselves, because you have listened to My voice — Gen 22:16) |
| births_told | speech | וַיֻּגַּד לְאַבְרָהָם לֵאמֹר הִנֵּה יָלְדָה מִלְכָּה גַם… (and it was after these things, that it was told to Abraham: behold, Milcah, she also has borne sons to Nahor your brother: Uz his firstborn and Buz his brother and Kemuel the father of Aram, and Chesed and Hazo and Pildash and Jidlaph and Bethuel, and Bethuel begot Rebekah — Gen 22:20) |
| all_given | act | וַיִּתֵּן אַבְרָהָם אֶת כָּל אֲשֶׁר לוֹ לְיִצְחָֽק (and Abraham gave all that he had to Isaac — Gen 25:5) |
| blessed_after_the_death | act | וַיְבָרֶךְ אֱלֹהִים אֶת יִצְחָק בְּנוֹ (and it was after the death of Abraham that God blessed Isaac his son, and Isaac dwelt by Beer‑lahai‑roi — Gen 25:11) |
| princes_counted | act | שְׁנֵים עָשָׂר נְשִׂיאִם לְאֻמֹּתָֽם (these are the sons of Ishmael and these are their names by their villages and their encampments: twelve princes by their nations — Gen 25:16) |
| fell_before_his_brothers | act | עַל פְּנֵי כָל אֶחָיו נָפָֽל (and they dwelt from Havilah to Shur, which is before Egypt as you go toward Asshur, before all his brothers he fell — Gen 25:18) |
| struggled_in_the_womb | act | וַיִּתְרֹֽצֲצוּ הַבָּנִים בְּקִרְבָּהּ (and the children struggled within her, and she said: if so, why am I thus? — Gen 25:22) |
| inquired | act | וַתֵּלֶךְ לִדְרֹשׁ אֶת יְהוָֽה (and she went to inquire of the LORD — Gen 25:22) |
| oracle_given | speech | וַיֹּאמֶר יְהוָה לָהּ שְׁנֵי גיים בְּבִטְנֵךְ (and the LORD said to her: two nations are in your womb, and two peoples shall be separated from your bowels, and one people shall be stronger than the other, and the elder shall serve the younger — Gen 25:23) |
| grew_up | act | וַֽיִּגְדְּלוּ הַנְּעָרִים וַיְהִי עֵשָׂו אִישׁ יֹדֵעַ… (and the lads grew, and Esau was a man who knew hunting, a man of the field, and Jacob was a whole man, dwelling in tents — Gen 25:27) |
| loved_apart | act | וַיֶּאֱהַב יִצְחָק אֶת עֵשָׂו כִּי צַיִד בְּפִיו וְרִבְקָה… (and Isaac loved Esau, for game was in his mouth, and Rebekah loved Jacob — Gen 25:28) |
| stew_boiled | act | וַיָּזֶד יַעֲקֹב נָזִיד וַיָּבֹא עֵשָׂו מִן הַשָּׂדֶה… (and Jacob boiled a stew, and Esau came in from the field, and he was weary — Gen 25:29) |
| gulp_demanded | speech | הַלְעִיטֵנִי נָא מִן הָאָדֹם הָאָדֹם הַזֶּה כִּי עָיֵף… (and Esau said to Jacob: let me gulp, please, of this red, this red, for I am weary — Gen 25:30) |
| sale_demanded | speech | מִכְרָה כַיּוֹם אֶת בְּכֹֽרָתְךָ לִֽי (and Jacob said: sell me as of this day your birthright — Gen 25:31) |
| birthright_dismissed | speech | הִנֵּה אָנֹכִי הוֹלֵךְ לָמוּת וְלָמָּה זֶּה לִי בְּכֹרָֽה (and Esau said: behold, I am going to die, and what is this birthright to me? — Gen 25:32) |
| sworn | act | הִשָּׁבְעָה לִּי כַּיּוֹם וַיִּשָּׁבַע לוֹ (and Jacob said: swear to me as of this day, and he swore to him — Gen 25:33) |
| birthright_sold | act | וַיִּמְכֹּר אֶת בְּכֹרָתוֹ לְיַעֲקֹֽב (and he sold his birthright to Jacob — Gen 25:33) |
| bread_and_lentils_given | act | וְיַעֲקֹב נָתַן לְעֵשָׂו לֶחֶם וּנְזִיד עֲדָשִׁים (and Jacob gave Esau bread and a stew of lentils, and he ate and drank and rose and went — Gen 25:34) |
| birthright_despised | act | וַיִּבֶז עֵשָׂו אֶת הַבְּכֹרָֽה (and Esau despised the birthright — Gen 25:34) |
| descent_barred | speech | אַל תֵּרֵד מִצְרָיְמָה שְׁכֹן בָּאָרֶץ אֲשֶׁר אֹמַר אֵלֶֽיךָ (and the LORD appeared to him and said: do not go down to Egypt, dwell in the land which I tell you — Gen 26:2) |
| oath_upheld | speech | גּוּר בָּאָרֶץ הַזֹּאת וְאֶֽהְיֶה עִמְּךָ וַאֲבָרְכֶךָּ (sojourn in this land, and I will be with you and bless you, for to you and to your seed I will give all these lands, and I will establish the oath which I swore to Abraham your father, and I will multiply your seed as the stars of heaven and give your seed all these lands, and in your seed all the nations of the earth shall bless themselves, because Abraham listened to My voice and kept My charge, My commandments, My statutes and My teachings — Gen 26:3) |
| dwelt | act | וַיֵּשֶׁב יִצְחָק בִּגְרָֽר (and Isaac dwelt in Gerar — Gen 26:6) |
| seen_sporting | act | וַיַּשְׁקֵף אֲבִימֶלֶךְ מֶלֶךְ פְּלִשְׁתִּים בְּעַד… (and it was, when the days were long for him there, that Abimelech king of the Philistines looked out through the window and saw, and behold, Isaac was sporting with Rebekah his wife — Gen 26:8) |
| hundredfold_found | act | וַיִּזְרַע יִצְחָק בָּאָרֶץ הַהִוא וַיִּמְצָא בַּשָּׁנָה… (and Isaac sowed in that land and found in that year a hundredfold, and the LORD blessed him — Gen 26:12) |
| grew_great | act | וַיִּגְדַּל הָאִישׁ וַיֵּלֶךְ הָלוֹךְ וְגָדֵל עַד כִּֽי… (and the man grew great, and went on growing until he was very great, and he had possessions of flocks and herds and a great household — Gen 26:13) |
| envied | act | וַיְקַנְאוּ אֹתוֹ פְּלִשְׁתִּֽים (and the Philistines envied him — Gen 26:14) |
| wells_stopped | act | סִתְּמוּם פְּלִשְׁתִּים וַיְמַלְאוּם עָפָֽר (and all the wells which his father's servants had dug in the days of Abraham his father, the Philistines stopped them and filled them with earth — Gen 26:15) |
| wells_redug | act | וַיָּשָׁב יִצְחָק וַיַּחְפֹּר אֶת בְּאֵרֹת הַמַּיִם (and Isaac dug again the wells of water which they had dug in the days of Abraham his father, which the Philistines had stopped after Abraham's death, and he called them names like the names his father had called them — Gen 26:18) |
| well_found | act | וַיַּחְפְּרוּ עַבְדֵֽי יִצְחָק בַּנָּחַל וַיִּמְצְאוּ שָׁם… (and Isaac's servants dug in the wadi and found there a well of living water — Gen 26:19) |
| quarreled | act | וַיָּרִיבוּ רֹעֵי גְרָר עִם רֹעֵי יִצְחָק לֵאמֹר לָנוּ… (and the herdsmen of Gerar quarreled with Isaac's herdsmen, saying: the water is ours, and he called the well's name Esek, because they contended with him — Gen 26:20) |
| room_made | act | וַיַּעְתֵּק מִשָּׁם וַיַּחְפֹּר בְּאֵר אַחֶרֶת וְלֹא רָבוּ… (and he moved from there and dug another well, and they did not quarrel over it, and he called its name Rehoboth, and said: for now the LORD has made room for us, and we shall be fruitful in the land — Gen 26:22) |
| tent_pitched | act | וַיֶּט שָׁם אָהֳלוֹ (and he built an altar there and called on the name of the LORD, and pitched his tent there — Gen 26:25) |
| well_dug | act | וַיִּכְרוּ שָׁם עַבְדֵי יִצְחָק בְּאֵֽר (and Isaac's servants dug a well there — Gen 26:25) |
| visited | act | וַאֲבִימֶלֶךְ הָלַךְ אֵלָיו מִגְּרָר (and Abimelech went to him from Gerar, with Ahuzzath his friend and Phicol the commander of his army, and Isaac said to them: why have you come to me, seeing you hate me and have sent me away from you? — Gen 26:26) |
| covenant_proposed | speech | תְּהִי נָא אָלָה בֵּינוֹתֵינוּ (Abimelech: 'we have surely seen that the LORD is with you, and we said: let there be an oath between us, between us and you, and let us cut a covenant with you, that you will do us no harm — Gen 26:28) |
| feast_made | act | וַיַּעַשׂ לָהֶם מִשְׁתֶּה וַיֹּאכְלוּ וַיִּשְׁתּֽוּ (and he made them a feast, and they ate and drank — Gen 26:30) |
| covenant_cut_between_men | act | וַיַּשְׁכִּימוּ בַבֹּקֶר וַיִּשָּׁבְעוּ אִישׁ לְאָחִיו… (and they rose early in the morning and swore each to his brother, and Isaac sent them away, and they went from him in peace — Gen 26:31) |
| bitterness_of_spirit | act | וַתִּהְיֶיןָ מֹרַת רוּחַ לְיִצְחָק וּלְרִבְקָֽה (and Esau was forty years old, and he took as a wife Judith the daughter of Beeri the Hittite and Basemath the daughter of Elon the Hittite, and they were a bitterness of spirit to Isaac and to Rebekah — Gen 26:35) |
| eyes_dimmed | act | וַיְהִי כִּֽי זָקֵן יִצְחָק וַתִּכְהֶיןָ עֵינָיו מֵרְאֹת (and it was, when Isaac was old, that his eyes were dim from seeing, and he called Esau his elder son and said to him: my son, and he said to him: here I am — Gen 27:1) |
| hunt_commanded | speech | הִנֵּה נָא זָקַנְתִּי לֹא יָדַעְתִּי יוֹם מוֹתִֽי (behold now, I am old, I do not know the day of my death, and now, take now your gear, your quiver and your bow, and go out to the field and hunt game for me, and make me delicacies as I love, and bring them to me that I may eat, so that my soul may bless you before I die — Gen 27:2) |
| overheard | act | וְרִבְקָה שֹׁמַעַת בְּדַבֵּר יִצְחָק אֶל עֵשָׂו בְּנוֹ (and Rebekah was listening when Isaac spoke to Esau his son, and Esau went to the field to hunt game to bring — Gen 27:5) |
| mother_counselled | speech | וְעַתָּה בְנִי שְׁמַע בְּקֹלִי לַאֲשֶׁר אֲנִי מְצַוָּה… (behold, I heard your father speaking to Esau your brother … and now, my son, listen to my voice, to what I command you: go now to the flock and take me from there two good kids of the goats, and I will make them delicacies for your father as he loves, and you shall bring to your father and he will eat, so that he may bless you before his death — Gen 27:8) |
| objected | speech | הֵן עֵשָׂו אָחִי אִישׁ שָׂעִר וְאָנֹכִי אִישׁ חָלָֽק (behold, Esau my brother is a hairy man and I am a smooth man, perhaps my father will feel me, and I shall be in his eyes as a mocker, and I shall bring on myself a curse and not a blessing — Gen 27:11) |
| curse_taken_on | speech | עָלַי קִלְלָתְךָ בְּנִי (and his mother said to him: upon me be your curse, my son, only listen to my voice, and go, take for me — Gen 27:13) |
| kids_fetched | act | וַיֵּלֶךְ וַיִּקַּח וַיָּבֵא לְאִמּוֹ וַתַּעַשׂ אִמּוֹ… (and he went and took and brought to his mother, and his mother made delicacies as his father loved — Gen 27:14) |
| disguised | act | וַתַּלְבֵּשׁ אֶֽת יַעֲקֹב בְּנָהּ הַקָּטָֽן (and Rebekah took the garments of Esau her elder son, the precious ones that were with her in the house, and clothed Jacob her younger son, and the skins of the kids of the goats she put on his hands and on the smooth of his neck — Gen 27:15) |
| delicacies_brought | act | וַתִּתֵּן אֶת הַמַּטְעַמִּים וְאֶת הַלֶּחֶם אֲשֶׁר עָשָׂתָה… (and she gave the delicacies and the bread which she had made into the hand of Jacob her son, and he came to his father and said: my father — Gen 27:17) |
| identity_claimed | speech | אָנֹכִי עֵשָׂו בְּכֹרֶךָ (Jacob: 'I am Esau your firstborn, I have done as you spoke to me, arise please, sit and eat of my game, so that your soul may bless me — Gen 27:19) |
| felt | act | גְּשָׁה נָּא וַאֲמֻֽשְׁךָ בְּנִי (draw near, please, that I may feel you, my son: are you this my son Esau or not? and Jacob drew near to Isaac his father, and he felt him and said: the voice is Jacob's voice, but the hands are Esau's hands, and he did not recognize him, for his hands were like Esau his brother's hands, hairy, and he blessed him — Gen 27:21) |
| ate_and_drank | act | וַיַּגֶּשׁ לוֹ וַיֹּאכַל וַיָּבֵא לוֹ יַיִן וַיֵּֽשְׁתְּ (and he said: bring it near to me, and I will eat of my son's game, so that my soul may bless you, and he brought it near to him and he ate, and he brought him wine and he drank — Gen 27:25) |
| kissed | act | וַיִּגַּשׁ וַיִּשַּׁק לוֹ וַיָּרַח אֶת רֵיחַ בְּגָדָיו… (and Isaac his father said to him: draw near, please, and kiss me, my son, and he drew near and kissed him, and he smelled the smell of his garments and blessed him — Gen 27:27) |
| blessed | speech | וְיִֽתֶּן לְךָ הָאֱלֹהִים מִטַּל הַשָּׁמַיִם וּמִשְׁמַנֵּי… (Isaac over Jacob: 'see, the smell of my son is as the smell of a field which the LORD has blessed, and may God give you of the dew of heaven and of the fat places of the earth, and abundance of grain and new wine, may peoples serve you and nations bow to you, be master over your brothers, and may your mother's sons bow to you, those who curse you cursed, and those who bless you blessed — Gen 27:28) |
| trembled | act | וַיֶּחֱרַד יִצְחָק חֲרָדָה גְּדֹלָה עַד מְאֹד (and Isaac trembled a very great trembling, and said: who then is he who hunted game and brought it to me, and I ate of all before you came, and I blessed him? indeed, he shall be blessed — Gen 27:33) |
| cried_out | act | וַיִּצְעַק צְעָקָה גְּדֹלָה וּמָרָה עַד מְאֹד (when Esau heard his father's words he cried a great and very bitter cry, and said to his father: bless me, me also, my father — Gen 27:34) |
| supplanted_charged | speech | בָּא אָחִיךָ בְּמִרְמָה וַיִּקַּח בִּרְכָתֶֽךָ (and he said: your brother came with deceit and has taken your blessing, and he said: is he not rightly named Jacob? for he has supplanted me these two times: my birthright he took, and behold, now he has taken my blessing, and he said: have you not reserved a blessing for me? and Isaac answered and said to Esau: behold, I have made him master over you, and all his brothers I have given him as servants, and with grain and wine I have sustained him, and for you then, what shall I do, my son? — Gen 27:35) |
| wept | act | וַיִּשָּׂא עֵשָׂו קֹלוֹ וַיֵּֽבְךְּ (and Esau said to his father: have you but one blessing, my father? bless me, me also, my father, and Esau lifted his voice and wept — Gen 27:38) |
| grudge_held | act | וַיִּשְׂטֹם עֵשָׂו אֶֽת יַעֲקֹב (and Esau bore a grudge against Jacob over the blessing with which his father had blessed him, and Esau said in his heart: the days of mourning for my father draw near, and I will kill Jacob my brother — Gen 27:41) |
| words_told | act | וַיֻּגַּד לְרִבְקָה אֶת דִּבְרֵי עֵשָׂו בְּנָהּ הַגָּדֹל (and the words of Esau her elder son were told to Rebekah, and she sent and called Jacob her younger son — Gen 27:42) |
| loathing_stated | speech | קַצְתִּי בְחַיַּי מִפְּנֵי בְּנוֹת חֵת (and Rebekah said to Isaac: I loathe my life because of the daughters of Heth, if Jacob takes a wife from the daughters of Heth like these, from the daughters of the land, why is life mine? — Gen 27:46) |
| sent_to_paddan_aram | act | וְקַח לְךָ מִשָּׁם אִשָּׁה מִבְּנוֹת לָבָן אֲחִי אִמֶּֽךָ (and Isaac called Jacob and blessed him, and commanded him and said to him: you shall not take a wife from the daughters of Canaan, arise, go to Paddan‑aram, to the house of Bethuel your mother's father, and take yourself from there a wife from the daughters of Laban your mother's brother — Gen 28:2) |
| esau_saw | act | וַיַּרְא עֵשָׂו כִּֽי בֵרַךְ יִצְחָק אֶֽת יַעֲקֹב (and Esau saw that Isaac had blessed Jacob and sent him to Paddan‑aram to take himself from there a wife, and that in blessing him he commanded him: you shall not take a wife from the daughters of Canaan, and that Jacob listened to his father and his mother and went to Paddan‑aram, and Esau saw that the daughters of Canaan were evil in the eyes of Isaac his father — Gen 28:6) |
| lodged_at_the_place | act | וַיִּפְגַּע בַּמָּקוֹם וַיָּלֶן שָׁם כִּי בָא הַשֶּׁמֶשׁ (and he lit upon the place and lodged there, for the sun had set, and he took of the stones of the place and set them at his head, and lay down in that place — Gen 28:11) |
| dreamed | act | וַֽיַּחֲלֹם וְהִנֵּה סֻלָּם מֻצָּב אַרְצָה וְרֹאשׁוֹ… (and he dreamed, and behold, a ladder set on the earth, and its top reached to heaven, and behold, angels of God ascending and descending on it — Gen 28:12) |
| promised_at_bethel | speech | הָאָרֶץ אֲשֶׁר אַתָּה שֹׁכֵב עָלֶיהָ לְךָ אֶתְּנֶנָּה… (and behold, the LORD stood over him and said: I am the LORD, the God of Abraham your father and the God of Isaac, the land on which you lie, to you I will give it and to your seed, and your seed shall be as the dust of the earth, and you shall spread west and east and north and south, and in you and in your seed all the families of the ground shall be blessed, and behold, I am with you, and I will keep you wherever you go, and I will bring you back to this ground, for I will not leave you until I have done what I have spoken to you — Gen 28:13) |
| awoke_and_feared | act | וַיִּיקַץ יַעֲקֹב מִשְּׁנָתוֹ וַיֹּאמֶר אָכֵן יֵשׁ יְהוָה… (and Jacob awoke from his sleep and said: surely the LORD is in this place, and I did not know, and he feared and said: how awesome is this place! this is none other than the house of God, and this is the gate of heaven — Gen 28:16) |
| pillar_set_and_anointed | act | וַיָּשֶׂם אֹתָהּ מַצֵּבָה וַיִּצֹק שֶׁמֶן עַל רֹאשָֽׁהּ (and Jacob rose early in the morning and took the stone which he had set at his head, and set it as a pillar, and poured oil on its top, and he called the name of that place Bethel, but Luz was the name of the city at first — Gen 28:18) |
| vowed | speech | וַיִּדַּר יַעֲקֹב נֶדֶר לֵאמֹר אִם יִהְיֶה אֱלֹהִים עִמָּדִי (and Jacob vowed a vow, saying: if God will be with me and keep me on this way that I go, and give me bread to eat and a garment to wear, and I return in peace to my father's house — Gen 28:20) |
| well_seen | act | וַיַּרְא וְהִנֵּה בְאֵר בַּשָּׂדֶה (and he looked, and behold, a well in the field, and behold, three flocks of sheep lying by it, for from that well they watered the flocks, and the stone was great on the mouth of the well, and all the flocks would gather there, and they would roll the stone from the mouth of the well and water the sheep, and return the stone to its place on the mouth of the well — Gen 29:2) |
| shepherds_questioned | speech | וַיֹּאמֶר לָהֶם יַעֲקֹב אַחַי מֵאַיִן אַתֶּם (and Jacob said to them: my brothers, from where are you? and they said: from Haran are we, and he said to them: do you know Laban son of Nahor? and they said: we know, and he said to them: is it well with him? and they said: it is well, and behold, Rachel his daughter comes with the sheep — Gen 29:4) |
| shepherds_rebuked | speech | הֵן עוֹד הַיּוֹם גָּדוֹל לֹא עֵת הֵאָסֵף הַמִּקְנֶה (behold, the day is still great, it is not the time for the cattle to be gathered, water the sheep and go, pasture them, and they said: we cannot, until all the flocks are gathered and they roll the stone from the mouth of the well, and then we water the sheep — Gen 29:7) |
| stone_rolled | act | וַיִּגַּשׁ יַעֲקֹב וַיָּגֶל אֶת הָאֶבֶן מֵעַל פִּי הַבְּאֵר (and it was, when Jacob saw Rachel the daughter of Laban his mother's brother and the sheep of Laban his mother's brother, that Jacob drew near and rolled the stone from the mouth of the well — Gen 29:10) |
| flock_watered | act | וַיַּשְׁקְ אֶת צֹאן לָבָן אֲחִי אִמּֽוֹ (and watered the sheep of Laban his mother's brother — Gen 29:10) |
| kin_told | act | וַיַּגֵּד יַעֲקֹב לְרָחֵל כִּי אֲחִי אָבִיהָ הוּא (and Jacob told Rachel that he was her father's brother and that he was Rebekah's son, and she ran and told her father — Gen 29:12) |
| embraced | act | וַיְחַבֶּק לוֹ וַיְנַשֶּׁק לוֹ וַיְבִיאֵהוּ אֶל בֵּיתוֹ (and it was, when Laban heard the report of Jacob his sister's son, that he ran to meet him and embraced him and kissed him and brought him to his house, and he told Laban all these things, and Laban said to him: surely you are my bone and my flesh — Gen 29:13) |
| month_dwelt | act | וַיֵּשֶׁב עִמּוֹ חֹדֶשׁ יָמִֽים (and he dwelt with him a month of days — Gen 29:14) |
| wage_asked | speech | הַגִּידָה לִּי מַה מַּשְׂכֻּרְתֶּֽךָ (and Laban said to Jacob: because you are my brother, should you serve me for nothing? tell me, what is your wage? — Gen 29:15) |
| wage_named | speech | וַיֶּאֱהַב יַעֲקֹב אֶת רָחֵל וַיֹּאמֶר אֶֽעֱבָדְךָ שֶׁבַע… (and Jacob loved Rachel, and he said: I will serve you seven years for Rachel your younger daughter — Gen 29:18) |
| contract_accepted | speech | טוֹב תִּתִּי אֹתָהּ לָךְ מִתִּתִּי אֹתָהּ לְאִישׁ אַחֵר… (and Laban said: better that I give her to you than that I give her to another man, dwell with me — Gen 29:19) |
| served | act | וַיַּעֲבֹד יַעֲקֹב בְּרָחֵל שֶׁבַע שָׁנִים וַיִּהְיוּ… (and Jacob served seven years for Rachel, and they were in his eyes as a few days in his love for her — Gen 29:20) |
| wife_demanded | speech | הָבָה אֶת אִשְׁתִּי כִּי מָלְאוּ יָמָי (and Jacob said to Laban: give my wife, for my days are fulfilled, that I may go in to her — Gen 29:21) |
| bride_switched | act | וַיְהִי בָעֶרֶב וַיִּקַּח אֶת לֵאָה בִתּוֹ וַיָּבֵא אֹתָהּ… (and it was in the evening that he took Leah his daughter and brought her to him, and he went in to her — Gen 29:23) |
| maid_given | act | וַיִּתֵּן לָבָן לָהּ אֶת זִלְפָּה שִׁפְחָתוֹ לְלֵאָה בִתּוֹ… (and Laban gave her Zilpah his maid, to Leah his daughter as a maid — Gen 29:24) |
| custom_stated | speech | לֹא יֵעָשֶׂה כֵן בִּמְקוֹמֵנוּ לָתֵת הַצְּעִירָה לִפְנֵי… (and Laban said: it is not done so in our place, to give the younger before the firstborn — Gen 29:26) |
| week_demanded | speech | מַלֵּא שְׁבֻעַ זֹאת (fulfill the week of this one, and we will give you this one too, for the service you shall serve with me yet seven other years — Gen 29:27) |
| week_fulfilled | act | וַיַּעַשׂ יַעֲקֹב כֵּן וַיְמַלֵּא שְׁבֻעַ זֹאת וַיִּתֶּן… (and Jacob did so and fulfilled her week, and he gave him Rachel his daughter as his wife — Gen 29:28) |
| womb_opened | act | וַיַּרְא יְהוָה כִּֽי שְׂנוּאָה לֵאָה וַיִּפְתַּח אֶת… (and the LORD saw that Leah was hated, and He opened her womb, and Rachel was barren — Gen 29:31) |
| ceased_bearing | act | וַֽתַּעֲמֹד מִלֶּֽדֶת (and she ceased bearing — Gen 29:35) |
| children_demanded | speech | הָֽבָה לִּי בָנִים וְאִם אַיִן מֵתָה אָנֹֽכִי (and Rachel saw that she bore Jacob no children, and Rachel envied her sister, and she said to Jacob: give me children, and if not, I die, and Jacob's anger burned against Rachel, and he said: am I in God's place, who has withheld from you the fruit of the womb? — Gen 30:1) |
| maid_offered | speech | הִנֵּה אֲמָתִי בִלְהָה בֹּא אֵלֶיהָ (and she said: behold my maid Bilhah, go in to her, that she may bear on my knees and I too may be built from her, and she gave him Bilhah her maid as a wife, and Jacob went in to her — Gen 30:3) |
| mandrakes_found | act | וַיֵּלֶךְ רְאוּבֵן בִּימֵי קְצִיר חִטִּים וַיִּמְצָא… (and Reuben went in the days of the wheat harvest and found mandrakes in the field, and brought them to Leah his mother — Gen 30:14) |
| mandrakes_traded | speech | תְּנִי נָא לִי מִדּוּדָאֵי בְּנֵֽךְ (and Rachel said to Leah: give me, please, of your son's mandrakes, and she said to her: is it a small thing that you have taken my husband? and would you take my son's mandrakes too? and Rachel said: therefore he shall lie with you tonight for your son's mandrakes, and Jacob came from the field in the evening, and Leah went out to meet him and said: to me you shall come in, for I have surely hired you with my son's mandrakes, and he lay with her that night — Gen 30:14) |
| god_heard | act | וַיִּשְׁמַע אֱלֹהִים אֶל לֵאָה (and God heard Leah, and she conceived and bore Jacob a fifth son — Gen 30:17) |
| release_demanded | speech | שַׁלְּחֵנִי וְאֵלְכָה אֶל מְקוֹמִי וּלְאַרְצִֽי (and it was, when Rachel had borne Joseph, that Jacob said to Laban: send me away, that I may go to my place and to my land, give my wives and my children for whom I have served you, and let me go, for you know my service which I have served you — Gen 30:25) |
| divination_confessed | speech | נִחַשְׁתִּי וַיְבָרֲכֵנִי יְהוָה בִּגְלָלֶֽךָ (and Laban said to him: if now I have found favor in your eyes — Gen 30:27) |
| service_audited | speech | אַתָּה יָדַעְתָּ אֵת אֲשֶׁר עֲבַדְתִּיךָ (and he said to him: you know how I have served you, and how your livestock has fared with me, for the little you had before me has broken out into abundance, and the LORD has blessed you at my foot, and now, when shall I provide for my own house also? — Gen 30:29) |
| flock_removed | act | וַיָּסַר בַּיּוֹם הַהוּא אֶת הַתְּיָשִׁים הָֽעֲקֻדִּים… (and he removed on that day the striped and spotted he‑goats and all the speckled and spotted she‑goats, every one with white in it, and every dark one among the lambs, and gave them into the hand of his sons, and he set a way of three days between himself and Jacob, and Jacob was pasturing the rest of Laban's flock — Gen 30:35) |
| rods_peeled | act | וַיִּֽקַּֽח לוֹ יַעֲקֹב מַקַּל לִבְנֶה לַח וְלוּז וְעֶרְמוֹן (and Jacob took himself fresh rods of poplar and almond and plane, and peeled in them white peelings, laying bare the white on the rods, and he set the rods which he had peeled in the runnels, in the watering troughs where the flock came to drink, facing the flock, and they conceived when they came to drink — Gen 30:37) |
| flock_bore_striped | act | וַתֵּלַדְןָ הַצֹּאן עֲקֻדִּים נְקֻדִּים וּטְלֻאִֽים (and the flock conceived at the rods, and the flock bore striped, speckled and spotted — Gen 30:39) |
| flocks_separated | act | וְהַכְּשָׂבִים הִפְרִיד יַעֲקֹב (and Jacob separated the lambs … and he set his own droves apart and did not put them with Laban's flock, and whenever the stronger of the flock conceived, Jacob set the rods before the eyes of the flock in the runnels, and when the flock were feeble he did not set them — Gen 30:40) |
| broke_out | act | וַיִּפְרֹץ הָאִישׁ מְאֹד מְאֹד (and the man broke out exceedingly, exceedingly, and he had many flocks and maidservants and menservants and camels and donkeys — Gen 30:43) |
| sons_words_heard | act | וַיִּשְׁמַע אֶת דִּבְרֵי בְנֵֽי לָבָן לֵאמֹר (and he heard the words of Laban's sons, saying: Jacob has taken all that was our father's, and from what was our father's he has made all this glory, and Jacob saw the face of Laban, and behold, it was not toward him as yesterday and the day before — Gen 31:1) |
| wives_summoned | act | וַיִּשְׁלַח יַעֲקֹב וַיִּקְרָא לְרָחֵל וּלְלֵאָה הַשָּׂדֶה… (and Jacob sent and called Rachel and Leah to the field, to his flock — Gen 31:4) |
| account_given | speech | וֵֽאלֹהֵי אָבִי הָיָה עִמָּדִֽי (to the wives: 'I see your father's face, that it is not toward me as yesterday and the day before, but the God of my father has been with me, and you know that with all my strength I have served your father, and your father has mocked me and changed my wages ten times, but God did not give him leave to harm me … and God has rescued your father's livestock and given it to me … I am the God of Bethel, where you anointed a pillar, where you vowed to Me a vow, now arise, go out from this land and return to the land of your kindred — Gen 31:5) |
| wives_answered | speech | וַתַּעַן רָחֵל וְלֵאָה וַתֹּאמַרְנָה לוֹ הַעוֹד לָנוּ חֵלֶק… (and Rachel and Leah answered and said to him: have we still a portion and an inheritance in our father's house? are we not reckoned to him as foreigners? for he has sold us and has utterly devoured our silver, for all the wealth which God has rescued from our father — Gen 31:14) |
| rose_and_loaded | act | וַיָּקָם יַעֲקֹב וַיִּשָּׂא אֶת בָּנָיו וְאֶת נָשָׁיו עַל… (and Jacob arose and lifted his sons and his wives onto the camels, and he drove all his livestock and all his property which he had acquired, the livestock of his getting which he had acquired in Paddan‑aram, to come to Isaac his father, to the land of Canaan — Gen 31:17) |
| teraphim_stolen | act | וַתִּגְנֹב רָחֵל אֶת הַתְּרָפִים אֲשֶׁר לְאָבִֽיהָ (and Laban had gone to shear his flock, and Rachel stole the teraphim that were her father's — Gen 31:19) |
| heart_stolen | act | וַיִּגְנֹב יַעֲקֹב אֶת לֵב לָבָן הָאֲרַמִּי (and Jacob stole the heart of Laban the Aramean, in that he did not tell him that he was fleeing — Gen 31:20) |
| river_crossed | act | וַיָּקָם וַיַּעֲבֹר אֶת הַנָּהָר וַיָּשֶׂם אֶת פָּנָיו הַר… (and he arose and crossed the river, and set his face toward the mountain of Gilead — Gen 31:21) |
| told_on_the_third_day | act | וַיֻּגַּד לְלָבָן בַּיּוֹם הַשְּׁלִישִׁי כִּי בָרַח יַעֲקֹֽב (and it was told to Laban on the third day that Jacob had fled — Gen 31:22) |
| overtaken | act | וַיַּשֵּׂג לָבָן אֶֽת יַעֲקֹב (and Laban overtook Jacob, and Jacob had pitched his tent in the mountain, and Laban with his kinsmen pitched in the mountain of Gilead — Gen 31:25) |
| charges_laid | speech | וַיֹּאמֶר לָבָן לְיַעֲקֹב מֶה עָשִׂיתָ וַתִּגְנֹב אֶת… (and Laban said to Jacob: what have you done, that you stole my heart and led away my daughters like captives of the sword? why did you hide yourself to flee and steal me, and not tell me — Gen 31:26) |
| fear_answered | speech | וַיַּעַן יַעֲקֹב וַיֹּאמֶר לְלָבָן כִּי יָרֵאתִי (and Jacob answered and said to Laban: because I was afraid, for I said: lest you tear your daughters away from me — Gen 31:31) |
| death_oath_sworn | speech | עִם אֲשֶׁר תִּמְצָא אֶת אֱלֹהֶיךָ לֹא יִֽחְיֶה (with whomever you find your gods — Gen 31:32) |
| tents_searched | act | וַיָּבֹא לָבָן בְּאֹהֶל יַעֲקֹב וּבְאֹהֶל לֵאָה וּבְאֹהֶל… (and Laban came into Jacob's tent and into Leah's tent and into the tent of the two maidservants, and did not find, and he went out of Leah's tent and came into Rachel's tent, and Rachel had taken the teraphim and put them in the camel's cushion and sat on them, and Laban felt all the tent and did not find, and she said to her father: let it not burn in the eyes of my lord that I cannot rise before you, for the way of women is upon me, and he searched and did not find the teraphim — Gen 31:33) |
| quarreled_with_laban | act | וַיִּחַר לְיַעֲקֹב וַיָּרֶב בְּלָבָן (and it burned for Jacob, and he quarreled with Laban, and Jacob answered and said to Laban: what is my transgression, what is my sin, that you have hotly pursued after me? for you have felt through all my vessels — Gen 31:36) |
| all_is_mine_claimed | speech | הַבָּנוֹת בְּנֹתַי וְהַבָּנִים בָּנַי וְהַצֹּאן צֹאנִי (and Laban answered and said to Jacob: the daughters are my daughters and the sons are my sons and the flock is my flock, and all that you see is mine, and for my daughters, what can I do for these today, or for their children whom they have borne? — Gen 31:43) |
| heap_made | act | וַיִּקְחוּ אֲבָנִים וַיַּֽעֲשׂוּ גָל וַיֹּאכְלוּ שָׁם עַל… (and Jacob said to his kinsmen: gather stones, and they took stones and made a heap, and they ate there on the heap, and Laban called it Jegar‑sahadutha, and Jacob called it Galeed — Gen 31:46) |
| witness_declared | speech | הַגַּל הַזֶּה עֵד בֵּינִי וּבֵינְךָ הַיּוֹם (and Laban said: this heap is witness between me and you today — Gen 31:48) |
| boundary_sworn | speech | עֵד הַגַּל הַזֶּה וְעֵדָה הַמַּצֵּבָה (and Laban said to Jacob: behold this heap and behold the pillar which I have cast between me and you, witness is this heap and witness the pillar, that I will not pass beyond this heap to you, and that you will not pass beyond this heap and this pillar to me, for harm, the God of Abraham and the god of Nahor judge between us — Gen 31:52) |
| sacrificed | act | וַיִּזְבַּח יַעֲקֹב זֶבַח בָּהָר וַיִּקְרָא לְאֶחָיו… (and Jacob sacrificed a sacrifice on the mountain, and called his kinsmen to eat bread — Gen 31:54) |
| ate_and_lodged | act | וַיֹּאכְלוּ לֶחֶם וַיָּלִינוּ בָּהָֽר (and they ate bread and lodged on the mountain — Gen 31:54) |
| angels_met | act | וַיִּפְגְּעוּ בוֹ מַלְאֲכֵי אֱלֹהִֽים (and Jacob went on his way, and the angels of God met him — Gen 32:2) |
| messengers_sent | act | וַיִּשְׁלַח יַעֲקֹב מַלְאָכִים לְפָנָיו אֶל עֵשָׂו אָחִיו (and Jacob sent messengers before him to Esau his brother, to the land of Seir, the field of Edom — Gen 32:4) |
| feared_greatly | act | וַיִּירָא יַעֲקֹב מְאֹד וַיֵּצֶר לוֹ (and Jacob feared greatly and was distressed, and he divided the people … into two camps — Gen 32:8) |
| gift_prepared | act | וַיִּקַּח מִן הַבָּא בְיָדוֹ מִנְחָה לְעֵשָׂו אָחִֽיו (and he lodged there that night, and he took from what came to his hand a gift for Esau his brother — Gen 32:14) |
| wrestled | act | וַיֵּאָבֵק אִישׁ עִמּוֹ עַד עֲלוֹת הַשָּֽׁחַר (and Jacob was left alone, and a man wrestled with him until the rising of the dawn — Gen 32:25) |
| blessing_demanded | speech | לֹא אֲשַֽׁלֵּחֲךָ כִּי אִם בֵּרַכְתָּֽנִי (and he said: let me go, for the dawn has risen, and he said: I will not let you go unless you have blessed me — Gen 32:27) |
| name_asked | speech | הַגִּֽידָה נָּא שְׁמֶךָ (and Jacob asked and said: tell me, please, your name, and he said: why is it that you ask my name? and he blessed him there — Gen 32:30) |
| sun_rose | act | וַיִּֽזְרַֽח לוֹ הַשֶּׁמֶשׁ כַּאֲשֶׁר עָבַר אֶת פְּנוּאֵל (and the sun rose upon him as he passed Penuel, and he limped on his thigh — Gen 32:32) |
| esau_seen | act | וַיִּשָּׂא יַעֲקֹב עֵינָיו וַיַּרְא וְהִנֵּה עֵשָׂו בָּא (and Jacob lifted his eyes and saw, and behold, Esau was coming, and with him four hundred men — Gen 33:1) |
| children_divided | act | וַיָּשֶׂם אֶת הַשְּׁפָחוֹת וְאֶת יַלְדֵיהֶן רִֽאשֹׁנָה (and he divided the children unto Leah and unto Rachel and unto the two maids, and he put the maids and their children first, and Leah and her children after, and Rachel and Joseph last — Gen 33:2) |
| bowed | act | וַיִּשְׁתַּחוּ אַרְצָה שֶׁבַע פְּעָמִים (the prostrations of the stretch: Jacob seven times to the ground — Gen 33:3) |
| fell_on_the_neck | act | וַיִּפֹּל עַל צַוָּארָו וַׄיִּׄשָּׁׄקֵׄהׄוּׄ וַיִּבְכּֽוּ (and Esau ran to meet him and embraced him, and fell on his neck and kissed him, and they wept — Gen 33:4) |
| children_declared | speech | הַיְלָדִים אֲשֶׁר חָנַן אֱלֹהִים אֶת עַבְדֶּֽךָ (and he said: who are these to you? and he said: the children with whom God has graced your servant — Gen 33:5) |
| camp_explained | speech | מִי לְךָ כָּל הַמַּחֲנֶה הַזֶּה אֲשֶׁר פָּגָשְׁתִּי (what to you is all this camp which I met? and he said: to find grace in the eyes of my lord, and Esau said: I have much, my brother, let what is yours be yours — Gen 33:8) |
| gift_urged | speech | קַח נָא אֶת בִּרְכָתִי אֲשֶׁר הֻבָאת לָךְ (take, please, my blessing that was brought to you, for God has graced me, and because I have all, and he urged him, and he took — Gen 33:11) |
| convoy_declined | speech | נִסְעָה וְנֵלֵכָה וְאֵלְכָה לְנֶגְדֶּֽךָ (let us journey and go, and I will go opposite you — Gen 33:12) |
| booths_made | act | וַיִּבֶן לוֹ בָּיִת וּלְמִקְנֵהוּ עָשָׂה סֻכֹּת (and Jacob journeyed to Sukkot, and built himself a house, and for his cattle he made booths — Gen 33:17) |
| went_out_to_see | act | וַתֵּצֵא דִינָה בַּת לֵאָה (and Dinah, the daughter of Leah, whom she had borne to Jacob, went out to see among the daughters of the land — Gen 34:1) |
| seized_and_violated | act | וַיִּקַּח אֹתָהּ וַיִּשְׁכַּב אֹתָהּ וַיְעַנֶּֽהָ (and Shechem son of Hamor the Hivite, prince of the land, saw her, and he took her and lay with her and violated her — Gen 34:2) |
| soul_cleaved | act | וַתִּדְבַּק נַפְשׁוֹ בְּדִינָה בַּֽת יַעֲקֹב (and his soul cleaved to Dinah, daughter of Jacob, and he loved the girl, and spoke to the heart of the girl — Gen 34:3) |
| wife_asked | speech | קַֽח לִי אֶת הַיַּלְדָּה הַזֹּאת לְאִשָּֽׁה (and Shechem said to Hamor his father, saying: take me this girl as a wife — Gen 34:4) |
| silence_kept | act | וְהֶחֱרִשׁ יַעֲקֹב עַד בֹּאָֽם (and Jacob heard that he had defiled Dinah his daughter, and his sons were with his livestock in the field, and Jacob kept silent until they came — Gen 34:5) |
| came_to_speak | act | וַיֵּצֵא חֲמוֹר אֲבִֽי שְׁכֶם אֶֽל יַעֲקֹב לְדַבֵּר אִתּֽוֹ (and Hamor, the father of Shechem, went out to Jacob, to speak with him — Gen 34:6) |
| outraged | act | וַיִּֽתְעַצְּבוּ הָֽאֲנָשִׁים וַיִּחַר לָהֶם מְאֹד (and the sons of Jacob came from the field when they heard, and the men were grieved and very angry, for he had done an outrage in Israel — Gen 34:7) |
| marriage_proposed | speech | תְּנוּ נָא אֹתָהּ לוֹ לְאִשָּֽׁה (Hamor's 'give her, please, to him as a wife, and intermarry with us — Gen 34:8) |
| deceit_answered | speech | וַיַּעֲנוּ בְנֵֽי יַעֲקֹב אֶת שְׁכֶם וְאֶת חֲמוֹר אָבִיו… (and the sons of Jacob answered Shechem and Hamor his father with deceit … only in this will we consent to you: if you become like us, to have every male circumcised — Gen 34:13) |
| terms_accepted | act | וַיִּֽיטְבוּ דִבְרֵיהֶם בְּעֵינֵי חֲמוֹר וּבְעֵינֵי שְׁכֶם (and their words were good in the eyes of Hamor and in the eyes of Shechem son of Hamor, and the youth did not delay to do the thing — Gen 34:18) |
| gate_addressed | speech | וַֽיְדַבְּרוּ אֶל אַנְשֵׁי עִירָם לֵאמֹֽר (and Hamor and Shechem his son came to the gate of their city, and spoke to the men of their city, saying: these men are peaceable with us … only in this will the men consent to us — Gen 34:20) |
| males_circumcised | act | וַיִּמֹּלוּ כָּל זָכָר כָּל יֹצְאֵי שַׁעַר עִירֽוֹ (and all who went out of the gate of his city heeded Hamor and Shechem his son, and every male was circumcised — Gen 34:24) |
| city_struck | act | וַיָּבֹאוּ עַל הָעִיר בֶּטַח וַיַּֽהַרְגוּ כָּל זָכָֽר (and it was on the third day, when they were in pain, that two of Jacob\'s sons, Simeon and Levi, Dinah\'s brothers, took each his sword and came upon the city securely, and killed every male — Gen 34:25) |
| city_plundered | act | וַיָּבֹזּוּ הָעִיר אֲשֶׁר טִמְּאוּ אֲחוֹתָֽם (the sons of Jacob came upon the slain and plundered the city — Gen 34:27) |
| answered_back | speech | הַכְזוֹנָה יַעֲשֶׂה אֶת אֲחוֹתֵֽנוּ (and they said: should he treat our sister like a whore? — Gen 34:31) |
| altar_commanded | speech | קוּם עֲלֵה בֵֽית אֵל וְשֶׁב שָׁם וַעֲשֵׂה שָׁם מִזְבֵּחַ (and God said to Jacob: arise, go up to Bethel and dwell there, and make there an altar to the God who appeared to you when you fled from before Esau your brother — Gen 35:1) |
| purge_commanded | speech | הָסִרוּ אֶת אֱלֹהֵי הַנֵּכָר אֲשֶׁר בְּתֹכְכֶם… (and Jacob said to his house and to all who were with him: remove the foreign gods that are in your midst, and purify yourselves, and change your garments, and let us arise and go up to Bethel — Gen 35:2) |
| gods_hidden | act | וַיִּטְמֹן אֹתָם יַעֲקֹב תַּחַת הָאֵלָה אֲשֶׁר עִם שְׁכֶֽם (and they gave to Jacob all the foreign gods that were in their hand, and the rings that were in their ears, and Jacob hid them under the terebinth that is by Shechem — Gen 35:4) |
| god_went_up | act | וַיַּעַל מֵעָלָיו אֱלֹהִים בַּמָּקוֹם אֲשֶׁר דִּבֶּר אִתּֽוֹ (and God went up from him, in the place where He had spoken with him — Gen 35:13) |
| hard_birth | act | וַתֵּלֶד רָחֵל וַתְּקַשׁ בְּלִדְתָּֽהּ (and Rachel gave birth, and her birthing was hard, and it was, in her hard birthing, that the midwife said to her: fear not, for this one too is a son for you — Gen 35:16) |
| grave_pillar_set | act | וַיַּצֵּב יַעֲקֹב מַצֵּבָה עַל קְבֻרָתָהּ (and Jacob set up a pillar upon her grave, it is the pillar of Rachel\'s grave to this day — Gen 35:20) |
| lay_with_the_concubine | act | וַיֵּלֶךְ רְאוּבֵן וַיִּשְׁכַּב אֶת בִּלְהָה פִּילֶגֶשׁ… (and it was, while Israel dwelt in that land, that Reuben went and lay with Bilhah, his father\'s concubine, and Israel heard — Gen 35:22) |
| sons_counted | act | וַיִּֽהְיוּ בְנֵֽי יַעֲקֹב שְׁנֵים עָשָֽׂר (and the sons of Jacob were twelve — Gen 35:22) |
| withdrew | act | וַיֵּלֶךְ אֶל אֶרֶץ מִפְּנֵי יַעֲקֹב אָחִֽיו (and Esau took his wives and his sons and his daughters and all the souls of his house … and went to a land, away from before Jacob his brother — Gen 36:6) |
| roster_listed | act | וְאֵלֶּה תֹּלְדוֹת עֵשָׂו אֲבִי אֱדוֹם בְּהַר שֵׂעִֽיר (the generations of Esau in Seir — Gen 36:9) |
| reigned | act | וַיִּמְלֹךְ בֶּאֱדוֹם בֶּלַע בֶּן בְּעוֹר (and Bela son of Beor reigned in Edom, and the name of his city was Dinhabah — Gen 36:32) |
| reign_passed | act | וַיָּמָת בָּלַע וַיִּמְלֹךְ תַּחְתָּיו יוֹבָב בֶּן זֶרַח… (and Bela died, and Jobab son of Zerah from Bozrah reigned in his place — Gen 36:33) |
| evil_report_brought | act | וַיָּבֵא יוֹסֵף אֶת דִּבָּתָם רָעָה אֶל אֲבִיהֶֽם (and Joseph brought their evil report to their father — Gen 37:2) |
| coat_made | act | וְעָשָׂה לוֹ כְּתֹנֶת פַּסִּֽים (and he made him a coat of stripes — Gen 37:3) |
| hated | act | וַֽיִּשְׂנְאוּ אֹתוֹ וְלֹא יָכְלוּ דַּבְּרוֹ לְשָׁלֹֽם (and his brothers saw that their father loved him more than all his brothers, and they hated him — Gen 37:4) |
| dream_told | speech | שִׁמְעוּ נָא הַחֲלוֹם הַזֶּה אֲשֶׁר חָלָֽמְתִּי (Joseph's sheaves to his brothers — Gen 37:6) |
| errand_given | speech | לֶךְ נָא רְאֵה אֶת שְׁלוֹם אַחֶיךָ וְאֶת שְׁלוֹם הַצֹּאן… (and Israel said to Joseph: are not your brothers pasturing in Shechem? come, and I will send you to them, and he said: here I am — Gen 37:14) |
| found_wandering | act | וַיִּמְצָאֵהוּ אִישׁ וְהִנֵּה תֹעֶה בַּשָּׂדֶה (and a man found him, and behold, wandering in the field … they have journeyed from here, for I heard them saying: let us go to Dothan, and Joseph went after his brothers and found them at Dothan — Gen 37:15) |
| conspired | act | וַיִּֽתְנַכְּלוּ אֹתוֹ לַהֲמִיתֽוֹ (and they saw him from afar, and before he drew near to them, they conspired against him to put him to death — Gen 37:18) |
| plot_spoken | speech | לְכוּ וְנַֽהַרְגֵהוּ וְנַשְׁלִכֵהוּ בְּאַחַד הַבֹּרוֹת (behold, this master of dreams comes, and now come, let us kill him and throw him into one of the pits, and we will say: an evil beast devoured him — Gen 37:20) |
| rescue_urged | speech | וַיִּשְׁמַע רְאוּבֵן וַיַּצִּלֵהוּ מִיָּדָם (and Reuben heard, and rescued him from their hand, and said: let us not strike a soul — Gen 37:21) |
| stripped | act | וַיַּפְשִׁיטוּ אֶת יוֹסֵף אֶת כֻּתָּנְתּוֹ (and it was, when Joseph came to his brothers, that they stripped Joseph of his coat, the coat of stripes that was on him — Gen 37:23) |
| cast_into_the_pit | act | וַיִּקָּחֻהוּ וַיַּשְׁלִכוּ אֹתוֹ הַבֹּרָה (and they took him and threw him into the pit, and the pit was empty, no water in it — Gen 37:24) |
| caravan_seen | act | וְהִנֵּה אֹרְחַת יִשְׁמְעֵאלִים בָּאָה מִגִּלְעָד (and they sat down to eat bread, and they lifted their eyes and saw, behold, a caravan of Ishmaelites coming from Gilead, their camels bearing gum, balm and ladanum, going to bring it down to Egypt — Gen 37:25) |
| sale_proposed | speech | מַה בֶּצַע כִּי נַהֲרֹג אֶת אָחִינוּ וְכִסִּינוּ אֶת דָּמֽוֹ (and Judah said to his brothers: what profit if we kill our brother and cover his blood? come, let us sell him to the Ishmaelites, and let our hand not be upon him, and his brothers heeded — Gen 37:26) |
| sold | act | וַיִּמְכְּרוּ אֶת יוֹסֵף לַיִּשְׁמְעֵאלִים בְּעֶשְׂרִים… (and they drew and lifted Joseph out of the pit, and sold Joseph to the Ishmaelites for twenty pieces of silver, and they brought Joseph to Egypt — Gen 37:28) |
| pit_found_empty | act | וַיָּשָׁב רְאוּבֵן אֶל הַבּוֹר וְהִנֵּה אֵין יוֹסֵף בַּבּוֹר (and Reuben returned to the pit, and behold, Joseph was not in the pit, and he tore his garments — Gen 37:29) |
| coat_dipped | act | וַיִּטְבְּלוּ אֶת הַכֻּתֹּנֶת בַּדָּֽם (and they took Joseph\'s coat, and slaughtered a goat of the goats, and dipped the coat in the blood — Gen 37:31) |
| coat_recognized | act | וַיַּכִּירָהּ וַיֹּאמֶר כְּתֹנֶת בְּנִי חַיָּה רָעָה… (and he recognized it and said: my son\'s coat, an evil beast devoured him, torn, torn is Joseph — Gen 37:33) |
| tore_garments | act | וַיִּקְרַע אֶת בְּגָדָֽיו (Reuben at the pit — Gen 37:29) |
| mourned | act | וַיָּשֶׂם שַׂק בְּמָתְנָיו וַיִּתְאַבֵּל עַל בְּנוֹ יָמִים… (and Jacob tore his garments and put sackcloth on his loins, and mourned his son many days, and all his sons and all his daughters rose to comfort him, and he refused to be comforted — Gen 37:34) |
| slave_bought | act | וַיִּקְנֵהוּ פּוֹטִיפַר סְרִיס פַּרְעֹה שַׂר הַטַּבָּחִים (and Joseph was brought down to Egypt, and Potiphar, Pharaoh\'s officer, the chief of the slaughterers, an Egyptian man, bought him from the hand of the Ishmaelites — Gen 39:1) |
| prospered | act | וַיְהִי יְהוָה אֶת יוֹסֵף וַיְהִי אִישׁ מַצְלִיחַ (and the LORD was with Joseph, and he was a prospering man — Gen 39:2) |
| appointed_over_the_house | act | וַיַּפְקִדֵהוּ עַל בֵּיתוֹ וְכָל יֶשׁ לוֹ נָתַן בְּיָדֽוֹ (and Joseph found favor in his eyes, and he served him, and he appointed him over his house, and all he had he gave into his hand — Gen 39:4) |
| lie_with_me_demanded | speech | וַתִּשָּׂא אֵֽשֶׁת אֲדֹנָיו אֶת עֵינֶיהָ אֶל יוֹסֵף… (and his master\'s wife lifted her eyes to Joseph, and said: lie with me — Gen 39:7) |
| refused | speech | וַיְמָאֵן וַיֹּאמֶר אֶל אֵשֶׁת אֲדֹנָיו (and he refused, and said to his master\'s wife: behold, my master knows not what is with me in the house … and how shall I do this great evil, and sin against God? — Gen 39:8) |
| garment_seized | act | וַיַּעֲזֹב בִּגְדוֹ בְּיָדָהּ (and she seized him by his garment … and he left his garment in her hand — Gen 39:12) |
| accused | speech | רְאוּ הֵבִיא לָנוּ אִישׁ עִבְרִי לְצַחֶק בָּנוּ (to the men of her house: 'see, he brought us a Hebrew man to mock us — Gen 39:14) |
| imprisoned | act | וַֽיִּתְּנֵהוּ אֶל בֵּית הַסֹּהַר (and Joseph\'s master took him and gave him to the prison‑house, the place where the king\'s prisoners were bound — Gen 39:20) |
| kindness_extended | act | וַיֵּט אֵלָיו חָסֶד וַיִּתֵּן חִנּוֹ בְּעֵינֵי שַׂר בֵּית… (and the LORD was with Joseph, and extended kindness to him, and gave his favor in the eyes of the chief of the prison‑house — Gen 39:21) |
| offended | act | חָֽטְאוּ מַשְׁקֵה מֶֽלֶךְ מִצְרַיִם וְהָאֹפֶה לַאֲדֹנֵיהֶם (the cupbearer of the king of Egypt and the baker offended their lord, the king of Egypt, and Pharaoh was wroth against his two officers — Gen 40:1) |
| appointed_to_serve | act | וַיִּפְקֹד שַׂר הַטַּבָּחִים אֶת יוֹסֵף אִתָּם וַיְשָׁרֶת… (and the chief of the slaughterers appointed Joseph with them, and he served them, and they were days in custody — Gen 40:4) |
| faces_downcast | act | וַיַּרְא אֹתָם וְהִנָּם זֹעֲפִֽים (and Joseph came to them in the morning, and saw them, and behold, they were downcast, and he asked … why are your faces bad today? and they said: we have dreamed a dream, and there is no interpreter of it — Gen 40:6) |
| interpreted | speech | זֶה פִּתְרֹנוֹ שְׁלֹשֶׁת הַשָּׂרִגִים שְׁלֹשֶׁת יָמִים הֵֽם (this is its interpretation: the three branches, three days are they — Gen 40:12) |
| remembrance_asked | speech | וְהִזְכַּרְתַּנִי אֶל פַּרְעֹה וְהוֹצֵאתַנִי מִן הַבַּיִת… (but if you remember me with you when it is well with you, do, please, kindness with me: mention me to Pharaoh, and bring me out of this house, for stolen, I was stolen from the land of the Hebrews — Gen 40:14) |
| hanged | act | וְאֵת שַׂר הָאֹפִים תָּלָה כַּאֲשֶׁר פָּתַר לָהֶם יוֹסֵֽף (and the chief of the bakers he hanged, as Joseph had interpreted to them — Gen 40:22) |
| forgot | act | וְלֹֽא זָכַר שַֽׂר הַמַּשְׁקִים אֶת יוֹסֵף וַיִּשְׁכָּחֵֽהוּ (and the chief of the cupbearers did not remember Joseph, and he forgot him — Gen 40:23) |
| spirit_troubled | act | וַיְהִי בַבֹּקֶר וַתִּפָּעֶם רוּחוֹ (and it was in the morning, and his spirit was troubled, and he sent and called all the magicians of Egypt and all its wise men, and Pharaoh told them his dream, and none could interpret them for Pharaoh — Gen 41:8) |
| offenses_recalled | speech | אֶת חֲטָאַי אֲנִי מַזְכִּיר הַיּֽוֹם (and the chief of the cupbearers spoke to Pharaoh, saying: my offenses I remember today — Gen 41:9) |
| rushed_from_the_pit | act | וַיְרִיצֻהוּ מִן הַבּוֹר וַיְגַלַּח וַיְחַלֵּף שִׂמְלֹתָיו (and Pharaoh sent and called Joseph, and they rushed him from the pit, and he shaved and changed his garments and came to Pharaoh — Gen 41:14) |
| counsel_accepted | act | וַיִּיטַב הַדָּבָר בְּעֵינֵי פַרְעֹה וּבְעֵינֵי כָּל… (and the word was good in the eyes of Pharaoh and in the eyes of all his servants — Gen 41:37) |
| set_over_egypt | act | רְאֵה נָתַתִּי אֹֽתְךָ עַל כָּל אֶרֶץ מִצְרָֽיִם (you shall be over my house — Gen 41:41) |
| went_out_over_egypt | act | וַיֵּצֵא יוֹסֵף מִלִּפְנֵי פַרְעֹה וַֽיַּעְבֹר בְּכָל אֶרֶץ… (and Joseph went out from before Pharaoh, and passed through all the land of Egypt — Gen 41:46) |
| food_gathered | act | וַיִּקְבֹּץ אֶת כָּל אֹכֶל שֶׁבַע שָׁנִים (and the land produced in the seven years of plenty by handfuls — Gen 41:48) |
| plenty_ended | act | וַתִּכְלֶינָה שֶׁבַע שְׁנֵי הַשָּׂבָע (and the seven years of plenty which was in the land of Egypt ended — Gen 41:53) |
| cried_for_bread | act | וַיִּצְעַק הָעָם אֶל פַּרְעֹה לַלָּחֶם (and all the land of Egypt hungered, and the people cried to Pharaoh for bread, and Pharaoh said to all Egypt: go to Joseph — Gen 41:55) |
| storehouses_opened | act | וַיִּפְתַּח יוֹסֵף אֶֽת כָּל אֲשֶׁר בָּהֶם וַיִּשְׁבֹּר… (and the famine was over all the face of the land, and Joseph opened all that was in them, and sold to Egypt — Gen 41:56) |
| descent_commanded | speech | רְדוּ שָׁמָּה וְשִׁבְרוּ לָנוּ מִשָּׁם וְנִחְיֶה וְלֹא… (and Jacob saw that there was grain in Egypt, and Jacob said to his sons: why do you look at one another? … go down there and buy for us from there, that we may live and not die — Gen 42:2) |
| went_down | act | וַיֵּרְדוּ אֲחֵֽי יוֹסֵף עֲשָׂרָה לִשְׁבֹּר בָּר… (and the ten brothers of Joseph went down to buy grain from Egypt — Gen 42:3) |
| benjamin_withheld | act | וְאֶת בִּנְיָמִין אֲחִי יוֹסֵף לֹא שָׁלַח יַעֲקֹב אֶת אֶחָיו (but Benjamin, Joseph\'s brother, Jacob did not send with his brothers, for he said: lest harm befall him — Gen 42:4) |
| brothers_recognized | act | וַיַּרְא יוֹסֵף אֶת אֶחָיו וַיַּכִּרֵם וַיִּתְנַכֵּר… (and Joseph saw his brothers and recognized them, and made himself strange to them, and spoke with them harshly — Gen 42:7) |
| dreams_remembered | act | וַיִּזְכֹּר יוֹסֵף אֵת הַחֲלֹמוֹת אֲשֶׁר חָלַם לָהֶם (and Joseph remembered the dreams which he dreamed of them — Gen 42:9) |
| spies_charged | speech | מְרַגְּלִים אַתֶּם לִרְאוֹת אֶת עֶרְוַת הָאָרֶץ בָּאתֶֽם (you are spies! to see the nakedness of the land you have come — Gen 42:9) |
| honesty_pleaded | speech | כֻּלָּנוּ בְּנֵי אִישׁ אֶחָד נָחְנוּ כֵּנִים אֲנַחְנוּ (no, my lord, your servants have come to buy food, we are all sons of one man, we are honest — Gen 42:11) |
| test_set | speech | בְּזֹאת תִּבָּחֵנוּ חֵי פַרְעֹה (by this you shall be tested: by the life of Pharaoh! you shall not go out from here except by the coming of your youngest brother, send one of you and let him take your brother, and you, be bound — Gen 42:15) |
| custody_three_days | act | וַיֶּאֱסֹף אֹתָם אֶל מִשְׁמָר שְׁלֹשֶׁת יָמִֽים (and he gathered them into custody three days — Gen 42:17) |
| plan_revised | speech | זֹאת עֲשׂוּ וִֽחְיוּ אֶת הָאֱלֹהִים אֲנִי יָרֵֽא (and Joseph said to them on the third day: this do, and live, I fear God, if you are honest, let one brother of yours be bound in the house of your custody, and you, go, carry grain … and your youngest brother you shall bring to me — Gen 42:18) |
| guilt_confessed | speech | אֲבָל אֲשֵׁמִים אֲנַחְנוּ עַל אָחִינוּ (truly we are guilty concerning our brother — Gen 42:21) |
| interpreter_between | act | כִּי הַמֵּלִיץ בֵּינֹתָֽם (and they did not know that Joseph heard, for the interpreter was between them — Gen 42:23) |
| silver_returned | act | וּלְהָשִׁיב כַּסְפֵּיהֶם אִישׁ אֶל שַׂקּוֹ (and Joseph commanded, and they filled their vessels with grain, and returned their silver each to his sack, and gave them provision for the way, and he did so for them — Gen 42:25) |
| silver_found | act | וַיַּרְא אֶת כַּסְפּוֹ וְהִנֵּה הוּא בְּפִי אַמְתַּחְתּֽוֹ (and the one opened his sack to give fodder to his donkey at the lodging place, and he saw his silver, and behold, it was in the mouth of his bag — Gen 42:27) |
| report_given | speech | וַיַּגִּידוּ לוֹ אֵת כָּל הַקֹּרֹת אֹתָם לֵאמֹֽר (and they came to Jacob their father, to the land of Canaan, and they told him all that had befallen them, saying — Gen 42:29) |
| bereaved_cried | speech | אֹתִי שִׁכַּלְתֶּם יוֹסֵף אֵינֶנּוּ וְשִׁמְעוֹן אֵינֶנּוּ… (and Jacob their father said to them: me you have bereaved: Joseph is not, and Simeon is not, and Benjamin you would take, upon me are all these — Gen 42:36) |
| pledge_of_sons_offered | speech | אֶת שְׁנֵי בָנַי תָּמִית אִם לֹא אֲבִיאֶנּוּ אֵלֶיךָ (and Reuben said to his father, saying: my two sons you may kill if I do not bring him to you, give him into my hand, and I will return him to you — Gen 42:37) |
| descent_refused | speech | לֹֽא יֵרֵד בְּנִי עִמָּכֶם כִּֽי אָחִיו מֵת וְהוּא לְבַדּוֹ… (and he said: my son shall not go down with you, for his brother is dead, and he alone is left, and should harm befall him on the way in which you go, you will bring down my gray hair in sorrow to Sheol — Gen 42:38) |
| warning_cited | speech | הָעֵד הֵעִד בָּנוּ הָאִישׁ לֵאמֹר לֹֽא תִרְאוּ פָנַי… (and Judah said to him, saying: the man solemnly warned us, saying: you shall not see my face without your brother with you — Gen 43:3) |
| surety_offered | speech | אָֽנֹכִי אֶֽעֶרְבֶנּוּ מִיָּדִי תְּבַקְשֶׁנּוּ (and Judah said to Israel his father: send the lad with me, and we will arise and go, and we will live and not die — Gen 43:9) |
| caravan_planned | speech | קְחוּ מִזִּמְרַת הָאָרֶץ בִּכְלֵיכֶם וְהוֹרִידוּ לָאִישׁ… (if so, then, this do: take of the land\'s best fruits in your vessels, and carry down to the man a gift — Gen 43:11) |
| house_ordered | speech | הָבֵא אֶת הָאֲנָשִׁים הַבָּיְתָה וּטְבֹחַ טֶבַח וְהָכֵן (and Joseph saw Benjamin with them, and said to the one over his house: bring the men home, and slaughter a slaughtering and prepare, for the men shall eat with me at noon, and the man did as Joseph said — Gen 43:16) |
| feared_at_the_door | speech | וַיִּֽירְאוּ הָֽאֲנָשִׁים כִּי הֽוּבְאוּ בֵּית יוֹסֵף (and the men feared, for they were brought to Joseph\'s house — Gen 43:18) |
| peace_given | speech | שָׁלוֹם לָכֶם אַל תִּירָאוּ אֱלֹהֵיכֶם וֵֽאלֹהֵי אֲבִיכֶם… (and he said: peace to you, fear not, your God and the God of your father gave you treasure in your bags, your silver came to me, and he brought Simeon out to them — Gen 43:23) |
| feet_washed | act | וַיִּתֶּן מַיִם וַיִּרְחֲצוּ רַגְלֵיהֶם וַיִּתֵּן מִסְפּוֹא… (and the man brought the men into Joseph\'s house, and he gave water, and they washed their feet, and he gave fodder to their donkeys — Gen 43:24) |
| gift_presented | act | וַיָּבִיאּוּ לוֹ אֶת הַמִּנְחָה אֲשֶׁר בְּיָדָם הַבָּיְתָה (and they made ready the gift against Joseph\'s coming at noon — Gen 43:26) |
| welfare_asked | speech | וַיִּשְׁאַל לָהֶם לְשָׁלוֹם וַיֹּאמֶר הֲשָׁלוֹם אֲבִיכֶם… (and he asked them of their welfare, and said: is your father well, the old man of whom you spoke? is he yet alive? — Gen 43:27) |
| benjamin_seen | act | וַיִּשָּׂא עֵינָיו וַיַּרְא אֶת בִּנְיָמִין אָחִיו בֶּן… (and he lifted his eyes and saw Benjamin his brother, his mother\'s son, and said: is this your youngest brother of whom you spoke to me? and he said: God be gracious to you, my son — Gen 43:29) |
| bread_set | act | וַיִּתְאַפַּק וַיֹּאמֶר שִׂימוּ לָֽחֶם (and he washed his face and went out, and restrained himself, and said: set bread — Gen 43:31) |
| seated_by_birth_order | act | וַיֵּשְׁבוּ לְפָנָיו הַבְּכֹר כִּבְכֹרָתוֹ וְהַצָּעִיר… (and they sat before him, the firstborn according to his birthright and the youngest according to his youth, and the men wondered each at his fellow — Gen 43:33) |
| portions_lifted | act | וַיִּשָּׂא מַשְׂאֹת מֵאֵת פָּנָיו אֲלֵהֶם וַתֵּרֶב מַשְׂאַת… (and he lifted portions from before his face to them, and Benjamin\'s portion was greater than the portions of them all, five hands, and they drank and were merry with him — Gen 43:34) |
| cup_planted | act | וְאֶת גְּבִיעִי גְּבִיעַ הַכֶּסֶף תָּשִׂים בְּפִי… (and he commanded the one over his house, saying: fill the men\'s bags with food … and my cup, the silver cup, you shall put in the mouth of the youngest one\'s bag, and the silver of his grain, and he did according to the word of Joseph — Gen 44:2) |
| theft_denied | speech | חָלִילָה לַעֲבָדֶיךָ מֵעֲשׂוֹת כַּדָּבָר הַזֶּֽה (why does my lord speak according to these words? far be it from your servants to do according to this thing, behold, the silver which we found in the mouth of our bags we brought back to you — Gen 44:7) |
| rash_sentence_offered | speech | אֲשֶׁר יִמָּצֵא אִתּוֹ מֵעֲבָדֶיךָ וָמֵת וְגַם אֲנַחְנוּ… (with whomever of your servants it be found, let him die, and we also will be my lord\'s slaves — Gen 44:9) |
| ruling_softened | speech | אֲשֶׁר יִמָּצֵא אִתּוֹ יִהְיֶה לִּי עָבֶד וְאַתֶּם תִּהְיוּ… (and he said: now also, according to your words, so be it: with whom it is found shall be my slave, and you shall be clean — Gen 44:10) |
| bags_searched | act | וַיְחַפֵּשׂ בַּגָּדוֹל הֵחֵל וּבַקָּטֹן כִּלָּה וַיִּמָּצֵא… (and they hurried, and each man lowered his bag to the earth, and each man opened his bag — Gen 44:12) |
| divination_claimed | speech | וְהוּא נַחֵשׁ יְנַחֵשׁ בּוֹ (is not this that from which my lord drinks, and by which he surely divines? — Gen 44:5) |
| ruling_given | speech | הָאִישׁ אֲשֶׁר נִמְצָא הַגָּבִיעַ בְּיָדוֹ הוּא יִהְיֶה… (and he said: far be it from me to do this, the man in whose hand the cup was found, he shall be my slave, and you, go up in peace to your father — Gen 44:17) |
| judah_pleaded | speech | וַיִּגַּשׁ אֵלָיו יְהוּדָה וַיֹּאמֶר בִּי אֲדֹנִי (and Judah drew near to him and said: please, my lord, let your servant speak a word in my lord\'s ears, and let not your anger burn against your servant, for you are as Pharaoh — Gen 44:18) |
| restraint_failed | act | וְלֹֽא יָכֹל יוֹסֵף לְהִתְאַפֵּק לְכֹל הַנִּצָּבִים עָלָיו (and Joseph could not restrain himself before all who stood by him, and he called: send every man out from me! and no man stood with him when Joseph made himself known to his brothers — Gen 45:1) |
| identity_revealed | speech | אֲנִי יוֹסֵף הַעוֹד אָבִי חָי (and Joseph said to his brothers: I am Joseph! is my father yet alive? and his brothers could not answer him, for they were terrified before him — Gen 45:3) |
| providence_declared | speech | כִּי לְמִֽחְיָה שְׁלָחַנִי אֱלֹהִים לִפְנֵיכֶֽם (do not be grieved … for God sent me before you for the preservation of life — Gen 45:5) |
| descent_urged | speech | מַהֲרוּ וַעֲלוּ אֶל אָבִי (hurry, and go up to my father, and say to him: thus says your son Joseph: God has set me as lord of all Egypt, come down to me, do not stay — Gen 45:9) |
| voice_heard | act | וְהַקֹּל נִשְׁמַע בֵּית פַּרְעֹה לֵאמֹר בָּאוּ אֲחֵי יוֹסֵף (and the voice was heard in Pharaoh\'s house, saying: Joseph\'s brothers have come, and it was good in the eyes of Pharaoh and in the eyes of his servants — Gen 45:16) |
| come_to_me_commanded | speech | וְאֶתְּנָה לָכֶם אֶת טוּב אֶרֶץ מִצְרַיִם וְאִכְלוּ אֶת… (say to your brothers: this do: load your beasts, and go, come to the land of Canaan — Gen 45:18) |
| wagons_given | act | וַיִּתֵּן לָהֶם יוֹסֵף עֲגָלוֹת עַל פִּי פַרְעֹה (and the sons of Israel did so, and Joseph gave them wagons according to the mouth of Pharaoh, and gave them provisions for the way — Gen 45:21) |
| told_joseph_lives | speech | וַיַּגִּדוּ לוֹ לֵאמֹר עוֹד יוֹסֵף חַי (and they told him, saying: Joseph still lives! and that he rules over all the land of Egypt, and his heart went numb, for he did not believe them — Gen 45:26) |
| wagons_seen | act | וַיַּרְא אֶת הָעֲגָלוֹת אֲשֶׁר שָׁלַח יוֹסֵף לָשֵׂאת אֹתוֹ (and they spoke to him all the words of Joseph which he had spoken to them, and he saw the wagons which Joseph had sent to carry him, and the spirit of Jacob their father revived — Gen 45:27) |
| resolved_to_go | speech | רַב עוֹד יוֹסֵף בְּנִי חָי אֵֽלְכָה וְאֶרְאֶנּוּ בְּטֶרֶם… (and Israel said: enough! Joseph my son still lives, I will go and see him before I die — Gen 45:28) |
| night_vision | speech | וַיֹּאמֶר אֱלֹהִים לְיִשְׂרָאֵל בְּמַרְאֹת הַלַּיְלָה (and God said to Israel in the visions of the night, and He said: Jacob, Jacob! and he said: here I am — Gen 46:2) |
| census_listed | act | וְאֵלֶּה שְׁמוֹת בְּנֵֽי יִשְׂרָאֵל הַבָּאִים מִצְרַיְמָה (and these are the names of the sons of Israel who came to Egypt, Jacob and his sons: Jacob\'s firstborn, Reuben — Gen 46:8) |
| judah_sent_ahead | act | וְאֶת יְהוּדָה שָׁלַח לְפָנָיו אֶל יוֹסֵף לְהוֹרֹת לְפָנָיו… (and Judah he sent before him to Joseph, to point the way before him to Goshen, and they came to the land of Goshen — Gen 46:28) |
| let_me_die_said | speech | אָמוּתָה הַפָּעַם אַחֲרֵי רְאוֹתִי אֶת פָּנֶיךָ כִּי… (and Israel said to Joseph: let me die this time, after I have seen your face, that you are yet alive — Gen 46:30) |
| audience_prepared | speech | וַאֲמַרְתֶּם אַנְשֵׁי מִקְנֶה הָיוּ עֲבָדֶיךָ… (I will go up and tell Pharaoh — Gen 46:34) |
| told_pharaoh | speech | וַיָּבֹא יוֹסֵף וַיַּגֵּד לְפַרְעֹה וַיֹּאמֶר אָבִי וְאַחַי (and Joseph came and told Pharaoh, and said: my father and my brothers, with their flocks and their herds and all that is theirs, have come from the land of Canaan, and behold, they are in the land of Goshen — Gen 47:1) |
| five_presented | act | וּמִקְצֵה אֶחָיו לָקַח חֲמִשָּׁה אֲנָשִׁים וַיַּצִּגֵם… (and from the edge of his brothers he took five men, and presented them before Pharaoh — Gen 47:2) |
| work_asked | speech | מַה מַּעֲשֵׂיכֶם וַיֹּאמְרוּ אֶל פַּרְעֹה רֹעֵה צֹאן… (and Pharaoh said to his brothers: what is your work? and they said to Pharaoh: your servants are a shepherd of flocks, both we and our fathers — Gen 47:3) |
| goshen_granted | speech | אֶרֶץ מִצְרַיִם לְפָנֶיךָ הִוא בְּמֵיטַב הָאָרֶץ הוֹשֵׁב… (and Pharaoh said to Joseph, saying: your father and your brothers have come to you, the land of Egypt is before you: in the best of the land settle your father and your brothers, let them dwell in the land of Goshen — Gen 47:6) |
| stood_before_pharaoh | act | וַיָּבֵא יוֹסֵף אֶת יַֽעֲקֹב אָבִיו וַיַּֽעֲמִדֵהוּ לִפְנֵי… (and Joseph brought Jacob his father, and stood him before Pharaoh, and Jacob blessed Pharaoh — Gen 47:7) |
| days_asked | speech | כַּמָּה יְמֵי שְׁנֵי חַיֶּֽיךָ (and Pharaoh said to Jacob: how many are the days of the years of your life? — Gen 47:8) |
| settled | act | וַיּוֹשֵׁב יוֹסֵף אֶת אָבִיו וְאֶת אֶחָיו וַיִּתֵּן לָהֶם… (and Joseph settled his father and his brothers, and gave them a holding in the land of Egypt, in the best of the land, in the land of Rameses, as Pharaoh had commanded — Gen 47:11) |
| sustained | act | וַיְכַלְכֵּל יוֹסֵף אֶת אָבִיו וְאֶת אֶחָיו וְאֵת כָּל… (and Joseph sustained his father, and his brothers, and all his father\'s house, with bread, by the mouth of the little ones — Gen 47:12) |
| silver_gathered | act | וַיְלַקֵּט יוֹסֵף אֶת כָּל הַכֶּסֶף הַנִּמְצָא בְאֶֽרֶץ… (and Joseph gleaned all the silver found in the land of Egypt and in the land of Canaan for the grain which they were buying, and Joseph brought the silver into Pharaoh\'s house — Gen 47:14) |
| livestock_taken_for_bread | act | וַיָּבִיאוּ אֶת מִקְנֵיהֶם אֶל יוֹסֵף וַיִּתֵּן לָהֶם… (give your livestock, and I will give you for your livestock, if the silver is gone — Gen 47:17) |
| second_year_came | act | וַתִּתֹּם הַשָּׁנָה הַהִוא וַיָּבֹאוּ אֵלָיו בַּשָּׁנָה… (and that year ended, and they came to him the second year and said to him: we will not hide from my lord that the silver is spent … there is nothing left before my lord but our bodies and our ground — Gen 47:18) |
| people_moved | act | וְאֶת הָעָם הֶעֱבִיר אֹתוֹ לֶעָרִים (and the people, he moved them to the cities, from one end of the border of Egypt to its other end — Gen 47:21) |
| priests_exempted | act | רַק אַדְמַת הַכֹּהֲנִים לֹא קָנָה (only the ground of the priests he did not buy, for the priests had a statute‑portion from Pharaoh, and they ate their statute‑portion which Pharaoh gave them, therefore they did not sell their ground — Gen 47:22) |
| seed_given | speech | הֵֽא לָכֶם זֶרַע וּזְרַעְתֶּם אֶת הָאֲדָמָֽה (and Joseph said to the people: behold, I have bought you this day and your ground for Pharaoh, here is seed for you, and you shall sow the ground — Gen 47:23) |
| servitude_accepted | speech | הֶחֱיִתָנוּ נִמְצָא חֵן בְּעֵינֵי אֲדֹנִי וְהָיִינוּ… (and they said: you have kept us alive, let us find favor in the eyes of my lord, and we will be servants to Pharaoh — Gen 47:25) |
| fruitful_in_goshen | act | וַיֵּאָחֲזוּ בָהּ וַיִּפְרוּ וַיִּרְבּוּ מְאֹֽד (and Israel dwelt in the land of Egypt, in the land of Goshen, and they took holding in it, and were fruitful, and multiplied greatly — Gen 47:27) |
| embalmed | act | וַיַּחַנְטוּ הָרֹפְאִים אֶת יִשְׂרָאֵֽל (and Joseph commanded his servants the physicians to embalm his father, and the physicians embalmed Israel — Gen 50:2) |
| leave_asked | speech | וְעַתָּה אֶֽעֱלֶה נָּא וְאֶקְבְּרָה אֶת אָבִי וְאָשֽׁוּבָה (and Joseph spoke to the house of Pharaoh, saying: if now I have found favor in your eyes, speak, please, in the ears of Pharaoh — Gen 50:5) |
| leave_granted | speech | עֲלֵה וּקְבֹר אֶת אָבִיךָ כַּאֲשֶׁר הִשְׁבִּיעֶֽךָ (and Pharaoh said: go up and bury your father, as he made you swear — Gen 50:6) |
| feared_joseph | speech | לוּ יִשְׂטְמֵנוּ יוֹסֵף וְהָשֵׁב יָשִׁיב לָנוּ אֵת כָּל… (and Joseph\'s brothers saw that their father was dead, and they said: perhaps Joseph will hate us, and will surely repay us all the evil which we did to him — Gen 50:15) |
| forgiveness_asked | speech | אָנָּא שָׂא נָא פֶּשַׁע אַחֶיךָ וְחַטָּאתָם (and they commanded to Joseph, saying: your father commanded before his death, saying: thus you shall say to Joseph: forgive, please, the transgression of your brothers and their sin, for they did evil to you, and now forgive, please, the transgression of the servants of the God of your father, and Joseph wept as they spoke to him — Gen 50:17) |
| forgave | speech | אַל תִּירָאוּ כִּי הֲתַחַת אֱלֹהִים אָֽנִי (and Joseph said to them: fear not, for am I in God\'s place? — Gen 50:19) |
| grandsons_seen | act | וַיַּרְא יוֹסֵף לְאֶפְרַיִם בְּנֵי שִׁלֵּשִׁים (and Joseph saw Ephraim\'s sons of the third generation, also the sons of Machir son of Manasseh were born on Joseph\'s knees — Gen 50:23) |
| visitation_promised | speech | וֵֽאלֹהִים פָּקֹד יִפְקֹד אֶתְכֶם וְהֶעֱלָה אֶתְכֶם מִן… (and Joseph said to his brothers: I die, and God will surely visit you, and bring you up from this land to the land which He swore to Abraham, to Isaac and to Jacob — Gen 50:24) |
| blasphemed_the_name | act | וַיִּקֹּב בֶּן הָֽאִשָּׁה הַיִּשְׂרְאֵלִית אֶת הַשֵּׁם… (and the son of the Israelite woman pronounced the Name and cursed — Lev 24:11; Onkelos: clearly pronounced the Name and provoked) |
| placed_in_custody | act | וַיַּנִּיחֻהוּ בַּמִּשְׁמָר לִפְרֹשׁ לָהֶם עַל פִּי יְהוָֽה (and they placed him in the guard, to be declared to them by the mouth of the LORD — Lev 24:12; Onkelos: bound him in the guardhouse until his penalty would be explained through the word of the LORD) |
| sentence_declared | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה לֵּאמֹֽר (and the LORD spoke to Moses saying — Lev 24:13) |
| stoned_as_commanded | act | וַיּוֹצִיאוּ אֶת הַֽמְקַלֵּל אֶל מִחוּץ לַֽמַּחֲנֶה… (and they brought out the curser outside the camp and stoned him with stone — Lev 24:23) |
| passover_kept | act | וַיַּעֲשׂוּ אֶת הַפֶּסַח בָּרִאשׁוֹן בְּאַרְבָּעָה עָשָׂר… (and they kept the Passover in the first [month], on the fourteenth day of the month — Num 9:5; Onkelos: in Nisan) |
| unclean_at_the_passover | act | אֲנָשִׁים אֲשֶׁר הָיוּ טְמֵאִים לְנֶפֶשׁ אָדָם (men who were unclean by a human corpse — Num 9:6) |
| stood_to_hear | speech | עִמְדוּ וְאֶשְׁמְעָה מַה יְצַוֶּה יְהוָה לָכֶֽם (stand, and I will hear what the LORD will command concerning you — Num 9:8; Onkelos: wait) |
| statute_declared | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה לֵּאמֹֽר (and the LORD spoke to Moses saying — Num 9:9) |
| missed_the_first_passover | case | אִישׁ אִישׁ כִּי יִהְיֶֽה טָמֵא לָנֶפֶשׁ אוֹ בְדֶרֶךְ… (any man who is unclean by a corpse or on a distant way — Num 9:10) |
| converted_between_the_passovers | case | וְכִֽי יָגוּר אִתְּכֶם גֵּר וְעָשָֽׂה פֶסַח לַֽיהוָה (and if a proselyte sojourns with you and keeps a Passover to the LORD — Num 9:14; Onkelos: if he becomes a proselyte) |
| second_passover_kept | case | בַּחֹדֶשׁ הַשֵּׁנִי בְּאַרְבָּעָה עָשָׂר יוֹם בֵּין… (in the second month, on the fourteenth day, between the evenings they shall keep it — Num 9:11) |
| gathered_wood_on_the_sabbath | act | וַֽיִּמְצְאוּ אִישׁ מְקֹשֵׁשׁ עֵצִים בְּיוֹם הַשַּׁבָּֽת (and they found a man gathering wood on the Sabbath day — Num 15:32; Onkelos: collecting wood) |
| forewarned_before_the_act | case | הַמֹּצְאִים אֹתוֹ מְקֹשֵׁשׁ עֵצִים (those who found him gathering wood — Num 15:33; the Sifrei: they warned him, specifying his labor) |
| stoning_carried_out | case | וַיִּרְגְּמוּ אֹתוֹ בָּאֲבָנִים וַיָּמֹת (and they stoned him with stones, and he died — Num 15:36; Onkelos: and he died) |
| daughters_approached | act | וַתִּקְרַבְנָה בְּנוֹת צְלָפְחָד (and the daughters of Zelophehad drew near — Num 27:1) |
| judgment_brought_near | act | וַיַּקְרֵב מֹשֶׁה אֶת מִשְׁפָּטָן לִפְנֵי יְהוָֽה (and Moses brought their judgment near before the LORD — Num 27:5) |
| tribes_approached | act | וַֽיִּקְרְבוּ רָאשֵׁי הָֽאָבוֹת (and the heads of the fathers drew near — Num 36:1) |
| command_relayed | speech | וַיְצַו מֹשֶׁה אֶת בְּנֵי יִשְׂרָאֵל עַל פִּי יְהוָה לֵאמֹר (and Moses commanded the children of Israel by the mouth of the LORD, saying — Num 36:5) |
| daughters_married | act | וַתִּהְיֶינָה מַחְלָה תִרְצָה וְחָגְלָה וּמִלְכָּה וְנֹעָה… (and Mahlah, Tirzah, Hoglah, Milcah and Noah the daughters of Zelophehad were wives to the sons of their uncles — Num 36:11) |
| estate_claimed | case | אִישׁ כִּֽי יָמוּת וּבֵן אֵין לוֹ וְהַֽעֲבַרְתֶּם אֶת… (if a man dies and has no son, you shall pass his inheritance to his daughter — Num 27:8) |
| estate_divided | case | נָתֹן תִּתֵּן לָהֶם אֲחֻזַּת נַחֲלָה בְּתוֹךְ אֲחֵי אֲבִיהֶם (given shall be given to them a holding of inheritance among their father's brothers — Num 27:7) |
| inheritance_crossed_tribes | case | וְהָיוּ לְאֶחָד מִבְּנֵי שִׁבְטֵי בְנֵֽי יִשְׂרָאֵל… (and if they become wives to one of the sons of the tribes of the children of Israel, their inheritance shall be diminished from our fathers' inheritance — Num 36:3) |
| levirate_claimed | case | כִּֽי יֵשְׁבוּ אַחִים יַחְדָּו וּמֵת אַחַד מֵהֶם וּבֵן… (if brothers dwell together and one of them dies and has no son — Deut 25:5) |
| census_commanded | speech | שְׂאוּ אֶת רֹאשׁ כָּל עֲדַת בְּנֵֽי יִשְׂרָאֵל… (lift the head of all the congregation of the children of Israel… every male by their skulls — Num 1:2) |
| census_taken | act | כַּאֲשֶׁר צִוָּה יְהוָה אֶת מֹשֶׁה וַֽיִּפְקְדֵם… (as the LORD commanded Moses, and he counted them in the wilderness of Sinai — Num 1:19) |
| levites_exempted | speech | אַךְ אֶת מַטֵּה לֵוִי לֹא תִפְקֹד וְאֶת רֹאשָׁם לֹא תִשָּׂא… (only the tribe of Levi you shall not count… — Num 1:49) |
| camp_commanded | speech | אִישׁ עַל דִּגְלוֹ בְאֹתֹת לְבֵית אֲבֹתָם יַחֲנוּ בְּנֵי… (each man by his banner with the signs of their fathers' house shall the children of Israel camp; at a distance round about the tent of meeting they shall camp — Num 2:2) |
| camp_arrayed | act | וַֽיַּעֲשׂוּ בְּנֵי יִשְׂרָאֵל כְּכֹל אֲשֶׁר צִוָּה יְהוָה… (and the children of Israel did according to all that the LORD commanded Moses: so they camped by their banners and so they journeyed, each by his families, by his fathers' house — Num 2:34) |
| levites_given | speech | הַקְרֵב אֶת מַטֵּה לֵוִי וְֽהַעֲמַדְתָּ אֹתוֹ לִפְנֵי… (bring near the tribe of Levi and stand it before Aaron the priest, and they shall serve him — Num 3:6) |
| levite_count_commanded | speech | פְּקֹד אֶת בְּנֵי לֵוִי לְבֵית אֲבֹתָם לְמִשְׁפְּחֹתָם כָּל… (count the sons of Levi by their fathers' houses, by their families; every male from a month old and upward you shall count them — Num 3:15) |
| levites_counted | act | וַיִּפְקֹד אֹתָם מֹשֶׁה עַל פִּי יְהוָה כַּאֲשֶׁר צֻוָּֽה (and Moses counted them by the mouth of the LORD, as he was commanded — Num 3:16) |
| firstborn_count_commanded | speech | פְּקֹד כָּל בְּכֹר זָכָר לִבְנֵי יִשְׂרָאֵל מִבֶּן חֹדֶשׁ… (count every firstborn male of the children of Israel from a month old and upward, and lift the number of their names — Num 3:40) |
| firstborn_counted | act | וַיִּפְקֹד מֹשֶׁה כַּאֲשֶׁר צִוָּה יְהוָה אֹתוֹ אֶֽת כָּל… (and Moses counted, as the LORD commanded him, every firstborn among the children of Israel — Num 3:42) |
| redemption_commanded | speech | וְאֵת פְּדוּיֵי הַשְּׁלֹשָׁה וְהַשִּׁבְעִים וְהַמָּאתָיִם… (and the redemption of the three and the seventy and the two hundred who exceed the Levites of the firstborn of the children of Israel — Num 3:46) |
| firstborn_redeemed | act | מֵאֵת בְּכוֹר בְּנֵי יִשְׂרָאֵל לָקַח אֶת הַכָּסֶף… (from the firstborn of the children of Israel he took the money: five and sixty and three hundred and a thousand by the shekel of the sanctuary — Num 3:50) |
| kohath_service_commanded | speech | מִבֶּן שְׁלֹשִׁים שָׁנָה וָמַעְלָה וְעַד בֶּן חֲמִשִּׁים… (from thirty years old and upward until fifty years old, everyone who comes to the host to do work in the tent of meeting — Num 4:3) |
| stranger_approached | case | וְהַזָּר הַקָּרֵב יוּמָֽת (and the stranger who approaches shall be put to death — Num 3:10) |
| levite_service_case | case | מִבֶּן שְׁלֹשִׁים שָׁנָה וָמַעְלָה וְעַד בֶּן חֲמִשִּׁים… (from thirty years old and upward until fifty years old — Num 4:3) |
| firstborn_redemption_case | case | וְלָקַחְתָּ חֲמֵשֶׁת חֲמֵשֶׁת שְׁקָלִים לַגֻּלְגֹּלֶת (you shall take five, five shekels per skull — Num 3:47) |
| gershon_service_commanded | speech | נָשֹׂא אֶת רֹאשׁ בְּנֵי גֵרְשׁוֹן גַּם הֵם לְבֵית אֲבֹתָם… (lift the head of the sons of Gershon, them also — Num 4:22) |
| merari_service_commanded | speech | בְּנֵי מְרָרִי לְמִשְׁפְּחֹתָם לְבֵית אֲבֹתָם תִּפְקֹד… (the sons of Merari… you shall count them — Num 4:29) |
| levites_work_counted | act | וַיִּפְקֹד מֹשֶׁה וְאַהֲרֹן וּנְשִׂיאֵי הָעֵדָה אֶת בְּנֵי… (and Moses and Aaron and the princes of the congregation counted the sons of the Kohathite — Num 4:34) |
| send_out_commanded | speech | צַו אֶת בְּנֵי יִשְׂרָאֵל וִֽישַׁלְּחוּ מִן הַֽמַּחֲנֶה… (command the children of Israel that they send out of the camp every leper and every zav and everyone unclean by a corpse — Num 5:2) |
| unclean_sent_out | act | וַיַּֽעֲשׂוּ כֵן בְּנֵי יִשְׂרָאֵל וַיְשַׁלְּחוּ אוֹתָם אֶל… (and the children of Israel did so, and sent them out, outside the camp — Num 5:4) |
| wagons_brought | act | וַיַּקְרִיבוּ נְשִׂיאֵי יִשְׂרָאֵל רָאשֵׁי בֵּית אֲבֹתָם… (and the princes of Israel… they who stood over the counted, brought near — Num 7:2) |
| wagons_accepted_commanded | speech | קַח מֵֽאִתָּם וְהָיוּ לַעֲבֹד אֶת עֲבֹדַת אֹהֶל מוֹעֵד… (take from them, and they shall be for the service of the tent of meeting, and you shall give them to the Levites, each according to his service — Num 7:5) |
| wagons_assigned | act | וַיִּקַּח מֹשֶׁה אֶת הָעֲגָלֹת וְאֶת הַבָּקָר וַיִּתֵּן… (and Moses took the wagons and the oxen and gave them to the Levites — Num 7:6) |
| dedication_brought | act | וַיַּקְרִיבוּ הַנְּשִׂאִים אֵת חֲנֻכַּת הַמִּזְבֵּחַ… (and the princes brought near the dedication of the altar on the day it was anointed — Num 7:10) |
| dedication_order_commanded | speech | נָשִׂיא אֶחָד לַיּוֹם נָשִׂיא אֶחָד לַיּוֹם יַקְרִיבוּ אֶת… (one prince per day, one prince per day, they shall bring near their offering for the dedication of the altar — Num 7:11) |
| voice_heard_from_the_ark | act | וּבְבֹא מֹשֶׁה אֶל אֹהֶל מוֹעֵד לְדַבֵּר אִתּוֹ וַיִּשְׁמַע… (and when Moses came into the tent of meeting to speak with Him, he heard the Voice speaking itself to him from above the ark‑cover… from between the two cherubim — Num 7:89) |
| send_out_case | case | וִֽישַׁלְּחוּ מִן הַֽמַּחֲנֶה כָּל צָרוּעַ וְכָל זָב וְכֹל… (that they send out of the camp every leper and every zav and everyone unclean by a corpse — Num 5:2) |
| theft_confessed_case | case | וְהִתְוַדּוּ אֶֽת חַטָּאתָם אֲשֶׁר עָשׂוּ וְהֵשִׁיב אֶת… (and they shall confess their sin which they did, and he shall return his guilt at its head and add its fifth to it, and give it to him against whom he was guilty — Num 5:7) |
| gifts_case | case | וְאִישׁ אֶת קֳדָשָׁיו לוֹ יִהְיוּ אִישׁ אֲשֶׁר יִתֵּן… (and every man's hallowed things shall be his; what a man gives the priest, his it shall be — Num 5:10) |
| sotah_case | case | אִישׁ אִישׁ כִּֽי תִשְׂטֶה אִשְׁתּוֹ וּמָעֲלָה בוֹ מָֽעַל (any man whose wife goes aside and commits a trespass against him — Num 5:12) |
| nazirite_case | case | כִּי יַפְלִא לִנְדֹּר נֶדֶר נָזִיר לְהַזִּיר לַֽיהוָֽה (when a man or woman shall clearly utter a vow, the vow of a nazirite, to separate himself to the LORD — Num 6:2) |
| blessing_case | case | כֹּה תְבָרֲכוּ אֶת בְּנֵי יִשְׂרָאֵל אָמוֹר לָהֶֽם (thus shall you bless the children of Israel; say to them — Num 6:23) |
| dedication_case | case | וְקָרְבָּנוֹ קַֽעֲרַת כֶּסֶף אַחַת (and his offering: one silver dish — Num 7:13) |
| work_count_case | case | מִבֶּן שְׁלֹשִׁים שָׁנָה וָמַעְלָה וְעַד בֶּן חֲמִשִּׁים… (from thirty years old and upward until fifty… the service of service and the service of burden in the tent of meeting — Num 4:47) |
| lamps_commanded | speech | דַּבֵּר אֶֽל אַהֲרֹן וְאָמַרְתָּ אֵלָיו בְּהַעֲלֹֽתְךָ אֶת… (speak to Aaron and say to him: when you raise the lamps, toward the face of the lampstand shall the seven lamps give light — Num 8:2) |
| levites_purification_commanded | speech | קַח אֶת הַלְוִיִּם מִתּוֹךְ בְּנֵי יִשְׂרָאֵל וְטִהַרְתָּ… (take the Levites from among the children of Israel and purify them — Num 8:6) |
| levites_purified_and_given | act | וַיִּֽתְחַטְּאוּ הַלְוִיִּם וַֽיְכַבְּסוּ בִּגְדֵיהֶם… (and the Levites purified themselves and washed their garments, and Aaron waved them as a wave offering before the LORD and made atonement for them to purify them — Num 8:21) |
| levite_age_rule | statute | זֹאת אֲשֶׁר לַלְוִיִּם מִבֶּן חָמֵשׁ וְעֶשְׂרִים שָׁנָה… (this is what belongs to the Levites: from twenty‑five years old and upward he shall come to host the host in the service of the tent of meeting — Num 8:24) |
| trumpets_commanded | speech | עֲשֵׂה לְךָ שְׁתֵּי חֲצֽוֹצְרֹת כֶּסֶף מִקְשָׁה תַּעֲשֶׂה… (make for yourself two trumpets of silver, of beaten work you shall make them, and they shall be for you for the calling of the congregation and for the journeying of the camps — Num 10:2) |
| march_in_order | act | וַיִּסַּע דֶּגֶל מַחֲנֵה בְנֵֽי יְהוּדָה בָּרִאשֹׁנָה… (and the standard of the camp of the children of Judah journeyed first by their hosts, and over its host was Nahshon son of Amminadab — Num 10:14) |
| hobab_asked | speech | וַיֹּאמֶר מֹשֶׁה לְחֹבָב בֶּן רְעוּאֵל הַמִּדְיָנִי חֹתֵן… (and Moses said to Hobab son of Reuel the Midianite, Moses' father‑in‑law: we are journeying to the place of which the LORD said, I will give it to you; come with us and we will do you good, for the LORD has spoken good concerning Israel — Num 10:29) |
| ark_journeyed | act | וַיִּסְעוּ מֵהַר יְהוָה דֶּרֶךְ שְׁלֹשֶׁת יָמִים וַאֲרוֹן… (and they journeyed from the mountain of the LORD three days' journey, and the ark of the covenant of the LORD journeyed before them three days' journey to spy out for them a resting place — Num 10:33) |
| fire_of_the_lord_burned | act | וַתִּבְעַר בָּם אֵשׁ יְהוָה וַתֹּאכַל בִּקְצֵה הַֽמַּחֲנֶֽה (and the fire of the LORD burned among them and consumed at the edge of the camp — Num 11:1) |
| lust_and_weeping | act | וְהָֽאסַפְסֻף אֲשֶׁר בְּקִרְבּוֹ הִתְאַוּוּ תַּאֲוָה… (and the rabble that was among them lusted a lust, and the children of Israel also wept again and said: who shall give us flesh to eat? — Num 11:4) |
| elders_commanded | speech | אֶסְפָה לִּי שִׁבְעִים אִישׁ מִזִּקְנֵי יִשְׂרָאֵל אֲשֶׁר… (gather to Me seventy men of the elders of Israel whom you know to be the elders of the people and its officers, and take them to the tent of meeting and let them stand there with you — Num 11:16) |
| elders_prophesied | act | וַיֵּרֶד יְהוָה בֶּעָנָן וַיְדַבֵּר אֵלָיו וַיָּאצֶל מִן… (and the LORD came down in the cloud and spoke to him, and set apart of the spirit that was on him and gave it to the seventy men, the elders; and it was, when the spirit rested on them, they prophesied, and did not continue — Num 11:25) |
| quail_and_plague | act | וְרוּחַ נָסַע מֵאֵת יְהוָה וַיָּגָז שַׂלְוִים מִן הַיָּם… (and a wind went out from the LORD and brought quail from the sea and let them fall by the camp, about a day's journey on this side and a day's journey on that side round about the camp, and about two cubits above the face of the earth — Num 11:31) |
| miriam_spoke | speech | וַתְּדַבֵּר מִרְיָם וְאַהֲרֹן בְּמֹשֶׁה עַל אֹדוֹת… (and Miriam spoke, and Aaron, against Moses because of the Cushite woman whom he had taken, for he had taken a Cushite woman — Num 12:1) |
| miriam_stricken_and_shut_out | act | וְהֶעָנָן סָר מֵעַל הָאֹהֶל וְהִנֵּה מִרְיָם מְצֹרַעַת… (and the cloud departed from over the tent, and behold Miriam was leprous as snow; and Aaron turned to Miriam, and behold, leprous — Num 12:10) |
| paran_reached | act | וְאַחַר נָסְעוּ הָעָם מֵחֲצֵרוֹת וַֽיַּחֲנוּ בְּמִדְבַּר… (and afterward the people journeyed from Hazeroth and encamped in the wilderness of Paran — Num 12:16) |
| lamps_case | case | אֶֽל אַהֲרֹן וְאָמַרְתָּ אֵלָיו בְּהַעֲלֹֽתְךָ אֶת הַנֵּרֹת… (toward the face of the lampstand shall the seven lamps give light — Num 8:2) |
| levite_rite_case | case | מִבֶּן חָמֵשׁ וְעֶשְׂרִים שָׁנָה וָמַעְלָה (from twenty‑five years old and upward — Num 8:24) |
| trumpet_case | case | וּתְקַעְתֶּם תְּרוּעָה וְנָֽסְעוּ הַֽמַּחֲנוֹת הַחֹנִים… (and you shall blow a teruah, and the camps that encamp eastward shall journey — Num 10:5) |
| march_case | case | אֵלֶּה מַסְעֵי בְנֵֽי יִשְׂרָאֵל לְצִבְאֹתָם וַיִּסָּֽעוּ (these are the journeys of the children of Israel by their hosts, and they journeyed — Num 10:28) |
| elders_case | case | אֶסְפָה לִּי שִׁבְעִים אִישׁ מִזִּקְנֵי יִשְׂרָאֵל (gather to Me seventy men of the elders of Israel — Num 11:16) |
| quail_case | case | וַיַּךְ יְהוָה בָּעָם מַכָּה רַבָּה מְאֹֽד (and the LORD struck the people with a very great blow — Num 11:33) |
| miriam_case | case | הֲלֹא תִכָּלֵם שִׁבְעַת יָמִים תִּסָּגֵר שִׁבְעַת יָמִים… (would she not be ashamed seven days? let her be shut out of the camp seven days — Num 12:14) |
| spies_commanded | speech | שְׁלַח לְךָ אֲנָשִׁים וְיָתֻרוּ אֶת אֶרֶץ כְּנַעַן אֲשֶׁר… (send for yourself men that they may spy out the land of Canaan which I give to the children of Israel; one man, one man for his fathers' tribe you shall send, every one a prince among them — Num 13:2) |
| spies_sent | act | וַיִּשְׁלַח אֹתָם מֹשֶׁה מִמִּדְבַּר פָּארָן עַל פִּי… (and Moses sent them from the wilderness of Paran by the mouth of the LORD, all of them men, heads of the children of Israel — Num 13:3) |
| spies_instructed | speech | וַיֹּאמֶר אֲלֵהֶם עֲלוּ זֶה בַּנֶּגֶב וַעֲלִיתֶם אֶת הָהָֽר (and he said to them: go up this way by the south and go up into the mountain — Num 13:17) |
| spies_went_up | act | וַֽיַּעֲלוּ וַיָּתֻרוּ אֶת הָאָרֶץ מִמִּדְבַּר צִן עַד… (and they went up and spied out the land from the wilderness of Zin to Rehob, to the entrance of Hamath — Num 13:21) |
| spies_returned | act | וַיָּשֻׁבוּ מִתּוּר הָאָרֶץ מִקֵּץ אַרְבָּעִים יֽוֹם (and they returned from spying out the land at the end of forty days — Num 13:25) |
| caleb_hushed_the_people | speech | וַיַּהַס כָּלֵב אֶת הָעָם אֶל מֹשֶׁה וַיֹּאמֶר עָלֹה… (and Caleb hushed the people toward Moses and said: we shall surely go up and possess it, for we can surely prevail over it — Num 13:30) |
| evil_report_spread | speech | וְהָאֲנָשִׁים אֲשֶׁר עָלוּ עִמּוֹ אָֽמְרוּ לֹא נוּכַל… (but the men who went up with him said: we are not able to go up against the people, for they are stronger than us — Num 13:31) |
| congregation_wept | act | וַתִּשָּׂא כָּל הָעֵדָה וַֽיִּתְּנוּ אֶת קוֹלָם וַיִּבְכּוּ… (and all the congregation lifted up and gave their voice, and the people wept that night — Num 14:1) |
| joshua_and_caleb_pleaded | speech | וַיִּפֹּל מֹשֶׁה וְאַהֲרֹן עַל פְּנֵיהֶם לִפְנֵי כָּל קְהַל… (and Moses and Aaron fell on their faces before all the assembly of the congregation of the children of Israel — Num 14:5) |
| glory_appeared_at_the_threat | act | וַיֹּֽאמְרוּ כָּל הָעֵדָה לִרְגּוֹם אֹתָם בָּאֲבָנִים… (and all the congregation said to stone them with stones; and the glory of the LORD appeared in the tent of meeting to all the children of Israel — Num 14:10) |
| moses_pleaded_on_the_attributes | speech | וַיֹּאמֶר יְהוָה אֶל מֹשֶׁה עַד אָנָה יְנַאֲצֻנִי הָעָם… (and the LORD said to Moses: how long will this people scorn Me, and how long will they not believe in Me, for all the signs which I have done among them — Num 14:11) |
| pardoned_and_decreed | speech | וַיֹּאמֶר יְהוָה סָלַחְתִּי כִּדְבָרֶֽךָ (and the LORD said: I have pardoned according to your word — Num 14:20) |
| decree_declared | speech | אֱמֹר אֲלֵהֶם חַי אָנִי נְאֻם יְהוָה אִם לֹא כַּאֲשֶׁר… (say to them: as I live, says the LORD, surely as you have spoken in My ears, so I will do to you — Num 14:28) |
| ten_spies_died_by_plague | act | וַיָּמֻתוּ הָֽאֲנָשִׁים מוֹצִאֵי דִבַּת הָאָרֶץ רָעָה… (and the men who brought out the evil report of the land died by the plague before the LORD — Num 14:37) |
| presumed_to_go_up | act | וַיַּשְׁכִּמוּ בַבֹּקֶר וַיַּֽעֲלוּ אֶל רֹאשׁ הָהָר לֵאמֹר… (and they rose early in the morning and went up to the top of the mountain, saying: here we are, and we will go up to the place which the LORD said, for we have sinned — Num 14:40) |
| smitten_to_hormah | act | וַיֵּרֶד הָעֲמָלֵקִי וְהַֽכְּנַעֲנִי הַיֹּשֵׁב בָּהָר… (and the Amalekite and the Canaanite who dwelt in that mountain came down and smote them and beat them down to Hormah — Num 14:45) |
| spies_case | case | שְׁלַח לְךָ אֲנָשִׁים וְיָתֻרוּ אֶת אֶרֶץ כְּנַעַן (send for yourself men that they may spy out the land of Canaan — Num 13:2) |
| decree_case | case | בַּמִּדְבָּר הַזֶּה יִפְּלוּ פִגְרֵיכֶם וְכָל פְּקֻדֵיכֶם… (in this wilderness your carcasses shall fall, and all your counted by all your number, from twenty years old and upward — Num 14:29) |
| libation_case | case | וְיַיִן לַנֶּסֶךְ רְבִיעִית הַהִין תַּעֲשֶׂה עַל הָעֹלָה… (and wine for the libation, a quarter of the hin, you shall make with the burnt offering or for the sacrifice, for the one lamb — Num 15:5) |
| stranger_case | case | הַקָּהָל חֻקָּה אַחַת לָכֶם וְלַגֵּר הַגָּר חֻקַּת עוֹלָם… (as for the assembly, one statute for you and for the stranger who sojourns, an everlasting statute throughout your generations: as you are, so shall the stranger be before the LORD — Num 15:15) |
| challah_case | case | רֵאשִׁית עֲרִסֹתֵכֶם חַלָּה תָּרִימוּ תְרוּמָה כִּתְרוּמַת… (of the first of your dough you shall lift a cake as a terumah; as the terumah of the threshing floor, so shall you lift it — Num 15:20) |
| error_case | case | וְהָיָה אִם מֵעֵינֵי הָעֵדָה נֶעֶשְׂתָה לִשְׁגָגָה וְעָשׂוּ… (and it shall be, if it was done unwittingly, hidden from the eyes of the congregation, all the congregation shall offer one young bull for a burnt offering, for a pleasing aroma to the LORD, with its meal offering and its libation according to the ordinance, and one he‑goat for a sin offering — Num 15:24) |
| high_hand_case | case | וְהַנֶּפֶשׁ אֲשֶֽׁר תַּעֲשֶׂה בְּיָד רָמָה מִן הָֽאֶזְרָח… (and the soul that acts with a high hand, whether native‑born or stranger, blasphemes the LORD; and that soul shall be cut off from among its people — Num 15:30) |
| korach_gathered_against | speech | וַיִּקַּח קֹרַח בֶּן יִצְהָר בֶּן קְהָת בֶּן לֵוִי וְדָתָן… (and Korach took… and Dathan and Abiram sons of Eliab and On son of Peleth, sons of Reuben — Num 16:1) |
| moses_set_the_test | speech | וַיִּשְׁמַע מֹשֶׁה וַיִּפֹּל עַל פָּנָֽיו (and Moses heard and fell on his face — Num 16:4) |
| levites_rebuked | speech | וַיֹּאמֶר מֹשֶׁה אֶל קֹרַח שִׁמְעוּ נָא בְּנֵי לֵוִֽי (and Moses said to Korach: hear now, sons of Levi — Num 16:8) |
| dathan_and_abiram_refused | speech | וַיִּשְׁלַח מֹשֶׁה לִקְרֹא לְדָתָן וְלַאֲבִירָם בְּנֵי… (and Moses sent to call Dathan and Abiram sons of Eliab, and they said: we will not go up — Num 16:12) |
| moses_swore | speech | וַיִּחַר לְמֹשֶׁה מְאֹד וַיֹּאמֶר אֶל יְהוָה אַל תֵּפֶן אֶל… (and it was hot to Moses, very, and he said to the LORD: do not turn to their offering; not one ass have I taken from them — Num 16:15) |
| censers_commanded | speech | וַיֹּאמֶר מֹשֶׁה אֶל קֹרַח אַתָּה וְכָל עֲדָתְךָ הֱיוּ… (and Moses said to Korach: you and all your congregation, be before the LORD, you and they and Aaron, tomorrow — Num 16:16) |
| censers_offered_at_the_tent | act | וַיִּקְחוּ אִישׁ מַחְתָּתוֹ וַיִּתְּנוּ עֲלֵיהֶם אֵשׁ… (and they took each his censer and put fire on them and put incense on them, and they stood at the entrance of the tent of meeting — Num 16:18) |
| separation_commanded | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה וְאֶֽל אַהֲרֹן לֵאמֹֽר (and the LORD spoke to Moses and to Aaron saying: separate yourselves from among this congregation and I will consume them in a moment — Num 16:20) |
| moses_and_aaron_pleaded | speech | וַיִּפְּלוּ עַל פְּנֵיהֶם וַיֹּאמְרוּ אֵל אֱלֹהֵי הָרוּחֹת… (and they fell on their faces and said: O God, God of the spirits of all flesh, shall one man sin and You be wroth with all the congregation — Num 16:22) |
| get_up_commanded | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה לֵּאמֹֽר (and the LORD spoke to Moses saying: speak to the congregation saying: get up from around the dwelling of Korach, Dathan and Abiram — Num 16:23) |
| congregation_withdrew | act | וַיָּקָם מֹשֶׁה וַיֵּלֶךְ אֶל דָּתָן וַאֲבִירָם וַיֵּלְכוּ… (and Moses rose and went to Dathan and Abiram, and the elders of Israel went after him — Num 16:25) |
| creation_test_declared | speech | וַיֹּאמֶר מֹשֶׁה בְּזֹאת תֵּֽדְעוּן כִּֽי יְהוָה שְׁלָחַנִי… (and Moses said: by this you shall know that the LORD has sent me to do all these deeds, for it is not from my own heart — Num 16:28) |
| earth_swallowed | act | וַיְהִי כְּכַלֹּתוֹ לְדַבֵּר אֵת כָּל הַדְּבָרִים הָאֵלֶּה… (and it was, as he finished speaking all these words, the ground under them split — Num 16:31) |
| fire_consumed_the_two_hundred_fifty | act | וְאֵשׁ יָצְאָה מֵאֵת יְהוָה וַתֹּאכַל אֵת הַחֲמִשִּׁים… (and fire went out from with the LORD and consumed the two hundred and fifty men who offered the incense — Num 16:35) |
| censers_beaten_into_plates | act | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה לֵּאמֹֽר (and the LORD spoke to Moses saying — Num 17:1) |
| congregation_murmured_you_killed | act | וַיִּלֹּנוּ כָּל עֲדַת בְּנֵֽי יִשְׂרָאֵל מִֽמָּחֳרָת עַל… (and all the congregation of the children of Israel murmured on the morrow against Moses and against Aaron saying: you have killed the people of the LORD — Num 17:6) |
| plague_begun_and_stayed | act | וַיָּבֹא מֹשֶׁה וְאַהֲרֹן אֶל פְּנֵי אֹהֶל מוֹעֵֽד (and Moses and Aaron came before the tent of meeting — Num 17:8) |
| staffs_commanded | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה לֵּאמֹֽר (and the LORD spoke to Moses saying — Num 17:16) |
| staffs_laid_and_budded | act | וַיְדַבֵּר מֹשֶׁה אֶל בְּנֵי יִשְׂרָאֵל וַיִּתְּנוּ אֵלָיו… (and Moses spoke to the children of Israel, and all their princes gave him a staff for one prince, a staff for one prince — Num 17:21) |
| aarons_staff_kept | act | וַיֹּאמֶר יְהוָה אֶל מֹשֶׁה הָשֵׁב אֶת מַטֵּה אַהֲרֹן… (and the LORD said to Moses: return Aaron's staff before the testimony for a keeping, for a sign to the sons of rebellion — Num 17:25) |
| congregation_despaired | speech | וַיֹּֽאמְרוּ בְּנֵי יִשְׂרָאֵל אֶל מֹשֶׁה לֵאמֹר הֵן… (and the children of Israel said to Moses saying: behold, we expire, we perish, all of us perish — Num 17:27) |
| watch_given_to_aaron | speech | וַיֹּאמֶר יְהוָה אֶֽל אַהֲרֹן אַתָּה וּבָנֶיךָ וּבֵית… (and the LORD said to Aaron: you and your sons and your father's house with you shall bear the iniquity of the sanctuary — Num 18:1) |
| gifts_granted | speech | וַיְדַבֵּר יְהוָה אֶֽל אַהֲרֹן וַאֲנִי הִנֵּה נָתַתִּֽי… (and the LORD spoke to Aaron: and I, behold, I have given you the watch of My terumot — Num 18:8) |
| portion_declared | speech | וַיֹּאמֶר יְהוָה אֶֽל אַהֲרֹן בְּאַרְצָם לֹא תִנְחָל… (and the LORD said to Aaron: in their land you shall not inherit, and you shall have no portion among them; I am your portion and your inheritance — Num 18:20) |
| tithe_of_the_tithe_commanded | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה לֵּאמֹֽר (and the LORD spoke to Moses saying: and to the Levites you shall speak and say to them — Num 18:25) |
| korach_case | case | וַתִּפְתַּח הָאָרֶץ אֶת פִּיהָ וַתִּבְלַע אֹתָם וְאֶת… (and the earth opened its mouth and swallowed them and their houses and every person who belonged to Korach and all the property — Num 16:32) |
| plague_staff_case | case | וַיִּקַּח אַהֲרֹן כַּאֲשֶׁר דִּבֶּר מֹשֶׁה וַיָּרָץ אֶל… (and Aaron took as Moses spoke and ran into the midst of the assembly, and behold the plague had begun among the people, and he put the incense and atoned for the people — Num 17:12) |
| watch_case | case | וְאַתָּה וּבָנֶיךָ אִתְּךָ תִּשְׁמְרוּ אֶת כְּהֻנַּתְכֶם… (and you and your sons with you shall keep your priesthood for every matter of the altar and within the veil, and you shall serve; a service of gift I give your priesthood; and the stranger who comes near shall be put to death — Num 18:7) |
| stranger_service_case | case | וְנִלְווּ עָלֶיךָ וְשָֽׁמְרוּ אֶת מִשְׁמֶרֶת אֹהֶל מוֹעֵד… (and they shall be joined to you and keep the watch of the tent of meeting for all the service of the tent, and a stranger shall not come near to you — Num 18:4) |
| priestly_gifts_case | case | וּפְדוּיָו מִבֶּן חֹדֶשׁ תִּפְדֶּה בְּעֶרְכְּךָ כֶּסֶף… (and its redemption from a month old you shall redeem, by your valuation, five shekels of silver by the shekel of the sanctuary — it is twenty gerah — Num 18:16) |
| tithe_case | case | וְאֶל הַלְוִיִּם תְּדַבֵּר וְאָמַרְתָּ אֲלֵהֶם כִּֽי… (and to the Levites you shall speak and say to them: when you take from the children of Israel the tithe which I have given you from them for your inheritance, you shall lift from it a terumah of the LORD, a tithe from the tithe — Num 18:26) |
| heifer_statute_given | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה וְאֶֽל אַהֲרֹן לֵאמֹֽר (and the LORD spoke to Moses and to Aaron saying: this is the statute of the Torah — Num 19:1) |
| miriam_died_at_kadesh | act | וַיָּבֹאוּ בְנֵֽי יִשְׂרָאֵל כָּל הָעֵדָה מִדְבַּר צִן… (and the children of Israel, the whole congregation, came to the wilderness of Zin in the first month, and the people dwelt in Kadesh; and Miriam died there and was buried there — Num 20:1) |
| congregation_strove_for_water | speech | וְלֹא הָיָה מַיִם לָעֵדָה וַיִּקָּהֲלוּ עַל מֹשֶׁה וְעַֽל… (and there was no water for the congregation, and they assembled against Moses and against Aaron — Num 20:2) |
| moses_and_aaron_fell_and_the_glory | act | וַיָּבֹא מֹשֶׁה וְאַהֲרֹן מִפְּנֵי הַקָּהָל אֶל פֶּתַח… (and Moses and Aaron came from before the assembly to the entrance of the tent of meeting and fell on their faces, and the glory of the LORD appeared to them — Num 20:6) |
| rock_commanded | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה לֵּאמֹֽר (and the LORD spoke to Moses saying: take the staff and assemble the congregation, you and Aaron your brother, and speak to the rock before their eyes — Num 20:7) |
| staff_taken_from_before_the_lord | act | וַיִּקַּח מֹשֶׁה אֶת הַמַּטֶּה מִלִּפְנֵי יְהוָה כַּאֲשֶׁר… (and Moses took the staff from before the LORD as He commanded him — Num 20:9) |
| rock_struck_twice | act | וַיַּקְהִלוּ מֹשֶׁה וְאַהֲרֹן אֶת הַקָּהָל אֶל פְּנֵי… (and Moses and Aaron assembled the assembly before the rock, and he said to them: hear now, you rebels, shall we bring out water for you from this rock — Num 20:10) |
| sentence_at_meribah | speech | וַיֹּאמֶר יְהוָה אֶל מֹשֶׁה וְאֶֽל אַהֲרֹן יַעַן לֹא… (and the LORD said to Moses and to Aaron: because you did not believe in Me, to sanctify Me in the eyes of the children of Israel, therefore you shall not bring this assembly into the land which I have given them — Num 20:12) |
| messengers_sent_to_edom | speech | וַיִּשְׁלַח מֹשֶׁה מַלְאָכִים מִקָּדֵשׁ אֶל מֶלֶךְ אֱדוֹם… (and Moses sent messengers from Kadesh to the king of Edom: thus says your brother Israel — Num 20:14) |
| edom_refused | speech | וַיֹּאמֶר אֵלָיו אֱדוֹם לֹא תַעֲבֹר בִּי פֶּן בַּחֶרֶב… (and Edom said to him: you shall not pass through me, lest I come out against you with the sword — Num 20:18) |
| israel_pleaded_the_highway | speech | וַיֹּאמְרוּ אֵלָיו בְּנֵֽי יִשְׂרָאֵל בַּֽמְסִלָּה נַעֲלֶה… (and the children of Israel said to him: by the highway we will go up, and if we drink your water, I and my cattle, I will pay its price — Num 20:19) |
| edom_came_out_against | act | וַיֹּאמֶר לֹא תַעֲבֹר וַיֵּצֵא אֱדוֹם לִקְרָאתוֹ בְּעַם… (and he said: you shall not pass; and Edom came out against him with much people and with a strong hand — Num 20:20) |
| journeyed_to_mount_hor | act | וַיִּסְעוּ מִקָּדֵשׁ וַיָּבֹאוּ בְנֵֽי יִשְׂרָאֵל כָּל… (and they journeyed from Kadesh, and the children of Israel, the whole congregation, came to Mount Hor — Num 20:22) |
| aarons_gathering_decreed | speech | וַיֹּאמֶר יְהוָה אֶל מֹשֶׁה וְאֶֽל אַהֲרֹן בְּהֹר הָהָר עַל… (and the LORD said to Moses and to Aaron at Mount Hor at the border of the land of Edom saying: Aaron shall be gathered to his people — Num 20:23) |
| aaron_brought_up_mount_hor | act | קַח אֶֽת אַהֲרֹן וְאֶת אֶלְעָזָר בְּנוֹ וְהַעַל אֹתָם הֹר… (take Aaron and Eleazar his son and bring them up Mount Hor — Num 20:25) |
| garments_transferred_and_aaron_died | act | וַיַּפְשֵׁט מֹשֶׁה אֶֽת אַהֲרֹן אֶת בְּגָדָיו וַיַּלְבֵּשׁ… (and Moses stripped Aaron of his garments and put them on Eleazar his son, and Aaron died there on the top of the mountain; and Moses and Eleazar came down from the mountain — Num 20:28) |
| aaron_mourned_thirty_days | act | וַיִּרְאוּ כָּל הָעֵדָה כִּי גָוַע אַהֲרֹן וַיִּבְכּוּ אֶֽת… (and all the congregation saw that Aaron had expired, and they wept for Aaron thirty days, all the house of Israel — Num 20:29) |
| arad_fought_and_took_captives | act | וַיִּשְׁמַע הַכְּנַעֲנִי מֶֽלֶךְ עֲרָד יֹשֵׁב הַנֶּגֶב כִּי… (and the Canaanite, the king of Arad, who dwelt in the Negev, heard that Israel came by the way of Atharim, and he fought against Israel and took some of them captive — Num 21:1) |
| israel_vowed_the_cherem | speech | וַיִּדַּר יִשְׂרָאֵל נֶדֶר לַֽיהוָה וַיֹּאמַר אִם נָתֹן… (and Israel vowed a vow to the LORD and said: if You will indeed give this people into my hand, I will devote their cities — Num 21:2) |
| canaanites_devoted_hormah_named | act | וַיִּשְׁמַע יְהוָה בְּקוֹל יִשְׂרָאֵל וַיִּתֵּן אֶת… (and the LORD heard the voice of Israel and gave the Canaanite, and he devoted them and their cities, and he called the name of the place Hormah — Num 21:3) |
| journeyed_by_the_red_sea_way | act | וַיִּסְעוּ מֵהֹר הָהָר דֶּרֶךְ יַם סוּף לִסְבֹב אֶת אֶרֶץ… (and they journeyed from Mount Hor by the way of the Red Sea to go around the land of Edom, and the soul of the people was shortened on the way — Num 21:4) |
| people_spoke_against_god_and_moses | speech | וַיְדַבֵּר הָעָם בֵּֽאלֹהִים וּבְמֹשֶׁה לָמָה הֶֽעֱלִיתֻנוּ… (and the people spoke against God and against Moses: why have you brought us up from Egypt to die in the wilderness — Num 21:5) |
| fiery_serpents_sent | act | וַיְשַׁלַּח יְהוָה בָּעָם אֵת הַנְּחָשִׁים הַשְּׂרָפִים… (and the LORD sent among the people the fiery serpents, and they bit the people, and many people of Israel died — Num 21:6) |
| people_confessed_and_moses_prayed | speech | וַיָּבֹא הָעָם אֶל מֹשֶׁה וַיֹּאמְרוּ חָטָאנוּ כִּֽי… (and the people came to Moses and said: we have sinned, for we spoke against the LORD and against you; pray to the LORD that He remove the serpent from us; and Moses prayed for the people — Num 21:7) |
| pole_commanded | speech | וַיֹּאמֶר יְהוָה אֶל מֹשֶׁה עֲשֵׂה לְךָ שָׂרָף וְשִׂים… (and the LORD said to Moses: make yourself a fiery one and set it on a pole, and it shall be that everyone bitten who sees it shall live — Num 21:8) |
| copper_serpent_made | act | וַיַּעַשׂ מֹשֶׁה נְחַשׁ נְחֹשֶׁת וַיְשִׂמֵהוּ עַל הַנֵּס… (and Moses made a serpent of copper and set it on the pole; and it was, if the serpent bit a man, and he looked at the copper serpent, he lived — Num 21:9) |
| journeyed_oboth_to_arnon | act | וַיִּסְעוּ בְּנֵי יִשְׂרָאֵל וַֽיַּחֲנוּ בְּאֹבֹֽת (and the children of Israel journeyed and camped at Oboth — Num 21:10) |
| book_of_the_wars_cited | speech | עַל כֵּן יֵֽאָמַר בְּסֵפֶר מִלְחֲמֹת יְהוָה אֶת וָהֵב… (therefore it is said in the Book of the Wars of the LORD: Vaheb in Suphah and the brooks of Arnon — Num 21:14) |
| well_given_at_beer | speech | וּמִשָּׁם בְּאֵרָה הִוא הַבְּאֵר אֲשֶׁר אָמַר יְהוָה… (and from there to Beer: that is the well of which the LORD said to Moses: assemble the people and I will give them water — Num 21:16) |
| journeyed_to_pisgah | act | וּמִמַּתָּנָה נַחֲלִיאֵל וּמִנַּחֲלִיאֵל בָּמֽוֹת (and from the wilderness to Mattanah; and from Mattanah to Nahaliel, and from Nahaliel to Bamoth — Num 21:19) |
| messengers_sent_to_sihon | speech | וַיִּשְׁלַח יִשְׂרָאֵל מַלְאָכִים אֶל סִיחֹן מֶֽלֶךְ… (and Israel sent messengers to Sihon king of the Amorite saying: let me pass through your land — Num 21:21) |
| sihon_came_out_and_fought | act | וְלֹא נָתַן סִיחֹן אֶת יִשְׂרָאֵל עֲבֹר בִּגְבֻלוֹ… (and Sihon did not let Israel pass through his border, and Sihon gathered all his people and went out against Israel into the wilderness, and came to Jahaz and fought against Israel — Num 21:23) |
| sihon_smitten_land_possessed | act | וַיַּכֵּהוּ יִשְׂרָאֵל לְפִי חָרֶב וַיִּירַשׁ אֶת אַרְצוֹ… (and Israel smote him with the edge of the sword and possessed his land from Arnon to Jabbok, as far as the sons of Ammon, for the border of the sons of Ammon was strong — Num 21:24) |
| heshbon_and_the_parable | speech | כִּי חֶשְׁבּוֹן עִיר סִיחֹן מֶלֶךְ הָאֱמֹרִי הִוא וְהוּא… (for Heshbon was the city of Sihon king of the Amorite, who had fought against the former king of Moab and taken all his land from his hand as far as Arnon — Num 21:26) |
| israel_dwelt_and_jazer_taken | act | וַיֵּשֶׁב יִשְׂרָאֵל בְּאֶרֶץ הָאֱמֹרִֽי (and Israel dwelt in the land of the Amorite; and Moses sent to spy out Jazer, and they took its villages and dispossessed the Amorite who was there — Num 21:31) |
| og_came_out_and_fear_not | speech | וַיִּפְנוּ וַֽיַּעֲלוּ דֶּרֶךְ הַבָּשָׁן וַיֵּצֵא עוֹג… (and they turned and went up by the way of Bashan; and Og king of Bashan came out against them, he and all his people, to battle at Edrei — Num 21:33) |
| og_smitten | act | וַיַּכּוּ אֹתוֹ וְאֶת בָּנָיו וְאֶת כָּל עַמּוֹ עַד… (and they smote him and his sons and all his people until no survivor was left to him, and they possessed his land — Num 21:35) |
| heifer_case | case | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה וְאֶֽל אַהֲרֹן לֵאמֹֽר (this is the statute of the Torah — Num 19:1) |
| corpse_tumah_case | case | הַנֹּגֵעַ בְּמֵת לְכָל נֶפֶשׁ אָדָם וְטָמֵא שִׁבְעַת יָמִֽים (he who touches the dead of any human soul shall be unclean seven days — Num 19:11) |
| meribah_case | case | וַיָּבֹאוּ בְנֵֽי יִשְׂרָאֵל כָּל הָעֵדָה מִדְבַּר צִן… (and Miriam died there and was buried there — Num 20:1) |
| edom_hor_case | case | וַיַּפְשֵׁט מֹשֶׁה אֶֽת אַהֲרֹן אֶת בְּגָדָיו וַיַּלְבֵּשׁ… (and Moses stripped Aaron of his garments and put them on Eleazar his son — Num 20:28) |
| arad_serpent_case | case | וַיֹּאמֶר יְהוָה אֶל מֹשֶׁה עֲשֵׂה לְךָ שָׂרָף וְשִׂים… (make yourself a fiery one and set it on a pole — Num 21:8) |
| well_kings_case | case | כִּי חֶשְׁבּוֹן עִיר סִיחֹן מֶלֶךְ הָאֱמֹרִי הִוא וְהוּא… (for Heshbon was the city of Sihon king of the Amorite — Num 21:26) |
| encamped_in_the_plains_of_moab | act | וַיִּסְעוּ בְּנֵי יִשְׂרָאֵל וַֽיַּחֲנוּ בְּעַֽרְבוֹת… (and the children of Israel journeyed and camped in the plains of Moab across the Jordan of Jericho — Num 22:1) |
| moab_feared_and_loathed | act | וַיַּרְא בָּלָק בֶּן צִפּוֹר אֵת כָּל אֲשֶׁר עָשָׂה… (and Balak son of Zippor saw all that Israel had done to the Amorite — Num 22:2) |
| balak_sent_for_balaam | speech | וַיִּשְׁלַח מַלְאָכִים אֶל בִּלְעָם בֶּן בְּעוֹר פְּתוֹרָה… (and he sent messengers to Balaam son of Beor, to Pethor which is by the river — Num 22:5) |
| elders_came_with_divinations | act | וַיֵּלְכוּ זִקְנֵי מוֹאָב וְזִקְנֵי מִדְיָן וּקְסָמִים… (and the elders of Moab and the elders of Midian went with divinations in their hand — Num 22:7) |
| god_came_to_balaam_first | speech | וַיָּבֹא אֱלֹהִים אֶל בִּלְעָם וַיֹּאמֶר מִי הָאֲנָשִׁים… (and God came to Balaam and said: who are these men with you — Num 22:9) |
| balaam_refused_the_first | speech | וַיָּקָם בִּלְעָם בַּבֹּקֶר וַיֹּאמֶר אֶל שָׂרֵי בָלָק… (and Balaam rose in the morning and said to Balak's princes: go to your land, for the LORD refuses to let me go with you — Num 22:13) |
| balak_sent_again | speech | וַיֹּסֶף עוֹד בָּלָק שְׁלֹחַ שָׂרִים רַבִּים וְנִכְבָּדִים… (and Balak sent yet again princes, more and weightier than these — Num 22:15) |
| balaam_answered_house_of_silver | speech | וַיַּעַן בִּלְעָם וַיֹּאמֶר אֶל עַבְדֵי בָלָק אִם יִתֶּן… (and Balaam answered and said to Balak's servants: if Balak gave me his house full of silver and gold I could not pass over the mouth of the LORD my God — Num 22:18) |
| god_came_at_night_go | speech | וַיָּבֹא אֱלֹהִים אֶל בִּלְעָם לַיְלָה וַיֹּאמֶר לוֹ אִם… (and God came to Balaam at night and said to him: if the men have come to call you, rise, go with them; but only the word that I speak to you, that you shall do — Num 22:20) |
| balaam_saddled_and_went | act | וַיָּקָם בִּלְעָם בַּבֹּקֶר וַֽיַּחֲבֹשׁ אֶת אֲתֹנוֹ… (and Balaam rose in the morning and saddled his she‑ass and went with the princes of Moab — Num 22:21) |
| angel_stood_as_adversary | act | וַיִּֽחַר אַף אֱלֹהִים כִּֽי הוֹלֵךְ הוּא וַיִּתְיַצֵּב… (and God's anger burned because he was going, and the angel of the LORD stationed himself in the way as an adversary to him — Num 22:22) |
| ass_saw_the_angel_thrice | act | וַתֵּרֶא הָאָתוֹן אֶת מַלְאַךְ יְהוָה נִצָּב בַּדֶּרֶךְ… (and the she‑ass saw the angel of the LORD standing in the way with his sword drawn in his hand, and she turned from the way and went into the field; and Balaam struck the she‑ass to turn her to the way — Num 22:23) |
| mouth_of_the_ass_opened | speech | וַיִּפְתַּח יְהוָה אֶת פִּי הָאָתוֹן וַתֹּאמֶר לְבִלְעָם… (and the LORD opened the mouth of the she‑ass, and she said to Balaam: what have I done to you that you have struck me these three times — Num 22:28) |
| balaams_eyes_uncovered | act | וַיְגַל יְהוָה אֶת עֵינֵי בִלְעָם וַיַּרְא אֶת מַלְאַךְ… (and the LORD uncovered Balaam's eyes and he saw the angel of the LORD standing in the way with his sword drawn in his hand — Num 22:31) |
| balaam_confessed_and_sent_on | speech | וַיֹּאמֶר בִּלְעָם אֶל מַלְאַךְ יְהוָה חָטָאתִי כִּי לֹא… (and Balaam said to the angel of the LORD: I have sinned, for I did not know that you stood against me in the way — Num 22:34) |
| balak_met_balaam_at_arnon | act | וַיִּשְׁמַע בָּלָק כִּי בָא בִלְעָם וַיֵּצֵא לִקְרָאתוֹ אֶל… (and Balak heard that Balaam had come, and he went out to meet him to the city of Moab which is on the border of the Arnon at the edge of the border — Num 22:36) |
| balaam_brought_to_bamoth_baal | act | וַיְהִי בַבֹּקֶר וַיִּקַּח בָּלָק אֶת בִּלְעָם… (and it was in the morning, and Balak took Balaam and brought him up to Bamoth‑baal, and he saw from there the edge of the people — Num 22:41) |
| seven_altars_built_first | act | וַיֹּאמֶר בִּלְעָם אֶל בָּלָק בְּנֵה לִי בָזֶה שִׁבְעָה… (and Balaam said to Balak: build me here seven altars and prepare me here seven bulls and seven rams — Num 23:1) |
| god_met_balaam_first | act | וַיֹּאמֶר בִּלְעָם לְבָלָק הִתְיַצֵּב עַל עֹלָתֶךָ… (and Balaam said to Balak: stand by your burnt offering and I will go; perhaps the LORD will chance to meet me — Num 23:3) |
| first_parable_taken_up | speech | וַיִּשָּׂא מְשָׁלוֹ וַיֹּאמַר מִן אֲרָם יַנְחֵנִי בָלָק… (and he took up his parable and said: from Aram Balak led me, the king of Moab from the mountains of the east — Num 23:7) |
| balak_protested_first | speech | וַיֹּאמֶר בָּלָק אֶל בִּלְעָם מֶה עָשִׂיתָ לִי לָקֹב… (and Balak said to Balaam: what have you done to me? to curse my enemies I took you, and behold, you have surely blessed — Num 23:11) |
| taken_to_pisgah_second_stand | act | וַיֹּאמֶר אֵלָיו בָּלָק לך נָּא אִתִּי אֶל מָקוֹם אַחֵר… (and Balak said to him: come with me to another place from where you will see it; only its edge you will see, all of it you will not see — Num 23:13) |
| the_lord_met_balaam_second | act | וַיִּקָּר יְהוָה אֶל בִּלְעָם וַיָּשֶׂם דָּבָר בְּפִיו… (and the LORD met Balaam and put a word in his mouth and said: return to Balak and thus you shall speak — Num 23:16) |
| second_parable_taken_up | speech | וַיִּשָּׂא מְשָׁלוֹ וַיֹּאמַר קוּם בָּלָק וּֽשֲׁמָע… (and he took up his parable and said: rise, Balak, and hear; give ear to me, son of Zippor — Num 23:18) |
| balak_protested_second | speech | וַיֹּאמֶר בָּלָק אֶל בִּלְעָם גַּם קֹב לֹא תִקֳּבֶנּוּ גַּם… (and Balak said to Balaam: neither curse him at all nor bless him at all — Num 23:25) |
| taken_to_peor_third_stand | act | וַיֹּאמֶר בָּלָק אֶל בִּלְעָם לְכָה נָּא אֶקָּחֲךָ אֶל… (and Balak said to Balaam: come, I will take you to another place; perhaps it will be right in the eyes of God that you curse it for me from there — Num 23:27) |
| spirit_of_god_upon_balaam | act | וַיַּרְא בִּלְעָם כִּי טוֹב בְּעֵינֵי יְהוָה לְבָרֵךְ אֶת… (and Balaam saw that it was good in the eyes of the LORD to bless Israel, and he did not go, as time after time, to meet divinations — Num 24:1) |
| third_parable_taken_up | speech | וַיִּשָּׂא מְשָׁלוֹ וַיֹּאמַר נְאֻם בִּלְעָם בְּנוֹ בְעֹר… (and he took up his parable and said: the utterance of Balaam son of Beor, and the utterance of the man of the opened eye — Num 24:3) |
| balak_clapped_and_dismissed | act | וַיִּֽחַר אַף בָּלָק אֶל בִּלְעָם וַיִּסְפֹּק אֶת כַּפָּיו… (and Balak's anger burned against Balaam, and he clapped his hands — Num 24:10) |
| balaam_counselled_balak | speech | וַיֹּאמֶר בִּלְעָם אֶל בָּלָק הֲלֹא גַּם אֶל מַלְאָכֶיךָ… (and Balaam said to Balak: did I not speak also to your messengers whom you sent to me, saying: if Balak gave me his house full of silver and gold, I cannot pass over the mouth of the LORD to do good or bad from my own heart — Num 24:12) |
| fourth_parable_taken_up | speech | וַיִּשָּׂא מְשָׁלוֹ וַיֹּאמַר נְאֻם בִּלְעָם בְּנוֹ בְעֹר… (and he took up his parable and said: the utterance of Balaam son of Beor, and the utterance of the man of the opened eye — Num 24:15) |
| balaam_and_balak_parted | act | וַיָּקָם בִּלְעָם וַיֵּלֶךְ וַיָּשָׁב לִמְקֹמוֹ וְגַם… (and Balaam rose and went and returned to his place, and Balak too went his way — Num 24:25) |
| people_whored_and_bowed_at_shittim | act | וַיֵּשֶׁב יִשְׂרָאֵל בַּשִּׁטִּים וַיָּחֶל הָעָם לִזְנוֹת… (and Israel dwelt in Shittim, and the people began to whore after the daughters of Moab — Num 25:1) |
| israel_yoked_to_baal_peor | act | וַיִּצָּמֶד יִשְׂרָאֵל לְבַעַל פְּעוֹר וַיִּֽחַר אַף יְהוָה… (and Israel yoked itself to Baal‑peor, and the anger of the LORD burned against Israel — Num 25:3) |
| hanging_commanded | speech | וַיֹּאמֶר יְהוָה אֶל מֹשֶׁה קַח אֶת כָּל רָאשֵׁי הָעָם… (and the LORD said to Moses: take all the heads of the people and hang them to the LORD before the sun, and the burning anger of the LORD will turn back from Israel — Num 25:4) |
| judges_commanded_to_slay | speech | וַיֹּאמֶר מֹשֶׁה אֶל שֹׁפְטֵי יִשְׂרָאֵל הִרְגוּ אִישׁ… (and Moses said to the judges of Israel: slay each his men who were yoked to Baal‑peor — Num 25:5) |
| midianite_brought_near | act | וְהִנֵּה אִישׁ מִבְּנֵי יִשְׂרָאֵל בָּא וַיַּקְרֵב אֶל… (and behold, a man of the children of Israel came and brought near to his brothers the Midianite woman before the eyes of Moses and before the eyes of the whole congregation of the children of Israel, and they were weeping at the door of the tent of meeting — Num 25:6) |
| phinehas_pierced_both | act | וַיַּרְא פִּֽינְחָס בֶּן אֶלְעָזָר בֶּֽן אַהֲרֹן הַכֹּהֵן… (and Phinehas son of Eleazar son of Aaron the priest saw, and he rose from the midst of the congregation and took a spear in his hand — Num 25:7) |
| plague_dead_counted | act | וַיִּהְיוּ הַמֵּתִים בַּמַּגֵּפָה אַרְבָּעָה וְעֶשְׂרִים… (and the dead in the plague were twenty and four thousand — Num 25:9) |
| covenant_of_peace_given | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה לֵּאמֹֽר (and the LORD spoke to Moses saying: Phinehas son of Eleazar son of Aaron the priest has turned back My wrath from the children of Israel in his being zealous with My zeal among them — Num 25:10) |
| midian_harassment_commanded | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה לֵּאמֹֽר (and the LORD spoke to Moses saying: harass the Midianites and strike them — Num 25:16) |
| call_case | case | וַיִּשְׁלַח מַלְאָכִים אֶל בִּלְעָם בֶּן בְּעוֹר פְּתוֹרָה… (and he sent messengers to Balaam son of Beor — Num 22:5) |
| ass_case | case | וַיִּפְתַּח יְהוָה אֶת פִּי הָאָתוֹן וַתֹּאמֶר לְבִלְעָם… (and the LORD opened the mouth of the she‑ass — Num 22:28) |
| stands_case | case | וַיֹּאמֶר בִּלְעָם אֶל בָּלָק בְּנֵה לִי בָזֶה שִׁבְעָה… (build me here seven altars — Num 23:1) |
| peor_case | case | וַיַּרְא פִּֽינְחָס בֶּן אֶלְעָזָר בֶּֽן אַהֲרֹן הַכֹּהֵן… (and Phinehas son of Eleazar son of Aaron the priest saw — Num 25:7) |
| phinehas_case | case | לָכֵן אֱמֹר הִנְנִי נֹתֵן לוֹ אֶת בְּרִיתִי שָׁלֽוֹם (therefore say: behold, I give him My covenant of peace — Num 25:12) |
| second_census_commanded | speech | וַיֹּאמֶר יְהוָה אֶל מֹשֶׁה וְאֶל אֶלְעָזָר בֶּן אַהֲרֹן… (and the LORD said to Moses and to Eleazar son of Aaron the priest, saying — Num 26:1) |
| second_census_taken | act | רְאוּבֵן בְּכוֹר יִשְׂרָאֵל בְּנֵי רְאוּבֵן חֲנוֹךְ… (Reuben the firstborn of Israel: the sons of Reuben — of Hanoch, the family of the Hanochite — Num 26:5) |
| land_division_commanded | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה לֵּאמֹֽר (and the LORD spoke to Moses, saying: to these the land shall be divided for an inheritance by the number of names — Num 26:52) |
| levites_counted_second | act | וְאֵלֶּה פְקוּדֵי הַלֵּוִי לְמִשְׁפְּחֹתָם לְגֵרְשׁוֹן… (and these are the counted of the Levites by their families: of Gershon the family of the Gershonite — Num 26:57) |
| rolls_compared | act | אֵלֶּה פְּקוּדֵי מֹשֶׁה וְאֶלְעָזָר הַכֹּהֵן אֲשֶׁר… (these are the counted by Moses and Eleazar the priest, who counted the children of Israel in the plains of Moab by the Jordan of Jericho — Num 26:63) |
| census_command_case | case | וַיֹּאמֶר יְהוָה אֶל מֹשֶׁה וְאֶל אֶלְעָזָר בֶּן אַהֲרֹן… (and the LORD said to Moses and to Eleazar son of Aaron the priest, saying — Num 26:1) |
| census_roll_case | case | וּבְנֵי אֱלִיאָב נְמוּאֵל וְדָתָן וַאֲבִירָם הֽוּא דָתָן… (and the sons of Eliab: Nemuel and Dathan and Abiram — this is Dathan and Abiram, the called of the congregation, who strove against Moses and against Aaron in the company of Korach when they strove against the LORD — Num 26:9) |
| land_division_case | case | אַךְ בְּגוֹרָל יֵחָלֵק אֶת הָאָרֶץ לִשְׁמוֹת מַטּוֹת… (only by lot shall the land be divided; by the names of the tribes of their fathers they shall inherit — Num 26:55) |
| levite_roll_case | case | וְשֵׁם אֵשֶׁת עַמְרָם יוֹכֶבֶד בַּת לֵוִי אֲשֶׁר יָלְדָה… (and the name of Amram's wife was Jochebed the daughter of Levi, whom she bore to Levi in Egypt; and she bore to Amram Aaron and Moses and Miriam their sister — Num 26:59) |
| two_rolls_case | case | וּבְאֵלֶּה לֹא הָיָה אִישׁ מִפְּקוּדֵי מֹשֶׁה וְאַהֲרֹן… (and among these there was not a man of those counted by Moses and Aaron the priest, who counted the children of Israel in the wilderness of Sinai — Num 26:64) |
| offerings_calendar_commanded | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה לֵּאמֹֽר (and the LORD spoke to Moses, saying: command the children of Israel and say to them: My offering, My bread for My fire offerings, My pleasing odor, you shall keep to bring near to Me in its appointed time — Num 28:1) |
| tamid_case | case | וְאָמַרְתָּ לָהֶם זֶה הָֽאִשֶּׁה אֲשֶׁר תַּקְרִיבוּ לַיהוָה… (and you shall say to them: this is the fire offering that you shall bring near to the LORD: yearling lambs without blemish, two a day, a continual burnt offering — Num 28:3) |
| sabbath_musaf_case | case | עֹלַת שַׁבַּת בְּשַׁבַּתּוֹ עַל עֹלַת הַתָּמִיד וְנִסְכָּֽהּ (the burnt offering of the Sabbath on its Sabbath, beside the continual burnt offering and its libation — Num 28:10) |
| new_moon_case | case | וּשְׂעִיר עִזִּים אֶחָד לְחַטָּאת לַיהוָה עַל עֹלַת… (and one goat of the goats for a sin offering to the LORD, beside the continual burnt offering it shall be made, and its libation — Num 28:15) |
| pesach_shavuot_case | case | וְהִקְרַבְתֶּם עוֹלָה לְרֵיחַ נִיחֹחַ לַֽיהוָה פָּרִים… (and you shall bring near a burnt offering for a pleasing odor to the LORD: two young bulls, one ram, seven yearling lambs — Num 28:27) |
| tishri_case | case | וּבַחֹדֶשׁ הַשְּׁבִיעִי בְּאֶחָד לַחֹדֶשׁ מִֽקְרָא קֹדֶשׁ… (and in the seventh month, on the first of the month, a holy convocation shall be to you; no servile work shall you do; a day of blowing shall it be to you — Num 29:1) |
| sukkot_case | case | וְהִקְרַבְתֶּם עֹלָה אִשֵּׁה רֵיחַ נִיחֹחַ לַֽיהוָה פָּרִים… (and you shall bring near a burnt offering, a fire offering, a pleasing odor to the LORD: thirteen young bulls, two rams, fourteen yearling lambs, they shall be without blemish — Num 29:13) |
| calendar_case | case | אֵלֶּה תַּעֲשׂוּ לַיהוָה בְּמוֹעֲדֵיכֶם לְבַד מִנִּדְרֵיכֶם… (these you shall make to the LORD in your appointed times, besides your vows and your freewill offerings, for your burnt offerings and for your meal offerings and for your libations and for your peace offerings — Num 29:39) |
| vows_law_spoken | speech | וַיְדַבֵּר מֹשֶׁה אֶל רָאשֵׁי הַמַּטּוֹת לִבְנֵי יִשְׂרָאֵל… (and Moses spoke to the heads of the tribes of the children of Israel, saying: this is the thing which the LORD commanded — Num 30:2) |
| vow_uttered | case | אִישׁ כִּֽי יִדֹּר נֶדֶר לַֽיהוָה אֽוֹ הִשָּׁבַע שְׁבֻעָה… (a man, when he vows a vow to the LORD, or swears an oath to bind a bond on his soul, he shall not profane his word; according to all that proceeds out of his mouth he shall do — Num 30:3) |
| vow_heard | case | וְשָׁמַע אָבִיהָ אֶת נִדְרָהּ וֶֽאֱסָרָהּ אֲשֶׁר אָֽסְרָה… (and her father hears her vow and her bond which she bound on her soul, and her father is silent to her, then all her vows shall stand, and every bond which she bound on her soul shall stand — Num 30:5) |
| vow_restrained | case | וְאִם הֵנִיא אָבִיהָ אֹתָהּ בְּיוֹם שָׁמְעוֹ כָּל נְדָרֶיהָ… (and if her father restrain her on the day of his hearing, all her vows and her bonds which she bound on her soul shall not stand, and the LORD will forgive her, because her father restrained her — Num 30:6) |
| mans_vow_case | case | אִישׁ כִּֽי יִדֹּר נֶדֶר לַֽיהוָה אֽוֹ הִשָּׁבַע שְׁבֻעָה… (a man, when he vows a vow to the LORD, or swears an oath to bind a bond on his soul, he shall not profane his word; according to all that proceeds out of his mouth he shall do — Num 30:3) |
| daughters_vow_case | case | וְאִשָּׁה כִּֽי תִדֹּר נֶדֶר לַיהוָה וְאָסְרָה אִסָּר… (and a woman, when she vows a vow to the LORD, and binds a bond in her father's house in her youth — Num 30:4) |
| betrothed_vow_case | case | וְאִם הָיוֹ תִֽהְיֶה לְאִישׁ וּנְדָרֶיהָ עָלֶיהָ אוֹ… (and if she be, she shall be to a husband, and her vows are upon her, or the utterance of her lips with which she bound her soul — Num 30:7) |
| widows_vow_case | case | וְנֵדֶר אַלְמָנָה וּגְרוּשָׁה כֹּל אֲשֶׁר אָסְרָה עַל… (but the vow of a widow or of a divorced woman, everything with which she bound her soul, shall stand against her — Num 30:10) |
| wifes_vow_case | case | וְאִם בֵּית אִישָׁהּ נָדָרָה אֽוֹ אָסְרָה אִסָּר עַל… (and if she vowed in her husband's house, or bound a bond on her soul by an oath — Num 30:11) |
| affliction_oath_case | case | כָּל נֵדֶר וְכָל שְׁבֻעַת אִסָּר לְעַנֹּת נָפֶשׁ אִישָׁהּ… (every vow and every oath of binding to afflict a soul, her husband shall confirm it, or her husband shall annul it — Num 30:14) |
| statutes_case | case | אֵלֶּה הַֽחֻקִּים אֲשֶׁר צִוָּה יְהוָה אֶת מֹשֶׁה בֵּין… (these are the statutes which the LORD commanded Moses, between a man and his wife, between a father and his daughter, in her youth in her father's house — Num 30:17) |
| midian_vengeance_commanded | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה לֵּאמֹֽר (and the LORD spoke to Moses, saying — Num 31:1) |
| midian_army_mustered | act | וַיְדַבֵּר מֹשֶׁה אֶל הָעָם לֵאמֹר הֵחָלְצוּ מֵאִתְּכֶם… (and Moses spoke to the people, saying: arm yourselves men from among you for the army, and let them be against Midian to execute the vengeance of the LORD on Midian — Num 31:3) |
| midian_warred | act | וַֽיִּצְבְּאוּ עַל מִדְיָן כַּאֲשֶׁר צִוָּה יְהוָה אֶת… (and they warred against Midian, as the LORD commanded Moses, and they killed every male — Num 31:7) |
| kings_and_balaam_slain | act | וְאֶת מַלְכֵי מִדְיָן הָרְגוּ עַל חַלְלֵיהֶם אֶת אֱוִי… (and the kings of Midian they killed upon their slain: Evi and Rekem and Zur and Hur and Reba, the five kings of Midian; and Balaam son of Beor they killed with the sword — Num 31:8) |
| captives_and_spoil_taken | act | וַיִּשְׁבּוּ בְנֵי יִשְׂרָאֵל אֶת נְשֵׁי מִדְיָן וְאֶת… (and the children of Israel took captive the women of Midian and their little ones, and all their cattle and all their flocks and all their goods they took as spoil — Num 31:9) |
| moses_wroth_at_the_officers | speech | וַיֵּצְאוּ מֹשֶׁה וְאֶלְעָזָר הַכֹּהֵן וְכָל נְשִׂיאֵי… (and Moses and Eleazar the priest and all the princes of the congregation went out to meet them outside the camp — Num 31:13) |
| warriors_purification_commanded | speech | וְאַתֶּם חֲנוּ מִחוּץ לַֽמַּחֲנֶה שִׁבְעַת יָמִים כֹּל… (and you, encamp outside the camp seven days; whoever has killed a soul and whoever has touched a slain one, purify yourselves on the third day and on the seventh day, you and your captives — Num 31:19) |
| vessels_statute_spoken | speech | וַיֹּאמֶר אֶלְעָזָר הַכֹּהֵן אֶל אַנְשֵׁי הַצָּבָא… (and Eleazar the priest said to the men of war who went to the battle: this is the statute of the Torah which the LORD commanded Moses — Num 31:21) |
| prey_division_commanded | speech | וַיֹּאמֶר יְהוָה אֶל מֹשֶׁה לֵּאמֹֽר (and the LORD said to Moses, saying — Num 31:25) |
| prey_counted | act | וַיַּעַשׂ מֹשֶׁה וְאֶלְעָזָר הַכֹּהֵן כַּאֲשֶׁר צִוָּה… (and Moses and Eleazar the priest did as the LORD commanded Moses — Num 31:31) |
| tribute_given | act | וַתְּהִי הַֽמֶּחֱצָה חֵלֶק הַיֹּצְאִים בַּצָּבָא מִסְפַּר… (and the half, the portion of those who went out to the army, was: the number of the flock three hundred thousand and thirty thousand and seven thousand and five hundred — Num 31:36) |
| levites_portion_given | act | וּמִֽמַּחֲצִית בְּנֵי יִשְׂרָאֵל אֲשֶׁר חָצָה מֹשֶׁה מִן… (and from the half of the children of Israel, which Moses divided from the men who served in the army — Num 31:42) |
| officers_gold_brought | act | וַֽיִּקְרְבוּ אֶל מֹשֶׁה הַפְּקֻדִים אֲשֶׁר לְאַלְפֵי… (and the officers who were over the thousands of the army, the captains of thousands and the captains of hundreds, came near to Moses — Num 31:48) |
| midian_war_case | case | נְקֹם נִקְמַת בְּנֵי יִשְׂרָאֵל מֵאֵת הַמִּדְיָנִים אַחַר… (avenge the vengeance of the children of Israel from the Midianites; afterward you shall be gathered to your people — Num 31:2) |
| captive_sentence_case | case | וְעַתָּה הִרְגוּ כָל זָכָר בַּטָּף וְכָל אִשָּׁה יֹדַעַת… (and now kill every male among the little ones, and every woman who has known a man by lying with a male, kill — Num 31:17) |
| warriors_purification_case | case | וְאַתֶּם חֲנוּ מִחוּץ לַֽמַּחֲנֶה שִׁבְעַת יָמִים כֹּל… (and you, encamp outside the camp seven days; whoever has killed a soul and whoever has touched a slain one, purify yourselves on the third day and on the seventh day, you and your captives — Num 31:19) |
| vessel_of_war_case | case | כָּל דָּבָר אֲשֶׁר יָבֹא בָאֵשׁ תַּעֲבִירוּ בָאֵשׁ וְטָהֵר… (everything that comes into the fire you shall pass through the fire and it shall be clean; only with the water of sprinkling it shall be purified; and all that does not come into the fire you shall pass through water — Num 31:23) |
| prey_division_case | case | וְחָצִיתָ אֶת הַמַּלְקוֹחַ בֵּין תֹּפְשֵׂי הַמִּלְחָמָה… (and halve the prey between those who took the war, who went out to the army, and all the congregation — Num 31:27) |
| officers_gold_case | case | וַנַּקְרֵב אֶת קָרְבַּן יְהוָה אִישׁ אֲשֶׁר מָצָא כְלִֽי… (and we have brought the LORD's offering, what every man has found, articles of gold: armlet and bracelet, ring, earring and kumaz, to atone for our souls before the LORD — Num 31:50) |
| land_requested | speech | וּמִקְנֶה רַב הָיָה לִבְנֵי רְאוּבֵן וְלִבְנֵי גָד עָצוּם… (and the sons of Reuben and the sons of Gad had much cattle, very numerous — Num 32:1) |
| moses_rebuked_the_tribes | speech | וַיֹּאמֶר מֹשֶׁה לִבְנֵי גָד וְלִבְנֵי רְאוּבֵן הַאַֽחֵיכֶם… (and Moses said to the sons of Gad and to the sons of Reuben: shall your brothers go to war and you sit here? — Num 32:6) |
| tribes_offered_to_arm | speech | וַיִּגְּשׁוּ אֵלָיו וַיֹּאמְרוּ גִּדְרֹת צֹאן נִבְנֶה… (and they drew near to him and said: folds for our cattle we will build here, and cities for our little ones — Num 32:16) |
| condition_stipulated | speech | וַיֹּאמֶר אֲלֵיהֶם מֹשֶׁה אִֽם תַּעֲשׂוּן אֶת הַדָּבָר… (and Moses said to them: if you do this thing, if you arm yourselves before the LORD for the war — Num 32:20) |
| tribes_accepted_the_condition | speech | וַיֹּאמֶר בְּנֵי גָד וּבְנֵי רְאוּבֵן אֶל מֹשֶׁה לֵאמֹר… (and the sons of Gad and the sons of Reuben spoke to Moses, saying: your servants will do as my lord commands — Num 32:25) |
| commission_charged | speech | וַיְצַו לָהֶם מֹשֶׁה אֵת אֶלְעָזָר הַכֹּהֵן וְאֵת… (and Moses commanded concerning them Eleazar the priest, and Joshua son of Nun, and the heads of the fathers of the tribes of the children of Israel — Num 32:28) |
| tribes_answered_so_will_we_do | speech | וַיַּֽעֲנוּ בְנֵי גָד וּבְנֵי רְאוּבֵן לֵאמֹר אֵת אֲשֶׁר… (and the sons of Gad and the sons of Reuben answered, saying: that which the LORD has spoken to your servants, so will we do — Num 32:31) |
| land_granted_east | act | וַיִּתֵּן לָהֶם מֹשֶׁה לִבְנֵי גָד וְלִבְנֵי רְאוּבֵן… (and Moses gave to them — to the sons of Gad and to the sons of Reuben and to half the tribe of Manasseh son of Joseph — the kingdom of Sihon king of the Amorite and the kingdom of Og king of Bashan — Num 32:33) |
| cities_built_east | act | וַיִּבְנוּ בְנֵי גָד אֶת דִּיבֹן וְאֶת עֲטָרֹת וְאֵת… (and the sons of Gad built Dibon and Ataroth and Aroer — Num 32:34) |
| gilead_taken_by_machir | act | וַיֵּלְכוּ בְּנֵי מָכִיר בֶּן מְנַשֶּׁה גִּלְעָדָה… (and the sons of Machir son of Manasseh went to Gilead and took it, and dispossessed the Amorite who was in it — Num 32:39) |
| villages_taken_by_jair | act | וְיָאִיר בֶּן מְנַשֶּׁה הָלַךְ וַיִּלְכֹּד אֶת חַוֺּתֵיהֶם… (and Jair son of Manasseh went and took their villages, and called them Havvoth‑jair — Num 32:41) |
| kenath_taken_by_nobah | act | וְנֹבַח הָלַךְ וַיִּלְכֹּד אֶת קְנָת וְאֶת בְּנֹתֶיהָ… (and Nobah went and took Kenath and its daughters, and called it Nobah after his own name — Num 32:42) |
| stipulation_case | case | וַיֹּאמֶר מֹשֶׁה אֲלֵהֶם אִם יַעַבְרוּ בְנֵי גָד וּבְנֵי… (and Moses said to them: if the sons of Gad and the sons of Reuben pass over the Jordan with you, every armed one for war before the LORD, and the land is subdued before you, you shall give them the land of Gilead for a possession — Num 32:29) |
| clearance_case | case | וְנִכְבְּשָׁה הָאָרֶץ לִפְנֵי יְהוָה וְאַחַר תָּשֻׁבוּ… (and the land is subdued before the LORD, and afterward you return — you shall be clear before the LORD and before Israel, and this land shall be yours for a possession before the LORD — Num 32:22) |
| oath_retold_case | case | אִם יִרְאוּ הָאֲנָשִׁים הָעֹלִים מִמִּצְרַיִם מִבֶּן… (surely none of the men who came up from Egypt, from twenty years old and upward, shall see the land which I swore to Abraham, to Isaac and to Jacob, for they have not followed Me fully — Num 32:11) |
| land_east_case | case | וַיִּתֵּן לָהֶם מֹשֶׁה לִבְנֵי גָד וְלִבְנֵי רְאוּבֵן… (and Moses gave to them — to the sons of Gad and to the sons of Reuben and to half the tribe of Manasseh son of Joseph — the kingdom of Sihon king of the Amorite and the kingdom of Og king of Bashan — Num 32:33) |
| journeys_written | act | אֵלֶּה מַסְעֵי בְנֵֽי יִשְׂרָאֵל אֲשֶׁר יָצְאוּ מֵאֶרֶץ… (these are the journeys of the children of Israel who went out of the land of Egypt by their hosts by the hand of Moses and Aaron — Num 33:1) |
| gods_judged_at_the_departure | act | וַיִּסְעוּ מֵֽרַעְמְסֵס בַּחֹדֶשׁ הָֽרִאשׁוֹן בַּחֲמִשָּׁה… (and they journeyed from Rameses in the first month, on the fifteenth day of the first month; on the morrow of the Passover the children of Israel went out with a high hand in the sight of all Egypt — Num 33:3) |
| dispossession_commanded | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה בְּעַֽרְבֹת מוֹאָב עַל… (and the LORD spoke to Moses in the plains of Moab by the Jordan at Jericho, saying — Num 33:50) |
| journeys_case | case | וַיַּעַל אַהֲרֹן הַכֹּהֵן אֶל הֹר הָהָר עַל פִּי יְהוָה… (and Aaron the priest went up Mount Hor by the mouth of the LORD and died there, in the fortieth year of the going out of the children of Israel from the land of Egypt, in the fifth month, on the first of the month — Num 33:38) |
| dispossession_case | case | וְהוֹרַשְׁתֶּם אֶת כָּל יֹשְׁבֵי הָאָרֶץ מִפְּנֵיכֶם… (and you shall drive out all the inhabitants of the land from before you, and destroy all their figured stones, and all their molten images you shall destroy, and all their high places you shall demolish — Num 33:52) |
| borders_commanded | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה לֵּאמֹֽר (and the LORD spoke to Moses, saying — Num 34:1) |
| moses_commanded_the_nine_and_a_half | speech | וַיְצַו מֹשֶׁה אֶת בְּנֵי יִשְׂרָאֵל לֵאמֹר זֹאת הָאָרֶץ… (and Moses commanded the children of Israel, saying: this is the land which you shall inherit by lot — Num 34:13) |
| dividers_named | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה לֵּאמֹֽר (and the LORD spoke to Moses, saying — Num 34:16) |
| borders_case | case | וּגְבוּל יָם וְהָיָה לָכֶם הַיָּם הַגָּדוֹל וּגְבוּל זֶֽה… (and the west border: you shall have the great sea and its border; this shall be your west border — Num 34:6) |
| dividers_case | case | אֵלֶּה שְׁמוֹת הָֽאֲנָשִׁים אֲשֶׁר יִנְחֲלוּ לָכֶם אֶת… (these are the names of the men who shall divide the land for you: Eleazar the priest and Joshua son of Nun — Num 34:17) |
| levite_cities_commanded | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה בְּעַֽרְבֹת מוֹאָב עַל… (and the LORD spoke to Moses in the plains of Moab by the Jordan at Jericho, saying — Num 35:1) |
| refuge_law_given | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה לֵּאמֹֽר (and the LORD spoke to Moses, saying — Num 35:9) |
| levite_cities_case | case | וּמִגְרְשֵׁי הֶֽעָרִים אֲשֶׁר תִּתְּנוּ לַלְוִיִּם מִקִּיר… (and the pasture‑lands of the cities that you shall give to the Levites: from the wall of the city outward a thousand cubits round about — Num 35:4) |
| killer_case | case | וְאִם בִּכְלִי בַרְזֶל הִכָּהוּ וַיָּמֹת רֹצֵחַֽ הוּא מוֹת… (and if with an instrument of iron he struck him and he died, he is a murderer; the murderer shall surely die — Num 35:16) |
| refuge_statute_case | case | כָּל מַכֵּה נֶפֶשׁ לְפִי עֵדִים יִרְצַח אֶת הָרֹצֵחַ וְעֵד… (whoever smites a soul, by the mouth of witnesses the murderer shall be slain; and one witness shall not testify against a soul to die — Num 35:30) |
| high_priest_died | case | וְיָשַׁב בָּהּ עַד מוֹת הַכֹּהֵן הַגָּדֹל (and he shall dwell in it until the death of the high priest — Num 35:25) |
| moses_told_to_ascend_abarim | speech | וַיֹּאמֶר יְהוָה אֶל מֹשֶׁה עֲלֵה אֶל הַר הָעֲבָרִים הַזֶּה… (and the LORD said to Moses: go up to this mountain of Abarim and see the land which I have given to the children of Israel — Num 27:12) |
| a_shepherd_asked | speech | וַיְדַבֵּר מֹשֶׁה אֶל יְהוָה לֵאמֹֽר (and Moses spoke to the LORD, saying — Num 27:15) |
| joshua_commission_commanded | speech | וַיֹּאמֶר יְהוָה אֶל מֹשֶׁה קַח לְךָ אֶת יְהוֹשֻׁעַ בִּן… (and the LORD said to Moses: take you Joshua the son of Nun, a man in whom is spirit, and lay your hand upon him — Num 27:18) |
| joshua_commissioned | act | וַיַּעַשׂ מֹשֶׁה כַּאֲשֶׁר צִוָּה יְהוָה אֹתוֹ וַיִּקַּח… (and Moses did as the LORD commanded him; and he took Joshua and set him before Eleazar the priest and before all the congregation — Num 27:22) |
| speech_opened | speech | אֵלֶּה הַדְּבָרִים אֲשֶׁר דִּבֶּר מֹשֶׁה אֶל כָּל… (these are the words which Moses spoke to all Israel beyond the Jordan, in the wilderness, in the Arabah — Deut 1:1) |
| horeb_departure_commanded | speech | יְהוָה אֱלֹהֵינוּ דִּבֶּר אֵלֵינוּ בְּחֹרֵב לֵאמֹר רַב… (the LORD our God spoke to us in Horeb, saying: you have dwelt long enough in this mountain — Deut 1:6) |
| judges_charged | speech | וָאֲצַוֶּה אֶת שֹׁפְטֵיכֶם בָּעֵת הַהִוא לֵאמֹר שָׁמֹעַ… (and I charged your judges at that time, saying: hear the causes between your brothers, and judge righteously — Deut 1:16) |
| turn_northward_commanded | speech | וַיֹּאמֶר יְהוָה אֵלַי לֵאמֹֽר (and the LORD spoke to me, saying — Deut 2:2) |
| moab_spared_commanded | speech | וַיֹּאמֶר יְהוָה אֵלַי אֶל תָּצַר אֶת מוֹאָב וְאַל… (and the LORD said to me: do not harass Moab nor contend with them in battle — Deut 2:9) |
| zered_crossing_commanded | speech | עַתָּה קֻמוּ וְעִבְרוּ לָכֶם אֶת נַחַל זָרֶד וַֽנַּעֲבֹר… (now rise up and get you over the brook Zered; and we went over the brook Zered — Deut 2:13) |
| ammon_spared_commanded | speech | וַיְדַבֵּר יְהוָה אֵלַי לֵאמֹֽר (and the LORD spoke to me, saying — Deut 2:17) |
| sihon_war_commanded | speech | קוּמוּ סְּעוּ וְעִבְרוּ אֶת נַחַל אַרְנֹן רְאֵה נָתַתִּי… (rise up, take your journey, and pass over the valley of Arnon; behold, I have given into your hand Sihon the Amorite, king of Heshbon, and his land — Deut 2:24) |
| sihons_cities_devoted | act | וַנִּלְכֹּד אֶת כָּל עָרָיו בָּעֵת הַהִוא וַֽנַּחֲרֵם אֶת… (and we took all his cities at that time, and utterly destroyed every city, the men and the women and the little ones; we left none remaining — Deut 2:34) |
| ogs_cities_devoted | act | וַנַּחֲרֵם אוֹתָם כַּאֲשֶׁר עָשִׂינוּ לְסִיחֹן מֶלֶךְ… (and we utterly destroyed them, as we did to Sihon king of Heshbon, utterly destroying every city, the men and the women and the little ones — Deut 3:6) |
| joshua_encouraged | speech | וְאֶת יְהוֹשׁוּעַ צִוֵּיתִי בָּעֵת הַהִוא לֵאמֹר עֵינֶיךָ… (and I commanded Joshua at that time, saying: your eyes have seen all that the LORD your God has done to these two kings — Deut 3:21) |
| moses_besought | speech | וָאֶתְחַנַּן אֶל יְהוָה בָּעֵת הַהִוא לֵאמֹֽר (and I besought the LORD at that time, saying — Deut 3:23) |
| judges_case | case | שָׁמֹעַ בֵּין אֲחֵיכֶם וּשְׁפַטְתֶּם צֶדֶק (hear between your brothers and judge righteously — Deut 1:16) |
| speech_case | case | הוֹאִיל מֹשֶׁה בֵּאֵר אֶת הַתּוֹרָה הַזֹּאת (Moses undertook to expound this Torah — Deut 1:5) |
| add_nothing_commanded | statute | וְעַתָּה יִשְׂרָאֵל שְׁמַע אֶל הַֽחֻקִּים וְאֶל… (and now, Israel, hear the statutes and the judgments which I teach you — Deut 4:1) |
| ten_words_declared | speech | יוֹם אֲשֶׁר עָמַדְתָּ לִפְנֵי יְהוָה אֱלֹהֶיךָ בְּחֹרֵב… (the day you stood before the LORD your God at Horeb, when the LORD said to me: assemble the people to me — Deut 4:10) |
| tablets_given | act | וַיַּגֵּד לָכֶם אֶת בְּרִיתוֹ אֲשֶׁר צִוָּה אֶתְכֶם… (and he declared to you his covenant which he commanded you to do, the ten words, and he wrote them on two tablets of stone — Deut 4:13) |
| witnesses_called | speech | כִּֽי תוֹלִיד בָּנִים וּבְנֵי בָנִים וְנוֹשַׁנְתֶּם… (when you beget sons and sons' sons and have grown old in the land and deal corruptly — Deut 4:25) |
| three_cities_set_apart | act | אָז יַבְדִּיל מֹשֶׁה שָׁלֹשׁ עָרִים בְּעֵבֶר הַיַּרְדֵּן… (then Moses set apart three cities beyond the Jordan toward the sunrise — Deut 4:41) |
| horeb_case | case | לֹא תֹסִפוּ עַל הַדָּבָר (you shall not add to the word — Deut 4:2) |
| mediator_requested | speech | וַיְהִי כְּשָׁמְעֲכֶם אֶת הַקּוֹל מִתּוֹךְ הַחֹשֶׁךְ… (and it came to pass, when you heard the voice out of the midst of the darkness, while the mountain burned with fire, that you came near to me — Deut 5:23) |
| stand_here_commanded | speech | וַיִּשְׁמַע יְהוָה אֶת קוֹל דִּבְרֵיכֶם בְּדַבֶּרְכֶם אֵלָי… (and the LORD heard the voice of your words when you spoke to me — Deut 5:28) |
| horeb_covenant_case | case | לֹא יִהְיֶה לְךָ אֱלֹהִים אֲחֵרִים (you shall have no other gods — Deut 5:7) |
| shema_declared | statute | שְׁמַע יִשְׂרָאֵל יְהוָה אֱלֹהֵינוּ יְהוָה אֶחָֽד (hear, O Israel: the LORD our God, the LORD is one — Deut 6:4) |
| testing_barred | statute | לֹא תְנַסּוּ אֶת יְהוָה אֱלֹהֵיכֶם כַּאֲשֶׁר נִסִּיתֶם… (you shall not test the LORD your God, as you tested him at Massah — Deut 6:16) |
| shema_case | case | שְׁמַע יִשְׂרָאֵל (hear, O Israel — Deut 6:4) |
| nations_devoted | statute | כִּי יְבִֽיאֲךָ יְהוָה אֱלֹהֶיךָ אֶל הָאָרֶץ אֲשֶׁר אַתָּה… (when the LORD your God brings you into the land — Deut 7:1) |
| hearing_blessed | statute | וְהָיָה עֵקֶב תִּשְׁמְעוּן אֵת הַמִּשְׁפָּטִים הָאֵלֶּה… (and it shall be, because you hear these judgments — Deut 7:12) |
| abomination_barred | statute | פְּסִילֵי אֱלֹהֵיהֶם תִּשְׂרְפוּן בָּאֵשׁ לֹֽא תַחְמֹד… (the graven images of their gods you shall burn with fire — Deut 7:25) |
| seven_nations_case | case | שִׁבְעָה גוֹיִם (seven nations — Deut 7:1) |
| grace_commanded | statute | כִּי יְהוָה אֱלֹהֶיךָ מְבִֽיאֲךָ אֶל אֶרֶץ טוֹבָה אֶרֶץ… (for the LORD your God brings you to a good land — Deut 8:7) |
| forgetting_warned | statute | הִשָּׁמֶר לְךָ פֶּן תִּשְׁכַּח אֶת יְהוָה אֱלֹהֶיךָ… (take heed to yourself lest you forget the LORD your God — Deut 8:11) |
| perishing_testified | statute | וְהָיָה אִם שָׁכֹחַ תִּשְׁכַּח אֶת יְהוָה אֱלֹהֶיךָ… (and it shall be, if you surely forget the LORD your God — Deut 8:19) |
| good_land_case | case | אֶרֶץ טוֹבָה (a good land — Deut 8:7) |
| prayed_for_aaron | act | וּֽבְאַהֲרֹן הִתְאַנַּף יְהוָה מְאֹד לְהַשְׁמִידוֹ… (and with Aaron the LORD was very angry, to destroy him; and I prayed for Aaron also at that time — Deut 9:20) |
| not_righteousness_case | case | לֹא בְצִדְקָתְךָ (not for your righteousness — Deut 9:5) |
| fragments_placed_in_the_ark | act | וְאֶכְתֹּב עַל הַלֻּחֹת אֶת הַדְּבָרִים אֲשֶׁר הָיוּ עַל… (and I will write on the tablets the words that were on the first tablets which you broke, and you shall put them in the ark — Deut 10:2) |
| aaron_buried | act | וּבְנֵי יִשְׂרָאֵל נָֽסְעוּ מִבְּאֵרֹת בְּנֵי יַעֲקָן… (and the children of Israel journeyed from Beeroth‑bene‑jaakan to Moserah; there Aaron died, and he was buried there, and Eleazar his son ministered as priest in his stead — Deut 10:6) |
| demand_declared | statute | וְעַתָּה יִשְׂרָאֵל מָה יְהוָה אֱלֹהֶיךָ שֹׁאֵל מֵעִמָּךְ… (and now, Israel, what does the LORD your God ask of you, but to fear the LORD your God, to walk in all His ways, and to love Him, and to serve the LORD your God with all your heart and with all your soul — Deut 10:12) |
| heart_circumcision_commanded | statute | וּמַלְתֶּם אֵת עָרְלַת לְבַבְכֶם וְעָרְפְּכֶם לֹא תַקְשׁוּ… (and you shall circumcise the foreskin of your heart, and your neck you shall not stiffen any more — Deut 10:16) |
| stranger_love_commanded | statute | כִּי יְהוָה אֱלֹֽהֵיכֶם הוּא אֱלֹהֵי הָֽאֱלֹהִים וַאֲדֹנֵי… (for the LORD your God is the God of gods and the Lord of lords, the great, the mighty and the awesome God, who lifts no face and takes no bribe — Deut 10:17) |
| cleaving_commanded | statute | אֶת יְהוָה אֱלֹהֶיךָ תִּירָא אֹתוֹ תַעֲבֹד וּבוֹ תִדְבָּק… (the LORD your God you shall fear, Him you shall serve, and to Him you shall cleave, and by His name you shall swear — Deut 10:20) |
| second_tablets_case | case | פְּסָל לְךָ שְׁנֵֽי לֻוחֹת אֲבָנִים (hew for yourself two tablets of stone — Deut 10:1) |
| second_paragraph_declared | statute | וְהָיָה אִם שָׁמֹעַ תִּשְׁמְעוּ אֶל מִצְוֺתַי אֲשֶׁר… (and it shall be, if you hearken, hearken to My commandments which I command you this day, to love the LORD your God and to serve Him with all your heart and with all your soul — Deut 11:13) |
| blessing_and_curse_set | statute | רְאֵה אָנֹכִי נֹתֵן לִפְנֵיכֶם הַיּוֹם בְּרָכָה וּקְלָלָֽה (see, I set before you today a blessing and a curse — Deut 11:26) |
| blessing_curse_case | case | רְאֵה אָנֹכִי נֹתֵן לִפְנֵיכֶם הַיּוֹם בְּרָכָה וּקְלָלָֽה (see, I set before you today a blessing and a curse — Deut 11:26) |
| demolition_restated | statute | אֵלֶּה הַֽחֻקִּים וְהַמִּשְׁפָּטִים אֲשֶׁר תִּשְׁמְרוּן… (these are the statutes and the judgments which you shall keep to do in the land which the LORD, the God of your fathers, has given you to possess — Deut 12:1) |
| place_chosen_declared | statute | כִּי אִֽם אֶל הַמָּקוֹם אֲשֶׁר יִבְחַר יְהוָה אֱלֹֽהֵיכֶם… (but to the place which the LORD your God will choose from all your tribes to put His name there — His dwelling you shall seek, and there you shall come — Deut 12:5) |
| profane_slaughter_permitted | statute | רַק בְּכָל אַוַּת נַפְשְׁךָ תִּזְבַּח וְאָכַלְתָּ בָשָׂר… (only, with all the desire of your soul you may slaughter and eat flesh according to the blessing of the LORD your God which He has given you, in all your gates — Deut 12:15) |
| nations_cut_off_warned | statute | כִּֽי יַכְרִית יְהוָה אֱלֹהֶיךָ אֶת הַגּוֹיִם אֲשֶׁר אַתָּה… (when the LORD your God cuts off the nations whither you go to dispossess them, and you dispossess them and dwell in their land — Deut 12:29) |
| place_name_case | case | כִּי אִֽם אֶל הַמָּקוֹם אֲשֶׁר יִבְחַר יְהוָה אֱלֹֽהֵיכֶם… (but to the place which the LORD your God will choose from all your tribes to put His name there — Deut 12:5) |
| word_sealed | statute | אֵת כָּל הַדָּבָר אֲשֶׁר אָנֹכִי מְצַוֶּה אֶתְכֶם אֹתוֹ… (all the word that I command you, it you shall keep to do; you shall not add to it nor take from it — Deut 13:1) |
| prophet_test_declared | statute | כִּֽי יָקוּם בְּקִרְבְּךָ נָבִיא אוֹ חֹלֵם חֲלוֹם וְנָתַן… (when a prophet arises among you, or a dreamer of a dream, and gives you a sign or a wonder — Deut 13:2) |
| inciter_law_declared | statute | כִּי יְסִֽיתְךָ אָחִיךָ בֶן אִמֶּךָ אֽוֹ בִנְךָ אֽוֹ… (when your brother, the son of your mother, or your son or your daughter or the wife of your bosom or your friend who is as your own soul entices you in secret — Deut 13:7) |
| condemned_city_law_declared | statute | כִּֽי תִשְׁמַע בְּאַחַת עָרֶיךָ אֲשֶׁר יְהוָה אֱלֹהֶיךָ… (when you hear in one of your cities which the LORD your God gives you to dwell there, saying — Deut 13:13) |
| seducers_case | case | יָצְאוּ אֲנָשִׁים בְּנֵֽי בְלִיַּעַל מִקִּרְבֶּךָ… (men, sons of Belial, have gone out from your midst and have drawn away the inhabitants of their city — Deut 13:14) |
| sons_and_mourning_declared | statute | בָּנִים אַתֶּם לַֽיהוָה אֱלֹהֵיכֶם לֹא תִתְגֹּֽדְדוּ וְלֹֽא… (sons you are to the LORD your God; you shall not cut yourselves nor make baldness between your eyes for the dead — Deut 14:1) |
| food_law_declared | statute | לֹא תֹאכַל כָּל תּוֹעֵבָֽה (you shall not eat any abomination — Deut 14:3) |
| carcass_and_kid_declared | statute | לֹא תֹאכְלוּ כָל נְבֵלָה לַגֵּר אֲשֶׁר בִּשְׁעָרֶיךָ… (you shall not eat any carcass; to the sojourner in your gates you may give it that he eat it, or sell it to a foreigner — Deut 14:21) |
| second_tithe_declared | statute | עַשֵּׂר תְּעַשֵּׂר אֵת כָּל תְּבוּאַת זַרְעֶךָ הַיֹּצֵא… (tithe, you shall tithe all the yield of your seed that comes out of the field year by year — Deut 14:22) |
| third_year_tithe_declared | statute | מִקְצֵה שָׁלֹשׁ שָׁנִים תּוֹצִיא אֶת כָּל מַעְשַׂר… (at the end of three years you shall bring out all the tithe of your yield in that year, and lay it up within your gates — Deut 14:28) |
| food_tithe_case | case | אַךְ אֶת זֶה לֹא תֹֽאכְלוּ מִמַּֽעֲלֵי הַגֵּרָה… (but these you shall not eat of those that chew the cud or part the cloven hoof: the camel, the hare and the coney — Deut 14:7) |
| release_law_declared | statute | מִקֵּץ שֶֽׁבַע שָׁנִים תַּעֲשֶׂה שְׁמִטָּֽה (at the end of seven years you shall make a release — Deut 15:1) |
| hand_opening_commanded | statute | כִּֽי יִהְיֶה בְךָ אֶבְיוֹן מֵאַחַד אַחֶיךָ בְּאַחַד… (open, you shall open your hand to him — Deut 15:7) |
| hebrew_slave_law_declared | statute | כִּֽי יִמָּכֵר לְךָ אָחִיךָ הָֽעִבְרִי אוֹ הָֽעִבְרִיָּה… (if your brother, a Hebrew man or a Hebrew woman, be sold to you — Deut 15:12) |
| firstling_law_declared | statute | כָּֽל הַבְּכוֹר אֲשֶׁר יִוָּלֵד בִּבְקָרְךָ וּבְצֹֽאנְךָ… (every firstling male that is born of your herd and of your flock you shall sanctify to the LORD your God — Deut 15:19) |
| release_firstborn_case | case | כִּֽי יִמָּכֵר לְךָ אָחִיךָ הָֽעִבְרִי אוֹ הָֽעִבְרִיָּה… (if your brother, a Hebrew man or a Hebrew woman, be sold to you, he shall serve you six years — Deut 15:12) |
| passover_at_the_place_declared | statute | שָׁמוֹר אֶת חֹדֶשׁ הָאָבִיב וְעָשִׂיתָ פֶּסַח לַיהוָה… (observe the month of Aviv and keep the Passover — Deut 16:1) |
| weeks_and_booths_declared | statute | שִׁבְעָה שָׁבֻעֹת תִּסְפָּר לָךְ מֵהָחֵל חֶרְמֵשׁ בַּקָּמָה… (seven weeks you shall count for yourself — Deut 16:9) |
| three_pilgrimages_declared | statute | שָׁלוֹשׁ פְּעָמִים בַּשָּׁנָה יֵרָאֶה כָל זְכוּרְךָ אֶת… (three times a year all your males shall appear — Deut 16:16) |
| judges_in_every_gate_commanded | statute | שֹׁפְטִים וְשֹֽׁטְרִים תִּֽתֶּן לְךָ בְּכָל שְׁעָרֶיךָ… (judges and officers you shall set for yourself in all your gates — Deut 16:18) |
| asherah_and_pillar_barred | statute | לֹֽא תִטַּע לְךָ אֲשֵׁרָה כָּל עֵץ אֵצֶל מִזְבַּח יְהוָה… (you shall not plant for yourself an asherah of any tree beside the altar — Deut 16:21) |
| blemished_sacrifice_barred | statute | לֹא תִזְבַּח לַיהוָה אֱלֹהֶיךָ שׁוֹר וָשֶׂה אֲשֶׁר יִהְיֶה… (you shall not sacrifice to the LORD your God an ox or a sheep which has a blemish — Deut 17:1) |
| idolater_trial_declared | statute | כִּֽי יִמָּצֵא בְקִרְבְּךָ בְּאַחַד שְׁעָרֶיךָ אֲשֶׁר… (when there is found in your midst, in one of your gates, a man or a woman — Deut 17:2) |
| high_court_declared | statute | כִּי יִפָּלֵא מִמְּךָ דָבָר לַמִּשְׁפָּט בֵּֽין דָּם לְדָם… (when a matter is too hard for you in judgment — Deut 17:8) |
| king_law_declared | statute | כִּֽי תָבֹא אֶל הָאָרֶץ אֲשֶׁר יְהוָה אֱלֹהֶיךָ נֹתֵן לָךְ… (when you come into the land which the LORD your God gives you — Deut 17:14) |
| priests_dues_declared | statute | לֹֽא יִהְיֶה לַכֹּהֲנִים הַלְוִיִּם כָּל שֵׁבֶט לֵוִי חֵלֶק… (the priests the Levites, all the tribe of Levi, shall have no portion or inheritance with Israel — Deut 18:1) |
| levite_at_the_place_declared | statute | וְכִֽי יָבֹא הַלֵּוִי מֵאַחַד שְׁעָרֶיךָ מִכָּל יִשְׂרָאֵל… (and when the Levite comes from one of your gates — Deut 18:6) |
| diviners_barred | statute | כִּי אַתָּה בָּא אֶל הָאָרֶץ אֲשֶׁר יְהוָה אֱלֹהֶיךָ נֹתֵן… (when you come into the land which the LORD your God gives you, you shall not learn to do the abominations — Deut 18:9) |
| prophet_law_declared | statute | נָבִיא מִקִּרְבְּךָ מֵאַחֶיךָ כָּמֹנִי יָקִים לְךָ יְהוָה… (a prophet from your midst, of your brothers, like me, the LORD your God will raise up for you — Deut 18:15) |
| refuge_cities_declared | statute | כִּֽי יַכְרִית יְהוָה אֱלֹהֶיךָ אֶת הַגּוֹיִם אֲשֶׁר יְהוָה… (when the LORD your God cuts off the nations whose land the LORD your God gives you — Deut 19:1) |
| manslayer_and_murderer_declared | statute | וְזֶה דְּבַר הָרֹצֵחַ אֲשֶׁר יָנוּס שָׁמָּה וָחָי אֲשֶׁר… (and this is the word of the manslayer who flees there and lives — Deut 19:4) |
| landmark_declared | statute | לֹא תַסִּיג גְּבוּל רֵֽעֲךָ אֲשֶׁר גָּבְלוּ רִאשֹׁנִים… (you shall not move your neighbor's landmark which the first ones bounded — Deut 19:14) |
| witnesses_law_declared | statute | לֹֽא יָקוּם עֵד אֶחָד בְּאִישׁ לְכָל עָוֺן וּלְכָל חַטָּאת… (one witness shall not rise against a man for any iniquity or any sin — Deut 19:15) |
| war_speech_declared | statute | כִּֽי תֵצֵא לַמִּלְחָמָה עַל אֹיְבֶיךָ וְֽרָאִיתָ סוּס… (when you go out to war against your enemies and see horse and chariot, a people more than you — Deut 20:1) |
| siege_law_declared | statute | כִּֽי תִקְרַב אֶל עִיר לְהִלָּחֵם עָלֶיהָ וְקָרָאתָ אֵלֶיהָ… (when you draw near to a city to fight against it, you shall call to it for peace — Deut 20:10) |
| seven_nations_herem_declared | statute | רַק מֵעָרֵי הָֽעַמִּים הָאֵלֶּה אֲשֶׁר יְהוָה אֱלֹהֶיךָ… (only of the cities of these peoples which the LORD your God gives you for an inheritance you shall let no breath live — Deut 20:16) |
| siege_trees_declared | statute | כִּֽי תָצוּר אֶל עִיר יָמִים רַבִּים לְֽהִלָּחֵם עָלֶיהָ… (when you besiege a city many days to fight against it to seize it, you shall not destroy its trees — Deut 20:19) |
| heifer_rite_declared | statute | כִּי יִמָּצֵא חָלָל בָּאֲדָמָה אֲשֶׁר יְהוָה אֱלֹהֶיךָ… (when one is found slain in the land which the LORD your God gives you to possess, lying in the field, and it is not known who smote him — Deut 21:1) |
| captive_wife_declared | statute | כִּֽי תֵצֵא לַמִּלְחָמָה עַל אֹיְבֶיךָ וּנְתָנוֹ יְהוָה… (when you go out to war against your enemies and the LORD your God gives them into your hand and you take them captive — Deut 21:10) |
| firstborn_portion_declared | statute | כִּֽי תִהְיֶיןָ לְאִישׁ שְׁתֵּי נָשִׁים הָאַחַת אֲהוּבָה… (when a man has two wives, the one loved and the one hated — Deut 21:15) |
| rebellious_son_declared | statute | כִּֽי יִהְיֶה לְאִישׁ בֵּן סוֹרֵר וּמוֹרֶה אֵינֶנּוּ… (when a man has a stubborn and rebellious son who hears not the voice of his father or the voice of his mother — Deut 21:18) |
| hanged_burial_declared | statute | וְכִֽי יִהְיֶה בְאִישׁ חֵטְא מִשְׁפַּט מָוֶת וְהוּמָת… (when a man has committed a sin worthy of death and is put to death, and you hang him on a tree — Deut 21:22) |
| lost_thing_declared | statute | לֹֽא תִרְאֶה אֶת שׁוֹר אָחִיךָ אוֹ אֶת שֵׂיוֹ נִדָּחִים… (you shall not see your brother's ox or his sheep straying and hide yourself from them: return, you shall return them to your brother — Deut 22:1) |
| garments_nest_parapet_declared | statute | לֹא יִהְיֶה כְלִי גֶבֶר עַל אִשָּׁה וְלֹא יִלְבַּשׁ גֶּבֶר… (a man's gear shall not be on a woman, and a man shall not put on a woman's garment — Deut 22:5) |
| mixtures_tassels_declared | statute | לֹא תִזְרַע כַּרְמְךָ כִּלְאָיִם פֶּן תִּקְדַּשׁ הַֽמְלֵאָה… (you shall not sow your vineyard with two kinds, lest the fullness be forfeited, the seed which you sow and the produce of the vineyard — Deut 22:9) |
| slandered_bride_declared | statute | כִּֽי יִקַּח אִישׁ אִשָּׁה וּבָא אֵלֶיהָ וּשְׂנֵאָֽהּ (when a man takes a wife and goes in to her and hates her — Deut 22:13) |
| adultery_betrothed_seducer_declared | statute | כִּֽי יִמָּצֵא אִישׁ שֹׁכֵב עִם אִשָּׁה בְעֻֽלַת בַּעַל… (when a man is found lying with a woman married to a husband, they shall both die — Deut 22:22) |
| fathers_wife_assembly_declared | statute | לֹא יִקַּח אִישׁ אֶת אֵשֶׁת אָבִיו וְלֹא יְגַלֶּה כְּנַף… (a man shall not take his father's wife, and shall not uncover his father's skirt — Deut 23:1) |
| camp_holiness_declared | statute | כִּֽי תֵצֵא מַחֲנֶה עַל אֹיְבֶיךָ וְנִשְׁמַרְתָּ מִכֹּל… (when the camp goes out against your enemies, you shall keep yourself from every evil thing — Deut 23:10) |
| slave_hire_interest_declared | statute | לֹא תַסְגִּיר עֶבֶד אֶל אֲדֹנָיו אֲשֶׁר יִנָּצֵל אֵלֶיךָ… (you shall not deliver a slave to his master who escapes to you from his master — Deut 23:16) |
| vows_law_declared | statute | כִּֽי תִדֹּר נֶדֶר לַיהוָה אֱלֹהֶיךָ לֹא תְאַחֵר… (when you vow a vow to the LORD your God, you shall not delay to pay it — Deut 23:22) |
| laborer_vineyard_grain_declared | statute | כִּי תָבֹא בְּכֶרֶם רֵעֶךָ וְאָכַלְתָּ עֲנָבִים… (when you come into your neighbor's vineyard, you may eat grapes to your fill as you desire, but into your vessel you shall not put — Deut 23:25) |
| divorce_declared | statute | כִּֽי יִקַּח אִישׁ אִשָּׁה וּבְעָלָהּ וְהָיָה אִם לֹא… (when a man takes a wife and marries her, and it comes to pass that she finds no favor in his eyes because he found in her an unseemly thing, he shall write her a bill of cutting‑off — Deut 24:1) |
| newlywed_millstone_kidnapper_declared | statute | כִּֽי יִקַּח אִישׁ אִשָּׁה חֲדָשָׁה לֹא יֵצֵא בַּצָּבָא… (when a man takes a new wife, he shall not go out with the army nor shall any matter pass over him; he shall be free for his house one year — Deut 24:5) |
| leprosy_miriam_declared | statute | הִשָּׁמֶר בְּנֶֽגַע הַצָּרַעַת לִשְׁמֹר מְאֹד וְלַעֲשׂוֹת… (take heed in the plague of leprosy to keep very carefully and to do according to all that the Levite priests teach you — Deut 24:8) |
| pledge_wage_declared | statute | כִּֽי תַשֶּׁה בְרֵֽעֲךָ מַשַּׁאת מְאוּמָה לֹא תָבֹא אֶל… (when you lend your neighbor any loan, you shall not go into his house to take his pledge — Deut 24:10) |
| fathers_sons_stranger_gleanings_declared | statute | לֹֽא יוּמְתוּ אָבוֹת עַל בָּנִים וּבָנִים לֹא יוּמְתוּ עַל… (fathers shall not be put to death for sons, and sons shall not be put to death for fathers; each shall be put to death in his own sin — Deut 24:16) |
| lashes_declared | statute | כִּֽי יִהְיֶה רִיב בֵּין אֲנָשִׁים וְנִגְּשׁוּ אֶל… (when there is a dispute between men and they come to judgment and they judge them, and they justify the righteous and condemn the wicked — Deut 25:1) |
| muzzle_declared | statute | לֹא תַחְסֹם שׁוֹר בְּדִישֽׁוֹ (you shall not muzzle an ox in its treading — Deut 25:4) |
| levirate_declared | statute | כִּֽי יֵשְׁבוּ אַחִים יַחְדָּו וּמֵת אַחַד מֵהֶם וּבֵן… (when brothers dwell together and one of them dies and he has no son, the wife of the dead shall not be outside to a stranger's man — Deut 25:5) |
| wrestlers_weights_declared | statute | כִּֽי יִנָּצוּ אֲנָשִׁים יַחְדָּו אִישׁ וְאָחִיו וְקָֽרְבָה… (when men strive together, a man and his brother, and the wife of the one draws near to deliver her husband from the hand of him who strikes him — Deut 25:11) |
| amalek_remembrance_declared | statute | זָכוֹר אֵת אֲשֶׁר עָשָׂה לְךָ עֲמָלֵק בַּדֶּרֶךְ… (remember what Amalek did to you in the way when you came out of Egypt — Deut 25:17) |
| first_fruits_declared | statute | וְהָיָה כִּֽי תָבוֹא אֶל הָאָרֶץ אֲשֶׁר יְהוָה אֱלֹהֶיךָ… (when you come into the land which the LORD your God gives you for an inheritance and possess it and dwell in it — Deut 26:1) |
| tithe_confession_declared | statute | כִּי תְכַלֶּה לַעְשֵׂר אֶת כָּל מַעְשַׂר תְּבוּאָתְךָ… (when you have finished tithing all the tithe of your yield in the third year, the year of the tithe — Deut 26:12) |
| covenant_formula_declared | statute | הַיּוֹם הַזֶּה יְהוָה אֱלֹהֶיךָ מְצַוְּךָ לַעֲשׂוֹת אֶת… (this day the LORD your God commands you to do these statutes and judgments; you shall keep and do them with all your heart and with all your soul — Deut 26:16) |
| stones_altar_declared | statute | וַיְצַו מֹשֶׁה וְזִקְנֵי יִשְׂרָאֵל אֶת הָעָם לֵאמֹר שָׁמֹר… (and Moses and the elders of Israel commanded the people saying: keep all the commandment which I command you this day — Deut 27:1) |
| people_this_day_declared | statute | וַיְדַבֵּר מֹשֶׁה וְהַכֹּהֲנִים הַלְוִיִּם אֶל כָּל… (and Moses and the priests the Levites spoke to all Israel saying: be silent and hear, O Israel: this day you have become a people to the LORD your God — Deut 27:9) |
| gerizim_ebal_tribes_declared | statute | וַיְצַו מֹשֶׁה אֶת הָעָם בַּיּוֹם הַהוּא לֵאמֹֽר (and Moses commanded the people that day saying: these shall stand to bless the people on Mount Gerizim when you have crossed the Jordan — Deut 27:11) |
| twelve_curses_declared | statute | וְעָנוּ הַלְוִיִּם וְאָֽמְרוּ אֶל כָּל אִישׁ יִשְׂרָאֵל… (and the Levites shall answer and say to every man of Israel with a loud voice — Deut 27:14) |
| blessings_condition_declared | statute | וְהָיָה אִם שָׁמוֹעַ תִּשְׁמַע בְּקוֹל יְהוָה אֱלֹהֶיךָ… (and it shall be, if you diligently hearken to the voice of the LORD your God to keep and do all His commandments which I command you this day — Deut 28:1) |
| enemies_storehouses_blessing_declared | statute | יִתֵּן יְהוָה אֶת אֹיְבֶיךָ הַקָּמִים עָלֶיךָ נִגָּפִים… (the LORD will cause your enemies who rise against you to be smitten before you: by one way they shall come out against you and by seven ways they shall flee before you — Deut 28:7) |
| holy_people_fear_declared | statute | יְקִֽימְךָ יְהוָה לוֹ לְעַם קָדוֹשׁ כַּאֲשֶׁר נִֽשְׁבַּֽע… (the LORD will establish you as a holy people to Himself, as He swore to you, if you keep the commandments of the LORD your God and walk in His ways — Deut 28:9) |
| heavens_treasure_lending_declared | statute | וְהוֹתִֽרְךָ יְהוָה לְטוֹבָה בִּפְרִי בִטְנְךָ וּבִפְרִי… (the LORD will make you plenteous in goods, in the fruit of your womb, the fruit of your beast and the fruit of your ground, on the ground which the LORD swore to your fathers to give you — Deut 28:11) |
| curses_condition_declared | statute | וְהָיָה אִם לֹא תִשְׁמַע בְּקוֹל יְהוָה אֱלֹהֶיךָ לִשְׁמֹר… (and it shall be, if you will not hearken to the voice of the LORD your God to keep and do all His commandments and His statutes which I command you this day — Deut 28:15) |
| curse_diseases_brass_declared | statute | יְשַׁלַּח יְהוָה בְּךָ אֶת הַמְּאֵרָה אֶת הַמְּהוּמָה וְאֶת… (the LORD will send upon you the curse, the confusion and the rebuke in all that you put your hand to do, until you are destroyed and until you perish quickly, because of the evil of your doings, that you have forsaken Me — Deut 28:20) |
| defeat_carcass_boil_madness_declared | statute | יִתֶּנְךָ יְהוָה נִגָּף לִפְנֵי אֹיְבֶיךָ בְּדֶרֶךְ אֶחָד… (the LORD will cause you to be smitten before your enemies: by one way you shall go out against him and by seven ways you shall flee before him, and you shall be a horror to all the kingdoms of the earth — Deut 28:25) |
| wife_house_vineyard_king_taken_declared | statute | אִשָּׁה תְאָרֵשׂ וְאִישׁ אַחֵר ישגלנה בַּיִת תִּבְנֶה וְלֹא… (a wife you shall betroth and another man shall lie with her; a house you shall build and not dwell in it; a vineyard you shall plant and not use its fruit — Deut 28:30) |
| harvests_failed_stranger_head_declared | statute | זֶרַע רַב תּוֹצִיא הַשָּׂדֶה וּמְעַט תֶּאֱסֹף כִּי… (much seed you shall carry out to the field and little gather in, for the locust shall consume it — Deut 28:38) |
| curses_pursue_iron_yoke_declared | statute | וּבָאוּ עָלֶיךָ כָּל הַקְּלָלוֹת הָאֵלֶּה וּרְדָפוּךָ… (and all these curses shall come upon you and pursue you and overtake you until you are destroyed, because you did not hearken to the voice of the LORD your God to keep His commandments and His statutes which He commanded you — Deut 28:45) |
| eagle_nation_siege_declared | statute | יִשָּׂא יְהוָה עָלֶיךָ גּוֹי מֵרָחוֹק מִקְצֵה הָאָרֶץ… (the LORD will bring a nation against you from afar, from the end of the earth, as the eagle flies, a nation whose tongue you shall not understand — Deut 28:49) |
| sons_flesh_siege_declared | statute | וְאָכַלְתָּ פְרִֽי בִטְנְךָ בְּשַׂר בָּנֶיךָ וּבְנֹתֶיךָ… (and you shall eat the fruit of your own womb, the flesh of your sons and your daughters whom the LORD your God has given you, in the siege and in the distress with which your enemy shall distress you — Deut 28:53) |
| plagues_scattered_declared | statute | אִם לֹא תִשְׁמֹר לַעֲשׂוֹת אֶת כָּל דִּבְרֵי הַתּוֹרָה… (if you will not keep to do all the words of this law written in this book, to fear this glorious and awesome Name, the LORD your God — Deut 28:58) |
| trembling_ships_covenant_declared | statute | וּבַגּוֹיִם הָהֵם לֹא תַרְגִּיעַ וְלֹא יִהְיֶה מָנוֹחַ… (and among those nations you shall find no rest, and there shall be no rest for the sole of your foot; and the LORD will give you there a trembling heart, failing eyes and a languishing soul — Deut 28:65) |
| moab_recital_declared | statute | וַיִּקְרָא מֹשֶׁה אֶל כָּל יִשְׂרָאֵל וַיֹּאמֶר אֲלֵהֶם… (and Moses called to all Israel and said to them: you have seen all that the LORD did before your eyes in the land of Egypt, to Pharaoh and to all his servants and to all his land — Deut 29:1) |
| covenant_oath_entered_declared | statute | אַתֶּם נִצָּבִים הַיּוֹם כֻּלְּכֶם לִפְנֵי יְהוָה… (you stand this day, all of you, before the LORD your God: your heads, your tribes, your elders and your officers, every man of Israel — Deut 29:9) |
| hidden_idolater_curse_declared | statute | כִּֽי אַתֶּם יְדַעְתֶּם אֵת אֲשֶׁר יָשַׁבְנוּ בְּאֶרֶץ… (for you know how we dwelt in the land of Egypt and how we passed through the nations which you passed — Deut 29:15) |
| land_desolation_answer_declared | statute | וְאָמַר הַדּוֹר הָֽאַחֲרוֹן בְּנֵיכֶם אֲשֶׁר יָקוּמוּ… (and the later generation, your children who rise after you, and the foreigner who comes from a far land, shall say, when they see the plagues of that land and its sicknesses which the LORD has laid upon it — Deut 29:21) |
| hidden_and_revealed_declared | statute | הַנִּסְתָּרֹת לַיהוָה אֱלֹהֵינוּ וְהַנִּגְלֹת לָׄנׄוּׄ… (the hidden things are the LORD our God's, and the revealed are ours and our children's forever, to do all the words of this law — Deut 29:28) |
| return_and_gathering_declared | statute | וְהָיָה כִֽי יָבֹאוּ עָלֶיךָ כָּל הַדְּבָרִים הָאֵלֶּה… (and it shall be, when all these things come upon you, the blessing and the curse which I have set before you, and you take it to heart among all the nations where the LORD your God has driven you — Deut 30:1) |
| heart_circumcised_declared | statute | וּמָל יְהוָה אֱלֹהֶיךָ אֶת לְבָבְךָ וְאֶת לְבַב זַרְעֶךָ… (and the LORD your God will circumcise your heart and the heart of your seed, to love the LORD your God with all your heart and with all your soul, that you may live — Deut 30:6) |
| commandment_near_declared | statute | כִּי הַמִּצְוָה הַזֹּאת אֲשֶׁר אָנֹכִי מְצַוְּךָ הַיּוֹם… (for this commandment which I command you this day is not too hard for you, nor is it far off — Deut 30:11) |
| life_and_death_choice_declared | statute | רְאֵה נָתַתִּי לְפָנֶיךָ הַיּוֹם אֶת הַֽחַיִּים וְאֶת… (see, I have set before you this day life and good, and death and evil — Deut 30:15) |
| crossing_charge_declared | statute | וַיֵּלֶךְ מֹשֶׁה וַיְדַבֵּר אֶת הַדְּבָרִים הָאֵלֶּה אֶל… (and Moses went and spoke these words to all Israel — Deut 31:1) |
| joshua_charged_before_israel | act | וַיִּקְרָא מֹשֶׁה לִֽיהוֹשֻׁעַ וַיֹּאמֶר אֵלָיו לְעֵינֵי… (and Moses called Joshua and said to him in the sight of all Israel: be strong and of good courage, for you shall go with this people into the land which the LORD swore to their fathers to give them, and you shall cause them to inherit it — Deut 31:7) |
| law_written_given | act | וַיִּכְתֹּב מֹשֶׁה אֶת הַתּוֹרָה הַזֹּאת וַֽיִּתְּנָהּ אֶל… (and Moses wrote this law and gave it to the priests the sons of Levi, who carry the ark of the covenant of the LORD, and to all the elders of Israel — Deut 31:9) |
| hakhel_reading_declared | statute | וַיְצַו מֹשֶׁה אוֹתָם לֵאמֹר מִקֵּץ שֶׁבַע שָׁנִים בְּמֹעֵד… (and Moses commanded them saying: at the end of every seven years, at the set time of the year of release, at the feast of booths — Deut 31:10) |
| tent_summons_cloud_appeared | act | וַיֹּאמֶר יְהוָה אֶל מֹשֶׁה הֵן קָרְבוּ יָמֶיךָ לָמוּת… (and the LORD said to Moses: behold, your days approach to die; call Joshua and present yourselves in the tent of meeting, that I may commission him; and Moses and Joshua went and presented themselves in the tent of meeting — Deut 31:14) |
| apostasy_and_hidden_face_foretold | speech | וַיֹּאמֶר יְהוָה אֶל מֹשֶׁה הִנְּךָ שֹׁכֵב עִם אֲבֹתֶיךָ… (and the LORD said to Moses: behold, you shall sleep with your fathers; and this people will rise and whore after the gods of the land where they go to be among them, and will forsake Me and break My covenant which I cut with them — Deut 31:16) |
| song_witness_commanded | speech | וְעַתָּה כִּתְבוּ לָכֶם אֶת הַשִּׁירָה הַזֹּאת וְלַמְּדָהּ… (now therefore write this song for yourselves and teach it to the children of Israel, put it in their mouths, that this song may be for Me a witness against the children of Israel — Deut 31:19) |
| song_written_taught | act | וַיִּכְתֹּב מֹשֶׁה אֶת הַשִּׁירָה הַזֹּאת בַּיּוֹם הַהוּא… (and Moses wrote this song the same day and taught it to the children of Israel — Deut 31:22) |
| joshua_commissioned_at_tent | speech | וַיְצַו אֶת יְהוֹשֻׁעַ בִּן נוּן וַיֹּאמֶר חֲזַק וֶֽאֱמָץ… (and He commissioned Joshua the son of Nun and said: be strong and of good courage, for you shall bring the children of Israel into the land which I swore to them, and I will be with you — Deut 31:23) |
| book_beside_the_ark_declared | statute | וַיְהִי כְּכַלּוֹת מֹשֶׁה לִכְתֹּב אֶת דִּבְרֵי הַתּוֹרָֽה… (and it came to pass, when Moses had finished writing the words of this law in a book, until they were finished — Deut 31:24) |
| assembly_and_song_spoken_declared | statute | הַקְהִילוּ אֵלַי אֶת כָּל זִקְנֵי שִׁבְטֵיכֶם וְשֹׁטְרֵיכֶם… (assemble to me all the elders of your tribes and your officers, that I may speak these words in their ears and call heaven and earth to witness against them — Deut 31:28) |
| song_witnesses_called_declared | speech | הַאֲזִינוּ הַשָּׁמַיִם וַאֲדַבֵּרָה וְתִשְׁמַע הָאָרֶץ… (give ear, O heavens, and I will speak; and let the earth hear the words of my mouth — Deut 32:1) |
| song_crooked_generation_declared | speech | שִׁחֵת לוֹ לֹא בָּנָיו מוּמָם דּוֹר עִקֵּשׁ וּפְתַלְתֹּֽל (is corruption His? no — His children's is the blemish; a perverse and crooked generation — Deut 32:5) |
| song_nations_divided_lords_portion_declared | speech | זְכֹר יְמוֹת עוֹלָם בִּינוּ שְׁנוֹת דּוֹר וָדוֹר שְׁאַל… (remember the days of old, consider the years of many generations; ask your father and he will tell you, your elders and they will say it to you — Deut 32:7) |
| song_found_in_the_desert_declared | speech | יִמְצָאֵהוּ בְּאֶרֶץ מִדְבָּר וּבְתֹהוּ יְלֵל יְשִׁמֹן… (He found him in a desert land, and in the waste, the howling wilderness; He compassed him about, He cared for him, He kept him as the apple of His eye — Deut 32:10) |
| song_heights_honey_rock_declared | speech | יַרְכִּבֵהוּ עַל במותי אָרֶץ וַיֹּאכַל תְּנוּבֹת שָׂדָי… (He made him ride on the high places of the earth, and he ate the fruitage of the field; and He made him suck honey out of the crag and oil out of the flinty rock — Deut 32:13) |
| song_jeshurun_fat_kicked_declared | speech | וַיִּשְׁמַן יְשֻׁרוּן וַיִּבְעָט שָׁמַנְתָּ עָבִיתָ… (but Jeshurun grew fat and kicked — you grew fat, you grew thick, you became gross — and he forsook God who made him and contemned the Rock of his salvation — Deut 32:15) |
| song_face_hidden_foolish_nation_declared | speech | וַיַּרְא יְהוָה וַיִּנְאָץ מִכַּעַס בָּנָיו וּבְנֹתָֽיו (and the LORD saw and spurned, from the provoking of His sons and His daughters — Deut 32:19) |
| song_evils_heaped_declared | speech | אַסְפֶּה עָלֵימוֹ רָעוֹת חִצַּי אֲכַלֶּה בָּֽם (I will heap evils upon them, I will spend My arrows upon them — Deut 32:23) |
| song_enemys_boast_declared | speech | אָמַרְתִּי אַפְאֵיהֶם אַשְׁבִּיתָה מֵאֱנוֹשׁ זִכְרָֽם (I said: I would make an end of them, I would make their memory cease from among men — Deut 32:26) |
| song_one_chasing_a_thousand_declared | speech | לוּ חָכְמוּ יַשְׂכִּילוּ זֹאת יָבִינוּ לְאַחֲרִיתָֽם (if they were wise they would understand this, they would discern their latter end — Deut 32:29) |
| song_vengeance_in_store_declared | speech | הֲלֹא הוּא כָּמֻס עִמָּדִי חָתֻם בְּאוֹצְרֹתָֽי (is not this laid up in store with Me, sealed up in My treasuries? — Deut 32:34) |
| song_i_am_he_declared | speech | רְאוּ עַתָּה כִּי אֲנִי אֲנִי הוּא וְאֵין אֱלֹהִים עִמָּדִי… (see now that I, even I, am He, and there is no god with Me; I kill and I make alive, I have wounded and I heal, and there is none that can deliver out of My hand — Deut 32:39) |
| song_spoken_by_moses_and_hoshea | act | וַיָּבֹא מֹשֶׁה וַיְדַבֵּר אֶת כָּל דִּבְרֵי הַשִּׁירָֽה… (and Moses came and spoke all the words of this song in the ears of the people, he and Hoshea the son of Nun — Deut 32:44) |
| set_your_heart_no_empty_matter_declared | statute | וַיֹּאמֶר אֲלֵהֶם שִׂימוּ לְבַבְכֶם לְכָל הַדְּבָרִים… (set your heart to all the words which I testify against you this day, that you may command your children to observe to do all the words of this law — Deut 32:46) |
| nebo_summons_die_as_aaron | speech | וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה בְּעֶצֶם הַיּוֹם הַזֶּה לֵאמֹֽר (and the LORD spoke to Moses that selfsame day, saying — Deut 32:48) |
| meribah_trespass_not_go_there_declared | speech | עַל אֲשֶׁר מְעַלְתֶּם בִּי בְּתוֹךְ בְּנֵי יִשְׂרָאֵל… (because you trespassed against Me in the midst of the children of Israel at the waters of Meribath‑kadesh, in the wilderness of Zin; because you did not sanctify Me in the midst of the children of Israel — Deut 32:51) |
| moses_blessed_israel_before_his_death | act | וְזֹאת הַבְּרָכָה אֲשֶׁר בֵּרַךְ מֹשֶׁה אִישׁ הָאֱלֹהִים… (and this is the blessing which Moses the man of God blessed the children of Israel before his death — Deut 33:1) |
| blessing_prologue_law_and_king_declared | speech | אַף חֹבֵב עַמִּים כָּל קְדֹשָׁיו בְּיָדֶךָ וְהֵם תֻּכּוּ… (yea, He loves the peoples, all His holy ones are in Your hand; and they sat down at Your feet, receiving of Your words — Deut 33:3) |
| blessing_reuben_and_judah_declared | speech | יְחִי רְאוּבֵן וְאַל יָמֹת וִיהִי מְתָיו מִסְפָּֽר (let Reuben live, and not die, and let his men be a number — Deut 33:6) |
| blessing_levi_declared | speech | וּלְלֵוִי אָמַר תֻּמֶּיךָ וְאוּרֶיךָ לְאִישׁ חֲסִידֶךָ… (Your Thummim and Your Urim be with Your pious man, whom You proved at Massah, with whom You strove at the waters of Meribah — Deut 33:8) |
| blessing_benjamin_declared | speech | לְבִנְיָמִן אָמַר יְדִיד יְהֹוָה יִשְׁכֹּן לָבֶטַח עָלָיו… (of Benjamin he said: the beloved of the LORD shall dwell in safety by Him; He covers him all the day, and He dwells between his shoulders — Deut 33:12) |
| blessing_joseph_declared | speech | וּלְיוֹסֵף אָמַר מְבֹרֶכֶת יְהֹוָה אַרְצוֹ מִמֶּגֶד… (of Joseph he said: blessed of the LORD be his land; for the precious things of heaven, for the dew, and for the deep that couches beneath — Deut 33:13) |
| blessing_zebulun_and_issachar_declared | speech | וְלִזְבוּלֻן אָמַר שְׂמַח זְבוּלֻן בְּצֵאתֶךָ וְיִשָּׂשכָר… (of Zebulun he said: rejoice, Zebulun, in your going out, and Issachar, in your tents — Deut 33:18) |
| blessing_gad_declared | speech | וּלְגָד אָמַר בָּרוּךְ מַרְחִיב גָּד כְּלָבִיא שָׁכֵן… (of Gad he said: blessed be He that enlarges Gad; he dwells as a lioness, and tears the arm, yea, the crown of the head — Deut 33:20) |
| blessing_dan_naphtali_asher_declared | speech | וּלְדָן אָמַר דָּן גּוּר אַרְיֵה יְזַנֵּק מִן הַבָּשָֽׁן (of Dan he said: Dan is a lion's whelp, that leaps forth from Bashan — Deut 33:22) |
| blessing_rider_of_the_heaven_declared | speech | אֵין כָּאֵל יְשֻׁרוּן רֹכֵב שָׁמַיִם בְעֶזְרֶךָ… (there is none like the God of Jeshurun, who rides upon the heaven as your help, and in His excellency on the skies — Deut 33:26) |
| blessing_israel_dwells_alone_declared | speech | וַיִּשְׁכֹּן יִשְׂרָאֵל בֶּטַח בָּדָד עֵין יַעֲקֹב אֶל… (and Israel dwells in safety, the fountain of Jacob alone, in a land of corn and wine; yea, his heavens drop down dew — Deut 33:28) |
| moses_went_up_to_nebo_and_saw_the_land | act | וַיַּעַל מֹשֶׁה מֵֽעַרְבֹת מוֹאָב אֶל הַר נְבוֹ רֹאשׁ… (and Moses went up from the plains of Moab to Mount Nebo, the top of Pisgah, over against Jericho; and the LORD showed him all the land, Gilead as far as Dan — Deut 34:1) |
| oath_land_shown_not_crossed_declared | speech | וַיֹּאמֶר יְהוָה אֵלָיו זֹאת הָאָרֶץ אֲשֶׁר נִשְׁבַּעְתִּי… (and the LORD said to him: this is the land which I swore to Abraham, to Isaac and to Jacob, saying: to your seed I will give it; I have caused you to see it with your eyes, but you shall not cross over there — Deut 34:4) |
| moses_died_and_was_buried | act | וַיָּמָת שָׁם מֹשֶׁה עֶֽבֶד יְהוָה בְּאֶרֶץ מוֹאָב עַל פִּי… (and Moses the servant of the LORD died there in the land of Moab by the mouth of the LORD — Deut 34:5) |
| moses_hundred_and_twenty_israel_wept_thirty_days | act | וּמֹשֶׁה בֶּן מֵאָה וְעֶשְׂרִים שָׁנָה בְּמֹתוֹ לֹֽא… (and Moses was a hundred and twenty years old when he died; his eye was not dim, nor his natural force abated — Deut 34:7) |
| joshua_full_of_the_spirit_israel_hearkened | act | וִֽיהוֹשֻׁעַ בִּן נוּן מָלֵא רוּחַ חָכְמָה כִּֽי סָמַךְ… (and Joshua the son of Nun was full of the spirit of wisdom, for Moses had laid his hands upon him; and the children of Israel hearkened to him, and did as the LORD commanded Moses — Deut 34:9) |
| no_prophet_like_moses_declared | act | וְלֹֽא קָם נָבִיא עוֹד בְּיִשְׂרָאֵל כְּמֹשֶׁה אֲשֶׁר… (and there arose not a prophet since in Israel like Moses, whom the LORD knew face to face — Deut 34:10) |

---
*Computed 2026-10-14 by `structure_census.py`; the text store, the registers and the shelf's English as they stood that day.*

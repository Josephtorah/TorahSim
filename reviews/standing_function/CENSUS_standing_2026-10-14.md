# The standing census — who stands for whom, in the register, the code, the scenes and the text (2026-10-14)

**The question.** When the law pays or punishes on behalf of a dependent party, who receives or answers? The slave's thirty shekels go to his master; the hurt wife's fine is set by her husband; the seduced daughter's bride-price is her father's; the kinsman redeems and receives for the dead; the brother stands for the childless dead. The text writes these as formulas. The engine has no function for them: where a verdict needs the standing party, the person who typed the event put that party into the slot before the law ran. This census lists where, so the list can serve as the docket of a compiled standing function if the owner opens that sitting. Every number is computed by `standing_census.py`; the print is `prints/standing_census_2026-10-14.out`.

**How a party field is sorted.** By the words in its name (the lists DEPENDENT and RELATION in the script): *dependent* — slave, wife, daughter, son, minor, widow, animal, decedent, victim and the like; *relation* — master, husband, father, mother, owner, redeemer, levir, heir, guardian, creditor and the like; *other* — every party that stands for itself (person, priest, offerer, striker).

## A. The register — the 1286 event kinds and their party fields

| sort of field | field slots |
|---|---|
| other | 2403 |
| dependent | 123 |
| relation | 108 |

### A1. Kinds that carry BOTH a dependent and a relation field (30) — the standing is already a typed pair

| event kind | form | dependent fields | relation fields | English |
|---|---|---|---|---|
| acquire_hebrew_slave | case | slave | master | a Hebrew slave acquired — the case clause 'when you buy a Hebrew slave': the six‑year term clock starts (the test scene replays Mishnah Kiddushin 1:2) |
| ox_gores | case | ox, victim, victim_kind | owner | an ox gores — the case clause 'and when an ox gores a man or a woman': the goring count, the forewarned flip, half against full |
| pit_opened | case | victim | owner | a pit opened — the case clause 'and when a man opens a pit, or when a man digs a pit and does not cover it, and an ox or a donkey falls there': the pit's owner pays, the carcass is his — the second of the four damage classes (Mishnah Bava Kamma 1:1) |
| animal_stolen | case | animal | owner | an ox or a sheep stolen — the case clause 'when a man steals an ox or a sheep and slaughters it or sells it': five cattle for the ox, four sheep for the sheep; 'if the theft is surely found in his hand, alive': he pays double — the multiples (Mishnah Bava Kamma 7:1) |
| redeemed_by_deduction | case | slave | master | the slave redeemed by deduction — the maidservant's clause 'and he shall let her be redeemed' applied to the Hebrew slave by comparison (Kiddushin 16a): the remaining years bought out for money, the six‑year exit voided by the buy‑out itself (Mishnah Kiddushin 1:2: 'by years, by the jubilee, by deduction of money') |
| slave_maimed | case | slave | master | a slave maimed — the case clause 'and when a man strikes the eye of his slave or the eye of his maidservant and destroys it, he shall send him free for his eye; and if the tooth of his slave...': the two exemplars generalized to the tips of limbs that do not regenerate (Kiddushin 24a; the twenty‑four of Mishnah Negaim 6:7) |
| firstborn_son | case | son | father | a firstborn son given — the clause 'the firstborn of your sons you shall give to Me': consecrated from the womb; redeemed at five sela to any priest after thirty days (Mishnah Bekhorot 8:1, 8:7-8; Num 18:16) — the Passover engine's firstborn machine called |
| firstling_born | case | animal | owner | a firstling born — the clause 'so you shall do with your ox and your sheep: seven days it shall be with its mother; on the eighth day you shall give it to Me': the eighth‑day TIMER (Lev 22:27 its second seat, one timer at two seats); the donkey's fork by the Passover engine (redeem with a lamb or break its neck) |
| enemys_animal_met | case | animal | owner | an enemy's animal met straying — the case clause 'when you meet the ox of your enemy or his donkey straying, you shall surely return it to him': the return duty, doubled in the verb — even a hundred times (Mishnah Bava Metzia 2:9); the sign and the claimant; the deceiver (2:7) |
| wage_withheld | case | worker, worker_kind | employer | a wage withheld overnight — 'the work of a hired one shall not stay overnight with you until morning': the day‑worker's wage due through the night (the first morning only, then a standing debt), the night‑worker's through the day, the hired man swears and takes in his time, no violation where he never came to claim or was assigned to the shopkeeper, payment in kind not heeded, the hire of beast and tools and land |
| daughter_profaned | case | daughter | father | a daughter profaned to harlotry — 'you shall not profane your daughter to make her a harlot, lest the land go astray and the land fill with scheme': the handover outside marriage, the land straying to its fruits not by one act |
| priest_daughter_whored | case | daughter | father | a priest's daughter profaned by harlotry — the case head 'and the daughter of a priest, when she profanes herself by harlotry, her father she profanes, in fire she shall be burned': the burning by whoring with a husband's bond (the betrothed and the married), not the unmarried, the mode by call to the sanctions engine's burned list |
| terumah_eaten | case | son_alive | husband | the holy food eaten — 'and no stranger shall eat a holy thing, a priest's tenant or a hired man shall not eat a holy thing', 'and a priest, when he acquires a soul, the purchase of his money, he may eat of it, and one born in his house, they may eat of his bread', 'and a priest's daughter, when she becomes a stranger man's, she shall not eat of the heave offering of the holy things', 'and a priest's daughter, when she is a widow or divorced and has no seed and returns to her father's house as in her youth, of her father's bread she may eat', 'and a man, when he eats a holy thing in error, he shall add its fifth to it and give the holy thing to the priest': the feeders' file (the money's purchase and the house‑born eat, the daughter to a stranger barred, the returned daughter fed, the last living feeder decides), the fifth on the erring eater and the principal alone on the deliberate, the thief's double, the workers' fifth |
| brother_sold_as_slave | case | slave | master | a brother sold as a slave — 'and when your brother grows poor with you and is sold to you, you shall not work him with a slave's work', 'as a hireling, as a resident he shall be with you, until the jubilee year he shall serve with you', 'and he shall go out from you, he and his children with him', 'they shall not be sold as a slave is sold', 'and when the hand of a stranger or a resident with you reaches, and your brother grows poor with him and is sold to a resident stranger with you', 'after he is sold he shall have redemption, one of his brothers shall redeem him', 'he shall not rule over him with rigor in your sight', 'and if he is not redeemed by these, he shall go out in the jubilee year, he and his children with him': the hireling status, the jubilee exit as a TIMER with his children, the hireling‑days redemption price (price times remaining over total), the kin ladder at once for the one sold to a gentile, no six‑year exit there (the Exodus term clock imported for the one sold to an Israelite — the library daemon beside), the slave‑market form barred, the bystander's duty in his sight |
| daughter_sold | case | daughter, daughter_age | father, master | a daughter sold as a maidservant — the case clause 'and when a man sells his daughter as a maidservant, she shall not go out as the male slaves go out': a MINOR, sold by her father alone (the mother cannot; she is not sold for her theft nor pierced); she does not go out by the tooth and the eye but by the years, the jubilee and the SIGNS; 'if she is evil in the eyes of her master who did not designate her, he shall let her be redeemed' (designation before redemption; no sale to a foreign people); 'if he designates her for his son — according to the law of the daughters'; 'her food, her clothing and her conjugal right he shall not diminish'; 'if these three he does not do for her, she goes out free, without money' — the two exits, maturity and youth (O7, 2026-09-07) |
| slave_struck_by_master | case | slave, slave_kind | master | a slave struck by his master — the case clause 'and when a man strikes his slave or his maidservant with the rod and he dies under his hand, he shall surely be avenged; but if a day or two days he stands, he shall not be avenged, for he is his money': the Canaanite slave wholly his (the Hebrew, the jointly owned and the half‑free under the general clause), a rod that can kill at a place that can kill, the blow and the death in his domain, avenged by the sword; a day that is like two days — from time to time; the four arms on the slave sold with days reserved (O7, 2026-09-07) |
| estate_divided | case | firstborn | heirs | an estate divided — the exam's case on THE SHARES (Num 27:7; Deut 21:17): the heirs, the firstborn's double (in the father's property, not the mother's — Bava Batra 111b:7; in the held, not the due — Mishnah Bekhorot 8:9, the family engine's cell CALLED; the land of Israel HELD before its assignment — Rabba, 119a:5, the row eretz_yisrael_status), the daughters' three portions (Mishnah Bava Batra 8:3; Sifrei 134:1; R. Eliezer b. Yaakov's fourth), the apportionment's three arms (117a:2-4, the row land_divided_among), the ten parts of Joshua 17:5 (118b:8-10) |
| inheritance_crossed_tribes | case | daughters_of_zelophehad | husband_tribe | an inheritance crossed tribes — the exam's case on THE TRANSFER BAR and its REACH (Num 36:3-9): an heiress marrying into another tribe (the inheritance passes to her husband's tribe — Rebbi's 'only a daughter passes', Sifrei 134:2; the jubilee does not return it — Mishnah Bekhorot 8:10, CALLED), the bar for the generation that divided the land ('this is the thing' — Rava, Bava Batra 120a:10; the silence test 120b:2), its LAPSE on the fifteenth of Av (121a:7; Mishnah Taanit 4:8), the daughters' own permission (Shmuel, 120a:6 — the row daughters_marriage) |
| firstborn_redemption_case | case | animal | owner | a firstborn's redemption asked — the exam's rows on THIS SPAN'S SEATS (the firstborn engine holds Exod 13's): the two‑headed firstborn ten sela by the skull (3:47 — Menachot 37b:1); the means — not slaves, notes, land or consecrated items, and only when the money is in the priest's hand (Mishnah Bekhorot 8:8); the currency five sela Tyrian, the shekel twenty gera (8:7); after thirty days (3:40's month — Bekhorot 49a:6); the gentile partner exempt (3:13 'in Israel' — Mishnah Bekhorot 1:1, 2:1); priests and Levites exempt from the son and the donkey, obligated in the kosher animal (3:45's a‑fortiori, 3:12's 'shall be' — Bekhorot 3b:15, 4b:1, 13a:9); one Levite lamb for many donkeys (4b:6-9); the wilderness‑born's sanctity (THE PARAMETER ROW wilderness_firstborn_sanctity) |
| theft_confessed_case | case | victim | heirs | the confessed theft and its restitution — the exam's case on 5:6-8: the confession, the principal 'at its head', the fifth (its base disputed), the ram after the money; the proselyte who died without heirs (to the priests of the watch); the robber who died on the way; the priest‑thief; the woman equal to the man; R. Natan's creditor's creditor; the fifth on the fifth |
| slandered_bride_declared | statute | when_a_man_takes_a_wife_and_hates_her | the_father_and_the_mother_and_the_elders | the slandered bride declared — 'WHEN A MAN TAKES A WIFE and goes in to her AND HATES HER, and lays charges of words against her and brings out an evil name on her, and says: I took this woman and came near to her and I found not in her the tokens of virginity — then the father of the girl and her mother shall take and bring out the tokens of the girl's virginity to the elders of the city at the gate … and THEY SHALL SPREAD THE GARMENT before the elders of the city. And the elders of that city shall take the man AND CHASTISE HIM, AND FINE HIM A HUNDRED OF SILVER and give it to the father of the girl, because he brought out an evil name on a virgin of Israel; and to him she shall be as a wife, HE MAY NOT SEND HER AWAY ALL HIS DAYS. But if this thing was true, the tokens were not found for the girl: they shall bring out the girl to the door of her father's house and THE MEN OF HER CITY SHALL STONE HER WITH STONES AND SHE SHALL DIE, for she did a folly in Israel to play the harlot in her father's house; and YOU SHALL PURGE THE EVIL FROM YOUR MIDST' (Deut 22:13-21) — the plotting witnesses inside the bride's case: the charge is adultery under betrothal by witnesses (236:1-3 headless, 237:1-3); the girl written as a boy at 22:15-16 (family's Rebekah the precedent); the father and the mother bring the witnesses who refute, they make the matter as clear as a garment (238:1-6); chastise — lashes; a hundred sela (239:1-3 — Onkelos; Mishnah Ketubot 4:3 the convert's daughter); even ugly, never sent away (239:4-5); the men of her city stone her — the stoning rite, the witnesses' hand first; folly in Israel Genesis 34:7's phrase; the purge formula's sixth seat of nine (240:1-6, 241:1-4): the line writes slander_fine_commanded and unchaste_bride_stoning_commanded (STATUSES) and slanderer_divorce_barred (a BLOCK) on israel_people |
| divorce_declared | statute | when_a_man_takes_a_wife_and_she_finds_no_favor | her_first_husband_may_not_take_her_back | the divorce declared — 'WHEN A MAN TAKES A WIFE and marries her, and it comes to pass that SHE FINDS NO FAVOR IN HIS EYES because he found in her an unseemly thing, HE SHALL WRITE HER A BILL OF CUTTING-OFF AND GIVE IT IN HER HAND AND SEND HER FROM HIS HOUSE; and she goes out of his house AND GOES AND BECOMES ANOTHER MAN'S; and the latter man hates her and writes her a bill of cutting‑off … or the latter man dies who took her to be his wife: HER FIRST HUSBAND WHO SENT HER AWAY MAY NOT TAKE HER AGAIN to be his wife after she has been defiled, for it is an abomination before the LORD; and YOU SHALL NOT CAUSE THE LAND TO SIN which the LORD your God gives you for an inheritance' (Deut 24:1-4) — THE NEW FAMILY (no cell of the tape holds the bill; 21:14's release the one earlier mention); THE GROUNDS — the school of Shammai, the school of Hillel, R. Akiva three arms (268:1-3, 269:1-14 the walk's largest headless piska — Mishnah Gittin 9:10 in the spine's own Hebrew); written for her name (Gittin 3:1 in the Hebrew); a writing, not on what is attached to the ground (Gittin 2:4); a cutting between him and her, the condition that ends is a divorce; whoever stipulates against the Torah his condition is void (269:7-8); into her house or her courtyard divorced, into his not even in the bed (Gittin 8:1 in the Hebrew at 269:14); Onkelos a bill of release; the two exits of the second marriage; a woman acquired three ways and freed two, the levirate widow's exits on the same row (270:1-13 — Kiddushin 1:1); defiled to him, not to the priesthood's brother; Jeremiah 3:1 the law as known; the returned husband's wife out from both (Yevamot 10:1); the abomination's seventh seat; the land's sin (271:1): the line writes bill_of_divorce_commanded and divorced_wife_remarriage_permitted (STATUSES), first_husband_retaking_barred and land_caused_to_sin_barred (BLOCKS) on israel_people |
| pledge_wage_declared | statute | you_shall_not_oppress_a_hired_man | righteousness_before_the_lord | the pledge and the wage declared — 'WHEN YOU LEND YOUR NEIGHBOR ANY LOAN, YOU SHALL NOT GO INTO HIS HOUSE TO TAKE HIS PLEDGE; OUTSIDE YOU SHALL STAND, and the man to whom you lend shall bring out the pledge to you outside. And if he is a poor man, you shall not sleep with his pledge: RETURN, YOU SHALL RETURN HIM THE PLEDGE WHEN THE SUN SETS, that he sleep in his garment and bless you; AND IT SHALL BE RIGHTEOUSNESS TO YOU BEFORE THE LORD YOUR GOD. YOU SHALL NOT OPPRESS A HIRED MAN, POOR AND NEEDY, of your brothers or of your sojourner in your land in your gates: ON HIS DAY YOU SHALL GIVE HIS WAGE, and the sun shall not set on it, for he is poor and lifts his soul to it, lest he cry against you to the LORD AND IT BE SIN IN YOU' (Deut 24:10-15) — only through the court's agent, outside you shall stand (276:1-3 — Mishnah Bava Metzia 9:13: two vessels one taken one left, the pillow by night and the plow by day; the Exodus cell read 24:11 and 24:13 forward; pledge_returned_by_sunset zero on the running world — the reference); the day vessel and the night vessel (277:1-5); righteousness before the throne — Psalm 85:14 (THE HEAVEN ENTRY; Onkelos merit); poor and needy once in the Torah; four prohibitions for one withheld wage (278:1-3 — holiness.wage read 24:14 forward: of your convert yes, your neighbor no); THE WAGE'S TWO WINDOWS — the night's wage all the day, the day's all the night (279:1-4); he climbed the ladder and hung from the tree for it; the two cries — cry_heard and bears_sin 15:9's the tape's references, the formula's third seat: the line writes poor_mans_pledge_return_commanded and hireling_wage_same_day_commanded (STATUSES), pledge_entry_barred and hireling_oppression_barred (BLOCKS) and righteousness_before_the_lord (a HEAVEN entry) on israel_people |
| fathers_sons_stranger_gleanings_declared | statute | remember_that_you_were_a_slave | fathers_shall_not_die_for_sons | fathers and sons, the stranger and the gleanings declared — 'FATHERS SHALL NOT BE PUT TO DEATH FOR SONS, and sons shall not be put to death for fathers; EACH SHALL BE PUT TO DEATH IN HIS OWN SIN. YOU SHALL NOT WREST THE JUDGMENT OF A SOJOURNER OR AN ORPHAN, and YOU SHALL NOT TAKE THE WIDOW'S GARMENT IN PLEDGE; and you shall remember that you were a slave in Egypt … WHEN YOU REAP YOUR HARVEST IN YOUR FIELD AND FORGET A SHEAF IN THE FIELD, YOU SHALL NOT TURN BACK TO TAKE IT: for the sojourner, the orphan and the widow it shall be, that the LORD your God may bless you in all the work of your hands. WHEN YOU BEAT YOUR OLIVE TREE, YOU SHALL NOT GO OVER THE BOUGHS AFTER YOU … WHEN YOU GATHER YOUR VINEYARD, YOU SHALL NOT GLEAN AFTER YOU: for the sojourner, the orphan and the widow it shall be; and you shall remember that you were a slave in the land of Egypt' (Deut 24:16-22) — by the mouth of sons: by the testimony of sons, the relatives disqualified (280:1-3 — Onkelos writing the spine in; Mishnah Sanhedrin 3:4); each in his own sin — 2 KINGS 14:6 QUOTES THE VERSE WHOLE, a run citation ahead, a pointer row owed; the sojourner's judgment 16:19's cell — judgment_wresting_barred the tape's reference; a widow rich or poor (281:1-3); the slave refrain 15:15's line (282:1); forgetting only at the binding (Peah 4:6); the sheaf of two seahs, two sheaves Rabban Gamliel and the sages (283:1-6 — Peah 6:6 in the spine's own Hebrew; the Leviticus cell read 24:19 forward: left_for_the_poor zero on the running world — the reference); the second beating, R. Meir's rod (284:1-6 — Peah 7:2); the small clusters and the fallen grapes Leviticus 19:10's (285:1-4): the line writes stranger_orphan_justice_commanded and forgotten_sheaf_commanded (STATUSES), fathers_for_sons_death_barred, widows_garment_pledge_barred, olive_second_beating_barred and vineyard_gleaning_barred (BLOCKS) on israel_people |
| levirate_declared | statute | the_wife_of_the_dead_not_outside, the_firstborn_on_the_dead_brothers_name | her_husbands_brother_shall_come_upon_her | the levirate declared — 'WHEN BROTHERS DWELL TOGETHER AND ONE OF THEM DIES AND HE HAS NO SON, THE WIFE OF THE DEAD SHALL NOT BE OUTSIDE TO A STRANGER'S MAN: HER HUSBAND'S BROTHER SHALL COME UPON HER AND TAKE HER TO HIM AS A WIFE AND PERFORM THE LEVIR'S DUTY. And THE FIRSTBORN WHICH SHE BEARS SHALL STAND ON THE NAME OF HIS DEAD BROTHER, that his name be not blotted out from Israel. And IF THE MAN DESIRES NOT TO TAKE HIS BROTHER'S WIFE, his brother's wife shall go up to THE GATE TO THE ELDERS and say: my husband's brother refuses to raise a name for his brother in Israel, he will not perform the levir's duty. And the elders of his city shall call him and speak to him; and he stands and says: I desire not to take her. Then his brother's wife shall come near to him before the eyes of the elders AND DRAW OFF HIS SHOE FROM HIS FOOT AND SPIT IN HIS FACE, and answer and say: SO SHALL IT BE DONE TO THE MAN WHO DOES NOT BUILD HIS BROTHER'S HOUSE. And his name shall be called in Israel: THE HOUSE OF HIM WHOSE SHOE WAS DRAWN OFF' (Deut 25:5-10) — THE NEW FAMILY (Genesis 38's levirate the tape's own act at its first seat, levirate_commanded and widow_sent the readback's references; the institution's Sinai seat HERE; the owed edge family -> deut_family paid by this runner's existence); THE CONDITIONS READ FROM THE WORDS — brothers by the father, dwell together in one world (Yevamot 2:1), one of them one bond (Yevamot 3:9), no son a child of any kind — ONE CLAUSE OPENS TWO INSTITUTIONS with Numbers 27:8 (288:1-3); the two exits only (Kiddushin 1:1); YEVAMOT 1:1 IN THE SPINE — the fifteen women who exempt their rivals (288:6); THE FIRSTBORN IS THE ELDEST BROTHER; THE NAME IS THE INHERITANCE — Genesis 48:6, Ruth 4:5 the run's citation ahead (289:1-9); the court of three, the shoe of soft leather (Yevamot 12:1); the three refusal clauses; IN THE HOLY TONGUE (Sotah 7:2); standing (289:3-8, 290:1-4 — Yevamot 12:6); THE RITE'S THREE ACTS AND THE SHOE ESSENTIAL (Yevamot 12:3); the right foot from the leper; THE RECITAL BY 27:15 AHEAD — a pointer row owed (291:1-5); the judges say it, R. Judah all who stand there (291:6-7): the line writes widow_outsider_marriage_barred (a BLOCK), levirate_marriage_commanded, firstborn_on_dead_name_commanded, refusal_at_gate_declared, shoe_loosening_rite_declared and house_of_unshod_named (STATUSES) on israel_people |
| song_nations_divided_lords_portion_declared | speech | when_the_most_high_gave_the_nations_their_inheritance_and_separated_the_sons_of_man, he_set_the_borders_of_the_peoples_by_the_number_of_the_children_of_israel | remember_the_days_of_old_ask_your_father_and_your_elders | the nations divided and the LORD's portion declared — 'REMEMBER THE DAYS OF OLD, consider the years of many generations; ASK YOUR FATHER and he will tell you, YOUR ELDERS and they will say it to you; WHEN THE MOST HIGH GAVE THE NATIONS THEIR INHERITANCE, WHEN HE SEPARATED THE SONS OF MAN, HE SET THE BORDERS OF THE PEOPLES BY THE NUMBER OF THE CHILDREN OF ISRAEL; for THE LORD'S PORTION IS HIS PEOPLE, JACOB THE LOT OF HIS INHERITANCE' (Deut 32:7-9) — the tradition's own warrant (the fathers and the elders the channel); no numeral in the verse, the spine's seventy against Jacob's seventy souls (Genesis 46:27 by CALL); Genesis 11's division the tape's own entries (primeval by CALL — a REFERENCE by the ink's words, the twin a labeled HYPOTHESIS); the portion a NEW status beside the tape's treasured people; at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 32:48's selfsame day THAT day |
| moses_blessed_israel_before_his_death | act | and_this_is_the_blessing_which_moses_the_man_of_god_blessed_the_children_of_israel_before_his_death | the_lord_came_from_sinai_and_rose_from_seir_unto_them_he_shone_from_mount_paran | Moses blessed the children of Israel before his death — the frame's ACT: 'AND THIS IS THE BLESSING WHICH MOSES THE MAN OF GOD BLESSED THE CHILDREN OF ISRAEL BEFORE HIS DEATH; and he said: THE LORD CAME FROM SINAI, and rose from Seir unto them; He shone from mount Paran, and He came from the myriads of holy ones; AT HIS RIGHT HAND A FIERY LAW unto them' (Deut 33:1-2) — 4:44's frame five in order ('and this is the law which Moses set before'), 'the man of God' once in the Torah (Onkelos the prophet of the LORD), 'before his death' Isaac's and Jacob's (Genesis 27:10, 50:16); the theophany's opening the first of the prayer's three parts (343:1 — praise, plea, praise again), the Torah offered to the nations and refused (343:6; Tosefta Avodah Zarah 9:4 the seven commandments), Sinai the tape's own descent (a RUN CITATION), the ketiv and the qere of the fiery law (one word written, two read); at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 33:1's 'before his death' THAT day (342:1 — the hard words first, the blessing after) |
| blessing_joseph_declared | speech | his_firstling_bullock_majesty_is_his_and_his_horns_the_horns_of_the_wild_ox_the_ten_thousands_of_ephraim_and_the_thousands_of_manasseh | blessed_of_the_lord_be_his_land_for_the_precious_things_of_heaven_for_the_dew_and_for_the_deep_that_couches_beneath | Joseph blessed — the precious things, the bush dweller's favor, the firstling ox: 'Of Joseph he said: BLESSED OF THE LORD BE HIS LAND; for the precious things of heaven, for the dew, and for the deep that couches beneath, and for the precious things of the fruits of the sun, and for the precious things of the yield of the moons, and for the tops of the ancient mountains, and for the precious things of the everlasting hills, and for the precious things of the earth and the fulness thereof, AND THE GOOD WILL OF HIM THAT DWELT IN THE BUSH; let the blessing come upon the head of Joseph, AND UPON THE CROWN OF THE HEAD OF HIM THAT IS SEPARATE FROM HIS BRETHREN. HIS FIRSTLING BULLOCK, MAJESTY IS HIS, AND HIS HORNS ARE THE HORNS OF THE WILD OX; with them he shall gore the peoples all of them, even the ends of the earth; and they are THE TEN THOUSANDS OF EPHRAIM, and they are THE THOUSANDS OF MANASSEH' (Deut 33:13-17) — JOSEPH'S BLESSING IS JACOB'S: Genesis 49:25-26 five in order, 49:26's line taken whole (joseph by CALL — birthright_transferred, portion_added the son's ledger); THE BUSH Exodus 3:2-4 on the tape (a RUN CITATION; 353:6-8 the bush word for word with Onkelos); the nazirite's homograph 'separate' FALSE (353:8); the wild ox Numbers 23:22, 24:8 (balak by reference), the goring the ox's strength not the goring ox's law (FALSE); Moses' majesty and Joshua's splendor by Numbers 27:20 (353:9-13); EPHRAIM BEFORE MANASSEH Genesis 48:19's crossed hands on the tape (a RUN CITATION); the myriads and thousands construct plurals unread by the parser (the sequence's own rule names them); at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 33:1's 'before his death' THAT day (342:1 — the hard words first, the blessing after) |
| blessing_dan_naphtali_asher_declared | speech | blessed_be_asher_above_sons_let_him_be_the_favored_of_his_brethren_and_let_him_dip_his_foot_in_oil | naphtali_sated_with_favor_and_full_of_the_blessing_of_the_lord_possess_the_sea_and_the_south | Dan, Naphtali and Asher blessed — the lion's whelp, the sated one, the foot in oil, the bars of iron: 'Of Dan he said: DAN IS A LION'S WHELP, THAT LEAPS FORTH FROM BASHAN. Of Naphtali he said: O NAPHTALI, SATISFIED WITH FAVOR, AND FULL WITH THE BLESSING OF THE LORD, POSSESS THE SEA AND THE SOUTH. Of Asher he said: BLESSED BE ASHER ABOVE SONS; let him be the favored of his brethren, AND LET HIM DIP HIS FOOT IN OIL. IRON AND BRASS SHALL BE YOUR BARS; AND AS YOUR DAYS, SO SHALL YOUR STRENGTH BE' (Deut 33:22-25) — Judah's word given to Dan (Genesis 49:9 by reference; Onkelos 'drinks from the rivers that flow from Matnan' — Bashan's Aramaic name; 355:11-13 the brook split in two); THE PARSER'S FALSE SEVEN at 33:23 — 'sated' carries seven's consonants, MARKED by the parser's own list and counted as nothing (a DATA row, no guard); Onkelos GENNESAR for the sea (355:14-17); Asher's oil (355:18-24 — 8:8's oil by reference, good_land) and the delicacies of kings (Onkelos); the land's iron and brass (355:25-26 — 8:9's hills of brass) and 'as your days' once in the Bible; the display's 'Daniel' for Dan already patched by gloss; Dan's entity dan_son; at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 33:1's 'before his death' THAT day (342:1 — the hard words first, the blessing after) |
| joshua_full_of_the_spirit_israel_hearkened | act | joshua_the_son_of_nun_was_full_of_the_spirit_of_wisdom_for_moses_had_laid_his_hands_upon_him | the_children_of_israel_hearkened_to_him_and_did_as_the_lord_commanded_moses | Joshua full of the spirit of wisdom, Israel hearkened — the receipt's ACT: 'AND JOSHUA THE SON OF NUN WAS FULL OF THE SPIRIT OF WISDOM, FOR MOSES HAD LAID HIS HANDS UPON HIM; AND THE CHILDREN OF ISRAEL HEARKENED TO HIM, AND DID AS THE LORD COMMANDED MOSES' (Deut 34:9) — THE COMMISSION'S RECEIPT: Numbers 27:18-23 on the tape (six shared with 27:23 — 'his hands upon him'; invested_office on yehoshua — zelophehad and opening_speech.the_commission by CALL, a RUN CITATION), 31:7 and 31:23 (joshua_charged_to_bring_israel_in, joshua_commissioned_to_bring_israel_in — covenant_return_charge by CALL); 'the spirit of wisdom' Exodus 28:3's and Isaiah 11:2's; THE REGISTER'S ONE SEAT — 'as the LORD commanded Moses' the tabernacle's receipt formula (thirty‑eight Torah seats, this the last), declared class NONE for a book unread and RE-DECLARED at this compile to the class the register gate computes; 357:39 no greater obedience; Onkelos 'the children of Israel RECEIVED from him' — Avot 1:1's chain in the translator's verb: THE PARAMETER the_chain_of_transmission (blessing_of_moses by CALL); Hoshea's new name (shelach by CALL); at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, the death THAT day (the seventh of Adar — the_death_date_of_moses 19b's calendar parameter); the thirty days of weeping a DURATION, the counter unmoved (the design's ruling) |

### A2. Kinds that carry a dependent field and NO relation field (71) — where a standing function would have to supply the relation

| event kind | form | dependent fields | English |
|---|---|---|---|
| died | act | dead | died — a death the text records; the survivor's status opens ('my dead before me', the onen's exemption) |
| levirate_commanded | speech | widow | the levirate commanded — the father's charge to the brother: go in to your brother's wife, perform the levir's duty, raise seed (the institution's first seat) |
| rival_wife_taken | case | widow | the rival wife taken — the case clause 'and a woman to her sister you shall not take as a rival' (Lev 18:18): the fifteen women who exempt their rivals and the six, the grades (an ervah neither release nor levirate, the seconds and the sanctity bans release not levirate, the stranger release or levirate), the mother‑in‑law's seven names — SPLIT from levirate_commanded at LR2 (2026-09-07): no teacher joins Gen 38:8 to Lev 18:18, so Lev 18:18 carries its own case type and Gen 38:8 stays the family daemon's; the Sinai levirate's seat is Deut 25:5-10, OWED FORWARD |
| born_twins | act | firstborn | twins born — the hand put out first and the brother out first: the firstborn by the head against the mother's clock by the hand (Bekhorot 8:1; Niddah 28a) |
| adopted | speech | sons | adopted — the grandsons made sons ('like Reuben and Simeon they shall be mine'), later sons folded under their brothers' names in their inheritance |
| slave_pierced | case | slave | the slave pierced — the case clause 'and if the slave says... his master shall pierce his ear': 'forever' voids the six‑year exit, the jubilee still frees (Kiddushin 15a) |
| jubilee_proclaimed | case | servants_sent_free | the jubilee proclaimed — 'you shall proclaim liberty in the land... it is a jubilee': the era‑wide release of every Hebrew slave |
| men_quarrel | case | victim | men quarrel and one strikes his fellow — the case clause 'and when men quarrel and a man strikes his fellow with a stone or a fist and he does not die': the five indemnities (medical, idleness, the damage as money through the Lev 24 tariff, pain, humiliation) — the test scene replays Mishnah Bava Kamma 8:1 |
| lay_with_beast | case | beast | lying with a beast — the clause 'whoever lies with a beast shall surely be put to death': stoning (Mishnah Sanhedrin 7:4), the beast judged by twenty‑three (Mishnah Sanhedrin 1:4) — the sanctions engine holds this verse as the passive's warning |
| stranger_wronged | case | victim, victim_class | a stranger, widow, or orphan wronged — the clauses 'and a stranger you shall not wrong nor oppress', 'any widow or orphan you shall not afflict', 'if you afflict him at all, for if he cries at all to Me I will surely hear his cry, and My anger will burn and I will kill you with the sword': the cry heard on Heaven's docket, measure for measure; wronging by words has no court remedy (Mishnah Bava Metzia 4:10) |
| person_stolen | case | victim | a person stolen — the utterance 'you shall not steal' amid 'you shall not murder' and 'you shall not commit adultery' (a matter learned from its context, Sanhedrin 86a: the Decalogue's theft is the theft of PERSONS), with the ordinances' own clause 'and he who steals a man and sells him, and he is found in his hand, shall surely be put to death' |
| man_struck_dead | case | victim, victim_age | a man struck dead — the case clause 'and a man, when he strikes any human life, shall surely be put to death' (with the ordinances' 'he who strikes a man so that he dies shall surely be put to death'): any human life — a day‑old victim counts; one law for the sojourner and the native |
| blemish_given | case | victim | a blemish given in a fellow — the case clause 'and a man, when he gives a blemish in his fellow, as he did so shall it be done to him: fracture for fracture, eye for eye, tooth for tooth': the tariff carried as MONEY (one law equal for all, 24:22 — money is what equalizes, Bava Kamma 84a) — the exported talion() the Mishpatim runner calls |
| priest_ate_holy | case | daughters | a priest eats the holy — 'take the meal offering that remains of the fire‑offerings of the LORD and eat it unleavened beside the altar, for it is most holy', 'and the breast of the waving and the thigh of the heave‑offering you shall eat in a pure place, you and your sons and your daughters with you', 'why have you not eaten the sin offering in the holy place? for it is most holy, and He gave it to you to bear the iniquity of the congregation': the remainder to the sons most holy in the holy place, the breast and thigh to the daughters too in the pure place, the eating that atones, the acute mourner and the immersed‑that‑day barred, the blemished sharing without offering |
| leper_cleansing_begun | case | leper, which_leper | the leper's cleansing begun — 'this shall be the law of the leper on the day of his cleansing', 'and the priest shall go out of the camp, and the priest shall see, and behold, the mark of leprosy is healed', 'and he shall take for the one being cleansed two live pure birds and cedar wood and scarlet and hyssop', 'and he shall sprinkle on the one being cleansed from the leprosy seven times and pronounce him pure, and send the living bird over the face of the field', 'and the one being cleansed shall wash his garments and shave all his hair and bathe in water and be pure, and afterward he shall come into the camp, and dwell outside his tent seven days': the kit of four, the slaughter over living water, the seven sprinklings, the sending over the field, the first shave, the week outside his tent as a TIMER, the quarantined leper's silence (only the shaving and the birds differ) |
| leper_shaved_seventh | case | leper | the leper shaved on the seventh day — 'and it shall be on the seventh day, he shall shave all his hair, his head and his beard and his eyebrows': the second shave by razor (two hairs left is nothing — the silence), the three purities (a tevul yom eating tithe, sunset for the heave‑offering, the atonement for the holies), the sunset between the shave and the offering, the festival and the nazirite's commanded shave |
| leper_offering_brought | case | leper | the leper's offering brought on the eighth day — 'and on the eighth day he shall take two lambs without blemish and one ewe of its first year without blemish', 'and offer it for a guilt offering, and the log of oil, and wave them as a waving before the LORD', 'and the priest shall put it on the ridge of the right ear of the one being cleansed', 'and the priest shall make the sin offering and atone for the one being cleansed from his impurity, and afterward slaughter the burnt offering', 'and if he is poor and his hand does not reach, he shall take one lamb for a guilt offering', 'and two turtledoves or two young pigeons, such as his hand reaches, and the one shall be a sin offering and the one a burnt offering', 'this is the law of him in whom is a mark of leprosy, whose hand does not reach in his cleansing': the rich scale (the guilt offering waved alive with its log, its blood and the oil on the three right members, the head‑oil, the sin offering atoning then the burnt offering — the offering engines by call), the poor scale sampled at the guilt offering, the swap, the missing member's no purity ever, many marks one offering |
| neighbor_robbed | case | victim | a neighbor robbed — 'you shall not oppress your neighbor and you shall not rob': the restitution as it was at the robbery, the despair parameter, the doubtful discharge pays, the convert's robbery to the priests, the visible change makes it his, the field usurped by the district or the river returned as is, the lamb returned only to the owner's knowledge, the sons who ate exempt |
| body_marked | case | dead | the head rounded, the beard destroyed, the flesh gashed or tattooed — 'you shall not round the corner of your head, and you shall not destroy the corner of your beard', 'and a gash for a soul you shall not put in your flesh, and a tattoo inscription you shall not put in you': the two corners of the head and the five of the beard, the razor as the two‑constraint solve with the priests' shaving clause, the gash for the dead only with its multipliers per gash and per dead, the tattoo written and engraved, the women exempt from the head and the beard |
| forbidden_union | case | wife_of | a forbidden union — the chapter's head 'a man, a man, to any near kin of his flesh you shall not approach to uncover nakedness' and the sanction heads 'and a man who commits adultery with a man's wife, who commits adultery with his fellow's wife, the adulterer and the adulteress shall surely be put to death', 'and a man who lies with his father's wife has uncovered his father's nakedness, both of them shall surely be put to death', 'and a man who takes a woman and her mother, it is scheme, in fire they shall burn him and them', 'and a man who takes his sister, his father's daughter or his mother's daughter', 'and a man who lies with his aunt has uncovered his uncle's nakedness, they shall bear their sin, they shall die childless', 'and a man who takes his brother's wife, it is impurity': THE SANCTIONS MATRIX — each union located by its own kin token, the warning verse of Lev 18 and the sanction verse of Lev 20, the mode read off the formula (stoning where 'their blood is on them', burning where named, strangling for the bare death), the karet beside, the childless, the sister's disgrace, the woman and her mother's nine burned, the double count, the unwitting adulterer's sin offering and the doubt's suspended ram by call to the sin‑offering engine, the death‑liables mixed judged by the lightest |
| priest_defiled_for_dead | case | dead, wife | a priest defiled for a dead soul — the chapter's head 'say to the priests the sons of Aaron and say to them: for a soul he shall not be defiled among his people', 'except for his near kin', 'and for his virgin sister who is near to him, who has not been a man's, for her he may be defiled', 'a husband shall not be defiled among his people to profane himself', 'and to any dead soul he shall not come, for his father and for his mother he shall not be defiled': the seven relatives on six tokens, the abandoned corpse, the husband who defiles for a fit wife, the high priest's two prohibitions, the onen's service invalid, the command enforced against his will |
| priest_body_marked | case | dead | a priest's head made bald, beard shaved, or flesh gashed — 'they shall not make a baldness on their head, and the corner of their beard they shall not shave, and in their flesh they shall not gash a gash': the baldness per spot on the whole head, the razor from the two clauses' intersection with Lev 19:27, the gash's multiplier, one lashing for all day and one per warning |
| offering_vowed | case | animal | an offering vowed or given freely — the head 'a man, a man of the house of Israel and of the stranger in Israel who brings his offering for all their vows and for all their freewill offerings', 'to your acceptance, whole, male, of the herd, of the sheep, and of the goats', 'anything in which is a blemish you shall not bring, for it shall not be to acceptance for you', 'and a man, when he brings a peace offering to the LORD to fulfil a vow or for a freewill offering', 'blind or broken or split or having a wart or scabbed or lichened, you shall not bring these to the LORD', 'and the crushed and the pressed and the torn and the cut you shall not bring to the LORD', 'and from the hand of a foreigner you shall not bring the bread of your God', 'and when you slaughter a thanksgiving offering to the LORD, to your acceptance you shall slaughter it': the acceptable animal — whole and male for the burnt offering, the blemish heads and their members, the castration's lashes, the foreigner's offering, the vow and the freewill classes, the thanksgiving's window |
| mother_and_young_slaughtered | case | animal_kind | an ox or a sheep and its young slaughtered on one day — 'and an ox or a sheep, it and its young you shall not slaughter on one day': the mother rule (males not as females), the second slaughter completes the pair and is flogged, the day follows the night, everywhere with and without the House, the order cases (the mother then five, five then the mother), the common and the consecrated inside and outside by call to the sanctions engine |
| burglar_found | case | struck_dead | a thief found in the tunnel — the case clause 'if in the tunnel the thief is found and is struck and dies, he has no blood; if the sun shone upon him, he has blood; he shall surely pay; if he has nothing, he is sold for his theft': the doubt whether he came to steal or to kill, the presumption that a man does not stand by while his money is taken, struck by any person by any death, the sun a figure for clarity (the father presumed merciful), judged by his end — the barrel's liability riding on the blood, the same on the Sabbath; sold for six years for the principal, the man and not the woman (O7, 2026-09-07) |
| tent_pitched_outside | act | servant | the tent pitched outside the camp — 'and Moses took the tent and pitched it for himself outside the camp, far from the camp, and called it the tent of meeting, and every seeker of the LORD went out to the tent of meeting', 'and his servant Joshua son of Nun, a youth, did not depart from the tent': the twelve mil the seeker walked (Berakhot 63b:6), the student who may not rule within three parasangs of his teacher — 'corresponding to the camp of Israel' (Sanhedrin 5b:9), Joshua the heir who did not depart — the chain's first link (Mishnah Pirkei Avot 1:1), three hundred laws forgotten and seven hundred doubts born when Moses died (Temurah 16a:6), 'shall not depart from your mouth' a blessing not a commandment (Menachot 99b:19) |
| bore | act | child | bore — the mother's verb at the stretch's births: Cain (4:1), Abel (4:2), Enoch (4:17), Jabal (4:20), Tubal‑cain (4:22), Seth (4:25), Ishmael (16:15) — the ledger's own birth before the covenant of Gen 17 (the eighth‑day timer is the pre-Sinai daemon's run on `born` from 17:12 forward) |
| begot | act | children | begot — the father's verb of the ledgers: Adam begot Seth (5:3) ... Lamech begot a son (5:28), Noah the three (5:32); Cush begot Nimrod (10:8), to Eber two sons (10:25); Shem begot Arpachshad two years after the flood (11:10) ... Terah begot Abram, Nahor and Haran (11:26) |
| killed | act | victim | killed — 'and it was, when they were in the field, that Cain rose up against Abel his brother and killed him' |
| lot_taken | act | captive | Lot taken — 'and they took Lot, Abram's brother's son, and his goods, and went; and he was dwelling in Sodom' |
| maid_given | act | maid | a maid given — 'and Laban gave her Zilpah his maid, to Leah his daughter as a maid' (29:24); 'and Laban gave to Rachel his daughter Bilhah his maid, as her maid' (29:29) |
| missed_the_first_passover | case | minor | missed the first Passover — the exam's case: 'any man who is unclean by a corpse or on a distant way' (9:10) against 'the man who is clean and was not on a way and refrained from keeping the Passover' (9:13): who keeps the second (the unclean, the distant — and by binyan av every impurity, the forced, the unwitting, the deliberate: Sifrei 69:1, Mishnah Pesachim 9:1), who bears karet (the clean and near who refrained from both; the karet table of Pesachim 93b:7-9 on the nature of the second Passover — the parameter row), who is exempt (the unclean and the distant who missed the second too — Mishnah 9:1's last clause; a minor — 'that man', Sifrei 70:1) |
| daughters_approached | act | decedent, no_son, no_sons_line | the daughters drew near — THE PLEA: 'and the daughters of Zelophehad drew near... and they stood before Moses and before Eleazar the priest and before the princes and all the congregation at the door of the tent of meeting, saying: our father died in the wilderness... in his own sin he died, and he had no sons; why should the name of our father be withheld from his family because he has no son? give us a holding among our father's brothers' (Num 27:1-4): the feminine approach verb at 27:1 and Josh 17:4 alone (computed); Onkelos: they STOOD (where 9:8's men wait); consumed by law_zelophehad — under boot the code decides before the halt: THE LADDER on the survivors (Mishnah Bava Batra 8:2) writes holding_owed on the daughters |
| estate_claimed | case | decedent | an estate claimed — the exam's case on THE LADDER (Num 27:8-11): the decedent, the survivors by degree (the son and his line, the daughter and hers, the father, the brothers and theirs, the father's brothers and theirs, the near in flesh — up to Reuben, Bava Batra 115b:1), the claimant, the property (held / due): who inherits — Mishnah Bava Batra 8:1-2, 9:2 (the tumtum); the nearness key (108b:3, 110b:5); the husband and the wife (111b:8); the mother's property (111a:1-3, the row); the Sadducees' row refused (115b:2); THE SCENARIO'S FIRST HORN at the cursor (Bava Batra 119b:10) |
| levirate_claimed | case | widow, decedent, children | a levirate bond claimed — the exam's case on THE SECOND HORN of the daughters' dilemma (Bava Batra 119b:10): the widow claimed for the levir with children living — 'if brothers dwell together and one of them dies and HAS NO SON' (Deut 25:5; the same clause at Num 27:8 alone in the Torah — the family engine's census): Mishnah Yevamot 2:5 — a CHILD of any kind exempts the father's wife (Yevamot 22b:6: 'no son' read 'look into him' — any child, a daughter too); the bond's brother condition by CALL into the sanctions engine (levirate 'not_in_world'). THE SCENARIO'S KIND at the cursor (scenarios.yaml) |
| dedication_case | case | animal | the dedication offering — the exam's case on 7:10-88: the order (by the journeying, not by birth), the vessels (the dish by the sanctuary shekel, the pan of ten weighed in silver, full — the vessel sanctifies, the bowls sanctify dry, the pan joins its contents), the animals (one of each — none like it; the animal's own year; Nahshon's goat's leaning; the sin‑offering for the grave of the depths), the prince's exceptions (the Sabbath overridden, an individual's incense, a sin‑offering not for a sin), the totals credited to each, the same day |
| plague_begun_and_stayed | act | dead | the plague and the incense — 'and Moses and Aaron came before the tent of meeting; and the LORD spoke to Moses saying: lift yourselves from among this congregation and I will consume them in a moment; and they fell on their faces; and Moses said to Aaron: take the censer and put fire on it from off the altar and put incense, and go quickly to the congregation and atone for them, for the wrath has gone out from before the LORD, the plague has begun; and Aaron took as Moses spoke and ran into the midst of the assembly, and behold the plague had begun among the people, and he put the incense and atoned for the people; and he stood between the dead and the living, and the plague was stayed; and the dead in the plague were fourteen thousand and seven hundred, besides the dead over the matter of Korach; and Aaron returned to Moses to the entrance of the tent of meeting, and the plague was stayed' (Num 17:8-15) — 14,700 by the parser; fire from off the altar the Day of Atonement's phrase (Lev 16:12); incense atones for slander (Yoma 44a; Arakhin 16a); the angel of death's gift (Shabbat 89a) |
| plague_dead_counted | act | dead | the dead in the plague counted — 'and the dead in the plague were twenty and four thousand' (Num 25:9) — Korach's formula (17:14's 14,700); the parser's 24,000; Simeon's census falls 59,300 -> 22,200 (1:23, 26:14); Nazir 23b, Sanhedrin 82b:3 |
| prey_counted | act | sheep | the prey counted — 'and Moses and Eleazar the priest did AS THE LORD COMMANDED MOSES' (31:31 — THE RECEIPT closing divide_the_prey); 'and the prey, the remainder of the booty which the people of the army took, was: of the flock 675,000; and of the cattle 72,000; and of the donkeys 61,000; and of the persons, of the women who had not known a man by lying with a male, all the souls 32,000' (31:32-35 — the parser's four totals, every one a multiple of a thousand; 31:35 the register gate's count line 'souls' — the persons the kept‑alive class, the sentence's outcome described) |
| sons_and_mourning_declared | statute | the_sons | the sons and the mourning declared — 'SONS YOU ARE TO THE LORD YOUR GOD; YOU SHALL NOT CUT YOURSELVES NOR MAKE BALDNESS BETWEEN YOUR EYES FOR THE DEAD, for you are a holy people to the LORD your God, and the LORD has chosen you to be His treasured people from all the peoples on the face of the earth' (Deut 14:1-2) — THE CUTTING'S BAR FOR ALL ISRAEL AT ITS FIRST SEAT: the line writes cuttings_for_the_dead_barred, a BLOCK on Israel (the cut 96:10-11 — the plain sense the mourners' cutting, Baal's prophets 1 Kings 18:28; THE SECOND READING 'no factions' from the same word — Yevamot 13b:17-18, 14a:6-8: two courts in one town (Abaye), one court split (Rava) — inside the value, no parameter; the baldness 96:12 — THE ANALOGY RUN BOTH WAYS with the priests' 21:5 (I2, checked in MIDDOT.md): the whole head, not only between the eyes, per spot and per soul — Makkot 20a:12-14, 20b:2-3, 21a:1; Kiddushin 36a:6-10, the frontlets' place from the baldness; the measure the bean, visible skin, two hairs; 'for the dead' the condition — 20b:10; the cutting for idolatry beside it 21a:3; Leviticus 19:27-28 and 21:5 by CALL — holiness_b.body, priesthood.family); 'sons of the LORD' — R. Yehuda conditional, R. Meir either way by four verses (96:9; Kiddushin 36a:11-14) a DATA row; 14:2 the ground — 7:6 VERBATIM in kind (eighteen of nineteen tokens; seven_nations.the_holy_people by CALL; treasured_people ON FILE ONCE at Exod 19:5, a heaven entry UNMOVED — the reason clause, not a law) |
| hebrew_slave_law_declared | statute | the_maidservant | the Hebrew slave's law declared — 'IF YOUR BROTHER, A HEBREW MAN OR A HEBREW WOMAN, BE SOLD TO YOU, he shall serve you six years and in the seventh year you shall send him away free from you; and when you send him away free you shall not send him away empty: furnish, you shall furnish him from your flock, your threshing floor and your winepress … and you shall remember that you were a slave in the land of Egypt and the LORD your God redeemed you … and if he says to you, I will not go out from you, because he loves you and your house … then you shall take an awl and put it through his ear into the door, and he shall be your servant for ever; and also to your maidservant you shall do likewise; it shall not seem hard to you when you send him away free, for double the hire of a hireling he has served you six years' (Deut 15:12-18) — THE THREE CASES, each twin law its own (118:4 — Exodus 21:2 the buyer's, Leviticus 25:39 the self‑seller's, 15:12 THE COURT'S SALE; Kiddushin 14b:7-15b:4 the sugya): the term SIX YEARS by CALL to mishpatim's term clock, the woman ADDED against Exodus 21:7 — the maidservant's exits by CALL to mishpatim_3 (Mishnah Kiddushin 1:2 the two tables; 118:5); the line writes furnishing_commanded a STATUS and empty_sending_barred a BLOCK (15:13-14 — the three sendings the gift's cases, the self‑redeemer out 119:1, not to his heirs 119:3, only what resembles the particular — a dispute 119:4, THE MEASURE the blessing 119:5: Kiddushin 17a's three arms five / thirty / fifty — the severance gift's price a PARAMETER by CALL to erection.repeats, the DEBIT severance_gift_owed the case's), Egypt the model of the gift (120:1 — the exodus's 'not empty', wealth_promised Exod 3:21 on the tape), THE MEMORY (15:15 — 5:15 by CALL to covenant_at_horeb; 'and He redeemed you' the chapter's one narrative verb, a REFERENCE row on the tape's sent_out at Exod 12:31, never a second act), THE AWL (121-123 — two sayings, at the term's end; the tool a dispute 122:1 with R. Ishmael's three circumventions; no judges, no doorpost, 'into the door' the SHORTENED row; THE UPPER RIGHT EAR by the labeled TRANSFER from the leper's, the Sifrei 122:5-6 and Kiddushin 15a; 'for ever' the master's lifetime with THE JUBILEE'S OVERRIDE on file — jubilee_release by CALL to yovel; 'likewise' the gift not the awl — 122:9's DISAGREES row against Exodus 21:7 RESOLVED AS DATA at Kiddushin 15a, 17b: the maidservant never pierced), the double hire a dispute of two spines RESOLVED at Kiddushin 15a:11-13 (the night's service the Canaanite maidservant), work_of_the_hand_blessed's second seat (15:18); serves_for_ever the case's STATUS on the pierced slave |
| weeks_and_booths_declared | statute | the_slave_remembered | the feasts of weeks and of booths declared — 'SEVEN WEEKS YOU SHALL COUNT FOR YOURSELF: from the time the sickle is first put to the standing grain you shall begin to count seven weeks; and you shall keep the feast of weeks to the LORD your God with the measure of the freewill offering of your hand … and you shall rejoice before the LORD your God, you and your son and your daughter, your manservant and your maidservant, the Levite in your gates, the sojourner, the fatherless and the widow in your midst, in the place … and you shall remember that you were a slave in Egypt; THE FEAST OF BOOTHS YOU SHALL KEEP SEVEN DAYS, when you gather in from your threshing floor and your winepress; and you shall rejoice in your feast … seven days you shall keep a feast to the LORD your God in the place which the LORD will choose, for the LORD your God will bless you in all your produce and in all the work of your hands, and you shall be altogether joyful' (Deut 16:9-15) — THE PLACE ADDED TO THE TWO FEASTS: the line writes weeks_at_the_place_commanded and booths_at_the_place_commanded (STATUSES) on israel_people; the omer's three rules and the reaping by night (136:3, 136:8), the freewill measure (137:3), the pilgrimage's three commandments (138:3), the household (16:11 = 16:14), the vegetables' tithe year (140:6), the booth's ownership (140:4), the roofing (Mishnah Sukkah 1:4), the compensation (142:1), the joy's offering (Mishnah Chagigah 1:4) — the parameters and the data rows; the omer's count and the booths' seven by CALL (moadim, musafim); the rejoicing by CALL (place_name); the slave remembered by CALL (covenant_at_horeb) |
| king_law_declared | statute | the_wives | the king's law declared — 'WHEN YOU COME INTO THE LAND which the LORD your God gives you, and possess it and dwell in it, AND SAY: I WILL SET A KING OVER ME like all the nations around me — SET, YOU SHALL SET A KING OVER YOU whom the LORD your God will choose; from among your brothers you shall set a king over you; YOU MAY NOT SET OVER YOU A FOREIGNER who is not your brother. Only HE SHALL NOT MULTIPLY HORSES for himself, nor return the people to Egypt in order to multiply horse, since the LORD said to you: you shall not return that way again; and HE SHALL NOT MULTIPLY WIVES for himself, that his heart turn not; and SILVER AND GOLD HE SHALL NOT MULTIPLY GREATLY for himself. And when he sits on the throne of his kingdom, HE SHALL WRITE FOR HIMSELF A COPY OF THIS LAW on a book from before the priests the Levites; and it shall be with him and he shall read in it all the days of his life … that his heart be not lifted above his brothers and that he turn not from the commandment right or left, that he may prolong days over his kingdom, he and his sons, in the midst of Israel' (Deut 17:14-20) — a disgrace and a commandment (the Sifrei 156:4-6), succession and no queen (157:1-2), chosen by a prophet (157:3), from the land, a brother, Agrippas (157:4-5, 157:10 — Mishnah Sotah 7:8), the awe of the king (157:6), the three limits split by 'for himself' (158:1-159:4 — Mishnah Sanhedrin 2:4: eighteen wives, the chariot, the pay; one idle horse; David and Solomon), the copy his own on a scroll corrected by the seventy‑one (160:2-7), with him always (161:1 — Sanhedrin 2:4), the circle of learning (161:3), the heart and the days (162:1-5): the line writes king_from_the_brothers_commanded and law_copy_commanded (STATUSES), foreign_king_barred, horses_multiplying_barred, return_to_egypt_barred, wives_multiplying_barred, silver_and_gold_multiplying_barred and heart_lifting_barred (BLOCKS) on israel_people — the king a FUTURE entity, the condition 'when you come and say' a DATA row; kings_promised on jacob the tape's reference |
| diviners_barred | statute | the_dead | the diviners barred — 'WHEN YOU COME INTO THE LAND which the LORD your God gives you, YOU SHALL NOT LEARN TO DO the abominations of those nations. THERE SHALL NOT BE FOUND AMONG YOU one who passes his son or his daughter through the fire, a diviner of divinations, a soothsayer, an augur, a sorcerer, a charmer of charms, one who asks a ghost or a familiar spirit, or one who inquires of the dead; for an abomination to the LORD is everyone who does these, and because of these abominations the LORD your God dispossesses them before you. WHOLE SHALL YOU BE WITH THE LORD YOUR GOD; for these nations which you dispossess hearken to soothsayers and diviners, but you — not so has the LORD your God given you' (Deut 18:9-14) — learn to understand, not to do (the Sifrei 170:3), the court warned (171:1), fire and Molech joined by the shared word (171:2-3 — Mishnah Sanhedrin 7:7), each divination liable, the staff and the fox (171:4-5), the Aramean woman (171:6), the soothsayer three ways (171:7-8), the omen‑reader (171:9-10), THE SORCERER'S DEED against the illusion (171:11), the charmer, the python from the armpit, the spirit from the mouth, the dead (172:1-5 — Sanhedrin 7:7), one of them enough (173:1), whole as innocent (173:3-4), the Torah the oracle (174:2): the line writes abominations_learning_barred, passing_through_fire_barred, diviner_barred, soothsayer_barred, augur_barred, sorcerer_barred, charmer_barred, ghost_consulting_barred, familiar_spirit_barred, necromancer_barred (BLOCKS) and wholeness_commanded (a STATUS) on israel_people; the practitioners' own verdicts stoned (reused — the sanctions' and the ordinances' cells by CALL) |
| firstborn_portion_declared | statute | two_wives, the_hated_ones_son | the firstborn's portion declared — 'WHEN A MAN HAS TWO WIVES, the one loved and the one hated, and they bear him sons, the loved and the hated, and the firstborn son is the hated one's: on the day he gives his sons his inheritance HE MAY NOT MAKE THE LOVED ONE'S SON THE FIRSTBORN over the hated one's son, the firstborn; but the firstborn, the hated one's son, he shall acknowledge, TO GIVE HIM DOUBLE of all that he has, for he is THE FIRST OF HIS STRENGTH — the right of the firstborn is his' (Deut 21:15-17) — Lamech's phrase and Leah's word (the Sifrei 215; Genesis 4:19, 29:31); sons not daughters (216:1-2); the four firstborns of Mishnah Bekhorot 8:1; the stipulation against the Torah and the gift's channel (216-217 — Bava Batra 8:5); double of one share, the father's and the held, decided by 'of all that he has' and Jacob's one portion to Joseph (217:2-5 — Bekhorot 8:9; Genesis 48:22, 49:3): the line writes firstborn_double_portion_commanded (a STATUS) and firstborn_right_transfer_barred (a BLOCK) on israel_people |
| rebellious_son_declared | statute | a_son | the stubborn and rebellious son declared — 'WHEN A MAN HAS A STUBBORN AND REBELLIOUS SON who hears not the voice of his father or the voice of his mother, and they chastise him and he hears them not: HIS FATHER AND HIS MOTHER SHALL SEIZE HIM and bring him out to the elders of his city and to the gate of his place, and say to the elders of his city: this our son is stubborn and rebellious, he hears not our voice, A GLUTTON AND A DRUNKARD; and ALL THE MEN OF HIS CITY SHALL STONE HIM with stones and he shall die; and you shall purge the evil from your midst, and ALL ISRAEL SHALL HEAR AND FEAR' (Deut 21:18-21) — a son not a daughter, from two hairs until the beard rounds (the Sifrei 218:1-3 — Mishnah Sanhedrin 8:1); judged by his end (218:5 — Sanhedrin 8:5); the parents' pardon, the theft's condition, the lashes before three (218:6-11 — Sanhedrin 8:3); both parents willing and able, the five abilities from the five verbs (219 — Sanhedrin 8:4); a tartemar of meat and half a log of wine (220 — Sanhedrin 8:2; Onkelos 'a glutton of meat and a drinker of wine'); the city's men, the purge formula's fifth seat as persons, hear‑and‑fear's fourth (220-221): the line writes rebellious_son_seized_commanded and rebellious_son_stoning_commanded (STATUSES) on israel_people; the son's own verdict stoned and evil_purged_from_the_midst (the body effects reused) |
| lost_thing_declared | statute | your_brothers_ox_or_sheep_straying, his_ass_or_his_ox_fallen | the lost thing declared — 'YOU SHALL NOT SEE YOUR BROTHER'S OX OR HIS SHEEP STRAYING AND HIDE YOURSELF FROM THEM: RETURN, YOU SHALL RETURN THEM to your brother; and if your brother is not near you or you know him not, you shall gather it into your house and it shall be with you UNTIL YOUR BROTHER SEEKS IT … so shall you do with his ass, his garment, every lost thing of your brother … YOU MAY NOT HIDE YOURSELF. You shall not see your brother's ass or his ox FALLEN IN THE WAY and hide yourself: RAISE, YOU SHALL RAISE with him' (Deut 22:1-4) — the headless piska opening on Exodus 23:5's fallen ass (the Sifrei 222:1-8); what is a lost thing — an ass with its gear overturned, a cow running among the vineyards (Mishnah Bava Metzia 2:9 in the spine's own Hebrew, 222:6); returned and it fled, even four and five times (222:8); the times one may hide — the elder beneath his dignity, the priest in the graveyard (222:7, 224:1-4 — Bava Metzia 2:10); until you examine whether he is a deceiver (223:1-4 — Bava Metzia 2:7); the scrolls, the garment, the vessels until Elijah comes (Bava Metzia 2:8); fallen in the way, not in the stable; the owner who sits idle exempts (225:1-4, 226:1-3 — Bava Metzia 2:10): the line writes lost_thing_return_commanded and fallen_beast_raising_commanded (STATUSES) and hiding_from_lost_thing_barred (a BLOCK) on israel_people |
| mixtures_tassels_declared | statute | the_ox_and_the_ass | the mixtures and the tassels declared — 'YOU SHALL NOT SOW YOUR VINEYARD WITH TWO KINDS, lest the fullness be forfeited, the seed which you sow and the produce of the vineyard. YOU SHALL NOT PLOW WITH AN OX AND AN ASS TOGETHER. YOU SHALL NOT WEAR MINGLED STUFF, WOOL AND LINEN TOGETHER. TASSELS YOU SHALL MAKE FOR YOURSELF ON THE FOUR CORNERS OF YOUR COVERING with which you cover yourself' (Deut 22:9-12) — your vineyard, not another's; lest it be forfeited — the sanctification's homograph, the fire (230:1-9 — Kilayim's rows named in the English; the VINEYARD's mixture is THIS verse's institution, Leviticus 19:19's cell read it forward); the ox and the ass every two kinds, plowing, drawing, leading (231:1-7); the mingled stuff carded, spun and woven — wool and linen only (232:1-6); remember and keep in one utterance, the levirate against the brother's wife (233:1-9 — the second piska heading on 22:11); the twisted cords the tassels' Greek name, the four corners not three or five, the mingled stuff permitted in the tassels by the juxtaposition (234:1-7); with which you cover — the night's garment and the blind man's excluded (235:1-7): the line writes vineyard_mixed_seed_barred, ox_ass_plowing_barred and wool_linen_barred (BLOCKS) and tassels_commanded (a STATUS) on israel_people |
| adultery_betrothed_seducer_declared | statute | the_betrothed_girl_in_the_city_and_in_the_field | the adulterer, the betrothed girl and the seducer declared — 'WHEN A MAN IS FOUND LYING WITH A WOMAN MARRIED TO A HUSBAND, THEY SHALL BOTH DIE, the man who lay with the woman and the woman; and you shall purge the evil from Israel. WHEN A GIRL, A VIRGIN, IS BETROTHED TO A MAN and a man finds her IN THE CITY and lies with her, you shall bring them both out to the gate of that city and stone them with stones and they shall die — the girl because she cried not in the city, and the man because he humbled his neighbor's wife … But if the man finds the betrothed girl IN THE FIELD and the man seizes her and lies with her, the man alone who lay with her shall die; to the girl you shall do nothing, the girl has no sin worthy of death, for AS WHEN A MAN RISES AGAINST HIS NEIGHBOR AND MURDERS HIM, so is this matter … WHEN A MAN FINDS A GIRL, A VIRGIN, WHO IS NOT BETROTHED, and seizes her and lies with her and they are found: the man who lay with her shall give to the girl's father FIFTY OF SILVER, and to him she shall be as a wife because he humbled her, he may not send her away all his days' (Deut 22:22-29) — married to a husband Sarah's phrase at Genesis 20:3; both shall die — the strangling (242:1-6 — Mishnah Sanhedrin 11:1); the two alike, not the minor; the purge formula's seventh seat 'from Israel'; betrothed and a girl and a virgin three conditions; the city and the field two arms of the presumption of rescue; THE PURSUER'S LAW — the betrothed girl saved by the pursuer's life (243:1-6, 244:1-4); the seducer of Exodus 22:15-16 by name — the fifty a pointer there and a constant here (mishpatim_2's PROBES row); which girls have a fine (Ketubot 3:1); a wife fit for him (Ketubot 3:5); send her away without the lamed (245:1-6): the line writes adulterers_death_commanded, betrothed_girl_city_field_declared and rapist_fifty_commanded (STATUSES) and rapist_divorce_barred (a BLOCK) on israel_people |
| slave_hire_interest_declared | statute | the_slave_who_escapes_to_you, no_cult_harlot_of_the_daughters_of_israel | the slave, the hire and the interest declared — 'YOU SHALL NOT DELIVER A SLAVE TO HIS MASTER who escapes to you from his master; he shall dwell with you in your midst in the place he chooses in one of your gates where it is good for him; YOU SHALL NOT OPPRESS HIM. THERE SHALL BE NO CULT HARLOT OF THE DAUGHTERS OF ISRAEL, and no cult prostitute of the sons of Israel. YOU SHALL NOT BRING THE HIRE OF A HARLOT OR THE PRICE OF A DOG into the house of the LORD your God for any vow, for an abomination to the LORD your God are both of them. YOU SHALL NOT LEND ON INTEREST TO YOUR BROTHER — interest of silver, interest of food, interest of anything that is lent on interest; TO THE FOREIGNER YOU MAY LEND ON INTEREST, but to your brother you shall not, that the LORD your God may bless you in all you put your hand to in the land' (Deut 23:16-21) — the slave who fled from abroad to the land, his gate his own choice, Onkelos a slave of the nations, wronging is words (259:1-8); the cult harlot's Sinai seat compiled here, Tamar's word the tape's own; Onkelos the marriage with slaves the other way (260:1-2); the hire even a hundred lambs, the dog's price, the partners' nine and a dog, their offspring permitted (261:1-6 — Mishnah Temurah 6:2-3; the abomination one word with 17:1); the borrower warned, the five prohibitions (262:1-3 — Bava Metzia 5:10-11); to the foreigner a command or a permission two arms — THE LEVITICUS CELL'S IMPORT EDGE M-07 NAMES THIS VERSE; work_of_the_hand_blessed the tape's reference (263:1-4): the line writes escaped_slave_return_barred, slave_oppression_barred, cult_prostitution_barred, harlots_hire_dogs_price_barred and interest_to_brother_barred (BLOCKS) and interest_to_foreigner_permitted (a STATUS) on israel_people |
| newlywed_millstone_kidnapper_declared | statute | a_new_wife_and_one_year | the newlywed, the millstone and the kidnapper declared — 'WHEN A MAN TAKES A NEW WIFE, HE SHALL NOT GO OUT WITH THE ARMY nor shall any matter pass over him; HE SHALL BE FREE FOR HIS HOUSE ONE YEAR and cheer his wife whom he took. HE SHALL NOT TAKE IN PLEDGE THE MILL OR THE UPPER STONE, for he takes a life in pledge. WHEN A MAN IS FOUND STEALING A SOUL OF HIS BROTHERS, of the sons of Israel, and treats him as a slave and sells him, THAT THIEF SHALL DIE; and you shall purge the evil from your midst' (Deut 24:5-7) — new to him, not the returning divorcee; nor water and food nor the roads — who do not even move from their places, the levirate widow among them (271:2-7 — Mishnah Sotah 8:4; 20:7's exemption widened to the year); Onkelos rejoice with his wife; two vessels two prohibitions, every vessel of food (272:1-2 — Bava Metzia 9:13; the Exodus cell's own forward reading of 24:6); stealing a soul by witnesses, not liable until he brings him into his domain and uses him, his own son and the half‑slave disputed (273:1-9 — Sanhedrin 11:1); that thief shall die — strangling; THE PURGE FORMULA'S NINTH AND LAST SEAT; Onkelos pali (search out, put away) for the purge: the line writes newlywed_year_exemption_commanded and kidnapper_death_commanded (STATUSES) and millstone_pledge_barred (a BLOCK) on israel_people |
| muzzle_declared | statute | you_shall_not_muzzle_an_ox | the muzzle declared — 'YOU SHALL NOT MUZZLE AN OX IN ITS TREADING' (Deut 25:4) — an ox: every beast, and the man too by the prototype — the laborer by the ox (287:1-2 — Bava Metzia 7's rows named in the English, the muzzle's scope a parameter); in its treading — the work of the ground, the finished and the unfinished (287:3); Abraham's beasts muzzled and Lot's not — the muzzle's first act the tape's own at Genesis 13:7 (286:1 reread): the line writes ox_muzzling_barred (a BLOCK) on israel_people |
| wrestlers_weights_declared | statute | when_men_strive_together_and_the_wife_of_one_draws_near | the wrestlers and the weights declared — 'WHEN MEN STRIVE TOGETHER, a man and his brother, and THE WIFE OF THE ONE DRAWS NEAR to deliver her husband from the hand of him who strikes him, and puts forth her hand and seizes his private parts: YOU SHALL CUT OFF HER HAND, YOUR EYE SHALL NOT PITY. YOU SHALL NOT HAVE IN YOUR BAG A STONE AND A STONE, a great and a small; YOU SHALL NOT HAVE IN YOUR HOUSE A MEASURE AND A MEASURE, a great and a small. A WHOLE AND JUST WEIGHT YOU SHALL HAVE, a whole and just measure you shall have, that your days may be long on the land which the LORD your God gives you; for an abomination to the LORD your God is everyone who does these, everyone who does unrighteously' (Deut 25:11-16) — the strife of 13:7 reread (292:1); the rescuer's license; the intent to humiliate — the five indemnities, the one who fell from the roof, THE VERSE THE MISHNAH'S OWN CITATION (292:2-4 — Mishnah Bava Kamma 8:1; the slave's humiliation disputed — 8:3); CUT OFF HER HAND READ TWICE — the rescue by another limb, and MONEY BY 19:21 (293:1-2 — the pity formula's operator, lev24's substitution on the hand); Exodus 21:22's strivers the twin; a weight and a weight in your bag, a measure and a measure in your house (294:1-4); the whole against the diminished, the just against the false; THE LOCAL CUSTOM BINDING EVEN TO THE BUYER'S GAIN (294:6-7 — Bava Batra 5:11); THE MARKET INSPECTOR AGRONOMOS, the Greek — the cleaning clocks (294:8 — Bava Batra 5:10); the reward clause's seat; the abomination's eighth seat, the false measure's sin like the forbidden unions (295:1-4 headless): the line writes wife_seizing_hand_cut_commanded and whole_just_weight_commanded (STATUSES), hand_cutting_pity_barred, diverse_weights_barred and diverse_measures_barred (BLOCKS) on israel_people |
| tithe_confession_declared | statute | given_to_the_levite_the_stranger_the_orphan_and_the_widow, not_in_mourning_not_in_uncleanness_not_for_the_dead | the tithe's removal and confession declared — 'WHEN YOU HAVE FINISHED TITHING all the tithe of your yield IN THE THIRD YEAR, the year of the tithe, and have GIVEN IT TO THE LEVITE, THE STRANGER, THE ORPHAN AND THE WIDOW, that they may eat in your gates and be satisfied, you shall say before the LORD your God: I HAVE REMOVED THE HOLY FROM THE HOUSE and have given it to the Levite … according to all Your commandment which You commanded me; I have not transgressed Your commandments and I have not forgotten; I HAVE NOT EATEN OF IT IN MY MOURNING, I HAVE NOT REMOVED OF IT IN UNCLEANNESS, I HAVE NOT GIVEN OF IT FOR THE DEAD; I have hearkened to the voice of the LORD my God … LOOK DOWN FROM YOUR HOLY HABITATION, from heaven, AND BLESS YOUR PEOPLE ISRAEL and the ground which You have given us, as You swore to our fathers, a land flowing with milk and honey' (Deut 26:12-15) — the removal's clock the last festival day of Passover of the fourth and the seventh year (302:1 — the end‑analogy with 31:10 and 15:1 weighed and REFUSED by the verse's own 'finished'; Maaser Sheni 5:6 cited in the spine's own Hebrew — the_removal_date READ BY CALL to food_tithe's parameter on file); each his share till satisfied — half a kav of wheat or a kav of barley (303:2 — Peah 8:5); THE CONFESSION IN ANY LANGUAGE (303:4 — Sotah 7:1) AT MINCHAH ON THE LAST FESTIVAL DAY (Maaser Sheni 5:10 — THE CALENDAR PARAMETER the_confessions_hour); the six clauses' referents (5:10-13); the second before the first bars the confession (5:11 — the order of the tithes); eaten in mourning, removed in uncleanness, given for the dead bar it (5:12 — THE THREE BLOCKS); Israelites and mamzerim confess, not converts nor freed slaves (5:14 — the confessors' three arms); 'we have done what You decreed, do what You promised' (303:20 — 5:13); the poor tithe REUSED (14:28's the first entry); at the counter's day (40, 11, 1), no marker |
| blessings_condition_declared | statute | blessed_the_fruit_of_womb_ground_and_beast | the blessings' condition declared — 'And it shall be, IF YOU DILIGENTLY HEARKEN TO THE VOICE OF THE LORD YOUR GOD to keep and do all His commandments which I command you this day, the LORD your God will set you HIGH ABOVE ALL THE NATIONS of the earth; and ALL THESE BLESSINGS SHALL COME UPON YOU and overtake you, because you hearken to the voice of the LORD your God: BLESSED SHALL YOU BE IN THE CITY AND BLESSED IN THE FIELD; BLESSED THE FRUIT OF YOUR WOMB AND THE FRUIT OF YOUR GROUND AND THE FRUIT OF YOUR BEAST, the increase of your cattle and the young of your flock; BLESSED YOUR BASKET AND YOUR KNEADING TROUGH; BLESSED SHALL YOU BE IN YOUR COMING IN AND BLESSED IN YOUR GOING OUT' (Deut 28:1-6) — 15:5's hearkening fourteen of seventeen in order (release_firstborn by CALL — its reuse the precedent), 11:13's plural the pair, 7:12's 'because you hear' (seven_nations by CALL); 'high above all the nations' 26:19's twin; Onkelos 'RECEIVE THE MEMRA': THE STATE ROW — the hearkening with TWO ARMS (28:1 and 28:15 SIXTEEN TOKENS IN ORDER, the condition and its negation — 13b's form, the DATA row the_hearkening_state naming the twelve twins seat for seat, 40:10-11); THE HOUSE'S SEATS (40:10 on 11:12 — the store, the dough, coming and going, eating and satisfaction, the innards of Exodus 23:25); 28:3 'BLESSED IN THE CITY AND IN THE FIELD' THE RECEIPT'S REFERENT (116:1 on 15:6 — 'and what did He spoke to you?'): THE POINTER 15:6 -> 28:3 PAID — the readback's pointer row at 28:3, the referent now spoken; 28:4/28:18 eight of eleven, 28:5/28:17 identical but for the first word, 28:3/28:16 and 28:6/28:19 the same (the twins the ink measured, the shelf's table 40:11): FOUR HEAVEN ENTRIES on Israel, each with its curse twin; blessings_for_hearing REUSED — the conditional heaven entry's third seat, the fullest; at the counter's day (40, 11, 1), no marker |
| heavens_treasure_lending_declared | statute | plenteous_in_goods_womb_beast_and_ground | the heavens' treasure, the lending and the head declared — 'The LORD will make you PLENTEOUS IN GOODS, in the fruit of your womb, the fruit of your beast and the fruit of your ground, on the ground which the LORD swore to your fathers to give you. THE LORD WILL OPEN TO YOU HIS GOOD TREASURE, THE HEAVENS, TO GIVE THE RAIN OF YOUR LAND IN ITS SEASON and to bless all the work of your hand; and YOU SHALL LEND TO MANY NATIONS AND YOU SHALL NOT BORROW. The LORD will make you THE HEAD AND NOT THE TAIL, and you shall be above only and not beneath, if you hearken … AND YOU SHALL NOT TURN ASIDE from all the words which I command you this day, right or left, to go after other gods to serve them' (Deut 28:11-14) — 7:13's list (womb, beast, ground) by CALL; 11:14's rain (blessing_and_curse.the_second_paragraph by CALL — the two named rains, the dates' parameter on file): rain_in_its_season REUSED, the rain state's blessing seat (40:12 — 28:12 and 11:17 the storehouse's keys; 306:6 'open' is widen and 'shut' is press); work_of_the_hand_blessed TWO UNMOVED — a REFERENCE, the count kept; 15:6's twin with 'lend' for 'pledge' (release_firstborn by CALL; 28:44 the reversal); 'above only and not beneath' Onkelos strong and weak; 'right or left' the five seats (17:11, 17:20 — courts_prophet by CALL); 148:7 on 17:2 — the one who serves other gods turns from the whole covenant: THE BLOCK turning_aside_barred the blessing's guard; at the counter's day (40, 11, 1), no marker |
| curses_condition_declared | statute | cursed_the_fruit_of_womb_ground_and_beast | the curses' condition declared — 'And it shall be, IF YOU WILL NOT HEARKEN TO THE VOICE OF THE LORD YOUR GOD to keep and do all His commandments and His statutes which I command you this day, ALL THESE CURSES SHALL COME UPON YOU and overtake you: CURSED SHALL YOU BE IN THE CITY AND CURSED IN THE FIELD; CURSED YOUR BASKET AND YOUR KNEADING TROUGH; CURSED THE FRUIT OF YOUR WOMB AND THE FRUIT OF YOUR GROUND, the increase of your cattle and the young of your flock; CURSED SHALL YOU BE IN YOUR COMING IN AND CURSED IN YOUR GOING OUT' (Deut 28:15-19) — the negation of 28:1 SIXTEEN IN ORDER (the ink's twin measured; THE STATE ROW's second arm); 11:28's 'the curse, if you do not hearken' (blessing_and_curse by CALL; blessing_and_curse_set ONE UNMOVED), 8:19-20's testimony (good_land.the_testimony by CALL — 'not hearken to the voice' 28:15, 45, 62 forward); 40:11 'the measure of good exceeds the measure of punishment — not in My power to curse in the house as in the field?' (Haggai 1:9 the answer — a Prophets seat, not read); the store 28:16, the dough 28:17, coming and going 28:19; 'you shall eat and not be satisfied' Leviticus 26:26 (tochacha.cascade by CALL — the fourth gate); FIVE HEAVEN ENTRIES — the conditional's mirror and the four twins seat for seat; at the counter's day (40, 11, 1), no marker |
| wife_house_vineyard_king_taken_declared | statute | a_wife_a_house_a_vineyard_another_takes, your_ox_your_ass_your_flock_taken, sons_and_daughters_to_another_people | the wife, the house, the vineyard and the king taken declared — 'A WIFE YOU SHALL BETROTH AND ANOTHER MAN SHALL LIE WITH HER; A HOUSE YOU SHALL BUILD AND NOT DWELL IN IT; A VINEYARD YOU SHALL PLANT AND NOT USE ITS FRUIT. YOUR OX SLAIN BEFORE YOUR EYES and you shall not eat of it; YOUR ASS ROBBED from before you and not returned to you; YOUR FLOCK GIVEN TO YOUR ENEMIES and none to save you. YOUR SONS AND YOUR DAUGHTERS GIVEN TO ANOTHER PEOPLE, and your eyes shall look and fail with longing for them all the day … THE FRUIT OF YOUR GROUND AND ALL YOUR LABOR A PEOPLE YOU KNOW NOT SHALL EAT … The LORD will smite you with SORE BOILS ON THE KNEES AND ON THE LEGS … FROM THE SOLE OF YOUR FOOT TO THE CROWN OF YOUR HEAD. The LORD WILL CARRY YOU AND YOUR KING whom you set over you TO A NATION which you have not known, you nor your fathers, and there you shall SERVE OTHER GODS, WOOD AND STONE; and you shall be AN ASTONISHMENT, A PROVERB AND A BYWORD among all the peoples where the LORD shall lead you' (Deut 28:30-37) — THE WAR CHAPTER'S THREE EXEMPTIONS INVERTED (20:5-7 — the house, the vineyard, the betrothed: refuge_war_family.the_priests_speech by CALL; 'and another man' the shared tokens — the reading's find 2); 'shall lie with her' THE SECOND KETIV/QERE, Onkelos the read form; the property laws' beasts (ordinances.courts by CALL — Exodus 23:4's returned ox TURNED); Leviticus 26:16's 'your enemies shall eat it' (tochacha by CALL); Onkelos 'the brain' for the crown, Job 2:7 a pointer ahead; THE KING OF 17:14-15 EXILED (courts_prophet.the_king by CALL — king_from_the_brothers_commanded the tape's); 'wood and stone' 4:28's (obey_horeb.the_exile_case by CALL — '28:36 and 28:64 forward'), Onkelos 'peoples worshipping errors', 'exile' for lead; SEVEN HEAVEN ENTRIES; at the counter's day (40, 11, 1), no marker |
| harvests_failed_stranger_head_declared | statute | sons_and_daughters_into_captivity | the harvests failed and the stranger the head declared — 'MUCH SEED YOU SHALL CARRY OUT TO THE FIELD AND LITTLE GATHER IN, for the locust shall consume it. VINEYARDS YOU SHALL PLANT AND TILL, but wine you shall not drink nor gather, for the worm shall eat them. OLIVES you shall have in all your borders, but with oil you shall not anoint yourself, for your olive shall drop off. SONS AND DAUGHTERS YOU SHALL BEGET, but they shall not be yours, FOR THEY SHALL GO INTO CAPTIVITY. All your trees and the fruit of your ground the cricket shall possess. THE SOJOURNER IN YOUR MIDST SHALL RISE ABOVE YOU higher and higher, and you shall come down lower and lower; HE SHALL LEND TO YOU AND YOU SHALL NOT LEND TO HIM; HE SHALL BE THE HEAD AND YOU THE TAIL' (Deut 28:38-44) — 28:39 and 28:40 no kin at all by shared tokens (the reading's find 1); the three of 7:13's list undone (the grain, the wine, the oil); Leviticus 26:33 the exile's seat by CALL; 28:12-13 INVERTED and 15:6's lending reversed (release_firstborn by CALL — '28:44 the reversal'); Onkelos strong and weak; the sojourner the uncircumcised one of 14:21 (food_tithe by CALL — the two sojourners); THREE HEAVEN ENTRIES; at the counter's day (40, 11, 1), no marker |
| eagle_nation_siege_declared | statute | it_eats_the_fruit_of_your_beast_and_your_ground | the eagle nation and the siege declared — 'The LORD WILL BRING A NATION AGAINST YOU FROM AFAR, FROM THE END OF THE EARTH, AS THE EAGLE FLIES, a nation whose tongue you shall not understand, a nation of fierce countenance which shall not regard the old nor favor the young; and IT SHALL EAT THE FRUIT OF YOUR BEAST AND THE FRUIT OF YOUR GROUND until you are destroyed, and shall leave you no grain, wine or oil, the increase of your cattle or the young of your flock … And IT SHALL BESIEGE YOU IN ALL YOUR GATES UNTIL YOUR HIGH AND FORTIFIED WALLS FALL in which you trusted, in all your land' (Deut 28:49-52) — 'as the eagle flies' the eagle's three seats in the book (14:12, 28:49, 32:11); 7:13's list undone (seven_nations by CALL — blessings_for_hearing's row '28:51 forward'); Leviticus 26:25's 'gathered into your cities … the pestilence' (tochacha.cascade(3) by CALL — the fourth gate); the siege law of 20:19-20 the tape's (siege_law_declared — the readback row TURNED: Israel the besieged); Onkelos plain; TWO HEAVEN ENTRIES; at the counter's day (40, 11, 1), no marker |
| sons_flesh_siege_declared | statute | the_tender_man_and_the_delicate_woman_grudge_their_children | the sons' flesh in the siege declared — 'And YOU SHALL EAT THE FRUIT OF YOUR OWN WOMB, THE FLESH OF YOUR SONS AND YOUR DAUGHTERS whom the LORD your God has given you, IN THE SIEGE AND IN THE DISTRESS with which your enemy shall distress you. THE TENDER MAN AMONG YOU AND THE VERY DELICATE, his eye shall be evil toward his brother and toward the wife of his bosom and toward the rest of his children … so that he will not give to one of them of the flesh of his children … THE TENDER AND DELICATE WOMAN among you who would not venture to set the sole of her foot on the ground … her eye shall be evil toward the husband of her bosom and toward her son and her daughter, and toward her afterbirth … for she shall eat them for want of all things IN SECRET, in the siege and in the distress' (Deut 28:53-57) — Leviticus 26:29's 'you shall eat the flesh of your sons and daughters' the twin (tochacha by CALL); the siege formula six in order at 28:53, 55, 57 (Jeremiah 19:9 the fourth seat, a pointer ahead OWED); 'the wife of his bosom' Onkelos 'the wife of his covenant' (13:7 the same), 'the afterbirth' Onkelos 'the little children'; 28:55's 'one of them' a distributive, no count (the reading's parser); 'in secret' the book's fourth; ONE HEAVEN ENTRY; at the counter's day (40, 11, 1), no marker |
| law_written_given | act | gave_it_to_the_priests_the_sons_of_levi_who_carry_the_ark | the law written and given — 'And MOSES WROTE THIS LAW AND GAVE IT TO THE PRIESTS THE SONS OF LEVI, who carry the ark of the covenant of the LORD, AND TO ALL THE ELDERS OF ISRAEL' (Deut 31:9) — THE ACT: the second of the four writings (Exodus 24:4, Numbers 33:2, 31:9, 31:22 — journeys' DATA); the ark's bearers (10:8 by CALL); the law's custody declared on the people; who wrote the last eight verses Bava Batra 14b-15a owed; at Moses' last day (40, 12, 7) — after THE ONE MARKER at 31:1 (the number's verse 31:2) |
| hakhel_reading_declared | statute | assemble_the_people_men_women_children_and_the_stranger, their_children_who_have_not_known_all_the_days_on_the_land | the hakhel's reading declared — 'And Moses commanded them saying: AT THE END OF EVERY SEVEN YEARS, AT THE SET TIME OF THE YEAR OF RELEASE, AT THE FEAST OF BOOTHS, when all Israel comes to appear before the LORD your God in the place which He shall choose, YOU SHALL READ THIS LAW BEFORE ALL ISRAEL IN THEIR EARS. ASSEMBLE THE PEOPLE, THE MEN AND THE WOMEN AND THE CHILDREN, AND YOUR STRANGER within your gates, THAT THEY MAY HEAR AND LEARN and fear the LORD your God and observe to do all the words of this law; and THEIR CHILDREN WHO HAVE NOT KNOWN may hear and learn to fear the LORD your God, all the days that you live on the land' (Deut 31:10-13) — THE HAKHEL: the institution's only seat in the Torah; three clauses one time (the release year's end by I2 FROM this verse — the Sifrei 109:2, 111:1, 302:1; the booths by CALL); the reader the king, the text Deuteronomy, the seven portions LINES ON THE TAPE (Sotah 7:8 read whole — the_hakhels_portions); the four classes 29:10's; THE POINTER ROW 15b owed for 31:10 PAID (17:18-19's copy of the law names 31:9-13 forward); the clock a calendar parameter the_hakhel_time; at Moses' last day (40, 12, 7) — after THE ONE MARKER at 31:1 (the number's verse 31:2) |
| song_written_taught | act | and_taught_it_to_the_children_of_israel | the song written and taught — 'And MOSES WROTE THIS SONG THE SAME DAY AND TAUGHT IT to the children of Israel' (Deut 31:22) — THE ACT: the fourth of the four writings (journeys' DATA); 'the same day' THE MARKER'S DAY (31:2's 'this day' and 31:22's 'the same day' one day); the command of 31:19 done — a receipt‑shaped close without the formula, no register seat; the song's text chapter 32's, ahead; at Moses' last day (40, 12, 7) — after THE ONE MARKER at 31:1 (the number's verse 31:2) |
| joshua_commissioned_at_tent | speech | you_shall_bring_the_children_of_israel_into_the_land_i_swore | Joshua commissioned at the Tent — 'And HE COMMISSIONED JOSHUA the son of Nun and said: BE STRONG AND OF GOOD COURAGE, for YOU SHALL BRING THE CHILDREN OF ISRAEL INTO THE LAND WHICH I SWORE TO THEM, AND I WILL BE WITH YOU' (Deut 31:23) — THE LORD'S SPEECH in the Tent: the second commission, by the LORD's own mouth (Numbers 27:18-23's the first, by Moses' hand before Eleazar — the kin's kinds joshua_commission_commanded and joshua_commissioned; the fields none of those: a new kind); 31:7's 'you shall go with' made 'you shall bring'; 'I will be with you' Exodus 3:12's to Moses; Joshua 1:5-6, 1:9 the run — a pointer ahead owed; the Sifrei 305:6 the spine's last row; at Moses' last day (40, 12, 7) — after THE ONE MARKER at 31:1 (the number's verse 31:2) |
| song_heights_honey_rock_declared | speech | curd_of_kine_milk_of_sheep_fat_of_lambs_rams_of_bashan_and_he_goats | the heights and the feast declared — 'HE MADE HIM RIDE ON THE HIGH PLACES OF THE EARTH, and he ate the fruitage of the field; HE MADE HIM SUCK HONEY OUT OF THE CRAG AND OIL OUT OF THE FLINTY ROCK; CURD OF KINE AND MILK OF SHEEP, with FAT OF LAMBS AND RAMS OF BASHAN and he‑goats, with the kidney‑fat of wheat; and of THE BLOOD OF THE GRAPE YOU DRANK foaming wine' (Deut 32:13-14) — the store's one mismatch (the qere beside the ketiv at 32:13 — the readback row VARIANT); the flint's five seats (good_land's two rocks by CALL); the feast DATED AND DIVIDED by the spine 317:2-6 (the altar's classes and the Torah's forms — Kilayim 3:2 and Peah 3:2 the cases at 317:6); the land's bounty AHEAD of the tape (Joshua's book cited never read — the readback marks it FORWARD); at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 32:48's selfsame day THAT day |
| song_i_am_he_declared | speech | sing_aloud_o_nations_of_his_people_he_avenges_the_blood_of_his_servants_and_makes_expiation_for_the_land_of_his_people | I am He and the land atones declared — 'SEE NOW THAT I, EVEN I, AM HE, AND THERE IS NO GOD WITH ME; I KILL AND I MAKE ALIVE, I HAVE WOUNDED AND I HEAL, AND THERE IS NONE THAT CAN DELIVER OUT OF MY HAND; FOR I LIFT UP MY HAND TO HEAVEN AND SAY: AS I LIVE FOREVER — IF I WHET MY GLITTERING SWORD, and My hand take hold on judgment, I WILL RENDER VENGEANCE TO MY ADVERSARIES, and will recompense those who hate Me; I will make My arrows drunk with blood, My sword shall devour flesh; SING ALOUD, O NATIONS, OF HIS PEOPLE, FOR HE AVENGES THE BLOOD OF HIS SERVANTS, renders vengeance to His adversaries, AND MAKES EXPIATION FOR THE LAND OF HIS PEOPLE' (Deut 32:39-43) — the song's creed (6:4's unity reaffirmed — hear_o_israel by CALL; the seven blank 'I' glosses patched by reference at the reading's tail); no father delivers a son, the soul beyond ransom (329:4 — Exodus 21:30's kofer, ordinances and incense_shekel by CALL); the oath by God's own life; the second and third vengeances; THE LAND ATONES (333:4 — Mishnah Berakhot 1:1 the case: the Shema morning and evening; Numbers 35:33's atonement by the shedder's blood, refuge by CALL); the unit deu_32_haazinu closes; at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 32:48's selfsame day THAT day |
| song_spoken_by_moses_and_hoshea | act | he_and_hoshea_the_son_of_nun | the song spoken by Moses and Hoshea (an ACT) — 'AND MOSES CAME AND SPOKE ALL THE WORDS OF THIS SONG IN THE EARS OF THE PEOPLE, HE AND HOSHEA THE SON OF NUN; AND WHEN MOSES MADE AN END OF SPEAKING ALL THESE WORDS TO ALL ISRAEL' (Deut 32:44-45) — THE FRAME OPENS (the second unit): the song spoken TWICE — 31:30's speaking on the tape (covenant_return_charge's line by CALL) and 32:44's coming: 334:1 sets 31:1's 'went' against 32:44's 'came' — THE SUCCESSOR'S COMING, a second act (the spine's own move); THE OLD NAME KEPT (334:3 — Hoshea of Numbers 13:16 by CALL to shelach: the same man; Tosefta Berakhot 1:15 on the callee's row); 'in the ears of the people' with Exodus 11:2 and 24:7; Onkelos THIS PRAISE; at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 32:48's selfsame day THAT day |
| set_your_heart_no_empty_matter_declared | statute | that_you_may_command_your_children_to_observe_to_do_all_the_words_of_this_law | set your heart, no empty matter declared (the STATUTE) — 'SET YOUR HEART TO ALL THE WORDS WHICH I TESTIFY AGAINST YOU THIS DAY, THAT YOU MAY COMMAND YOUR CHILDREN TO OBSERVE TO DO ALL THE WORDS OF THIS LAW; FOR IT IS NO VAIN THING FOR YOU, BECAUSE IT IS YOUR LIFE, AND THROUGH THIS THING YOU SHALL PROLONG YOUR DAYS ON THE LAND which you cross the Jordan to possess' (Deut 32:46-47) — the charge after the song: 'set your heart' here and Haggai thrice; the witness verb of the chain; 31:12's six words in order (the hakhel's children by CALL); MISHNAH CHAGIGAH 1:8 THE CASE at 335:1 (the mountains by a hair) and MISHNAH PEAH 1:1 INSIDE THE SPINE at 336:2 (the things without measure, the nest added — 18b's own row by CALL); the Sifrei 48:2, 48:10 — the thing you call empty is your life; 11:9's five in order — length_of_days_on_the_land_promised REUSED; at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 32:48's selfsame day THAT day |
| meribah_trespass_not_go_there_declared | speech | because_you_did_not_sanctify_me_in_the_midst_of_the_children_of_israel | Meribah's trespass and the seeing declared (a SPEECH of the LORD) — 'BECAUSE YOU TRESPASSED AGAINST ME in the midst of the children of Israel AT THE WATERS OF MERIBATH-KADESH, IN THE WILDERNESS OF ZIN; BECAUSE YOU DID NOT SANCTIFY ME IN THE MIDST OF THE CHILDREN OF ISRAEL — FOR YOU SHALL SEE THE LAND BEFORE YOU, BUT THERE YOU SHALL NOT GO, into the land which I give to the children of Israel' (Deut 32:51-52) — the plural of Numbers 20:12 (Moses and Aaron both); Numbers 27:14's four in order; Meribath‑kadesh here, 27:14 and Ezekiel 48:28 alone; THE REASON — Numbers 20:12's sentence read back (chukat.meribah by CALL — barred_from_the_land on Moses OPEN since 20:12, read not rewritten; 340:1 'you caused them' thrice: RUN CITATIONS); 34:4's 'there you shall not cross' AHEAD (341:1 and 357:27 — the four denials; cited never read, READ THEN COMPILE PER PORTION); Onkelos: you dealt falsely with My Word, the strife of Rekem; THE CHAPTER'S CLOSE; at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 32:48's selfsame day THAT day |
| moses_hundred_and_twenty_israel_wept_thirty_days | act | the_children_of_israel_wept_for_moses_in_the_plains_of_moab_thirty_days | Moses a hundred and twenty at his death, Israel wept thirty days — the years' and the weeping's ACT: 'AND MOSES WAS A HUNDRED AND TWENTY YEARS OLD WHEN HE DIED; HIS EYE WAS NOT DIM, NOR HIS NATURAL FORCE ABATED. AND THE CHILDREN OF ISRAEL WEPT FOR MOSES IN THE PLAINS OF MOAB THIRTY DAYS; AND THE DAYS OF WEEPING IN THE MOURNING FOR MOSES WERE ENDED' (Deut 34:7-8) — THE PARSER'S 120: 31:2's number restated on the marker's day (covenant_return_charge by CALL), NO SECOND MARKER; Genesis 6:3's hundred and twenty; the eyes of the dead dim and Moses' not (357:34), the freshness that wells even now (357:35 — a 'do not read'); Onkelos 'the splendor of the glory of his face did not change' (face_radiant on moses — Exodus 34:29); THE PARSER'S 30: Aaron's thirty (Numbers 20:29 — the two seats of 'thirty days'; mourned_thirty_days REUSED at its own forward seat on israel_people WITHOUT A DUE — a DURATION, no timer, the counter unmoved); THE NAZIRITE'S TERM FROM THIS VERSE by 'days'/'the days' (I2, 357:37 — Numbers 6:4; Nazir 1:3 the case): THE PARAMETER the_nazirites_term (naso's nazir_default_days by CALL); Numbers' own footer 'in the plains of Moab'; at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, the death THAT day (the seventh of Adar — the_death_date_of_moses 19b's calendar parameter); the thirty days of weeping a DURATION, the counter unmoved (the design's ruling) |

### A3. Kinds that carry a relation field and no dependent field (67)

| event kind | form | relation fields | English |
|---|---|---|---|
| married | act | husband | married — the taking and 'she became his wife' (the formula's verbs; the comfort that closes the mourning) |
| widow_sent | speech | levir | the widow sent to wait — 'sit as a widow in your father's house until Shelah grows': the deferral to a minor (Yevamot 4:6's refused plea); the wait written OPEN with no timer — the ink gives no number — and due when 38:14's own act arrives (shelah_grown; O1, 2026-09-07) |
| shelah_grown | act | levir | Shelah had grown — 'for she saw that Shelah had grown, and she was not given to him as a wife': the levir's duty DUE and unpaid, stated by the ink itself (O1, 2026-09-07 — the family scene's invented four‑day timer retired; the wait written open at 38:11, the duty written owed on Shelah here, the wait closed at 38:26) |
| bailment_claim | case | owner | a bailment claim — the case clauses 'when a man gives to his neighbor silver or vessels to keep' and 'a donkey or an ox or a sheep': the four keepers' matrix (Mishnah Shevuot 8:1) |
| sworn_denial_admitted | case | owner | a sworn denial admitted — the case clause 'and denies to his fellow a deposit... and swears falsely': restitution first, the fifth, the ram (Lev 5:20-26) |
| field_grazed | case | owner | a field grazed — the case clause 'when a man causes a field or a vineyard to be grazed and sends his beast and it grazes in another's field': he pays from the best of his field and the best of his vineyard — the third class, the tooth (Mishnah Bava Kamma 1:1) |
| fire_spread | case | owner | a fire spread — the case clause 'when fire goes out and finds thorns and a stack or the standing grain or the field is consumed': the kindler of the fire surely pays — the fourth class (Mishnah Bava Kamma 1:1) |
| virgin_seduced | case | father | a virgin seduced — the case clause 'and when a man seduces a virgin who is not betrothed and lies with her, he shall surely pay the bride‑price for her to be his wife': the fine to the father (the amount a pointer to Deut 22:29's fifty), and the payments table — the seducer three, the rapist four (Mishnah Ketubot 3:4) |
| pregnant_woman_struck | case | husband | a pregnant woman struck — the case clause 'and when men fight and strike a pregnant woman and her children come out, and there is no fatality, he shall surely be fined as the woman's husband lays on him, and he shall give by the judges': the valuation before and after through the court; a person pays, an ox is exempt (Mishnah Bava Kamma 5:4) |
| silver_lent | case | lender | silver lent — the clause 'if silver you lend to My people, to the poor with you, you shall not be to him as a creditor; you shall not lay upon him interest' — the obligatory if (Mekhilta); the bite barred, the five who transgress (Mishnah Bava Metzia 5:1, 5:11) |
| garment_pledged | case | creditor | a garment taken in pledge — the clause 'if you take in pledge the garment of your fellow, until the sun sets you shall return it to him, for it is his only covering... and it shall be, when he cries to Me, I will hear, for I am gracious': the sunset TIMER on the taken garment (the day‑garment by day, the night‑garment by night — Mishnah Bava Metzia 9:13), and the cry heard |
| flesh_torn | case | owner | flesh torn in the field — the clause 'and men of holiness you shall be to Me; and flesh in the field, torn, you shall not eat; to the dog you shall throw it': the TRANSFER to the dog (the dog's wage — Mekhilta); the eater lashed (Mishnah Makkot 3:2); the torn that cannot live (Mishnah Chullin 3:1) |
| donkey_under_burden | case | owner, owner_helps | a hated man's donkey under its burden — the case clause 'when you see the donkey of one who hates you lying under its burden, and you would refrain from helping him, you shall surely unload with him': the unloading owed on the passer‑by — WITH HIM; if the owner sits by and says 'you do it', exempt (Mishnah Bava Metzia 2:10) |
| beast_struck_dead | case | owner | a beast struck dead — the clause 'and he who strikes a beast's life shall pay for it, life for life': the pay verb on the exchange formula, juxtaposed with the killing of a man in one verse (24:21) — the pair that fixes the tariff as money |
| leaven_found | case | owner | leaven found or seen — 'seven days leaven shall not be found in your houses' and 'no leaven shall be seen with YOU, nor leaven seen with you in all your borders': the possessive bounds the ban — the Jew's own leaven kept through Passover stands penalized after it, the gentile's and the deposited do not (Pesachim 5b-6a, 29a) |
| firstborn_born | case | owner | a firstborn born — 'sanctify to Me every firstborn, opener of every womb, among the children of Israel, of man and of beast' with the redemption clauses 'every firstling of a donkey you shall redeem with a lamb, and if you do not redeem it you shall break its neck; and every firstborn of man among your sons you shall redeem': the status at birth, the donkey's fork, the son's five sela (a fetched constant), the caesarean birth that never opened the womb (Niddah 40a) |
| land_sown | case | owner | the land sown — 'six years you shall sow your land and gather its produce, but the seventh you shall release it and let it lie, that the poor of your people may eat' (and at the second seat 'in plowing and in harvest you shall cease'): the seventh‑year TIMER on the LAND, and the worked‑land verbs barred in the seventh (Sukkah 44b: rest from hoeing, rest from clearing stones — Lev 25's labors by call to the jubilee engine) |
| harvest_reaped | case | owner | the harvest reaped in the land — the case clause 'when you come into the land which I give you and reap its harvest' with its gate 'and bread and parched grain and fresh ears you shall not eat until this very day, until you have brought the offering of your God': the new grain barred until the omer (the day itself when there is no bringing — R. Yehuda, Sifra Section 10 10) |
| sin_offering_designated | case | owner | a sin offering designated — 'and he shall bring his offering, a she‑goat without blemish, a female, for his sin which he sinned' and the leader's 'and he shall bring his offering, a kid of the goats, a male without blemish': HIS offering for HIS sin (two possessives — not the dead father's beast, not sin to sin), the rung changed by his means (by call to the sliding scale), the blemished beast redeemed into the next rung and the bird unredeemable |
| woman_gave_birth | case | mother | a woman gives birth — the chapter's head 'a woman, when she conceives and bears a male, she shall be impure seven days', 'and if she bears a female, she shall be impure two weeks', and the two gates 'no holy thing shall she touch, and to the sanctuary she shall not come': the impure days and the days of the blood of purity as TIMERS per mother (seven and thirty‑three, fourteen and sixty‑six — the sums forty and eighty computed from the written numbers; the unknown sex the union of both clocks), the holies barred through the term, the caesarean and the unformed sac exempt |
| purification_offering_brought | case | mother | the birthing mother's offering brought — 'and when the days of her purity are fulfilled, for a son or for a daughter, she shall bring a lamb of its first year for a burnt offering and a young pigeon or a turtledove for a sin offering', 'and if her hand finds not enough for a lamb, she shall take two turtledoves or two young pigeons', 'and he shall atone for her and she shall be pure from the source of her blood': accepted at the term's end (the lamb the flock burnt offering by call, the sin offering FIRST by call to the Lev 5 engine), disqualified inside the term, the sin offering the one withholder, one offering per term, the heirs' burnt offering without the sin offering |
| garment_mark_seen | case | owner | a mark seen in a garment — 'and the garment, when there is in it a mark of leprosy, in a garment of wool or in a garment of linen', 'and the priest shall see the mark and shut up the mark seven days', 'and he shall burn the garment', 'in fire shall you burn it', 'and it shall be washed a second time and be pure': the garment's two weeks as TIMERS, the spreading or standing mark BURNED (the garment and person asymmetry in the ink's own verbs), the departed mark washed a second time and released |
| house_mark_seen | case | owner | a mark seen in a house — 'and I put a mark of leprosy in a house of the land of your possession', 'and he whose house it is shall come and tell the priest', 'and he shall shut up the house seven days', 'and if the mark returns and breaks out in the house', 'and he shall demolish the house', 'and the priest shall pronounce the house pure, for the mark is healed': the house's three weeks as TIMERS (nineteen days), the ten houses of the Sifra's own transition table (dim or gone peels, spread pulls and scrapes and plasters, the return DEMOLISHES, quiet takes the birds) |
| thing_consecrated | case | owner | a thing consecrated — 'and if a beast of which they bring an offering to the LORD, all that he gives of it to the LORD shall be holy', 'and if any impure beast of which they do not bring an offering to the LORD, he shall stand the beast before the priest', 'and a man, when he sanctifies his house as holy to the LORD, the priest shall value it', 'only a firstborn which is born firstborn to the LORD among beasts, no man shall sanctify it': the altar class and the upkeep class by the chapter's own two paragraphs, the house valued by the priest, the firstborn sanctified for value alone, the unborn sanctified before its birth |
| substitute_declared | case | owner | a substitute declared — 'he shall not exchange it nor substitute it, good for bad or bad for good, and if he does substitute beast for beast, it and its substitute shall be holy', 'and if he does substitute it, it and its substitute shall be holy, it shall not be redeemed': the ban and its outcome in one clause (it takes, and forty), both directions, beast for beast as the class, one for two, no substitute of a substitute, the birds and the meal offerings and the community and partners excluded, the formula's two verbs, the inadvertent like the deliberate, the heir substitutes, the tithe's substitute not redeemed |
| consecrated_redeemed | case | redeemer | a consecrated thing redeemed — 'and if he redeems it, he shall add its fifth to the valuation', 'and if the sanctifier redeems his house, he shall add a fifth of the money of the valuation to it', 'and if it is of the impure beast, he shall ransom it at the valuation and add its fifth to it, and if it is not redeemed it shall be sold at the valuation', 'and if a man redeems of his tithe, he shall add its fifth to it', 'and if the one who sanctified the field redeems it, he shall add a fifth of the money of the valuation to it': the fifth censused at five seats and written on THE SANCTIFIER (another's redemption pays the valuation alone), the firstling donkey sent to the Passover engine, the owner's precedence arithmetic (a fifth of the total) by the jubilee engine on the field, the animal tithe and the devoted not redeemed |
| herd_tithed | case | owner | the herd and the flock tithed, the land's tithe — 'and all the tithe of the land, of the seed of the land, of the fruit of the tree, it is the LORD's, holy to the LORD', 'and all the tithe of the herd and the flock, all that passes under the rod, the tenth shall be holy to the LORD': the count under the rod with the tenth marked (not the proportion), herd and flock two pens and sheep with goats one, the naming errors by call to the jubilee engine (the ninth called tenth eaten blemished, the eleventh a peace offering when the name was uprooted), not examined good or bad, the land's tithe holy |
| brother_grew_poor | case | kinsman | a brother grown poor whose hand falters — 'and when your brother grows poor and his hand falters with you, you shall strengthen him': the support duty timed before he falls (the load on the donkey), support again even four or five times, your life first against his |
| field_consecrated | case | owner | a field of the holding consecrated — 'and if a man sanctifies to the LORD of the field of his holding, the valuation shall be by its seed, a homer of barley seed at fifty shekels of silver', 'and if after the jubilee he sanctifies his field, the priest shall reckon to him the money by the years remaining until the jubilee year, and it shall be deducted from the valuation', 'and the field in its going out in the jubilee shall be holy to the LORD as a devoted field, to the priest shall be its holding', 'in the jubilee year the field shall return to him from whom he bought it': the fifty per homer deducted by the years to a sela and a pundion, the fifth on the sanctifier's and the heir's redemption, the field's going out as an ENTITLEMENT (a timer to the fiftieth whose value is the route — to the priests, to him from whom he bought it, to his father, to all his brother priests, from the hand of another) RELEASED on the proclamation's arms (O6, 2026-09-07: Lev 27:21/27:24 by reference to the jubilee's verdict, Arakhin 29a:17 the exile's reach, Mishnah Arakhin 7:3-5 the rows, 7:4's three arms at the going out) |
| daughters_married | act | husbands | the daughters married — THE EXECUTION as a marriage: 'as the LORD commanded Moses, so did the daughters of Zelophehad; and Mahlah, Tirzah, Hoglah, Milcah and Noah the daughters of Zelophehad were wives to the sons of their uncles; of the families of the sons of Manasseh son of Joseph they were wives, and their inheritance remained on the tribe of the family of their father' (Num 36:10-12): the report clause of Lev 24:23 and Num 15:36 on the fourth case (computed); the names in the SECOND order (age — Bava Batra 120a:4; equal — 120a:5, Sifrei 133:2); 'to the sons of their uncles' (Onkelos: their father's brothers). Consumed by law_zelophehad: wife_taken (the family engine's registered effect — the wife taken) and inheritance_stayed_in_tribe (36:12's own clause); the tent daemon's execution branch is not used — no body entry opened; the first output's holding_owed stays OPEN (the giving is Josh 17:4, the readback's item) |
| sotah_case | case | husband_clean, husband_first | the suspected wife — the exam's case on 5:11-31: warned before witnesses, secluded the measure of defilement, the doubt; who drinks and who does not (the betrothed, the widow awaiting the levir, the forbidden marriages, the ailonit, the convert, the priest's wife, the eunuch's wife); the husband clean, the husband first; the witnesses (one for defilement, two for the seclusion; overseas; conspiring); the rite (the court, the gate, the uncovering, the water and dust, the vessel, the scroll — its text, material, ink, order, erasure, time, for her name; the oath — any language, the innocent clause first, amen amen, two oaths; the minchah — barley, no oil no frankincense, waved by her hand, brought near, not for its name; the order of drinking and offering; refusal before and after the erasure); the outcomes (guilty: the paramour too; merit suspends; innocent: cleared, conceives); the consequences (her husband, her paramour, the priesthood, terumah, levirate, the ketubah); the abolition |
| journeys_written | act | by_the_mouth_of_the_lord | the journeys written — 'these are the journeys of the children of Israel who went out of the land of Egypt by their hosts by the hand of Moses and Aaron; and MOSES WROTE their goings out by their journeys BY THE MOUTH OF THE LORD, and these are their journeys by their goings out' (Num 33:1-2): THE CHAPTER'S OWN ACT — the writing (the four Torah seats of 'and Moses wrote': Exodus 24:4, this, Deuteronomy 31:9, 31:22); 'these are the journeys' 10:28's first four words; 'by their hosts' sixteen seats all in Numbers; 'by the hand of Moses and Aaron' 33:1 and Psalm 77:21 alone; 'by the mouth of the LORD' at 33:2 and 33:38 (Moses wrote by it, Aaron went up by it — Onkelos 'by the WORD of the LORD'); the chiasm goings‑out / journeys; THE VALUE THE LIST — forty‑two places (Rameses and forty‑one camps, forty‑two 'journeyed' and forty‑two 'camped'), the DATA row the_stations built from the DB, each with its first telling and the tape's witness; a retelling never writes a camp twice — the list is the writing's value, the camps' days their first tellings' |
| release_law_declared | statute | the_creditor | the release declared — 'AT THE END OF SEVEN YEARS YOU SHALL MAKE A RELEASE; and this is the manner of the release: every creditor shall release what he lent his neighbor; he shall not exact it of his neighbor and his brother, because the LORD's release has been proclaimed; the foreigner you may exact … there shall be no needy among you, for the LORD will surely bless you in the land … if only you diligently hearken to the voice of the LORD your God … you shall lend to many nations and not borrow, rule over many nations and not be ruled' (Deut 15:1-6) — THE RELEASE AN EFFECT ON THE DEBTS AT THE SEVENTH YEAR'S END: the line writes debt_release_owed, a STATUS on Israel whose value is THE RELEASE DATE a CLOCK DATUM read from the cycle by CALL (yovel.cycle — the year whose class is sabbath_of_the_land; 'end' the year's end by I2 with 31:10 at the Sifrei 111:1; Rosh Hashanah 8b-9a the new year of the sabbatical; the running world before the entry 'no count'), ONE CALENDAR for the whole world (111:3-7 — the two paradigms deadlocked and broken by the analogy the row names in the Hebrew; R. Yose the Galilean's 'draws near' 111:8), THE ONSET after the conquest and the division and THE TERRITORY in the Land and outside it (111:9-11; Arakhin 32b, Gittin 36a‑b — the decree's arm, the two arms recorded), the object loans only (112:5-7; Mishnah Sheviit 10:1-2), the manner 'I release it' (112:1; Sheviit 10:8), the two years' powers (112:2-4 — the seventh year releases the loan, the jubilee frees the slave), THE EXACTION a BLOCK exaction_barred (112:8 'he shall not exact'; the neighbor and the brother two exclusions, the foreigner a positive command 113:1 by CALL to yovel.interest_scope), the pledge‑loan not released (113:2; Sheviit 10:2), HILLEL'S PROZBUL A PARAMETER FROM THE ANSWER SHEET (113:3; Sheviit 10:3-4; Gittin 36a-37b); THE TWO VERSES 15:4 and 15:11 a STATE VARIABLE the_needy_condition with two arms (114:1, 118:1 — I13's question without its third verse); blessings_for_hearing REUSED at 15:5 (chapter 7's conditional heaven entry — a second entry on Israel; 28:1's header fourteen of seventeen in order); THE RECEIPT'S REFERENT AHEAD — 15:6's 'as He spoke to you' answered by 28:3 (116:1): the pointer row graded H until 28:3's sitting; lend not borrow, rule not be ruled (116:2-3 — 28:12 the twin) |
| levite_at_the_place_declared | statute | the_fathers | the Levite at the place declared — 'AND WHEN THE LEVITE COMES FROM ONE OF YOUR GATES, from all Israel where he sojourns, and comes WITH ALL THE DESIRE OF HIS SOUL to the place which the LORD will choose, HE SHALL MINISTER in the name of the LORD his God like all his brothers the Levites who stand there before the LORD; PORTION AS PORTION THEY SHALL EAT, besides his sales according to the fathers' (Deut 18:6-8) — the Levite here a priest (the Sifrei 168:1 — 208:1 the same at 21:5), from all the places of their dwellings (168:2), the blessing at another watch and the watches equal only at the three feasts (168:3-4), the floor and its disqualifications (169:1 — Mishnah Zevachim 2:1), portion as portion in the festival's limbs and the showbread (169:2 — Mishnah Sukkah 5:7), the fathers' barter of Sabbaths written by Onkelos into the verse (169:3): the line writes levite_service_at_the_place_permitted and equal_portions_commanded (STATUSES) on israel_people; levite_forsaking_barred 12:19's the reference |
| garments_nest_parapet_declared | statute | the_mother_and_the_young | the garments, the nest and the parapet declared — 'A MAN'S GEAR SHALL NOT BE ON A WOMAN, and a man shall not put on a woman's garment, for an abomination to the LORD your God is everyone who does these. When a bird's nest chances before you in the way, in any tree or on the ground, fledglings or eggs, and the mother sitting on the fledglings or on the eggs, YOU SHALL NOT TAKE THE MOTHER WITH THE YOUNG: SEND, YOU SHALL SEND THE MOTHER, and the young you may take for yourself, THAT IT MAY BE WELL WITH YOU AND YOU PROLONG YOUR DAYS. When you build a new house YOU SHALL MAKE A PARAPET FOR YOUR ROOF, and you shall not put blood in your house, if the faller falls from it' (Deut 22:5-8) — Onkelos the armament of a man: the woman not to bear arms, the man not to adorn as a woman (226:4-7); the abomination formula's fifth seat; the nest that chances, the prepared excluded, the hovering mother, even one fledgling or one egg, sent and returned even five times (227:1-11, 228:1-8 — Mishnah Chullin 12:3; the unclean bird exempt, the male pheasant disputed — Chullin 12:2); R. Judah flogged and does not send, the sages send (228:8 — Makkot 3:4 by the English); the new house the builder, the buyer, the heir alike; the roof ten handbreadths; the faller was to fall from the six days of creation, yet the owner bears it (229:1-11 — Onkelos a liability of a death sentence); the four‑by‑four house of nine laws (229:10): the line writes cross_dressing_barred and house_bloodguilt_barred (BLOCKS), mother_bird_sending_commanded and parapet_commanded (STATUSES) on israel_people |
| fathers_wife_assembly_declared | statute | his_fathers_wife_and_his_fathers_skirt | the father's wife and the assembly declared — 'A MAN SHALL NOT TAKE HIS FATHER'S WIFE, and shall not uncover his father's skirt. HE THAT IS CRUSHED OR CUT SHALL NOT ENTER THE ASSEMBLY OF THE LORD. A MAMZER (one born of a forbidden union) SHALL NOT ENTER THE ASSEMBLY OF THE LORD, even the tenth generation shall not enter. AN AMMONITE OR A MOABITE SHALL NOT ENTER THE ASSEMBLY OF THE LORD, even the tenth generation … FOR EVER, because they met you not with bread and water in the way when you came out of Egypt, and because he hired against you Balaam son of Beor … to curse you; and the LORD your God would not hear Balaam, and THE LORD YOUR GOD TURNED THE CURSE INTO A BLESSING FOR YOU, because the LORD your God loved you. YOU SHALL NOT SEEK THEIR PEACE nor their good all your days for ever. YOU SHALL NOT ABHOR AN EDOMITE, FOR HE IS YOUR BROTHER; you shall not abhor an Egyptian, for you were a sojourner in his land; the sons born to them, THE THIRD GENERATION SHALL ENTER the assembly of the LORD' (Deut 23:1-9) — the father's wife even after his death, the widow awaiting the levir of his father (246:1); who is crushed, even one testicle; the cut member with a hair's breadth of the corona fit (247:1-5 — Mishnah Yevamot 8:2); by heaven excluded; who is a mamzer — R. Akiva, Shimon the Temanite, R. Yehoshua three arms (248:1-5 — Yevamot 4:13); the tenth generation for ever by the verbal analogy with Ammon; the Ammonite and not the Ammonitess, the Moabite and not the Moabitess (249:1-4 — Yevamot 8:3; TRADITION OVER ARGUMENT at 253:2); the way of the world and Balak's counsel (250:1-5); the peace call barred for them (251:1-3 — 2:9's Moab spared as a nation); the Edomite though he came with the sword, the Egyptian though they drowned your sons (252:1-2, 253:1-3): the line writes fathers_wife_barred and ammon_moab_peace_barred (BLOCKS), crushed_barred_from_assembly, forbidden_union_offspring_barred, ammon_moab_barred_forever and edom_egypt_third_generation_admitted (STATUSES) on israel_people |
| camp_holiness_declared | statute | for_the_lord_walks_in_your_camp | the camp's holiness declared — 'WHEN THE CAMP GOES OUT AGAINST YOUR ENEMIES, YOU SHALL KEEP YOURSELF FROM EVERY EVIL THING. When there is among you a man who is not clean by a chance of the night, HE SHALL GO OUT OF THE CAMP, he shall not come into the midst of the camp; and toward evening HE SHALL BATHE IN WATER, and when the sun sets he shall come into the midst of the camp. And YOU SHALL HAVE A PLACE OUTSIDE THE CAMP and go out there; and you shall have A SPADE AMONG YOUR WEAPONS, and when you sit down outside you shall dig with it and turn back and cover what comes from you. For THE LORD YOUR GOD WALKS IN THE MIDST OF YOUR CAMP to deliver you and to give your enemies before you; AND YOUR CAMP SHALL BE HOLY, that He see no unseemly thing in you and turn away from you' (Deut 23:10-15) — against your enemies not your brothers; the three cardinal sins the evil thing, the Presence removed by lewdness (254:1-4); THE NIGHT'S CHANCE THIS CHAPTER'S OWN LAW — the camp of Numbers 5 holds no seat for the emitter; the camp of the Presence, the three camps' ladder (255:1-3); the immersion by day, the entry at sunset (256:1-2 — Mishnah Berakhot 3:5; Zavim 2:3); a hand is a place, Onkelos a prepared place; a spade among your weapons (257:1-3); His Shekhinah (indwelling presence) walks, His Memra (word) turns; the Shema not read before filth (258:1-4): the line writes camp_evil_thing_guarded, nocturnal_unclean_exit_commanded, camp_latrine_commanded and camp_holiness_required (STATUSES) on israel_people |
| leprosy_miriam_declared | statute | remember_what_the_lord_did_to_miriam | the leprosy's charge and Miriam's remembrance declared — 'TAKE HEED IN THE PLAGUE OF LEPROSY to keep very carefully and to do ACCORDING TO ALL THAT THE LEVITE PRIESTS TEACH YOU; as I commanded them you shall keep to do. REMEMBER WHAT THE LORD YOUR GOD DID TO MIRIAM in the way when you came out of Egypt' (Deut 24:8-9) — take heed a prohibition, the one imperative of the four chapters; the priest declares, even a learned Israelite instructs him (274:1-6 — the tracks' standing verdicts the Leviticus daemon's, the priests' declaration a parameter); as I commanded them — the whole law of the plagues, Leviticus 13-14 the seat; remember with the mouth — Miriam the paradigm of evil speech, the tape's own act at Numbers 12 the readback's reference (a retelling, never a second act); on the way when you came out of Egypt the three remembrances' one phrase (275:1-3): the line writes leprosy_priests_teaching_commanded and miriam_remembrance_commanded (STATUSES) on israel_people |
| amalek_remembrance_declared | statute | when_the_lord_gives_you_rest | Amalek's remembrance declared — 'REMEMBER WHAT AMALEK DID TO YOU in the way when you came out of Egypt: how he met you in the way and cut off your rear, all the stragglers behind you, when you were faint and weary, and he feared not God. And it shall be, WHEN THE LORD YOUR GOD GIVES YOU REST from all your enemies around, in the land which the LORD your God gives you for an inheritance to possess it, YOU SHALL BLOT OUT THE MEMORY OF AMALEK FROM UNDER HEAVEN; YOU SHALL NOT FORGET' (Deut 25:17-19) — remember with the mouth, do not forget in the heart (296:1, 296:9); the three remembrances' one phrase; met you by chance, by cooling, by nocturnal uncleanness — the three homographs (296:2-3); the stragglers (Onkelos); he feared not God — the one God of the four chapters; the tape's amalek_came at Exodus 17:8 the readback's reference (a retelling, never a second act); the three commandments on entering — the king, Amalek, the house (296:5-6); the rest 1 Samuel 15's clock the run's citation AHEAD, a pointer owed; the gift formula's seat; amalek_to_be_blotted Exodus 17:14's heaven entry on Amalek the tape's reference — the command on Israel written HERE; THE TWO BLOTTINGS — Amalek's memory and the dead brother's name (296:9; 25:6's twin); you shall not forget twice in the Torah (25:19, 31:21); forgetting_barred 8:11's the reference, a new block on Amalek's memory: the line writes amalek_remembrance_commanded and amalek_memory_blotting_commanded (STATUSES) and amalek_forgetting_barred (a BLOCK) on israel_people |
| covenant_formula_declared | statute | this_day_the_lord_commands_you_to_do_these_statutes, the_lord_you_have_declared_this_day_to_be_your_god, the_lord_has_declared_you_this_day_his_treasured_people | the covenant formula declared — 'THIS DAY THE LORD YOUR GOD COMMANDS YOU TO DO THESE STATUTES AND JUDGMENTS; you shall keep and do them with all your heart and with all your soul. THE LORD YOU HAVE DECLARED THIS DAY TO BE YOUR GOD, and to walk in His ways and to keep His statutes, His commandments and His judgments and to hearken to His voice; AND THE LORD HAS DECLARED YOU THIS DAY TO BE HIS TREASURED PEOPLE, as He spoke to you, and to keep all His commandments; and TO SET YOU HIGH ABOVE ALL THE NATIONS which He has made, for praise, for a name and for glory, and that you be A HOLY PEOPLE to the LORD your God, as He spoke' (Deut 26:16-19) — THE VERSES WITHOUT A SPINE ROW, compiled on Onkelos and the ink alone: 'this day' the counter's day; 'with all your heart and all your soul' 6:5's pair; the causative of 'say' at 26:17-18 alone in the Bible — Onkelos 'you have CHOSEN', 'in ways that are right before Him', 'to RECEIVE HIS MEMRA' (the Word); 'His treasured people, AS HE SPOKE TO YOU' Exodus 19:5-6's offer (treasured_people the tape's heaven entry UNMOVED; the first AS_WHEN pointer — a RUN CITATION), Onkelos 'a BELOVED people'; 'high above all the nations' 28:1's twin, 'a holy people … as He spoke' 7:6 and 14:2 (the second pointer); the mutual declaration two STATUSES and the promise's arm two conditional HEAVEN entries (blessings_for_hearing's form) — no case of the Mishnah; the statutes' block of the register (12:1, 28:69] closing at the footer; at the counter's day (40, 11, 1), no marker |
| people_this_day_declared | statute | this_day_you_have_become_a_people_to_the_lord | the people this day declared — 'And MOSES AND THE PRIESTS THE LEVITES SPOKE to all Israel saying: BE SILENT AND HEAR, O Israel: THIS DAY YOU HAVE BECOME A PEOPLE TO THE LORD YOUR GOD. You shall HEARKEN TO THE VOICE of the LORD your God AND DO HIS COMMANDMENTS AND HIS STATUTES which I command you this day' (Deut 27:9-10) — the second frame the line's speaker (Moses and the priests the Levites); 'be silent' once in the Bible, Onkelos 'attend and hear'; 26:17-19's declaration MADE A STATUS on the day — Onkelos 'a people BEFORE the LORD'; 291:6-7's 'Dt.27:9' the translator's misprint — no shelf row on the verse (the readback row VARIANT against covenant_offered and the covenant formula's own line); 'hearken to the voice … and do' — Onkelos 'RECEIVE THE MEMRA of the LORD' (26:14 and 28:1 the same rendering): the condition 28:1 tests; 5:1's four verbs the frame's kin (covenant_at_horeb by CALL); at the counter's day (40, 11, 1), no marker |
| moab_recital_declared | statute | you_have_seen_all_the_lord_did_in_egypt | the Moab recital declared — 'And MOSES CALLED TO ALL ISRAEL and said to them: YOU HAVE SEEN ALL THAT THE LORD DID before your eyes in the land of Egypt … the great trials, the signs and the wonders; and I led you FORTY YEARS in the wilderness, your garments did not wear out … bread you did not eat … Sihon and Og … and we took their land … KEEP THE WORDS OF THIS COVENANT' (Deut 29:1-8) — a RETELLING of the tape's own story (the plagues, the manna, the garment and the foot, Sihon and Og — T1 reference rows, never a second act), closing on the one command; 'the words of this covenant' 28:69's footer phrase reopened; Onkelos 'the trials rendered miracles'; at the counter's day (40, 11, 1), before the marker |
| covenant_oath_entered_declared | statute | standing_this_day_all_of_you_before_the_lord | the covenant and the oath entered declared — 'YOU STAND THIS DAY, ALL OF YOU, BEFORE THE LORD YOUR GOD: your heads, your tribes, your elders and your officers, every man of Israel, your children, your wives and your stranger in your camp, FROM THE HEWER OF YOUR WOOD TO THE DRAWER OF YOUR WATER, TO ENTER INTO THE COVENANT of the LORD your God AND INTO HIS OATH … that He may establish you this day for a people to Himself … AS HE SPOKE TO YOU AND AS HE SWORE TO YOUR FATHERS … and not with you alone … but WITH HIM WHO STANDS HERE WITH US THIS DAY … AND WITH HIM WHO IS NOT HERE WITH US THIS DAY' (Deut 29:9-14) — the four classes (31:12's list ahead), the oath's own word in Onkelos (momata at 29:11, 13, 18 alone in the book), the covenant with the absent; the first AS_WHEN pointer a run citation of the oath lines; at the counter's day (40, 11, 1), before the marker |
| hidden_idolater_curse_declared | statute | the_lord_will_not_pardon_his_anger_smokes | the hidden idolater's curse declared — 'LEST THERE BE AMONG YOU a man or woman or family or tribe WHOSE HEART TURNS THIS DAY from the LORD our God to go and serve the gods of those nations; lest there be among you A ROOT BEARING GALL AND WORMWOOD; and when he hears the words of this oath HE BLESSES HIMSELF IN HIS HEART saying: I shall have peace though I walk in the stubbornness of my heart … THE LORD WILL NOT PARDON HIM … ALL THE CURSE WRITTEN IN THIS BOOK SHALL LIE UPON HIM, and the LORD will BLOT OUT HIS NAME from under heaven and SEPARATE HIM FOR EVIL from all the tribes of Israel' (Deut 29:15-20) — the individual under the nation's curse: two blocks on the heart, four heaven entries conditional; Onkelos: the root is a man, the watered and the thirsty the deliberate and the inadvertent; at the counter's day (40, 11, 1), before the marker |
| land_desolation_answer_declared | statute | the_nations_ask_why_the_lord_did_thus | the land's desolation and the nations' answer declared — 'THE LATER GENERATION … AND THE FOREIGNER … when they see the plagues of that land: BRIMSTONE AND SALT, a burning is all its land … LIKE THE OVERTHROW OF SODOM AND GOMORRAH, Admah and Zeboiim; and ALL THE NATIONS SHALL SAY: WHY has the LORD done thus to this land? … and they shall say: BECAUSE THEY FORSOOK THE COVENANT … and went and served other gods … and THE LORD UPROOTED THEM from their land in anger … AND CAST THEM INTO ANOTHER LAND, AS THIS DAY' (Deut 29:21-27) — the exile the heaviest; the ketiv and the qere at Zeboiim; 'like the overthrow' a comparative (the census's pointer FALSE); 'as this day' the speaker's day, no marker; at the counter's day (40, 11, 1), before the marker |
| hidden_and_revealed_declared | statute | the_hidden_things_are_the_lord_our_gods | the hidden and the revealed declared — 'THE HIDDEN THINGS ARE THE LORD OUR GOD'S, AND THE REVEALED ARE OURS AND OUR CHILDREN'S FOREVER, to do all the words of this law' (Deut 29:28) — the covenant's limit: the hidden deed is Heaven's, the revealed the public's duty; the dotted letters (Sanhedrin 43b owed to the docket); Onkelos 'the hidden BEFORE the LORD'; 'to do all the words of this law' six in order with 28:58 and 31:12; at the counter's day (40, 11, 1), before the marker |
| return_and_gathering_declared | statute | return_to_the_lord_and_hearken_with_all_your_heart, the_lord_returns_your_captivity_and_has_compassion, brought_into_the_fathers_land_and_multiplied_above_them | the return and the gathering declared — 'And it shall be, WHEN ALL THESE THINGS COME UPON YOU, the blessing and the curse … AND YOU TAKE IT TO HEART among all the nations … AND RETURN TO THE LORD YOUR GOD and hearken to His voice … with all your heart and with all your soul, THEN THE LORD YOUR GOD WILL RETURN YOUR CAPTIVITY and have compassion upon you, and will return and GATHER YOU FROM ALL THE PEOPLES … if your outcasts be AT THE END OF HEAVEN, from there He will gather you … and BRING YOU INTO THE LAND WHICH YOUR FATHERS POSSESSED … and MULTIPLY YOU ABOVE YOUR FATHERS' (Deut 30:1-5) — the exile case's recovery arm (4:29-31) told fully: the return the condition, the four promises conditional heaven entries; shuv seven times in the chapter; 30:5 with no kin by shared tokens; at the counter's day (40, 11, 1), before the marker |
| heart_circumcised_declared | statute | the_lord_circumcises_your_heart_to_love_him, rejoicing_over_you_as_he_rejoiced_over_your_fathers | the heart circumcised declared — 'And THE LORD YOUR GOD WILL CIRCUMCISE YOUR HEART and the heart of your seed, to love the LORD your God … that you may live; and the LORD your God WILL PUT ALL THESE CURSES UPON YOUR ENEMIES … and YOU SHALL RETURN AND HEARKEN … AND DO ALL HIS COMMANDMENTS … and the LORD your God WILL MAKE YOU ABOUND in all the work of your hand, in the fruit of your body, your cattle and your ground, for good; for THE LORD WILL AGAIN REJOICE OVER YOU for good, AS HE REJOICED OVER YOUR FATHERS' (Deut 30:6-10) — 10:16's command made the LORD's act (Onkelos 'the folly of your heart removed'); the curses turned on the enemies; 28:11's three fruits; THE FALSE SIX a second time at 30:9 ('rejoiced' the numeral's consonants — guarded by Onkelos's verb; 'as He rejoiced' a comparative, the pointer FALSE); at the counter's day (40, 11, 1), before the marker |
| crossing_charge_declared | statute | the_lord_your_god_crosses_before_you_and_joshua | the charge and the crossing declared — 'And MOSES WENT and spoke these words to all Israel, and said to them: I AM A HUNDRED AND TWENTY YEARS OLD THIS DAY; I can no more go out and come in; and the LORD has said to me: you shall not cross this Jordan. THE LORD YOUR GOD, HE WILL CROSS BEFORE YOU … JOSHUA, HE SHALL CROSS BEFORE YOU, AS THE LORD HAS SPOKEN; and the LORD will do to them AS HE DID TO SIHON AND TO OG … BE STRONG AND OF GOOD COURAGE, FEAR NOT nor be dismayed at them, for the LORD your God goes with you; He will not fail you nor forsake you' (Deut 31:1-6) — the narrative present returns; THE CLOCK'S ROW at 31:2 (the year the ink's — Exodus 7:7's eighty plus forty; the day the answer sheet's — the 7th of Adar, Tosefta Sotah 11:3): THE ONE MARKER, the counter's day moving for the first time since 1:3; the second and third AS_WHEN pointers run citations (3:28's charge, the kings' lines); the plural imperative; at Moses' last day (40, 12, 7) — after THE ONE MARKER at 31:1 (the number's verse 31:2) |
| joshua_charged_before_israel | act | the_lord_goes_before_you_he_will_not_fail_you | Joshua charged before all Israel — 'And MOSES CALLED JOSHUA and said to him IN THE SIGHT OF ALL ISRAEL: BE STRONG AND OF GOOD COURAGE, for YOU SHALL GO WITH THIS PEOPLE INTO THE LAND which the LORD swore to their fathers to give them, and you shall cause them to inherit it; and the LORD, He it is who goes before you; He will be with you; HE WILL NOT FAIL YOU NOR FORSAKE YOU; fear not nor be dismayed' (Deut 31:7-8) — THE ACT: the public charge (3:21-22's joshua_encouraged the private one); the seven tokens shared with 10:11 and Joshua 1:6 (the run is Joshua — a pointer ahead owed); 31:7 and 31:23 ten shared tokens; the write on Joshua's own ledger (the entity yehoshua — the fifth entry); at Moses' last day (40, 12, 7) — after THE ONE MARKER at 31:1 (the number's verse 31:2) |
| tent_summons_cloud_appeared | act | the_lord_appeared_in_the_pillar_of_cloud_at_the_tent_door | the Tent's summons and the cloud's appearance — 'And THE LORD SAID TO MOSES: behold, YOUR DAYS APPROACH TO DIE; CALL JOSHUA AND PRESENT YOURSELVES IN THE TENT OF MEETING, THAT I MAY COMMISSION HIM. And MOSES AND JOSHUA WENT and presented themselves in the tent of meeting. And THE LORD APPEARED IN THE TENT IN A PILLAR OF CLOUD, and the pillar of cloud stood over the door of the tent' (Deut 31:14-15) — THE ACT (the summons and the appearance one line): the death announced — bad tidings blessed (Berakhot 9:2 read whole, the Sifrei 304:1); Joshua to teach in Moses' lifetime (305:1 — the interpreter; Avot 1:6 read whole); the cloud's last standing in the Torah's narrative (the three gifts by three merits — Tosefta Sotah 11:4 read whole; the gifts' daemon owed to the death's sitting); glory_appeared REUSED on the tent (the seventh entry on the world, the sixth on the tent); at Moses' last day (40, 12, 7) — after THE ONE MARKER at 31:1 (the number's verse 31:2) |
| apostasy_and_hidden_face_foretold | speech | you_shall_sleep_with_your_fathers | the apostasy and the hidden face foretold — 'And THE LORD SAID TO MOSES: behold, YOU SHALL SLEEP WITH YOUR FATHERS; and THIS PEOPLE WILL RISE AND WHORE AFTER THE GODS OF THE LAND … and WILL FORSAKE ME AND BREAK MY COVENANT which I cut with them; then My anger shall be kindled against them in that day and I WILL FORSAKE THEM AND HIDE MY FACE FROM THEM, and they shall be devoured, and MANY EVILS AND TROUBLES SHALL FIND THEM; and they shall say in that day: is it not because our God is not among us …? and I WILL SURELY HIDE MY FACE in that day for all the evil which they have done, in that they turned to other gods' (Deut 31:16-18) — THE LORD'S SPEECH: the death's second announcement in the fathers' phrase (Genesis 47:30 by CALL); the foreknowledge written as conditional heaven entries; Onkelos 'I will remove My Shekhinah' at 31:17, 31:18 and 32:20; the people's saying the mirror of the nations' question (29:24); Chagigah 5a‑b and Sanhedrin 90b owed; at Moses' last day (40, 12, 7) — after THE ONE MARKER at 31:1 (the number's verse 31:2) |
| song_witnesses_called_declared | speech | i_will_proclaim_the_name_of_the_lord_ascribe_greatness | the witnesses called and the Rock declared — 'GIVE EAR, O HEAVENS, AND I WILL SPEAK, AND LET THE EARTH HEAR the words of my mouth; MY DOCTRINE SHALL DROP AS THE RAIN, my speech distil as the dew, as the small rain upon the tender grass and as the showers upon the herb; for I WILL PROCLAIM THE NAME OF THE LORD — ASCRIBE GREATNESS TO OUR GOD; THE ROCK, HIS WORK IS PERFECT, for all His ways are justice, a God of faithfulness and without iniquity, just and right is He' (Deut 32:1-4) — the song's opening: the heavens and the earth summoned a fifth time (4:26, 30:19, 31:28, 32:1 — obey_horeb's chain), the court law read into them by the spine thrice, the four rains words of Torah, the Name after twenty‑one words and the response (Berakhot 7:1), the Rock rendered the Mighty One (Onkelos); at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 32:48's selfsame day THAT day |
| song_crooked_generation_declared | speech | do_you_thus_requite_the_lord_o_foolish_people_and_unwise, is_he_not_your_father_who_acquired_you_he_made_you_and_established_you | the crooked generation declared — 'IS CORRUPTION HIS? NO — HIS CHILDREN'S IS THE BLEMISH, A PERVERSE AND CROOKED GENERATION; DO YOU THUS REQUITE THE LORD, O FOOLISH PEOPLE AND UNWISE? IS HE NOT YOUR FATHER WHO ACQUIRED YOU? He made you and established you' (Deut 32:5-6) — the broken syntax made a sentence by Onkelos (they corrupted themselves, the children who served idols); 'a perverse and crooked generation' once in the Bible (Sotah 1:7 — the measure for measure at 308:4); the five acquisitions (Avot 6:10 at 309:6); at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 32:48's selfsame day THAT day |
| song_found_in_the_desert_declared | speech | the_lord_alone_led_him_and_no_strange_god_with_him | found in the desert declared — 'HE FOUND HIM IN A DESERT LAND, and in the waste, the howling wilderness; HE COMPASSED HIM ABOUT, HE CARED FOR HIM, HE KEPT HIM AS THE APPLE OF HIS EYE; AS AN EAGLE STIRS UP HER NEST, hovers over her young, spreads her wings, takes them, bears them on her pinions — THE LORD ALONE LED HIM, AND THERE WAS NO STRANGE GOD WITH HIM' (Deut 32:10-12) — the desert the Torah's school (Onkelos at its fullest; the Sifrei 313); the tape's own lines RUN CITATIONS by kind (the manna, the water from the rock, the cloud and the well — exodus_story, beha, good_land by CALL); the camp's twelve mil (Tosefta Arakhin 1:4 at 313:9 — a parameter); Exodus 19:4's eagle the twin TAUGHT at 314:3; 'alone' with Numbers 23:9 (balak by CALL); Onkelos's world to come a DATA note; at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 32:48's selfsame day THAT day |
| song_face_hidden_foolish_nation_declared | speech | the_lord_saw_and_spurned_from_the_provoking_of_his_sons_and_daughters | the hidden face and the foolish nation declared — 'AND THE LORD SAW AND SPURNED, from the provoking of His sons and His daughters; and He said: I WILL HIDE MY FACE FROM THEM, I WILL SEE WHAT THEIR END SHALL BE, for they are a perverse generation, children in whom is no faithfulness; THEY HAVE ROUSED ME TO JEALOUSY WITH A NO-GOD, provoked Me with their vanities — AND I WILL ROUSE THEM TO JEALOUSY WITH A NO-PEOPLE, WITH A VILE NATION I WILL PROVOKE THEM; FOR A FIRE IS KINDLED IN MY NOSTRIL AND BURNS TO THE DEPTHS OF SHEOL, devours the earth and her produce, sets ablaze the foundations of the mountains' (Deut 32:19-22) — the narrative form opens the song's second movement; THE HIDDEN FACE THE THIRD TIME (31:17, 31:18, 32:20 — Onkelos 'I will remove My Shekhinah', the spine speaking Onkelos's words at 320:3): face_hidden_and_forsaken_foretold REUSED; the measure for measure (32:6's foolish people answered by the foolish nation — 28:49's eagle nation the compiled kin); Onkelos: no fire in God's nostril; at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 32:48's selfsame day THAT day |
| song_one_chasing_a_thousand_declared | speech | except_their_rock_had_sold_them_and_the_lord_had_delivered_them_up | one chasing a thousand and the vine of Sodom declared — 'IF THEY WERE WISE THEY WOULD UNDERSTAND THIS, they would discern their latter end; HOW SHOULD ONE CHASE A THOUSAND, AND TWO PUT TEN THOUSAND TO FLIGHT, EXCEPT THEIR ROCK HAD SOLD THEM, AND THE LORD HAD DELIVERED THEM UP? FOR THEIR ROCK IS NOT AS OUR ROCK, AND OUR ENEMIES ARE JUDGES; FOR THEIR VINE IS OF THE VINE OF SODOM, and of the fields of Gomorrah; THEIR GRAPES ARE GRAPES OF GALL, their clusters are bitter; THEIR WINE IS THE VENOM OF SERPENTS, and the cruel poison of asps' (Deut 32:29-33) — THE JOINED THOUSAND at 32:30 (the parser's [1, 1002] — the Sifrei 322:10 reads the four numbers aloud, 322:12 the arithmetic: a proverb, no count; the DATA row); THE STATE ROW at 32:30 (323:5 — the Torah done, one chases a thousand: Leviticus 26:8 and 28:7; undone, the reversal 28:25); THE ENEMY NEITHER WITNESS NOR JUDGE (Numbers 35:23 — Mishnah Sanhedrin 3:5 the case; refuge by CALL); 'judges' Exodus 21:22's pelilim (ordinances by CALL); Sodom the tape's Genesis 19 (mamre by CALL); Sotah 9:9's clusters ceased; at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 32:48's selfsame day THAT day |
| song_vengeance_in_store_declared | speech | the_lord_will_judge_his_people_and_repent_himself_for_his_servants | the cup in store and the vengeance declared — 'IS NOT THIS LAID UP IN STORE WITH ME, SEALED UP IN MY TREASURIES? VENGEANCE IS MINE, AND RECOMPENSE, AT THE TIME WHEN THEIR FOOT SHALL SLIP; for the day of their calamity is at hand, and the things to come upon them shall make haste; FOR THE LORD WILL JUDGE HIS PEOPLE, AND REPENT HIMSELF FOR HIS SERVANTS, when He sees that their stay is gone and there is none remaining, shut up or left at large; and He will say: WHERE ARE THEIR GODS, THE ROCK IN WHOM THEY TRUSTED, who ate the fat of their sacrifices and drank the wine of their libation? let them rise up and help you, let them be your protection' (Deut 32:34-38) — Onkelos's day of judgment (the translator's second eschatology, a DATA note); THE FRUIT OF DEEDS (324:2 — Tosefta Peah 1:1-3 THE CASES); the song's first vengeance (the foot's slip the exile in Onkelos); 32:36 quoted whole in Psalm 135:14 (the Writings' seat cited never read); 328's misprinted head (32:38's words under a marker reading 32:35 — the rows seated by their own words); THE NAME PROFANED PUNISHED AT ONCE (328:4 — a rule from the verse, Yoma 86a owed); at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 32:48's selfsame day THAT day |
| nebo_summons_die_as_aaron | speech | the_lord_spoke_to_moses_that_selfsame_day | the summons to Nebo, to die as Aaron died (a SPEECH of the LORD) — 'AND THE LORD SPOKE TO MOSES THAT SELFSAME DAY, saying: GO UP INTO THIS MOUNTAIN OF ABARIM, MOUNT NEBO, which is in the land of Moab, that is over against Jericho, AND BEHOLD THE LAND OF CANAAN which I give to the children of Israel for a possession; AND DIE IN THE MOUNT WHERE YOU GO UP, AND BE GATHERED TO YOUR PEOPLE, AS AARON YOUR BROTHER DIED IN MOUNT HOR AND WAS GATHERED TO HIS PEOPLE' (Deut 32:48-50) — the divine frame once in the chapter; 'the selfsame day' the eleventh in the Torah, THE MEASURE'S KIN TAUGHT at 337:1 (the flood's boarding Genesis 7:13, the exodus Exodus 12:41 — primeval, exodus_story by CALL); NO MARKER — the day 19b's (40, 12, 7); Numbers 27:12's five in order, ten tokens shared — THE COMMISSION'S MOUNTAIN (opening_speech by CALL: one mountain, three names; the debit OPEN to 34:1-4); the death commanded, the death itself 34:5's event AHEAD (the three gifts' daemon owed there); AARON'S DEATH THE RECEIPT (339:3 — the tape's Numbers 20:28 by CALL to chukat, journeys, second_tablets; a retelling never writes an act twice); Avot 5:6's twilight creations (Moses' grave); at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 32:48's selfsame day THAT day |
| blessing_reuben_and_judah_declared | speech | hear_lord_the_voice_of_judah_and_bring_him_to_his_people | Reuben and Judah blessed: 'LET REUBEN LIVE, AND NOT DIE, and let his men be a number. And this for Judah, and he said: HEAR, LORD, THE VOICE OF JUDAH, AND BRING HIM IN UNTO HIS PEOPLE; his hands shall contend for him, and You shall be a help against his adversaries' (Deut 33:6-7) — the three jussives; Onkelos's eternal life and the second death (THE WORLD TO COME — 347:1-5 Reuben's repentance at Bilhah, Genesis 35:22 on the tape; Sanhedrin 10:1 all Israel has a share); 'a number' Reuben's count (the censuses on the tape, counted 22); Judah's confession at Tamar the cause of Reuben's (348:1-9, Genesis 38:26 on the tape); SIMEON named nowhere, prayed for under Judah's verse (348:5-7, 349:1 — a DATA row, no write); Onkelos 'receive the prayer of Judah when he goes out to war'; at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 33:1's 'before his death' THAT day (342:1 — the hard words first, the blessing after) |
| blessing_levi_declared | speech | who_said_of_his_father_and_his_mother_i_have_not_seen_him_nor_acknowledged_his_brethren_nor_knew_his_sons_for_they_kept_your_word_and_observed_your_covenant, bless_lord_his_substance_and_accept_the_work_of_his_hands_smite_the_loins_of_those_who_rise_against_him_that_they_rise_not_again | Levi blessed — the Urim, the unseen father, the teaching and the incense, the substance and the risers: 'YOUR THUMMIM AND YOUR URIM BE WITH YOUR PIOUS MAN, whom You proved at Massah, with whom You strove at the waters of Meribah; WHO SAID OF HIS FATHER AND OF HIS MOTHER: I HAVE NOT SEEN HIM; neither did he acknowledge his brethren, nor knew he his own children; for they have observed Your word and keep Your covenant. THEY SHALL TEACH JACOB YOUR ORDINANCES, AND ISRAEL YOUR LAW; THEY SHALL PUT INCENSE before You, AND WHOLE BURNT OFFERING UPON YOUR ALTAR. BLESS, LORD, HIS SUBSTANCE, and accept the work of his hands; SMITE THROUGH THE LOINS OF THOSE WHO RISE UP AGAINST HIM, and of those who hate him, that they rise not again' (Deut 33:8-11) — the Thummim before the Urim once (Exodus 28:30's breastplate by reference); Massah and Meribah RUN CITATIONS (Exodus 17:7, Numbers 20:13 on the tape — exodus_story, chukat by CALL); the calf's sword on the maternal kin (350:1-3 — Exodus 32:26-29 on the tape, erection by CALL; the ketiv 'his son' and the qere 'his sons'); every ruling from the Levites' mouth (351:1 — 21:5 and 17:8-11 by CALL) and the two Torahs (351:2); the incense within and the whole offering (351:3-4 — incense_shekel and offerings by CALL); Korah and Uzziah the risers (352:1-4); Shekalim 1:1 the first of Adar's proclamations (352:14); at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 33:1's 'before his death' THAT day (342:1 — the hard words first, the blessing after) |
| blessing_benjamin_declared | speech | the_beloved_of_the_lord_shall_dwell_in_safety_by_him | Benjamin blessed — the beloved between His shoulders: 'Of Benjamin he said: THE BELOVED OF THE LORD SHALL DWELL IN SAFETY BY HIM; He covers him all the day, AND HE DWELLS BETWEEN HIS SHOULDERS' (Deut 33:12) — 'the beloved of the LORD' once in the Bible; Onkelos 'in his land the Shekhinah shall dwell' (the sanctuary in Benjamin's portion — ONKELOS AND THE SIFREI ONE TEACHING); the twelve rows seated here from Levi's piska by THE SEAT RULE (352:5-17 — the six called beloved, the first house and the last, the ox's shoulders and the sanctuary higher than the world with 17:8, Rachel's grave, Benjamin's four merits); THE SANCTUARY'S TRIBE A DISPUTE at 352:10 (Rabbi and R. Meir: Benjamin with the strip; R. Yehuda: Judah) an OPEN PARAMETER (place_name's in_one_of_your_tribes by CALL — Zevachim 118b owed); Eduyot 8:6 they offer though there is no Temple (352:8); the export's English printing 33:12 as another chapter's verse, the rows read by the Hebrew; at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 33:1's 'before his death' THAT day (342:1 — the hard words first, the blessing after) |
| blessing_gad_declared | speech | he_came_with_the_heads_of_the_people_he_executed_the_righteousness_of_the_lord_and_his_ordinances_with_israel | Gad blessed — the lioness, the first part and the lawgiver's portion, the heads of the people: 'Of Gad he said: BLESSED BE HE THAT ENLARGES GAD; HE DWELLS AS A LIONESS, and tears the arm, yea, the crown of the head. AND HE CHOSE A FIRST PART FOR HIMSELF, FOR THERE A PORTION OF A RULER WAS RESERVED; AND THERE CAME THE HEADS OF THE PEOPLE, HE EXECUTED THE RIGHTEOUSNESS OF THE LORD, AND HIS ORDINANCES WITH ISRAEL' (Deut 33:20-21) — Onkelos 'slays rulers with kings'; the border east the tape's (gad_reuben by CALL — land_possessed 6 UNMOVED; 355:1-5 the frontier's lion, first in and first to return); Menachot 8:3 Regev beyond the Jordan the second for oil (355:20); THE LAWGIVER'S PORTION IS MOSES' GRAVE — Onkelos 'there in his inheritance Moses the great scribe of Israel is buried' and 355:6 (Nebo in Reuben's by Numbers 32:38, the body borne four mil on the Shekhinah's wings, THE TWILIGHT CREATIONS — Avot 5:6): THE POINTER 33:21 -> 34:6 FORWARD, the tape's event AHEAD, never read here (READ THEN COMPILE PER PORTION; gad_reuben's DATA moses_grave by CALL); MOSES' RIGHTEOUSNESS THE POOR LAW of 15:7 (355:9 — release_firstborn by CALL, hand_opening_commanded 1); at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 33:1's 'before his death' THAT day (342:1 — the hard words first, the blessing after) |
| blessing_israel_dwells_alone_declared | speech | happy_are_you_o_israel_who_is_like_you_a_people_saved_by_the_lord_the_shield_of_your_help_and_the_sword_of_your_excellency | Israel dwells alone declared — the chapter's close: 'AND ISRAEL DWELLS IN SAFETY, THE FOUNTAIN OF JACOB ALONE, in a land of corn and wine; yea, his heavens drop down dew. HAPPY ARE YOU, O ISRAEL, WHO IS LIKE UNTO YOU, A PEOPLE SAVED BY THE LORD, THE SHIELD OF YOUR HELP, AND THAT IS THE SWORD OF YOUR EXCELLENCY; and your enemies shall dwindle away before you, AND YOU SHALL TREAD UPON THEIR HIGH PLACES' (Deut 33:28-29) — THREE 'ALONES' (356:5 — Jeremiah 15:17, Numbers 23:9 balak by reference, 33:28; 20b's owed pointer row at 33:28 PAID here, grade R); 'safety is security' with 352:6 (356:4 — Onkelos and the Sifrei one teaching); THE FOUNTAIN OF JACOB — Onkelos 'the blessing with which Jacob their father blessed them' and 356:6-7: Genesis 27:28's dew and corn THE KIN ONKELOS NAMES (blessed_with_dew_and_fat 1 on jacob — family by CALL, a RUN CITATION); the dew 32:2's four rains the reread (356:8); the four happinesses (356:9-13); the shield Genesis 15:1's (shield_promised 1 on abraham — mamre by reference); THE NECKS OF THEIR KINGS — Onkelos and 356:14 one teaching, Joshua 10:24 the Prophets' seat cited never read (FORWARD to the conquest's tape); the treading a homograph of the ban (high_places_banned 3 — FALSE); the unit deu_33_ve_zot closes here (twenty‑nine steps); at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, 33:1's 'before his death' THAT day (342:1 — the hard words first, the blessing after) |
| moses_went_up_to_nebo_and_saw_the_land | act | the_lord_showed_him_all_the_land_gilead_to_dan_naphtali_ephraim_and_manasseh_judah_to_the_hinder_sea | Moses went up to Nebo and the LORD showed him the land — the ascent's ACT: 'AND MOSES WENT UP FROM THE PLAINS OF MOAB TO MOUNT NEBO, THE TOP OF PISGAH, OVER AGAINST JERICHO; AND THE LORD SHOWED HIM ALL THE LAND, Gilead as far as Dan, and all Naphtali, and the land of Ephraim and Manasseh, and all the land of Judah as far as the hinder sea, and the South, and the Plain, the valley of Jericho, the city of palms, as far as Zoar' (Deut 34:1-3) — 32:49's command obeyed word for word (eight shared, 'over against Jericho' four in order — go_up_to_nebo_see_the_land_commanded on moses the tape's own line, a RUN CITATION by CALL to song_charge_nebo), 3:27's Pisgah refused then granted (opening_speech.the_plea), 'and Moses went up' Sinai's four ascents and this last; 357:1 AN ASCENT AND NOT A DESCENT; 357:1-25 THE LAND SHOWN AS THE FUTURE (each land with its judge or king; the hinder sea 'the last day' — Sanhedrin 10:1 the case; the Prophets' and the Writings' seats cited never read); Onkelos 'the head of the height', 'the western sea', 'the city of palms'; at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, the death THAT day (the seventh of Adar — the_death_date_of_moses 19b's calendar parameter); the thirty days of weeping a DURATION, the counter unmoved (the design's ruling) |
| moses_died_and_was_buried | act | moses_the_servant_of_the_lord_died_there_in_the_land_of_moab_by_the_mouth_of_the_lord | Moses died and was buried — the death's ACT: 'AND MOSES THE SERVANT OF THE LORD DIED THERE IN THE LAND OF MOAB BY THE MOUTH OF THE LORD. AND HE BURIED HIM IN THE VALLEY IN THE LAND OF MOAB OVER AGAINST BETH-PEOR; AND NO MAN KNOWS HIS GRAVE TO THIS DAY' (Deut 34:5-6) — THE DEATH IN AARON'S WORDS: 'by the mouth of the LORD' Numbers 33:38's, 'when he died' 33:39's, 'thirty days' 20:29's (chukat and journeys by CALL — RUN CITATIONS); 32:50's sentence executed WITHOUT A SHARED TOKEN — the twin by sense: THE SONG'S OWED POINTER 32:50 -> 34:5 PAID, gathered_to_his_people REUSED on moses, THE POINTER ROW 34:5 (grade R); 'the servant of the LORD' once in the Torah (Joshua 1:1 cited never read); WHO WROTE 'and Moses died there' a DISPUTE row (357:28 — Joshua; Rabbi Meir: Moses at dictation; Bava Batra 15a, Menachot 30a OWED); the soul taken by the Place Himself (E26, 357:30), the angel of death refused (305:5); Onkelos 'BY THE MEMRA OF THE LORD'; THE THREE GIFTS' THIRD EVENT — the last merit withdrawn at the third death (a STATUS on israel_people; Taanit 9a in beha by CALL; the standing daemon OWED); THE GRAVE IN GAD'S PORTION PAID — Onkelos 33:21, 355:6, 357:31, Tosefta Sotah 4:4's four mil (Sotah 1:9 Joseph's bones, Sotah 1:7 measure for measure the cases): THE BLESSING'S OWED POINTER 33:21 -> 34:6 PAID, THE POINTER ROW 34:6 (grade R); no man knows the grave — not even Moses (357:32); at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, the death THAT day (the seventh of Adar — the_death_date_of_moses 19b's calendar parameter); the thirty days of weeping a DURATION, the counter unmoved (the design's ruling) |
| no_prophet_like_moses_declared | act | there_arose_not_a_prophet_since_in_israel_like_moses_whom_the_lord_knew_face_to_face, all_the_signs_and_wonders_the_lord_sent_him_to_do_in_the_land_of_egypt_to_pharaoh_his_servants_and_his_land | no prophet like Moses declared — the epilogue's ACT: 'AND THERE AROSE NOT A PROPHET SINCE IN ISRAEL LIKE MOSES, WHOM THE LORD KNEW FACE TO FACE; all the signs and the wonders which the LORD sent him to do in the land of Egypt, to Pharaoh, his servants and his land; AND THE MIGHTY HAND AND THE GREAT TERROR WHICH MOSES WROUGHT IN THE SIGHT OF ALL ISRAEL' (Deut 34:10-12) — 18:15's and 18:18's prophet LIKE Moses promised and none arisen (prophet_like_moses_promised on israel_people — courts_prophet.the_prophet by CALL): THE PARAMETER the_prophets_bound (357:40's three differences — the king's cook E26; Balaam among the nations, Numbers 24:4, 24:16); 'face to face' Exodus 33:11's (erection.presence by CALL) and Numbers 12:8's 'mouth to mouth' the twin by sense (beha.miriam by CALL); 357:41 the face shown at death; Onkelos 'to whom the LORD was revealed face to face'; the signs Exodus 7:3's (exodus_story by CALL — RUN CITATIONS), the mighty hand the firstborn's plague and the great terror the sea (357:42-43; Exodus 14:31's great hand); 357:44 THE TABLETS BROKEN 'before your eyes' (9:17 — second_tablets and erection.tablets by CALL; Shabbat 87a OWED): THE EXPORT'S LAST ROW; THE BOOK'S EDGE — the unit deu_34_moses_death closes, the Torah's tape ends; at Moses' last day (40, 12, 7) — 19b's ONE MARKER at 31:1 (the number's verse 31:2); NO MARKER in this chapter, the death THAT day (the seventh of Adar — the_death_date_of_moses 19b's calendar parameter); the thirty days of weeping a DURATION, the counter unmoved (the design's ruling) |

## B. The code — every counterparty assignment (816)

Each row is one place a law names who is paid or owed. *typed: relation field* means the law copies a relation the typist supplied (the master, the husband, the owner); *derived from the world* means the law looked it up on the ledger; *typed: dependent / other field* means the counterparty is the party itself.

| class | assignments |
|---|---|
| a fixed token | 491 |
| computed in the function | 203 |
| typed: other field | 69 |
| typed: relation field | 40 |
| typed: dependent field | 13 |

| file | function | class | field or expression | source |
|---|---|---|---|---|
| cold_run_balak.py | law_balak | a fixed token | 'israel' | 'israel' |
| cold_run_balak.py | law_balak | a fixed token | 'israel' | 'israel' |
| cold_run_balak.py | law_balak | a fixed token | 'balaam' | 'balaam' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'balak' | 'balak' |
| cold_run_balak.py | law_balak | a fixed token | 'balaam' | 'balaam' |
| cold_run_balak.py | law_balak | a fixed token | 'balaam' | 'balaam' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'balaam' | 'balaam' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'balak' | 'balak' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'balaam' | 'balaam' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'the‑moabites' | 'the‑moabites' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'cozbi' | 'cozbi' |
| cold_run_balak.py | law_balak | a fixed token | 'pinchas' | 'pinchas' |
| cold_run_balak.py | law_balak | a fixed token | 'pinchas' | 'pinchas' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'the‑midianites' | 'the‑midianites' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'pinchas' | 'pinchas' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_balak.py | law_balak | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_bamidbar.py | law_census | a fixed token | 'aaron‑and‑sons' | 'aaron‑and‑sons' |
| cold_run_bamidbar.py | law_census | a fixed token | 'aaron‑and‑sons' | 'aaron‑and‑sons' |
| cold_run_bamidbar.py | law_census | a fixed token | 'HEAVEN' if event['who'] == 'non_priest' and DATA['zar_who_served']['value'] == 'death_by_heaven' else 'the‑court' | 'HEAVEN' if event['who'] == 'non_priest' and DATA['zar_who_served']['value'] == |
| cold_run_bamidbar.py | law_census | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_bamidbar.py | law_census | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_bamidbar.py | law_census | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_bamidbar.py | law_census | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_bamidbar.py | law_census | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_beha.py | law_beha | a fixed token | 'aaron‑and‑sons' | 'aaron‑and‑sons' |
| cold_run_beha.py | law_beha | a fixed token | 'moses' | 'moses' |
| cold_run_beha.py | law_beha | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_beha.py | law_beha | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_blessing_and_curse.py | law_blessing_and_curse | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_blessing_and_curse.py | law_blessing_and_curse | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_blessing_and_curse.py | law_blessing_and_curse | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_calendar.py | law_calendar | a fixed token | 'the‑house‑of‑the-LORD' | 'the‑house‑of‑the-LORD' |
| cold_run_calendar.py | law_calendar | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_calendar.py | law_calendar | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chatat.py | law_chatat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chatat.py | law_chatat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chatat.py | law_chatat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chatat.py | law_chatat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chatat.py | law_chatat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chatat.py | law_chatat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chatat.py | law_chatat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chatat.py | law_chatat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chatat.py | law_chatat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chatat.py | law_chatat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chatat.py | law_chatat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chatat.py | law_chatat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chatat.py | law_chatat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chatat.py | law_chatat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chatat.py | law_chatat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chukat.py | law_chukat | a fixed token | 'moses‑and‑aaron' | 'moses‑and‑aaron' |
| cold_run_chukat.py | law_chukat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chukat.py | law_chukat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chukat.py | law_chukat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chukat.py | law_chukat | a fixed token | 'edom' | 'edom' |
| cold_run_chukat.py | law_chukat | a fixed token | 'israel' | 'israel' |
| cold_run_chukat.py | law_chukat | a fixed token | 'edom' | 'edom' |
| cold_run_chukat.py | law_chukat | a fixed token | 'israel' | 'israel' |
| cold_run_chukat.py | law_chukat | a fixed token | 'eleazar' | 'eleazar' |
| cold_run_chukat.py | law_chukat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chukat.py | law_chukat | a fixed token | 'the‑king‑of‑arad' | 'the‑king‑of‑arad' |
| cold_run_chukat.py | law_chukat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chukat.py | law_chukat | a fixed token | 'israel' | 'israel' |
| cold_run_chukat.py | law_chukat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chukat.py | law_chukat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chukat.py | law_chukat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chukat.py | law_chukat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chukat.py | law_chukat | a fixed token | 'sihon' | 'sihon' |
| cold_run_chukat.py | law_chukat | a fixed token | 'israel' | 'israel' |
| cold_run_chukat.py | law_chukat | a fixed token | 'israel' | 'israel' |
| cold_run_chukat.py | law_chukat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chukat.py | law_chukat | a fixed token | 'israel' | 'israel' |
| cold_run_chukat.py | law_chukat | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_chukat.py | law_chukat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chukat.py | law_chukat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chukat.py | law_chukat | a fixed token | 'moses‑and‑aaron' | 'moses‑and‑aaron' |
| cold_run_chukat.py | law_chukat | a fixed token | 'eleazar' | 'eleazar' |
| cold_run_chukat.py | law_chukat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chukat.py | law_chukat | a fixed token | 'the‑king‑of‑arad' | 'the‑king‑of‑arad' |
| cold_run_chukat.py | law_chukat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chukat.py | law_chukat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chukat.py | law_chukat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chukat.py | law_chukat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_chukat.py | law_chukat | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_clocks.py | law_clocks | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_clocks.py | law_clocks | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_clocks.py | law_clocks | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_clocks.py | law_clocks | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_clocks.py | law_clocks | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_clocks.py | law_clocks | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_clocks.py | law_clocks | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_clocks.py | law_clocks | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_decalogue.py | law_decalogue | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_erection.py | law_erection | a fixed token | 'the‑sanctuary' | 'the‑sanctuary' |
| cold_run_erection.py | law_erection | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_erection.py | law_erection | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_erection.py | law_erection | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_erection.py | law_erection | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_erection.py | law_erection | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_erection.py | law_erection | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_erection.py | law_erection | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_erection.py | law_erection | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_erection.py | law_erection | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_erection.py | law_erection | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_erection.py | law_erection | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_erection.py | law_erection | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_erection.py | law_erection | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_erection.py | law_erection | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_exodus_story.py | law_exodus_story | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_exodus_story.py | law_exodus_story | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_exodus_story.py | law_exodus_story | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_exodus_story.py | law_exodus_story | a fixed token | 'israel' | 'israel' |
| cold_run_exodus_story.py | law_exodus_story | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_exodus_story.py | law_exodus_story | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_exodus_story.py | law_exodus_story | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_exodus_story.py | law_exodus_story | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_exodus_story.py | law_exodus_story | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_exodus_story.py | law_exodus_story | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_exodus_story.py | law_exodus_story | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_exodus_story.py | law_exodus_story | a fixed token | 'egypt_people' | 'egypt_people' |
| cold_run_exodus_story.py | law_exodus_story | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_exodus_story.py | law_exodus_story | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_exodus_story.py | law_exodus_story | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_exodus_story.py | law_exodus_story | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_exodus_story.py | law_exodus_story | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_exodus_story.py | law_exodus_story | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_food_tithe.py | law_food_tithe | a fixed token | 'the‑dog' | 'the‑dog' |
| cold_run_food_tithe.py | law_food_tithe | a fixed token | 'the‑poor' | 'the‑poor' |
| cold_run_gad_reuben.py | law_gad_reuben | a fixed token | 'israel' | 'israel' |
| cold_run_gad_reuben.py | law_gad_reuben | a fixed token | 'israel' | 'israel' |
| cold_run_gad_reuben.py | law_gad_reuben | a fixed token | 'israel' | 'israel' |
| cold_run_gad_reuben.py | law_gad_reuben | a fixed token | 'the‑amorite' | 'the‑amorite' |
| cold_run_gad_reuben.py | law_gad_reuben | a fixed token | 'moses' | 'moses' |
| cold_run_gad_reuben.py | law_gad_reuben | a fixed token | 'israel' | 'israel' |
| cold_run_gad_reuben.py | law_gad_reuben | a fixed token | 'the‑court' | 'the‑court' |
| cold_run_gad_reuben.py | law_gad_reuben | a fixed token | 'israel' | 'israel' |
| cold_run_gad_reuben.py | law_gad_reuben | a fixed token | 'the‑amorite' | 'the‑amorite' |
| cold_run_holiness.py | law_holiness | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_holiness.py | law_holiness | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_holiness.py | law_holiness | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_holiness.py | law_holiness | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_holiness.py | law_holiness | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_holiness.py | law_holiness | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_holiness.py | law_holiness | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_holiness.py | law_holiness | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_holiness_b.py | law_holiness_b | a fixed token | 'the‑priests' | 'the‑priests' |
| cold_run_holiness_b.py | law_holiness_b | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_holiness_b.py | law_holiness_b | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_holiness_b.py | law_holiness_b | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_holiness_b.py | law_holiness_b | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_holiness_b.py | law_holiness_b | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_incense_shekel.py | law_investiture | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_incense_shekel.py | law_investiture | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_incense_shekel.py | law_investiture | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_incense_shekel.py | law_investiture | a fixed token | 'the‑treasury' | 'the‑treasury' |
| cold_run_incense_shekel.py | law_investiture | a fixed token | 'the‑treasury' | 'the‑treasury' |
| cold_run_incense_shekel.py | law_investiture | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_incense_shekel.py | law_investiture | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_incense_shekel.py | law_investiture | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_incense_shekel.py | law_sabbath | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_incense_shekel.py | law_sabbath | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_incense_shekel.py | law_sabbath | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_joseph.py | law_joseph | a fixed token | 'jacob' | 'jacob' |
| cold_run_joseph.py | law_joseph | a fixed token | 'jacob' | 'jacob' |
| cold_run_joseph.py | law_joseph | a fixed token | 'potiphar' | 'potiphar' |
| cold_run_joseph.py | law_joseph | a fixed token | 'pharaoh‑of‑joseph' | 'pharaoh‑of‑joseph' |
| cold_run_joseph.py | law_joseph | a fixed token | 'pharaoh‑of‑joseph' | 'pharaoh‑of‑joseph' |
| cold_run_joseph.py | law_joseph | a fixed token | 'joseph' | 'joseph' |
| cold_run_joseph.py | law_joseph | a fixed token | 'egypt_people' | 'egypt_people' |
| cold_run_joseph.py | law_joseph | a fixed token | 'egypt_people' | 'egypt_people' |
| cold_run_joseph.py | law_joseph | a fixed token | 'egypt_people' | 'egypt_people' |
| cold_run_korach.py | law_korach | a fixed token | 'moses‑and‑aaron' | 'moses‑and‑aaron' |
| cold_run_korach.py | law_korach | a fixed token | 'moses‑and‑aaron' | 'moses‑and‑aaron' |
| cold_run_korach.py | law_korach | a fixed token | 'moses‑and‑aaron' | 'moses‑and‑aaron' |
| cold_run_korach.py | law_korach | a fixed token | 'moses' | 'moses' |
| cold_run_korach.py | law_korach | a fixed token | 'moses' | 'moses' |
| cold_run_korach.py | law_korach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_korach.py | law_korach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_korach.py | law_korach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_korach.py | law_korach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_korach.py | law_korach | a fixed token | 'moses' | 'moses' |
| cold_run_korach.py | law_korach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_korach.py | law_korach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_korach.py | law_korach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_korach.py | law_korach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_korach.py | law_korach | a fixed token | 'moses‑and‑aaron' | 'moses‑and‑aaron' |
| cold_run_korach.py | law_korach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_korach.py | law_korach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_korach.py | law_korach | a fixed token | 'moses' | 'moses' |
| cold_run_korach.py | law_korach | a fixed token | 'aaron' | 'aaron' |
| cold_run_korach.py | law_korach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_korach.py | law_korach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_korach.py | law_korach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_korach.py | law_korach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_korach.py | law_korach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_korach.py | law_korach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_korach.py | law_korach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_korach.py | law_korach | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_korach.py | law_korach | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_korach.py | law_korach | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_korach.py | law_korach | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_korach.py | law_korach | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_lev24.py | law_lev24 | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_lev24.py | law_lev24 | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_mamre.py | law_mamre | a fixed token | 'the‑two‑angels' | 'the‑two‑angels' |
| cold_run_mamre.py | law_mamre | a fixed token | 'abimelech' | 'abimelech' |
| cold_run_mamre.py | law_mamre | a fixed token | 'abimelech' | 'abimelech' |
| cold_run_mamre.py | law_mamre | a fixed token | 'abraham' | 'abraham' |
| cold_run_mamre.py | law_mamre | a fixed token | 'abraham' | 'abraham' |
| cold_run_mamre.py | law_mamre | a fixed token | 'jacob' | 'jacob' |
| cold_run_mamre.py | law_mamre | a fixed token | 'laban' | 'laban' |
| cold_run_mamre.py | law_mamre | a fixed token | 'rachel' | 'rachel' |
| cold_run_mamre.py | law_mamre | a fixed token | 'laban' | 'laban' |
| cold_run_mamre.py | law_mamre | a fixed token | 'laban' | 'laban' |
| cold_run_mamre.py | law_mamre | a fixed token | 'jacob' | 'jacob' |
| cold_run_mamre.py | law_mamre | a fixed token | 'laban' | 'laban' |
| cold_run_metzora.py | law_metzora | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_metzora.py | law_metzora | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_metzora.py | law_metzora | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_metzora.py | law_metzora | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_metzora.py | law_metzora | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_midian.py | law_midian | a fixed token | 'israel' | 'israel' |
| cold_run_midian.py | law_midian | a fixed token | 'israel' | 'israel' |
| cold_run_midian.py | law_midian | a fixed token | 'israel' | 'israel' |
| cold_run_midian.py | law_midian | a fixed token | 'the‑midianites' | 'the‑midianites' |
| cold_run_midian.py | law_midian | a fixed token | 'the‑officers‑of‑the‑host' | 'the‑officers‑of‑the‑host' |
| cold_run_midian.py | law_midian | a fixed token | 'the‑tribute' | 'the‑tribute' |
| cold_run_midian.py | law_midian | a fixed token | 'the‑congregations‑half' | 'the‑congregations‑half' |
| cold_run_midian.py | law_midian | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_midian.py | law_midian | a fixed token | 'israel' | 'israel' |
| cold_run_midian.py | law_midian | a fixed token | 'the‑officers‑of‑the‑host' | 'the‑officers‑of‑the‑host' |
| cold_run_midian.py | law_midian | a fixed token | 'the‑tribute' | 'the‑tribute' |
| cold_run_midian.py | law_midian | a fixed token | 'the‑congregations‑half' | 'the‑congregations‑half' |
| cold_run_midian.py | law_midian | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_minchah.py | law_minchah | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_minchah.py | law_minchah | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_minchah.py | law_minchah | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_minchah.py | law_minchah | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_minchah.py | law_minchah | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_minchah.py | law_minchah | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_minchah.py | law_minchah | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_minchah.py | law_minchah | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_moadim.py | law_moadim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_moadim.py | law_moadim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_moadim.py | law_moadim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_moadim.py | law_moadim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_moadim.py | law_moadim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_moadim.py | law_moadim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_moadim.py | law_moadim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_moadim.py | law_moadim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_musafim.py | law_musafim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_musafim.py | law_musafim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_musafim.py | law_musafim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_musafim.py | law_musafim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_musafim.py | law_musafim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_musafim.py | law_musafim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_musafim.py | law_musafim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_musafim.py | law_musafim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_musafim.py | law_musafim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_musafim.py | law_musafim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_musafim.py | law_musafim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_musafim.py | law_musafim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_musafim.py | law_musafim | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_naso.py | law_naso | a fixed token | 'moses' | 'moses' |
| cold_run_naso.py | law_naso | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_naso.py | law_naso | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_naso.py | law_naso | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_naso.py | law_naso | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_naso.py | law_naso | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_offerings.py | law_offerings | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_offerings.py | law_offerings | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_opening_speech.py | law_opening_speech | a fixed token | 'israel' | 'israel' |
| cold_run_opening_speech.py | law_opening_speech | a fixed token | 'israel' | 'israel' |
| cold_run_ordinances.py | law_ordinances | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_ordinances.py | law_ordinances | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_ordinances.py | law_ordinances | a fixed token | 'any‑priest' | 'any‑priest' |
| cold_run_ordinances.py | law_ordinances | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_ordinances.py | law_ordinances | a fixed token | 'the‑dog' | 'the‑dog' |
| cold_run_ordinances.py | law_ordinances | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_ordinances.py | law_ordinances | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_ordinances.py | law_ordinances | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_ordinances.py | law_ordinances | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_ordinances.py | law_ordinances | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_pesach.py | law_pesach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_pesach.py | law_pesach | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_pesach_sheni.py | law_pesach_sheni | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_pesach_sheni.py | law_pesach_sheni | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_pesach_sheni.py | law_pesach_sheni | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_pesach_sheni.py | law_pesach_sheni | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_priesthood.py | law_priesthood | a fixed token | 'the‑wife' | 'the‑wife' |
| cold_run_priesthood.py | law_priesthood | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_priesthood.py | law_priesthood | a fixed token | 'the‑priests' | 'the‑priests' |
| cold_run_priesthood.py | law_priesthood | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_priesthood.py | law_priesthood | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_priesthood.py | law_priesthood | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_priesthood.py | law_priesthood | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_priesthood.py | law_priesthood | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_priesthood.py | law_priesthood | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_priesthood.py | law_priesthood | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_priesthood.py | law_priesthood | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_priesthood.py | law_priesthood | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_priesthood.py | law_priesthood | a fixed token | 'the‑wife' | 'the‑wife' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'sarai' | 'sarai' |
| cold_run_primeval.py | law_primeval | a fixed token | 'abram' | 'abram' |
| cold_run_primeval.py | law_primeval | a fixed token | 'the‑angel‑of‑the‑lord' | 'the‑angel‑of‑the‑lord' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'eve' | 'eve' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_primeval.py | law_primeval | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_refuge.py | law_refuge | a fixed token | 'the‑levites' | 'the‑levites' |
| cold_run_refuge.py | law_refuge | a fixed token | 'the‑levites' | 'the‑levites' |
| cold_run_release_firstborn.py | law_release_firstborn | a fixed token | 'the‑hebrew‑slave' | 'the‑hebrew‑slave' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'the‑blood' | 'the‑blood' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_sanctions.py | law_sanctions | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_second_census.py | law_second_census | a fixed token | 'the‑court' | 'the‑court' |
| cold_run_second_census.py | law_second_census | a fixed token | 'the‑court' | 'the‑court' |
| cold_run_second_census.py | law_second_census | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_second_tablets.py | law_second_tablets | a fixed token | 'the‑stranger' | 'the‑stranger' |
| cold_run_second_tablets.py | narrative | a fixed token | 'the‑stranger' | 'the‑stranger' |
| cold_run_sequence.py | tape | a fixed token | 'the‑stranger' | 'the‑stranger' |
| cold_run_shelach.py | law_shelach | a fixed token | 'israel' | 'israel' |
| cold_run_shelach.py | law_shelach | a fixed token | 'israel' | 'israel' |
| cold_run_shelach.py | law_shelach | a fixed token | 'israel' | 'israel' |
| cold_run_shelach.py | law_shelach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_shelach.py | law_shelach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_shelach.py | law_shelach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_shelach.py | law_shelach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_shelach.py | law_shelach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_shelach.py | law_shelach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_shelach.py | law_shelach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_shelach.py | law_shelach | a fixed token | 'amalek‑and‑the‑canaanite' | 'amalek‑and‑the‑canaanite' |
| cold_run_shelach.py | law_shelach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_shelach.py | law_shelach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_shelach.py | law_shelach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_shelach.py | law_shelach | a fixed token | 'the‑priest' | 'the‑priest' |
| cold_run_shelach.py | law_shelach | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_shemini_day.py | law_eighth_day | a fixed token | 'aaron' | 'aaron' |
| cold_run_shemini_day.py | law_eighth_day | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_shemini_day.py | law_eighth_day | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_shemini_day.py | law_eighth_day | a fixed token | 'the‑people' | 'the‑people' |
| cold_run_shemini_day.py | law_eighth_day | a fixed token | 'the‑people' | 'the‑people' |
| cold_run_temurah.py | law_temurah | a fixed token | 'the‑treasury' | 'the‑treasury' |
| cold_run_temurah.py | law_temurah | a fixed token | 'the‑priests' | 'the‑priests' |
| cold_run_tochacha.py | law_tochacha | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_tochacha.py | law_tochacha | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_tochacha.py | law_tochacha | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_tochacha.py | law_tochacha | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_tochacha.py | law_tochacha | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_tochacha.py | law_tochacha | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_tochacha.py | law_tochacha | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_tochacha.py | law_tochacha | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_tochacha.py | law_tochacha | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_tochacha.py | law_tochacha | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_tochacha.py | law_tochacha | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_tzav.py | law_tzav | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_tzav.py | law_tzav | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_tzav.py | law_tzav | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_tzav.py | law_tzav | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_tzav.py | law_tzav | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_tzav.py | law_tzav | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vayikra5.py | law_vayikra5 | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vayikra5.py | law_vayikra5 | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vayikra5.py | law_vayikra5 | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vayikra5.py | law_vayikra5 | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vayikra5.py | law_vayikra5 | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vayikra5.py | law_vayikra5 | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vayikra5.py | law_vayikra5 | a fixed token | 'the‑sanctuary' | 'the‑sanctuary' |
| cold_run_vayikra5.py | law_vayikra5 | a fixed token | 'the‑sanctuary' | 'the‑sanctuary' |
| cold_run_vayikra5.py | law_vayikra5 | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vayikra5.py | law_vayikra5 | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vows.py | law_vows | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vows.py | law_vows | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vows.py | law_vows | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vows.py | law_vows | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vows.py | law_vows | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vows.py | law_vows | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vows.py | law_vows | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vows.py | law_vows | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vows.py | law_vows | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vows.py | law_vows | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vows.py | law_vows | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vows.py | law_vows | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vows.py | law_vows | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_vows.py | law_vows | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_yoma.py | law_yoma | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_yoma.py | law_yoma | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_yoma.py | law_yoma | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_yoma.py | law_yoma | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_yoma.py | law_yoma | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_yoma.py | law_yoma | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_yoma.py | law_yoma | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_yoma.py | law_yoma | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_yovel.py | law_yovel | a fixed token | 'the‑treasury' | 'the‑treasury' |
| cold_run_yovel.py | law_yovel | a fixed token | 'the‑treasury' | 'the‑treasury' |
| cold_run_yovel.py | law_yovel | a fixed token | 'the‑kin' | 'the‑kin' |
| cold_run_yovel.py | law_yovel | a fixed token | 'the‑treasury' | 'the‑treasury' |
| cold_run_yovel.py | law_yovel | a fixed token | 'the‑treasury' | 'the‑treasury' |
| cold_run_yovel.py | law_yovel | a fixed token | 'the‑treasury' | 'the‑treasury' |
| cold_run_yovel.py | law_yovel | a fixed token | 'all‑his‑brother‑priests' | 'all‑his‑brother‑priests' |
| cold_run_yovel.py | law_yovel | a fixed token | 'his‑father' | 'his‑father' |
| cold_run_yovel.py | law_yovel | a fixed token | 'the‑original‑holder' | 'the‑original‑holder' |
| cold_run_zelophehad.py | law_zelophehad | a fixed token | 'the‑court' | 'the‑court' |
| cold_run_zelophehad.py | law_zelophehad | a fixed token | 'the‑court' | 'the‑court' |
| world_engine.py | (module) | a fixed token | 'HEAVEN' | 'HEAVEN' |
| world_engine.py | (module) | a fixed token | 'the‑court' | 'the‑court' |
| world_engine.py | law_deposit_oath | a fixed token | 'HEAVEN' | 'HEAVEN' |
| cold_run_clocks.py | law_clocks | computed in the function | m | m |
| cold_run_clocks.py | law_clocks | computed in the function | b | b |
| cold_run_clocks.py | law_clocks | computed in the function | wmn | wmn |
| cold_run_erection.py | law_erection | computed in the function | p | p |
| cold_run_erection.py | law_erection | computed in the function | p | p |
| cold_run_erection.py | law_erection | computed in the function | m | m |
| cold_run_exodus_story.py | law_exodus_story | computed in the function | subj | subj |
| cold_run_exodus_story.py | law_exodus_story | computed in the function | subj | subj |
| cold_run_exodus_story.py | law_exodus_story | computed in the function | subj | subj |
| cold_run_exodus_story.py | law_exodus_story | computed in the function | subj | subj |
| cold_run_exodus_story.py | law_exodus_story | computed in the function | subj | subj |
| cold_run_exodus_story.py | law_exodus_story | computed in the function | subj | subj |
| cold_run_exodus_story.py | law_exodus_story | computed in the function | subj | subj |
| cold_run_exodus_story.py | law_exodus_story | computed in the function | subj | subj |
| cold_run_exodus_story.py | law_exodus_story | computed in the function | subj | subj |
| cold_run_exodus_story.py | law_exodus_story | computed in the function | subj | subj |
| cold_run_exodus_story.py | law_exodus_story | computed in the function | subj | subj |
| cold_run_exodus_story.py | law_exodus_story | computed in the function | subj | subj |
| cold_run_family.py | law_family | computed in the function | subj | subj |
| cold_run_family.py | law_family | computed in the function | subj | subj |
| cold_run_family.py | law_family | computed in the function | subj | subj |
| cold_run_holiness.py | law_holiness | computed in the function | o | o |
| cold_run_holiness.py | law_holiness | computed in the function | owner | owner |
| cold_run_holiness.py | law_holiness | computed in the function | owner | owner |
| cold_run_holiness.py | law_holiness | computed in the function | wk | wk |
| cold_run_holiness.py | law_holiness | computed in the function | nb | nb |
| cold_run_holiness.py | law_holiness | computed in the function | o | o |
| cold_run_holiness.py | law_holiness | computed in the function | owner | owner |
| cold_run_holiness.py | law_holiness | computed in the function | owner | owner |
| cold_run_holiness.py | law_holiness | computed in the function | owner | owner |
| cold_run_holiness.py | law_holiness | computed in the function | owner | owner |
| cold_run_holiness.py | law_holiness | computed in the function | v | v |
| cold_run_holiness.py | law_holiness | computed in the function | v | v |
| cold_run_holiness.py | law_holiness | computed in the function | wk | wk |
| cold_run_holiness.py | law_holiness | computed in the function | nb | nb |
| cold_run_holiness.py | law_holiness | computed in the function | nb | nb |
| cold_run_holiness.py | law_holiness | computed in the function | nb | nb |
| cold_run_holiness.py | law_holiness | computed in the function | nb | nb |
| cold_run_holiness.py | law_holiness | computed in the function | o | o |
| cold_run_holiness.py | law_holiness | computed in the function | nb | nb |
| cold_run_holiness_b.py | law_holiness_b | computed in the function | m | m |
| cold_run_holiness_b.py | law_holiness_b | computed in the function | p | p |
| cold_run_holiness_b.py | law_holiness_b | computed in the function | p | p |
| cold_run_holiness_b.py | law_holiness_b | computed in the function | e | e |
| cold_run_holiness_b.py | law_holiness_b | computed in the function | e | e |
| cold_run_holiness_b.py | law_holiness_b | computed in the function | v | v |
| cold_run_holiness_b.py | law_holiness_b | computed in the function | p | p |
| cold_run_holiness_b.py | law_holiness_b | computed in the function | p | p |
| cold_run_incense_shekel.py | law_investiture | computed in the function | b | b |
| cold_run_incense_shekel.py | law_investiture | computed in the function | t | t |
| cold_run_incense_shekel.py | law_investiture | computed in the function | b | b |
| cold_run_incense_shekel.py | law_investiture | computed in the function | p | p |
| cold_run_incense_shekel.py | law_investiture | computed in the function | t | t |
| cold_run_incense_shekel.py | law_investiture | computed in the function | m | m |
| cold_run_incense_shekel.py | law_investiture | computed in the function | m | m |
| cold_run_joseph.py | law_joseph | computed in the function | subj | subj |
| cold_run_joseph.py | law_joseph | computed in the function | subj | subj |
| cold_run_joseph.py | law_joseph | computed in the function | subj | subj |
| cold_run_joseph.py | law_joseph | computed in the function | subj | subj |
| cold_run_joseph.py | law_joseph | computed in the function | subj | subj |
| cold_run_joseph.py | law_joseph | computed in the function | subj | subj |
| cold_run_joseph.py | law_joseph | computed in the function | subj | subj |
| cold_run_joseph.py | law_joseph | computed in the function | subj | subj |
| cold_run_joseph.py | law_joseph | computed in the function | subj | subj |
| cold_run_joseph.py | law_joseph | computed in the function | subj | subj |
| cold_run_joseph.py | law_joseph | computed in the function | subj | subj |
| cold_run_joseph.py | law_joseph | computed in the function | subj | subj |
| cold_run_joseph.py | law_joseph | computed in the function | subj | subj |
| cold_run_joseph.py | law_joseph | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_mamre.py | law_mamre | computed in the function | subj | subj |
| cold_run_metzora.py | law_metzora | computed in the function | l | l |
| cold_run_metzora.py | law_metzora | computed in the function | l | l |
| cold_run_metzora.py | law_metzora | computed in the function | l | l |
| cold_run_metzora.py | law_metzora | computed in the function | l | l |
| cold_run_mishpatim_3.py | law_mishpatim_3 | computed in the function | m | m |
| cold_run_mishpatim_3.py | law_mishpatim_3 | computed in the function | m | m |
| cold_run_mishpatim_3.py | law_mishpatim_3 | computed in the function | d | d |
| cold_run_mishpatim_3.py | law_mishpatim_3 | computed in the function | hh | hh |
| cold_run_mishpatim_3.py | law_mishpatim_3 | computed in the function | husband | husband |
| cold_run_mishpatim_3.py | law_mishpatim_3 | computed in the function | d | d |
| cold_run_mishpatim_3.py | law_mishpatim_3 | computed in the function | m | m |
| cold_run_mishpatim_3.py | law_mishpatim_3 | computed in the function | m | m |
| cold_run_mishpatim_3.py | law_mishpatim_3 | computed in the function | m | m |
| cold_run_mishpatim_3.py | law_mishpatim_3 | computed in the function | hh | hh |
| cold_run_mishpatim_3.py | law_mishpatim_3 | computed in the function | hh | hh |
| cold_run_mishpatim_3.py | law_mishpatim_3 | computed in the function | hh | hh |
| cold_run_mishpatim_3.py | law_mishpatim_3 | computed in the function | hh | hh |
| cold_run_mishpatim_3.py | law_mishpatim_3 | computed in the function | hh | hh |
| cold_run_mishpatim_3.py | law_mishpatim_3 | computed in the function | hh | hh |
| cold_run_priesthood.py | law_priesthood | computed in the function | o | o |
| cold_run_priesthood.py | law_priesthood | computed in the function | p | p |
| cold_run_priesthood.py | law_priesthood | computed in the function | p | p |
| cold_run_priesthood.py | law_priesthood | computed in the function | p | p |
| cold_run_priesthood.py | law_priesthood | computed in the function | dead | dead |
| cold_run_priesthood.py | law_priesthood | computed in the function | dead | dead |
| cold_run_priesthood.py | law_priesthood | computed in the function | p | p |
| cold_run_priesthood.py | law_priesthood | computed in the function | o | o |
| cold_run_priesthood.py | law_priesthood | computed in the function | o | o |
| cold_run_priesthood.py | law_priesthood | computed in the function | o | o |
| cold_run_priesthood.py | law_priesthood | computed in the function | dead | dead |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_primeval.py | law_primeval | computed in the function | subj | subj |
| cold_run_refuge.py | law_refuge | computed in the function | s_ | s_ |
| cold_run_sanctions.py | law_sanctions | computed in the function | d | d |
| cold_run_sanctions.py | law_sanctions | computed in the function | o | o |
| cold_run_sanctions.py | law_sanctions | computed in the function | o | o |
| cold_run_sanctions.py | law_sanctions | computed in the function | h | h |
| cold_run_sanctions.py | law_sanctions | computed in the function | e | e |
| cold_run_sanctions.py | law_sanctions | computed in the function | wm | wm |
| cold_run_sanctions.py | law_sanctions | computed in the function | wm | wm |
| cold_run_sanctions.py | law_sanctions | computed in the function | wm | wm |
| cold_run_sanctions.py | law_sanctions | computed in the function | m | m |
| cold_run_sanctions.py | law_sanctions | computed in the function | ppl | ppl |
| cold_run_temurah.py | law_temurah | computed in the function | o | o |
| cold_run_temurah.py | law_temurah | computed in the function | o | o |
| cold_run_temurah.py | law_temurah | computed in the function | o | o |
| cold_run_temurah.py | law_temurah | computed in the function | o | o |
| cold_run_temurah.py | law_temurah | computed in the function | o | o |
| cold_run_temurah.py | law_temurah | computed in the function | r | r |
| cold_run_temurah.py | law_temurah | computed in the function | r | r |
| cold_run_temurah.py | law_temurah | computed in the function | d | d |
| cold_run_temurah.py | law_temurah | computed in the function | d | d |
| cold_run_temurah.py | law_temurah | computed in the function | o | o |
| cold_run_temurah.py | law_temurah | computed in the function | o | o |
| cold_run_tochacha.py | law_tochacha | computed in the function | ppl | ppl |
| cold_run_tochacha.py | law_tochacha | computed in the function | ppl | ppl |
| cold_run_tochacha.py | law_tochacha | computed in the function | ppl | ppl |
| cold_run_yoma.py | law_yoma | computed in the function | p | p |
| cold_run_yoma.py | law_yoma | computed in the function | p | p |
| cold_run_yovel.py | law_yovel | computed in the function | o | o |
| cold_run_yovel.py | law_yovel | computed in the function | s_ | s_ |
| cold_run_yovel.py | law_yovel | computed in the function | s_ | s_ |
| cold_run_yovel.py | law_yovel | computed in the function | s_ | s_ |
| cold_run_yovel.py | law_yovel | computed in the function | s_ | s_ |
| cold_run_yovel.py | law_yovel | computed in the function | b | b |
| cold_run_yovel.py | law_yovel | computed in the function | s_ | s_ |
| cold_run_yovel.py | law_yovel | computed in the function | s_ | s_ |
| cold_run_yovel.py | law_yovel | computed in the function | s_ | s_ |
| cold_run_yovel.py | law_yovel | computed in the function | b | b |
| cold_run_yovel.py | law_yovel | computed in the function | m | m |
| cold_run_yovel.py | law_yovel | computed in the function | m | m |
| cold_run_yovel.py | law_yovel | computed in the function | m | m |
| cold_run_yovel.py | law_yovel | computed in the function | m | m |
| cold_run_yovel.py | law_yovel | computed in the function | o | o |
| cold_run_yovel.py | law_yovel | computed in the function | sl | sl |
| cold_run_yovel.py | law_yovel | computed in the function | m | m |
| cold_run_yovel.py | law_yovel | computed in the function | wt | wt |
| cold_run_yovel.py | law_yovel | computed in the function | wt | wt |
| cold_run_yovel.py | law_yovel | computed in the function | wt | wt |
| cold_run_zelophehad.py | law_zelophehad | computed in the function | widow | widow |
| world_engine.py | law_tent | computed in the function | person | person |
| world_engine.py | law_tent | computed in the function | persons[0] if len(persons) == 1 else persons | persons[0] if len(persons) == 1 else persons |
| world_engine.py | law_tent | computed in the function | persons[0] if len(persons) == 1 else persons | persons[0] if len(persons) == 1 else persons |
| world_engine.py | law_tent | computed in the function | sh['counterparty'] | sh['counterparty'] |
| world_engine.py | law_tent | computed in the function | sh['counterparty'] | sh['counterparty'] |
| world_engine.py | law_tent | computed in the function | sh['counterparty'] | sh['counterparty'] |
| cold_run_family.py | law_family | typed: dependent field | widow | event['widow'] |
| cold_run_lev24.py | law_lev24 | typed: dependent field | victim | event['victim'] |
| cold_run_mishpatim.py | law_mishpatim | typed: dependent field | victim | event['victim'] |
| cold_run_mishpatim.py | law_mishpatim | typed: dependent field | victim | event['victim'] |
| cold_run_mishpatim.py | law_mishpatim | typed: dependent field | victim | event['victim'] |
| cold_run_mishpatim.py | law_mishpatim | typed: dependent field | victim | event['victim'] |
| cold_run_mishpatim.py | law_mishpatim | typed: dependent field | victim | event['victim'] |
| cold_run_mishpatim.py | law_mishpatim | typed: dependent field | victim | event['victim'] |
| cold_run_mishpatim_2.py | law_mishpatim_2 | typed: dependent field | girl | event.get('girl', 'the‑virgin') |
| world_engine.py | law_goring_ox | typed: dependent field | victim | event['victim'] |
| world_engine.py | law_goring_ox | typed: dependent field | victim | event['victim'] |
| world_engine.py | law_goring_ox | typed: dependent field | victim | event['victim'] |
| world_engine.py | law_goring_ox | typed: dependent field | victim | event['victim'] |
| cold_run_calendar.py | law_calendar | typed: other field | slaughterer | event['slaughterer'] |
| cold_run_chatat.py | law_chatat | typed: other field | sinner | event['sinner'] |
| cold_run_chatat.py | law_chatat | typed: other field | sinner | event['sinner'] |
| cold_run_clocks.py | law_clocks | typed: other field | source | event['source'] |
| cold_run_erection.py | law_erection | typed: other field | claimant | event.get('claimant') |
| cold_run_erection.py | law_erection | typed: other field | ascender | event.get('ascender', subj) |
| cold_run_erection.py | law_erection | typed: other field | destroyer | event.get('destroyer', subj) |
| cold_run_erection.py | law_erection | typed: other field | destroyer | event.get('destroyer', subj) |
| cold_run_erection.py | law_erection | typed: other field | tribe | event.get('tribe', subj) |
| cold_run_erection.py | law_erection | typed: other field | pitcher | event.get('pitcher', subj) |
| cold_run_erection.py | law_erection | typed: other field | ascender | event.get('ascender', subj) |
| cold_run_exodus_story.py | law_exodus_story | typed: other field | by | event['by'] |
| cold_run_exodus_story.py | law_exodus_story | typed: other field | for | event['for'] |
| cold_run_exodus_story.py | law_exodus_story | typed: other field | by | event['by'] |
| cold_run_exodus_story.py | law_exodus_story | typed: other field | from | event['from'] |
| cold_run_family.py | law_family | typed: other field | principal | event['principal'] |
| cold_run_family.py | law_family | typed: other field | agent | event['agent'] |
| cold_run_family.py | law_family | typed: other field | by | event['by'] |
| cold_run_family.py | law_family | typed: other field | by | event['by'] |
| cold_run_family.py | law_family | typed: other field | by | event['by'] |
| cold_run_incense_shekel.py | law_investiture | typed: other field | predecessor | event.get('predecessor') |
| cold_run_incense_shekel.py | law_investiture | typed: other field | predecessor | event.get('predecessor') |
| cold_run_joseph.py | law_joseph | typed: other field | by | event.get('by') |
| cold_run_joseph.py | law_joseph | typed: other field | by | event.get('by') |
| cold_run_joseph.py | law_joseph | typed: other field | by | event.get('by') |
| cold_run_joseph.py | law_joseph | typed: other field | to | event.get('to') |
| cold_run_joseph.py | law_joseph | typed: other field | by | event.get('by') |
| cold_run_joseph.py | law_joseph | typed: other field | by | event.get('by') |
| cold_run_joseph.py | law_joseph | typed: other field | by | event.get('by') |
| cold_run_joseph.py | law_joseph | typed: other field | by | event.get('by') |
| cold_run_joseph.py | law_joseph | typed: other field | by | event.get('by') |
| cold_run_joseph.py | law_joseph | typed: other field | by | event.get('by') |
| cold_run_joseph.py | law_joseph | typed: other field | by | event.get('by') |
| cold_run_joseph.py | law_joseph | typed: other field | by | event.get('by') |
| cold_run_joseph.py | law_joseph | typed: other field | by | event.get('by') |
| cold_run_mamre.py | law_mamre | typed: other field | by | event.get('by') |
| cold_run_mamre.py | law_mamre | typed: other field | from | event.get('from') |
| cold_run_mamre.py | law_mamre | typed: other field | with | event.get('with') |
| cold_run_mamre.py | law_mamre | typed: other field | by | event.get('by') |
| cold_run_mamre.py | law_mamre | typed: other field | by | event.get('by') |
| cold_run_mamre.py | law_mamre | typed: other field | by | event.get('by') |
| cold_run_mamre.py | law_mamre | typed: other field | by | event.get('by') |
| cold_run_minchah.py | law_minchah | typed: other field | bringer | event['bringer'] |
| cold_run_minchah.py | law_minchah | typed: other field | offerer | event['offerer'] |
| cold_run_moadim.py | law_moadim | typed: other field | bringer | event['bringer'] |
| cold_run_offerings.py | law_offerings | typed: other field | offerer | event['offerer'] |
| cold_run_offerings.py | law_offerings | typed: other field | offerer | event['offerer'] |
| cold_run_ordinances.py | law_ordinances | typed: other field | borrower | event['borrower'] |
| cold_run_ordinances.py | law_ordinances | typed: other field | debtor | event['debtor'] |
| cold_run_ordinances.py | law_ordinances | typed: other field | party | event['party'] |
| cold_run_ordinances.py | law_ordinances | typed: other field | court | event['court'] |
| cold_run_ordinances.py | law_ordinances | typed: other field | giver | event['giver'] |
| cold_run_ordinances.py | law_ordinances | typed: other field | people | event['people'] |
| cold_run_pesach.py | law_pesach | typed: other field | household | event['household'] |
| cold_run_pesach.py | law_pesach | typed: other field | household | event['household'] |
| cold_run_primeval.py | law_primeval | typed: other field | by | event['by'] |
| cold_run_primeval.py | law_primeval | typed: other field | by | event['by'] |
| cold_run_primeval.py | law_primeval | typed: other field | by | event['by'] |
| cold_run_primeval.py | law_primeval | typed: other field | by | event['by'] |
| cold_run_primeval.py | law_primeval | typed: other field | to | event['to'] |
| cold_run_primeval.py | law_primeval | typed: other field | to | event['to'] |
| cold_run_primeval.py | law_primeval | typed: other field | from | event['from'] |
| cold_run_tzav.py | law_tzav | typed: other field | offerer | event['offerer'] |
| cold_run_tzav.py | law_tzav | typed: other field | offerer | event['offerer'] |
| cold_run_tzav.py | law_tzav | typed: other field | offerer | event['offerer'] |
| cold_run_yovel.py | law_yovel | typed: other field | proclaimer | event.get('proclaimer') |
| cold_run_yovel.py | law_yovel | typed: other field | proclaimer | event.get('proclaimer') |
| cold_run_yovel.py | law_yovel | typed: other field | brother | event['brother'] |
| cold_run_yovel.py | law_yovel | typed: other field | borrower | event['borrower'] |
| cold_run_calendar.py | law_calendar | typed: relation field | owner | event['owner'] |
| cold_run_exodus_story.py | law_exodus_story | typed: relation field | husband | event['husband'] |
| cold_run_family.py | law_family | typed: relation field | levir | event['levir'] |
| cold_run_family.py | law_family | typed: relation field | husband | event['husband'] |
| cold_run_holiness_b.py | law_holiness_b | typed: relation field | father | event['father'] |
| cold_run_incense_shekel.py | law_investiture | typed: relation field | owner | event.get('owner') |
| cold_run_joseph.py | law_joseph | typed: relation field | husband | event.get('husband') |
| cold_run_joseph.py | law_joseph | typed: relation field | husband | event.get('husband') |
| cold_run_joseph.py | law_joseph | typed: relation field | husband | event.get('husband') |
| cold_run_joseph.py | law_joseph | typed: relation field | husband | event.get('husband') |
| cold_run_lev24.py | law_lev24 | typed: relation field | owner | event['owner'] |
| cold_run_mamre.py | law_mamre | typed: relation field | husband | event.get('husband') |
| cold_run_mamre.py | law_mamre | typed: relation field | husband | event.get('husband') |
| cold_run_mamre.py | law_mamre | typed: relation field | husband | event.get('husband') |
| cold_run_mamre.py | law_mamre | typed: relation field | husband | event.get('husband') |
| cold_run_mamre.py | law_mamre | typed: relation field | husband | event.get('husband') |
| cold_run_mamre.py | law_mamre | typed: relation field | husband | event.get('husband') |
| cold_run_mamre.py | law_mamre | typed: relation field | husband | event.get('husband') |
| cold_run_mamre.py | law_mamre | typed: relation field | husband | event.get('husband') |
| cold_run_mishpatim.py | law_mishpatim | typed: relation field | owner | event['owner'] |
| cold_run_mishpatim.py | law_mishpatim | typed: relation field | owner | event['owner'] |
| cold_run_mishpatim.py | law_mishpatim | typed: relation field | owner | event['owner'] |
| cold_run_mishpatim.py | law_mishpatim | typed: relation field | master | event['master'] |
| cold_run_mishpatim.py | law_mishpatim | typed: relation field | owner | event['owner'] |
| cold_run_mishpatim_2.py | law_mishpatim_2 | typed: relation field | father | event['father'] |
| cold_run_mishpatim_2.py | law_mishpatim_2 | typed: relation field | father | event['father'] |
| cold_run_mishpatim_2.py | law_mishpatim_2 | typed: relation field | father | event['father'] |
| cold_run_mishpatim_2.py | law_mishpatim_2 | typed: relation field | husband | event['husband'] |
| cold_run_mishpatim_2.py | law_mishpatim_2 | typed: relation field | father | event['father'] |
| cold_run_mishpatim_2.py | law_mishpatim_2 | typed: relation field | master | event['master'] |
| cold_run_mishpatim_3.py | law_mishpatim_3 | typed: relation field | father | event.get('father') |
| cold_run_ordinances.py | law_ordinances | typed: relation field | father | event['father'] |
| cold_run_ordinances.py | law_ordinances | typed: relation field | owner | event['owner'] |
| cold_run_ordinances.py | law_ordinances | typed: relation field | owner | event['owner'] |
| cold_run_priesthood.py | law_priesthood | typed: relation field | father | event.get('father') |
| cold_run_primeval.py | law_primeval | typed: relation field | husband | event['husband'] |
| world_engine.py | law_deposit_oath | typed: relation field | owner | event['owner'] |
| world_engine.py | law_deposit_oath | typed: relation field | owner | event['owner'] |
| world_engine.py | law_guardians | typed: relation field | owner | event['owner'] |
| world_engine.py | law_slave_term | typed: relation field | master | event['master'] |

## C. The scenes — a relation token placed in a dependent slot (2)

The runners' own test scenes submit events with literal tokens. Each row below is a DEPENDENT-named slot (victim, slave, wife, daughter, heir-of …) filled with a token whose head noun is a RELATION (a master, a husband, an owner, the heirs): the typist resolved the standing by hand, and the law's verdict landed on the right ledger without the law knowing why. The actor slots (subject, person) are not tested here: a father redeeming his own firstborn stands for himself.

| file | event kind | slot | token typed | case source |
|---|---|---|---|---|
| cold_run_mishpatim.py | ox_gores | victim | the‑slaves‑master | Mishnah Bava Kamma 4:5 — the slave gored: thirty sela, the ox stoned |
| cold_run_naso.py | theft_confessed_case | victim | the‑heirs | Num 5:7; Mishnah Bava Kamma 9:9 — robbed his father |

### C1. Every dependent or relation slot the scenes set, for reference (569)

| file | event kind | field | field sort | token | head noun | head sort |
|---|---|---|---|---|---|---|
| cold_run_bamidbar.py | firstborn_redemption_case | owner | relation | levite | levite | other |
| cold_run_bamidbar.py | firstborn_redemption_case | animal | dependent | donkey | donkey | dependent |
| cold_run_bamidbar.py | firstborn_redemption_case | owner | relation | priest | priest | other |
| cold_run_bamidbar.py | firstborn_redemption_case | animal | dependent | kosher | kosher | other |
| cold_run_blessing_of_moses.py | moses_blessed_israel_before_his_death | and_this_is_the_blessing_which_moses_the_man_of_god_blessed_the_children_of_israel_before_his_death | dependent | the frame's act; the hard words first, the blessing after (33:1) | frame's | other |
| cold_run_blessing_of_moses.py | moses_blessed_israel_before_his_death | the_lord_came_from_sinai_and_rose_from_seir_unto_them_he_shone_from_mount_paran | relation | Sinai's descent a run citation; the Torah offered and refused (33:2) | sinai's | other |
| cold_run_blessing_of_moses.py | blessing_reuben_and_judah_declared | hear_lord_the_voice_of_judah_and_bring_him_to_his_people | relation | Judah's prayer in war; Simeon under Judah (33:7) | judah's | other |
| cold_run_blessing_of_moses.py | blessing_levi_declared | who_said_of_his_father_and_his_mother_i_have_not_seen_him_nor_acknowledged_his_brethren_nor_knew_his_sons_for_they_kept_your_word_and_observed_your_covenant | relation | the calf's sword; the ketiv and the qere (33:9) | calf's | other |
| cold_run_blessing_of_moses.py | blessing_levi_declared | bless_lord_his_substance_and_accept_the_work_of_his_hands_smite_the_loins_of_those_who_rise_against_him_that_they_rise_not_again | relation | the priests rich; Korah the riser; the first of Adar (33:11) | priests | other |
| cold_run_blessing_of_moses.py | blessing_benjamin_declared | the_beloved_of_the_lord_shall_dwell_in_safety_by_him | relation | the Shekhinah in Benjamin's land; the sanctuary's tribe OPEN (33:12) | shekhinah | other |
| cold_run_blessing_of_moses.py | blessing_joseph_declared | blessed_of_the_lord_be_his_land_for_the_precious_things_of_heaven_for_the_dew_and_for_the_deep_that_couches_beneath | relation | Jacob's own words (33:13) | jacob's | other |
| cold_run_blessing_of_moses.py | blessing_joseph_declared | his_firstling_bullock_majesty_is_his_and_his_horns_the_horns_of_the_wild_ox_the_ten_thousands_of_ephraim_and_the_thousands_of_manasseh | dependent | the wild ox; Ephraim before Manasseh (33:17) | wild | other |
| cold_run_blessing_of_moses.py | blessing_gad_declared | he_came_with_the_heads_of_the_people_he_executed_the_righteousness_of_the_lord_and_his_ordinances_with_israel | relation | the poor law 15:7 (33:21) | poor | other |
| cold_run_blessing_of_moses.py | blessing_dan_naphtali_asher_declared | naphtali_sated_with_favor_and_full_of_the_blessing_of_the_lord_possess_the_sea_and_the_south | relation | the false seven marked; Gennesar (33:23) | false | other |
| cold_run_blessing_of_moses.py | blessing_dan_naphtali_asher_declared | blessed_be_asher_above_sons_let_him_be_the_favored_of_his_brethren_and_let_him_dip_his_foot_in_oil | dependent | the oil of his portion (33:24) | oil | other |
| cold_run_blessing_of_moses.py | blessing_israel_dwells_alone_declared | happy_are_you_o_israel_who_is_like_you_a_people_saved_by_the_lord_the_shield_of_your_help_and_the_sword_of_your_excellency | relation | the four happinesses; the shield (33:29) | four | other |
| cold_run_calendar.py | land_sown | owner | relation | the‑farmer | farmer | other |
| cold_run_chatat.py | sin_offering_designated | owner | relation | the‑heir | heir | relation |
| cold_run_chatat.py | sin_offering_designated | owner | relation | the‑poorer | poorer | other |
| cold_run_chatat.py | sin_offering_designated | owner | relation | the‑blemished‑bird‑owner | blemished | other |
| cold_run_chatat.py | sin_offering_designated | owner | relation | the‑designator | designator | other |
| cold_run_clocks.py | woman_gave_birth | mother | relation | the‑mother‑of‑a‑son | mother | relation |
| cold_run_clocks.py | woman_gave_birth | mother | relation | the‑mother‑of‑a‑daughter | mother | relation |
| cold_run_clocks.py | woman_gave_birth | mother | relation | the‑mother‑unknown | mother | relation |
| cold_run_clocks.py | woman_gave_birth | mother | relation | the‑caesarean | caesarean | other |
| cold_run_clocks.py | woman_gave_birth | mother | relation | the‑sac‑bearer | sac | other |
| cold_run_clocks.py | purification_offering_brought | mother | relation | the‑early‑bringer | early | other |
| cold_run_clocks.py | purification_offering_brought | mother | relation | the‑mother‑of‑a‑son | mother | relation |
| cold_run_clocks.py | purification_offering_brought | mother | relation | the‑heirs | heirs | relation |
| cold_run_courts_prophet.py | king_law_declared | the_wives | dependent | he shall not multiply wives (17:17) — eighteen | he | other |
| cold_run_courts_prophet.py | levite_at_the_place_declared | the_fathers | relation | besides his sales according to the fathers (18:8) — the Sabbaths bartered | besides | other |
| cold_run_courts_prophet.py | diviners_barred | the_dead | dependent | one who inquires of the dead (18:11) — the raiser, the skull | one | other |
| cold_run_covenant_return_charge.py | moab_recital_declared | you_have_seen_all_the_lord_did_in_egypt | relation | the plagues and the going out retold (29:1-2) | plagues | other |
| cold_run_covenant_return_charge.py | covenant_oath_entered_declared | standing_this_day_all_of_you_before_the_lord | relation | the ranks (29:9) | ranks | other |
| cold_run_covenant_return_charge.py | hidden_idolater_curse_declared | the_lord_will_not_pardon_his_anger_smokes | relation | conditional (29:19) | conditional | other |
| cold_run_covenant_return_charge.py | land_desolation_answer_declared | the_nations_ask_why_the_lord_did_thus | relation | 1 Kings 9:8 the kin (29:23) | 1 | other |
| cold_run_covenant_return_charge.py | hidden_and_revealed_declared | the_hidden_things_are_the_lord_our_gods | relation | the boundary; the dotted letters (29:28) | boundary; | other |
| cold_run_covenant_return_charge.py | return_and_gathering_declared | return_to_the_lord_and_hearken_with_all_your_heart | relation | 4:30 six in order (30:2) | 4:30 | other |
| cold_run_covenant_return_charge.py | return_and_gathering_declared | the_lord_returns_your_captivity_and_has_compassion | relation | the merciful God (30:3) | merciful | other |
| cold_run_covenant_return_charge.py | return_and_gathering_declared | brought_into_the_fathers_land_and_multiplied_above_them | relation | no kin by shared tokens (30:5) | no | other |
| cold_run_covenant_return_charge.py | heart_circumcised_declared | the_lord_circumcises_your_heart_to_love_him | relation | 10:16's command made the act (30:6) | 10:16's | other |
| cold_run_covenant_return_charge.py | heart_circumcised_declared | rejoicing_over_you_as_he_rejoiced_over_your_fathers | relation | the false six a second time; a comparative (30:9) | false | other |
| cold_run_covenant_return_charge.py | crossing_charge_declared | the_lord_your_god_crosses_before_you_and_joshua | relation | the pointer a run citation (31:3) | pointer | other |
| cold_run_covenant_return_charge.py | joshua_charged_before_israel | the_lord_goes_before_you_he_will_not_fail_you | relation | fear not reused on Joshua (31:8) | fear | other |
| cold_run_covenant_return_charge.py | law_written_given | gave_it_to_the_priests_the_sons_of_levi_who_carry_the_ark | dependent | the ark's bearers (31:9) | ark's | other |
| cold_run_covenant_return_charge.py | hakhel_reading_declared | assemble_the_people_men_women_children_and_the_stranger | dependent | the four classes (31:12) | four | other |
| cold_run_covenant_return_charge.py | hakhel_reading_declared | their_children_who_have_not_known_all_the_days_on_the_land | dependent | the hakhel perpetual (31:13) | hakhel | other |
| cold_run_covenant_return_charge.py | tent_summons_cloud_appeared | the_lord_appeared_in_the_pillar_of_cloud_at_the_tent_door | relation | the cloud's last standing; glory reused on the tent (31:15) | cloud's | other |
| cold_run_covenant_return_charge.py | apostasy_and_hidden_face_foretold | you_shall_sleep_with_your_fathers | relation | the death's second announcement (31:16) | death's | other |
| cold_run_covenant_return_charge.py | song_written_taught | and_taught_it_to_the_children_of_israel | dependent | the command done (31:22) | command | other |
| cold_run_covenant_return_charge.py | joshua_commissioned_at_tent | you_shall_bring_the_children_of_israel_into_the_land_i_swore | dependent | the commission's content (31:23) | commission's | other |
| cold_run_decalogue.py | person_stolen | victim | dependent | the‑victim | victim | dependent |
| cold_run_decalogue.py | person_stolen | victim | dependent | the‑victim | victim | dependent |
| cold_run_erection.py | tent_pitched_outside | servant | dependent | joshua | joshua | other |
| cold_run_exodus_story.py | married | husband | relation | amram | amram | other |
| cold_run_exodus_story.py | married | husband | relation | moses | moses | other |
| cold_run_family.py | died | dead | dependent | sarah | sarah | other |
| cold_run_family.py | married | husband | relation | isaac | isaac | other |
| cold_run_family.py | levirate_commanded | widow | dependent | tamar | tamar | other |
| cold_run_family.py | widow_sent | levir | relation | shelah | shelah | other |
| cold_run_family.py | shelah_grown | levir | relation | shelah | shelah | other |
| cold_run_family.py | born_twins | firstborn | dependent | perez | perez | other |
| cold_run_festivals_judges.py | weeks_and_booths_declared | the_slave_remembered | dependent | remember that you were a slave in Egypt (16:12) — 5:15 verbatim in kind | remember | other |
| cold_run_firstfruits_ebal_curses.py | tithe_confession_declared | given_to_the_levite_the_stranger_the_orphan_and_the_widow | dependent | each his share till satisfied — the measures at the floor (26:12) | each | other |
| cold_run_firstfruits_ebal_curses.py | tithe_confession_declared | not_in_mourning_not_in_uncleanness_not_for_the_dead | dependent | the three blocks (26:14) | three | other |
| cold_run_firstfruits_ebal_curses.py | covenant_formula_declared | this_day_the_lord_commands_you_to_do_these_statutes | relation | this day the counter's; with all the heart and all the soul (26:16) | this | other |
| cold_run_firstfruits_ebal_curses.py | covenant_formula_declared | the_lord_you_have_declared_this_day_to_be_your_god | relation | Onkelos 'you have chosen' (26:17) | onkelos | other |
| cold_run_firstfruits_ebal_curses.py | covenant_formula_declared | the_lord_has_declared_you_this_day_his_treasured_people | relation | Exodus 19:5-6's offer — a run citation (26:18) | exodus | other |
| cold_run_firstfruits_ebal_curses.py | people_this_day_declared | this_day_you_have_become_a_people_to_the_lord | relation | 26:17-19's declaration made a status (27:9) | 26:17 | other |
| cold_run_firstfruits_ebal_curses.py | blessings_condition_declared | blessed_the_fruit_of_womb_ground_and_beast | dependent | 7:13's list (28:4) | 7:13's | other |
| cold_run_firstfruits_ebal_curses.py | heavens_treasure_lending_declared | plenteous_in_goods_womb_beast_and_ground | dependent | 7:13's list (28:11) | 7:13's | other |
| cold_run_firstfruits_ebal_curses.py | curses_condition_declared | cursed_the_fruit_of_womb_ground_and_beast | dependent | 28:4's twin (28:18) | 28:4's | other |
| cold_run_firstfruits_ebal_curses.py | wife_house_vineyard_king_taken_declared | a_wife_a_house_a_vineyard_another_takes | dependent | 20:5-7 inverted (28:30) | 20:5 | other |
| cold_run_firstfruits_ebal_curses.py | wife_house_vineyard_king_taken_declared | your_ox_your_ass_your_flock_taken | dependent | the returning laws inverted (28:31) | returning | other |
| cold_run_firstfruits_ebal_curses.py | wife_house_vineyard_king_taken_declared | sons_and_daughters_to_another_people | dependent | (28:32) | (28:32) | other |
| cold_run_firstfruits_ebal_curses.py | harvests_failed_stranger_head_declared | sons_and_daughters_into_captivity | dependent | (28:41) | (28:41) | other |
| cold_run_firstfruits_ebal_curses.py | eagle_nation_siege_declared | it_eats_the_fruit_of_your_beast_and_your_ground | dependent | 7:13's list undone (28:51) | 7:13's | other |
| cold_run_firstfruits_ebal_curses.py | sons_flesh_siege_declared | the_tender_man_and_the_delicate_woman_grudge_their_children | dependent | in secret (28:54-57) | in | other |
| cold_run_food_tithe.py | sons_and_mourning_declared | the_sons | dependent | sons you are to the LORD your God (14:1) — R. Yehuda conditional, R. Meir either way | you | other |
| cold_run_holiness.py | harvest_reaped | owner | relation | the‑grain‑owner | grain | other |
| cold_run_holiness.py | harvest_reaped | owner | relation | the‑vegetable‑owner | vegetable | other |
| cold_run_holiness.py | harvest_reaped | owner | relation | the‑robbed‑field | robbed | other |
| cold_run_holiness.py | harvest_reaped | owner | relation | the‑consecrated‑reaper | consecrated | other |
| cold_run_holiness.py | harvest_reaped | owner | relation | the‑divided‑brothers | divided | other |
| cold_run_holiness.py | harvest_reaped | owner | relation | the‑vineyard‑owner | vineyard | other |
| cold_run_holiness.py | sworn_denial_admitted | owner | relation | the‑depositor | depositor | other |
| cold_run_holiness.py | sworn_denial_admitted | owner | relation | the‑depositor | depositor | other |
| cold_run_holiness.py | sworn_denial_admitted | owner | relation | the‑claimant | claimant | other |
| cold_run_holiness.py | sworn_denial_admitted | owner | relation | the‑claimant | claimant | other |
| cold_run_holiness.py | sworn_denial_admitted | owner | relation | the‑claimant | claimant | other |
| cold_run_holiness.py | sworn_denial_admitted | owner | relation | the‑depositor | depositor | other |
| cold_run_holiness.py | sworn_denial_admitted | owner | relation | the‑owner | owner | relation |
| cold_run_holiness.py | neighbor_robbed | victim | dependent | the‑victim | victim | dependent |
| cold_run_holiness.py | neighbor_robbed | victim | dependent | the‑victim | victim | dependent |
| cold_run_holiness.py | neighbor_robbed | victim | dependent | the‑victim | victim | dependent |
| cold_run_holiness.py | neighbor_robbed | victim | dependent | the‑victim | victim | dependent |
| cold_run_holiness.py | neighbor_robbed | victim | dependent | the‑victim | victim | dependent |
| cold_run_holiness.py | neighbor_robbed | victim | dependent | the‑convert | convert | other |
| cold_run_holiness.py | wage_withheld | employer | relation | the‑employer | employer | relation |
| cold_run_holiness.py | wage_withheld | worker | dependent | the‑day‑worker | day | other |
| cold_run_holiness.py | wage_withheld | worker_kind | dependent | day | day | other |
| cold_run_holiness.py | wage_withheld | employer | relation | the‑night‑employer | night | other |
| cold_run_holiness.py | wage_withheld | worker | dependent | the‑night‑worker | night | other |
| cold_run_holiness.py | wage_withheld | worker_kind | dependent | night | night | other |
| cold_run_holiness.py | wage_withheld | employer | relation | the‑assigner | assigner | other |
| cold_run_holiness.py | wage_withheld | worker | dependent | the‑assigned‑worker | assigned | other |
| cold_run_holiness.py | wage_withheld | employer | relation | the‑unclaimed | unclaimed | other |
| cold_run_holiness.py | wage_withheld | worker | dependent | the‑absent‑worker | absent | other |
| cold_run_holiness.py | wage_withheld | employer | relation | the‑in‑kind‑payer | in | other |
| cold_run_holiness.py | wage_withheld | worker | dependent | the‑paid‑in‑kind | paid | other |
| cold_run_holiness.py | wage_withheld | worker_kind | dependent | day | day | other |
| cold_run_holiness_b.py | daughter_profaned | father | relation | the‑father | father | relation |
| cold_run_holiness_b.py | daughter_profaned | daughter | dependent | the‑daughter | daughter | dependent |
| cold_run_holiness_b.py | stranger_wronged | victim | dependent | the‑convert | convert | other |
| cold_run_holiness_b.py | stranger_wronged | victim_class | dependent | convert | convert | other |
| cold_run_holiness_b.py | stranger_wronged | victim | dependent | the‑convert | convert | other |
| cold_run_holiness_b.py | stranger_wronged | victim_class | dependent | convert | convert | other |
| cold_run_incense_shekel.py | bailment_claim | owner | relation | the‑townsmen | townsmen | other |
| cold_run_joseph.py | born | mother | relation | rachel | rachel | other |
| cold_run_joseph.py | married | husband | relation | esau | esau | other |
| cold_run_joseph.py | married | husband | relation | esau | esau | other |
| cold_run_joseph.py | married | husband | relation | esau | esau | other |
| cold_run_joseph.py | bore | child | dependent | eliphaz | eliphaz | other |
| cold_run_joseph.py | bore | child | dependent | reuel | reuel | other |
| cold_run_joseph.py | bore | child | dependent | amalek‑son‑of‑eliphaz | amalek | other |
| cold_run_joseph.py | married | husband | relation | joseph | joseph | other |
| cold_run_joseph.py | born | mother | relation | asenath | asenath | other |
| cold_run_joseph.py | born | mother | relation | asenath | asenath | other |
| cold_run_lev24.py | man_struck_dead | victim | dependent | the‑infant | infant | other |
| cold_run_lev24.py | man_struck_dead | victim_age | dependent | day_old | day | other |
| cold_run_lev24.py | beast_struck_dead | owner | relation | the‑owner | owner | relation |
| cold_run_lev24.py | blemish_given | victim | dependent | his‑fellow | his | other |
| cold_run_mamre.py | bore | child | dependent | moab | moab | other |
| cold_run_mamre.py | bore | child | dependent | ben‑ammi | ben | other |
| cold_run_mamre.py | married | husband | relation | abraham | abraham | other |
| cold_run_mamre.py | born | mother | relation | rebekah | rebekah | other |
| cold_run_mamre.py | born | mother | relation | rebekah | rebekah | other |
| cold_run_mamre.py | married | husband | relation | esau | esau | other |
| cold_run_mamre.py | married | husband | relation | esau | esau | other |
| cold_run_mamre.py | married | husband | relation | esau | esau | other |
| cold_run_mamre.py | married | husband | relation | jacob | jacob | other |
| cold_run_mamre.py | maid_given | maid | dependent | zilpah | zilpah | other |
| cold_run_mamre.py | married | husband | relation | jacob | jacob | other |
| cold_run_mamre.py | maid_given | maid | dependent | bilhah | bilhah | other |
| cold_run_mamre.py | born | mother | relation | leah | leah | other |
| cold_run_mamre.py | born | mother | relation | leah | leah | other |
| cold_run_mamre.py | born | mother | relation | leah | leah | other |
| cold_run_mamre.py | born | mother | relation | leah | leah | other |
| cold_run_mamre.py | married | husband | relation | jacob | jacob | other |
| cold_run_mamre.py | born | mother | relation | bilhah | bilhah | other |
| cold_run_mamre.py | born | mother | relation | bilhah | bilhah | other |
| cold_run_mamre.py | married | husband | relation | jacob | jacob | other |
| cold_run_mamre.py | born | mother | relation | zilpah | zilpah | other |
| cold_run_mamre.py | born | mother | relation | zilpah | zilpah | other |
| cold_run_mamre.py | born | mother | relation | leah | leah | other |
| cold_run_mamre.py | born | mother | relation | leah | leah | other |
| cold_run_mamre.py | born | mother | relation | leah | leah | other |
| cold_run_mamre.py | born | mother | relation | rachel | rachel | other |
| cold_run_metzora.py | leper_cleansing_begun | leper | dependent | the‑leper | leper | dependent |
| cold_run_metzora.py | leper_cleansing_begun | which_leper | dependent | decided | decided | other |
| cold_run_metzora.py | leper_cleansing_begun | leper | dependent | the‑quarantined | quarantined | other |
| cold_run_metzora.py | leper_cleansing_begun | which_leper | dependent | quarantined | quarantined | other |
| cold_run_metzora.py | leper_cleansing_begun | leper | dependent | the‑poor‑leper | poor | other |
| cold_run_metzora.py | leper_cleansing_begun | which_leper | dependent | decided | decided | other |
| cold_run_metzora.py | leper_shaved_seventh | leper | dependent | the‑leper | leper | dependent |
| cold_run_metzora.py | leper_shaved_seventh | leper | dependent | the‑poor‑leper | poor | other |
| cold_run_metzora.py | leper_shaved_seventh | leper | dependent | the‑scissors‑user | scissors | other |
| cold_run_metzora.py | leper_offering_brought | leper | dependent | the‑leper | leper | dependent |
| cold_run_metzora.py | leper_offering_brought | leper | dependent | the‑poor‑leper | poor | other |
| cold_run_metzora.py | leper_offering_brought | leper | dependent | the‑rich‑who‑brought‑poor | rich | other |
| cold_run_metzora.py | leper_offering_brought | leper | dependent | the‑poor‑who‑brought‑rich | poor | other |
| cold_run_metzora.py | leper_offering_brought | leper | dependent | the‑maimed | maimed | other |
| cold_run_mishpatim.py | acquire_hebrew_slave | master | relation | the‑master | master | relation |
| cold_run_mishpatim.py | acquire_hebrew_slave | slave | dependent | the‑slave | slave | dependent |
| cold_run_mishpatim.py | redeemed_by_deduction | slave | dependent | the‑slave | slave | dependent |
| cold_run_mishpatim.py | redeemed_by_deduction | master | relation | the‑master | master | relation |
| cold_run_mishpatim.py | ox_gores | ox | dependent | the‑ox | ox | dependent |
| cold_run_mishpatim.py | ox_gores | owner | relation | reuben | reuben | other |
| cold_run_mishpatim.py | ox_gores | victim | dependent | simeon | simeon | other |
| cold_run_mishpatim.py | ox_gores | victim_kind | dependent | animal | animal | dependent |
| cold_run_mishpatim.py | ox_gores | ox | dependent | the‑ox | ox | dependent |
| cold_run_mishpatim.py | ox_gores | owner | relation | reuben | reuben | other |
| cold_run_mishpatim.py | ox_gores | victim | dependent | the‑slaves‑master | master | relation |
| cold_run_mishpatim.py | ox_gores | victim_kind | dependent | slave | slave | dependent |
| cold_run_mishpatim.py | men_quarrel | victim | dependent | judah | judah | other |
| cold_run_mishpatim.py | pit_opened | owner | relation | dan | dan | other |
| cold_run_mishpatim.py | pit_opened | victim | dependent | naphtali | naphtali | other |
| cold_run_mishpatim.py | field_grazed | owner | relation | asher | asher | other |
| cold_run_mishpatim.py | fire_spread | owner | relation | zebulun | zebulun | other |
| cold_run_mishpatim.py | animal_stolen | owner | relation | joseph | joseph | other |
| cold_run_mishpatim.py | animal_stolen | animal | dependent | ox | ox | dependent |
| cold_run_mishpatim.py | animal_stolen | owner | relation | joseph | joseph | other |
| cold_run_mishpatim.py | animal_stolen | animal | dependent | sheep | sheep | dependent |
| cold_run_mishpatim.py | animal_stolen | owner | relation | joseph | joseph | other |
| cold_run_mishpatim.py | animal_stolen | animal | dependent | ox | ox | dependent |
| cold_run_mishpatim.py | ox_gores | ox | dependent | the‑ox | ox | dependent |
| cold_run_mishpatim.py | ox_gores | owner | relation | reuben | reuben | other |
| cold_run_mishpatim.py | ox_gores | victim | dependent | simeon | simeon | other |
| cold_run_mishpatim.py | ox_gores | victim_kind | dependent | animal | animal | dependent |
| cold_run_mishpatim_2.py | virgin_seduced | father | relation | her‑father | her | other |
| cold_run_mishpatim_2.py | virgin_seduced | father | relation | her‑father | her | other |
| cold_run_mishpatim_2.py | slave_maimed | master | relation | the‑master | master | relation |
| cold_run_mishpatim_2.py | slave_maimed | slave | dependent | the‑slave | slave | dependent |
| cold_run_mishpatim_2.py | slave_maimed | master | relation | the‑master | master | relation |
| cold_run_mishpatim_2.py | slave_maimed | slave | dependent | the‑maidservant | maidservant | dependent |
| cold_run_mishpatim_2.py | slave_maimed | master | relation | the‑master | master | relation |
| cold_run_mishpatim_2.py | slave_maimed | slave | dependent | the‑second‑slave | second | other |
| cold_run_mishpatim_2.py | pregnant_woman_struck | husband | relation | her‑husband | her | other |
| cold_run_mishpatim_2.py | pregnant_woman_struck | husband | relation | her‑husband | her | other |
| cold_run_mishpatim_2.py | virgin_seduced | father | relation | her‑father | her | other |
| cold_run_mishpatim_2.py | virgin_seduced | father | relation | the‑orphan‑herself | orphan | dependent |
| cold_run_mishpatim_3.py | daughter_sold | father | relation | the‑father | father | relation |
| cold_run_mishpatim_3.py | daughter_sold | daughter | dependent | the‑daughter | daughter | dependent |
| cold_run_mishpatim_3.py | daughter_sold | master | relation | the‑master | master | relation |
| cold_run_mishpatim_3.py | daughter_sold | daughter_age | dependent | minor | minor | dependent |
| cold_run_mishpatim_3.py | daughter_sold | father | relation | the‑father | father | relation |
| cold_run_mishpatim_3.py | daughter_sold | daughter | dependent | the‑daughter‑designated | daughter | dependent |
| cold_run_mishpatim_3.py | daughter_sold | master | relation | the‑master‑designating | master | relation |
| cold_run_mishpatim_3.py | daughter_sold | father | relation | the‑father | father | relation |
| cold_run_mishpatim_3.py | daughter_sold | daughter | dependent | the‑daughter‑for‑the‑son | daughter | dependent |
| cold_run_mishpatim_3.py | daughter_sold | master | relation | the‑master‑with‑a‑son | master | relation |
| cold_run_mishpatim_3.py | daughter_sold | son | dependent | the‑son | son | dependent |
| cold_run_mishpatim_3.py | daughter_sold | father | relation | the‑father | father | relation |
| cold_run_mishpatim_3.py | daughter_sold | daughter | dependent | the‑daughter‑with‑signs | daughter | dependent |
| cold_run_mishpatim_3.py | daughter_sold | master | relation | the‑master | master | relation |
| cold_run_mishpatim_3.py | daughter_sold | father | relation | the‑father | father | relation |
| cold_run_mishpatim_3.py | daughter_sold | daughter | dependent | the‑daughter‑matured | daughter | dependent |
| cold_run_mishpatim_3.py | daughter_sold | master | relation | the‑master | master | relation |
| cold_run_mishpatim_3.py | daughter_sold | father | relation | the‑father | father | relation |
| cold_run_mishpatim_3.py | daughter_sold | daughter | dependent | the‑daughter‑redeemed | daughter | dependent |
| cold_run_mishpatim_3.py | daughter_sold | master | relation | the‑master | master | relation |
| cold_run_mishpatim_3.py | daughter_sold | father | relation | the‑mother | mother | relation |
| cold_run_mishpatim_3.py | daughter_sold | daughter | dependent | the‑daughter‑sold‑by‑mother | daughter | dependent |
| cold_run_mishpatim_3.py | daughter_sold | master | relation | the‑master | master | relation |
| cold_run_mishpatim_3.py | daughter_sold | father | relation | the‑father | father | relation |
| cold_run_mishpatim_3.py | daughter_sold | daughter | dependent | the‑bogeret | bogeret | other |
| cold_run_mishpatim_3.py | daughter_sold | master | relation | the‑master | master | relation |
| cold_run_mishpatim_3.py | daughter_sold | daughter_age | dependent | bogeret | bogeret | other |
| cold_run_mishpatim_3.py | man_struck_dead | victim | dependent | the‑passer‑by | passer | other |
| cold_run_mishpatim_3.py | man_struck_dead | victim | dependent | the‑passer‑by | passer | other |
| cold_run_mishpatim_3.py | man_struck_dead | victim | dependent | his‑fellow | his | other |
| cold_run_mishpatim_3.py | man_struck_dead | victim | dependent | the‑patient | patient | other |
| cold_run_mishpatim_3.py | slave_struck_by_master | master | relation | the‑master‑with‑the‑rod | master | relation |
| cold_run_mishpatim_3.py | slave_struck_by_master | slave | dependent | the‑canaanite‑slave | canaanite | other |
| cold_run_mishpatim_3.py | slave_struck_by_master | slave_kind | dependent | canaanite | canaanite | other |
| cold_run_mishpatim_3.py | slave_struck_by_master | master | relation | the‑master‑of‑the‑lingering | master | relation |
| cold_run_mishpatim_3.py | slave_struck_by_master | slave | dependent | the‑lingering‑slave | lingering | other |
| cold_run_mishpatim_3.py | slave_struck_by_master | slave_kind | dependent | canaanite | canaanite | other |
| cold_run_mishpatim_3.py | slave_struck_by_master | master | relation | the‑master‑of‑the‑hebrew | master | relation |
| cold_run_mishpatim_3.py | slave_struck_by_master | slave | dependent | the‑hebrew‑slave | hebrew | other |
| cold_run_mishpatim_3.py | slave_struck_by_master | slave_kind | dependent | hebrew | hebrew | other |
| cold_run_mishpatim_3.py | slave_struck_by_master | master | relation | the‑master‑of‑the‑half‑free | master | relation |
| cold_run_mishpatim_3.py | slave_struck_by_master | slave | dependent | the‑half‑free | half | other |
| cold_run_mishpatim_3.py | slave_struck_by_master | slave_kind | dependent | half_free | half | other |
| cold_run_moses_death.py | moses_went_up_to_nebo_and_saw_the_land | the_lord_showed_him_all_the_land_gilead_to_dan_naphtali_ephraim_and_manasseh_judah_to_the_hinder_sea | relation | the land shown as the future (34:1-2) | land | other |
| cold_run_moses_death.py | moses_died_and_was_buried | moses_the_servant_of_the_lord_died_there_in_the_land_of_moab_by_the_mouth_of_the_lord | relation | the death in Aaron's words; the three gifts' third event (34:5) | death | other |
| cold_run_moses_death.py | moses_hundred_and_twenty_israel_wept_thirty_days | the_children_of_israel_wept_for_moses_in_the_plains_of_moab_thirty_days | dependent | Aaron's thirty reused without a due — a duration (34:8) | aaron's | other |
| cold_run_moses_death.py | joshua_full_of_the_spirit_israel_hearkened | joshua_the_son_of_nun_was_full_of_the_spirit_of_wisdom_for_moses_had_laid_his_hands_upon_him | dependent | the commission's receipt — Numbers 27:18-23 (34:9) | commission's | other |
| cold_run_moses_death.py | joshua_full_of_the_spirit_israel_hearkened | the_children_of_israel_hearkened_to_him_and_did_as_the_lord_commanded_moses | relation | the register's receipt seat re‑declared; Avot 1:1's chain (34:9) | register's | other |
| cold_run_moses_death.py | no_prophet_like_moses_declared | there_arose_not_a_prophet_since_in_israel_like_moses_whom_the_lord_knew_face_to_face | relation | 18:15's prophet promised, none arisen; the prophets bound (34:10) | 18:15's | other |
| cold_run_moses_death.py | no_prophet_like_moses_declared | all_the_signs_and_wonders_the_lord_sent_him_to_do_in_the_land_of_egypt_to_pharaoh_his_servants_and_his_land | relation | the signs and the wonders run citations (34:11) | signs | other |
| cold_run_naso.py | theft_confessed_case | victim | dependent | the‑victim | victim | dependent |
| cold_run_naso.py | theft_confessed_case | victim | dependent | the‑heirs | heirs | relation |
| cold_run_negaim.py | garment_mark_seen | owner | relation | the‑weaver | weaver | other |
| cold_run_negaim.py | garment_mark_seen | owner | relation | the‑weaver | weaver | other |
| cold_run_negaim.py | garment_mark_seen | owner | relation | the‑weaver | weaver | other |
| cold_run_ordinances.py | stranger_wronged | victim | dependent | the‑widow | widow | dependent |
| cold_run_ordinances.py | stranger_wronged | victim_class | dependent | widow | widow | dependent |
| cold_run_ordinances.py | stranger_wronged | victim | dependent | the‑stranger | stranger | other |
| cold_run_ordinances.py | stranger_wronged | victim_class | dependent | stranger | stranger | other |
| cold_run_ordinances.py | silver_lent | lender | relation | the‑lender | lender | relation |
| cold_run_ordinances.py | garment_pledged | creditor | relation | the‑creditor | creditor | relation |
| cold_run_ordinances.py | firstborn_son | father | relation | the‑father | father | relation |
| cold_run_ordinances.py | firstborn_son | son | dependent | the‑son | son | dependent |
| cold_run_ordinances.py | firstling_born | owner | relation | the‑herdsman | herdsman | other |
| cold_run_ordinances.py | firstling_born | animal | dependent | sheep | sheep | dependent |
| cold_run_ordinances.py | firstling_born | owner | relation | the‑herdsman | herdsman | other |
| cold_run_ordinances.py | firstling_born | animal | dependent | donkey | donkey | dependent |
| cold_run_ordinances.py | flesh_torn | owner | relation | the‑eater | eater | other |
| cold_run_ordinances.py | enemys_animal_met | owner | relation | his‑enemy | his | other |
| cold_run_ordinances.py | enemys_animal_met | animal | dependent | ox | ox | dependent |
| cold_run_ordinances.py | donkey_under_burden | owner | relation | the‑hater | hater | other |
| cold_run_ordinances.py | donkey_under_burden | owner | relation | the‑hater | hater | other |
| cold_run_persons_poor_court.py | lost_thing_declared | your_brothers_ox_or_sheep_straying | dependent | return, you shall return them — Exodus 23:4's positive as a negative; what is a lost thing (Bava Metzia 2:9 in the spine's Hebrew) (22:1) | return, | other |
| cold_run_persons_poor_court.py | lost_thing_declared | his_ass_or_his_ox_fallen | dependent | raise with him — the idle owner exempts; unloading and loading (22:4) | raise | other |
| cold_run_persons_poor_court.py | garments_nest_parapet_declared | the_mother_and_the_young | relation | send you shall send — even five times; the mother taken, the young sent, the mother still owed (22:7) | send | other |
| cold_run_persons_poor_court.py | mixtures_tassels_declared | the_ox_and_the_ass | dependent | every two kinds by the Sabbath's pair; plowing, drawing, leading (22:10) | every | other |
| cold_run_persons_poor_court.py | slandered_bride_declared | when_a_man_takes_a_wife_and_hates_her | dependent | charges of words — adultery under betrothal by witnesses; the plotting witnesses inside the case (22:13-14) | charges | other |
| cold_run_persons_poor_court.py | slandered_bride_declared | the_father_and_the_mother_and_the_elders | relation | the parents bring the refuting witnesses; the elders at the gate; the garment a figure (22:15-18) | parents | other |
| cold_run_persons_poor_court.py | adultery_betrothed_seducer_declared | the_betrothed_girl_in_the_city_and_in_the_field | dependent | three conditions; the city both, the field he alone — the presumption of rescue (22:23-27) | three | other |
| cold_run_persons_poor_court.py | fathers_wife_assembly_declared | his_fathers_wife_and_his_fathers_skirt | relation | even after his death; the skirt the widow awaiting his father's levir (23:1) | even | other |
| cold_run_persons_poor_court.py | camp_holiness_declared | for_the_lord_walks_in_your_camp | relation | the Presence a condition; the camp holy; the Shema not read by the vat (23:15) | presence | other |
| cold_run_persons_poor_court.py | slave_hire_interest_declared | the_slave_who_escapes_to_you | dependent | from abroad to the land; his gate his own, not Jerusalem; not wronged with words (23:16-17) | from | other |
| cold_run_persons_poor_court.py | slave_hire_interest_declared | no_cult_harlot_of_the_daughters_of_israel | dependent | Tamar's word at its Sinai seat; the priests' definition; Onkelos the marriage with slaves (23:18) | tamar's | other |
| cold_run_persons_poor_court.py | divorce_declared | when_a_man_takes_a_wife_and_she_finds_no_favor | dependent | the marriage before the divorce; an unseemly thing (24:1) | marriage | other |
| cold_run_persons_poor_court.py | divorce_declared | her_first_husband_may_not_take_her_back | relation | defiled to him; Jeremiah 3:1 the law as known; the returned husband; the land not caused to sin (24:4) | defiled | other |
| cold_run_persons_poor_court.py | newlywed_millstone_kidnapper_declared | a_new_wife_and_one_year | dependent | new to him; the four who do not move; the year a clock parameter; rejoice with his wife (24:5) | new | other |
| cold_run_persons_poor_court.py | leprosy_miriam_declared | remember_what_the_lord_did_to_miriam | relation | with the mouth; the paradigm of evil speech; the tape's act remembered (24:9) | with | other |
| cold_run_persons_poor_court.py | pledge_wage_declared | righteousness_before_the_lord | relation | righteousness before the throne — Psalm 85:14; Onkelos merit (24:13) | righteousness | other |
| cold_run_persons_poor_court.py | pledge_wage_declared | you_shall_not_oppress_a_hired_man | dependent | poor and needy once; four prohibitions for one withheld wage; the sojourner (24:14) | poor | other |
| cold_run_persons_poor_court.py | fathers_sons_stranger_gleanings_declared | fathers_shall_not_die_for_sons | relation | by the mouth of sons — the relatives disqualified (24:16) | by | other |
| cold_run_persons_poor_court.py | fathers_sons_stranger_gleanings_declared | remember_that_you_were_a_slave | dependent | 15:15's refrain, fourteen of seventeen words; the exodus ground (24:18, 24:22) | 15:15's | other |
| cold_run_persons_poor_court.py | muzzle_declared | you_shall_not_muzzle_an_ox | dependent | every beast, the man by the ox; Abraham's muzzled beasts the first act (25:4) | every | other |
| cold_run_persons_poor_court.py | levirate_declared | the_wife_of_the_dead_not_outside | dependent | barred to the outsider until the shoe; the two exits only (25:5) | barred | other |
| cold_run_persons_poor_court.py | levirate_declared | her_husbands_brother_shall_come_upon_her | relation | Genesis 38's act at its Sinai seat; the fifteen who exempt their rivals; the owed edge paid (25:5) | genesis | other |
| cold_run_persons_poor_court.py | levirate_declared | the_firstborn_on_the_dead_brothers_name | dependent | the eldest brother's duty; the name the inheritance — 48:6's analogy; the first blotting (25:6) | eldest | other |
| cold_run_persons_poor_court.py | wrestlers_weights_declared | when_men_strive_together_and_the_wife_of_one_draws_near | dependent | no peace out of strife; the rescuer's license; the five indemnities — the verse the Mishnah's own citation (25:11) | no | other |
| cold_run_persons_poor_court.py | amalek_remembrance_declared | when_the_lord_gives_you_rest | relation | the three on entering — the king, Amalek, the house; the rest 1 Samuel 15's clock, a pointer owed (25:19) | three | other |
| cold_run_pesach.py | leaven_found | owner | relation | jew | jew | other |
| cold_run_pesach.py | leaven_found | owner | relation | gentile | gentile | other |
| cold_run_priesthood.py | priest_daughter_whored | daughter | dependent | the‑priests‑daughter | priests | other |
| cold_run_priesthood.py | priest_daughter_whored | father | relation | the‑priest | priest | other |
| cold_run_priesthood.py | priest_daughter_whored | daughter | dependent | the‑unmarried‑daughter | unmarried | other |
| cold_run_priesthood.py | priest_daughter_whored | father | relation | the‑priest | priest | other |
| cold_run_priesthood.py | terumah_eaten | husband | relation | priest | priest | other |
| cold_run_priesthood.py | terumah_eaten | husband | relation | israelite | israelite | other |
| cold_run_priesthood.py | terumah_eaten | husband | relation | israelite | israelite | other |
| cold_run_priesthood.py | firstling_born | animal | dependent | the‑firstling | firstling | other |
| cold_run_priesthood.py | firstling_born | owner | relation | the‑herdsman | herdsman | other |
| cold_run_priesthood.py | mother_and_young_slaughtered | animal_kind | dependent | consecrated | consecrated | other |
| cold_run_primeval.py | bore | child | dependent | cain | cain | other |
| cold_run_primeval.py | bore | child | dependent | abel | abel | other |
| cold_run_primeval.py | killed | victim | dependent | abel | abel | other |
| cold_run_primeval.py | bore | child | dependent | enoch‑son‑of‑cain | enoch | other |
| cold_run_primeval.py | married | husband | relation | lamech‑son‑of‑methushael | lamech | other |
| cold_run_primeval.py | married | husband | relation | lamech‑son‑of‑methushael | lamech | other |
| cold_run_primeval.py | bore | child | dependent | jabal | jabal | other |
| cold_run_primeval.py | bore | child | dependent | tubal‑cain | tubal | other |
| cold_run_primeval.py | bore | child | dependent | seth | seth | other |
| cold_run_primeval.py | married | husband | relation | the‑sons‑of‑god | sons | dependent |
| cold_run_primeval.py | died | dead | dependent | haran | haran | other |
| cold_run_primeval.py | married | husband | relation | abram | abram | other |
| cold_run_primeval.py | married | husband | relation | nahor‑son‑of‑terah | nahor | other |
| cold_run_primeval.py | lot_taken | captive | dependent | lot | lot | other |
| cold_run_primeval.py | married | husband | relation | abram | abram | other |
| cold_run_primeval.py | bore | child | dependent | ishmael | ishmael | other |
| cold_run_refuge_war_family.py | firstborn_portion_declared | two_wives | dependent | two wives, one loved and one hated — Lamech's phrase, Leah's word (21:15) | two | other |
| cold_run_refuge_war_family.py | firstborn_portion_declared | the_hated_ones_son | dependent | the firstborn the hated one's — the father's first, not the mother's; sons, not daughters (21:15-16) | firstborn | dependent |
| cold_run_refuge_war_family.py | rebellious_son_declared | a_son | dependent | a stubborn and rebellious son — a son, not a daughter; from two hairs until the beard rounds (21:18) | stubborn | other |
| cold_run_release_firstborn.py | release_law_declared | the_creditor | relation | every creditor shall release what he lent his neighbor; he shall not exact it (15:2) — the object loans only, the manner "I release it", the exaction barred | every | other |
| cold_run_release_firstborn.py | hebrew_slave_law_declared | the_maidservant | dependent | and also to your maidservant you shall do likewise (15:17) — the gift, not the awl | and | other |
| cold_run_sequence.py | bore | child | dependent | cain | cain | other |
| cold_run_sequence.py | bore | child | dependent | abel | abel | other |
| cold_run_sequence.py | killed | victim | dependent | abel | abel | other |
| cold_run_sequence.py | bore | child | dependent | enoch‑son‑of‑cain | enoch | other |
| cold_run_sequence.py | married | husband | relation | lamech‑son‑of‑methushael | lamech | other |
| cold_run_sequence.py | married | husband | relation | lamech‑son‑of‑methushael | lamech | other |
| cold_run_sequence.py | bore | child | dependent | jabal | jabal | other |
| cold_run_sequence.py | bore | child | dependent | tubal‑cain | tubal | other |
| cold_run_sequence.py | bore | child | dependent | seth | seth | other |
| cold_run_sequence.py | married | husband | relation | the‑sons‑of‑god | sons | dependent |
| cold_run_sequence.py | died | dead | dependent | haran | haran | other |
| cold_run_sequence.py | married | husband | relation | abram | abram | other |
| cold_run_sequence.py | married | husband | relation | nahor‑son‑of‑terah | nahor | other |
| cold_run_sequence.py | lot_taken | captive | dependent | lot | lot | other |
| cold_run_sequence.py | married | husband | relation | abram | abram | other |
| cold_run_sequence.py | bore | child | dependent | ishmael | ishmael | other |
| cold_run_sequence.py | bore | child | dependent | moab | moab | other |
| cold_run_sequence.py | bore | child | dependent | ben‑ammi | ben | other |
| cold_run_sequence.py | died | dead | dependent | sarah | sarah | other |
| cold_run_sequence.py | married | husband | relation | isaac | isaac | other |
| cold_run_sequence.py | married | husband | relation | abraham | abraham | other |
| cold_run_sequence.py | born | mother | relation | rebekah | rebekah | other |
| cold_run_sequence.py | born | mother | relation | rebekah | rebekah | other |
| cold_run_sequence.py | married | husband | relation | esau | esau | other |
| cold_run_sequence.py | married | husband | relation | esau | esau | other |
| cold_run_sequence.py | married | husband | relation | esau | esau | other |
| cold_run_sequence.py | married | husband | relation | jacob | jacob | other |
| cold_run_sequence.py | maid_given | maid | dependent | zilpah | zilpah | other |
| cold_run_sequence.py | married | husband | relation | jacob | jacob | other |
| cold_run_sequence.py | maid_given | maid | dependent | bilhah | bilhah | other |
| cold_run_sequence.py | born | mother | relation | leah | leah | other |
| cold_run_sequence.py | born | mother | relation | leah | leah | other |
| cold_run_sequence.py | born | mother | relation | leah | leah | other |
| cold_run_sequence.py | born | mother | relation | leah | leah | other |
| cold_run_sequence.py | married | husband | relation | jacob | jacob | other |
| cold_run_sequence.py | born | mother | relation | bilhah | bilhah | other |
| cold_run_sequence.py | born | mother | relation | bilhah | bilhah | other |
| cold_run_sequence.py | married | husband | relation | jacob | jacob | other |
| cold_run_sequence.py | born | mother | relation | zilpah | zilpah | other |
| cold_run_sequence.py | born | mother | relation | zilpah | zilpah | other |
| cold_run_sequence.py | born | mother | relation | leah | leah | other |
| cold_run_sequence.py | born | mother | relation | leah | leah | other |
| cold_run_sequence.py | born | mother | relation | leah | leah | other |
| cold_run_sequence.py | born | mother | relation | rachel | rachel | other |
| cold_run_sequence.py | born | mother | relation | rachel | rachel | other |
| cold_run_sequence.py | bore | child | dependent | eliphaz | eliphaz | other |
| cold_run_sequence.py | bore | child | dependent | reuel | reuel | other |
| cold_run_sequence.py | bore | child | dependent | amalek‑son‑of‑eliphaz | amalek | other |
| cold_run_sequence.py | levirate_commanded | widow | dependent | tamar | tamar | other |
| cold_run_sequence.py | widow_sent | levir | relation | shelah | shelah | other |
| cold_run_sequence.py | shelah_grown | levir | relation | shelah | shelah | other |
| cold_run_sequence.py | born_twins | firstborn | dependent | perez | perez | other |
| cold_run_sequence.py | married | husband | relation | joseph | joseph | other |
| cold_run_sequence.py | born | mother | relation | asenath | asenath | other |
| cold_run_sequence.py | born | mother | relation | asenath | asenath | other |
| cold_run_sequence.py | married | husband | relation | amram | amram | other |
| cold_run_sequence.py | married | husband | relation | moses | moses | other |
| cold_run_sequence.py | tent_pitched_outside | servant | dependent | joshua | joshua | other |
| cold_run_sequence.py | daughters_approached | decedent | dependent | zelophehad | zelophehad | other |
| cold_run_sequence.py | daughters_married | husbands | relation | sons_of_their_uncles | sons | dependent |
| cold_run_sequence.py | sons_and_mourning_declared | the_sons | dependent | sons you are to the LORD your God (14:1) — R. Yehuda conditional, R. Meir either way | you | other |
| cold_run_sequence.py | release_law_declared | the_creditor | relation | every creditor shall release what he lent his neighbor; he shall not exact it (15:2) — the object loans only, the manner "I release it", the exaction barred | every | other |
| cold_run_sequence.py | hebrew_slave_law_declared | the_maidservant | dependent | and also to your maidservant you shall do likewise (15:17) — the gift, not the awl | and | other |
| cold_run_sequence.py | weeks_and_booths_declared | the_slave_remembered | dependent | remember that you were a slave in Egypt (16:12) — 5:15 verbatim in kind | remember | other |
| cold_run_sequence.py | king_law_declared | the_wives | dependent | he shall not multiply wives (17:17) — eighteen | he | other |
| cold_run_sequence.py | levite_at_the_place_declared | the_fathers | relation | besides his sales according to the fathers (18:8) — the Sabbaths bartered | besides | other |
| cold_run_sequence.py | diviners_barred | the_dead | dependent | one who inquires of the dead (18:11) — the raiser, the skull | one | other |
| cold_run_sequence.py | firstborn_portion_declared | two_wives | dependent | two wives, one loved and one hated — Lamech's phrase, Leah's word (21:15) | two | other |
| cold_run_sequence.py | firstborn_portion_declared | the_hated_ones_son | dependent | the firstborn the hated one's — the father's first, not the mother's; sons, not daughters (21:15-16) | firstborn | dependent |
| cold_run_sequence.py | rebellious_son_declared | a_son | dependent | a stubborn and rebellious son — a son, not a daughter; from two hairs until the beard rounds (21:18) | stubborn | other |
| cold_run_sequence.py | lost_thing_declared | your_brothers_ox_or_sheep_straying | dependent | return, you shall return them — Exodus 23:4's positive as a negative; what is a lost thing (Bava Metzia 2:9 in the spine's Hebrew) (22:1) | return, | other |
| cold_run_sequence.py | lost_thing_declared | his_ass_or_his_ox_fallen | dependent | raise with him — the idle owner exempts; unloading and loading (22:4) | raise | other |
| cold_run_sequence.py | garments_nest_parapet_declared | the_mother_and_the_young | relation | send you shall send — even five times; the mother taken, the young sent, the mother still owed (22:7) | send | other |
| cold_run_sequence.py | mixtures_tassels_declared | the_ox_and_the_ass | dependent | every two kinds by the Sabbath's pair; plowing, drawing, leading (22:10) | every | other |
| cold_run_sequence.py | slandered_bride_declared | when_a_man_takes_a_wife_and_hates_her | dependent | charges of words — adultery under betrothal by witnesses; the plotting witnesses inside the case (22:13-14) | charges | other |
| cold_run_sequence.py | slandered_bride_declared | the_father_and_the_mother_and_the_elders | relation | the parents bring the refuting witnesses; the elders at the gate; the garment a figure (22:15-18) | parents | other |
| cold_run_sequence.py | adultery_betrothed_seducer_declared | the_betrothed_girl_in_the_city_and_in_the_field | dependent | three conditions; the city both, the field he alone — the presumption of rescue (22:23-27) | three | other |
| cold_run_sequence.py | fathers_wife_assembly_declared | his_fathers_wife_and_his_fathers_skirt | relation | even after his death; the skirt the widow awaiting his father's levir (23:1) | even | other |
| cold_run_sequence.py | camp_holiness_declared | for_the_lord_walks_in_your_camp | relation | the Presence a condition; the camp holy; the Shema not read by the vat (23:15) | presence | other |
| cold_run_sequence.py | slave_hire_interest_declared | the_slave_who_escapes_to_you | dependent | from abroad to the land; his gate his own, not Jerusalem; not wronged with words (23:16-17) | from | other |
| cold_run_sequence.py | slave_hire_interest_declared | no_cult_harlot_of_the_daughters_of_israel | dependent | Tamar's word at its Sinai seat; the priests' definition; Onkelos the marriage with slaves (23:18) | tamar's | other |
| cold_run_sequence.py | divorce_declared | when_a_man_takes_a_wife_and_she_finds_no_favor | dependent | the marriage before the divorce; an unseemly thing (24:1) | marriage | other |
| cold_run_sequence.py | divorce_declared | her_first_husband_may_not_take_her_back | relation | defiled to him; Jeremiah 3:1 the law as known; the returned husband; the land not caused to sin (24:4) | defiled | other |
| cold_run_sequence.py | newlywed_millstone_kidnapper_declared | a_new_wife_and_one_year | dependent | new to him; the four who do not move; the year a clock parameter; rejoice with his wife (24:5) | new | other |
| cold_run_sequence.py | leprosy_miriam_declared | remember_what_the_lord_did_to_miriam | relation | with the mouth; the paradigm of evil speech; the tape's act remembered (24:9) | with | other |
| cold_run_sequence.py | pledge_wage_declared | righteousness_before_the_lord | relation | righteousness before the throne — Psalm 85:14; Onkelos merit (24:13) | righteousness | other |
| cold_run_sequence.py | pledge_wage_declared | you_shall_not_oppress_a_hired_man | dependent | poor and needy once; four prohibitions for one withheld wage; the sojourner (24:14) | poor | other |
| cold_run_sequence.py | fathers_sons_stranger_gleanings_declared | fathers_shall_not_die_for_sons | relation | by the mouth of sons — the relatives disqualified (24:16) | by | other |
| cold_run_sequence.py | fathers_sons_stranger_gleanings_declared | remember_that_you_were_a_slave | dependent | 15:15's refrain, fourteen of seventeen words; the exodus ground (24:18, 24:22) | 15:15's | other |
| cold_run_sequence.py | muzzle_declared | you_shall_not_muzzle_an_ox | dependent | every beast, the man by the ox; Abraham's muzzled beasts the first act (25:4) | every | other |
| cold_run_sequence.py | levirate_declared | the_wife_of_the_dead_not_outside | dependent | barred to the outsider until the shoe; the two exits only (25:5) | barred | other |
| cold_run_sequence.py | levirate_declared | her_husbands_brother_shall_come_upon_her | relation | Genesis 38's act at its Sinai seat; the fifteen who exempt their rivals; the owed edge paid (25:5) | genesis | other |
| cold_run_sequence.py | levirate_declared | the_firstborn_on_the_dead_brothers_name | dependent | the eldest brother's duty; the name the inheritance — 48:6's analogy; the first blotting (25:6) | eldest | other |
| cold_run_sequence.py | wrestlers_weights_declared | when_men_strive_together_and_the_wife_of_one_draws_near | dependent | no peace out of strife; the rescuer's license; the five indemnities — the verse the Mishnah's own citation (25:11) | no | other |
| cold_run_sequence.py | amalek_remembrance_declared | when_the_lord_gives_you_rest | relation | the three on entering — the king, Amalek, the house; the rest 1 Samuel 15's clock, a pointer owed (25:19) | three | other |
| cold_run_sequence.py | tithe_confession_declared | given_to_the_levite_the_stranger_the_orphan_and_the_widow | dependent | each his share till satisfied — the measures at the floor (26:12) | each | other |
| cold_run_sequence.py | tithe_confession_declared | not_in_mourning_not_in_uncleanness_not_for_the_dead | dependent | the three blocks (26:14) | three | other |
| cold_run_sequence.py | covenant_formula_declared | this_day_the_lord_commands_you_to_do_these_statutes | relation | this day the counter's; with all the heart and all the soul (26:16) | this | other |
| cold_run_sequence.py | covenant_formula_declared | the_lord_you_have_declared_this_day_to_be_your_god | relation | Onkelos 'you have chosen' (26:17) | onkelos | other |
| cold_run_sequence.py | covenant_formula_declared | the_lord_has_declared_you_this_day_his_treasured_people | relation | Exodus 19:5-6's offer — a run citation (26:18) | exodus | other |
| cold_run_sequence.py | people_this_day_declared | this_day_you_have_become_a_people_to_the_lord | relation | 26:17-19's declaration made a status (27:9) | 26:17 | other |
| cold_run_sequence.py | blessings_condition_declared | blessed_the_fruit_of_womb_ground_and_beast | dependent | 7:13's list (28:4) | 7:13's | other |
| cold_run_sequence.py | heavens_treasure_lending_declared | plenteous_in_goods_womb_beast_and_ground | dependent | 7:13's list (28:11) | 7:13's | other |
| cold_run_sequence.py | curses_condition_declared | cursed_the_fruit_of_womb_ground_and_beast | dependent | 28:4's twin (28:18) | 28:4's | other |
| cold_run_sequence.py | wife_house_vineyard_king_taken_declared | a_wife_a_house_a_vineyard_another_takes | dependent | 20:5-7 inverted (28:30) | 20:5 | other |
| cold_run_sequence.py | wife_house_vineyard_king_taken_declared | your_ox_your_ass_your_flock_taken | dependent | the returning laws inverted (28:31) | returning | other |
| cold_run_sequence.py | wife_house_vineyard_king_taken_declared | sons_and_daughters_to_another_people | dependent | (28:32) | (28:32) | other |
| cold_run_sequence.py | harvests_failed_stranger_head_declared | sons_and_daughters_into_captivity | dependent | (28:41) | (28:41) | other |
| cold_run_sequence.py | eagle_nation_siege_declared | it_eats_the_fruit_of_your_beast_and_your_ground | dependent | 7:13's list undone (28:51) | 7:13's | other |
| cold_run_sequence.py | sons_flesh_siege_declared | the_tender_man_and_the_delicate_woman_grudge_their_children | dependent | in secret (28:54-57) | in | other |
| cold_run_sequence.py | moab_recital_declared | you_have_seen_all_the_lord_did_in_egypt | relation | the plagues and the going out retold (29:1-2) | plagues | other |
| cold_run_sequence.py | covenant_oath_entered_declared | standing_this_day_all_of_you_before_the_lord | relation | the ranks (29:9) | ranks | other |
| cold_run_sequence.py | hidden_idolater_curse_declared | the_lord_will_not_pardon_his_anger_smokes | relation | conditional (29:19) | conditional | other |
| cold_run_sequence.py | land_desolation_answer_declared | the_nations_ask_why_the_lord_did_thus | relation | 1 Kings 9:8 the kin (29:23) | 1 | other |
| cold_run_sequence.py | hidden_and_revealed_declared | the_hidden_things_are_the_lord_our_gods | relation | the boundary; the dotted letters (29:28) | boundary; | other |
| cold_run_sequence.py | return_and_gathering_declared | return_to_the_lord_and_hearken_with_all_your_heart | relation | 4:30 six in order (30:2) | 4:30 | other |
| cold_run_sequence.py | return_and_gathering_declared | the_lord_returns_your_captivity_and_has_compassion | relation | the merciful God (30:3) | merciful | other |
| cold_run_sequence.py | return_and_gathering_declared | brought_into_the_fathers_land_and_multiplied_above_them | relation | no kin by shared tokens (30:5) | no | other |
| cold_run_sequence.py | heart_circumcised_declared | the_lord_circumcises_your_heart_to_love_him | relation | 10:16's command made the act (30:6) | 10:16's | other |
| cold_run_sequence.py | heart_circumcised_declared | rejoicing_over_you_as_he_rejoiced_over_your_fathers | relation | the false six a second time; a comparative (30:9) | false | other |
| cold_run_sequence.py | crossing_charge_declared | the_lord_your_god_crosses_before_you_and_joshua | relation | the pointer a run citation (31:3) | pointer | other |
| cold_run_sequence.py | joshua_charged_before_israel | the_lord_goes_before_you_he_will_not_fail_you | relation | fear not reused on Joshua (31:8) | fear | other |
| cold_run_sequence.py | law_written_given | gave_it_to_the_priests_the_sons_of_levi_who_carry_the_ark | dependent | the ark's bearers (31:9) | ark's | other |
| cold_run_sequence.py | hakhel_reading_declared | assemble_the_people_men_women_children_and_the_stranger | dependent | the four classes (31:12) | four | other |
| cold_run_sequence.py | hakhel_reading_declared | their_children_who_have_not_known_all_the_days_on_the_land | dependent | the hakhel perpetual (31:13) | hakhel | other |
| cold_run_sequence.py | tent_summons_cloud_appeared | the_lord_appeared_in_the_pillar_of_cloud_at_the_tent_door | relation | the cloud's last standing; glory reused on the tent (31:15) | cloud's | other |
| cold_run_sequence.py | apostasy_and_hidden_face_foretold | you_shall_sleep_with_your_fathers | relation | the death's second announcement (31:16) | death's | other |
| cold_run_sequence.py | song_written_taught | and_taught_it_to_the_children_of_israel | dependent | the command done (31:22) | command | other |
| cold_run_sequence.py | joshua_commissioned_at_tent | you_shall_bring_the_children_of_israel_into_the_land_i_swore | dependent | the commission's content (31:23) | commission's | other |
| cold_run_sequence.py | song_witnesses_called_declared | i_will_proclaim_the_name_of_the_lord_ascribe_greatness | relation | the Name and the response (32:3) | name | other |
| cold_run_sequence.py | song_crooked_generation_declared | do_you_thus_requite_the_lord_o_foolish_people_and_unwise | relation | a people that grew not wise (32:6) | people | other |
| cold_run_sequence.py | song_crooked_generation_declared | is_he_not_your_father_who_acquired_you_he_made_you_and_established_you | relation | the five acquisitions (32:6) | five | other |
| cold_run_sequence.py | song_nations_divided_lords_portion_declared | remember_the_days_of_old_ask_your_father_and_your_elders | relation | the tradition's warrant (32:7) | tradition's | other |
| cold_run_sequence.py | song_nations_divided_lords_portion_declared | when_the_most_high_gave_the_nations_their_inheritance_and_separated_the_sons_of_man | dependent | Genesis 11's division referenced (32:8) | genesis | other |
| cold_run_sequence.py | song_nations_divided_lords_portion_declared | he_set_the_borders_of_the_peoples_by_the_number_of_the_children_of_israel | dependent | the seventy against seventy; no numeral (32:8) | seventy | other |
| cold_run_sequence.py | song_found_in_the_desert_declared | the_lord_alone_led_him_and_no_strange_god_with_him | relation | Numbers 23:9's alone (32:12) | numbers | other |
| cold_run_sequence.py | song_heights_honey_rock_declared | curd_of_kine_milk_of_sheep_fat_of_lambs_rams_of_bashan_and_he_goats | dependent | the feast dated and divided (32:14) | feast | other |
| cold_run_sequence.py | song_face_hidden_foolish_nation_declared | the_lord_saw_and_spurned_from_the_provoking_of_his_sons_and_daughters | relation | the second movement's frame (32:19) | second | other |
| cold_run_sequence.py | song_one_chasing_a_thousand_declared | except_their_rock_had_sold_them_and_the_lord_had_delivered_them_up | relation | the leper's word (32:30) | leper's | dependent |
| cold_run_sequence.py | song_vengeance_in_store_declared | the_lord_will_judge_his_people_and_repent_himself_for_his_servants | relation | Psalm 135:14's whole quotation (32:36) | psalm | other |
| cold_run_sequence.py | song_i_am_he_declared | sing_aloud_o_nations_of_his_people_he_avenges_the_blood_of_his_servants_and_makes_expiation_for_the_land_of_his_people | dependent | the land atones (32:43) | land | other |
| cold_run_sequence.py | song_spoken_by_moses_and_hoshea | he_and_hoshea_the_son_of_nun | dependent | the old name kept (32:44) | old | other |
| cold_run_sequence.py | set_your_heart_no_empty_matter_declared | that_you_may_command_your_children_to_observe_to_do_all_the_words_of_this_law | dependent | 31:12's children (32:46) | 31:12's | other |
| cold_run_sequence.py | nebo_summons_die_as_aaron | the_lord_spoke_to_moses_that_selfsame_day | relation | the selfsame day — 19b's marker's day; no marker (32:48) | selfsame | other |
| cold_run_sequence.py | meribah_trespass_not_go_there_declared | because_you_did_not_sanctify_me_in_the_midst_of_the_children_of_israel | dependent | the sentence's own words (32:51) | sentence's | other |
| cold_run_sequence.py | moses_blessed_israel_before_his_death | and_this_is_the_blessing_which_moses_the_man_of_god_blessed_the_children_of_israel_before_his_death | dependent | the frame's act; the hard words first, the blessing after (33:1) | frame's | other |
| cold_run_sequence.py | moses_blessed_israel_before_his_death | the_lord_came_from_sinai_and_rose_from_seir_unto_them_he_shone_from_mount_paran | relation | Sinai's descent a run citation; the Torah offered and refused (33:2) | sinai's | other |
| cold_run_sequence.py | blessing_reuben_and_judah_declared | hear_lord_the_voice_of_judah_and_bring_him_to_his_people | relation | Judah's prayer in war; Simeon under Judah (33:7) | judah's | other |
| cold_run_sequence.py | blessing_levi_declared | who_said_of_his_father_and_his_mother_i_have_not_seen_him_nor_acknowledged_his_brethren_nor_knew_his_sons_for_they_kept_your_word_and_observed_your_covenant | relation | the calf's sword; the ketiv and the qere (33:9) | calf's | other |
| cold_run_sequence.py | blessing_levi_declared | bless_lord_his_substance_and_accept_the_work_of_his_hands_smite_the_loins_of_those_who_rise_against_him_that_they_rise_not_again | relation | the priests rich; Korah the riser; the first of Adar (33:11) | priests | other |
| cold_run_sequence.py | blessing_benjamin_declared | the_beloved_of_the_lord_shall_dwell_in_safety_by_him | relation | the Shekhinah in Benjamin's land; the sanctuary's tribe OPEN (33:12) | shekhinah | other |
| cold_run_sequence.py | blessing_joseph_declared | blessed_of_the_lord_be_his_land_for_the_precious_things_of_heaven_for_the_dew_and_for_the_deep_that_couches_beneath | relation | Jacob's own words (33:13) | jacob's | other |
| cold_run_sequence.py | blessing_joseph_declared | his_firstling_bullock_majesty_is_his_and_his_horns_the_horns_of_the_wild_ox_the_ten_thousands_of_ephraim_and_the_thousands_of_manasseh | dependent | the wild ox; Ephraim before Manasseh (33:17) | wild | other |
| cold_run_sequence.py | blessing_gad_declared | he_came_with_the_heads_of_the_people_he_executed_the_righteousness_of_the_lord_and_his_ordinances_with_israel | relation | the poor law 15:7 (33:21) | poor | other |
| cold_run_sequence.py | blessing_dan_naphtali_asher_declared | naphtali_sated_with_favor_and_full_of_the_blessing_of_the_lord_possess_the_sea_and_the_south | relation | the false seven marked; Gennesar (33:23) | false | other |
| cold_run_sequence.py | blessing_dan_naphtali_asher_declared | blessed_be_asher_above_sons_let_him_be_the_favored_of_his_brethren_and_let_him_dip_his_foot_in_oil | dependent | the oil of his portion (33:24) | oil | other |
| cold_run_sequence.py | blessing_israel_dwells_alone_declared | happy_are_you_o_israel_who_is_like_you_a_people_saved_by_the_lord_the_shield_of_your_help_and_the_sword_of_your_excellency | relation | the four happinesses; the shield (33:29) | four | other |
| cold_run_sequence.py | moses_went_up_to_nebo_and_saw_the_land | the_lord_showed_him_all_the_land_gilead_to_dan_naphtali_ephraim_and_manasseh_judah_to_the_hinder_sea | relation | the land shown as the future (34:1-2) | land | other |
| cold_run_sequence.py | moses_died_and_was_buried | moses_the_servant_of_the_lord_died_there_in_the_land_of_moab_by_the_mouth_of_the_lord | relation | the death in Aaron's words; the three gifts' third event (34:5) | death | other |
| cold_run_sequence.py | moses_hundred_and_twenty_israel_wept_thirty_days | the_children_of_israel_wept_for_moses_in_the_plains_of_moab_thirty_days | dependent | Aaron's thirty reused without a due — a duration (34:8) | aaron's | other |
| cold_run_sequence.py | joshua_full_of_the_spirit_israel_hearkened | joshua_the_son_of_nun_was_full_of_the_spirit_of_wisdom_for_moses_had_laid_his_hands_upon_him | dependent | the commission's receipt — Numbers 27:18-23 (34:9) | commission's | other |
| cold_run_sequence.py | joshua_full_of_the_spirit_israel_hearkened | the_children_of_israel_hearkened_to_him_and_did_as_the_lord_commanded_moses | relation | the register's receipt seat re‑declared; Avot 1:1's chain (34:9) | register's | other |
| cold_run_sequence.py | no_prophet_like_moses_declared | there_arose_not_a_prophet_since_in_israel_like_moses_whom_the_lord_knew_face_to_face | relation | 18:15's prophet promised, none arisen; the prophets bound (34:10) | 18:15's | other |
| cold_run_sequence.py | no_prophet_like_moses_declared | all_the_signs_and_wonders_the_lord_sent_him_to_do_in_the_land_of_egypt_to_pharaoh_his_servants_and_his_land | relation | the signs and the wonders run citations (34:11) | signs | other |
| cold_run_song_charge_nebo.py | song_witnesses_called_declared | i_will_proclaim_the_name_of_the_lord_ascribe_greatness | relation | the Name and the response (32:3) | name | other |
| cold_run_song_charge_nebo.py | song_crooked_generation_declared | do_you_thus_requite_the_lord_o_foolish_people_and_unwise | relation | a people that grew not wise (32:6) | people | other |
| cold_run_song_charge_nebo.py | song_crooked_generation_declared | is_he_not_your_father_who_acquired_you_he_made_you_and_established_you | relation | the five acquisitions (32:6) | five | other |
| cold_run_song_charge_nebo.py | song_nations_divided_lords_portion_declared | remember_the_days_of_old_ask_your_father_and_your_elders | relation | the tradition's warrant (32:7) | tradition's | other |
| cold_run_song_charge_nebo.py | song_nations_divided_lords_portion_declared | when_the_most_high_gave_the_nations_their_inheritance_and_separated_the_sons_of_man | dependent | Genesis 11's division referenced (32:8) | genesis | other |
| cold_run_song_charge_nebo.py | song_nations_divided_lords_portion_declared | he_set_the_borders_of_the_peoples_by_the_number_of_the_children_of_israel | dependent | the seventy against seventy; no numeral (32:8) | seventy | other |
| cold_run_song_charge_nebo.py | song_found_in_the_desert_declared | the_lord_alone_led_him_and_no_strange_god_with_him | relation | Numbers 23:9's alone (32:12) | numbers | other |
| cold_run_song_charge_nebo.py | song_heights_honey_rock_declared | curd_of_kine_milk_of_sheep_fat_of_lambs_rams_of_bashan_and_he_goats | dependent | the feast dated and divided (32:14) | feast | other |
| cold_run_song_charge_nebo.py | song_face_hidden_foolish_nation_declared | the_lord_saw_and_spurned_from_the_provoking_of_his_sons_and_daughters | relation | the second movement's frame (32:19) | second | other |
| cold_run_song_charge_nebo.py | song_one_chasing_a_thousand_declared | except_their_rock_had_sold_them_and_the_lord_had_delivered_them_up | relation | the leper's word (32:30) | leper's | dependent |
| cold_run_song_charge_nebo.py | song_vengeance_in_store_declared | the_lord_will_judge_his_people_and_repent_himself_for_his_servants | relation | Psalm 135:14's whole quotation (32:36) | psalm | other |
| cold_run_song_charge_nebo.py | song_i_am_he_declared | sing_aloud_o_nations_of_his_people_he_avenges_the_blood_of_his_servants_and_makes_expiation_for_the_land_of_his_people | dependent | the land atones (32:43) | land | other |
| cold_run_song_charge_nebo.py | song_spoken_by_moses_and_hoshea | he_and_hoshea_the_son_of_nun | dependent | the old name kept (32:44) | old | other |
| cold_run_song_charge_nebo.py | set_your_heart_no_empty_matter_declared | that_you_may_command_your_children_to_observe_to_do_all_the_words_of_this_law | dependent | 31:12's children (32:46) | 31:12's | other |
| cold_run_song_charge_nebo.py | nebo_summons_die_as_aaron | the_lord_spoke_to_moses_that_selfsame_day | relation | the selfsame day — 19b's marker's day; no marker (32:48) | selfsame | other |
| cold_run_song_charge_nebo.py | meribah_trespass_not_go_there_declared | because_you_did_not_sanctify_me_in_the_midst_of_the_children_of_israel | dependent | the sentence's own words (32:51) | sentence's | other |
| cold_run_vayikra5.py | sworn_denial_admitted | owner | relation | the‑robbed | robbed | other |
| cold_run_vows.py | vow_restrained | husband | relation | the‑husband‑well‑done | husband | relation |
| cold_run_vows.py | vow_restrained | husband | relation | the‑husband‑after | husband | relation |
| cold_run_yovel.py | land_sown | owner | relation | the‑farmer | farmer | other |
| cold_run_yovel.py | land_sown | owner | relation | the‑farmer | farmer | other |
| cold_run_yovel.py | land_sown | owner | relation | the‑plower | plower | other |
| cold_run_yovel.py | brother_grew_poor | kinsman | relation | the‑kinsman | kinsman | relation |
| cold_run_yovel.py | silver_lent | lender | relation | the‑lender | lender | relation |
| cold_run_yovel.py | silver_lent | lender | relation | the‑lender‑abroad | lender | relation |
| cold_run_yovel.py | brother_sold_as_slave | slave | dependent | the‑brother‑sold | brother | other |
| cold_run_yovel.py | brother_sold_as_slave | master | relation | the‑master | master | relation |
| cold_run_yovel.py | brother_sold_as_slave | slave | dependent | the‑sold‑to‑a‑gentile | sold | other |
| cold_run_yovel.py | brother_sold_as_slave | master | relation | the‑gentile‑master | gentile | other |
| cold_run_yovel.py | brother_sold_as_slave | slave | dependent | the‑redeemed‑slave | redeemed | other |
| cold_run_yovel.py | brother_sold_as_slave | master | relation | the‑master | master | relation |
| cold_run_yovel.py | field_consecrated | owner | relation | the‑sanctifier | sanctifier | other |
| cold_run_yovel.py | field_consecrated | owner | relation | the‑redeeming‑sanctifier | redeeming | other |
| cold_run_yovel.py | field_consecrated | owner | relation | the‑buyer‑sanctifier | buyer | other |
| cold_run_yovel.py | field_consecrated | owner | relation | the‑sanctifier‑sold‑out | sanctifier | other |
| cold_run_yovel.py | field_consecrated | owner | relation | the‑father‑sanctifier | father | relation |
| cold_run_yovel.py | field_consecrated | owner | relation | the‑sanctifier‑priest‑redeemed | sanctifier | other |
| cold_run_yovel.py | field_consecrated | owner | relation | the‑sanctifier‑redeeming‑back | sanctifier | other |
| cold_run_yovel.py | consecrated_redeemed | redeemer | relation | the‑redeeming‑sanctifier | redeeming | other |
| cold_run_yovel.py | consecrated_redeemed | redeemer | relation | the‑house‑redeemer | house | other |
| cold_run_yovel.py | acquire_hebrew_slave | slave | dependent | the‑exodus‑slave | exodus | other |
| cold_run_yovel.py | acquire_hebrew_slave | master | relation | the‑master | master | relation |
| cold_run_yovel.py | land_sown | owner | relation | the‑farmer | farmer | other |
| cold_run_yovel.py | field_consecrated | owner | relation | the‑sanctifier‑c | sanctifier | other |
| cold_run_zelophehad.py | daughters_approached | decedent | dependent | zelophehad | zelophehad | other |
| cold_run_zelophehad.py | daughters_married | husbands | relation | sons_of_their_uncles | sons | dependent |
| cold_run_zelophehad.py | estate_divided | firstborn | dependent | the‑firstborn | firstborn | dependent |
| cold_run_zelophehad.py | estate_divided | firstborn | dependent | the‑firstborn | firstborn | dependent |
| cold_run_zelophehad.py | levirate_claimed | widow | dependent | a‑widow | widow | dependent |
| cold_run_zelophehad.py | levirate_claimed | widow | dependent | a‑widow | widow | dependent |
| cold_run_zelophehad.py | levirate_claimed | levir | relation | the‑levir | levir | relation |
| world_engine.py | acquire_hebrew_slave | slave | dependent | the‑slave | slave | dependent |
| world_engine.py | acquire_hebrew_slave | master | relation | the‑master | master | relation |
| world_engine.py | ox_gores | ox | dependent | the‑ox | ox | dependent |
| world_engine.py | ox_gores | owner | relation | the‑owner | owner | relation |
| world_engine.py | ox_gores | victim | dependent | neighbor-4 | neighbor | other |
| world_engine.py | bailment_claim | owner | relation | depositor | depositor | other |
| world_engine.py | bailment_claim | owner | relation | depositor | depositor | other |
| world_engine.py | sworn_denial_admitted | owner | relation | the‑robbed | robbed | other |
| world_engine.py | acquire_hebrew_slave | slave | dependent | the‑pierced | pierced | other |
| world_engine.py | acquire_hebrew_slave | master | relation | the‑master | master | relation |
| world_engine.py | slave_pierced | slave | dependent | the‑pierced | pierced | other |
| world_engine.py | ox_gores | ox | dependent | the‑ox | ox | dependent |
| world_engine.py | ox_gores | owner | relation | the‑owner | owner | relation |

## D. The text — the standing formulas and their verses

| formula — Hebrew ("English") | what it settles | Genesis | Exodus | Leviticus | Numbers | Deuteronomy | Torah verses |
|---|---|---|---|---|---|---|---|
| לַאדֹנָיו ("to his master") | the slave's claim is paid to the master (Exodus 21:32) | 0 | 1 | 0 | 0 | 0 | 1 |
| בַּעַל הָאִשָּׁה ("the woman's husband") | the husband sets the fine for the hurt wife (Exodus 21:22) | 0 | 1 | 0 | 0 | 0 | 1 |
| לַאֲבִי הַנַּעֲרָה / אָבִיהָ ("to the girl's father / her father") | the daughter's bride‑price and her vows are the father's (Exodus 22:16; Deuteronomy 22:29; Numbers 30) | 5 | 1 | 2 | 5 | 4 | 17 |
| אִישָׁהּ ("her husband") | the wife's vows stand or fall by her husband (Numbers 30) | 1 | 0 | 0 | 9 | 1 | 11 |
| בְּעָלָיו / לִבְעָלָיו ("its owner / to its owner") | the animal's or pit's owner answers and is paid (Exodus 21:28-36, 22:10-14) | 0 | 7 | 0 | 0 | 0 | 7 |
| גֹּאֵל / גֹּאֲלוֹ ("redeemer / his redeemer (the kinsman)") | the kinsman stands for the sold man or field, and receives restitution for the dead (Leviticus 25; Numbers 5:8; 35) | 0 | 0 | 5 | 6 | 2 | 13 |
| יְבָמָהּ / יְבִמְתּוֹ ("her husband's brother / his brother's wife") | the levir stands for the dead brother (Deuteronomy 25:5-10) | 0 | 0 | 0 | 0 | 3 | 3 |
| אֵין לָאִישׁ גֹּאֵל ("the man has no redeemer") | the fallback when no kinsman stands: the restitution goes to the LORD, to the priest (Numbers 5:8) | 0 | 0 | 0 | 1 | 0 | 1 |

### D1. The first verses of each formula, Hebrew first (each word glossed), then the shelf's English

- לַאדֹנָיו ("to his master") — **Exodus 21:32** — אִם("if") עֶבֶד("a servant") יִגַּח("to butt with t") הַ/שּׁוֹר("the a bullock") אוֹ("desire") אָמָה("a maidservant ") כֶּסֶף("silver") שְׁלֹשִׁים("thirty") שְׁקָלִים("probably a wei") יִתֵּן("give") לַ/אדֹנָי/ו("to sovereign his/him") וְ/הַ/שּׁוֹר("and the a bullock") יִסָּקֵל("to be weighty")  
  *If the ox gore a bondman or a bondwoman, he shall give unto their master thirty shekels of silver, and the ox shall be stoned.*
- בַּעַל הָאִשָּׁה ("the woman's husband") — **Exodus 21:22** — וְ/כִי("and for/when") יִנָּצוּ("to go forth") אֲנָשִׁים("man") וְ/נָגְפוּ("and to push") אִשָּׁה("woman") הָרָה("pregnant") וְ/יָצְאוּ("and go out") יְלָדֶי/הָ("something born her") וְ/לֹא("and not") יִהְיֶה("be") אָסוֹן("hurt") עָנוֹשׁ("to urge") יֵעָנֵשׁ("to urge") כַּ/אֲשֶׁר("as which") יָשִׁית("to place") עָלָי/ו("on his/him") בַּעַל("a master") הָ/אִשָּׁה("the woman") וְ/נָתַן("and give") בִּ/פְלִלִים("in a magistrate")  
  *And if men strive together, and hurt a woman with child, so that her fruit depart, and yet no harm follow, he shall be surely fined, according as the woman's husband shall lay upon him; and he shall pay as the judges determine.*
- לַאֲבִי הַנַּעֲרָה / אָבִיהָ ("to the girl's father / her father") — **Genesis 19:33** — וַ/תַּשְׁקֶיןָ("and to quaff") אֶת("[object]") אֲבִי/הֶן("father their/them") יַיִן("wine") בַּ/לַּיְלָה("in a twist") הוּא("he/it") וַ/תָּבֹא("and come") הַ/בְּכִירָה("the the eldest dau") וַ/תִּשְׁכַּב("and to lie down") אֶת("nearness") אָבִי/הָ("father her") וְ/לֹא("and not") יָדַע("know") בְּ/שִׁכְבָ/הּ("in to lie down her") וּ/בְ/קוּמָ/הּ("and in to rise her")  
  *And they made their father drink wine that night. And the first‑born went in, and lay with her father; and he knew not when she lay down, nor when she arose.*
- לַאֲבִי הַנַּעֲרָה / אָבִיהָ ("to the girl's father / her father") — **Genesis 29:12** — וַ/יַּגֵּד("and to front") יַעֲקֹב("Jaakob") לְ/רָחֵל("to Rachel") כִּי("for/when") אֲחִי("brother") אָבִי/הָ("father her") הוּא("he/it") וְ/כִי("and for/when") בֶן("son") רִבְקָה("Ribkah") הוּא("he/it") וַ/תָּרָץ("and to run") וַ/תַּגֵּד("and to front") לְ/אָבִי/הָ("to father her")  
  *And Jacob told Rachel that he was her father's brother, and that he was Rebekah's son; and she ran and told her father.*
- לַאֲבִי הַנַּעֲרָה / אָבִיהָ ("to the girl's father / her father") — **Genesis 31:35** — וַ/תֹּאמֶר("and say") אֶל("to") אָבִי/הָ("father her") אַל("not") יִחַר("to glow or gro") בְּ/עֵינֵי("in eye") אֲדֹנִ/י("sovereign my/me") כִּי("for/when") לוֹא("not") אוּכַל("to be able") לָ/קוּם("to to rise") מִ/פָּנֶי/ךָ("from face your/you") כִּי("for/when") דֶרֶךְ("a road") נָשִׁים("woman") לִ/י("? my/me") וַ/יְחַפֵּשׂ("and to seek") וְ/לֹא("and not") מָצָא("to come forth ") אֶת("[object]") הַ/תְּרָפִים("the Teraphim")  
  *And she said to her father: ‘Let not my lord be angry that I cannot rise up before thee; for the manner of women is upon me.' And he searched, but found not the teraphim.*
- אִישָׁהּ ("her husband") — **Genesis 16:3** — וַ/תִּקַּח("and take") שָׂרַי("Sarai") אֵשֶׁת("woman") אַבְרָם("Abram") אֶת("[object]") הָגָר("Hagar") הַ/מִּצְרִית("the a Mitsrite") שִׁפְחָתָ/הּ("a female slave her") מִ/קֵּץ("from an extremity") עֶשֶׂר("ten") שָׁנִים("year") לְ/שֶׁבֶת("to to sit down") אַבְרָם("Abram") בְּ/אֶרֶץ("in land") כְּנָעַן("Kenaan") וַ/תִּתֵּן("and give") אֹתָ/הּ("[object] her") לְ/אַבְרָם("to Abram") אִישָׁ/הּ("man her") ל/וֹ("? his/him") לְ/אִשָּׁה("to woman")  
  *And Sarai Abram's wife took Hagar the Egyptian, her handmaid, after Abram had dwelt ten years in the land of Canaan, and gave her to Abram her husband to be his wife.*
- אִישָׁהּ ("her husband") — **Numbers 5:13** — וְ/שָׁכַב("and to lie down") אִישׁ("man") אֹתָ/הּ("[object] her") שִׁכְבַת("a lying down") זֶרַע("seed") וְ/נֶעְלַם("and to veil from s") מֵ/עֵינֵי("from eye") אִישָׁ/הּ("man her") וְ/נִסְתְּרָה("and to hide") וְ/הִיא("and he/it") נִטְמָאָה("to be foul") וְ/עֵד("and concretely") אֵין("a non‑entity") בָּ/הּ("? her") וְ/הִוא("and he/it") לֹא("not") נִתְפָּשָׂה("to manipulate")  
  *and a man lie with her carnally, and it be hid from the eyes of her husband, she being defiled secretly, and there be no witness against her, neither she be taken in the act;*
- אִישָׁהּ ("her husband") — **Numbers 5:29** — זֹאת("this") תּוֹרַת("law") הַ/קְּנָאֹת("the jealousy or en") אֲשֶׁר("which") תִּשְׂטֶה("to deviate fro") אִשָּׁה("woman") תַּחַת("the bottom") אִישָׁ/הּ("man her") וְ/נִטְמָאָה("and to be foul")  
  *This is the law of jealousy, when a wife, being under her husband, goeth aside, and is defiled;*
- בְּעָלָיו / לִבְעָלָיו ("its owner / to its owner") — **Exodus 21:29** — וְ/אִם("and if") שׁוֹר("a bullock") נַגָּח("butting") הוּא("he/it") מִ/תְּמֹל("from ago") שִׁלְשֹׁם("trebly") וְ/הוּעַד("and to duplicate o") בִּ/בְעָלָי/ו("in a master his/him") וְ/לֹא("and not") יִשְׁמְרֶ/נּוּ("to hedge about his/him") וְ/הֵמִית("and to die") אִישׁ("man") אוֹ("desire") אִשָּׁה("woman") הַ/שּׁוֹר("the a bullock") יִסָּקֵל("to be weighty") וְ/גַם("and also") בְּעָלָי/ו("a master his/him") יוּמָת("to die")  
  *But if the ox was wont to gore in time past, and warning hath been given to its owner, and he hath not kept it in, but it hath killed a man or a woman; the ox shall be stoned, and its owner also shall be put to death.*
- בְּעָלָיו / לִבְעָלָיו ("its owner / to its owner") — **Exodus 21:34** — בַּעַל("a master") הַ/בּוֹר("the a pit hole") יְשַׁלֵּם("to be safe") כֶּסֶף("silver") יָשִׁיב("to turn back") לִ/בְעָלָי/ו("to a master his/him") וְ/הַ/מֵּת("and the to die") יִהְיֶה("be") לּ/וֹ("? his/him")  
  *the owner of the pit shall make it good; he shall give money unto the owner of them, and the dead beast shall be his.*
- בְּעָלָיו / לִבְעָלָיו ("its owner / to its owner") — **Exodus 21:36** — אוֹ("desire") נוֹדַע("know") כִּי("for/when") שׁוֹר("a bullock") נַגָּח("butting") הוּא("he/it") מִ/תְּמוֹל("from ago") שִׁלְשֹׁם("trebly") וְ/לֹא("and not") יִשְׁמְרֶ/נּוּ("to hedge about his/him") בְּעָלָי/ו("a master his/him") שַׁלֵּם("to be safe") יְשַׁלֵּם("to be safe") שׁוֹר("a bullock") תַּחַת("the bottom") הַ/שּׁוֹר("the a bullock") וְ/הַ/מֵּת("and the to die") יִהְיֶה("be") לּ/וֹ("? his/him")  
  *Or if it be known that the ox was wont to gore in time past, and its owner hath not kept it in; he shall surely pay ox for ox, and the dead beast shall be his own.*
- גֹּאֵל / גֹּאֲלוֹ ("redeemer / his redeemer (the kinsman)") — **Leviticus 25:25** — כִּי("for/when") יָמוּךְ("to become thin") אָחִי/ךָ("brother your/you") וּ/מָכַר("and to sell") מֵ/אֲחֻזָּת/וֹ("from something seiz his/him") וּ/בָא("and come") גֹאֲל/וֹ("to be the next his/him") הַ/קָּרֹב("the near") אֵלָי/ו("to his/him") וְ/גָאַל("and to be the next") אֵת("[object]") מִמְכַּר("merchandise") אָחִי/ו("brother his/him")  
  *If thy brother be waxen poor, and sell some of his possession, then shall his kinsman that is next unto him come, and shall redeem that which his brother hath sold.*
- גֹּאֵל / גֹּאֲלוֹ ("redeemer / his redeemer (the kinsman)") — **Leviticus 25:26** — וְ/אִישׁ("and man") כִּי("for/when") לֹא("not") יִהְיֶה("be") לּ/וֹ("? his/him") גֹּאֵל("to be the next") וְ/הִשִּׂיגָה("and to reach") יָד/וֹ("hand his/him") וּ/מָצָא("and to come forth ") כְּ/דֵי("as enough") גְאֻלָּת/וֹ("redemption his/him")  
  *And if a man have no one to redeem it, and he be waxen rich and find sufficient means to redeem it;*
- גֹּאֵל / גֹּאֲלוֹ ("redeemer / his redeemer (the kinsman)") — **Leviticus 27:13** — וְ/אִם("and if") גָּאֹל("to be the next") יִגְאָלֶ/נָּה("to be the next her") וְ/יָסַף("and to add or augm") חֲמִישִׁת/וֹ("fifth his/him") עַל("on") עֶרְכֶּ/ךָ("a pile your/you")  
  *But if he will indeed redeem it, then he shall add the fifth part thereof unto thy valuation.*
- יְבָמָהּ / יְבִמְתּוֹ ("her husband's brother / his brother's wife") — **Deuteronomy 25:5** — כִּי("for/when") יֵשְׁבוּ("to sit down") אַחִים("brother") יַחְדָּו("a unit") וּ/מֵת("and to die") אַחַד("one") מֵ/הֶם("? their/them") וּ/בֵן("and son") אֵין("a non‑entity") ל/וֹ("? his/him") לֹא("not") תִהְיֶה("be") אֵשֶׁת("woman") הַ/מֵּת("the to die") הַ/חוּצָ/ה("the separate by aw (directional)") לְ/אִישׁ("to man") זָר("to turn aside") יְבָמָ/הּ("a brotherin‑la her") יָבֹא("come") עָלֶי/הָ("on her") וּ/לְקָחָ/הּ("and take her") ל/וֹ("? his/him") לְ/אִשָּׁה("to woman") וְ/יִבְּמָ/הּ("and to marry a her")  
  *If brethren dwell together, and one of them die, and have no child, the wife of the dead shall not be married abroad unto one not of his kin; her husband's brother shall go in unto her, and take her to him to wife, and perform the duty of a husband's brother unto her.*
- יְבָמָהּ / יְבִמְתּוֹ ("her husband's brother / his brother's wife") — **Deuteronomy 25:7** — וְ/אִם("and if") לֹא("not") יַחְפֹּץ("to incline to") הָ/אִישׁ("the man") לָ/קַחַת("to take") אֶת("[object]") יְבִמְתּ/וֹ("a sister‑in‑la his/him") וְ/עָלְתָה("and to ascend") יְבִמְתּ/וֹ("a sister‑in‑la his/him") הַ/שַּׁעְרָ/ה("the an opening (directional)") אֶל("to") הַ/זְּקֵנִים("the old") וְ/אָמְרָה("and say") מֵאֵין("to refuse") יְבָמִ/י("a brotherin‑la my/me") לְ/הָקִים("to to rise") לְ/אָחִי/ו("to brother his/him") שֵׁם("name") בְּ/יִשְׂרָאֵל("in Israel") לֹא("not") אָבָה("to breathe aft") יַבְּמִ/י("to marry a my/me")  
  *And if the man like not to take his brother's wife, then his brother's wife shall go up to the gate unto the elders, and say: ‘My husband's brother refuseth to raise up unto his brother a name in Israel; he will not perform the duty of a husband's brother unto me.'*
- יְבָמָהּ / יְבִמְתּוֹ ("her husband's brother / his brother's wife") — **Deuteronomy 25:9** — וְ/נִגְּשָׁה("and to be or come") יְבִמְתּ/וֹ("a sister‑in‑la his/him") אֵלָי/ו("to his/him") לְ/עֵינֵי("to eye") הַ/זְּקֵנִים("the old") וְ/חָלְצָה("and to pull off") נַעֲל/וֹ("a sandal tongu his/him") מֵ/עַל("from on") רַגְל/וֹ("a foot his/him") וְ/יָרְקָה("and to spit") בְּ/פָנָי/ו("in face his/him") וְ/עָנְתָה("and to eye or") וְ/אָמְרָה("and say") כָּכָה("just so") יֵעָשֶׂה("do/make") לָ/אִישׁ("to man") אֲשֶׁר("which") לֹא("not") יִבְנֶה("to build") אֶת("[object]") בֵּית("house") אָחִי/ו("brother his/him")  
  *then shall his brother's wife draw nigh unto him in the presence of the elders, and loose his shoe from off his foot, and spit in his face; and she shall answer and say: ‘So shall it be done unto the man that doth not build up his brother's house.'*
- אֵין לָאִישׁ גֹּאֵל ("the man has no redeemer") — **Numbers 5:8** — וְ/אִם("and if") אֵין("a non‑entity") לָ/אִישׁ("to man") גֹּאֵל("to be the next") לְ/הָשִׁיב("to to turn back") הָ/אָשָׁם("the guilt") אֵלָי/ו("to his/him") הָ/אָשָׁם("the guilt") הַ/מּוּשָׁב("the to turn back") לַ/יהוָה("to the LORD") לַ/כֹּהֵן("to literally one ") מִ/לְּ/בַד("from to separation") אֵיל("strength") הַ/כִּפֻּרִים("the expiation") אֲשֶׁר("which") יְכַפֶּר("to cover") בּ/וֹ("? his/him") עָלָי/ו("on his/him")  
  *But if the man have no kinsman to whom restitution may be made for the guilt, the restitution for guilt which is made shall be the LORD'S, even the priest's; besides the ram of the atonement, whereby atonement shall be made for him.*

## E. The shelf — candidate Mishnah rows found by word search (99)

These are rows whose Hebrew carries two or more of the standing words (slave, maidservant, his wife, her husband, his daughter, her father, his master, levir, redeemer, heir, minor, deaf-mute); only the Hebrew export of these tractates is on the shelf, so the row is named and its words listed, not quoted. They are CANDIDATES for the docket, not the docket: under the standing rules the docket is built at the sitting by the union rule and every row is read whole.

| tractate | row | standing words the row carries |
|---|---|---|
| Bava Kamma | Bava Kamma 4:4 | minor, deaf‑mute (no standing) |
| Bava Kamma | Bava Kamma 5:4 | maidservant, heir |
| Bava Kamma | Bava Kamma 5:6 | slave, minor, deaf‑mute (no standing) |
| Bava Kamma | Bava Kamma 6:2 | minor, deaf‑mute (no standing) |
| Bava Kamma | Bava Kamma 6:4 | his daughter, minor, deaf‑mute (no standing) |
| Bava Kamma | Bava Kamma 6:5 | slave, his daughter |
| Bava Kamma | Bava Kamma 8:4 | slave, minor, deaf‑mute (no standing) |
| Bava Kamma | Bava Kamma 10:2 | his daughter, minor |
| Ketubot | Ketubot 1:2 | maidservant, his daughter |
| Ketubot | Ketubot 1:4 | maidservant, his daughter |
| Ketubot | Ketubot 2:9 | slave, maidservant, her husband, his daughter |
| Ketubot | Ketubot 3:1 | maidservant, his wife |
| Ketubot | Ketubot 3:2 | maidservant, his wife, his daughter |
| Ketubot | Ketubot 3:9 | slave, his daughter |
| Ketubot | Ketubot 4:2 | his daughter, her father |
| Ketubot | Ketubot 4:6 | his daughter, her father, heir |
| Ketubot | Ketubot 5:5 | maidservant, his wife, her husband |
| Ketubot | Ketubot 5:6 | his wife, his daughter |
| Ketubot | Ketubot 5:7 | his wife, her husband |
| Ketubot | Ketubot 6:5 | his daughter, her father |
| Ketubot | Ketubot 7:4 | his wife, her father |
| Ketubot | Ketubot 8:5 | slave, his wife, her father |
| Ketubot | Ketubot 8:6 | levir, heir |
| Ketubot | Ketubot 8:7 | his wife, her husband |
| Ketubot | Ketubot 9:1 | his wife, his daughter, heir |
| Ketubot | Ketubot 9:6 | her husband, her father, heir |
| Ketubot | Ketubot 9:8 | slave, heir |
| Ketubot | Ketubot 9:9 | his wife, minor |
| Ketubot | Ketubot 12:3 | her husband, her father, heir |
| Ketubot | Ketubot 12:4 | her husband, her father, heir |
| Nedarim | Nedarim 9:3 | his daughter, her father |
| Nedarim | Nedarim 10:1 | her husband, her father |
| Nedarim | Nedarim 10:3 | her husband, her father |
| Nedarim | Nedarim 11:5 | his wife, his daughter |
| Nedarim | Nedarim 11:10 | his daughter, her father |
| Yevamot | Yevamot 1:1 | his wife, his daughter |
| Yevamot | Yevamot 2:8 | maidservant, levir, minor |
| Yevamot | Yevamot 3:9 | his wife, levir |
| Yevamot | Yevamot 4:3 | levir, heir |
| Yevamot | Yevamot 4:4 | his wife, her husband |
| Yevamot | Yevamot 4:6 | levir, minor, deaf‑mute (no standing) |
| Yevamot | Yevamot 4:9 | his wife, levir |
| Yevamot | Yevamot 4:10 | his daughter, levir |
| Yevamot | Yevamot 6:5 | her husband, his daughter |
| Yevamot | Yevamot 7:4 | levir, deaf‑mute (no standing) |
| Yevamot | Yevamot 7:5 | slave, maidservant |
| Yevamot | Yevamot 8:5 | her husband, levir |
| Yevamot | Yevamot 10:1 | her husband, heir |
| Yevamot | Yevamot 11:3 | his master, levir |
| Yevamot | Yevamot 11:4 | his master, levir |
| Yevamot | Yevamot 11:6 | her husband, levir |
| Yevamot | Yevamot 12:4 | minor, deaf‑mute (no standing) |
| Yevamot | Yevamot 13:6 | her father, levir |
| Yevamot | Yevamot 13:7 | his wife, her husband, deaf‑mute (no standing) |
| Yevamot | Yevamot 13:9 | levir, deaf‑mute (no standing) |
| Yevamot | Yevamot 13:10 | levir, deaf‑mute (no standing) |
| Yevamot | Yevamot 13:12 | his daughter, levir, minor |
| Yevamot | Yevamot 14:2 | her father, deaf‑mute (no standing) |
| Yevamot | Yevamot 14:4 | his wife, deaf‑mute (no standing) |
| Yevamot | Yevamot 14:5 | his wife, deaf‑mute (no standing) |
| Yevamot | Yevamot 14:6 | his wife, deaf‑mute (no standing) |
| Yevamot | Yevamot 14:7 | levir, deaf‑mute (no standing) |
| Yevamot | Yevamot 14:8 | levir, deaf‑mute (no standing) |
| Yevamot | Yevamot 15:1 | her husband, levir |
| Yevamot | Yevamot 15:10 | his wife, her husband, levir |
| Yevamot | Yevamot 16:1 | her husband, levir |
| Yevamot | Yevamot 16:7 | slave, maidservant, his wife |
| Kiddushin | Kiddushin 1:2 | slave, master |
| Kiddushin | Kiddushin 3:12 | maidservant, his daughter |
| Kiddushin | Kiddushin 3:13 | slave, maidservant |
| Kiddushin | Kiddushin 4:7 | slave, his daughter |
| Kiddushin | Kiddushin 4:12 | his wife, his daughter |
| Bava Metzia | Bava Metzia 1:5 | slave, his wife, his daughter |
| Bava Metzia | Bava Metzia 7:6 | slave, his wife, his daughter |
| Bava Metzia | Bava Metzia 8:4 | slave, minor |
| Bava Metzia | Bava Metzia 9:13 | heir, deaf‑mute (no standing) |
| Bava Batra | Bava Batra 3:3 | his wife, her husband, his daughter |
| Bava Batra | Bava Batra 4:7 | slave, his daughter |
| Bava Batra | Bava Batra 5:1 | slave, his daughter |
| Bava Batra | Bava Batra 6:4 | his daughter, minor |
| Bava Batra | Bava Batra 8:1 | his wife, her husband |
| Bava Batra | Bava Batra 8:7 | her father, heir |
| Bava Batra | Bava Batra 9:5 | her husband, her father |
| Bava Batra | Bava Batra 9:9 | his wife, heir |
| Bava Batra | Bava Batra 10:3 | his wife, her husband |
| Bava Batra | Bava Batra 10:7 | slave, his wife, her husband, her father, minor |
| Bava Batra | Bava Batra 10:8 | slave, his daughter |
| Arakhin | Arakhin 1:1 | slave, minor, deaf‑mute (no standing) |
| Arakhin | Arakhin 6:1 | his wife, her husband |
| Arakhin | Arakhin 6:3 | his wife, deaf‑mute (no standing) |
| Arakhin | Arakhin 6:5 | slave, his wife |
| Arakhin | Arakhin 8:5 | slave, his daughter |
| Sotah | Sotah 3:8 | his daughter, her father |
| Sotah | Sotah 4:4 | her husband, minor |
| Sotah | Sotah 4:5 | her husband, deaf‑mute (no standing) |
| Sotah | Sotah 5:2 | his daughter, deaf‑mute (no standing) |
| Sotah | Sotah 6:2 | slave, maidservant, her husband |
| Sotah | Sotah 8:2 | his daughter, levir, heir |
| Sotah | Sotah 9:14 | his daughter, his master |

## F. What the census says

- The register names 2634 party slots on 1286 kinds; 123 of those slots are a dependent party and 108 a relation.

- The code assigns a counterparty 816 times; 40 of those copy a relation the typist supplied, 0 derive it from the world.

- 2 scene events put a relation token into a dependent slot: the hand-resolved standing this census set out to find (section C).

- The text states the standing rule in 8 formulas over 54 Torah verses (section D); the candidate rows on the shelf are in section E.

- The docket of a standing function, if opened: the kinds of A2 (a dependent with no relation typed), the assignments of B marked *typed: relation field*, the scenes of C to retype, the verses of D as the ink, the rows of E to read whole.


---
*Computed 2026-10-14 by `standing_census.py`.*

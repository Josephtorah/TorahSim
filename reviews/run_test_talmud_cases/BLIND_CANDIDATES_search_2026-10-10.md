# THE BLIND CANDIDATES — the wide search for any teacher anywhere (2026-10-10)

**The question (the owner, 2026-10-10):** "the ones blind, can we do a more extensive search to make sure they have no teaching anywhere?" The nine "blind" candidates are later-book episodes that the Babylonian Talmud never uses as a case of the Torah law the engine would apply (found by the candidate census of 2026-10-09; the first check, over 406 works outside the Babylonian Talmud, left nine blind). This note is the wider check.

**The answer in one paragraph.** On the shelf's own teachers — the two Talmuds, the Mishnah, the Tosefta and the midrash (the sermon collections on the verses), the tier the link law means by "a teacher" — the nine stay blind: no row anywhere on that tier reads the Torah law in question into any of the nine episodes. Four of the nine are taught as cases of exactly those Torah laws by the later verse commentators (Saadia Gaon and Ibn Ezra on Nehemiah 5; Ralbag, Rabbeinu Bahya and Malbim on Judges 11:2; Metzudat David and Malbim on 2 Samuel 12:6; Malbim on 2 Chronicles 24:21). Five are blind at every tier (Sheshan's daughters, Eleazar's daughters, Job's daughters, Achar's name, the man of the ban). Whether a commentator of the 10th to 19th century counts as a teacher under the link law is the owner's to rule; nothing here is a ruling.

## 1. What was searched

Two searches, both scripts in this folder, both run 2026-10-10.

**(a) The citation graph** (`links_scan.py`). The shelf holds Sefaria's whole link export, `Data/links0.csv` to `links8.csv`: every pair of passages that Sefaria's editors or its automatic citation finder have linked, 2,547,248 links, each with the two works and their categories. The scan took every link whose one side is any verse of the nine episodes (a verse, a verse range, or the whole chapter) and listed the other side by category. This reaches every work on Sefaria, on disk or not; where the work is on disk the linked passage was read.

**(b) The text search by names** (`wide_search.py`). Every Hebrew work on disk — the 5,234 works of `Data/sefaria_export/` (the Talmuds, the midrash, the codes and the commentaries on all of them) plus the 208 shelf files `Data/*_he.json` — 5,442 files, read whole with the vowel and accent marks stripped, searched for the episodes' names and distinctive phrases (Sheshan, Jarha, "the sons of Kish", "we are pledging", "fourfold", "Zechariah son of Jehoiada", "the man of My ban", and so on; the phrase list is in the script with its English). This is the net for a teacher who paraphrases without citing. Two phrases proved too broad and were set aside in the reading: יפתח ("Jephthah", also the verb "he will open") and ימימה ("Jemimah", also "from year to year").

**The tiers used in the reading (plain words).** Tier 1, the shelf's teachers: the Babylonian and the Jerusalem Talmud, the Mishnah, the Tosefta, and the midrash collections (Sifra, the two Sifrei, the two Mekhiltas, the Rabbah collections, Tanchuma, Pesikta, Seder Olam, Lekach Tov, Sekhel Tov and the rest) — the tier the link law names. Tier 2, the law codes (Mishneh Torah, the Tur, Shulchan Arukh, Sefer HaChinukh, Sefer Chasidim and their glosses). Tier 3, the verse commentaries and the Targums (the Aramaic translations: Targum Jonathan on the Prophets, the Targum of Chronicles) with Saadia Gaon, Rashi, Ibn Ezra, Radak, Ralbag, Rabbeinu Bahya, Abarbanel, Metzudat David, Malbim and Chomat Anakh. "Taught" below means: the passage reads a Torah law into the episode, or rules on the episode by a Torah law. "Mentioned" means the verse is quoted for something else (a word, a date, a story).

**Caveats.** The citation graph is Sefaria's linking as exported (July 2026); a work not on Sefaria is outside both searches. Linked works not on disk were counted, not read (Radak on 1 Chronicles 2:34 and 2:7, the Zohar rows, the Akeidat Yitzchak rows, the Ein Yaakov rows — the last are copies of Talmud rows already read). A teacher who neither cites the verse nor names the people could still slip past the second search.

## 2. The table

| Episode (the law the engine holds) | links / works | tier 1 (the shelf) | tier 2 (codes) | tier 3 (commentaries) | verdict |
|---|---|---|---|---|---|
| 1 Chronicles 2:34-35, Sheshan's daughters (Numbers 27:8, daughters inherit) | 17 / 12 | none on the verse | none | Rashi, Ralbag, Metzudat David, Malbim, the Targum — the slave freed and the Egyptian's bar, not the inheritance | BLIND for the inheritance at every tier |
| 1 Chronicles 23:22, Eleazar's daughters marry the sons of Kish (Numbers 36:6-9, the marriage bar) | 10 / 9 | none | none | Targum "their father's brother", Ralbag and Metzudat David "their relatives"; no law | BLIND at every tier |
| Nehemiah 5:1-13, fields pledged, interest, the release (Deuteronomy 15:2; 24:10; Exodus 22:24; Leviticus 25:36) | 187 / 43 | a word only (Ein Yaakov on Arakhin, 5:13) | Sefer Chasidim 926 — the captives' rule from 5:8 | Saadia Gaon: Deuteronomy 15:2 and 24:10; Ibn Ezra: Exodus 22:24 and the sabbatical year | BLIND on the shelf; TAUGHT by Saadia, Ibn Ezra, Sefer Chasidim |
| Judges 11:1-3, Jephthah shall not inherit (Numbers 27:8-11; 36:6-9) | 62 / 41 | 11:1 the harlot (Tanchuma); 11:3 the tithe-free land (Jerusalem Talmud Shevi'it 6:1) and the proverb (Bava Kamma 92b); nothing on 11:2 | none | Ralbag: the mother married out of her tribe, the exclusion a wrong; Rabbeinu Bahya: the heiress called "harlot", citing Targum Jonathan; Malbim: against the law, a concubine's son inherits | BLIND on the shelf for 11:2; TAUGHT by Ralbag, Rabbeinu Bahya, Malbim as a Numbers 27/36 case |
| Job 42:15, the daughters given inheritance among their brothers (Numbers 27:8) | 18 / 15 | the daughters' beauty dates Job (Bava Batra 15b, Jerusalem Talmud Sotah 5:8, Bereshit Rabbah 57:4); their names (Bava Batra 16b) | none | Rashi, Metzudat David: a gift for their importance and beauty; no law cited | BLIND as a law case at every tier |
| 1 Chronicles 2:7, Achar who trespassed in the devoted thing (the ban, Joshua 7) | 15 / 13 | a word note (Sekhel Tov) | none | Rashi, Ralbag: he is Achan, named for the trouble | BLIND at every tier (name identification only) |
| 2 Samuel 12:1-6, the ewe lamb, "fourfold" (Exodus 21:37, four sheep for a sheep) | 125 / 90 | David's four losses (Yoma 22b; Sifrei Devarim 26; Midrash Tehillim 3; Midrash Tannaim); the parable's figures (Sukkah 52b, Megillah 13a, Bava Batra 15a) | none | Metzudat David: "as written, four sheep for the sheep"; Malbim: the Torah's fixed law of theft and slaughter, the death sentence the king's law; Abarbanel the same | BLIND on the shelf; TAUGHT by Abarbanel, Metzudat David, Malbim as the Exodus 21:37 case |
| 2 Chronicles 24:20-22, Zechariah stoned in the court (the stoning protocol) | 32 / 23 | the seething blood (Gittin 57b, Sanhedrin 96b); the blood not covered as Leviticus 17:13 requires (Eikhah Rabbah); where in the court (Kohelet Rabbah 10:4); ingratitude (Mekhilta) | none | Malbim: no court judged him, and a king may execute only by the sword; Ralbag: killed for rebuking | BLIND for the stoning law on the shelf (the tradition calls it murder); TAUGHT by Malbim as an unlawful execution |
| 1 Kings 20:39-43, the man of My ban (Leviticus 27:29; Deuteronomy 20:16) | 93 / 47 | the story (Jerusalem Talmud Sanhedrin 10:4; Vayikra Rabbah 26:8; Eikhah Rabbah 1:41; Midrash Shmuel); the ransom figure for the half-shekel from 20:39 (Tanchuma Ki Tisa 11) | none (the fifteen "Halakhah" links are glosses citing the whole chapter for nothing in it) | Targum Jonathan and Radak: "My ban" = "liable to death"; Rashi: "the man of my war" | BLIND as a ban-law case at every tier |

## 3. The readings, with the Hebrew

Each quotation below is the passage as read on disk, marks stripped, the English beside each clause.

### 3.1 Sheshan — 1 Chronicles 2:34-35

The verse: וְלֹא הָיָה לְשֵׁשָׁן בָּנִים (and Sheshan had no sons) כִּי אִם בָּנוֹת (only daughters); וַיִּתֵּן שֵׁשָׁן אֶת בִּתּוֹ (and Sheshan gave his daughter) לְיַרְחָע עַבְדּוֹ לְאִשָּׁה (to Jarha his slave as a wife).

- The Targum of Chronicles on 2:35: ושחרר יתיה (and he freed him) ויהב ששן ית ברתיה לירחע עבדיה לאתו (and Sheshan gave his daughter to Jarha his slave as a wife) — the Targum adds the manumission.
- Rashi on 2:35: מכאן אמרו (from here they said) בתך בגרה שחרר עבדך ותנהו לה ("your daughter has matured — free your slave and give him to her", Pesachim 113a); ומכאן אמרו חכמים ביבמות ירושלמי (and from here the sages said in the Jerusalem Talmud) אל תאמן בגר עד חמשה עשר דורות ("trust no convert to the fifteenth generation", counted from Athai the Egyptian to Ishmael). The Pesachim row itself does not name Sheshan; Rashi makes the tie. The Jerusalem Talmud row was not found on disk by its phrase.
- Malbim on 2:34: ולא היה לששן בנים (he had no sons) ר"ל בעת שנתן בתו לירחע (that is, at the time he gave his daughter to Jarha) כי אח"כ היה לו בנים (for afterwards he had sons — 2:31, the sons of Sheshan: Ahlai). On 2:35: כי מה שנתנה לעבדו לא היה חטא (giving her to his slave was no sin) שממילא נשתחרר (for he was thereby freed) כדין שאם נתן לעבדו בת חורין יצא לחירות (by the law that one who gives his slave a free woman has set him free); רק שהיה מצרי (only, he was Egyptian) ואסור לבא בקהל (and forbidden to enter the congregation).
- Rashi, Ralbag and Metzudat David on 2:34 resolve the contradiction with 2:31 (Ahlai died childless; or Ahlai was a daughter).

Verdict: no one at any tier reads Numbers 27:8 (the daughters inherit) into the verse. A 19th-century commentator reads two other laws into 2:35 — the slave's freedom (Gittin 39b-40a's rule) and the Egyptian's bar (Deuteronomy 23:8-9).

### 3.2 Eleazar's daughters — 1 Chronicles 23:22

The verse: וַיָּמָת אֶלְעָזָר (and Eleazar died) וְלֹא הָיוּ לוֹ בָּנִים כִּי אִם בָּנוֹת (and he had no sons, only daughters) וַיִּשָּׂאוּם בְּנֵי קִישׁ אֲחֵיהֶם (and the sons of Kish their brothers took them).

- The Targum: ונסיבנון בני קיש (and the sons of Kish took them) אחא דאבוהון (their father's brother) — "their brothers" rendered as their cousins, which is exactly the marriage Numbers 36:11 records for Zelophehad's daughters, לִבְנֵי דֹדֵיהֶן (to their uncles' sons).
- Ralbag: אחיהם ר"ל קרוביהם ("their brothers" — that is, their relatives); Metzudat David the same; Malbim counts the watches.
- The text search found "the sons of Kish" in no Talmud, midrash or code; every shelf hit on וישאום ("and they carried them") is Leviticus 10:5, Nadab and Abihu carried out.

Verdict: blind at every tier. No one draws the marriage bar from the verse, though the Targum's rendering fits it.

### 3.3 Nehemiah 5:1-13

The verses: שְׂדֹתֵינוּ וּכְרָמֵינוּ וּבָתֵּינוּ (our fields, our vineyards and our houses) אֲנַחְנוּ עֹרְבִים (we are pledging — 5:3); מַשָּׁא אִישׁ בְּאָחִיו (a loan, each upon his brother) אַתֶּם נֹשִׁים (you are exacting — 5:7); נַעַזְבָה נָּא אֶת הַמַּשָּׁא הַזֶּה (let us leave off this loan — 5:10).

- Saadia Gaon on 5:10: נעזבה נא את המשא (let us leave off the loan) כדכת' שמוט כל בעל משה ידו (as it is written, "every creditor shall release what he has lent") וכת' לא יגוש את רעהו (and it is written, "he shall not exact of his neighbor" — Deuteronomy 15:2, the sabbatical release). On 5:7: משא (the word for "loan" in the verse) הלואה (is a loan) כמו כי תשה ברעך משאת מאומה (as in "when you lend your neighbor any manner of loan", Deuteronomy 24:10, the pledge law).
- Ibn Ezra on 5:5: אע"פ שאנו לוין מהם (although we borrow from them) כי הכתוב אמר לא תהיה לו כנשה (for Scripture said "you shall not be to him as a creditor", Exodus 22:24) והם כובשין בנותינו בחזקה (yet they seize our daughters by force). On 5:9: וזהו בשנת השמטה (and this was in the sabbatical year) על כן צעקו העם (therefore the people cried out).
- Sefer Chasidim 926: כתיב אנחנו קנינו את אחינו היהודים (it is written, "we have bought our brothers the Jews") הנמכרים לנכרים כדי בנו ("sold to the nations, as far as we could" — 5:8); מכאן אמרו (from here they said) אין פודין השבוים אלא בכדי דמיהם (captives are not ransomed for more than their worth — Mishnah Gittin 4:6's rule).
- Chomat Anakh on 5:12: כיון דכבר נתרצו (since they had already agreed) הו"ל כאומר לתת מתנה מרובה לעני (it is as one who says he will give a large gift to the poor) דנעשה נדר (which becomes a vow); ועוד דמחילה אינה צריכה קנין (moreover, a waiver needs no act of acquisition).
- Tier 1 has only a word: Ein Yaakov on Arakhin and Rashbam on Bava Batra 36b quote 5:13 for נערתי ("I shook out").

Verdict: blind on the shelf; taught by Saadia (10th century), Ibn Ezra (12th) and Sefer Chasidim (13th) as cases of Deuteronomy 15:2, Deuteronomy 24:10, Exodus 22:24 and the captives' rule.

### 3.4 Jephthah — Judges 11:1-3

The verse 11:2: לֹא תִנְחַל בְּבֵית אָבִינוּ (you shall not inherit in our father's house) כִּי בֶּן אִשָּׁה אַחֶרֶת אָתָּה (for you are the son of another woman).

- Tier 1 on 11:1 and 11:3 only. Tanchuma Ki Teitzei 3: והוא בן אשה זונה (he was the son of a harlot) רבן שמעון בן גמליאל אומר (Rabban Shimon ben Gamliel says) שהכניסה צרתה לביתה (she brought a rival wife into her house); ורבותינו אומרים זונה ודאי (and our rabbis say, an actual harlot). Jerusalem Talmud Shevi'it 6:1: ויברח יפתח מפני אחיו (Jephthah fled from his brothers) וישב בארץ טוב זו סוסיתא (and dwelt in the land of Tov — that is Susita); ולמה נקרא שמה טוב (and why is it called Tov, "good"?) שפטור מן המעשרות (because it is exempt from tithes) — a law read from 11:3, the tithe law, not the inheritance. Bava Kamma 92b: 11:3 for the proverb that a bird dwells with its kind.
- Ralbag on 11:1, whole: ופי' בו שכבר היה בן אשה שהיתה משבט אחר (the meaning: he was the son of a woman from another tribe) ולפי שלא נשאת לאחד מבני השבט קראה זונה (and because she had not married one of the tribe's sons it calls her "harlot") להיותה נוטה ממה שראוי (she turned from what was proper) להנשא לאחד ממשפחתה (to marry one of her family) כדי שלא תסוב נחלה ממטה למטה (so that the inheritance not pass from tribe to tribe); והנה נשא גלעד אשה אחרת משבטו (Gilead then took another wife, of his own tribe) והיו לו בנים ממנה (and had sons by her) ובני האשה ההיא סבבו על יד זקני גלעד (and that woman's sons worked through the elders of Gilead) שלא ינחל יפתח עמהם בבית אביהם (that Jephthah not inherit with them in their father's house); והיה זה עול (and this was a wrong) כי היה ראוי שירש עמהם (for it was proper that he inherit with them).
- Rabbeinu Bahya on Numbers 36:8: ומטעם זה היה המנהג בישראל בבת יורשת (for this reason the custom in Israel for an heiress daughter was) כשתעבור על זה ותרצה להנשא לשבט אחר (when she transgressed this and wished to marry into another tribe) שהיו קורין אותה זונה (that they called her "harlot") והיתה מפסדת נחלת בית אביה (and she lost her father's house's inheritance); וזהו שכתוב (and this is what is written) ויפתח הגלעדי היה גבור חיל והוא בן אשה זונה ("Jephthah the Gileadite was a mighty man, and he was the son of a harlot"); כי אמו של יפתח היתה בת יורשת נחלה (for Jephthah's mother was an heiress daughter) ונשאת לשבט אחר (who married into another tribe); כי אין הכוונה זונה ממש ח"ו (it does not mean a real harlot, heaven forbid) וכן תרגם יונתן (and so Targum Jonathan rendered).
- Malbim on 11:2: ויאמרו לו לא תנחל (they said to him, you shall not inherit) והיה זה שלא כדין (and this was against the law): א) כי בן פילגש יורש נחלה עם יתר הבנים (first, a concubine's son inherits with the other sons); ב) מה שגרשו את יפתח מן העיר (second, their driving Jephthah from the city) שזה חמס מבואר (is plain violence). On 11:3: ושזקני העיר לא עשו משפט (and the elders of the city did no justice).
- Radak on 11:1: בן פלגש גלעד היה (he was the son of Gilead's concubine); Metzudat David on 11:2: חסו על כבוד אביהם (they spared their father's honor) ולא זכרו שם זונה (and did not say "harlot").
- Chomat Anakh on 11:1 attributes the heiress reading to "the Tosefta"; no Tosefta row on disk carries it (the Tosefta and both Talmuds were searched for the phrase and the name).

Verdict: blind on the shelf for 11:2 itself; taught by Ralbag (14th century), Rabbeinu Bahya (about 1300, citing Targum Jonathan) and Malbim (19th) as a case of Numbers 27 and Numbers 36 — the mother an heiress who married out (the marriage bar), the exclusion unlawful (the inheritance ladder). These are the two cells of the engine's own law_zelophehad runner.

### 3.5 Job's daughters — Job 42:15

The verse: וְלֹא נִמְצָא נָשִׁים יָפוֹת כִּבְנוֹת אִיּוֹב בְּכָל הָאָרֶץ (and no women were found as fair as Job's daughters in all the land) וַיִּתֵּן לָהֶם אֲבִיהֶם נַחֲלָה בְּתוֹךְ אֲחֵיהֶם (and their father gave them an inheritance among their brothers).

- Tier 1: Bava Batra 15b:6, Jerusalem Talmud Sotah 5:8 and Bereshit Rabbah 57:4 quote the first half to date Job to the days of Ahasuerus (the generation that sought beautiful women); Bava Batra 16b reads the three names.
- Rashi: ויתן להם אביהם נחלה בתוך אחיהם ("and their father gave them an inheritance among their brothers") מתוך חשיבותן ויפין (because of their importance and beauty) נתן להם נחלה עם האחים (he gave them an inheritance with the brothers). Metzudat David: בעבור חשיבתן ויפיין (for their importance and beauty) נתן להן אביהם ירושת נחלה בתוך אחיהם (their father gave them a share of inheritance among their brothers).

Verdict: blind as a law case at every tier. The gift is read as a father's gift; no one cites Numbers 27:8 or the rule on a father's gift in his lifetime (Mishnah Bava Batra 8:5).

### 3.6 Achar — 1 Chronicles 2:7

The verse: וּבְנֵי כַּרְמִי עָכָר (and the sons of Carmi: Achar) עוֹכֵר יִשְׂרָאֵל (the troubler of Israel) אֲשֶׁר מָעַל בַּחֵרֶם (who trespassed in the devoted thing).

- Rashi: ולמה אני קורהו עכר (why do I call him Achar) והלא עכן שמו (when his name is Achan?) לפי שהוא עכר את ישראל (because he troubled Israel) שעבר על החרם (transgressing the ban) ונפלו על ידו שלשים וששה איש (and thirty-six men fell through him). Ralbag: הוא עכן הנזכר בספר יהושע (he is the Achan mentioned in the book of Joshua). Sekhel Tov's note is on the root "to trouble".

Verdict: blind at every tier; the verse is a name, and the law of the ban is taught at Joshua 7, which the pilot already ran.

### 3.7 The ewe lamb — 2 Samuel 12:1-6

The verse 12:6: וְאֶת הַכִּבְשָׂה יְשַׁלֵּם אַרְבַּעְתָּיִם (and the ewe lamb he shall repay fourfold) עֵקֶב אֲשֶׁר עָשָׂה אֶת הַדָּבָר הַזֶּה (because he did this thing) וְעַל אֲשֶׁר לֹא חָמָל (and because he had no pity).

- Tier 1: Yoma 22b:12: התם אפרעו מיניה (there he was made to pay) דכתיב ואת הכבשה ישלם ארבעתים (as it is written, "the ewe lamb he shall repay fourfold") ילד אמנון תמר ואבשלום (the child, Amnon, Tamar and Absalom). Sifrei Devarim 26: אף כל פרעניות שהיו באות על דוד היו מכפלות (so too every punishment that came on David was doubled); רבי חנינה אומר ארבעתים ששה עשר (Rabbi Chanina says: fourfold — sixteen). Midrash Tehillim 3: אתה ניאפת אחת (you committed adultery once) שש עשרה נואפות יהיו לך (sixteen adulteries shall be against you). The parable's figures: Sukkah 52b (the evil urge as traveler, guest, man), Megillah 13a (Esther "as a daughter"), Bava Batra 15a.
- Metzudat David on 12:6: ארבעתים. כמו שכתוב וארבע צאן תחת השה (fourfold — as it is written, "and four sheep for the sheep", Exodus 21:37); עקב וגו'. לזה ישלם כדין התורה (because of this — for this he pays by the Torah's law); ועל אשר לא חמל (and because he had no pity) ולכן חייב מיתה בחק משפט המלך (therefore he is liable to death by the king's law).
- Malbim on 12:5: שהשופטים לא ישפטו רק כפי התורה (the judges judge only by the Torah) ומשפט הגונב שה וטבחו חרוץ (and the law of one who steals a sheep and slaughters it is fixed) שישלם ארבע צאן תחת השה (that he pays four sheep for the sheep) אבל המלך ישפוט לפי השעה (but the king judges by the hour). On 12:6: וחוץ מזה חייב בתשלומי ארבעה (and besides this he owes fourfold payment) כפי משפט התורה הקבוע על הגניבה והטביחה (by the Torah's fixed law on theft and slaughter). Abarbanel on 12:5-6 reads the two penalties the same way.
- Rashi on 12:5: הגוזל את העני (one who robs the poor) כאלו נוטל את נפשו (is as one who takes his life — Proverbs 1:19).

Verdict: blind on the shelf (the verse is David's four losses there); taught by Abarbanel (15th century), Metzudat David (18th) and Malbim (19th) as the Exodus 21:37 case, with the death sentence placed under the king's law, not the Torah's.

### 3.8 Zechariah stoned — 2 Chronicles 24:20-22

The verse 24:21: וַיִּקְשְׁרוּ עָלָיו (and they conspired against him) וַיִּרְגְּמֻהוּ אֶבֶן בְּמִצְוַת הַמֶּלֶךְ (and stoned him with stone at the king's command) בַּחֲצַר בֵּית ה' (in the court of the house of the LORD).

- Tier 1: Gittin 57b and Sanhedrin 96b, the blood that seethed; Kohelet Rabbah 10:4: רבי יודן שאל את רבי אחא (Rabbi Yudan asked Rabbi Acha) היכן הרגו את זכריה (where did they kill Zechariah — in the women's court or the Israelites' court?); Eikhah Rabbah, opening 23: ויקשרו עליו וירגמהו אבן ("they conspired against him and stoned him") ולא נהגו בדמו (and they did not treat his blood) לא כדם הצבי ולא כדם האיל (even as the blood of a deer or a hart — Leviticus 17:13's covering of the blood, cited against the killers); the Mekhilta, Beshalach: ולא זכר יואש המלך החסד (Joash the king did not remember the kindness) אשר עשה יהוידע אביו עמו (that Jehoiada his father had done him — the ungrateful punished by the ungrateful).
- Malbim on 24:21: ויקשרו עליו. שלא הרגוהו דרך משפט על ידי הזקנים (they conspired — they did not kill him by way of judgment through the elders) רק דרך קשר (only by conspiracy); ולא ממשפטי המלוכה (nor under the king's law) כי רגמוהו אבן במצות המלך (for they stoned him at the king's command) והמלך לא היה לו רשות להרוג רק בסייף (and the king had no authority to kill except by the sword); ה] שהיה בחצר בית ה' ומקום קדוש (fifth, it was in the court of the LORD's house, a holy place). Ralbag: במצות המלך המיתו בחצר בית ה' (at the king's command they killed in the court of the LORD's house) זכריה הנביא בן יהוידע (Zechariah the prophet, son of Jehoiada) על שהיה מוכיח אותם (for rebuking them).

Verdict: blind on the shelf for the stoning protocol — the tradition classes the act as murder with seven sins and reads the blood under Leviticus 17:13; Malbim (19th century) rules it an unlawful execution on two counts: no court judged him, and a king executes only by the sword (Sanhedrin 49a's rule).

### 3.9 The man of My ban — 1 Kings 20:39-43

The verse 20:42: יַעַן שִׁלַּחְתָּ אֶת אִישׁ חֶרְמִי מִיָּד (because you let go the man of My ban from your hand) וְהָיְתָה נַפְשְׁךָ תַּחַת נַפְשׁוֹ (your life shall be for his life) וְעַמְּךָ תַּחַת עַמּוֹ (and your people for his people).

- Tier 1: Jerusalem Talmud Sanhedrin 10:4 retells the story; Vayikra Rabbah 26:8, Eikhah Rabbah 1:41, Midrash Shmuel and Tanchuma: הוי יודע כמה מצודות וחרמים פרשתי לו (know how many nets and snares I spread for him) עד שבא לידך (until he came into your hand — "My ban" read as "My net"). Tanchuma Ki Tisa 11 on 20:39: מצאנו שפדיון נפש אדם ככר כסף (we find that a person's ransom is a talent of silver) שנאמר והיה נפשך תחת נפשו (as it says, "your life for his life") או ככר כסף תשקול ("or you shall weigh out a talent of silver" — for the half-shekel of Exodus 30).
- Targum Jonathan: גברא דחייב קטול (the man liable to be killed). Radak on 20:42: ופירוש חרמי הריגתי (and "My ban" means "my killing") מן חרוב וחרם (from the root of "ban") זובח לאלהים יחרם ("he who sacrifices to gods shall be banned", Exodus 22:19) ר"ל שהיה חייב הרג (that is, he was liable to death) וכן תרגום יונתן (and so Targum Jonathan) — or "my net". Rashi: איש מלחמתי לשון חירום (the man of my war, from the word for wartime) and the midrash's nets. Chomat Anakh on 20:40: כן משפטך אתה חרצת ("so is your judgment, you have decided it") על דרך כן בנות צלפחד (on the model of "rightly do the daughters of Zelophehad speak", Numbers 27:7).
- The fifteen "Halakhah" links are glosses (Prisha, Drisha and others) whose whole-chapter citation of 1 Kings 20 concerns nothing in the chapter — noise in the graph.

Verdict: blind as a ban-law case at every tier. The Targum and Radak gloss "My ban" as "liable to death", a word reading; the one Torah law drawn from the passage is the ransom figure for the half-shekel.

## 4. What this means for the docket

1. **On the link law's own tier the nine stay blind.** No Talmud, Mishnah, Tosefta or midrash row anywhere reads the law in question into any of the nine. The 2026-10-09 verdict stands there.
2. **Four of the nine are taught at the commentary tier as cases of the very laws the engine holds.** Nehemiah 5 (the release, Deuteronomy 15:2; the loan, Deuteronomy 24:10; the creditor, Exodus 22:24); Judges 11:2 (the marriage bar, Numbers 36; the inheritance, Numbers 27); 2 Samuel 12:6 (four sheep for a sheep, Exodus 21:37); 2 Chronicles 24:21 (the court and the king's sword). Whether a commentator of the 10th to 19th century is "a teacher" under the link law (owner-ruled 2026-09-07: no link of our own unless a teacher taught it) is HIS TO RULE. If yes, these four move from blind to teacher-named and join the docket; if no, they stay hypotheses, graded apart.
3. **The citation graph is the docket census's index.** `Data/links*.csv` reaches every work on Sefaria in one pass, on disk or not; the text search by names is the second net. The 2026-10-09 census ran on the Babylonian Talmud's citations alone; the wide run should use the graph.
4. **"Cited" is not "taught".** Every one of the nine is cited somewhere; the reading decides. The commentary tier also shows the pattern the pilot found at Naboth: the later readers rule the episode's act unlawful (Jephthah's exclusion, Zechariah's stoning) — a run of these episodes is a run of the law against stories that break it.

## 5. Files

- `links_scan.py` — the citation-graph scan (reads `Data/links0-8.csv`; prints every link to the nine episodes by category, with the linked passage where on disk).
- `wide_search.py` — the text search by names over every Hebrew work on disk (the phrase list with its English inside).
- The two raw prints were left in the scratchpad (bare Hebrew by the thousand; the readings above are the record).

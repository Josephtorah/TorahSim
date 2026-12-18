# Seven more tests: a beginner's guide to Part 2 of the study

This is the second half of the study told for someone who has never seen the project. Part 1, finished on the fourth of October, tested five habits of a program against the text of the Torah. Part 2 began the next day, when the owner had the project's public website read against the study and asked what else could be tested. Six of the website's claims could be, and the owner added a seventh idea of his own. All seven were run in two days. Each chapter below takes one test, shows one example in full with the verses quoted, says in plain words how the counting was done, and gives the numbers at the end under "For the record." Every word that belongs to the project is explained in parentheses the first time it appears.

One rule governed all of it, and the owner made it sharper on the seventh. Every count was made from the Hebrew text itself: the dictionary number and grammar tag of each word, and the order of the words. The English edition on the shelf (the 1917 Jewish Publication Society translation for the five books) was used only to display what was counted. Where a judgment had to be made by hand, it was first made from the English print, and on the seventh of October every one of those judgments was re-made from the Hebrew, reading each word with its gloss. The last chapter tells what that re-reading changed. The verses below are quoted in English; each was read in the Hebrew first.

# Chapter 1. Where the seven came from

The project's website describes the Hebrew Bible as a simulation (a written world governed by rules, where a history unfolds as the rules are applied), and lists ten parts such a thing would need: a boot sequence, a clock, a registry of names, a world state, laws that fire by themselves, an event stream, mode flags, instrumentation, validation, and a boundary. Part 1 of the study had tested three of those parts. Six more could be tested in the text with the tools already on the shelf, and the owner asked that they be written down "in case we lose this thread."

The six were: time; the registry of names; whether law and story are written in different grammars; two more places where a law is given and then carried out; laws that wait for a phase; and the books after the Torah. While the time test was being discussed, the owner asked a question that became the seventh: does the law run first, and the story afterward? A program reads all its definitions before it starts, so a law stated in Leviticus could be in force in Genesis. That idea was tested too.

Each test has a verdict. "Supports" means the text behaves as a program would in the way claimed. "Against" means it does not. Several verdicts come with a narrowing or a qualification, and those are the interesting parts.

# Chapter 2. Time: counted in the text, sized somewhere else

A recipe says "two cups of flour" and never says how big a cup is. The cup is in the kitchen. A program is the same: its instructions carry the counts, and the sizes of the units live in a settings file. If the Torah is written that way, it should give dates and durations freely and never say how long a month or a year is.

Here is the habit in the text. Leviticus 23:15-16: "And ye shall count unto you from the morrow after the day of rest, from the day that ye brought the sheaf of the waving; seven weeks shall there be complete; even unto the morrow after the seventh week shall ye number fifty days." That is a timer written as law: a start event (the sheaf brought), a unit (days, grouped in weeks), a length (fifty), and what happens when it runs out (a new offering). Six verses of law do this.

Now ask how long a month is. Numbers 20:29: "they wept for Aaron thirty days." Deuteronomy 21:13 says a captive woman mourns "a full month," which in Hebrew is "a month of days," a word and not a number. No verse in the five books puts a number of days on a month or on a year. The only conversions the text states are between its own counting units: seven weeks are fifty days to the morrow, seven sevens of years are forty-nine, and "a day for a year."

The clock our program runs on needs settings that the text does not give, and the registry (the file where every setting is listed with where it came from) shows where they came from: the month of twenty-nine days and a half, the added month, the four new years, all from the tradition. The text gives the cycle; the tradition gives the clockwork.

There was one wrinkle. The flood's "hundred and fifty days" (Genesis 7:24) runs from the seventeenth of the second month to the seventeenth of the seventh (7:11, 8:4). Five months, 150 days. The text implies a thirty-day month. The tradition's month is twenty-nine and a half. Our program runs the tradition's, and its check on the flood diverges. That is the one place found where the text's implied size and the received size disagree, and it is held open.

For the record. Fifty verses place something on the calendar by year, month or day of the month; seven give all three, and they are the story's hinges (the flood begins, the waters dry, the tabernacle is raised, the census is commanded, the cloud lifts, Aaron dies, Moses begins his last speech). The root "count" appears twenty-five times as a verb, ten meaning count and thirteen meaning tell; seven are commands, six of them law. Genesis 5 states nine lives as a birth age, years after, and a total, and all nine sums hold; Noah's and Jacob's hold too. "At the end of" appears nine times and eight carry a number. The clock's registry holds 75 settings: 11 from the verse, 59 from the tradition, the rest derived or modeled. Our program keeps 173 dated anchors on its tape (the record of every event in the five books, one line each at its own day) and checks 361 stated facts against its clock; 343 match and 18 diverge, three of them the text against itself.

# Chapter 3. Names: a registry with aliases, not deletions

The website says that names in the Torah work like a registry: "called the light Day" is a permanent write, and when someone is renamed, the old name is retired in the very verse that renames him. The example given is Abram.

Genesis 17:5: "Neither shall thy name any more be called Abram, but thy name shall be Abraham." Before that verse the text says Abram forty-seven times. After it, never. The old name is gone from the Torah, and the Talmud (the tradition's recorded arguments about what the Torah means) makes calling him Abram a transgression.

Genesis 32:29, the same words: "Thy name shall be called no more Jacob, but Israel." The next verse, 32:30: "And Jacob asked him." Jacob is called Jacob ninety-seven more times in the Torah, and God Himself calls him "Jacob, Jacob" at Genesis 46:2. The same formula, the opposite outcome.

What the Torah does instead of deleting is keep a cross-reference. Twenty-three times it ties two names together: "En-mishpat, the same is Kadesh"; "Luz, the same is Beth-el"; "Esau, the same is Edom"; "Hermon, which the Sidonians call Sirion, and the Amorites call it Senir." Old and new are both kept and the reader is told which is which. That is how a program handles an identifier it cannot delete.

The Talmud noticed exactly this split. In Berakhot, the tractate on blessings, 13a: "shall no longer be called" is not absolute; for Jacob "the name Israel will be the primary name to which the name Jacob will be secondary, as the Torah continues to refer to him as Jacob." For Abram the command is general and binding. The passage was read whole from the shelf.

For the record. Eighty-two verses say "called the name"; sorted by hand, sixty-eight of them write a name (thirty-three children at birth, nineteen places, nine renamings, and the rest), thirty-four with the reason stated in the same verse. Sixteen more verses name without the word "name," so the writes are at least eighty-seven. Of nine renamings, four retire the old name (Abram, Sarai, Ben-oni, Kenath), three keep it (Jacob 97 later uses, Esau 63, Hoshea once), one is reversed (Joseph's Egyptian name is never used again while Joseph continues 111 times), and Luz survives twice inside the alias gloss. Seven of thirty names are used before the verse that gives them, Joshua eight times from Exodus 17 on. Verdict: supports the registry, against the retirement.

# Chapter 4. The owner's idea: the law loaded first

A program has two orders. There is the order the instructions are written in, and the order they run in. Most programs read all their definitions first and only then start the story from the top. If the Torah works that way, a law stated in Leviticus can be in force in Genesis, because the whole law was loaded before the story began. Part 1 had found forty things the story uses before the law defines them and called that the standing objection to the theory. Under the owner's idea those would not be errors of order at all.

The tradition taught the idea before we did. The Talmud, in Yoma 28b: "Abraham our Patriarch fulfilled the entire Torah before it was given." The old Midrash (the tradition's verse-by-verse readings) has the builder working from plans: "the Holy One looked in the Torah and created the world." So the idea stands as a taught reading, not a guess of ours. The test was to go back to the forty and ask, for every one that is an act in the story, whether the act matches the later law.

Here is the clean case. Genesis 38:8: "And Judah said unto Onan: Go in unto thy brother's wife, and perform the duty of a husband's brother unto her, and raise up seed to thy brother." Deuteronomy 25:5-6, five books later: "her husband's brother shall go in unto her, and take her to him to wife ... that his name be not blotted out of Israel." The duty, the actor and the purpose are the law's, and in the Hebrew Judah uses the law's own technical verb for it. The story runs under a law it has not yet stated.

Here is the other kind. Genesis 29:28: Jacob marries Rachel while Leah lives. Leviticus 18:18: "thou shalt not take a woman to her sister, to be a rival to her ... in her lifetime." The story clashes with the later law and says nothing. The tradition's answer, from Nachmanides on that verse: Jacob "married them only outside the Land," and Rachel died on the way in. The law of the land binds in the land. A phase, not a breach.

That turned out to be the pattern. Every clash found sits on a line the tradition had already drawn: before the Torah was given, before the Tabernacle, outside the Land, the fathers against the sons. The Talmud even asks our question in our words about Noah's clean animals: "were there pure and impure species at that time?" So the owner's idea holds in the form the tradition gave it. The definitions are loaded first, but they switch on in phases, and which law is live when is itself part of the program.

For the record. Of the forty, twenty-one are not story uses at all (twelve are one law naming a term a later law defines, six are shared words with no act under them, one is a law citing the story as its reason, one a census row before its case, one a duplicate route). Nineteen are acts: ten conform, four conform in part, three clash, two cannot be told. Eight famous cases outside the forty were added: two conform, six clash, and three of the six the text itself condemns. The objection shrank from forty to five acts and six outside cases, all at phase lines. Verdict: supports in the phased form, against in the flat form.

# Chapter 5. Two grammars, one switch

The website says the Torah keeps story and law in two different grammars that never get confused. The test counted three kinds of verb in every verse: the storyteller's verb, "and then he did"; the command, "you shall" or "do not"; and the rule, "he shall." Every chapter was labeled by hand as law, story, or one of four other kinds, and the verbs alone were asked to call law or story.

Exodus 21:28: "And if an ox gore a man or a woman, that they die, the ox shall be surely stoned." No storyteller's verb. A condition and a rule. Exodus 21 has twenty-six such case verses and one bare command. Genesis 24, Rebekah at the well, has a hundred and eight storyteller's verbs in one chapter, and rules only in the speakers' mouths.

The verbs called every one of the sixty-one law chapters law. They called most story chapters story, and the ones they missed are instructive: Genesis 6 (God's instructions to Noah), Exodus 5 and 7 and 10 (Pharaoh bargaining with Moses), Numbers 14 (the spies' sentence). Every miss is a story chapter carried by talking. A command in Pharaoh's mouth wears the same grammar as a command at Sinai. So what the grammar really separates is narration from speech, and law is speech.

Where the two grammars meet in one verse, the text almost always marks the seam: "And the LORD spoke unto Moses, saying." The storyteller's verb is the frame, the law's verb is what is said, and the word "saying" is the switch.

The tradition's own map agrees. Maimonides' list of the 613 commandments cites a verse for each; of the 440 distinct verses it cites, 426 carry law grammar, and only two sit in story chapters.

For the record. Law chapters carry 0.6 storyteller's verbs per hundred words and 13.9 commands and rules; story chapters 9.5 and 4.6. The grammar called 61 of 61 law chapters law and 72 of 84 story chapters story. 574 verses of 5,853 carry both grammars; 496 of them hold a speech frame; the 78 without one are of known kinds (the law telling the story as its reason, case law narrating the deed, scripted recitals, and one story inside a law chapter). Case law against bare commands across the law chapters: 368 to 526, with Exodus 21 at 26 to 1 and the Decalogue at 3 to 12. These counts were corrected the same day after a slip in reading verbs that carry an attached pronoun; the verdict did not change. Verdict: supports, the claim narrowed.

# Chapter 6. The week and the manna: two receipt words

Part 1 had measured four runs where people carry out a law and found the stamp "as the LORD commanded Moses" on the steps that follow the law and missing on the steps that depart. The website names two more runs, and they are different: in these the world performs.

Genesis 1:6-8: "And God said: Let there be a firmament ... And God made the firmament ... and it was so ... And there was evening and there was morning, a second day." A demand, a doing, a receipt, a seal. What is missing is the approval. Every other working day says "and God saw that it was good"; the second does not. The Midrash noticed and gave three reasons, the plainest being that the waters' work was not finished until the third day, which is why the third day says "good" twice. The seventh day, likewise, has no evening-and-morning seal, the only day without one.

Exodus 16:26-27: "Six days ye shall gather it; but on the seventh day is the sabbath, in it there shall be none. And it came to pass on the seventh day, that there went out some of the people to gather, and they found none." The law said none; the world gave none. The people who went out are rebuked in the next verse.

Put the two runs beside Part 1's four and a rule appears. When people obey a law, the text writes "as the LORD commanded Moses." When the world obeys, the text writes "and it was so" or "and it came to pass." The world never gets the stamp, because the world never disobeys. Where people disobey inside a world-run, the text marks it by the consequence (the manna kept overnight breeds worms) and by rebuke ("how long refuse ye to keep My commandments").

Three things stand in Genesis 1:2 before any making: darkness, the deep, and the waters. None is ever created in the Torah; darkness is made only in Isaiah 45:7. They are the boot sequence's own forward references, and they were filed beside the forty of Part 1 and the seven names of chapter 3.

For the record. The week has eleven spoken demands; seven are answered in the receipt formula ("and it was so" six times, a formula found in no other verse of the Torah, and "and there was light" once), two living makings are answered "and God created," and the two blessings have no receipt in the chapter. Seven approvals, six seals. The manna has nine steps: the world performs four and conforms in all; people perform six, conform in four and depart in two, both marked; the one full stamp is on Aaron laying up the jar. Verdict: supports.

# Chapter 7. Laws that wait for a phase

The website says the Torah's rules switch on by era: cities of refuge after the conquest, and so on. The Torah does this in its own words, with a family of phrases.

Leviticus 23:10: "When ye are come into the land which I give unto you, and shall reap the harvest thereof, then ye shall bring the sheaf of the first-fruits of your harvest unto the priest." The law is stated at Sinai; its switch is the entry into the land. In forty years of wilderness no sheaf is brought, and none is expected.

The text also switches a law off. Leviticus 17 had bound every slaughter to the door of the tent. Deuteronomy 12:20-21: "When the LORD thy God shall enlarge thy border ... thou mayest kill of thy herd and of thy flock ... and thou shalt eat within thy gates." The Talmud gives the reason in Chullin 16b: in the wilderness they were near the Tabernacle; in the land they would be far from it.

The story honors the gates with two exceptions, both marked. The Passover is kept once in the wilderness, at Sinai in the second year, by a fresh direct command, and the Sifrei (the tradition's oldest commentary on Numbers) notes that in forty years this was the only one. Moses sets apart three cities of refuge east of the Jordan before the crossing, and the Mishnah (the tradition's table of decided cases) rules that no slayer was admitted to them until Joshua set apart the other three.

The tradition states the rule in general form, Mishnah Kiddushin 1:9: "Any mitzva that is dependent on the land applies only in Eretz Yisrael." And the Talmud's first attempt to define that class is the very phrase this test counted: a law "where it is written ... Coming to Eretz Yisrael."

For the record. Six phrases ("when you come into the land," "when the LORD brings you into the land," "when you cross the Jordan," "and you inherit it and dwell in it," "when the LORD enlarges your border," "when He gives you rest") stand at 59 verses; 28 of them open a law, seventeen in Deuteronomy, the book spoken at the border; the 28th, Deuteronomy 11:31, was added when every verse was re-read from the Hebrew. Two further markers class a law's standing in time: "a statute for ever" at 22 verses and "throughout your generations" at 28. Verdict: supports.

# Chapter 8. Beyond the Torah

The website says the later books apply the Torah's law "as it is written," and gives King Amaziah as the example. The test went through all nineteen books after the Torah for the phrases "as it is written" and "written in the law of Moses." One limit first: our shelf has an English edition of the five books only, so for the later books every citing verse was translated from the Hebrew for this report and is marked as a rendering.

2 Kings 14:6, of King Amaziah: "but the children of the murderers he did not put to death, as it is written in the book of the law of Moses, where the LORD commanded, saying: fathers shall not be put to death for children, nor children for fathers; each man shall die for his own sin." Deuteronomy 24:16: "The fathers shall not be put to death for the children, neither shall the children be put to death for the fathers; every man shall be put to death for his own sin." The later book names the earlier, quotes it word for word, and shows the king acting on it.

The stamp continues past the Torah. Joshua 11:15 states the whole chain in one sentence: "as the LORD commanded Moses His servant, so Moses commanded Joshua, and so Joshua did; he left nothing undone of all that the LORD commanded Moses."

And the later books keep a log of the law running or not running. 2 Kings 23:22: no such Passover had been kept "from the days of the judges." Nehemiah 8:17: the booths had not been made "from the days of Joshua son of Nun until that day," and that revival begins with the text found and read. At Hezekiah's Passover, 2 Chronicles 30:18 notes that many "ate the passover not as it is written," and the king prays for them. The text flags its own deviation.

For the record. Twenty-eight verses cite the law as written: sixteen "as it is written" and twelve "written in the law" or "the book." Every one points backward into the Torah, five quote the law's own words, twelve name a specific law, three the class of curses, seven the law whole, and one cites loosely (a wood offering the Torah does not have). Seventeen verses beyond the Torah say "as the LORD commanded" or "as Moses commanded"; twelve stamp a Torah command, ten of them in Joshua. The Torah is named as a document at 79 verses in nineteen books. Two shortfalls: the loose citation, and a second written authority for the Temple's order, "the writing of David." Verdict: supports.

# Chapter 9. The Hebrew-first review

On the seventh of October the owner asked whether the English edition had been used only for display. The honest answer was: for the counting, yes, always the Hebrew; but for the judgments made by hand in four of the tests, the English print had been read first and the Hebrew checked only for key words. That was backwards under his rule.

So a small tool was built that prints any verse as Hebrew with an English gloss on every word and the English edition only after, every test's printout was rewired to it, and every hand judgment was made again from the Hebrew: the eighty-two naming verses, the twenty-seven acts against the later law, the nine manna steps, the fifty-nine gate verses.

Almost everything held. One judgment changed: Deuteronomy 11:31, "for you are crossing the Jordan to possess the land ... and you shall keep all the statutes," which reads in English as Moses talking and in Hebrew as a gate, the widest one, opening the whole law code of chapters 12 to 26. Four notes sharpened on single Hebrew words the English had smoothed over: Abraham's second bird is a "nestling," not a "young pigeon"; Bilhah is the father's "concubine," where the law says "wife"; and the law against favoring the loved wife's son over the "hated" wife's firstborn uses the exact word Genesis uses for Leah, which puts Reuben's lost birthright on the law's own word.

For the record. Judgments re-made: 82 kinds of naming, 27 verdicts on acts, 9 manna steps, 59 gate sorts. Unchanged: 82, 27, 9, 58. Changed: one gate added. The lesson is written into the project's rules: every hand-sorted verse is printed Hebrew first, and the judgment is made from the Hebrew.

# Chapter 10. What Part 2 adds

Part 1 ended with five supports and one standing objection: forty things used before they were defined. Part 2 did three things to that picture.

It shrank the objection. Twenty-one of the forty were never story uses, fourteen of the nineteen that are conform to the later law, and the handful that clash all sit on phase lines the tradition had already drawn. The objection changed from "the text uses things before it defines them" to "the text runs under a law whose phases it marks only sometimes," and chapter 7 showed the marks.

It found two things the website does not say. The text keeps two receipt vocabularies, the stamp for human obedience and "and it was so" for the world's. And the grammar that separates law from story is really the grammar that separates speech from narration, with "saying" as the switch; law is speech.

And it corrected two of the website's sentences. Names are a registry with aliases, not with deletions; the retirement claim is true of Abram alone. And "they never confuse" holds at the chapter grain for law and at the verse grain where a speech frame stands, but dialogue-heavy story chapters cross the line.

For the program, two jobs are now owed and have their inputs. The clock should be checked against the text point by point, with the twenty-eight gates as the list of switches a general phase mechanism would read. And an English edition of the nineteen later books should be brought onto the shelf before any more of them is quoted.

The limit written down on the first day still stands. All of this shows structure. None of it shows intent. A text with these habits could be one careful author, a tradition of scribes, or something designed to be compiled, and counts cannot tell which. Chapter eleven, in the written edition only, says where the files are.

# Chapter 11. Where to look

Everything is in one folder of the repository, `reviews/designed_to_be_compiled_study/`. Start with `INDEX.md`, which lists every file in one line.

- `ADDITIONAL_STUDIES_2026-10-05.md` is the list of the seven tests with their verdicts.
- The seven reports: `SITTING_6_the_clock_2026-10-05.md`, `SITTING_7_the_name_registry_2026-10-06.md`, `SITTING_8_the_story_under_the_law_2026-10-06.md`, `SITTING_9_law_grammar_and_story_grammar_2026-10-06.md`, `SITTING_10_the_week_and_the_manna_2026-10-06.md`, `SITTING_11_laws_that_wait_for_a_phase_2026-10-06.md`, `SITTING_12_beyond_the_torah_2026-10-06.md`. Beside each sits its tables file and its print under `prints/`, from which every number was read.
- `HEBREW_FIRST_REVIEW_2026-10-07.md` is the review of chapter 9; `hebrew_first.py` is the tool.
- `STUDY_PLAN_designed_to_be_compiled_2026-10-02.md` holds the running log of every sitting.
- Part 1's write-ups: `SYNTHESIS_...`, `DETAILED_SYNTHESIS_...`, and `BEGINNERS_designed_to_be_compiled_2026-10-05.md`, each with an audio edition beside it.

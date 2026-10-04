# Leviticus as Compiled Code — a Tutorial Report

**Last updated:** 2026-10-01 · **Status:** complete (27 chapters, 20 runners scanned) · **Audience:** a general reader who has never seen the code.

This report walks through the book of Leviticus one chapter at a time and explains how each chapter exists inside the TorahSim world: what the chapter says, how the project turned it into running code, what that code does when the world runs, what it links to, and how the whole thing behaves like a computer system. Every statement here was taken from the code and its registries on the day of writing, not from memory. The files are named so a reader can open them.

A standing caution: this is an experimental model of the text, built to be tested against the tradition's own answer sheet. It is not a ruling on religious law and does not present itself as one.

---

## Part 1 — The machine in plain pictures

Before the chapters, the architecture. Six ideas carry everything.

**1. The tape.** The whole Torah, Genesis 1:1 to Deuteronomy 34:12, has been turned into one ordered list of events in verse order. The project calls it the tape. Each line on the tape is something the text says happened or was said: an act ("and Moses went up"), a speech ("and the LORD spoke"), or a case ("when a man brings an offering"). At the last count the tape carries 1,456 lines. Playing the tape from the top is how the world is built. Nothing is typed into the world by hand; it all comes from the lines.

**2. The clock and the markers.** The world has a clock counting days from creation. The text itself sets the date wherever it states one: "in the six hundredth year of Noah's life, in the second month, on the seventeenth day." Those dated statements are called markers. There are 173 of them. Between markers the clock walks forward by the text's own durations (forty days, seven days, thirty days). At the end of Deuteronomy the clock stands at Moses' last day, year 40 of the exodus, month 12, day 7.

**3. Entities and ledgers.** The people and institutions of the text are entities, 319 at the end of the Torah: Moses, Aaron, the people of Israel, the tent, the priesthood, the court, the land, and so on. Each entity has a ledger, an append-only list of entries written on it. One ledger is special and is called heaven: it is where the text's own divine bookkeeping lands, such as "the priest shall make atonement for him and he shall be forgiven." A verdict in this world never rewrites the story; it writes an entry on a ledger.

**4. Laws as daemons.** A law chapter does not run once. It is installed as a daemon, a small program that stays resident and watches. Each daemon is registered with three facts: where the text gave it (for Leviticus 1, "given at Lev 1:1"), what event installed it (for most of Leviticus, the line "called from the tent," Leviticus 1:1 itself), and which kinds of events it watches. When a watched kind of event arrives on the tape, the daemon fires and writes effects. There are 84 daemons at the end of the Torah.

**5. Kinds and effects, the two vocabularies.** Every event line has a kind, from a registry of 1,286 kinds ("offering_slaughtered," "sinned_unwittingly," "wine_drunk_before_service"). Every write a daemon makes is an effect, from a registry of 1,481 effects. An effect carries its ledger operation, and there are only a few of those: a status (a flag set on the entity), a timer (a due date set on the clock), a block (an act voided or barred), a body operation (something done to an offering's body: salted, presented, pinched), a destroy (something burned or cast out), and a heaven entry (the divine ledger). Each effect also carries its own ink, the Hebrew clause of the verse it came from, with an English gloss beside it.

**6. Runners, the answer sheet, and the gates.** A runner is the compiled program for one span of text. Leviticus has twenty of them. Every runner is built the same way, in five motions: code written from the bare ink of the verses alone; the Mishnah's decided cases for that topic collected as test data, never as source; a run; the misses filled by named recorded arguments from the Talmud or the Sifra, each labeled as a "move" with its source row; and a graded matrix, cell by cell, with the provenance of every cell (pure ink, a named move, or data). The Mishnah is the answer sheet. The Talmud and the Sifra are the teacher who shows how to fill a gap. The project's law for this: the twenty-four books are the program, the Talmud holds the compile rules, the Mishnah grades.

After a span is compiled it is installed on the tape, and a chain of twelve gates runs: the tape replayed to its pinned checkpoints, fifty-one probe suites, a daemon gate (every daemon declared and every effect registered), a dependency gate (every link filed), a build of the one database, a journal audit, a register of receipts, the positions of every checkpoint on the tape, the checkpoint probes, a stamp, a sweep that re-grades all seventy-nine runners against their answer sheets, and a final check that the sweep moved nothing. Green on all twelve is the only state the project calls done.

**Links.** Chapters call each other. When Leviticus 4 says "as the fat is lifted from the ox of the peace offering," the sin offering's code calls the peace offering's code rather than copying it. Every such call is filed as an edge with a class. A reference edge is one the text itself names, as in that example. A transfer edge is one only a teacher taught, where the ink is silent and a recorded argument supplies the link; the project marks those honestly. A reverse edge is a call that would form a cycle and is run from the other side instead. A false edge is a lookalike the project considered and rejected, kept on file so it is not proposed twice. Formulas like "as the LORD commanded Moses" are filed as pointers and classed by what they point at.

**Why this is a simulation and not a database.** The order matters. A law installed at Leviticus 4 does not exist for Genesis; an offering in Genesis is graded against the Leviticus dispatcher by reference, as a later reader's comparison, never as a law in force. The clock matters: a timer set by Leviticus 12 (seven days, thirty-three days) fires on its due day, and the text's own later statements are checked against it. Ledgers only grow. And the whole world is rebuilt from the tape on every run, so there is no hidden state: if a verdict changes, a checkpoint diverges and a gate goes red.

---

## Part 2 — How to read a chapter section

Each chapter below has the same parts:

- **The span and its runner.** Which verses, and which compiled file holds them. Several chapters share a runner because the text groups them.
- **What the chapter says**, in a sentence or two.
- **How it compiles.** The cells of the runner, where its code came from, and which recorded arguments filled its gaps.
- **The lines on the tape.** The kinds of event the chapter adds.
- **What the law writes.** The daemon, what it watches, and the effects it writes, by ledger operation.
- **The links.** What the chapter's code calls, what calls it, and any pointers.
- **The answer sheet.** The Mishnah tractates its cells are graded against.
- **As a system.** One plain picture of the chapter running.

---

## Part 3 — The chapters

### Leviticus 1 — the burnt offering

**Span and runner.** Leviticus 1:1-13 and all of chapter 3 compile together in `World/step9/cold_run_offerings.py`, the offering dispatcher. The bird burnt offering of 1:14-17 lives with chapter 2 (see below).

**What the chapter says.** The LORD calls to Moses from the tent and lays out the burnt offering: from the herd or the flock, a male without blemish, the hand laid on its head, slaughtered on the north side of the altar, its blood thrown around the altar, the whole animal turned to smoke.

**How it compiles.** This runner is not one chapter's case law. It is the span-wide type dispatcher for every offering class in Leviticus 1 to 8: for each class, where it is slaughtered, how its blood is applied, who eats it, where, and within what time. The grid was coded from the bare ink first. Two ink facts anchor the places: 1:11 says "northward" for the burnt offering, and 6:18 and 7:2 say the sin and guilt offerings are slaughtered "in the place where the burnt offering is slaughtered," the verb written twice in each verse. The gaps were filled by named moves: the "two applications that are four" blood pattern, born from the tension between "around" and "throw" in 1:5 (Zevachim 53b); light offerings allowed anywhere in the courtyard, from the chapter 3 text saying "the entrance" once and "before the LORD" twice (Zevachim 55b); and the until-midnight bound on eating, which the Mishnah itself labels a fence (Berakhot 1:1), so the ink's until-morning rule stands beneath it.

**The lines on the tape.** "Called from the tent" (the speech that opens the book and installs most of its laws), "an offering slaughtered" (the case the chapter opens), and "fat eaten" (chapter 3's closing ban).

**What the law writes.** The daemon `law_offerings` is given at 1:1 and installed by that opening call. It watches two kinds. On an offering slaughtered it writes: accepted and smoked to the LORD (both heaven entries), due to the priest, the eating window (a timer), and burn the remainder (a destroy). On fat eaten it writes: barred from it, lashes, and karet, cut off.

**The links.** This is the most called file in the whole Torah: forty-three runners call it, from the tabernacle build in Exodus (for the altar's place) to the Genesis narratives (Noah's and Abraham's offerings are graded against this grid by reference) to Numbers and Deuteronomy. It makes one call out, to the Passover runner, and that edge is honestly marked transfer: the ink of Leviticus 1 to 3 never names the Passover, but the Mishnah's grid has a row for it, so the link comes from the answer sheet, not the verse.

**The answer sheet.** Mishnah Zevachim 5:1-8, the tradition's own one-page grid of where every offering goes; Chullin, Keritot, Makkot and Tamid for single cells.

**As a system.** Think of a switchboard. Every later chapter that mentions an offering by class does not describe it again; it sends the class name to this dispatcher and receives the place, the blood route, the eater and the clock. The dispatcher was compiled once, from chapters 1 to 8, and has been in force since the line "called from the tent" at the start of the book.

### Leviticus 2 — the meal offering (with the bird of 1:14-17)

**Span and runner.** Leviticus 2:1-16 and 1:14-17 compile in `World/step9/cold_run_minchah.py`.

**What the chapter says.** The meal offering of fine flour, oil and frankincense in its five forms (raw, oven, griddle, pan, first fruits); the priest's fistful burned as a memorial; the remainder to Aaron and his sons; no leaven, no honey; salt on every offering. And at 1:14-17, the bird burnt offering: the head pinched off, the blood pressed on the altar's wall, the crop cast to the ash place, the bird rent but not divided.

**How it compiles.** Nine cells: the vow (what a spoken vow of a meal offering obligates), who brings, the fistful, the remainder, leaven, salt, presentation, the omer, and the bird. The code counts the chapter's own tokens: five kinds, three oil forms, "memorial" three times, "most holy" twice, "salt" three times in one verse, "you shall offer" doubled at 2:14. Every quantity (the tenth, the log, the sixty) is a parameter fed at run time, not written into the code, and the Mishnah says so itself: "all the measures of the sages are so" (Menachot 12:4).

**The lines on the tape.** A meal offering brought, the fistful scooped, a meal offering leavened, the omer brought, a bird burnt offering brought.

**What the law writes.** The daemon `law_minchah`, given at 1:14. Its writes show the body operations clearly: salted, presented (touched to the altar), pinched (the bird's slaughter by hand), and the crop cast to the ash place (a destroy). The memorial portion going to the fire is a heaven entry. "Most holy" is a status on the remainder. Leaven draws barred and lashes.

**The links.** Out: to the dispatcher (the bird runs under chapter 1's frame), to chapter 5 (the sinner's meal offering, 5:11-13, uses chapter 2's nouns), and one reverse edge to chapter 23: the first-fruits offering of 2:14 is the omer of 23:9-14 by the Sifra's reading, and since chapter 23 calls this runner's omer cell, a call back would cycle. In: twenty runners, among them the showbread, the leper's offering, the festivals, the Nazirite and the daily offerings of Numbers.

**The answer sheet.** Mishnah Menachot read whole, 93 rows; Zevachim 6-7 for the bird, 13 rows.

**As a system.** A small library of body operations. Later chapters that need "salted" or "presented" do not define them; they call here. The quantities live outside the code, so the same program runs with the tradition's measures plugged in.

### Leviticus 3 — the peace offering

**Span and runner.** Compiled inside the dispatcher of chapter 1, `cold_run_offerings.py`.

**What the chapter says.** The peace offering from the herd or flock, male or female, its fat parts turned to smoke on the altar, and the standing rule: eat no fat and no blood.

**How it compiles.** Chapter 3 supplies the dispatcher's fat inventory: the covering fat, the kidneys with their fat, the lobe of the liver, and for the lamb its fat tail. That inventory is what chapter 4 calls when it says "as the fat of the peace offering." The chapter's tripled tent token ("the entrance" at 3:2, "before the LORD" at 3:8 and 3:13) is the ink the recorded argument reads for light offerings being valid anywhere in the courtyard.

**What the law writes.** On fat eaten: barred from it, lashes, and cut off. The savor smelled is a status written on God's own entry.

**As a system.** Chapter 3 is the data half of the dispatcher: the parts list. It is read by four pointers in chapter 4 and by every later fat rule.

### Leviticus 4 — the sin offering by rank

**Span and runner.** Leviticus 4:1-35 and 10:8-20 compile in `World/step9/cold_run_chatat.py`, the largest Leviticus runner at 1,412 lines.

**What the chapter says.** When a soul sins unwittingly, four cases by rank: the anointed priest, the whole congregation when the court erred, a leader, and one of the common people. The first two carry the blood inside the tent, seven times before the veil and on the horns of the incense altar; the last two go to the outer altar's horns. The inner offerings' carcasses are burned outside the camp. Each case closes with "the priest shall make atonement, and he shall be forgiven."

**How it compiles.** Thirty-four registered cells. From the ink: the four tiers by their own tokens, the one tier that carries "his God," the two inner routes counted by "seven times" and "to the tent of meeting," five horns and five bases, the four atone-and-forgiven closes, "female" twice and "male" once, "the first bull," "outside the camp" three times. The cells then go where the Mishnah's cases go: the court's error and who relied on it (Horayot), the suspended guilt offering when a sin is in doubt and the aggregation of lapses (Keritot), the half-olive, the witnesses that make a sin known, and the resolution of a doubt. 340 Talmud passages were indexed and opened per gap.

**The lines on the tape.** A soul sins unwittingly, the court rules in error, an individual acts on the ruling, a sin becomes known, a sin offering designated, a doubtful sin.

**What the law writes.** The daemon `law_chatat`, given at 4:1. On a sin unwittingly committed it can write exempt, cut off, suspends, accepted, smoked to the LORD, burned outside the camp (a destroy), defiles garments (a status on the one who carries the carcass out), due to the priest, the eating window, and atoned and forgiven (the heaven entry that closes the case). The entry "bears his sin" is a status whose text names no earthly executor, so it lands on the divine ledger, not a court docket.

**The links.** Four pointers call the fat inventory of chapter 3 by the formula "as the fat of the peace offering" (4:10, 4:26, 4:31, 4:35, the lamb's tail included), and two pointers are internal ("as he did to the bull," 4:20 and 4:21). The runner calls chapter 5 for the sliding scale and the suspended ram, and that edge is marked transfer, since the ink of chapter 4 does not name chapter 5. One reverse edge goes to Exodus 30, the incense altar's specification, because 4:7 names that altar. One false edge is on file: the verb "pour" at the altar's base looks like a Genesis word and was tested and rejected as a link. Twenty-seven runners call this one, including the Day of Atonement, the sanctions of chapters 17 to 20, and the Numbers chapters on the spies, Korach and the red heifer.

**The answer sheet.** Mishnah Horayot whole, Keritot whole, Zevachim 10-12: 85 rows, with Sanhedrin, Pesachim, Yoma and Tamid for single cells.

**As a system.** A rank tree with two blood routes, feeding a court model. The court's error is itself an event on the tape; an individual's reliance on it is a second event; the daemon decides who brings what. The doubt branch is a timer-like state called "suspends" that stays open until a later event, the sin becoming known, resolves it.

### Leviticus 5 — the sliding-scale offering, sacrilege, and the deposit oath

**Span and runner.** Leviticus 5:1-26 in `World/step9/cold_run_vayikra5.py`. This was the first span compiled under the rule that every law span gets one cold function, and the shape of every later runner was set here.

**What the chapter says.** Three cases that bring a sliding-scale offering: the witness who hears an adjuration and stays silent, the one who touches impurity and forgets, and the one who swears rashly. The offering slides with means: a female of the flock, or two birds, or a tenth of flour. Then sacrilege against holy things, repaid with a fifth added and a ram; the suspended guilt offering for a sin in doubt; and the deposit oath, where one who swore falsely about a deposit or a theft restores the principal, adds a fifth, and brings the ram.

**How it compiles.** Three machines. The graded offering takes a person and the case and returns the rung of the ladder; sacrilege returns the payment and the ram; the deposit restitution returns the payment algebra. The code is tagged verse by verse, and every unstated quantity is data: the ram's floor price of two sela is fed from the Mishnah (Keritot 5:2), filed as a parameter edge rather than a link to chapter 27's valuation table. A zero-report rule holds here: every ink token the code claims is probed in the text before anything runs.

**The lines on the tape.** A witness hears the adjuration, an impurity hidden, an oath uttered, sacrilege committed, a doubtful sin, a sworn denial admitted.

**What the law writes.** Two daemons. `law_vayikra5`, given at 5:1, writes exempt, confessed, and atoned and forgiven on the three triggers; on sacrilege it also writes pays and adds the fifth, both debits; on a doubtful sin it writes suspends. The deposit oath of 5:20-26 stays with a library daemon, `law_deposit_oath`, given at 5:20, whose effects are restores (a transfer of the principal back to its owner), pays and adds the fifth.

**The links.** Out: the female of the flock at 5:6 runs chapter 4's commoner tier by a live call; "as prescribed" at 5:10 and "as the meal offering" at 5:13 are pointers that call chapter 2's bird and remainder cells; the guilt offerings of 5:15-26 run chapter 7's procedure. One reverse edge: "by the shekel of the sanctuary" at 5:15 prices the ram in the unit Exodus 30:13 defines, and that Exodus engine calls this runner's pointers, so the call runs from its side. In: fourteen runners, three of them marked transfer (chapter 4, chapter 19's second half, and the priesthood chapters), where the ink is silent and a teacher supplied the link.

**The answer sheet.** Mishnah Keritot, Meilah and Shevuot, with Zevachim and Menachot for the offering cells and Bava Kamma and Bava Metzia for the restitution algebra.

**As a system.** A ladder and two ledgers. The ladder is a function of means; the sacrilege and the deposit oath open money debits on the wrongdoer's ledger and transfers back to the owner's, and the ram closes the heaven entry. "Suspends" is a state that waits for a later event, the same state chapter 4 uses.

### Leviticus 6 and 7 — the priests' law of the offerings

**Span and runner.** Leviticus 6:1-23, 7:1-38 and 8:1-36 in `World/step9/cold_run_tzav.py`.

**What the chapters say.** The same offerings, now from the priests' side: the fire kept burning on the altar all night and never put out; the ashes carried out; the meal offering's remainder eaten unleavened in the holy place; the high priest's daily griddle offering; what touches the sin offering's flesh becomes holy, the sprayed garment is washed, the earthen pot broken, the bronze pot scoured; one law for the sin and the guilt offering; the peace offering eaten within its day or two days, rejected if intended beyond; fat and blood never eaten; the breast and right thigh as the priests' dues.

**How it compiles.** Nine cells, each named as a machine: the altar machine (the perpetual fire), the vessel purge, the griddle machine, the rejection machine (an offering intended for the wrong time is not accepted, and the eater is cut off), the karet machine (holy flesh eaten in impurity, fat, blood), the dues machine (the hide, the breast and thigh), the guilt offering's law, the meal offering's law, and the installation of chapter 8.

**The lines on the tape.** The altar's fire tended, the sin offering's blood or flesh absorbed, the perpetual griddle brought, holy flesh eaten, blood eaten, a priestly due claimed, a guilt offering brought.

**What the law writes.** The daemon `law_tzav`, given at 6:1. Its writes show the operations clearly: the perpetual fire duty is a timer renewed every morning; launder the blood spot, break the earthen vessel, scour and rinse, and sanctified by contact are statuses on what the offering touched; not accepted is a block; due to the priest is a transfer; the eating window is a timer and a purge deadline follows it.

**The links.** Three internal pointers ("as the sin offering, so the guilt offering," "one law for them"). Out: chapter 2's cells for the meal offering's law, the dispatcher for the guilt offering's place and fat. Two reverse edges: chapter 4 calls this runner's dues machine, so a call back would cycle; and the anointing oil of 7:35 and 8:10-12 is the run of Exodus 30's specification, which calls here. One false edge is kept: the basket of unleavened bread in the installation rite is the installation's own loaves, not the Passover's.

**The answer sheet.** Mishnah Zevachim, Menachot, Keritot and Chullin, with Pesachim and Yoma for single cells.

**As a system.** This is the maintenance layer of the sanctuary: timers (the fire, the eating window), purges on contact, and the dues as transfers. The rejection machine is a good picture of a block: the offering's acceptance is entered at the moment of offering, and a wrong intention voids it from the start.

### Leviticus 8 — the installation of the priests

**Span and runner.** Inside `cold_run_tzav.py`, the installation cell, with its own daemon.

**What the chapter says.** Moses washes Aaron and his sons, dresses them, anoints the tabernacle and Aaron's head, offers the bull and the two rams, puts blood on their right ear, thumb and toe, sprinkles the blood and oil on them, and confines them at the tent's door for seven days.

**How it compiles.** Chapter 8 is treated as a run, not a specification. Exodus 29 wrote the installation rite as a command; chapter 8 is the narrative of doing it. Seven verses in the chapter say "as the LORD commanded Moses" (8:4, 9, 13, 17, 21, 29, 31), and each is filed as a pointer of class run citation: the run citing its own specification. The grading of the run against the spec is a separately filed debt.

**The lines on the tape.** The installation commanded, washed, dressed, the vessels anointed, the head anointed, the sons dressed, hands laid, the bull offered, the burnt-offering ram, the installation ram, the installation blood sprinkled, the leftover, confined, and "did all."

**What the law writes.** The daemon `law_installation`, given at 8:1 and installed by the erection of the tabernacle in Exodus 40. It writes invested with office (a status on the priest), anointed, hands and feet sanctified, the altar purged, blood on the extremities (a body operation), and confined seven days, a timer. One detail shows the design: the sons are dressed, but no office is written on them until the sprinkling of 8:30 commits it. That sprinkling is the event that installs the priesthood's own daemon of chapter 21.

**As a system.** A transaction with a commit point. The acts accumulate on the tape, the office is written only at the sprinkling, and the seven-day timer set here fires on the eighth day, which is the next chapter.

### Leviticus 9 — the eighth day

**Span and runner.** Leviticus 9:1-24 in `World/step9/cold_run_shemini_day.py`.

**What the chapter says.** On the eighth day Aaron offers his own calf and ram and the people's goat, calf, lamb, ox and ram, meal offering and all; he blesses the people; the glory of the LORD appears; fire comes out from before the LORD and consumes what is on the altar; the people shout and fall on their faces.

**How it compiles.** This runner's form is "demonstrate by run." Chapters 1 to 8 are the specification, already compiled; chapter 9 is the first time the specification executes, narrated verb by verb. Every act of the day is matched by a live call to the engine cell it instantiates, and every divergence is named: a calf where the spec says a bull, outer-altar blood with an inner-style burning of the carcass, the burning at 9:11 that carries no "as commanded" stamp. The tradition reads this chapter in the opposite direction too, the run teaching the spec: "as prescribed" at 9:16 gives the obligatory burnt offering its hand-laying, "his palm" at 9:17 makes every unmarked palm the right hand, "the lobe from the liver" at 9:10 settles a phrase in chapter 3. Eight cells: the day, the order, the calf, the ram, the people, the peace offering, the fire, and the eras of the high places.

**The lines on the tape.** An offering done, the blessing lifted, the glory seen, fire descended.

**What the law writes.** The daemon `law_eighth_day`, given at 9:1 and installed by the erection. It consumes the day's recorded acts and writes the ledger and never emits an event. On the offerings done it writes the dispatcher's effects; on the blessing lifted it writes blessed the people, a heaven entry; on the glory seen, the glory appeared, a heaven entry on the whole people; on the fire descended, fire from before the LORD as a status on the altar, and high places banned.

**The links.** Out: chapter 4 for the calf and the goat, chapter 2 for the fistful, the dispatcher for the burnt and peace offerings, and one edge the compile itself discovered: the eighth day is the release of chapter 8's seven-day confinement timer. On the clock that is the twenty-third of Adar plus seven, the first of Nisan of the second year, the day the tabernacle was erected. Pointers: 9:7 and 9:10 are run citations, 9:16 "as prescribed" imports chapter 1's whole table in one word, 9:21 "as Moses commanded" calls the dues machine. In: the erection in Exodus 40, and three later runners that cite the day.

**The answer sheet.** Mishnah Zevachim 10 (the order of precedence), Zevachim 14 (the eras of the high places), Tamid 4 (the cutting walk), 33 rows in all.

**As a system.** The first integration test. Specification code written in chapters 1 to 8 runs for the first time on real inputs, with the clock agreeing: a timer set in chapter 8 fires on the day chapter 9 opens. The divergences are not errors; they are filed, with sources, as the places where the run and the spec differ.

### Leviticus 10 — the strange fire, the wine ban, the day's portions

**Span and runner.** Verses 10:8-20 compile inside the sin-offering runner, `cold_run_chatat.py`. Verses 10:1-7, the death of Nadab and Abihu, are not compiled as a span of their own and carry no line of their own on the tape. They are cited: chapter 9's runner counts the fire formula ("fire came out from before the LORD") at exactly two seats in the Bible, 9:24 and 10:2; the Korach runner in Numbers cites 10:1 for the censers; the Meribah sentence cites 10:3, "through those near Me I will be sanctified"; and Aaron's thirty days of mourning cite 10:6. This is a gap worth naming: the narrative is referenced four times but never runs.

**What the chapter says (10:8-20).** Priests may not drink wine before service, on pain of death, so that they can distinguish holy from profane and teach. The day's meal offering is eaten beside the altar, the breast and thigh in a pure place. Moses inquires after the sin-offering goat and finds it burned rather than eaten; Aaron answers that on such a day it would not have been right, and Moses accepts it.

**How it compiles.** The wine cell takes the drink, the amount, dilution and interruption and returns whether the service stands; the quarter-log is data. "To distinguish" and "to teach" are read as the ban's two jobs. The table cell places the portions (the holy place against the pure place). The inquiry cell carries the goat's two outcomes and the mourner's day.

**The lines on the tape.** Wine drunk before the service, a priest eats the holy, the sin offering inquired after.

**What the law writes.** On wine before service: death by heaven (a heaven entry, since no court or witnesses are named), service profaned (a block: the act is void), and teaching barred (a block on the drunk priest's rulings). On the portions, due to the priest.

**The links.** Two pointers: "as the LORD commanded" at 10:15 calls chapter 7's dues machine for the breast and thigh, and "as I commanded" at 10:18 carries chapter 6's burn-not-eat rule for the inner sin offering.

### Leviticus 11 — the species classifier

**Span and runner.** Leviticus 11:1-47 in `World/step9/cold_run_shemini.py`, the shortest Leviticus runner.

**What the chapter says.** Which animals may be eaten: on land, those that split the hoof and chew the cud, with four named exceptions; in water, those with fins and scales; among birds, a list of twenty forbidden kinds; among insects, those with jumping legs; eight named swarming creatures whose carcasses defile; and what touching or carrying a carcass does.

**How it compiles.** A classifier. The land rule is a conjunction, and the code enforces the "and" by the chapter's own four counter-examples (the camel and others have one sign but not both). The bird rule is a blacklist with no signs at all, and the answer sheet says so itself: "the signs of the beast were said from the Torah; the signs of the bird were not said, but the sages said: every clawer is impure" (Chullin 3:6). So the bird-sign rule enters the code under the label the Mishnah supplies, "sages," not as ink. The carcass rule is a small status machine: touch gives impure until evening; carry adds washing the garments.

**The lines on the tape.** A forbidden kind eaten, a carcass touched or carried.

**What the law writes.** The daemon `law_shemini`, given at 11:1. Eating a forbidden kind writes lashes. Touching a carcass writes impure until evening, a timed status cleared at sunset. That effect was first registered from this chapter's eightfold clause.

**The links.** No calls out. Six runners call in: chapter 20 for its "separate the pure beast from the impure," Deuteronomy's food law, the seven nations, the Midian war's vessels (marked transfer), and Genesis for Noah's clean and unclean animals, graded here by reference.

**The answer sheet.** Mishnah Chullin 3:6-7 read whole, Niddah 6:9 for the sign correlations, Makkot 3:2 for the lashes.

**As a system.** A pure function from signs to a verdict, plus a two-state impurity flag with a sunset timer. It is the simplest chapter in the book to see as code, and the Mishnah's own words mark where the code ends and the tradition's addition begins.

### Leviticus 12 — the birthing mother

**Span and runner.** Leviticus 12:1-8 and 15:1-33 compile together in `World/step9/cold_run_clocks.py`, the impurity clocks.

**What the chapter says.** A woman who bears a son is impure seven days, then thirty-three days in the blood of purity; for a daughter, fourteen and sixty-six. On the eighth day the son is circumcised. At the end she brings a lamb and a bird, or two birds if she cannot afford the lamb.

**How it compiles.** The numbers are read from the ink and their sums computed (forty, eighty). The two gates of 12:4 (she touches no holy thing, she enters no sanctuary) become a block. The circumcision on the eighth day is a call back into Genesis 17's engine, filed as a reverse edge because that engine calls here.

**The lines on the tape.** A woman gives birth, the purification offering brought.

**What the law writes.** The daemon `law_clocks`, given at 12:1. On a birth: the seven of separation (a timer), the blood of purity (a second timer), barred from holies (a block for the timer's length), and the pair owed (a debit). The circumcision engine writes circumcision due, a debit that is also a per-person timer opened at the birth.

**As a system.** The clearest picture of timers in the book. A birth opens two timers in sequence on the mother's ledger and one on the child's; the offering at the end closes the debit. The chapter's quantities are its code; the measures the tradition adds (the fortieth day, the interval unit) are data.

### Leviticus 13 — the marks on skin, garment and house

**Span and runner.** Leviticus 13:1-59 and 14:33-57 in `World/step9/cold_run_negaim.py`.

**What the chapter says.** The priest examines a rising, a scab or a bright spot; he shuts the person up seven days, looks again, shuts him up a second seven, and declares him pure or decreed. The same for a boil, a burn, the head and beard, the bald. A mark in a garment is shut up, washed, burned if it stays. A mark in a house (14:33-57) is shut up, the stones pulled out, the house scraped, and demolished if it returns.

**How it compiles.** A state machine with six tracks and the confinement weeks as timers on a shared seventh day, so the second week begins on the day the first ends. The garment and the house are their own machines. The decided leper's status is this engine's output, which chapter 14's cleansing takes as its input.

**The lines on the tape.** A mark seen in the skin, in a garment, in a house; a shut house entered.

**What the law writes.** The daemon `law_negaim`, given at 13:1. Confined seven days is a timer; released and isolated outside the camp are statuses, the latter a composite of the decree's signs (garments rent, hair loosed, the lip covered, the cry); burned in fire and demolished are destroys; entering a shut house writes impure until evening.

**The links.** One parameter edge to chapter 25: the house plague's precondition is "the land of Canaan which I give you for a holding," so the land as holding is a place parameter, not a call. Two false edges are kept: "in place of the stones" looks like chapter 24's talion formula and is only the preposition; "pour out the dust" is a homograph of the blood-shedding verb. In: chapter 14's cleansing, the Nazirite, Miriam's leprosy in Numbers 12, and Deuteronomy 24's "take heed in the plague of leprosy."

**The answer sheet.** Mishnah Negaim 3:3-8, the tracks, and the Sifra's ten houses.

**As a system.** Timers that chain. A verdict is not reached at the first look; the machine waits a week, looks, and may wait another. The house version ends in a destroy, the only place in Leviticus where a building leaves the ledger.

### Leviticus 14 — the leper's cleansing

**Span and runner.** Leviticus 14:1-32 in `World/step9/cold_run_metzora.py`. The house plague of 14:33-57 is in the chapter 13 runner above.

**What the chapter says.** On the day of cleansing the priest goes out of the camp; two live birds, cedar, scarlet and hyssop; one bird slaughtered over living water in an earthen vessel, the other dipped and sent over the open field; the leper washes and shaves and waits seven days outside his tent; he shaves again on the seventh; on the eighth he brings two lambs and a ewe, flour and a log of oil; the guilt offering's blood and then the oil go on his right ear, thumb and toe; the poor man brings one lamb and two birds.

**How it compiles.** Six cells: the frame, the birds, the week, the shave, the eighth day, the poor. This sub-span had been overlooked. A dependency audit found that the chapter 13 runner held the tracks and the houses and cited 14:37-45 alone, so the cleansing was compiled from the ink on its own sitting, with every number and verb probed first. Every offering procedure is fetched by a live call rather than copied.

**The lines on the tape.** The leper's cleansing begun, the leper shaved on the seventh day, the leper's offering brought on the eighth.

**What the law writes.** The daemon `law_metzora`, given at 14:1. The body operations are explicit: sprinkled seven times, shaved whole, the oil on the blood. Sent over the open field is a transfer out of the ledger's reach. Outside his tent seven days is a timer. Declared pure is a status written at each of the rite's four gates, since the chapter's purity verb opens a different door each time.

**The links.** Out: chapter 4 (the ewe is the commoner's animal), chapter 2 (the bird), the dispatcher (the north side, the sin and burnt offerings), chapter 7 (the pointer at 14:13, "as the sin offering, so the guilt offering"), chapter 5 (the poor man's pair in its order), and chapter 13 as a parameter. In: the Nazirite, the red heifer, Deuteronomy's poor laws.

**The answer sheet.** Mishnah Negaim 14 read whole, with Keritot, Menachot, Zevachim, Nazir, Sotah, Arakhin, Moed Katan and Megillah rows that link to it.

**As a system.** A rite as a pipeline with gates: each stage writes "declared pure" for a different purpose, a timer separates the stages, and the eighth day calls four other runners' code in sequence.

### Leviticus 15 — the discharges

**Span and runner.** In `cold_run_clocks.py` with chapter 12.

**What the chapter says.** The man with a discharge, and what his bed, seat and saddle do to whoever touches them; his count of seven clean days, the living water, and his bird pair on the eighth day; the emission of seed; the menstruant's seven days and her partner's; the woman with a flux beyond her time, her count and her pair; and the closing warning to keep Israel separate from their impurity.

**How it compiles.** Seven cells: the birthing mother, the zav, touch, degrees, the menstruant, the zavah, and the pairs. Touch takes a source and a medium (bed, seat, saddle, flesh, spittle) and returns the propagation; the chapter's own formula ("wash his garments and bathe and be impure until evening") is counted across its verses, with the saddle's split clause. The pairs engine comes from the tractate Kinnim: when bird pairs become mixed so that no bird can be placed without risking the wrong altar half, the birds die, a destroy.

**The lines on the tape.** A man has a discharge, a discharge ceases, a bird pair brought, a discharge's source touched, seed emitted, a woman menstruates, a man lies with a menstruant, a woman has a flux.

**What the law writes.** Counts seven clean days (a timer), makes bed and seat impure (a status), washes and bathes, immersed (the status flip that closes an impurity), the pair owed (a debit), the birds die (a destroy). The tractate's own scribal layer (the retroactive fence, the stains, the fixed periods) is labeled as such by the tradition and is kept out of the code as context.

**The links.** Out: chapter 4 (the partner's sin offering), chapter 2 (the bird), chapter 5 (the pair's order, the sin offering first). In: chapter 20's menstruant sanction and chapter 21's priests, the Nazirite and the red heifer in Numbers, and the Genesis family runner, marked transfer.

**The answer sheet.** Mishnah Niddah, Zavim and Kinnim read whole, 126 rows; 277 Talmud passages indexed and opened per gap.

**As a system.** A propagation lattice and a set of personal clocks. Impurity moves from a source through a medium to a toucher with a computed degree; each person's clock counts down to immersion; the pair at the end is a debit the offering clears.

### Leviticus 16 — the Day of Atonement

**Span and runner.** Leviticus 16:1-34 in `World/step9/cold_run_yoma.py`.

**What the chapter says.** Aaron may not enter the holy place at any time, only with the bull and the two goats; the lots; the incense cloud; the bull's blood and the goat's sprinkled before the cover; the sanctuary atoned for the people's impurities; the live goat sent to the wilderness bearing their iniquities; the washing; the tenth of the seventh month as a sabbath of rest with souls afflicted; once a year.

**How it compiles.** Four pieces. The atonement routing table: the ink assigns the inner goat's blood to the sanctuary's defilements and the dispatched goat to the people's iniquities, and the table routes each offense class to its atoner. The fellow gate: "for on this day he shall atone for you" (16:30) is read with Yoma 8:9, the Day atones for offenses against God, and offenses against a fellow wait until the fellow is appeased. The service order is compiled from the verse order itself, treated as the chapter's own program counter. The dispatched goat has its own cell for the transfer clause.

**The lines on the tape.** The sanctuary defiled, the goat dispatched, the inner service performed, the Day of Atonement kept.

**What the law writes.** The daemon `law_yoma`, given at 16:1. Dispatched to the wilderness is a transfer: the ledger's iniquities are loaded on the bearer and carried outside every camp. Atoned and forgiven closes heaven entries. Suspends holds an offense open pending knowledge. The horns atoned yearly is a once-a-year timer, and the garments inherited is a status on the office from 16:32's succession clause.

**The links.** Out: the dispatcher (the bull and goat as inner sin offerings, the rams as burnt offerings), chapter 4 (16:27's carcasses burned outside the camp), chapter 23 (16:29-31 and 23:27-32 say the same words). Two reverse edges: the Day's incense is Exodus 30's recipe, and "a sabbath of solemn rest" belongs to the Genesis sabbath engine, both of which call here. One false edge: "in his father's stead" is a preposition, not chapter 24's talion. Two pointers: 16:15 internal ("as he did with the bull's blood") and 16:34 a run citation ("he did as the LORD commanded Moses"). In: the vestments and the incense of Exodus, the red heifer, and the additional offerings of Numbers 29.

**The answer sheet.** Mishnah Shevuot 1:3 and 1:6 (what each goat atones for), Yoma 8:9 (the fellow gate), and the service order.

**As a system.** A yearly timer that fires a routing table. On day ten of month seven the daemon runs the service in verse order, sweeps heaven entries by class, and empties one class onto a bearer that leaves the world. It is the one chapter where the clock, the ledgers and a transfer out of the system all meet.

### Leviticus 17 — slaughter at the door, and blood

**Span and runner.** Leviticus 17, 18 and 20 compile together in `World/step9/cold_run_sanctions.py`, the second-largest Leviticus runner at 1,927 lines.

**What the chapter says.** Whoever slaughters an ox, lamb or goat and does not bring it to the door of the tent is reckoned as a shedder of blood and cut off; offerings may not be made in the open field; no blood may be eaten, for the blood atones; the blood of hunted game is poured out and covered with dust; the eater of a carcass washes and is impure until evening.

**How it compiles.** Five of the runner's twenty-two cells: outside slaughter, the platform (the eras in which private altars were banned or allowed, tied to the land's own history), blood, the covering (its two nouns and its dust), and the carcass. The two outside clauses carry two cutting-off formulas, counted separately.

**The lines on the tape.** An offering slaughtered or raised outside, an offering brought on a platform or at the door, blood eaten, a hunted beast's blood poured out, a carcass eaten.

**What the law writes.** The daemon `law_sanctions`, given at 17:1. Blood reckoned to him is a status that precedes the cutting off. The face set against him is a heaven entry: the divine attention turned to one case. Cover owed is a positive debit, by his own hand. High places banned is a block on the land's era from the day the tabernacle stood.

**The links.** The chapter's "slaughter them as peace offerings" calls the dispatcher. "Its blood is in its life" at 17:14 is the other seat of Genesis 9:4's phrase, and that Genesis engine calls here, so the edge is reverse and marked transfer.

### Leviticus 18 — the forbidden unions

**Span and runner.** In `cold_run_sanctions.py`.

**What the chapter says.** Do not do as Egypt or Canaan did; a list of near kin whose nakedness may not be uncovered; the menstruant; the neighbor's wife; Molech; male lying; the beast; and the land that vomits out its inhabitants.

**How it compiles.** The chapter is read as a kinship list, and each union is located by its own kinship token twice: here, where it is warned, and in chapter 20, where it is sanctioned. From the list the runner computes, rather than copies, two of the Mishnah's tables: the fifteen women who exempt their rival from the levirate (Yevamot 1:1), composed by seeing each relation from the standpoint of the dead man's paternal brother, and the three grades of a forbidden woman (Yevamot 2:3). "A woman and her daughter" at 18:17 yields the nine relations the Mishnah lists for burning, by composition.

**The lines on the tape.** A forbidden union, the rival wife taken, a man lies with a menstruant, seed given to Molech, lying with a beast, the land defiled.

**What the law writes.** Bears his sin (a status on the divine ledger). The land vomits is a transfer entry against the inhabitants of a defiled land, exile written as the land's own physics. The sanctions themselves are written by chapter 20's cells.

**The links.** The menstruant's status is fetched from chapter 15. The karet class of unions, when unwitting, is routed to chapter 4's sin offering, an edge marked transfer. One pointer at 18:28 is filed as not a pointer: "as it vomited the nation before you" is a simile, not a procedure.

**The answer sheet.** Mishnah Yevamot 1-3 whole, Keritot 1 whole, with Sanhedrin 7, 9 and 11 and Makkot 3 for chapter 20's sanctions; 95 rows read whole, 461 Talmud passages indexed.

### Leviticus 19 — the holiness ledger

**Span and runner.** Two runners split the chapter: 19:1-18 in `World/step9/cold_run_holiness.py` and 19:19-37 in `World/step9/cold_run_holiness_b.py`. The second was the first runner compiled under the dependency gate's rule, with its span declared and its links censused before its first cell was written.

**What the chapter says.** "You shall be holy." Then a run of laws of every kind: fear of parents and the Sabbath; no idols; the peace offering eaten within two days; the corner of the field and the gleanings left for the poor and the stranger; no theft, denial, lying or false oath; no oppression, and the hired man's wage paid before morning; no cursing the deaf or tripping the blind; no wrong in judgment; no talebearing, no standing by a neighbor's blood; no hatred in the heart, and the rebuke; no revenge or grudge; love your neighbor as yourself. Then the mixtures of beast, seed and garment; the designated maidservant; the fruit of a new tree forbidden three years and holy in the fourth; no eating over blood, no omens; the corners of the head and beard; no gashing or tattoo; the daughter not profaned; the Sabbaths and the sanctuary; no ghost-pits; rise before the aged; love the stranger; honest weights and measures.

**How it compiles.** The first half has eight cells: the peace offering's window, a five-predicate classifier for what counts as a field gift (Peah 1:4), the gifts, theft, the deposit case, robbery, the wage, and conduct. The second half has six: the mixtures, the maidservant, orlah (the tree's first years), the body, the daughter and the sanctuary, and the convert and the measures. The code counts the ink's own repetitions: "I am the LORD" at eight seats in the first half; "love as yourself" at 19:18 and again at 19:34 for the stranger; "no wrong in judgment" at 19:15 and again at 19:35 for weights; "fear your God" at 19:14 and 19:32; the mixture noun three times with three verbs at 19:19; 19:30 identical token for token to 26:2. Where a clause sits at two seats, the second half calls the first half's cell rather than coding it twice. Every quantity is a parameter: the corner's fraction, the poor's threshold, the admixture fraction, the ratios of a hundred and one and two hundred and one, the thirty days.

**The lines on the tape.** The first half: a peace offering slaughtered to acceptance, the harvest reaped, a sworn denial admitted, a neighbor robbed, a wage withheld overnight, a judgment rendered, a neighbor endangered or misled or hated or loved. The second half: two kinds mixed, a designated maidservant lain with, a food tree planted, the body marked, a daughter profaned, the sanctuary's building meeting the Sabbath, a ghost-pit consulted, an elder approached, a stranger wronged.

**What the law writes.** Two daemons, `law_holiness` at 19:1 and `law_holiness_b` at 19:19. This chapter is where the ledger's debits are clearest: owes the rebuke, owes love, owes the rescue, owes rising, owes honor, each a positive duty written as a debt. Left for the poor is a transfer off the owner's field. The wage due by morning is a timer. The orlah years are a timer per tree, in years, and fourth-year holy is a status on its whole fruit. Mixture barred is a three-verb block. On the heaven ledger: the Name profaned (the false oath), judgment perverted (the judge's entry), and given to the heart, the tradition's own phrase for what no court can see, opened by "and you shall fear your God."

**The links.** The first half calls chapter 7's rejection machine for the peace offering's window, chapter 5's deposit algebra for the false oath and the restitution, and chapter 25's interest law for the stumbling block read as the lender's fifth prohibition, that last marked transfer. The second half calls chapter 7 for the maidservant's guilt ram, chapter 5 for the ram's two-shekel floor (transfer), chapter 20 for the ghost-pit's warning beside its sanction, and the first half for the three doubled clauses. Both halves hold a reverse edge to the Genesis sabbath engine, which calls them for "My Sabbaths you shall keep." One false edge: "his sin which he sinned" at 19:22 is the noun, not the sin offering. In: twenty-five runners between the two halves, most of them Deuteronomy's laws (the judges, the pledge and the wage, the gleanings, the inciter), the Exodus ordinances (transfer), and the Genesis family runner, whose edge is marked hypothesis, the project's label for a link no teacher taught.

**The answer sheet.** Mishnah Peah whole, Bava Metzia 9, Bava Kamma 9-10, Shevuot 5-8 for the first half, 130 rows; Kilayim whole, Orlah whole and Bava Batra 5 for the second, 145 rows. Kilayim and Orlah had never before been put before the engine.

**As a system.** The ledger as a moral account. Chapter 19 writes few verdicts and many obligations: debits that stand open, transfers off a field, a timer on a wage, a timer on a tree. The tradition's "given to the heart" becomes a ledger whose entries no court reads.

### Leviticus 20 — the sanctions

**Span and runner.** In `cold_run_sanctions.py`, with chapters 17 and 18.

**What the chapter says.** The penalties: Molech, stoning; the ghost-pit, cutting off and stoning; cursing father or mother, death; adultery, death; the unions of chapter 18, each with its mode: death, burning, cutting off, dying childless; the beast killed with its partner; "their blood is upon them"; and the separation of pure from impure beasts, "for I have separated you from the peoples."

**How it compiles.** The sanction tokens are censused across the chapter: stoning named at two seats, burning at one, "their blood is upon them" at six, the bare "shall be put to death" at nine, cutting off at ten seats across the three chapters, "childless" at two, the set face at four. A cell reads each verse's sanction as written; a second decides the court's mode, from the ink where the verse names it, and from the formula "their blood is upon them" where the tradition reads it as stoning. The union cell joins chapter 18's warning verse to chapter 20's sanction verse for each relation. The whole yields the Mishnah's lists by computation: the nine relations burned, the double counts, the severity ordering.

**What the law writes.** Stoned and burned by the court are entries in the court's docket, burning as a body operation. Put to death is the bare mode. Cut off and childless are heaven entries, no court acts. The beast killed is a destroy. Suspends covers the unwitting case until it is known.

**The links.** Chapter 20's separation of species at 20:25 calls chapter 11's classifier. The unions' unwitting cases route to chapter 4, marked transfer. Thirty-seven runners call this file, most of all Deuteronomy's criminal law (the idolater's trial, the inciter, the seducer, the refuge cities, the levirate) and the Genesis family runner for Judah and Tamar's burning, marked transfer.

**As a system.** A sentencing table with two ledgers: what the court does, and what heaven does. The modes are read off the ink's own vocabulary; the tradition's readings are applied where the ink uses a formula, and labeled.

### Leviticus 21 — the priests

**Span and runner.** Leviticus 21, 22 and 24:1-9 in `World/step9/cold_run_priesthood.py`, the largest Leviticus runner by bytes.

**What the chapter says.** A priest may defile himself for the dead only for six near relatives; no baldness, shaved beard or gash; no marrying a harlot, a profaned woman or a divorcee; a priest's daughter who plays the harlot is burned; the high priest neither uncovers his head nor rends his clothes nor leaves the sanctuary, and marries only a virgin; a priest with a blemish may eat the holy food but may not approach to offer, and twelve classes of blemish are listed.

**How it compiles.** Five cells across the three chapters: the family (the defilement license, the mourning marks, the forbidden wives, the daughter, the high priest, the profaned seed), the blemish census (twelve class heads and a table of where the priest's list and the animal's list of chapter 22 share exact tokens), the holy food, the acceptable animal, and the lamp and table. The six relatives are found by their own six tokens; the profane root at seven seats; "shall not approach" at four. 558 Talmud passages were indexed on the span.

**The lines on the tape.** A priest defiled for a dead soul, a priest's head made bald or beard shaved, a priest takes a wife, a priest's daughter profaned, a blemished priest approaches, the head anointed.

**What the law writes.** The daemon `law_priesthood`, given at 21:1 and installed not by the book's opening call but by the sprinkling of the installation blood in chapter 8, the act that committed the office. It writes defiled for kin (a status), profaned seed (the status on the seed of a forbidden priestly union, out of the priesthood but not a bastard), service profaned (a block), blemish barred (a block on approaching), burned by the court for the daughter, invested with office on the head anointed.

**The links.** The razor at 21:5 is the second constraint on the same act as 19:27, so the body cell is called from chapter 19's second half (marked transfer, since the joining of the two verses is a teacher's move). The daughter's burning is decided against the default mode by a call to chapter 20. The anointing oil is Exodus 30's specification, a reverse edge. Three false edges are kept: "lame" at 21:18 is a homograph of the Passover; "the iniquity of guilt" at 22:16 is the noun, not the guilt offering; "under its mother" at 22:27 is a preposition, not chapter 24's talion. Twenty-five runners call in, from the vestments in Exodus to the Deuteronomy laws on the firstling, the carcass, and the priests' dues.

### Leviticus 22 — the holy food and the acceptable animal

**Span and runner.** In `cold_run_priesthood.py`.

**What the chapter says.** An impure priest may not eat the holy things until sunset; no stranger, tenant or hireling eats them; the priest's household does; the priest's daughter married out loses them and regains them widowed and childless; one who eats in error adds a fifth. Then the acceptable animal: without blemish, with the blemishes listed; no castration; nothing from a foreigner's hand; a newborn stays seven days with its mother and is accepted from the eighth; a beast and its young not slaughtered on one day; the thanksgiving offering eaten the same day; the Name not profaned but sanctified.

**How it compiles.** The holy-food cell handles the sunset gate, the eaters and the fifth; the acceptable-animal cell handles the vow class, the blemish row (three tokens shared exactly with the priest's list in chapter 21), the castration ban, the birth list, the eighth day, the mother and young, and the reassignment. "On one day" at 22:28 is alone in the Torah; "from the day" at 22:27 is a hapax.

**The lines on the tape.** An impure priest approaches or eats the holy things, the holy food eaten, an offering vowed or given freely, an ox or a sheep and its young slaughtered on one day, a firstling born.

**What the law writes.** Stranger barred (a block on every non-priest and on the impure priest until sunset), fed terumah (a status on the household), karet and death by heaven for the impure priest who eats, the fifth as a debit, fit from the eighth day (a timer on the newborn), same-day slaughter barred (a block), the Name profaned or sanctified on the heaven ledger.

**The links.** The zav's tier and the sunset gate come from chapter 15 by call. The fifth on terumah eaten in error is computed by chapter 5's sacrilege algebra (transfer). The eighth day's acceptance is joined to Exodus 22:29's firstling by a call to the ordinances (transfer, the Sifra's reading). The burnt and peace offerings of 22:18 and 22:21 call the dispatcher.

**The answer sheet.** Mishnah Bekhorot 6-7, Terumot 6-8, Yevamot 6-9, Zevachim 8-9, Temurah 6, Menachot 11, Tamid 3, Chullin 5 read whole, 115 rows, with 37 link rows: 156 in all.

**As a system.** Access control. Who may eat, who may approach, and from which day, decided by status flags (impure until sunset, blemished, stranger) and one timer on each newborn animal.

### Leviticus 24:1-9 — the lamp and the table

**Span and runner.** In `cold_run_priesthood.py`. The rest of chapter 24 is its own runner (below).

**What the verses say.** Pure beaten olive oil for the lamp, arranged by Aaron from evening to morning continually; twelve loaves in two rows of six on the pure table, with frankincense on each row, set every Sabbath, eaten by Aaron and his sons in a holy place.

**How it compiles.** The lamp is read as a restatement of Exodus 27:20-21 token for token, with one token dropped ("and his sons" at 24:3). The table's frankincense is the memorial of chapter 2, fetched by a call to the meal-offering engine (transfer, since the memorial token is chapter 2's word). "Continually" appears four times in the nine verses.

**What the law writes.** Two standing timers: the lamp arranged and the bread set weekly. The frankincense going to the fire is the chapter 2 heaven entry. The weekly exchange of the loaves is the clock's own Sabbath, a reverse edge to the Genesis sabbath engine.

**As a system.** Two recurring timers on the sanctuary, one nightly and one weekly, written once and renewed by the clock.

### Leviticus 23 — the appointed times

**Span and runner.** Leviticus 23:1-44 in `World/step9/cold_run_moadim.py`.

**What the chapter says.** The Sabbath; the Passover on the fourteenth of the first month and the seven days of unleavened bread; the sheaf of the first harvest waved on the morrow of the Sabbath and the count of seven weeks to the fiftieth day with its two loaves; the day of blowing on the first of the seventh month; the Day of Atonement on the tenth with souls afflicted; the feast of booths from the fifteenth for seven days, the four species taken on the first day, dwelling in booths.

**How it compiles.** Every appointed time's date, length and work-ban class is read off the verse's own tokens. The chapter uses two different phrases for the ban, "all work" and "servile work," and the code counts which phrase each day carries, which is how the Sabbath and the Day of Atonement separate from the festivals. The omer's arithmetic is computed from "seven whole weeks" and "fifty days." The affliction carries two sanctions in the ink, cutting off at 23:29 and destruction at 23:30. The four species are read with their grammatical numbers at 23:40. Eight cells: the work class, the Passover, the Day of Atonement, the omer, the animals brought on the bread, the two loaves, the day of blowing, and booths. The moves are the Sifra's: the morrow of the Sabbath as the festival's morrow by four routes, the first day overriding the Sabbath, the shofar imported from the Jubilee chapter.

**The lines on the tape.** A holy convocation proclaimed, the Passover offered between the evenings, the Day of Atonement kept, the harvest reaped, the omer brought and the count begun, the two loaves brought with their animals, dwelling in booths, the four species taken.

**What the law writes.** The daemon `law_moadim`, given at 23:1. Three effects were first registered from this chapter's verbs: counts the omer (a forty-nine-day timer on each person), dwells in booths (a seven-day timer), takes the four species (a status). Labor barred, rest required and sanctify the day are the convocation's writes; the Day adds cut off and destroyed.

**The links.** Out: the Passover runner (the paschal procedure and the leaven window), chapter 2 (the omer's grain source), the dispatcher (the lambs, the goat, the burnt offerings), and the calendar runner of Exodus 23 for the first fruits and the pilgrimage, marked transfer. One false edge: "the seventh Sabbath" at 23:16 belongs to the omer count, not the seventh year. In: twenty-three runners, among them chapter 16 (the same words at 16:29-31), the additional offerings of Numbers 28-29, Deuteronomy 16, and the second Passover as a parameter.

**The answer sheet.** Mishnah Sukkah, Rosh Hashanah, Menachot, Pesachim, Bikkurim, Chagigah and Megillah rows, each verified in its own ink.

**As a system.** The yearly schedule. The scene for this chapter runs on the exodus epoch, the year counted from the first of Nisan, and every appointed day fires its daemon on its date with its own ban class. Three of its effects are timers the clock carries for weeks.

### Leviticus 24:10-23 — the blasphemer and the talion

**Span and runner.** Leviticus 24:10-23 in `World/step9/cold_run_lev24.py`.

**What the verses say.** A man of mixed parentage blasphemes the Name in a fight; he is put in custody until the LORD's word is heard; the sentence: all who heard lay hands on him and the congregation stones him; then the laws: whoever curses his God bears his sin, whoever blasphemes the Name is stoned; who kills a man dies, who kills a beast pays; a blemish given is returned, fracture for fracture, eye for eye; and they stoned him as the LORD commanded.

**How it compiles.** The verses are compiled twice over. As history, the chapter's own case is four acts on the tape: the Name blasphemed, placed in custody, the sentence declared, stoned as commanded. The custody is read as a halt: the run stops on a case no standing law decides, and a declaration owed is written on the court's docket until the sentence arrives. As law, one cell, the talion: the curse gate, the killing pair (a man, death; a beast, payment), and the tariff, where "as he has done, so shall it be done to him" is carried as money per the compiled law of Exodus 21. This runner is the formula's home: its two pointers at 24:19 and 24:20 are internal, and other runners call here for the formula.

**What the law writes.** The daemon `law_lev24`, given at 24:10 and installed by the sentence declared, the first law in the book installed by a case rather than by the opening call. Stoned and bears his sin on the Name; put to death on the man struck dead; pays on the beast; the substitution operator on a blemish given.

**The links.** Twenty-nine runners are on file against this one, and most are false edges, kept on purpose: the Hebrew preposition for "in place of" and "under" looks like the talion formula and was tested and rejected at chapter 13, chapter 16, chapter 22, chapter 27 and across Exodus, Numbers and Deuteronomy. The real calls are from Exodus 21's ordinances, the refuge cities, and Deuteronomy's laws on persons and witnesses. One false edge out: Shelomith at 24:11 is the mother's name, not the peace offering.

**The answer sheet.** Mishnah Bava Kamma for the tariff as money, Makkot and Sanhedrin for the stoning.

**As a system.** An interrupt. The world runs, a case arrives that no installed law covers, the run halts with a debit on the court, a sentence arrives from the tent, the law is installed by that sentence, and the execution is the run citing it. The same halt appears three more times in the Torah: the wood gatherer, the second Passover, and the daughters of Zelophehad.

### Leviticus 25 — the sabbath of the land and the jubilee

**Span and runner.** Leviticus 25:1-55, with 27:1-8 and 27:16-25, in `World/step9/cold_run_yovel.py`, the compile that closed the book.

**What the chapter says.** Six years of sowing and the seventh a sabbath for the land; seven sabbaths of years, forty-nine, and the fiftieth proclaimed with the horn on the Day of Atonement as the jubilee, when every holding returns and every Hebrew slave goes free; sales of land priced by the years to the jubilee; the right of redemption; a house in a walled city redeemable for a year and then sold for ever; the Levites' cities always redeemable; no interest from a poor brother; the brother sold as a hireling, not as a slave, going out in the jubilee with his children; the brother sold to a stranger redeemed by his kin or going out in the jubilee.

**How it compiles.** Seventeen cells: the cycle (a year's class inside one jubilee period from the ink's arithmetic), the jubilee, the field sale, the house sale, overreaching, interest, the Hebrew slave, the valuation and the field valuation of chapter 27, the sabbatical, the interest's scope, the support duty, the manner of sale, the visibility of rigor, going out, the unredeemed arrival, and the field bought from a father. The forty-nine is computed from "seven sabbaths of years"; the two interest nouns are read as two; the walled city's year is a timer that ends in a status. Four effects were first registered from this chapter's verbs.

**The lines on the tape.** The land sown, the jubilee proclaimed, a field of the holding sold, a house sold, silver lent, a brother grown poor, a brother sold as a slave, a person's valuation vowed, a field consecrated.

**What the law writes.** The daemon `law_yovel`, given at 25:1 and installed by the entry into the land, an event that lies beyond the Torah's tape. On the Torah's run this daemon stands registered and silent, and a checkpoint confirms that no jubilee effect exists anywhere on the world; its cells are tested in their own scene world on the count epoch. Its effects: the jubilee frees (a world-clock timer that overrides even the pierced slave's "forever"), returns to his holding (a transfer back to the original holder), sold in perpetuity (a status after the walled house's year), holds a redemption right (a standing option), interest barred (a block), supports the kinsman (a debit), the sabbath of the land and the year of the jubilee (statuses the count's timer writes on the land), and the jubilee holds, a verdict written on the land after three recorded conditions are read: the horn sounded, the release proclaimed, all the inhabitants upon the land.

**The links.** Out: chapter 26 by a transfer edge, since the jubilee's third condition is a state the exile of chapter 26 undoes; the shekel's definition in Exodus 30, the seventh year of Exodus 23, and the Genesis sabbath, all reverse edges because those engines call here; and one edge to the Genesis family runner marked hypothesis, for "bequeath them to your sons." In: twenty-seven runners, among them chapter 27's substitution engine, chapter 19's interest (transfer), Deuteronomy's release and tithe laws, and three Genesis edges marked hypothesis, where the project reads Abraham's purchase and Jacob's testament with this chapter's vocabulary without a teacher on file.

**The answer sheet.** Mishnah Arakhin 4 and 7-9, Sheviit, Rosh Hashanah 1:1, Kiddushin 1:2, Bava Metzia 4-5.

**As a system.** A fifty-year clock on the land itself. The land has a ledger; the count writes statuses on it; sales write entitlements that mature on the fiftieth year; and the whole machine waits for one event, the entry into the land, that the Torah's tape never reaches.

### Leviticus 26 — the blessing, the curses, and the land's sabbaths

**Span and runner.** Leviticus 26:1-46 in `World/step9/cold_run_tochacha.py`.

**What the chapter says.** If you walk in My statutes: rain, harvest, peace, five chasing a hundred, the covenant established. If not: a cascade of punishments in stages, each "seven times for your sins" if you still will not hear, ending in exile; the land enjoying its sabbaths while it lies desolate, the years it was not released; then the confession, and the covenant with Jacob, Isaac and Abraham remembered, and the land remembered.

**How it compiles.** Eight cells: the covenant (26:3's three-part condition), the cascade, the measures, the scaling, the sabbath debt, the seventy-year timer, the jubilee count, and the recovery. The cascade is a five-gate state machine computed from the chapter's "and if" tokens: a gate is an "and if" verse that does not continue the one before it, and the four "seven" tokens mark the escalations. The land's sabbath clause at 26:34-35 is read with its pay verb: the desolation lasts as many years as releases were not kept.

**The answer sheet is not the Mishnah here.** It is the Writings' own run log: 2 Chronicles 36:21 quoting this very clause at its discharge, Jeremiah 25:11 and 29:10, Daniel 9:2, with the Talmud's recorded computations on them (Megillah 11b-12a, the seventy run three times from three epochs; Arakhin 12b-13a, the seventeen jubilees). One cell stands open and is printed, not graded: the seventy decomposed into unkept releases. The two cycle models yield 68 and 69 against the log's 70, and the recorded reconciliation is not on the local shelf.

**The lines on the tape.** The covenant kept, a warning refused, the people exiled and the land left, the iniquity confessed.

**What the law writes.** The daemon `law_tochacha`, given at 26:1 and installed by the covenant blood thrown at Exodus 24:8. Nine effects were first registered from this chapter: covenant upheld, chastised sevenfold (the escalation entry with its measure), land desolate (a status on the land), scattered among the nations (a transfer: the people's location moves), sabbath debt (a debit on the land's account, one release per seventh year worked), land repays its sabbaths (a timer, one year per owed release), confessed, iniquity paid, covenant remembered.

**The links.** Chapter 25 calls here for the exile that undoes the jubilee's third condition. The Genesis sabbath engine calls for "My Sabbaths you shall keep." Two false edges are kept: "a driven leaf" is not the burnt offering, "all these commandments" is not the unleavened bread, and "according to your sins" at 26:21 is the noun, not the sin offering. In: Deuteronomy's curses and the song, by reference.

**As a system.** A state machine with a debt that outlives the people's presence. The cascade advances by gates; the exile writes a debit on the land and starts a timer; the timer's length is the debt; the Writings record the timer firing, and the code is graded against that record rather than against a Mishnah.

### Leviticus 27 — valuations, substitution, devotion, tithes

**Span and runner.** Two runners: the valuation of persons (27:1-8) and of fields (27:16-25) in `cold_run_yovel.py`; the animal, the house, the firstborn, the devoted thing and the tithes (27:9-15, 27:26-34) in `World/step9/cold_run_temurah.py`.

**What the chapter says.** A vow of a person's valuation, fixed by sex and age; an animal vowed is holy and may not be exchanged, and if exchanged both are holy; an unfit animal is valued by the priest and redeemed with a fifth added; a house likewise; a field valued by its seed and the years to the jubilee; a firstborn cannot be vowed since it is the LORD's already; a devoted thing is most holy and a devoted person dies; the tithe of the land is the LORD's, redeemable with a fifth; the tenth animal under the rod is holy, not examined good or bad.

**How it compiles.** The valuation cells read the table by bracket and count the boundary year below; the field's fifty shekels per homer of seed is deducted by the remaining years; "twenty gerah shall be the shekel" at 27:25 is the Exodus 30:13 definition restated. The substitution engine has seven cells: consecrate, substitute, redeem, the fifth census (the fifth token appears five times in the chapter), devote, tithe, and the firstborn trick, the tradition's case of consecrating a firstling for a different offering.

**The lines on the tape.** A thing consecrated, a substitute declared, a consecrated thing redeemed, a thing devoted, the herd and the flock tithed.

**What the law writes.** The daemon `law_temurah`, given at 27:9. Consecrated is a status first registered from 27:9's "shall be holy." Substitution is the exchange's effect, with lashes. Adds the fifth is the debit; redeem or break is the unfit animal's route. The devoted thing writes most holy and due to the priest, the devoted person put to death.

**The links.** Out: the Passover runner for the firstling, chapter 25 for the valuation table and the tithe's naming, and one false edge: "passes under the rod" is a preposition, not chapter 24's talion. In: Genesis for Abram's tenth to Melchizedek and the ram caught in the thicket, graded here by reference; Korach's and the red heifer's chapters; Deuteronomy's tithe, firstling and condemned-city laws.

**The answer sheet.** Mishnah Temurah read whole, Arakhin 8, Bekhorot 9, and one row of Menachot.

**As a system.** Ownership transfer between two ledgers, the owner's and the sanctuary's, with a surcharge on the way back. The substitution rule is the clearest: an attempt to swap does not move holiness, it copies it, and the code writes consecrated on both.

---

## Part 4 — The book as a whole

**The map.** Twenty runners compile the twenty-seven chapters, and twenty-two daemons are installed at Leviticus verses. Several chapters share a runner because the text groups them: 1 with 3, 2 with the bird of 1, 4 with 10:8-20, 6 to 8, 12 with 15, 13 with the house of 14, 17 with 18 and 20, 21 with 22 and the lamp of 24, 25 with the valuations of 27.

**What installs a law.** Most of the book's daemons are installed by one line, the opening call from the tent at 1:1. The exceptions tell the design: chapters 8 and 9 are installed by the erection of the tabernacle in Exodus 40; chapter 21's priesthood by the sprinkling of the installation blood in chapter 8; chapter 24's talion by the sentence declared in its own case; chapter 25's jubilee by the entry into the land, beyond the Torah; chapter 26's covenant by the blood thrown at Sinai. A law begins when its text says its condition is met, not when its chapter is reached.

**The hubs.** The offering dispatcher of chapters 1 to 8 is called by forty-three runners across all five books. The sanctions of 17 to 20 are called by thirty-seven. The talion of chapter 24 has twenty-nine edges on file, most of them lookalikes tested and rejected. Nothing in Leviticus runs alone; later books call its code rather than restating it.

**The five kinds of edge.** Reference, where the ink names the link; transfer, where only a teacher did, and the project says so; hypothesis, where neither did and the project reads one chapter with another's vocabulary; reverse, where a cycle is avoided by running the call from the other side; false, where a lookalike was tested and rejected and kept so it is not proposed twice. Every edge in this report is one of these, and the file that holds them is `World/step9/dependency_dispositions.yaml`.

**Where the ledger operations live.** Timers are in chapters 6 (the fire, the eating window), 8 (the seven days), 12 and 15 (the clocks), 13 and 14 (the weeks), 16 (the year), 19 (the wage, the tree), 22 (the eighth day), 23 (the omer, the booths), 24 (the lamp, the bread), 25 (the fiftieth year) and 26 (the land's sabbaths). Transfers are in 14 (the bird over the field), 16 (the goat), 19 (the gifts), 25 (the return), 26 (the scattering) and 27 (the tithe). Blocks are in 7 (the rejection), 10 (the drunk priest), 12 (the holies), 19 (the mixtures), 21 and 22 (the blemished and the stranger), 25 (the interest). Heaven entries close every atonement clause and hold what no court can see: cut off, childless, bears his sin, the Name profaned, given to the heart.

**What is open, named here so it is not silent.**
- Leviticus 10:1-7, the death of Nadab and Abihu, has no span and no line of its own. It is cited by four runners.
- Chapter 26 has one cell printed and not graded: the seventy years decomposed into unkept releases, 68 or 69 against the log's 70, the recorded reconciliation not on the shelf.
- Chapter 8 is treated as the run of Exodus 29's specification by seven run-citation pointers, and the grading of that run against its spec is a filed debt.
- Chapter 25's daemon waits on an event beyond the Torah's tape; it is tested in its own scene world only.
- Chapter 11's probe of 11:42 targets a truncated form of the word for "belly" in the current text store, a toolchain finding deferred to the owner.

**What this is and is not.** It is a working model: twenty programs compiled from the Hebrew text, graded cell by cell against the tradition's own answer sheets, installed on one tape and replayed with the rest of the Torah under twelve gates. It is not a ruling on religious law, and every place where a teacher's reading rather than the ink supplied a link is labeled as such in the code.

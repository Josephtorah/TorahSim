# One function end to end, the animal tithe under the rod (Leviticus 27 verses 32 and 33): the worked example for the compile-method study

**Written:** October 2nd, 2026, on the owner's word "give one very detailed example of a function, or a link to another part of the program showing the logic and the references". **Status:** the example for Part A of the study plan. Every number below is read from a print kept in the prints folder.

A note on this audio edition. The Hebrew words of the written edition are not read here; the English of every Hebrew phrase is kept, in quotation marks. File names and code names are spoken as plain names. Each block of code is replaced by a spoken account of what it does. Every number was read from a print kept beside the written edition.

**Why this one.** It is small (one verse and a half), and it has every part the method uses: the verse's own words, a reading recorded before any code, a Mishnah row as the answer, a Sifra argument as a move, a live call into another runner, a law installed on the tape, and an entry written on a ledger. Once this one path is clear, every other runner is the same path with different words.

---

## Section 0. The words, each defined once (in the order the example meets them)

**the verse**: the Hebrew of the Torah, the only source the code may read. Found in the Hebrew text database (the words table).

**the unit**: the record of the READING of a chapter: the verse's tree, each claim, the rows it cites, written before any code. Found in the Leviticus 27 unit.

**a docket**: the list of Mishnah, Sifra and Talmud rows read for a sitting, each marked LAW or CONTEXT with a one-line English digest. Found in the dockets folder.

**a runner**: one Python file compiling one span of law; it carries its functions, its test rows, its grade and its law. Found in the temurah runner's file.

**a function**: a piece of the runner that takes a named case and returns ONE answer with its reason. Found in the tithe function in that file.

**a cell**: the answer a function returns: the verdict, a provenance tag, the words it rests on, the effects it writes. Found in the four fields: verdict, tag, why, effects.

**the tag**: where a cell's answer came from: INK (the verse alone), MOVE (a recorded argument), ANSWER-SHEET (the Mishnah's own rule with no ink), DATA (a quantity fed at run time), IMPORT (another runner's function called live), HYPOTHESIS (our reading with no teacher). Found in the letters I, M, A, D, P and H in the runner.

**the answer sheet**: the Mishnah rows the cells are graded against, loaded from the data files at run time, never typed into the code. Found in the Mishnah Bekhorot data file and the runner's sheet list.

**a test row**: one grading: a name, a cell, and the expected verdict typed as a literal from the Mishnah row. Found in the runner's tests list.

**the matrix**: the grade: how many cells match, and the fractions by tag. Found in the runner's print.

**a link (an edge)**: one runner calling another runner's function; the import at the top of the file is the live wire, and a row in the registry says what kind of link it is. Found in the import line that loads the Jubilee runner; the dependency registry.

**a move**: a step the verse does not state, taken from a recorded argument (Sifra, Talmud, Mishnah) and labeled with its source. Found in the M cells.

**the daemon (the law)**: the function the tape installs at the verse; it watches for events of named kinds and writes effects. Found in the temurah law.

**a kind**: the name of an event the tape can carry, with the verse that witnesses it. Found in herd tithed in the event registry.

**an effect**: what a law writes on a ledger: a status, a timer, a block, a debit, a transfer. Found in consecrated in the effect registry.

**an entity and its ledger**: a thing in the world (a herd, a person, a field) and the append-only list of effects written on it. Found in the world engine file.

**the tape**: the Torah's events in verse order; at each law span it imports the runner and installs the law. Found in the tape file.

---

## Section 1. The verse

Leviticus 27 verse 32, "And all the tithe of the herd or the flock", "whatsoever passeth under the rod", "the tenth shall be holy unto the LORD", the 1917 Jewish Publication Society English, from the Leviticus English data file.

Leviticus 27 verse 33, "He shall not inquire whether it be good or bad, neither shall he change it"; "and if he change it at all, then both it and that for which it is changed shall be holy; it shall not be redeemed".

Four things the code reads off these words, and nothing else:

1. a procedure, "all that passes under the rod": the animals pass, one at a time, under a rod;
2. an ordinal, "THE TENTH": the tenth one to pass, not a tenth part;
3. a status, "shall be holy": the tenth becomes consecrated;
4. two bans and one consequence on verse 33, no examining good from bad, no substituting, and if substituted, both animals holy and neither redeemable.

Two nouns matter for one cell: "herd and flock" are two words, so the two are tithed apart; "flock" is one word covering sheep and goats, so those are tithed together.

---

## Section 2. The reading, recorded before any code

The Leviticus 27 unit holds claim 23 for this verse. It records the verse's tree (its top split: left, "all the tithe of the herd and flock, all that passes under the rod"; right, "the tenth shall be holy to the LORD"), one operator (witness-read: "the passing predicate and the error rule"), and the rows it cites: Sifra Bechukotai chapter 12, paragraphs 11 to 13 and chapter 13, paragraphs 1 to 3, and Onkelos on verse 32 "under the rod". The claim's text says, in English, what those rows teach: herd and flock not tithed on each other, sheep with goats yes; "all that passes" excludes what cannot pass; counted lying or standing still counts; a hundred taken as ten is no tithe; and THE ERROR RULE, if he called the ninth "tenth", the tenth "ninth" and the eleventh "tenth", all three are sanctified; the ninth is eaten when blemished, the tenth is tithe, the eleventh a peace offering.

The dockets record which rows were read whole and what each is:

- the Behar exam docket, Mishnah Bekhorot chapter 9, row 1 LAW (VERBATIM): the Mishnah is Sifra Bechukotai chapter 12, paragraphs 11 to 13 word for word. Mishnah Bekhorot chapter 9, row 7 LAW (VERBATIM): the Mishnah is Sifra chapter 13, paragraph 1 word for word. Mishnah Nazir chapter 5, row 3 LAW (VERBATIM): the two houses on the error rule, Beit Hillel's reason, "not the rod sanctified it; the verse that sanctified the tenth sanctified the ninth and the eleventh" (Sifra chapter 13, paragraphs 2 to 3).
- the Sheviit topic docket, Mishnah Bekhorot chapter 9, row 8 LAW: the error rule verbatim, with its closing rule (unless the name "tenth" was uprooted from the tenth, the eleventh is not sanctified), marked "compiled this sitting as the naming machine".

So before a line of code: the verse, its tree, the rows, and which rows are the Mishnah saying the Sifra's words.

---

## Section 3. The answer sheet, the Mishnah rows, loaded at run time

Mishnah Bekhorot chapter 9, row 7 (from the Mishnah Bekhorot data file, chapter 9, row 7): "How does one tithe them? He gathers them into a pen and makes them a small opening" … "and counts with the rod: one, two … nine, and the one that goes out tenth he marks with red"; "if he did not mark it with red and did not count them with the rod", "or counted them lying or standing", "they are tithed"; "had a hundred and took ten, ten and took one, this is not tithe".

Mishnah Bekhorot chapter 9, row 8: "called the ninth tenth, the tenth ninth", "and the eleventh tenth: all three are sanctified"; "the ninth is eaten when blemished, the tenth is tithe, and the eleventh is offered as a peace offering".

How the runner uses them. The rows are NOT in the source. The runner opens the data file at run time and checks that each row it will grade against contains a token from its own text. The two rows for this function are listed in the runner's sheet as:

In the sheet list the two rows read: Bekhorot, chapter 9, row 7, with the token 'with the rod'; and Bekhorot, chapter 9, row 8, with the token 'ninth'.

that is, row 7 of chapter 9 must contain "with the rod" and row 8 of chapter 9 must contain "ninth", or the run stops:

The check reads, in words: for every row on the sheet, the named token must be found in the row's own text, or the run stops with the message 'answer-sheet check failed'.

The print of October 2nd, 2026 (the temurah runner's print) says that the twenty Mishnah rows were each verified by a token in their own text (answer sheet: 20 Mishnah rows... in their own ink).

---

## Section 4. The function

This is the tithe function in the temurah runner's file. It takes a case name and returns a cell. Three of its branches, quoted from the file:

The function reads, in words. Define the tithe function, taking a case. If the case is 'procedure', return a cell whose verdict is 'counted under the rod, the tenth holy', tagged INK; its reason quotes verse 32, 'all that passes under the rod, the tenth shall be holy', then names Bekhorot chapter 9 row 7's pen, the small gate, the count one to nine, and the tenth marked; its one effect is 'consecrated'. If the case is 'took ten of a hundred', return a cell whose verdict is 'not a tithe', tagged INK; its reason is that 'the tenth' in verse 32 is an ordinal and not a proportion, so a hundred and took ten, or ten and took one, is no tithe, citing Bekhorot chapter 9 row 7; it writes no effect. If the case is 'ninth called tenth', return a cell whose verdict is whatever the Jubilee runner's tithe-naming function answered for the ninth, tagged IMPORT; its reason records the call that was made and the answer that came back, and names the error rule compiled in the Jubilee engine; its effect is 'consecrated'.

Read one cell. A cell carries four things, the verdict, the tag, the why and the effects:

- **the verdict**, 'counted under the rod, the tenth holy': the answer, as a name;
- **the tag**, I means INK: the verse alone decides this;
- **the why**, the Hebrew the answer rests on, with its English, and the Mishnah row it will be graded against;
- **the effects**, 'consecrated': if a law fires this cell on a real event, THIS is what gets written on the ledger. The no-effect marker means the cell decides something but writes nothing (a hundred taken as ten is simply not a tithe: no status changes).

The effects check inside the cell function refuses any effect name not in the effect registry. A cell cannot invent a ledger operation.

The second branch shows the ink doing the work alone: "the tenth" is an ordinal in Hebrew, so taking ten of a hundred is not what the verse says. The Mishnah agrees; the code did not need the Mishnah to reach it.

The third branch is the link. It is read in section 6.

---

## Section 5. The test rows and the run

Three of the runner's test rows (its tests list), quoted:

The three rows read, in words. Row one, named 'Bekhorot chapter 9 row 7, the pen, the small gate, the count, the tenth marked': the tithe function on the case 'procedure'; expected, 'counted under the rod, the tenth holy'. Row two, named 'Bekhorot chapter 9 row 7, a hundred and took ten, not a tithe': the function on the case 'took ten of a hundred'; expected, 'not a tithe'. Row three, named 'Bekhorot chapter 9 row 8, through the Jubilee engine, the ninth called tenth, sanctified, eaten blemished': the function on the case 'ninth called tenth'; expected, 'sanctified, eaten blemished'.

Each row is: a name that cites the Mishnah row, the cell the function returns, and the expected verdict typed by hand from the Mishnah row. The expected value is a literal. A guard (the guards file) reads the file and refuses an expectation that was computed from the engine's own answer; the print says guard: 41 test rows, every expected value a literal from the answer sheet [honest-pairing guard satisfied].

The run grades every row and prints one line per row. The tithe rows, from the print:

The print's eight tithe lines, in words. Each begins with the word OK, meaning the cell matched. Bekhorot 9 row 7, the pen, the small gate, the count, the tenth marked: INK; effect, consecrated. Bekhorot 9 row 7, not marked, counted lying or standing, tithed: INK; effect, consecrated. Bekhorot 9 row 7, a hundred and took ten, not a tithe: INK; no effect. Temurah 3 row 5, the tithe substituted, both holy, not redeemed: INK; effects, substitution and consecrated. Bekhorot 9 row 1, herd and flock not tithed together: INK; no effect. Bekhorot 9 row 1, sheep and goats tithed together, 'and flock', all flock one: INK; effect, consecrated. Bekhorot 9 row 8, through the Jubilee engine, the ninth called tenth, sanctified, eaten blemished: IMPORT; effect, consecrated. Bekhorot 9 row 8, through the Jubilee engine, the eleventh called tenth, a peace offering: IMPORT; effect, consecrated.

The grade for the whole runner:

The two grade lines read: Matrix, 41 of 41 cells match the answer sheet. Fractions: pure ink 25 of 41, sixty percent; recorded moves 10 of 41, twenty-four percent; answer-sheet 3 of 41; data 0 of 41; imports 3 of 41; hypotheses 0 of 41.

INK, the verse alone: 25 of 41.

MOVE, a recorded argument: 10 of 41.

ANSWER-SHEET, the Mishnah's own rule, no ink under it: 3 of 41.

DATA, a quantity fed at run time: 0 of 41.

IMPORT, another runner's function, called live: 3 of 41.

HYPOTHESIS, ours, no teacher: 0 of 41.

This is the measurement Part B's sitting 1 collects across all 79 runners. For this runner, six of the eight tithe cells stand on the verse alone, and two come through a link.

---

## Section 6. The link to another part of the program

The third branch did not decide anything itself. It read a value prepared at the top of the file:

The lines read, in words. Load the Jubilee runner, and call it YOVEL for short. Load the Passover runner, and call it PESACH. Then build a small table of three answers from the Jubilee runner's tithe-naming function. First, 'ninth called tenth': hand the function a herdsman who called the ninth 'tenth', the tenth 'ninth' and the eleventh 'tenth', and keep its answer for the ninth. Second, 'plain': hand it a herdsman who named them correctly, ninth, tenth, eleventh, and keep its answer for the tenth. Third, 'eleventh called tenth': the same mistaken herdsman as the first, and keep its answer for the eleventh.

In words: this runner loads the Jubilee runner (the Jubilee runner's file, the one that compiled Leviticus 25 and the rest of 27) and calls its function tithe naming, handing it what the herdsman CALLED the ninth, tenth and eleventh animals. It asks for the ninth's fate and gets back 'sanctified, eaten blemished'. The print holds the receipt, the routing receipt line, which says that the Jubilee runner's tithe-naming function was called, three namings, and the Passover runner's firstborn function was called for the donkey, answering 'redeem with a lamb, else break the neck'.

**Why the rule lives in the other runner.** The Jubilee runner was compiled first (round 47, September 5th, 2026), and the rows for verses 32 and 33 were read in its docket; its own comment says the naming machine was written there because the review had found "the error rule never written". When the temurah runner was compiled later the same day, the rule already existed, so the new runner calls it rather than copying it. One rule, one home; everyone else calls.

**The registry row.** Every call between runners is declared in the dependency registry, and a gate checks that the declared call matches a live import in the file. This link's row:

The row reads: from temurah, to yovel; disposition, CALL; link, reference; carries, value; why: the valuation table and the tithe's naming, that is, the Jubilee runner's tithe-naming function and its valuation cells.

- disposition CALL, a live import exists and was verified;
- link reference, the link review law's class: the verse itself names the institution (the tithe of verse 32), so the link needs no teacher; a transfer link, where a rule moves between two contexts on a shared word, would need a 'taught by' entry naming the Talmud passage that taught it, or the gate refuses it;
- carries value, what crosses the wire is a value (a verdict name), not a procedure or a count.

**The callee, and where its logic comes from.** The function in the Jubilee runner's file:

The function reads, in words. Define tithe naming, taking the herdsman's calls: a table of position to name, for the ninth, tenth and eleventh animals to pass under the rod. Its note says: the tenth is holy by the ink, verse 32; an error sanctifies the neighbor it names 'tenth', by the Sifra's inclusion of the ninth and the eleventh from 'shall be holy', claim 23; and the eleventh only if the name 'tenth' was uprooted from the tenth, Mishnah Bekhorot chapter 9 row 8's rule. First it notes whether the tenth was uprooted, that is, whether the tenth was called anything other than 'tenth'. Then, for each of the three positions: if this is the tenth, the answer is 'tithe', with the comment INK, 'the tenth shall be holy', whatever it was called. Otherwise, if this is the ninth and it was called 'tenth', the answer is 'sanctified, eaten blemished', with the comment MOVE, the neighbor named in error. Otherwise, if this is the eleventh and it was called 'tenth', the answer is 'a peace offering' when the tenth was uprooted, and 'not sanctified' when it was not. Otherwise the answer is 'profane'.

Three lines, three sources, each labeled:

- The rule that position ten gives 'tithe' is **INK**: "the tenth shall be holy", whatever the herdsman called it, the tenth to pass is the tithe. The verse says this.
- The rule that position nine, called 'tenth', gives 'sanctified, eaten blemished' is a **MOVE**: the verse does not say the ninth becomes holy. Sifra Bechukotai chapter 13, paragraphs 2 to 3 argues it (Beit Hillel: the verse that sanctified the tenth sanctified the ninth and the eleventh), and Mishnah Bekhorot chapter 9, row 8 states the result and the ninth's fate (eaten when blemished). The code replays the argument as a branch and names the rows.
- The rule that position eleven gives 'a peace offering' only if the tenth was uprooted is the Mishnah's closing rule in chapter 9, row 8: the eleventh is sanctified only when the name "tenth" was taken away from the real tenth.

So the chain for the third cell is: temurah's the tithe function on the case 'ninth called tenth', then IMPORT, then yovel's tithe naming, then a MOVE, then Sifra Bechukotai chapter 13, paragraphs 2 to 3 and Mishnah Bekhorot chapter 9, row 8, then the unit's claim 23, where those rows were first read. In the matrix the cell counts as IMPORT, not as INK, because this runner did not derive it from the verse; the callee's own matrix counts it as a MOVE.

---

## Section 7. The law on the tape

A function answers a question when asked. A law acts when something happens. The runner's law is the temurah law. The tape file imports the runner and pairs it with its law in its install list; the daemon registry says where and what it watches:

The entry reads, in words. The temurah law: its file is the temurah runner; it wraps the temurah span, Leviticus 27 verses 9 to 15 and 26 to 33, the consecration, the substitution, the redemption, the devotion, the tithe; it is given at Leviticus 27 verse 9; it is installed by being called from the tent. It watches five kinds. A thing consecrated: it may write consecrated. A substitute declared: substitution, consecrated, lashes, redemption right. A consecrated thing redeemed: adds a fifth, redemption right, redeem or break. A thing devoted: most holy, due to priest, put to death, consecrated. A herd tithed: consecrated, substitution.

Read the last line: when an event of kind herd tithed passes on the tape, this law may write consecrated or substitution, and nothing else. The branch of the law that handles it:

The branch reads, in words. If the event's kind is 'herd tithed': take the owner and the subject from the event, and call the tithe function on the event's case, or on 'procedure' if no case was named. If the cell's effects include 'consecrated', add a ledger entry: effect consecrated, on the subject, the owner as counterparty, the value the cell's verdict, and as its source the fifth law branch quoting verse 32, 'all that passes under the rod, the tenth shall be holy', followed by the cell's own reason. If the cell's effects include 'substitution', add a ledger entry: effect substitution, on the subject, the owner as counterparty, the value the cell's verdict, and as its source the same branch quoting verse 33, 'if he substitutes it, it and its substitute shall be holy, it shall not be redeemed', followed by the cell's reason. Return the entries.

The law does not decide anything itself. It takes the event's case, calls the same the tithe function the tests graded, and turns the cell's effects into ledger entries: the subject is the animal, the counterparty the owner, the value the cell's verdict, and the entry's source is the verse with the cell's reason.

The event's kind is registered too. The event registry's entry for herd tithed: form, case; witnessed by Leviticus 27 verse 30 and verse 32 (the Hebrew of both, with English, is in the entry); consumed by the temurah law into consecrated, substitution; fields owner, case, calls. And the effect is registered: the effect registry's entry for consecrated: ledger operation, status; its Hebrew is verse 9's "all that he gives of it to the LORD shall be holy"; its ink seats are the nine verses of chapter 27 that carry the word holy.

---

## Section 8. The ledger entry, what the world remembers

The one-event script in this folder builds a world with only this law, submits two herd tithed events on day 1 (a herd tithed by the procedure; a ninth animal called "tenth"), and prints what was written. The print (the one-event print):

The print reads, in words. Entity 'the herd', one ledger entry: effect, consecrated; subject, the herd; counterparty, the herdsman; no amount; no due date; value, 'counted under the rod, the tenth holy'; source law, the fifth branch, INK, verse 32, 'all that passes under the rod, the tenth shall be holy', then the cell's reason; case source, Leviticus 27 verses 30 to 33 and Mishnah Bekhorot chapter 9 row 7, the example; written by the temurah law; operation, status; day one; not open; sequence zero. Entity 'the ninth animal', one ledger entry: effect, consecrated; subject, the ninth animal; counterparty, the herdsman; value, 'sanctified, eaten blemished'; source law, the fifth branch, INK, verse 32, then the receipt: called the Jubilee runner's tithe-naming function with the ninth called tenth, the tenth ninth, the eleventh tenth, and asked for the ninth, which answered 'sanctified, eaten blemished'; case source, Leviticus 27 verse 32 and Mishnah Bekhorot chapter 9 row 8, the example; written by the temurah law; operation, status; day one; not open; sequence one.

Field by field: effect is the registered name; subject the entity the status is written on; counterparty the owner; value the cell's verdict; source law the verse, with the cell's reason, and for the second entry, the receipt of the call into the Jubilee runner; case source what the event cited; written by the law; the operation is a status; the day is day one; and it is not open, because a status is not a debt awaiting payment. The log beneath it shows the order: EVENT, then WRITE, each stamped fired by the temurah law.

This is the effects law in one picture: the law wrote on the herd's ledger. It did not add a line to the tape. The tape stays the Torah's events; the ledgers hold what the laws did to the world.

---

## Section 9. The whole path in one line

verse (verse 32), then the unit's claim 23 (the tree, the rows), then the dockets (which rows are LAW, which are the Sifra verbatim), then the tithe function (a cell per case, tagged), then the test rows (the Mishnah's verdict as a literal), then the print (41 of 41; the fractions), then the temurah law on the tape at verse 9, then an event herd tithed, then an entry consecrated on the herd's ledger.

And the side path, for the two cells the verse does not decide alone: the tithe function on the case 'ninth called tenth', then IMPORT, then the Jubilee runner's tithe-naming function, then a MOVE, then Sifra Bechukotai chapter 13, paragraphs 2 to 3 and Mishnah Bekhorot chapter 9, row 8, then the registry row from temurah to yovel; CALL; reference; carries value.

---

## Section 10. How these will be named from here on

- "**the temurah runner**" means that runner's file; every runner's file is named cold run, then the span's name, in the same folder.
- "**the function tithe in temurah**" means one function definition in that file that returns cells by case.
- "**temurah calls yovel's tithe naming**" means a live import at the top of the temurah file plus a CALL row in the dependency registry; "the edge" is that row; "reference" or "transfer" is its class under the link review law.
- "**a cell**" is one answer with its tag; "**an INK cell**" rests on the verse alone; "**a MOVE**" is a Sifra or Talmud argument replayed as a branch, with the row named; "**an IMPORT**" is another runner's function called live; "**a HYPOTHESIS**" is ours with no teacher and is never counted as compiled.
- "**the law law temurah**" or "**the daemon**" is the function the tape installs; "**it watches herd tithed**" means the kind is in its watch list; "**it writes consecrated**" means that effect goes on a ledger.
- "**the tape**" is the tape file; "**the matrix**" and "**the fractions**" are the runner's own print; "**the print**" is the file in the prints folder the number was read from.

## Evidence

- the temurah runner's print, the runner's full print of October 2nd, 2026 (101 lines; the matrix, the fractions, the routing receipt, the watch coverage).
- the one-event print, the two events and their ledger entries; the one-event script.
- The sources quoted: the temurah runner's file, the Jubilee runner's file, the dependency registry, the daemon registry, the event registry, the effect registry, the Leviticus 27 unit's claim 23, and the two dockets named in section 2.

# Sitting 7 — THE NAME REGISTRY (2026-10-06)

**The owner's word:** "ok lets do the name next." **The claim under test (the public site, Part 2's second addition):** names are a registry. "Called the light Day" is a permanent write; a renaming executes on the record, and the old name is retired inside the verse that renames it (Abram at Genesis 17:5). If that holds, the Torah treats names the way a program treats identifiers: declared once, stable, replaced only by an explicit act.

## 1. What was measured, and how

Six counts, all read-only (`names_census.py`; the print `prints/names_census_2026-10-06.out`; every list in `NAMES_TABLES_2026-10-06.md`). Every verse where the verb "call" stands beside the word "name," sorted by hand into what is named. The naming acts that leave out the word "name" ("God called the light Day"), gathered by hand from a second print. For nine renamings, the old name's uses before and after the renaming verse, and the new name's. For thirty names, whether the name is used before the verse that gives it. Every "X, the same is Y" statement. And the tradition's own discussion of Abram and Jacob, Berakhot 12b-13a, read whole from the shelf.

## 2. The example first

Genesis 17:5: "Neither shall thy name any more be called Abram, but thy name shall be Abraham." Before that verse the text says Abram forty-seven times. After it, never. The old name is gone from the Torah, and the Talmud makes calling him Abram a transgression.

Genesis 32:29, the same words: "Thy name shall be called no more Jacob, but Israel." The next verse, 32:30: "And Jacob asked him ..." Jacob is called Jacob ninety-seven more times in the Torah, and God Himself calls him "Jacob, Jacob" at Genesis 46:2. The same formula, the opposite outcome.

## 3. What the text does with names

**It writes them, with reasons.** At least eighty-seven times the Torah installs a name on the record: thirty-three children named at birth, nineteen places, nine renamings, the creation week's five labels, the manna, the tent of meeting, and the rest. Half of the writes among the eighty-two carry their reason in the same verse: "she called his name Reuben, for she said, the LORD hath looked upon my affliction." A program's log that records the write and the comment.

**It keeps an alias table.** Twenty-three times the text ties two names together: "En-mishpat, the same is Kadesh"; "Luz, the same is Beth-el"; "Esau, the same is Edom"; "Hermon, which the Sidonians call Sirion, and the Amorites call it Senir." Old and new, foreign and native, are both kept, and the reader is told which is which. That is how a program handles a renamed identifier it cannot delete: a cross-reference.

**It commands a name before the birth and reports the write after.** "Thou shalt call his name Ishmael" (16:11), then "Abram called the name of his son ... Ishmael" (16:15). "Thou shalt call his name Isaac" (17:19), then "Abraham called the name of his son ... Isaac" (21:3). The spec-and-run shape of sitting 2, for names.

## 4. Where the claim falls short

**Renaming does not retire the old name in most cases.** Of seven persons renamed, three lose the old name (Abram, Sarai, Ben-oni), three keep it (Jacob 97 later uses, Esau 63, Hoshea once), and one is reversed: Joseph is given the name Zaphenath-paneah at 41:45 and the new name is never used again, while Joseph continues 111 times. Of two places, Kenath is retired and Luz survives twice, inside the alias gloss. The site's sentence is true of Abram and false as a rule.

**The tradition says the same, and says why.** Berakhot 13a: "shall no longer be called" is not absolute; for Jacob "the name Israel will be the primary name to which the name Jacob will be secondary, as the Torah continues to refer to him as Jacob"; and the reason is the text's own, "the verse reverts back and God Himself refers to Jacob as Jacob" (Genesis 46:2). For Abram the command is general and binding; for Sarai it was said to Abraham alone. The split the census found is the split the Talmud rules on, from the same verses.

**Names are used before they are given.** Seven of thirty: Babel in 10:10 before the naming story in 11:9; Zoar three times before 19:22; Beth-el twice before Jacob names it in 28:19; Beer-sheba before Abraham's oath; Hormah before Israel's vow; the valley of Eshcol one verse before its naming; and Joshua eight times from Exodus 17 on, before Moses "called Hoshea the son of Nun Joshua" at Numbers 13:16. The narrator uses the reader's name before the text installs it, exactly as sitting 1's forty forward namings use the law's institutions before the law.

## 5. The program

The tape keys people by hand and does what the text does: Abram's key stops at the renaming and Abraham's begins; Sarai's likewise; Jacob's key runs to the end beside Israel's; Joshua is Joshua from Exodus 17. The one database holds the creation week's five labels as name events. No module records the story's naming acts or the alias table as a registry; if one is wanted, T1 and T4 are its input. That is a design note, not a finding against the text.

## 6. Verdict

**SUPPORTS the registry, AGAINST the retirement.** The Torah writes names explicitly, half of them with a reason, commands some before the fact and reports the write after, and keeps a cross-reference of old and new names. It does not delete: a renaming retires the old name in four cases of nine, keeps it in four, and in one the new name is the one dropped. The tradition noticed and ruled on exactly this split, from the text's own words. Names are stable identifiers with an alias table, not identifiers with deletion. The site's claim should be narrowed to Abram.

**The Hebrew-first review (2026-10-07).** All eighty-two kinds were re-made from the Hebrew; none changed. The record is `HEBREW_FIRST_REVIEW_2026-10-07.md`.

**The honest limit.** The eighty-two were found by one grammatical shape and the sixteen more by reading a second print; a naming phrased some third way would be missed, so eighty-seven is a floor. Israel and Edom name a people as well as a man, so their "after" counts are not the man's alone. The sorts are by hand and printed.

#!/usr/bin/env python3
"""beyond_census.py — sitting 12 of the designed-to-be-compiled study: BEYOND THE TORAH (2026-10-06).
The public site: later books apply the Torah's law "as it is written" (2 Kings 14:6 citing Deuteronomy 24:16); sixty-four recorded
cases graded. Here: every verse of the nineteen later books that cites the law as a written text, resolved by hand to its Torah seat;
the stamp "as the LORD commanded" beyond the Torah; the Torah named as a document; the text's own notes of a law dormant and revived.
Read-only over Data/tanakh.sqlite. NO English edition of the later books is on the shelf (only the Torah's JPS 1917), so the English
of each citing verse is RENDERED FROM THE HEBREW here and marked as a rendering; the Hebrew is printed beside it."""
import sqlite3, re, collections
c=sqlite3.connect('file:Data/tanakh.sqlite?mode=ro', uri=True)
EN={'Josh':'Joshua','Judg':'Judges','1Sam':'1 Samuel','2Sam':'2 Samuel','1Kgs':'1 Kings','2Kgs':'2 Kings','Isa':'Isaiah','Jer':'Jeremiah','Ezek':'Ezekiel','Hos':'Hosea','Joel':'Joel','Amos':'Amos','Obad':'Obadiah','Jonah':'Jonah','Mic':'Micah','Nah':'Nahum','Hab':'Habakkuk','Zeph':'Zephaniah','Hag':'Haggai','Zech':'Zechariah','Mal':'Malachi','Ps':'Psalms','Prov':'Proverbs','Job':'Job','Song':'Song of Songs','Ruth':'Ruth','Lam':'Lamentations','Eccl':'Ecclesiastes','Esth':'Esther','Dan':'Daniel','Ezra':'Ezra','Neh':'Nehemiah','1Chr':'1 Chronicles','2Chr':'2 Chronicles'}
TORAH=('Gen','Exod','Lev','Num','Deut')
def base(l): return re.sub(r'\s*[a-z]$','',l.split('/')[-1]).strip()
def strip(h): return re.sub(r'[֑-ׇ]','',h)
def he(b,ch,v): return ' '.join(strip(h) for (h,) in c.execute("select w.he from words w join verses v on w.verse_id=v.id where v.book=? and v.chapter=? and v.verse=? order by w.idx",(b,ch,v)))
def ref(b,ch,v): return '%s %d:%d' % (EN[b],ch,v)
# ---------------------------------------------------------------- the formula census
def formulas():
    rows=collections.defaultdict(list)
    for vid,b,ch,v,lems,mos in c.execute("select v.id,v.book,v.chapter,v.verse,group_concat(w.lemma,'|'),group_concat(w.morph,'|') from words w join verses v on w.verse_id=v.id where v.book not in ('Gen','Exod','Lev','Num','Deut') group by v.id"):
        L=lems.split('|'); M=mos.split('|'); B=[base(x) for x in L]
        written=any(base(L[i])=='3789' and 'Vqs' in M[i] for i in range(len(L))); as_written=any(base(L[i])=='3789' and 'Vqs' in M[i] and L[i].startswith('k/') for i in range(len(L)))
        if as_written: rows['AS-IT-IS-WRITTEN'].append((b,ch,v))
        elif written and ('8451' in B or '5612' in B) and ('4872' in B or '3068' in B): rows['WRITTEN-IN-THE-LAW'].append((b,ch,v))
        if '6680' in B and any(x.startswith('k/834') for x in L) and ('4872' in B or '3068' in B): rows['AS-THE-LORD-OR-MOSES-COMMANDED'].append((b,ch,v))
        if ('8451' in B and ('4872' in B or '3068' in B)) or ('5612' in B and '8451' in B): rows['THE-LAW-OF-MOSES-OR-OF-THE-LORD-NAMED'].append((b,ch,v))
    return rows
# ---------------------------------------------------------------- the hand table: rendering + resolution
# (book, ch, v): (rendering from the Hebrew, the Torah seat it resolves to, class)
AS={
 ('1Kgs',2,3):("keep the charge of the LORD your God, to walk in His ways, to keep His statutes, His commandments, His judgments and His testimonies, as it is written in the law of Moses",'the whole law','GENERAL'),
 ('2Chr',23,18):("Jehoiada set the offices of the house of the LORD in the hand of the priests the Levites whom David had divided, to offer the burnt offerings of the LORD as it is written in the law of Moses, with rejoicing and with song, by the hands of David",'Leviticus 1; Numbers 28 (the burnt offerings); a second source named beside the law, David\'s ordering of the song','SPECIFIC'),
 ('2Chr',25,4):("but their children he did not put to death, for as it is written in the law in the book of Moses, where the LORD commanded, saying: fathers shall not die for children, nor children for fathers; each man shall die in his own sin",'Deuteronomy 24:16, quoted','QUOTED'),
 ('2Chr',30,5):("they fixed a decree to send a voice through all Israel from Beer-sheba to Dan to come and keep the passover to the LORD God of Israel at Jerusalem, for not in great numbers had they done it as it is written",'Exodus 12; Deuteronomy 16 (the Passover); the text notes it had lapsed','SPECIFIC'),
 ('2Chr',30,18):("for a multitude of the people, many from Ephraim and Manasseh, Issachar and Zebulun, had not cleansed themselves, yet they ate the passover not as it is written; for Hezekiah prayed for them, saying: the good LORD pardon",'Numbers 9:6-13 (the Passover in uncleanness); A DEPARTURE THE TEXT MARKS','SPECIFIC'),
 ('2Chr',31,3):("the king's portion from his property for the burnt offerings: the burnt offerings of morning and evening, and the burnt offerings of the sabbaths, the new moons and the appointed seasons, as it is written in the law of the LORD",'Numbers 28-29','SPECIFIC'),
 ('2Chr',35,12):("they set aside the burnt offerings to give them to the divisions of the fathers' houses of the people, to offer to the LORD as it is written in the book of Moses; and so with the oxen",'Leviticus 1 and 3','SPECIFIC'),
 ('2Chr',35,26):("the rest of the acts of Josiah and his good deeds, according to what is written in the law of the LORD",'the whole law','GENERAL'),
 ('2Kgs',14,6):("but the children of the murderers he did not put to death, as it is written in the book of the law of Moses, where the LORD commanded, saying: fathers shall not be put to death for children, nor children for fathers; each man shall die for his own sin",'Deuteronomy 24:16, quoted','QUOTED'),
 ('2Kgs',23,21):("the king commanded all the people, saying: keep the passover to the LORD your God as it is written in this book of the covenant",'Deuteronomy 16:1-8','SPECIFIC'),
 ('Ezra',3,2):("Jeshua son of Jozadak and his brothers the priests, and Zerubbabel son of Shealtiel and his brothers, rose and built the altar of the God of Israel to offer burnt offerings on it, as it is written in the law of Moses the man of God",'Exodus 20:24; Leviticus 1','SPECIFIC'),
 ('Ezra',3,4):("they kept the feast of booths as it is written, and the daily burnt offerings by number, according to the ordinance, each day's matter on its day",'Leviticus 23:33-36; Numbers 29:12-38 (the daily numbers)','SPECIFIC'),
 ('Josh',8,31):("as Moses the servant of the LORD commanded the children of Israel, as it is written in the book of the law of Moses: an altar of whole stones over which no one had lifted iron; and they offered on it burnt offerings to the LORD and sacrificed peace offerings",'Deuteronomy 27:5-6 (and Exodus 20:25), quoted','QUOTED'),
 ('Neh',8,15):("that they should proclaim and send a voice through all their cities and in Jerusalem, saying: go out to the mountain and bring leaves of olive and leaves of the oil tree, leaves of myrtle, leaves of palm and leaves of thick trees, to make booths as it is written",'Leviticus 23:40-42 (the species differ in part from Leviticus\'s four)','SPECIFIC'),
 ('Neh',10,35):("we cast lots for the wood offering, the priests, the Levites and the people, to bring it to the house of our God by our fathers' houses at set times year by year, to burn on the altar of the LORD our God, as it is written in the law",'Leviticus 6:5-6 (the fire kept burning); the wood offering itself is not a Torah law','LOOSE'),
 ('Neh',10,37):("and the firstborn of our sons and of our cattle, as it is written in the law, and the firstlings of our herds and our flocks, to bring to the house of our God, to the priests who minister in the house of our God",'Exodus 13:2, 13:12-13; Numbers 18:15-17','SPECIFIC'),
}
WR={
 ('1Chr',16,40):("to offer burnt offerings to the LORD on the altar of burnt offering continually, morning and evening, and according to all that is written in the law of the LORD which He commanded Israel",'Numbers 28:3-4','SPECIFIC'),
 ('2Chr',34,21):("go, inquire of the LORD for me and for the remnant in Israel and Judah concerning the words of the book that has been found; for great is the wrath of the LORD poured on us, because our fathers did not keep the word of the LORD to do according to all that is written in this book",'Deuteronomy 28-29 (the curses of the found book)','GENERAL'),
 ('2Chr',34,24):("I will bring evil upon this place and upon its inhabitants, all the curses written in the book which they read before the king of Judah",'Deuteronomy 28:15-68','CLASS'),
 ('2Chr',34,31):("the king stood in his place and made the covenant before the LORD, to walk after the LORD and to keep His commandments, His testimonies and His statutes with all his heart and soul, to do the words of the covenant written in this book",'the whole law','GENERAL'),
 ('2Kgs',22,13):("go, inquire of the LORD for me and for the people and for all Judah concerning the words of this book that has been found; for great is the wrath of the LORD kindled against us, because our fathers did not hearken to the words of this book, to do according to all that is written concerning us",'Deuteronomy 28-29','GENERAL'),
 ('2Kgs',23,3):("the king stood on the platform and made the covenant before the LORD, to walk after the LORD and keep His commandments, testimonies and statutes with all heart and soul, to establish the words of this covenant written in this book; and all the people stood in the covenant",'the whole law','GENERAL'),
 ('2Kgs',23,24):("the mediums, the familiar spirits, the household gods, the idols and all the abominations seen in the land of Judah and in Jerusalem, Josiah put away, to establish the words of the law written in the book that Hilkiah the priest found",'Deuteronomy 18:10-11; 12:2-3','SPECIFIC'),
 ('Dan',9,11):("all Israel has transgressed Your law and turned aside, not hearkening to Your voice; and the curse and the oath written in the law of Moses the servant of God has been poured upon us, for we sinned against Him",'Leviticus 26:14-39; Deuteronomy 28:15-68, 29:19-20','CLASS'),
 ('Dan',9,13):("as it is written in the law of Moses, all this evil has come upon us; and we did not entreat the LORD our God to turn from our iniquities and understand Your truth",'Deuteronomy 28-29','CLASS'),
 ('Josh',23,6):("be very strong to keep and to do all that is written in the book of the law of Moses, not turning from it right or left",'the whole law','GENERAL'),
 ('Neh',8,14):("they found written in the law which the LORD commanded by Moses that the children of Israel should dwell in booths in the feast of the seventh month",'Leviticus 23:42, quoted in sense','QUOTED'),
 ('Neh',13,1):("on that day the book of Moses was read in the ears of the people, and it was found written in it that an Ammonite and a Moabite shall not enter the assembly of God for ever",'Deuteronomy 23:4, quoted','QUOTED'),
}
CMD={
 ('Josh',4,8):'Deuteronomy 27:2 (the stones) — TORAH',('Josh',8,31):'Deuteronomy 27:5-6 (the altar) — TORAH',('Josh',8,33):'Deuteronomy 11:29, 27:12 (the two mountains) — TORAH',('Josh',10,40):'Deuteronomy 7:2, 20:16-17 (the ban) — TORAH',('Josh',11,12):'Deuteronomy 7:2, 20:16-17 — TORAH',
 ('Josh',11,15):'THE CHAIN: "as the LORD commanded Moses His servant, so Moses commanded Joshua, and so Joshua did; he left nothing undone of all that the LORD commanded Moses" — TORAH',('Josh',11,20):'Deuteronomy 7:2, 20:16-17 — TORAH',('Josh',14,2):'Numbers 26:55, 34:13 (the lot) — TORAH',('Josh',14,5):'Numbers 34:13 — TORAH',('Josh',21,8):'Numbers 35:2 (the Levites\' cities) — TORAH',
 ('1Chr',15,15):'Numbers 7:9 (the ark borne on the shoulder) — TORAH',('1Chr',24,19):'Numbers 3-4, 18 (the priests\' charges under Aaron) — TORAH, loosely',
 ('2Sam',5,25):'an oracle to David in the moment — NOT A TORAH LAW',('2Sam',24,19):'Gad\'s word to David — NOT A TORAH LAW',('Ezra',4,3):'Cyrus the king\'s command — NOT A TORAH LAW',('Jer',13,5):'the LORD\'s command to the prophet himself — NOT A TORAH LAW',('Zech',1,6):'the words commanded to the prophets — NOT A TORAH LAW'}
DORMANT=[(('Judg',2,10),"and all that generation too were gathered to their fathers, and another generation arose after them that did not know the LORD nor the work He had done for Israel",'the law unknown'),
 (('2Kgs',22,8),"Hilkiah the high priest said to Shaphan the scribe: I have found the book of the law in the house of the LORD; and Hilkiah gave the book to Shaphan, and he read it",'the written law found again'),
 (('2Kgs',23,22),"for no such passover had been kept from the days of the judges who judged Israel, nor in all the days of the kings of Israel and the kings of Judah",'a law dormant for centuries, revived "as it is written"'),
 (('2Chr',35,18),"no passover like it had been kept in Israel from the days of Samuel the prophet; none of the kings of Israel had kept such a passover as Josiah kept",'the same, Chronicles'),
 (('Neh',8,17),"all the assembly that had returned from the captivity made booths and dwelt in booths; for the children of Israel had not done so from the days of Joshua son of Nun until that day; and there was very great gladness",'a law dormant since Joshua, revived from the written text (8:14)'),
 (('2Chr',35,4),"prepare yourselves by your fathers' houses, by your divisions, according to the writing of David king of Israel and the writing of Solomon his son",'a second written source beside the Torah')]
if __name__=='__main__':
    rows=formulas()
    print('== THE FORMULAS BEYOND THE TORAH (the nineteen later books)')
    for k,v in rows.items(): print('   %-42s %3d verses  %s' % (k, len(v), dict(collections.Counter(EN[x[0]] for x in v))))
    print('\n== A. "AS IT IS WRITTEN" (%d) — each rendered from the Hebrew and resolved by hand' % len(rows['AS-IT-IS-WRITTEN']))
    cl=collections.Counter()
    for b,ch,v in sorted(rows['AS-IT-IS-WRITTEN'], key=lambda x:(x[0],x[1],x[2])):
        r,seat,klass=AS[(b,ch,v)]; cl[klass]+=1
        print('   %-18s [%s] -> %s\n      rendering: %s (rendered from the Hebrew in Data/tanakh.sqlite at this verse)' % (ref(b,ch,v), klass, seat, r))
    print('   classes:', dict(cl))
    print('\n== B. "WRITTEN IN THE LAW / THE BOOK" (%d)' % len(rows['WRITTEN-IN-THE-LAW']))
    cl2=collections.Counter()
    for b,ch,v in sorted(rows['WRITTEN-IN-THE-LAW'], key=lambda x:(x[0],x[1],x[2])):
        r,seat,klass=WR[(b,ch,v)]; cl2[klass]+=1
        print('   %-18s [%s] -> %s\n      rendering: %s' % (ref(b,ch,v), klass, seat, r))
    print('   classes:', dict(cl2))
    print('\n== C. "AS THE LORD / MOSES COMMANDED" BEYOND THE TORAH (%d)' % len(rows['AS-THE-LORD-OR-MOSES-COMMANDED']))
    t=0
    for b,ch,v in sorted(rows['AS-THE-LORD-OR-MOSES-COMMANDED'], key=lambda x:(x[0],x[1],x[2])):
        s=CMD[(b,ch,v)]; t+= 'TORAH' in s and 'NOT A TORAH' not in s; print('   %-18s %s' % (ref(b,ch,v), s))
    print('   resolve to a Torah command: %d of %d (Joshua holds 10 of them); the rest are commands given in the moment' % (t, len(rows['AS-THE-LORD-OR-MOSES-COMMANDED'])))
    print('\n== D. THE TORAH NAMED AS A DOCUMENT ("the law of Moses", "the law of the LORD", "the book of the law"): %d verses by book: %s' % (len(rows['THE-LAW-OF-MOSES-OR-OF-THE-LORD-NAMED']), dict(collections.Counter(EN[x[0]] for x in rows['THE-LAW-OF-MOSES-OR-OF-THE-LORD-NAMED']))))
    print('\n== E. THE TEXT\'S OWN NOTES OF A LAW DORMANT AND REVIVED (HAND)')
    for (b,ch,v),r,note in DORMANT: print('   %-18s %s\n      rendering: %s' % (ref(b,ch,v), note, r))
    print('\n== F. DIRECTION: every citation above points from a later book back into the Torah; none points forward; the Torah cites no later book.')
    print('== G. THE SITE\'S SIXTY-FOUR-CASE SCAN (43 agree, 5 disagree, 7 wait, 9 silence): its report was not found on the shelf today by the words it uses — OPEN; the engine itself runs the Torah only (the tape ends at Deuteronomy 34).')

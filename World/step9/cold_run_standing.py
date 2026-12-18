import os as _os
_ROOT = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..'))   # THE PORTABLE REPO (2026-09-15): the repo root from this file's own place
#!/usr/bin/env python3
# THE STANDING FUNCTION — who stands for whom (2026-10-14; THE_LOOP.md "THE STANDING FUNCTION — the design"; the census
# reviews/standing_function/CENSUS_standing_2026-10-14.md; the docket logic/oral_triage/standing_docket_2026-10-14.md).
# THE FINDING: in a law clause the text folds three jobs into one noun — "if the ox gore a SLAVE" (Exod 21:32) is the VALUE (who was struck),
# the SELECTOR (the clause that runs) and the STANDING (who receives for him: "thirty shekels of silver he shall give TO HIS MASTER"). The
# engine derived histories (the forewarned ox) but a human typed the standing: the slave's master in the victim slot (cold_run_mishpatim's
# scene), the heirs in the robbed father's (cold_run_naso's). This runner compiles the standing as ONE cold function over the five seats
# where the ink names who receives for a dependent party — Exod 21:22 (the woman's husband), 21:32 (the slave's master), 22:15-16 and
# Deut 22:28-29 (the girl's father), Num 5:7-8 (the wronged man, his redeemer, the priest) — with THE LADDER called from the inheritance
# runner (Num 27:8-11) for the dead and naso's own cell for the convert. THE LIVE HELPER holder_of reads the party's statuses off the
# ledger first (belongs_to_the_master, under_her_husband — written by THE DAEMON law_standing at the relation-making lines already on the
# register), then the event's own relation fields, then DERIVES the holder's id and prints the path. Two laws read it: the goring ox's
# slave branch (world_engine.law_goring_ox) and the robbed man's restitution when he died (cold_run_naso.law_naso). The first cross-cutting
# function with a declared span: every seat lies inside another runner's span — they compile the clause, this one the standing.
# NOT IN SCOPE (named so it cannot slip): the levir, the redeemer's ladder for a sold field, the annulment of vows, mishpatim_2's
# pregnant_woman_struck and the thirty-eight other typed relation counterparties of the census — each the text's own named party at its seat.

# ---- THE HONEST-PAIRING GUARD ----------------------------------------------------------------------------
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from compile_guards import check_honest_pairing as _chp
_P = _os.path.abspath(__file__)
GUARDED = _chp(_P, 'CASES', 2)
assert GUARDED == 47, ("the guard counted %d expectations, the tripwire holds 47" % GUARDED)   # measured by the guard before the first run (47; the hand had 44), then typed
print('guard: %d expectations checked, every one a literal from the answer sheet [honest-pairing guard satisfied]' % GUARDED)
import sqlite3, sys, io, contextlib
import effects_layer as FX
import world_engine as WE
# THE EDGES AT THE CALL, never at the module (the first run's lesson): cold_run_zelophehad (THE LADDER, Num 27:8-11, for the dead party's heirs) and
# cold_run_naso (the convert's cell). This runner is imported by the engine's goring-ox law, by naso's law and by mishpatim's scene — a runner
# import at this module's top closes a circle (zelophehad -> family -> … -> mishpatim -> this module half-built: the first import raised).

db = sqlite3.connect((_ROOT + '/Data/tanakh.sqlite'))

def strip(s):
    return ''.join(c for c in s if c != '/' and not (0x0591 <= ord(c) <= 0x05C7))

def verse_text(book, ch, vs):
    rows = db.execute("""SELECT w.he FROM words w JOIN verses v ON w.verse_id=v.id WHERE v.book=?
        AND v.chapter=? AND v.verse=? ORDER BY w.idx""", (book, ch, vs)).fetchall()
    return ' '.join(strip(h) for (h,) in rows)

# ---- zero-report probes: the span's load-bearing tokens (consonantal, as the text store holds them) ---------
PROBES = [
    ('Exod', 'בעל',     21, 22, 'the husband (ba\'al) — "as the woman\'s husband lays upon him": the fine\'s holder'),
    ('Exod', 'האשה',    21, 22, 'the woman — the one struck; her husband the party named'),
    ('Exod', 'יענש',    21, 22, 'he shall be fined — the fine routed, not the woman\'s own'),
    ('Exod', 'לאדניו',  21, 32, 'to his master — the slave\'s standing: the thirty go to the master'),
    ('Exod', 'שלשים',   21, 32, 'thirty — the fixed sum (the goring-ox law\'s; here the holder)'),
    ('Exod', 'ימהרנה',  22, 15, 'he shall pay her bride-price — the mohar the father imposes'),
    ('Exod', 'אביה',    22, 16, 'her father — "if her father utterly refuses": the girl\'s standing in him'),
    ('Exod', 'הבתולת',  22, 16, 'the virgins — "as the bride-price of virgins": the fifty by identity with Deut 22:29'),
    ('Num',  'אשם',     5, 7,   'he was guilty — "to him against whom he was guilty": the one wronged himself'),
    ('Num',  'לאשר',    5, 7,   'to him who — the receiver named by relation to the wrong'),
    ('Num',  'גאל',     5, 8,   'a redeemer — the heir (Sifrei Bamidbar 4:1: is there a man in Israel without one?)'),
    ('Num',  'לכהן',    5, 8,   'to the priest — the fallback when there is no redeemer: the convert who died'),
    ('Deut', 'לאבי',    22, 29, 'to the father of — the girl\'s fifty to her father'),
    ('Deut', 'הנער',    22, 29, 'the girl (the written form without the he) — the na\'arah in her father\'s house'),
    ('Deut', 'חמשים',   22, 29, 'fifty — the fixed fine'),
    ('Exod', 'כספו',    21, 21, 'his money — "for he is his money": the slave belongs to the master (the status witness)'),
    ('Exod', 'לאדניה',  21, 4,  'her master\'s — "the woman and her children shall be her master\'s" (the status witness)'),
    ('Num',  'תחת',     5, 29,  'under — "a wife under her husband" (the status witness)'),
    ('Num',  'אישה',    5, 29,  'her husband — the wife\'s relation named'),
    ('Num',  'בנעריה',  30, 17, 'in her youth — the na\'arah\'s span (the status witness)'),
    ('Num',  'אביה',    30, 17, 'her father — "in her father\'s house in her youth"'),
    ('Num',  'לבתו',    27, 8,  'to his daughter — the ladder\'s first rung after the son (the inheritance runner CALLED)'),
]
for book, tok, ch, vs, note in PROBES:
    if tok not in verse_text(book, ch, vs).split():
        sys.exit('ZERO-REPORT LAW: probe %r (%s) failed at %s %d:%d — refusing to run' % (tok, note, book, ch, vs))
print('probes: all %d token probes fired  [zero-report law satisfied]\n' % len(PROBES))

P = []  # the provenance trail of the case being run
def ink(ref, note):  P.append(('INK',  '%s — %s' % (ref, note)))
def move(src, note): P.append(('MOVE', '%s — %s' % (src, note)))
def dat(note):       P.append(('DATA', note))

def out(verdict, effects):
    """verdict + registry-validated effects (the engine contract)"""
    FX.validate([e for e in effects if e != FX.NONE])
    return verdict, effects, list(P)


# ===== THE DATA CHANNEL — the tradition's recorded alternatives (the running value first) =================
DATA = {
    'slaves_humiliation': {
        'value': 'paid',
        'settings': {
            'paid': "a slave's humiliation is PAID — the sages' row: one who injures another's Canaanite slave is liable for all five (Mishnah Bava Kamma 8:3)",
            'none': "slaves have NO humiliation — R. Yehuda (Mishnah Bava Kamma 8:3: אֵין לָעֲבָדִים בֹּשֶׁת, 'slaves have no humiliation')"},
        'source': "Exod 21:32 names the thirty and the master; the five indemnities' reach to a slave is the Mishnah's — the row is a DATUM"},
    'wifes_injury_split': {
        'value': 'hers',
        'settings': {
            'hers': "a wife's humiliation and blemish are HERS — the first tanna (Mishnah Ketubot 6:1: בָּשְׁתָּהּ וּפְגָמָהּ שֶׁלָּהּ, 'her humiliation and her blemish — hers')",
            'split': "SPLIT — R. Yehuda b. Beteira: hidden, two parts hers and one his; visible, two parts his and one hers (Ketubot 6:1)"},
        'source': "Exod 21:22 routes the fine to the husband and says nothing of her own humiliation — the slot the ink leaves"},
    'betrothal_ketubah': {
        'value': 'the_fathers',
        'settings': {
            'the_fathers': "the ketubah of a betrothal that ended is THE FATHER'S; once married off, hers — the first tanna (Mishnah Ketubot 4:2)",
            'first_the_fathers': "THE FIRST is the father's — R. Yehuda (Ketubot 4:2: הָרִאשׁוֹנָה שֶׁל אָב, 'the first is the father's')"},
        'source': "no verse names the ketubah's holder — the row is the tradition's"},
    'fine_fixed_at': {
        'value': 'standing_in_court',
        'settings': {
            'standing_in_court': "the holder is fixed when she STANDS IN COURT — the first tanna: judged before the father died, the father's and so his heirs' (Mishnah Ketubot 4:1)",
            'collection': "fixed at COLLECTION — R. Shimon: not collected before the father died, her own (Ketubot 4:1)"},
        'source': "Deut 22:29 names the father and no moment — the moment is the tradition's fork"},
}
def alt(row, value):
    """a copy of DATA with one row's running value replaced — the fork run as the tradition records it"""
    d = dict(DATA); d[row] = dict(DATA[row], value=value); return d

PARTIES = ('free_man', 'free_woman', 'hebrew_slave', 'canaanite_slave', 'wife', 'naarah', 'bogeret', 'dead_man', 'dead_convert', 'deaf_mute', 'imbecile', 'minor')
SLAVES = ('hebrew_slave', 'canaanite_slave')
NO_STANDING = ('deaf_mute', 'imbecile', 'minor')          # Mishnah Bava Kamma 8:4: their injurer liable, they exempt
CLAIMS = ('body', 'damage', 'pain', 'healing', 'loss_of_time', 'humiliation', 'fetus', 'fine', 'bride_price', 'finds', 'handiwork', 'ketubah', 'restitution')


def ladder(survivors):
    """THE LADDER CALLED (Num 27:8-11; Mishnah Bava Batra 8:2): the first degree present — the inheritance runner's own heir_of, imported at the call"""
    with contextlib.redirect_stdout(io.StringIO()):
        import cold_run_zelophehad as ZL       # THE EDGE (dependency_dispositions.yaml: standing -> zelophehad CALL, reference)
    return ZL.heir_of(survivors)


# ===== THE FUNCTION: standing(case, data) -> (the holder, the effects, the provenance) ==========================
def standing(case, data):
    """who receives for the party — case: party (one of PARTIES), claim (one of CLAIMS), role ('victim' | 'injurer'), the relation facts
    (master, husband, father, survivors) and the moment flags (own_slave, father_dead, matured, married, divorced, freed, before_judgment,
    visible, collected, convert, died). The verdict is THE HOLDER in the tradition's words; the effect its route."""
    del P[:]
    party, claim, role = case['party'], case['claim'], case.get('role', 'victim')
    assert party in PARTIES and claim in CLAIMS, (party, claim)
    # ---- the injurer without standing (Mishnah Bava Kamma 8:4) ----
    if role == 'injurer':
        if party in NO_STANDING:
            move('Mishnah Bava Kamma 8:4', 'חֵרֵשׁ שׁוֹטֶה וְקָטָן ("a deaf-mute, an imbecile and a minor") — הַחוֹבֵל בָּהֶן חַיָּב וְהֵם שֶׁחָבְלוּ בַּאֲחֵרִים פְּטוּרִין ("one who injures them is liable; they who injured others are exempt")')
            return out('exempt — the deaf-mute, the imbecile and the minor who injured others (Bava Kamma 8:4)', ['exempt'])
        if party in SLAVES or party == 'wife':
            word = 'freed' if party in SLAVES else 'divorced'
            over = case.get('freed') if party in SLAVES else case.get('divorced')
            ink('Exod 21:21', 'כִּי כַסְפּוֹ הוּא ("for he is his money") — the slave holds nothing of his own against a claim; the wife\'s goods under her husband (Ketubot 6:1)')
            move('Mishnah Bava Kamma 8:4', 'הָעֶבֶד וְהָאִשָּׁה פְּגִיעָתָן רָעָה ("the slave and the woman — encountering them is bad") פְּטוּרִין אֲבָל מְשַׁלְּמִין לְאַחַר זְמָן ("exempt, but they pay after a time")')
            if over:
                move('Mishnah Bava Kamma 8:4', 'נִתְגָּרְשָׁה הָאִשָּׁה נִשְׁתַּחְרֵר הָעֶבֶד חַיָּבִין לְשַׁלֵּם ("the woman divorced, the slave freed — they are liable to pay")')
                return out('pays — %s: liable (Bava Kamma 8:4)' % word, ['pays'])
            return out('pays after a time — exempt now, liable when %s (Bava Kamma 8:4)' % word, ['pays_after_a_time'])
        ink('Exod 21:18-19', 'the striker pays the healing and the idleness — a free person stands for himself as injurer')
        return out('pays — a free person: liable', ['pays'])
    # ---- the slave (Exod 21:32; Mishnah Bava Kamma 4:5, 8:3, 8:5; the Mekhilta on 21:32 row 1) ----
    if party in SLAVES:
        if case.get('freed'):
            ink('Exod 21:2', 'וּבַשְּׁבִעִת יֵצֵא לַחָפְשִׁי חִנָּם ("and in the seventh he shall go out free for nothing") — the master\'s standing ends with the slave\'s status')
            return out('himself', [FX.NONE])
        if case.get('own_slave'):
            if party == 'canaanite_slave':
                move('Mishnah Bava Kamma 8:5', 'וְהַחוֹבֵל בְּעֶבֶד כְּנַעֲנִי שֶׁלּוֹ פָּטוּר מִכֻּלָּן ("and one who injures his own Canaanite slave is exempt from all") — no claim against himself')
                return out('exempt — his own Canaanite slave: no claim against himself (Bava Kamma 8:5)', ['exempt'])
            move('Mishnah Bava Kamma 8:3', 'הַחוֹבֵל בְּעֶבֶד עִבְרִי חַיָּב בְּכֻלָּן חוּץ מִן הַשֶּׁבֶת בִּזְמַן שֶׁהוּא שֶׁלּוֹ ("one who injures a Hebrew slave is liable for all except the loss of time, when he is his")')
            if claim == 'loss_of_time':
                return out('exempt — the Hebrew slave\'s loss of time is his master\'s own while he is his (Bava Kamma 8:3)', ['exempt'])
            return out('himself', [FX.NONE])
        ink('Exod 21:32', 'כֶּסֶף שְׁלֹשִׁים שְׁקָלִים יִתֵּן לַאדֹנָיו ("thirty shekels of silver he shall give TO HIS MASTER")')
        ink('Exod 21:21', 'כִּי כַסְפּוֹ הוּא ("for he is his money") — the status witness')
        if claim == 'humiliation':
            row = data['slaves_humiliation']['value']; dat('the row slaves_humiliation = %s: %s' % (row, data['slaves_humiliation']['settings'][row]))
            if row == 'none':
                move('Mishnah Bava Kamma 8:3', 'רַבִּי יְהוּדָה אוֹמֵר אֵין לָעֲבָדִים בֹּשֶׁת ("R. Yehuda says: slaves have no humiliation")')
                return out('exempt — slaves have no humiliation (R. Yehuda, Bava Kamma 8:3)', ['exempt'])
        if party == 'hebrew_slave':
            move('Mishnah Bava Kamma 8:3', 'the Hebrew slave: liable for all except the loss of time when he is his — the slave holds his own four, the loss of time his master\'s (his work is the master\'s)')
            if claim == 'loss_of_time':
                return out('the master', ['due_to_the_master'])
            if claim == 'body' or case.get('died'):
                move('the Mekhilta on Exod 21:32 row 1', '"Scripture speaks of a Canaanite slave — for an Israelite the money would go to HIS HEIRS": the Hebrew slave killed — his heirs, by the ladder')
                survivors = case.get('survivors') or {}
                key, name = ladder(survivors)
                move('CALLED cold_run_zelophehad.heir_of(%s) -> %r [IMPORT, live]' % (sorted(k for k, v in survivors.items() if v), name), 'Num 27:8-11; Mishnah Bava Batra 8:2 — the ladder')
                return out('the heirs — %s' % name, ['due_to_the_heirs'])
            return out('himself', [FX.NONE])
        move('Mishnah Bava Kamma 4:5', 'נָגַח עֶבֶד אוֹ אָמָה נוֹתֵן שְׁלשִׁים סְלָעִים ("it gored a slave or a maidservant: he gives thirty sela") — to the master, whether worth a maneh or a dinar')
        move('Mishnah Bava Kamma 8:3', 'הַחוֹבֵל בְּעֶבֶד כְּנַעֲנִי שֶׁל אֲחֵרִים חַיָּב בְּכֻלָּן ("one who injures another\'s Canaanite slave is liable for all") — to the master: he is his money')
        return out('the master', ['due_to_the_master'])
    # ---- the dead: the heirs by the ladder, the convert's priest (Num 5:7-8; Sifrei Bamidbar 3:1, 4:1; Mishnah Bava Kamma 9:9, 9:11) ----
    if party in ('dead_man', 'dead_convert') or case.get('died'):
        survivors = case.get('survivors') or {}
        if (party == 'dead_convert' or case.get('convert')) and not any(survivors.values()):
            ink('Num 5:8', 'וְאִם אֵין לָאִישׁ גֹּאֵל לְהָשִׁיב הָאָשָׁם אֵלָיו הָאָשָׁם הַמּוּשָׁב לַיהוָה לַכֹּהֵן ("and if the man has no redeemer to restore the guilt to, the guilt restored is the LORD\'s, the priest\'s")')
            with contextlib.redirect_stdout(io.StringIO()):
                import cold_run_naso as NS           # THE EDGE (standing -> naso CALL, reference — the convert's cell is naso's own; the import at the call)
            v, fx, _ = NS.restitution({'ask': 'proselyte_dead'}, NS.DATA)
            move('CALLED cold_run_naso.restitution(proselyte_dead) -> %r [IMPORT, live]' % v, 'Sifrei Bamidbar 4:1 — וְכִי יֵשׁ לְךָ אָדָם בְּיִשְׂרָאֵל שֶׁאֵין לוֹ גוֹאֵל ("is there a man in Israel who has no redeemer?") the convert who died; Mishnah Bava Kamma 9:11')
            return out('the priest', list(fx))
        ink('Num 5:7', 'וְנָתַן לַאֲשֶׁר אָשַׁם לוֹ ("and give it to him against whom he was guilty")')
        move('Sifrei Bamidbar 3:1', 'אֵין לִי אֶלָּא לוֹ וְלִשְׁלוּחוֹ מִנַּיִן לְרַבּוֹת שְׁלִיחַ בֵּית דִּין וְהַיּוֹרֵשׁ ("I have only him and his agent — whence to include the court\'s agent and THE HEIR?") — the heir\'s standing taught from the verse')
        move('Mishnah Bava Kamma 9:9', 'הַגּוֹזֵל אֶת אָבִיו וְנִשְׁבַּע לוֹ וּמֵת ("one who robbed his father and swore to him, and he died") מְשַׁלֵּם קֶרֶן וָחֹמֶשׁ לְבָנָיו אוֹ לְאֶחָיו ("he pays the principal and the fifth to his sons or to his brothers")')
        if claim != 'restitution':
            move('the Mekhilta on Exod 21:32 row 1', '"for an Israelite the money would go to HIS HEIRS" — the dead victim\'s standing passes to his heirs')
        key, name = ladder(survivors)
        move('CALLED cold_run_zelophehad.heir_of(%s) -> %r [IMPORT, live]' % (sorted(k for k, v in survivors.items() if v), name), 'Num 27:8-11; Mishnah Bava Batra 8:2 — the ladder: the son, else the brothers (Bava Kamma 9:9)')
        return out('the heirs — %s' % name, ['due_to_the_heirs'])
    # ---- the wife (Exod 21:22; the Mekhilta on 21:23 rows 4, 8; Mishnah Ketubot 4:4, 6:1) ----
    if party == 'wife':
        if case.get('divorced'):
            move('Mishnah Ketubot 4:2; Bava Kamma 8:4', 'the woman divorced — the husband\'s standing ends with the marriage (מִשֶּׁהִשִּׂיאָהּ אֵין לְאָבִיהָ רְשׁוּת בָּהּ, "once he has married her off, her father has no authority over her" — nor the husband after the writ)')
            return out('herself', ['due_to_herself'])
        ink('Num 5:29', 'אִשָּׁה תַּחַת אִישָׁהּ ("a wife under her husband") — the status witness')
        if claim == 'fetus':
            ink('Exod 21:22', 'עָנוֹשׁ יֵעָנֵשׁ כַּאֲשֶׁר יָשִׁית עָלָיו בַּעַל הָאִשָּׁה ("he shall surely be fined, as the woman\'s husband lays upon him")')
            move('the Mekhilta on Exod 21:23 row 8', '"payment for injury to the woman reverts to the husband, and payment for the fetuses reverts to the husband"')
            move('the Mekhilta on Exod 21:23 row 4', '"liable only to the impregnator" — the husband who is the father of the fetus')
            return out('the husband', ['due_to_the_husband'])
        if claim in ('finds', 'handiwork'):
            move('Mishnah Ketubot 6:1', 'מְצִיאַת הָאִשָּׁה וּמַעֲשֵׂה יָדֶיהָ לְבַעְלָהּ ("a woman\'s finds and her handiwork belong to her husband")')
            move('Mishnah Ketubot 4:4', 'נִשֵּׂאת יָתֵר עָלָיו הַבַּעַל ("when she marries the husband exceeds him") — the father\'s rights pass to him')
            return out('the husband', ['due_to_the_husband'])
        if claim in ('humiliation', 'damage'):
            move('Mishnah Ketubot 6:1', 'בָּשְׁתָּהּ וּפְגָמָהּ שֶׁלָּהּ ("her humiliation and her blemish — hers")')
            row = data['wifes_injury_split']['value']; dat('the row wifes_injury_split = %s: %s' % (row, data['wifes_injury_split']['settings'][row]))
            if row == 'split':
                if case.get('visible'):
                    move('Mishnah Ketubot 6:1', 'בִּזְמַן שֶׁבַּגָּלוּי לוֹ שְׁנֵי חֲלָקִים וְלָהּ אֶחָד ("when visible, two parts his and one hers") — R. Yehuda b. Beteira')
                    return out("two parts her husband's, one hers — visible (R. Yehuda b. Beteira)", ['due_to_the_husband', 'due_to_herself'])
                move('Mishnah Ketubot 6:1', 'בִּזְמַן שֶׁבַּסֵּתֶר לָהּ שְׁנֵי חֲלָקִים וְלוֹ אֶחָד ("when hidden, two parts hers and one his") — R. Yehuda b. Beteira')
                return out("two parts hers, one her husband's — hidden (R. Yehuda b. Beteira)", ['due_to_herself', 'due_to_the_husband'])
            return out('herself', ['due_to_herself'])
        ink('Exod 21:22', 'כַּאֲשֶׁר יָשִׁית עָלָיו בַּעַל הָאִשָּׁה ("as the woman\'s husband lays upon him")')
        move('the Mekhilta on Exod 21:23 row 8', '"payment for injury to the woman reverts to the husband" — the pain, the healing, the loss of time')
        return out('the husband', ['due_to_the_husband'])
    # ---- the girl in her father's house (Exod 22:15-16; Deut 22:28-29; Mishnah Ketubot 4:1, 4:2, 4:4; the Mekhilta on 22:15-16) ----
    if party == 'naarah':
        ink('Num 30:17', 'בְּבֵית אָבִיהָ בִּנְעֻרֶיהָ ("in her father\'s house in her youth") — the status witness')
        if claim == 'ketubah':
            row = data['betrothal_ketubah']['value']; dat('the row betrothal_ketubah = %s: %s' % (row, data['betrothal_ketubah']['settings'][row]))
            move('Mishnah Ketubot 4:2', 'הַמְאָרֵס אֶת בִּתּוֹ וְגֵרְשָׁהּ … כְּתֻבָּתָהּ שֶׁלּוֹ ("one who betroths his daughter and she is divorced … her ketubah is his") הִשִּׂיאָהּ וְגֵרְשָׁהּ … כְּתֻבָּתָהּ שֶׁלָּהּ ("he married her off and she is divorced … her ketubah is hers")')
            if case.get('married'):
                if row == 'first_the_fathers' and case.get('which') == 'first':
                    move('Mishnah Ketubot 4:2', 'רַבִּי יְהוּדָה אוֹמֵר הָרִאשׁוֹנָה שֶׁל אָב ("R. Yehuda says: the first is the father\'s")')
                    return out('the father', ['due_to_the_father'])
                return out('herself', ['due_to_herself'])
            return out('the father', ['due_to_the_father'])
        if case.get('married'):
            move('Mishnah Ketubot 4:2; 4:4', 'מִשֶּׁהִשִּׂיאָהּ אֵין לְאָבִיהָ רְשׁוּת בָּהּ ("once he has married her off, her father has no authority over her"); the husband exceeds him')
            if claim in ('finds', 'handiwork'):
                return out('the husband', ['due_to_the_husband'])
            return out('herself', ['due_to_herself'])
        if claim == 'pain':
            move('Mishnah Ketubot 4:1', 'וְהַצַּעַר בַּתְּפוּסָה ("and the pain, in the case of the ravished") — hers, not among the father\'s three')
            return out('herself', ['due_to_herself'])
        if case.get('matured'):
            if case.get('before_judgment', True):
                move('Mishnah Ketubot 4:1', 'לֹא הִסְפִּיקָה לַעֲמוֹד בַּדִּין עַד שֶׁבָּגְרָה הֲרֵי הֵן שֶׁל עַצְמָהּ ("she did not manage to stand in court before she came of age: her own")')
                return out('herself', ['due_to_herself'])
            move('Mishnah Ketubot 4:1', 'עָמְדָה בַדִּין עַד שֶׁלֹּא בָגְרָה הֲרֵי הֵן שֶׁל אָב ("she stood in court before she came of age: the father\'s")')
            return out('the father', ['due_to_the_father'])
        if case.get('father_dead'):
            if case.get('before_judgment', True):
                move('Mishnah Ketubot 4:1', 'לֹא הִסְפִּיקָה לַעֲמֹד בַּדִּין עַד שֶׁמֵּת הָאָב הֲרֵי הֵן שֶׁל עַצְמָהּ ("she did not manage to stand in court before the father died: they are her own")')
                move('the Mekhilta on Exod 22:16 row 2', 'one without a father refuses for herself — the girl\'s own standing where the father is gone')
                return out('herself', ['due_to_herself'])
            row = data['fine_fixed_at']['value']; dat('the row fine_fixed_at = %s: %s' % (row, data['fine_fixed_at']['settings'][row]))
            if row == 'collection' and not case.get('collected') and claim not in ('finds', 'handiwork'):
                move('Mishnah Ketubot 4:1', 'רַבִּי שִׁמְעוֹן אוֹמֵר אִם לֹא הִסְפִּיקָה לִגְבּוֹת עַד שֶׁמֵּת הָאָב הֲרֵי הֵן שֶׁל עַצְמָהּ ("R. Shimon says: if she did not manage to collect before the father died, they are her own")')
                return out('herself', ['due_to_herself'])
            move('Mishnah Ketubot 4:1', 'עָמְדָה בַדִּין עַד שֶׁלֹּא מֵת הָאָב הֲרֵי הֵן שֶׁל אָב מֵת הָאָב הֲרֵי הֵן שֶׁל אַחִין ("she stood in court before the father died: the father\'s; the father died: the brothers\'") — her handiwork and her finds even uncollected')
            return out('the brothers', ['due_to_the_heirs'])
        if claim == 'fine':
            ink('Deut 22:29', 'וְנָתַן הָאִישׁ הַשֹּׁכֵב עִמָּהּ לַאֲבִי הַנַּעֲרָה חֲמִשִּׁים כָּסֶף ("the man who lay with her shall give the girl\'s father fifty of silver")')
            move('Mishnah Ketubot 4:1', 'נַעֲרָה שֶׁנִּתְפַּתְּתָה בָּשְׁתָּהּ וּפְגָמָהּ וּקְנָסָהּ שֶׁל אָבִיהָ ("a girl who was seduced: her humiliation, her blemish and her fine are her father\'s")')
        elif claim == 'bride_price':
            ink('Exod 22:15-16', 'מָהֹר יִמְהָרֶנָּה לּוֹ לְאִשָּׁה ("he shall pay her bride-price to be his wife") אִם מָאֵן יְמָאֵן אָבִיהָ ("if her father utterly refuses") כֶּסֶף יִשְׁקֹל כְּמֹהַר הַבְּתוּלֹת ("money he shall weigh as the bride-price of virgins")')
            move('the Mekhilta on Exod 22:15 rows 1-2', 'the enticed girl in her father\'s jurisdiction; the father imposes the mohar — fifty, by the identity of "money" with Deut 22:29 (22:16 row 3)')
        elif claim in ('finds', 'handiwork'):
            move('Mishnah Ketubot 4:4', 'הָאָב זַכַּאי בְבִתּוֹ … וְזַכַּאי בִּמְצִיאָתָהּ וּבְמַעֲשֵׂה יָדֶיהָ ("the father has authority over his daughter … and the right to her finds and her handiwork")')
        else:
            move('Mishnah Ketubot 4:1', 'בָּשְׁתָּהּ וּפְגָמָהּ וּקְנָסָהּ שֶׁל אָבִיהָ ("her humiliation, her blemish and her fine are her father\'s")')
        return out('the father', ['due_to_the_father'])
    if party == 'bogeret':
        move('Mishnah Ketubot 4:1; 4:2', 'come of age: her own (שֶׁל עַצְמָהּ, "her own"); the father\'s authority ends with her youth (Num 30:17 "in her youth")')
        return out('herself', ['due_to_herself'])
    if party == 'free_woman':
        ink('Num 5:7', 'וְנָתַן לַאֲשֶׁר אָשַׁם לוֹ ("and give it to him against whom he was guilty") — the one wronged')
        move('Sifrei Bamidbar 2:1', 'אִישׁ אוֹ אִשָּׁה ("a man or a woman") — R. Yoshiyah: a woman equal to a man for all damages in the Torah')
        return out('herself', ['due_to_herself'])
    if party in NO_STANDING:
        move('Mishnah Bava Kamma 8:4', 'הַחוֹבֵל בָּהֶן חַיָּב ("one who injures them is liable") — the party himself the holder; no standing is routed')
        return out('himself', [FX.NONE])
    ink('Num 5:7', 'וְנָתַן לַאֲשֶׁר אָשַׁם לוֹ ("and give it to him against whom he was guilty") — the one wronged himself: the ink\'s own party at its seat, no routing entry')
    return out('himself', [FX.NONE])


# ===== THE LIVE HELPER: holder_of(world, party, claim, event) -> (holder id, effect, the source of the answer) ==================
def holder_of(world, party, claim, event):
    """the laws' question at the claim: WHO RECEIVES for `party`. The party's statuses on the ledger first (belongs_to_the_master with its
    slave_kind, under_her_husband; goes_free or released ends the master's), then the event's own relation fields, then — the relation known
    by rule, the holder unnamed — a DERIVED id ('the-master-of-<party>'), the path PRINTED on the write. Never a typed counterparty."""
    ent = world.entities.get(world._registry.get(party, party)) if world is not None else None   # a LOOKUP: the question creates no entity (the naso scene's count read the first run)
    case = {'party': 'free_man', 'claim': claim}
    src = []
    if ent is not None:
        for e in ent.ledger:                                   # in the order written: the last relation entry stands
            if e['effect'] == 'belongs_to_the_master':
                case.update(party=e.get('slave_kind', 'canaanite_slave'), master=e.get('value')); src = ['ledger: belongs_to_the_master -> %s' % e.get('value')]
            elif e['effect'] in ('goes_free', 'released') and case.get('master'):
                case.update(party='free_man', master=None); src = ['ledger: %s ends the master\'s standing' % e['effect']]
            elif e['effect'] == 'under_her_husband':
                case.update(party='wife', husband=e.get('value')); src = ['ledger: under_her_husband -> %s' % e.get('value')]
    vk = event.get('victim_kind') or event.get('party_kind')
    if vk == 'slave' and case['party'] not in SLAVES:
        case['party'] = 'canaanite_slave'                      # Exod 21:32 — the Mekhilta on 21:32 row 1: Scripture speaks of a Canaanite slave
    if vk in PARTIES:
        case['party'] = vk
    for f in ('master', 'husband', 'father'):
        if event.get(f) and not case.get(f):
            case[f] = event[f]; src.append('event: %s -> %s' % (f, event[f]))
    for f in ('died', 'survivors', 'convert', 'own_slave', 'father_dead', 'matured', 'married', 'divorced', 'freed', 'before_judgment', 'visible', 'collected'):
        if f in event:
            case[f] = event[f]
    if event.get('died') and case['party'] not in SLAVES:
        case['party'] = 'dead_convert' if event.get('convert') else 'dead_man'
    v, fx, _ = standing(case, DATA)
    eff = next((e for e in fx if e != FX.NONE), FX.NONE)
    how = 'named'
    if v == 'the master':
        hid = case.get('master') or 'the-master-of-%s' % party; how = how if case.get('master') else 'derived'
    elif v == 'the husband':
        hid = case.get('husband') or 'the-husband-of-%s' % party; how = how if case.get('husband') else 'derived'
    elif v == 'the father':
        hid = case.get('father') or 'the-father-of-%s' % party; how = how if case.get('father') else 'derived'
    elif v == 'the brothers':
        hid = event.get('brothers') or 'the-brothers-of-%s' % party; how = how if event.get('brothers') else 'derived'
    elif v.startswith('the heirs — '):
        key = ladder(case.get('survivors') or {})[0]
        hid = event.get('heir') or 'the-%s-of-%s' % (key.replace('_', '-'), party); how = how if event.get('heir') else 'derived'
    elif v == 'the priest':
        hid = 'the-priest'
    elif v in ('himself', 'herself'):
        hid = party
    else:
        hid = None                                             # exempt, or a split: the law reads the effects
    if how == 'derived':
        print('STANDING derived: %s stands for %s — %s [%s]; the relation known by rule, the holder unnamed on the ledger and in the event (%s)'
              % (hid, party, v, eff, event.get('case_source')))
    return hid, eff, '%s: %s [%s]' % (how, v, '; '.join(src) or "the event's own fields")


# ===== THE DAEMON: the relation statuses written at the relation-making lines ============================
def law_standing(event, world):
    """THE STANDING DAEMON (given_at Exod 21:32, installed_by boot — the relations stand from Genesis). Watches the relation-making kinds already
    on the register and writes the STATUS on the dependent party: the slave belongs to the master (with the slave's kind on the entry), the
    wife is under her husband. The fence kept: it writes the ledger and emits nothing; the laws read the statuses through holder_of."""
    src = event['case_source']
    E_ = lambda eff, s, value, law, **extra: dict({'effect': eff, 'subject': s, 'counterparty': None, 'amount': None, 'due': None, 'value': value, 'source_law': law, 'case_source': src}, **extra)
    k = event['kind']
    if k == 'acquire_hebrew_slave':
        return [E_('belongs_to_the_master', event['slave'], event['master'], 'law_standing [INK Exod 21:2 when you buy a Hebrew slave; 21:21 for he is his money]', slave_kind='hebrew_slave')]
    if k == 'brother_sold_as_slave':
        return [E_('belongs_to_the_master', event['slave'], event['master'], 'law_standing [INK Lev 25:39 and is sold to you; 25:47 sold to a resident stranger — until the jubilee or the redemption]', slave_kind='hebrew_slave')]
    if k == 'daughter_sold':
        return [E_('belongs_to_the_master', event['daughter'], event['master'], 'law_standing [INK Exod 21:7 when a man sells his daughter as a maidservant — a Hebrew maidservant]', slave_kind='hebrew_slave')]
    if k == 'slave_bought':
        return [E_('belongs_to_the_master', event['whom'], event['subject'], 'law_standing [INK Gen 39:1 Potiphar bought him; Exod 21:21 for he is his money]', slave_kind='canaanite_slave')]
    if k == 'married':
        if not event.get('husband'):
            return []
        return [E_('under_her_husband', event['subject'], event['husband'], 'law_standing [INK Gen 24:67 and she became his wife; Num 5:29 a wife under her husband]')]
    if k == 'daughters_married':
        return [E_('under_her_husband', p, event.get('husbands'), 'law_standing [INK Num 36:11 wives to the sons of their uncles — the text names the husbands by relation; Num 5:29]')
                for p in (event.get('persons') or [event['subject']])]
    return []


# ===== THE WRAP: the scene on the world engine ===========================================================
def scene():
    """the bench world under the goring-ox law and the standing daemon: a slave bought then gored (the master READ from the slave's ledger), a
    Hebrew slave acquired, a wife married (the husband from her ledger), a slave gored with no master known (the holder DERIVED, the path printed)"""
    with contextlib.redirect_stdout(io.StringIO()):
        w = WE.World(era='the standing function on the bench: Mishnah Bava Kamma 4:5, 8:3; Ketubot 6:1 and Exod 21:22 on the engine (the count epoch)', epoch='count')
        w.laws = [WE.law_goring_ox, law_standing]
        w.advance(w.clock.at_year(1))
        w.submit({'kind': 'slave_bought', 'subject': 'the-master', 'whom': 'the-gored-slave', 'case_source': 'Mishnah Bava Kamma 4:5 — the case presupposes a master (Gen 39:1 the kind)'})
        w.submit({'kind': 'acquire_hebrew_slave', 'subject': 'the-master', 'master': 'the-master', 'slave': 'the-hebrew-slave', 'case_source': 'Exod 21:2; Mishnah Kiddushin 1:2 — a Hebrew slave acquired'})
        w.submit({'kind': 'married', 'subject': 'leah', 'husband': 'jacob', 'case_source': 'Gen 29:23 — the marriage line'})
        w.submit({'kind': 'ox_gores', 'subject': 'the-ox', 'ox': 'the-ox', 'owner': 'reuben', 'victim': 'the-gored-slave', 'victim_kind': 'slave', 'case_source': 'Mishnah Bava Kamma 4:5 — the slave gored: the thirty to the master, read from the slave\'s ledger'})
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        w.submit({'kind': 'ox_gores', 'subject': 'the-ox', 'ox': 'the-ox', 'owner': 'reuben', 'victim': 'the-nameless-slave', 'victim_kind': 'slave', 'case_source': 'Mishnah Bava Kamma 4:5 — a slave with no master on the ledger: the holder derived, the path printed'})
    st = lambda eid, eff: [e.get('value') for e in w.entity(eid).ledger if e['effect'] == eff]
    cp = lambda eid, eff: [e.get('counterparty') for e in w.entity(eid).ledger if e['effect'] == eff]
    h = holder_of(w, 'leah', 'fetus', {'kind': 'pregnant_woman_struck', 'case_source': 'Exod 21:22 — the fine for the fetus'})
    hs = holder_of(w, 'the-hebrew-slave', 'loss_of_time', {'kind': 'men_quarrel', 'case_source': 'Mishnah Bava Kamma 8:3 — the Hebrew slave\'s loss of time'})
    return (st('the-gored-slave', 'belongs_to_the_master'), cp('reuben', 'gives_fixed_sum'), st('leah', 'under_her_husband'), h[0], h[1], hs[0], 'derived' in buf.getvalue(), len(w.entities)), w


SCENE, _W = scene()
SCENE_PREDICTED = (['the-master'], ['the-master', 'the-master-of-the-nameless-slave'], ['jacob'], 'jacob', 'due_to_the_husband', 'the-master', True, 5)   # THE_LOOP.md's design: the master read from the slave's ledger; the derived holder on the second goring; the husband from the wife's ledger; the entities the-gored-slave, the-hebrew-slave, leah, the-ox, reuben — the nameless slave is looked up, never created (the first run's lesson: the hand had 6)
assert SCENE == SCENE_PREDICTED, ('THE STANDING FUNCTION: the scene moved from its prediction', SCENE, SCENE_PREDICTED)

D_RYEHUDA = alt('slaves_humiliation', 'none')
D_SPLIT = alt('wifes_injury_split', 'split')
D_RYEHUDA_KETUBAH = alt('betrothal_ketubah', 'first_the_fathers')
D_RSHIMON = alt('fine_fixed_at', 'collection')

CASES = [
    # F1 — the slave (Exod 21:32; Mishnah Bava Kamma 4:5, 8:3, 8:5; the Mekhilta on 21:32 row 1)
    ('Exod 21:32 / Mishnah Bava Kamma 4:5 — the Canaanite slave gored: the thirty to his master',
     lambda: standing({'party': 'canaanite_slave', 'claim': 'body', 'master': 'the-master'}, DATA), 'the master'),
    ('Mishnah Bava Kamma 8:3 — another\'s Canaanite slave injured: all five to the master (the sages — the running setting)',
     lambda: standing({'party': 'canaanite_slave', 'claim': 'humiliation', 'master': 'the-master'}, DATA), 'the master'),
    ('Mishnah Bava Kamma 8:3 — R. Yehuda: slaves have no humiliation (the row\'s other setting)',
     lambda: standing({'party': 'canaanite_slave', 'claim': 'humiliation', 'master': 'the-master'}, D_RYEHUDA), 'exempt — slaves have no humiliation (R. Yehuda, Bava Kamma 8:3)'),
    ('Mishnah Bava Kamma 8:5 — his own Canaanite slave: exempt from all',
     lambda: standing({'party': 'canaanite_slave', 'claim': 'damage', 'own_slave': True}, DATA), 'exempt — his own Canaanite slave: no claim against himself (Bava Kamma 8:5)'),
    ('Mishnah Bava Kamma 8:3 — the Hebrew slave injured by another: the slave holds his own (the damage)',
     lambda: standing({'party': 'hebrew_slave', 'claim': 'damage', 'master': 'the-master'}, DATA), 'himself'),
    ('Mishnah Bava Kamma 8:3 — the Hebrew slave\'s loss of time while he is his: the master\'s',
     lambda: standing({'party': 'hebrew_slave', 'claim': 'loss_of_time', 'master': 'the-master'}, DATA), 'the master'),
    ('Mishnah Bava Kamma 8:3 — the master injures his own Hebrew slave: liable for all except the loss of time',
     lambda: standing({'party': 'hebrew_slave', 'claim': 'loss_of_time', 'own_slave': True}, DATA), 'exempt — the Hebrew slave\'s loss of time is his master\'s own while he is his (Bava Kamma 8:3)'),
    ('Mishnah Bava Kamma 8:3 — the master injures his own Hebrew slave: the four are the slave\'s',
     lambda: standing({'party': 'hebrew_slave', 'claim': 'healing', 'own_slave': True}, DATA), 'himself'),
    ('the Mekhilta on Exod 21:32 row 1 — the Hebrew slave gored: "for an Israelite the money would go to his heirs" (the son by the ladder)',
     lambda: standing({'party': 'hebrew_slave', 'claim': 'body', 'master': 'the-master', 'survivors': {'son': True}}, DATA), 'the heirs — the son'),
    ('Exod 21:2 — the slave freed: the master\'s standing ends with the status',
     lambda: standing({'party': 'hebrew_slave', 'claim': 'damage', 'freed': True}, DATA), 'himself'),
    # F2 — the injurer without standing (Mishnah Bava Kamma 8:4)
    ('Mishnah Bava Kamma 8:4 — the deaf-mute, the imbecile and the minor who injured others: exempt',
     lambda: standing({'party': 'minor', 'role': 'injurer', 'claim': 'damage'}, DATA), 'exempt — the deaf-mute, the imbecile and the minor who injured others (Bava Kamma 8:4)'),
    ('Mishnah Bava Kamma 8:4 — the slave who injured: exempt now, pays after a time',
     lambda: standing({'party': 'canaanite_slave', 'role': 'injurer', 'claim': 'body'}, DATA), 'pays after a time — exempt now, liable when freed (Bava Kamma 8:4)'),
    ('Mishnah Bava Kamma 8:4 — the wife who injured: exempt now, pays after a time',
     lambda: standing({'party': 'wife', 'role': 'injurer', 'claim': 'body'}, DATA), 'pays after a time — exempt now, liable when divorced (Bava Kamma 8:4)'),
    ('Mishnah Bava Kamma 8:4 — the slave freed: liable to pay',
     lambda: standing({'party': 'canaanite_slave', 'role': 'injurer', 'claim': 'body', 'freed': True}, DATA), 'pays — freed: liable (Bava Kamma 8:4)'),
    ('Mishnah Bava Kamma 8:4 — the woman divorced: liable to pay',
     lambda: standing({'party': 'wife', 'role': 'injurer', 'claim': 'body', 'divorced': True}, DATA), 'pays — divorced: liable (Bava Kamma 8:4)'),
    ('Exod 21:18-19 — a free man as injurer: liable',
     lambda: standing({'party': 'free_man', 'role': 'injurer', 'claim': 'healing'}, DATA), 'pays — a free person: liable'),
    # F3 — the wife (Exod 21:22; the Mekhilta on 21:23 rows 4, 8; Mishnah Ketubot 4:4, 6:1)
    ('Exod 21:22 / the Mekhilta on 21:23 row 8 — the fetus: the fine to her husband',
     lambda: standing({'party': 'wife', 'claim': 'fetus', 'husband': 'the-husband'}, DATA), 'the husband'),
    ('the Mekhilta on Exod 21:23 row 8 — the wife\'s injury (the healing) reverts to the husband',
     lambda: standing({'party': 'wife', 'claim': 'healing', 'husband': 'the-husband'}, DATA), 'the husband'),
    ('Mishnah Ketubot 6:1 — her humiliation and her blemish: hers (the first tanna — the running setting)',
     lambda: standing({'party': 'wife', 'claim': 'humiliation', 'husband': 'the-husband'}, DATA), 'herself'),
    ('Mishnah Ketubot 6:1 — R. Yehuda b. Beteira: hidden, two parts hers and one his (the row\'s other setting)',
     lambda: standing({'party': 'wife', 'claim': 'damage', 'husband': 'the-husband'}, D_SPLIT), "two parts hers, one her husband's — hidden (R. Yehuda b. Beteira)"),
    ('Mishnah Ketubot 6:1 — R. Yehuda b. Beteira: visible, two parts his and one hers',
     lambda: standing({'party': 'wife', 'claim': 'damage', 'husband': 'the-husband', 'visible': True}, D_SPLIT), "two parts her husband's, one hers — visible (R. Yehuda b. Beteira)"),
    ('Mishnah Ketubot 6:1 / 4:4 — a woman\'s finds and her handiwork: her husband\'s',
     lambda: standing({'party': 'wife', 'claim': 'finds', 'husband': 'the-husband'}, DATA), 'the husband'),
    ('Mishnah Ketubot 4:2 / Bava Kamma 8:4 — the woman divorced: her own',
     lambda: standing({'party': 'wife', 'claim': 'finds', 'divorced': True}, DATA), 'herself'),
    # F4 — the girl in her father's house (Exod 22:15-16; Deut 22:28-29; Mishnah Ketubot 4:1, 4:2, 4:4; the Mekhilta on 22:15-16)
    ('Deut 22:29 — the fifty of silver to the girl\'s father',
     lambda: standing({'party': 'naarah', 'claim': 'fine', 'father': 'the-father'}, DATA), 'the father'),
    ('Exod 22:16 / the Mekhilta on 22:15 rows 1-2 — the bride-price: the father imposes it',
     lambda: standing({'party': 'naarah', 'claim': 'bride_price', 'father': 'the-father'}, DATA), 'the father'),
    ('the Mekhilta on Exod 22:16 row 2 — one without a father refuses for herself',
     lambda: standing({'party': 'naarah', 'claim': 'bride_price', 'father_dead': True}, DATA), 'herself'),
    ('Mishnah Ketubot 4:1 — her humiliation and her blemish: her father\'s',
     lambda: standing({'party': 'naarah', 'claim': 'humiliation', 'father': 'the-father'}, DATA), 'the father'),
    ('Mishnah Ketubot 4:1 — the pain, in the case of the ravished: hers',
     lambda: standing({'party': 'naarah', 'claim': 'pain', 'father': 'the-father'}, DATA), 'herself'),
    ('Mishnah Ketubot 4:1 — she stood in court, then the father died: the brothers\'',
     lambda: standing({'party': 'naarah', 'claim': 'fine', 'father': 'the-father', 'before_judgment': False, 'father_dead': True}, DATA), 'the brothers'),
    ('Mishnah Ketubot 4:1 — the father died before she stood in court: her own',
     lambda: standing({'party': 'naarah', 'claim': 'fine', 'father': 'the-father', 'before_judgment': True, 'father_dead': True}, DATA), 'herself'),
    ('Mishnah Ketubot 4:1 — she came of age before she stood in court: her own',
     lambda: standing({'party': 'naarah', 'claim': 'fine', 'father': 'the-father', 'before_judgment': True, 'matured': True}, DATA), 'herself'),
    ('Mishnah Ketubot 4:1 — she stood in court before she came of age: the father\'s',
     lambda: standing({'party': 'naarah', 'claim': 'fine', 'father': 'the-father', 'before_judgment': False, 'matured': True}, DATA), 'the father'),
    ('Mishnah Ketubot 4:1 — R. Shimon: judged but not collected before the father died: her own (the row\'s other setting)',
     lambda: standing({'party': 'naarah', 'claim': 'fine', 'father': 'the-father', 'before_judgment': False, 'father_dead': True}, D_RSHIMON), 'herself'),
    ('Mishnah Ketubot 4:1 — her handiwork and her finds even uncollected: the father died, the brothers\' (R. Shimon too)',
     lambda: standing({'party': 'naarah', 'claim': 'handiwork', 'father': 'the-father', 'before_judgment': False, 'father_dead': True}, D_RSHIMON), 'the brothers'),
    ('Mishnah Ketubot 4:2 — betrothed and divorced: her ketubah is her father\'s',
     lambda: standing({'party': 'naarah', 'claim': 'ketubah', 'father': 'the-father'}, DATA), 'the father'),
    ('Mishnah Ketubot 4:2 — married off and divorced: her ketubah is hers',
     lambda: standing({'party': 'naarah', 'claim': 'ketubah', 'father': 'the-father', 'married': True}, DATA), 'herself'),
    ('Mishnah Ketubot 4:2 — R. Yehuda: the first is the father\'s (the row\'s other setting)',
     lambda: standing({'party': 'naarah', 'claim': 'ketubah', 'father': 'the-father', 'married': True, 'which': 'first'}, D_RYEHUDA_KETUBAH), 'the father'),
    ('Mishnah Ketubot 4:4 — the father\'s right to her finds and her handiwork',
     lambda: standing({'party': 'naarah', 'claim': 'finds', 'father': 'the-father'}, DATA), 'the father'),
    ('Mishnah Ketubot 4:4 — when she marries the husband exceeds him: her finds his',
     lambda: standing({'party': 'naarah', 'claim': 'finds', 'father': 'the-father', 'married': True}, DATA), 'the husband'),
    ('Mishnah Ketubot 4:1 — come of age: her own',
     lambda: standing({'party': 'bogeret', 'claim': 'fine'}, DATA), 'herself'),
    # F5 — the one wronged, the heirs, the convert (Num 5:7-8; Sifrei Bamidbar 2:1, 3:1, 4:1; Mishnah Bava Kamma 9:9, 9:11)
    ('Num 5:7 — "to him against whom he was guilty": the free man himself',
     lambda: standing({'party': 'free_man', 'claim': 'restitution'}, DATA), 'himself'),
    ('Sifrei Bamidbar 2:1 — a woman equal to a man for all damages: herself',
     lambda: standing({'party': 'free_woman', 'claim': 'restitution'}, DATA), 'herself'),
    ('Sifrei Bamidbar 3:1 / Mishnah Bava Kamma 9:9 — robbed his father, who died: the father\'s sons (the ladder CALLED)',
     lambda: standing({'party': 'dead_man', 'claim': 'restitution', 'survivors': {'son': True}}, DATA), 'the heirs — the son'),
    ('Mishnah Bava Kamma 9:9 — no sons: the brothers (the ladder CALLED)',
     lambda: standing({'party': 'dead_man', 'claim': 'restitution', 'survivors': {'brothers': True}}, DATA), 'the heirs — the brothers'),
    ('Num 5:8 / Sifrei Bamidbar 4:1 / Mishnah Bava Kamma 9:11 — the convert who died without heirs: the priest (naso\'s cell CALLED)',
     lambda: standing({'party': 'dead_convert', 'claim': 'restitution', 'survivors': {}}, DATA), 'the priest'),
    ('Sifrei Bamidbar 4:1 — "is there a man in Israel who has no redeemer?": the line climbed (the ladder CALLED)',
     lambda: standing({'party': 'dead_man', 'claim': 'restitution', 'survivors': {}}, DATA), 'the heirs — the nearest of flesh — the line climbed to Reuben son of Jacob'),
    # THE WRAP: the scene on the world engine
    ('THE SCENE on the world engine — the wrap: the master read from the slave\'s ledger, the husband from the wife\'s, the holder derived where none is known (the tuple typed from the design)',
     lambda: (SCENE, [FX.NONE], [('INK', 'Exod 21:32, 21:22; Mishnah Bava Kamma 4:5, 8:3; Ketubot 6:1 — the bench world replayed')]),
     (['the-master'], ['the-master', 'the-master-of-the-nameless-slave'], ['jacob'], 'jacob', 'due_to_the_husband', 'the-master', True, 5)),
]

if __name__ == '__main__':
    ok = 0
    frac = {'INK': 0, 'MOVE': 0, 'DATA': 0}
    used_effects = []
    print()
    for label, fn, want in CASES:
        got, effects, prov = fn()
        hit = got == want
        ok += hit
        kinds = [k for k, _ in prov]
        cls = 'INK' if all(k == 'INK' for k in kinds) else ('MOVE' if 'MOVE' in kinds else 'DATA')
        frac[cls] += 1
        print('%s  [%s]  %s' % ('PASS' if hit else 'MISS', cls, label))
        if not hit:
            print('      expected: %s' % (want,))
            print('      got     : %s' % (got,))
        used_effects.extend(e for e in effects if e != FX.NONE)
        for kind, line in prov:
            print('        ->%s' % line)
    print()
    print('WATCH COVERAGE (the wrap):')
    _W.print_coverage()
    print('MATRIX: %d/%d cells match the answer sheet' % (ok, len(CASES)))
    n = len(CASES)
    print('FRACTIONS: pure ink %d/%d (%.0f%%) · named moves %d/%d (%.0f%%) · data %d/%d (%.0f%%)' %
          (frac['INK'], n, 100.0 * frac['INK'] / n, frac['MOVE'], n, 100.0 * frac['MOVE'] / n, frac['DATA'], n, 100.0 * frac['DATA'] / n))
    ops = {}
    for e in used_effects:
        ops[FX.REGISTRY[e]['ledger_op']] = ops.get(FX.REGISTRY[e]['ledger_op'], 0) + 1
    print('LEDGER OPS this span writes:', ', '.join('%s x%d' % kv for kv in sorted(ops.items())))
    print('THE PARAMETER ROWS: slaves_humiliation = %s; wifes_injury_split = %s; betrothal_ketubah = %s; fine_fixed_at = %s (the other settings recorded in DATA)' %
          tuple(DATA[k]['value'] for k in ('slaves_humiliation', 'wifes_injury_split', 'betrothal_ketubah', 'fine_fixed_at')))
    print('THE THREE JOBS OF THE NOUN: the VALUE stays in the event slot (victim), the SELECTOR stays in the event kind (the clause that runs), the STANDING is this function — read from the ledger, never typed.')
    print('THE LAWS THAT READ IT: world_engine.law_goring_ox (the slave branch), cold_run_naso.law_naso (the one wronged who died); every other law may call holder_of — none else is changed this sitting.')
    if ok == len(CASES):
        print('\nTHE STANDING FUNCTION COMPILES — who receives for the slave, the wife, the girl, the dead and the convert: one function over five seats, the ladder and the convert\'s cell called, the statuses written by the daemon at the relation lines; the two typed counterparties of the census gone.')

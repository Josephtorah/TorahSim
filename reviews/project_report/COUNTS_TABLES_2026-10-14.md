# The chart of counts by category — every variable and how many times it is used (2026-10-14)

**What this is.** One table per category of the simulation's named things, every row an item and every column a count, computed by `counts_census.py` beside this file (its print: `prints/counts_census_2026-10-14.out`). Nothing here is typed by hand. Every Hebrew word in table 2 and table 10 stands with its English in the same cell, in parentheses.

**How "use" is counted.** *Quoted uses in the Python* — the times the name appears inside quotes across the step-9 Python (the runners, the engine, the layers, the probes and gates), that is, the places the code names the thing. *Uses in the case files* — the times it appears in the answer-sheet test files (`cases_*.yaml`): a variable as a key of a case's input, a value as a value in any row. *On the main tape* — the one database's rows for the sequential run from Genesis 1:1 to Deuteronomy 34:12: an effect's ledger writes, an event kind's submissions, an entity's writes, a law's writes. A zero in a use column is a registered name the run never reached, not an error: a value typed only for an exam case, a kind only a scene submits, an entity only the stories name.

## 0. Summary — the categories

| category | items | with Hebrew | used (see source note) | source |
|---|---|---|---|---|
| variables (dimensions) | 158 | 147 | 157 | World/step9/vocabulary.yaml |
| values of the variables | 1779 | 1618 | 1766 | World/step9/vocabulary.yaml |
| effects a law writes | 1481 | 1481 | 1319 | World/step9/effect_vocabulary.yaml; the tape |
| event kinds | 1286 | 1286 | 995 | World/step9/event_vocabulary.yaml; the tape |
| laws (daemons) | 84 | — | 51 | World/step9/daemon_dispositions.yaml; the tape |
| entities | 339 | — | 261 | logic/corpus/entity_registry.yaml; the tape |
| cross-span edges | 1002 | — | 807 | World/step9/dependency_dispositions.yaml (edges; "used" = a live CALL) |
| pointer formulas | 231 | — | 101 | dependency_dispositions.yaml (pointers; "used" = CALL or RUN_CITATION) |
| calendar parameters | 75 | — | 67 | World/step9/calendar_parameters.yaml ("used" = exercised by a world) |
| type nouns across the books | 32 | 32 | 31 | types_census.py TYPES; Data/tanakh.sqlite ("used" = in two or more books) |
| runners (compiled spans) | 79 | — | 27 | World/step9/cold_run_*.py ("used" = has cell() calls) |

## 1. The variables (dimensions) — sorted by quoted uses in the Python

A variable is a named slot with a fixed set of values (table 2). *Introduced by* is the Mishnah or Talmud row that first needed the slot.

| variable | kind | values | values with Hebrew | introduced by | quoted uses in the Python | uses as an input key in case files | values named in the Python |
|---|---|---|---|---|---|---|---|
| subject | choice | 4 | 4 | Mishnah Eduyot 2:10 | 4563 | 5 | 4 |
| person | choice | 4 | 4 | Mishnah Yevamot 6:6 | 983 | 9 | 4 |
| day | choice | 2 | 2 | Mishnah Yoma 8:7 (context; the Shabbat term explicit at Yoma 85a) | 382 | 6 | 2 |
| query | choice | 1419 | 1277 | Mishnah Eduyot 2:10 | 342 | 1573 | 1419 |
| law | choice | 3 | 3 | Babylonian Talmud Sanhedrin 56a:24 (the seven-laws baraita) | 218 | 5 | 3 |
| counterparty | choice | 2 | 2 | Mishnah Nedarim 3:11 | 182 | 2 | 2 |
| count | choice | 1 | 1 | Pirkei Avot 3:6 | 169 | 1 | 1 |
| owner | choice | 2 | 2 | Mishnah Pesachim 2:2 | 158 | 4 | 2 |
| state | choice | 4 | 4 | Mishnah Makkot 3:3 | 127 | 8 | 4 |
| act | choice | 12 | 12 | Mishnah Shabbat 19:3 | 104 | 12 | 12 |
| stage | choice | 3 | 3 | Mishnah Bava Metzia 3:12 | 93 | 3 | 3 |
| born | choice | 2 | 2 | Mishnah Bekhorot 1:2 | 90 | 2 | 2 |
| mother | choice | 1 | 1 | Mishnah Kiddushin 3:12 | 70 | 1 | 1 |
| offerer | choice | 1 | 1 | Babylonian Talmud Avodah Zarah 51a:15 | 62 | 2 | 1 |
| children | list | 2 | 2 | Mishnah Yevamot 6:6 | 59 | 2 | 2 |
| intent | choice | 5 | 5 | Mishnah Pesachim 5:2 | 59 | 6 | 5 |
| offering | choice | 14 | 14 | Mishnah Pesachim 7:4 | 58 | 17 | 14 |
| placement | choice | 1 | 1 | Mishnah Megillah 4:8 | 52 | 1 | 1 |
| month | choice | 1 | 1 | Mishnah Pesachim 4:9 | 51 | 1 | 1 |
| vow | choice | 2 | 2 | Mishnah Nedarim 3:11 | 51 | 2 | 2 |
| victim | choice | 1 | 1 | Babylonian Talmud Sanhedrin 57b:5 | 49 | 1 | 1 |
| judges | choice | 1 | 1 | Babylonian Talmud Sanhedrin 57b:3 | 48 | 1 | 0 |
| material | choice | 3 | 3 | Mishnah Shabbat 2:3 | 40 | 4 | 3 |
| animal | choice | 5 | 5 | Mishnah Chullin 7:1 | 36 | 7 | 5 |
| pair | choice | 8 | 6 | Mishnah Chullin 8:4 | 30 | 8 | 8 |
| scope | choice | 1 | 1 | Mishnah Horayot 1:3 | 27 | 1 | 1 |
| witnesses | choice | 1 | 1 | Babylonian Talmud Sanhedrin 57b:2 | 27 | 3 | 0 |
| speech | choice | 2 | 2 | Mishnah Bava Metzia 4:10 | 26 | 2 | 2 |
| plea | choice | 1 | 1 | Mishnah Bava Kamma 9:8 | 24 | 2 | 1 |
| item | choice | 12 | 12 | Mishnah Kiddushin 2:9 | 22 | 15 | 12 |
| forewarned | choice | 1 | 1 | Babylonian Talmud Sanhedrin 57b:2 | 18 | 1 | 1 |
| service | choice | 4 | 4 | Mishnah Sanhedrin 7:6 | 18 | 4 | 4 |
| found | choice | 2 | 2 | Mishnah Yoma 8:7 | 17 | 2 | 2 |
| times | choice | 1 | 1 | Mishnah Bava Metzia 2:10 | 17 | 1 | 1 |
| bearer | choice | 4 | 4 | Mishnah Bekhorot 1:2 | 16 | 4 | 4 |
| partner | choice | 5 | 5 | Babylonian Talmud Sanhedrin 58a:8 | 16 | 5 | 5 |
| claimant | choice | 1 | 1 | Mishnah Shevuot 6:4 | 15 | 1 | 1 |
| statute | choice | 1 | 1 | Mishnah Pesachim 9:5 | 15 | 1 | 1 |
| target | choice | 3 | 3 | Babylonian Talmud Sanhedrin 72b:15 | 15 | 3 | 3 |
| occasion | choice | 2 | 2 | Mishnah Pesachim 9:3 | 13 | 2 | 2 |
| olive | integer | 0 | 0 | Mishnah Menachot 8:4 | 13 | 3 | 0 |
| relation | choice | 1 | 1 | Mishnah Rosh Hashanah 1:7 | 13 | 1 | 1 |
| food | choice | 4 | 4 | Babylonian Talmud Sanhedrin 59b:13 | 12 | 5 | 4 |
| keeper | choice | 3 | 3 | Mishnah Bava Metzia 7:8 | 11 | 3 | 3 |
| mixture | choice | 1 | 1 | Mishnah Zevachim 11:8 | 11 | 1 | 1 |
| use | choice | 1 | 1 | Mishnah Mikvaot 5:4 | 11 | 1 | 1 |
| actor | choice | 6 | 6 | Mishnah Shabbat 24:1 | 10 | 6 | 6 |
| event | choice | 3 | 3 | Mishnah Yoma 8:7 | 10 | 5 | 3 |
| wound | choice | 1 | 1 | Mishnah Sanhedrin 11:1 | 10 | 1 | 1 |
| birth | choice | 2 | 2 | Mishnah Bekhorot 2:6 | 9 | 2 | 2 |
| brought | choice | 1 | 1 | Mishnah Bikkurim 1:3 | 9 | 1 | 1 |
| eaten | choice | 3 | 2 | Mishnah Bava Kamma 2:2 | 9 | 4 | 3 |
| forgot | choice | 4 | 2 | Mishnah Shabbat 7:1 | 9 | 4 | 4 |
| moment | choice | 11 | 11 | Mishnah Bava Kamma 4:8 | 9 | 11 | 10 |
| guarded | choice | 1 | 1 | Mishnah Bava Kamma 4:9 | 8 | 1 | 1 |
| temple | choice | 3 | 3 | Mishnah Shekalim 8:8 | 8 | 3 | 3 |
| contents | choice | 1 | 1 | Mishnah Bava Kamma 6:5 | 7 | 1 | 1 |
| direction | choice | 1 | 1 | Mishnah Sotah 1:9 | 7 | 2 | 1 |
| era | choice | 3 | 3 | Babylonian Talmud Sanhedrin 59b:13 | 7 | 6 | 3 |
| lamps | integer | 0 | 0 | Mishnah Menachot 3:7 | 7 | 3 | 0 |
| medium | choice | 1 | 1 | Mishnah Pesachim 2:8 | 7 | 1 | 1 |
| case_type | choice | 4 | 4 | Mishnah Sanhedrin 1:1 | 6 | 9 | 4 |
| compartments | choice | 1 | 1 | Mishnah Sanhedrin 11:3 | 6 | 1 | 1 |
| payment | choice | 3 | 0 | Mishnah Shekalim 1:6 | 6 | 3 | 3 |
| said | choice | 1 | 1 | Babylonian Talmud Sanhedrin 72b:17 | 6 | 1 | 1 |
| via | choice | 3 | 3 | Mishnah Bava Kamma 6:4 | 6 | 3 | 3 |
| fell | choice | 2 | 2 | Mishnah Bava Kamma 5:6 | 5 | 2 | 2 |
| repeated_at_sinai | choice | 2 | 2 | Babylonian Talmud Sanhedrin 59a:11 | 5 | 2 | 2 |
| dish | choice | 1 | 1 | Mishnah Beitzah 2:7 | 4 | 1 | 0 |
| held | choice | 2 | 1 | Babylonian Talmud Sukkah 45b | 4 | 2 | 2 |
| lineage | choice | 3 | 3 | Babylonian Talmud Sanhedrin 59b:10 | 4 | 3 | 3 |
| oath_scope | choice | 7 | 7 | Mishnah Shevuot 4:10 | 4 | 7 | 7 |
| owner_helps | choice | 1 | 1 | Mishnah Bava Metzia 2:10 | 4 | 1 | 1 |
| thigh | choice | 2 | 2 | Mishnah Chullin 7:1 | 4 | 1 | 2 |
| branches | integer | 0 | 0 | Mishnah Menachot 3:7 | 3 | 3 | 0 |
| commandment | choice | 3 | 3 | Babylonian Talmud Sanhedrin 59b:1 | 3 | 6 | 3 |
| court_state | choice | 6 | 6 | Mishnah Horayot 1:4 | 3 | 6 | 6 |
| exchange | choice | 3 | 2 | Mishnah Menachot 11:7 | 3 | 3 | 3 |
| lifted | choice | 1 | 1 | Mishnah Shabbat 1:1 | 3 | 1 | 1 |
| part | choice | 2 | 2 | Mishnah Chullin 7:1 | 3 | 2 | 2 |
| proof | choice | 3 | 3 | Mishnah Bava Kamma 9:8 | 3 | 3 | 3 |
| testified | choice | 2 | 2 | Mishnah Makkot 1:2 | 3 | 2 | 2 |
| uncertain | multi_choice | 3 | 3 | Mishnah Yoma 8:7 — סָפֵק (safek, 'doubt') three times in one row | 3 | 1 | 0 |
| broke | choice | 1 | 1 | Mishnah Sanhedrin 8:6 | 2 | 2 | 1 |
| killer | choice | 1 | 1 | Babylonian Talmud Sanhedrin 57b:9 | 2 | 1 | 1 |
| married_years | integer | 0 | 0 | Mishnah Yevamot 6:6 — עֶשֶׂר שָׁנִים (eser shanim, 'ten years') | 2 | 2 | 0 |
| offender | choice | 2 | 2 | Mishnah Sanhedrin 7:4 | 2 | 2 | 2 |
| placed | choice | 1 | 1 | Mishnah Shabbat 1:1 | 2 | 1 | 1 |
| sale | choice | 1 | 1 | Mishnah Bava Kamma 7:5 | 2 | 1 | 1 |
| slaughtered_for | choice | 2 | 2 | Mishnah Pesachim 5:3 | 2 | 2 | 2 |
| token | choice | 2 | 2 | Babylonian Talmud Sanhedrin 56b:4-7 (the word-by-word derivation) | 2 | 2 | 2 |
| addition_status | choice | 1 | 0 | Mishnah Shevuot 2:2 | 1 | 1 | 1 |
| admitted_kind | choice | 2 | 2 | Mishnah Shevuot 6:3 | 1 | 2 | 2 |
| aimed_at | choice | 1 | 1 | Mishnah Bava Kamma 4:6 | 1 | 1 | 1 |
| amenity | choice | 5 | 4 | Mishnah Eruvin 2:5 | 1 | 1 | 3 |
| animal_class | choice | 2 | 2 | Mishnah Chullin 10:1 | 1 | 2 | 2 |
| appearer | choice | 1 | 1 | Mishnah Chagigah 1:1 | 1 | 1 | 1 |
| asked_forgiveness | choice | 2 | 1 | Mishnah Bava Kamma 8:7 | 1 | 1 | 2 |
| bench | choice | 1 | 1 | Mishnah Rosh Hashanah 2:9 | 1 | 1 | 1 |
| births | integer | 0 | 0 | Mishnah Yevamot 6:6 — וְלֹא יָלְדָה ('and she did not give birth') | 1 | 1 | 0 |
| blood_license | choice | 2 | 2 | Mishnah Sanhedrin 8:6 | 1 | 2 | 2 |
| blood_source | choice | 2 | 2 | Mishnah Keritot 5:1 | 1 | 2 | 2 |
| born_after | choice | 1 | 1 | Mishnah Bekhorot 8:1 | 1 | 1 | 1 |
| brother_from | choice | 1 | 1 | Mishnah Yevamot 2:5 | 1 | 1 | 1 |
| candidate | choice | 2 | 2 | Mishnah Sanhedrin 3:3 | 1 | 2 | 2 |
| child_state | choice | 2 | 2 | Mishnah Shabbat 19:3 | 1 | 2 | 2 |
| circumciser | choice | 1 | 1 | Babylonian Talmud Avodah Zarah 26b:12 | 1 | 1 | 1 |
| cubit_handbreadths | integer | 0 | 0 | Mishnah Menachot 11:5 | 1 | 2 | 0 |
| damage_domain | choice | 2 | 2 | Mishnah Bava Kamma 2:2 | 1 | 2 | 2 |
| defect | choice | 2 | 2 | Babylonian Talmud Avodah Zarah 51a:15 | 1 | 2 | 2 |
| depth | choice | 2 | 2 | Mishnah Bava Kamma 5:5 | 1 | 2 | 2 |
| destination | choice | 2 | 2 | Mishnah Menachot 8:4 | 1 | 3 | 2 |
| dimension_asked | choice | 2 | 2 | Mishnah Chullin 8:6 | 1 | 2 | 2 |
| duty | choice | 1 | 1 | Mishnah Pesachim 10:5 | 1 | 1 | 1 |
| element | choice | 1 | 1 | Mishnah Yadayim 4:8 | 1 | 1 | 1 |
| error_scope | choice | 2 | 2 | Mishnah Horayot 1:3 | 1 | 2 | 2 |
| extension_elements | list | 6 | 6 | Mishnah Shevuot 2:2 | 1 | 2 | 6 |
| food_state | choice | 3 | 3 | Mishnah Zevachim 13:2 | 1 | 3 | 3 |
| funds_source | choice | 1 | 1 | Mishnah Shekalim 4:6 | 1 | 1 | 1 |
| grower | choice | 1 | 1 | Mishnah Bikkurim 1:2 | 1 | 1 | 1 |
| holders | choice | 1 | 1 | Mishnah Bava Kamma 5:6 | 1 | 1 | 1 |
| injurer_paid | choice | 2 | 1 | Mishnah Bava Kamma 8:7 | 1 | 1 | 2 |
| length_to_width | choice | 3 | 2 | Mishnah Eruvin 2:5 | 1 | 1 | 2 |
| load | choice | 1 | 1 | Mishnah Bava Metzia 2:10 | 1 | 1 | 1 |
| loaf_state | choice | 4 | 4 | Mishnah Menachot 7:3 | 1 | 4 | 4 |
| made_for | choice | 2 | 2 | Mishnah Challah 1:6 | 1 | 1 | 1 |
| member | choice | 1 | 1 | Pirkei Avot 5:6 | 1 | 1 | 1 |
| miscarriage_at_year | integer | 0 | 0 | Mishnah Yevamot 6:6 — הִפִּילָה ('she miscarried'), the restart clause | 1 | 1 | 0 |
| mother_slaughtered | choice | 2 | 2 | Mishnah Chullin 5:5 | 1 | 2 | 2 |
| occupation | choice | 1 | 1 | Mishnah Ketubot 5:6 | 1 | 1 | 1 |
| offense | choice | 3 | 3 | Mishnah Keritot 1:1 | 1 | 2 | 3 |
| offering_class | choice | 2 | 2 | Mishnah Zevachim 14:10 | 1 | 2 | 2 |
| offering_defect | choice | 2 | 2 | Mishnah Zevachim 8:12 | 1 | 2 | 2 |
| offering_state | choice | 2 | 2 | Mishnah Zevachim 12:2 | 1 | 2 | 2 |
| offspring_slaughtered | choice | 2 | 2 | Mishnah Chullin 5:5 | 1 | 2 | 2 |
| order_from | choice | 1 | 1 | Mishnah Bava Metzia 2:10 | 1 | 1 | 1 |
| passage | choice | 3 | 0 | Mishnah Megillah 4:10 | 1 | 3 | 3 |
| payer | choice | 8 | 8 | Mishnah Shekalim 1:3 | 1 | 3 | 8 |
| petitioner | choice | 4 | 3 | Mishnah Yoma 7:5 | 1 | 4 | 3 |
| pressing | integer | 0 | 0 | Mishnah Menachot 8:4 | 1 | 3 | 0 |
| priest_state | choice | 1 | 1 | Mishnah Zevachim 12:1 | 1 | 1 | 1 |
| provoked | choice | 1 | 1 | Mishnah Bava Kamma 4:4 | 1 | 1 | 1 |
| ruling_scope | choice | 4 | 4 | Mishnah Horayot 2:2 | 1 | 4 | 4 |
| said_to_noahides | choice | 1 | 1 | Babylonian Talmud Sanhedrin 59a:11 | 1 | 2 | 1 |
| seen_by | choice | 1 | 1 | Mishnah Rosh Hashanah 3:1 | 1 | 1 | 1 |
| sequence | choice | 2 | 2 | Mishnah Bava Metzia 8:1 | 1 | 2 | 2 |
| shape | choice | 1 | 1 | Mishnah Megillah 4:8 | 1 | 1 | 1 |
| situation | choice | 1 | 1 | Mishnah Eruvin 4:5 | 1 | 1 | 1 |
| slaughter_time | choice | 1 | 1 | Mishnah Pesachim 5:3 | 1 | 1 | 1 |
| subject_gender | choice | 1 | 1 | Babylonian Talmud Sanhedrin 57b:10 | 1 | 1 | 1 |
| thief_from | choice | 1 | 1 | Mishnah Bava Kamma 7:1 | 1 | 1 | 1 |
| touched_by | choice | 1 | 1 | Mishnah Middot 3:4 | 1 | 1 | 1 |
| victim_asked | choice | 1 | 1 | Mishnah Bava Kamma 8:7 | 1 | 1 | 1 |
| victim_owner | choice | 1 | 1 | Mishnah Bava Kamma 4:3 | 1 | 1 | 1 |
| victim_withholds | choice | 1 | 1 | Mishnah Bava Kamma 8:7 | 1 | 1 | 1 |
| water_body | choice | 2 | 2 | Mishnah Mikvaot 5:4 | 1 | 1 | 2 |
| witness_is | choice | 2 | 2 | Babylonian Talmud Sanhedrin 57b:2 | 1 | 2 | 2 |
| wearer | choice | 1 | 1 | Mishnah Shabbat 6:9 | 0 | 1 | 0 |

## 2. The values — every value of every variable, with its Hebrew and English

| variable | value | Hebrew (English) | quoted uses in the Python | uses in case files |
|---|---|---|---|---|
| actor | moses | משֶׁה (Moses) | 496 | 1 |
| mother_slaughtered | day | הַיּוֹם (in the daytime) | 382 | 1 |
| testified | lashes | שֶׁהוּא חַיָּב מַלְקוּת (that he is liable to lashes) | 283 | 2 |
| stage | verdict | גְּמַר דִּין (the verdict stage) | 214 | 1 |
| admitted_kind | land | קַרְקָעוֹת (land) | 109 | 1 |
| payer | priest | כֹּהֲנִים (a priest — not pledged, for the ways of peace) | 93 | 2 |
| person | priest | כֹּהֵן (a priest) | 93 | 2 |
| forgot | days | knew the principle, forgot which day | 76 | 1 |
| payer | slave | עֲבָדִים (a slave — not pledged) | 64 | 0 |
| person | man | אָדָם (a person/man — the Mishnah's subject of the duty ('a man may not neglect...')) | 60 | 5 |
| count | one | אֶחָד (one) | 59 | 3 |
| children | male | זָכָר (male) | 56 | 4 |
| partner | male | זָכָר (a male) | 56 | 4 |
| offering | most_holy | קָדְשֵׁי קָדָשִׁים (most holy offerings) | 55 | 2 |
| query | eating_window | הַפֶּסַח אַחַר חֲצוֹת (the Passover after midnight) | 54 | 2 |
| petitioner | court | בֵית דִּין (the court) | 52 | 1 |
| killer | woman | בַּת נֹחַ שֶׁהָרְגָה (a daughter of Noach who killed) | 50 | 6 |
| payer | woman | נָשִׁים (a woman — not pledged) | 50 | 6 |
| person | woman | אִשָּׁה (woman) | 50 | 6 |
| subject_gender | woman | בַּת נֹחַ שֶׁזִּנְּתָה (a daughter of Noach who was unfaithful) | 50 | 6 |
| witness_is | woman | מִפִּי אִשָּׁה (from a woman's mouth (her testimony)) | 50 | 6 |
| amenity | none | none of these (R. Akiva permits on the measure alone) | 47 | 3 |
| length_to_width | equal | a square enclosure | 47 | 0 |
| wound | none | עַד שֶׁיַּעֲשֶׂה בָהֶן חַבּוּרָה (no wound made) | 47 | 3 |
| era | adam | אָדָם הָרִאשׁוֹן (the first man (before the flood grant)) | 43 | 1 |
| actor | minor | קָטָן (a minor) | 39 | 2 |
| claimant | minor | קָטָן (a minor) | 39 | 2 |
| payer | minor | קְטַנִּים (a minor — not pledged; began by father never stops) | 39 | 2 |
| state | pure | בַּפֶּסַח הַטָּהוֹר (in the pure Passover) | 39 | 2 |
| animal | bird | עוֹף (fowl — excluded, 'for it has no spoon (of the thigh)') | 36 | 1 |
| partner | animal | בְּהֵמָה וְחַיָּה (beast and wild animal) | 36 | 1 |
| payer | levite | לְוִיִּם (a Levite — pledged) | 35 | 0 |
| actor | gentile | נָכְרִי (a gentile) | 34 | 4 |
| circumciser | gentile | עוֹבֵד כּוֹכָבִים (a gentile (as the circumciser)) | 34 | 4 |
| mother_slaughtered | night | הַלַּיְלָה (at night) | 34 | 1 |
| owner | gentile | שֶׁל נָכְרִי (a gentile's) | 34 | 4 |
| asked_forgiveness | yes | שֶׁיְּבַקֵּשׁ מִמֶּנּוּ (that he ask of him) | 32 | 6 |
| injurer_paid | yes | אַף עַל פִּי שֶׁהוּא נוֹתֵן לוֹ (even though he gives him (the payment)) | 32 | 6 |
| repeated_at_sinai | yes | וְנִשְׁנֵית בְּסִינַי (and repeated at Sinai) | 32 | 6 |
| said_to_noahides | yes | שֶׁנֶּאֶמְרָה לִבְנֵי נֹחַ (said to the sons of Noach) | 32 | 6 |
| victim_asked | yes | שֶׁיְּבַקֵּשׁ מִמֶּנּוּ (the injurer sought forgiveness of him) | 32 | 6 |
| victim_withholds | yes | אַכְזָרִי (withholds forgiveness (the row's 'cruel')) | 32 | 6 |
| children | female | נְקֵבָה (female) | 31 | 1 |
| asked_forgiveness | no | forgiveness never sought | 30 | 6 |
| forewarned | no | שֶׁלֹּא בְּהַתְרָאָה (without forewarning) | 30 | 6 |
| injurer_paid | no | payment not made | 30 | 6 |
| offering | shelamim | שְׁלָמִים (a peace offering) | 30 | 1 |
| owner_helps | no | הוֹאִיל וְעָלֶיךָ מִצְוָה (the owner sat aside) | 30 | 6 |
| repeated_at_sinai | no | וְלֹא נִשְׁנֵית בְּסִינַי (and not repeated at Sinai) | 30 | 6 |
| animal | beast | בְּהֵמָה (domesticated animal (the row pairs it with חַיָּה, the wild animal)) | 29 | 3 |
| counterparty | israelite | יִשְׂרָאֵל (an Israelite) | 28 | 4 |
| owner | israelite | שֶׁל יִשְׂרָאֵל (an Israelite's) | 28 | 4 |
| payer | israelite | יִשְׂרְאֵלִים (an Israelite — pledged) | 28 | 4 |
| payer | convert | גֵּרִים (a convert — pledged) | 26 | 0 |
| extension_elements | prophet | נָבִיא (the prophet) | 25 | 2 |
| keeper | paid | נוֹשֵׂא שָׂכָר (the paid keeper) | 24 | 1 |
| actor | miriam | מִרְיָם (Miriam) | 22 | 1 |
| query | plate_propitiates | Plate propitiates — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-0… | 22 | 2 |
| blood_license | standing | אֵין לוֹ דָמִים (no blood guilt for his killer) | 21 | 1 |
| keeper | borrower | הַשּׁוֹאֵל (the borrower) | 21 | 1 |
| occasion | yom_kippur | יוֹם הַכִּפּוּרִים (the Day of Atonement) | 21 | 1 |
| offering_class | individual | קָרְבְּנוֹת יָחִיד (an individual's offerings) | 20 | 1 |
| thief_from | thief | הַגּוֹנֵב אַחַר הַגַּנָּב (one who steals from the thief) | 20 | 1 |
| offering | chatat | חַטָּאת (a sin offering) | 19 | 1 |
| bearer | donkey | חֲמוֹר (a donkey) | 18 | 1 |
| item | breast_thigh | חָזֶה וָשׁוֹק (the breast and thigh — the waved dues) | 17 | 1 |
| length_to_width | double | אָרְכָּהּ פִּי שְׁנַיִם בְּרָחְבָּהּ (length double its width — the courtyard's own propo… | 17 | 2 |
| thigh | right | יָרֵךְ שֶׁל יָמִין (the right thigh) | 16 | 1 |
| extension_elements | song | שִׁיר (song) | 15 | 1 |
| item | the_blood | הַדָּם (the offering's blood itself) | 15 | 2 |
| keeper | unpaid | שׁוֹמֵר חִנָּם (the unpaid keeper) | 15 | 1 |
| offering_defect | impurity | טָמֵא (the offering became impure — within the plate’s jurisdiction) | 15 | 1 |
| query | utterance_oath | שְׁבוּעַת בִּטּוּי (the oath of utterance) | 15 | 3 |
| day | shabbat | שַׁבָּת (Shabbat) | 14 | 5 |
| law | robbery | גָּזֵל (robbery) | 14 | 1 |
| actor | king | מֶלֶךְ (the king/leader of Horayot's talui row) | 13 | 4 |
| destination | menorah | מְנוֹרָה (the lamp — the crushed first pressing only) | 13 | 2 |
| extension_elements | king | מֶלֶךְ (the king) | 13 | 4 |
| item | showbread | לֶחֶם הַפָּנִים (the showbread — bread of the face) | 13 | 2 |
| petitioner | king | מֶלֶךְ (the king) | 13 | 4 |
| error_scope | partial | לְבַטֵּל מִקְצָת (the court nullified part and kept part) | 12 | 1 |
| item | two_loaves | שְׁתֵּי הַלֶּחֶם (the two loaves of Shavuot) | 12 | 2 |
| query | two_loaves | לֶחֶם מִשְׁנֶה (breaking bread over two loaves) | 12 | 2 |
| appearer | lame | הַחִגֵּר (the lame) | 11 | 1 |
| direction | good | לְעִנְיַן הַטּוֹבָה (in the good direction) | 11 | 2 |
| offender | murderer | הַנֶּהֱרָגִים (those executed by sword) | 11 | 1 |
| offering | pesach | הַפֶּסַח (the Passover offering) | 11 | 4 |
| state | onen | אוֹנֵן (the pre burial mourner) | 11 | 2 |
| statute | pesach | פֶּסַח (the Passover statute) | 11 | 4 |
| item | leaven | חָמֵץ (leavened bread) | 10 | 1 |
| offering | bird_olah | עוֹלַת הָעוֹף (the bird burnt offering) | 10 | 1 |
| offering | todah | תּוֹדָה (the thanksgiving offering) | 10 | 1 |
| query | measure_for_measure | וְכֵן לְעִנְיַן הַטּוֹבָה (and so for the good — the measure question) | 10 | 2 |
| act | circumcision | מִילָה (the circumcision itself) | 9 | 5 |
| case_type | capital | דִּינֵי נְפָשׁוֹת (capital cases) | 9 | 5 |
| commandment | circumcision | מִילָה (circumcision) | 9 | 5 |
| damage_domain | public | רְשׁוּת הָרַבִּים (the public domain) | 9 | 1 |
| law | bloodshed | שְׁפִיכוּת דָּמִים (bloodshed) | 9 | 3 |
| water_body | sea | כָּל הַיַּמִּים (any sea ('all the seas')) | 9 | 1 |
| destination | meal_offering | מְנָחוֹת (the meal offerings — the stricter grade not demanded) | 8 | 1 |
| victim_owner | temple | שֶׁל הֶקְדֵּשׁ (the Temple's) | 8 | 1 |
| compartments | five | חֲמִשָּׁה טוֹטָפוֹת (five compartments) | 7 | 1 |
| defect | terefah | טְרֵפָה (mortally injured (cannot live/breed)) | 7 | 1 |
| intent | not_for_its_name | שֶׁלֹּא לִשְׁמוֹ (not for its name) | 7 | 1 |
| item | fistful | הַקֹּמֶץ (the removed handful of the meal offering) | 7 | 2 |
| offering | asham | אָשָׁם (a guilt offering) | 7 | 1 |
| relation | father_and_son | אָב וּבְנוֹ (father and son) | 7 | 1 |
| temple | absent | שֶׁלֹּא בִּפְנֵי הַבַּיִת (the Temple not standing) | 7 | 1 |
| actor | anointed_priest | כֹּהֵן מָשִׁיחַ (the anointed priest) | 6 | 1 |
| moment | dead_before_him | שֶׁמֵּתוֹ מֻטָּל לְפָנָיו (while his dead lies before him) | 6 | 1 |
| query | canon_channel | וְאֶתְּנָה לְךָ אֶת לֻחֹת הָאֶבֶן וְהַתּוֹרָה וְהַמִּצְוָה (the whole canon enumerated fr… | 6 | 1 |
| query | chagigah_overnight | זֶבַח חַג הַפָּסַח (the festival offering under the overnight ban) | 6 | 2 |
| query | chagigah_overnight | בקר ראשון (the first morning — from the juxtaposed firstfruits) | 6 | 2 |
| query | song_mode | כְּקוֹרִין אֶת הַהַלֵּל (as the Hallel is read — the mode question) | 6 | 1 |
| query | ten_crowns | נָטַל עֶשֶׂר עֲטָרוֹת (the erection day's ten firsts) | 6 | 1 |
| era | noach | בְּנֵי נֹחַ (the sons of Noach (after the Gen 9:3 grant)) | 5 | 4 |
| held | inverted | held against the way of growth | 5 | 1 |
| oath_scope | blanket_congregation | אָמַר בְּבֵית הַכְּנֶסֶת (the synagogue blanket adjuration) | 5 | 1 |
| query | karet_count | Karet count — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) | 5 | 1 |
| query | lashes_discharge_karet | Lashes discharge karet — a query row of the the day's atonement docket (round 44; the Heb… | 5 | 1 |
| query | raised_hand | למה תכה רעך (why would you strike your fellow) | 5 | 1 |
| thigh | left | יָרֵךְ שֶׁל שְׂמֹאל (the left thigh) | 5 | 0 |
| witness_is | relative | קָרוֹב (a relative) | 5 | 1 |
| animal | fetus | שָׁלִיל (the fetus found in the slaughtered mother) | 4 | 2 |
| animal | impure_species | טְמֵאָה (an impure species — the 7:6 dispute's subject) | 4 | 1 |
| court_state | mufla_absent | מֻפְלָא שֶׁל בֵּית דִּין לֹא הָיָה שָׁם (the chief absent) | 4 | 1 |
| food | meat | בָּשָׂר (meat) | 4 | 2 |
| material | flax | פִשְׁתָּן (flax — the one tree product that wicks and tents (the spread TENT of Exod 40:1… | 4 | 1 |
| priest_state | tvul_yom | טְבוּל יוֹם (immersed that day, awaiting nightfall) | 4 | 1 |
| query | tamei_ate | טָמֵא שֶׁאָכַל (the impure person who ate sacrificial food) | 4 | 3 |
| ruling_scope | sinned_before_appointment | עַד שֶׁלֹּא נִתְמַנּוּ (sinned before appointment) | 4 | 1 |
| target | pursuer_to_kill | רוֹדֵף (a pursuer chasing his fellow to kill him) | 4 | 1 |
| victim | fetus | עֻבָּר (the fetus ('the man within a man')) | 4 | 2 |
| act | bathing | מַרְחִיצִין (bathing (the child)) | 3 | 1 |
| act | left_over | הַמּוֹתִיר (left over) | 3 | 1 |
| amenity | dwelling | בֵית דִּירָה (a dwelling) | 3 | 0 |
| born_after | stillbirth | הַבָּא אַחַר הַנְּפָלִים (the one who comes after stillbirths) | 3 | 1 |
| broke | jar | שָׁבַר אֶת הֶחָבִית (he broke the jar) | 3 | 2 |
| candidate | dice_player | הַמְשַׂחֵק בְּקֻבְיָא (the dice player) | 3 | 1 |
| duty | maror | מָרוֹר (the bitter herb) | 3 | 1 |
| extension_elements | sanhedrin_71 | סַנְהֶדְרִין שֶׁל שִׁבְעִים וְאֶחָד (a Sanhedrin of seventy one) | 3 | 1 |
| extension_elements | two_thanksgivings | שְׁתֵּי תוֹדוֹת (two thanksgiving offerings) | 3 | 1 |
| extension_elements | urim_tummim | אוּרִים וְתֻמִּים (the Urim and Tummim) | 3 | 1 |
| item | bells | זוֹגִין (bells — the hem bell's own token in Sabbath adornment law) | 3 | 1 |
| item | stoned_ox | שׁוֹר הַנִּסְקָל (the stoned ox) | 3 | 1 |
| law | mixed_kinds | כִּלְאַיִם (mixed kinds (crossbreeding)) | 3 | 1 |
| member | manna | הַמָּן (the manna) | 3 | 1 |
| moment | before_midnight | קֹדֶם חֲצוֹת (before midnight) | 3 | 1 |
| offering_class | communal | קָרְבְּנוֹת צִבּוּר (communal offerings) | 3 | 1 |
| offering_defect | exited | יוֹצֵא (the offering left its bounds — outside the plate’s jurisdiction) | 3 | 1 |
| plea | stolen | נִגְנָב (it was stolen) | 3 | 2 |
| query | basket_under_the_vine | Basket under the vine — a query row of the the poor gifts docket (round 44; the Hebrew of… | 3 | 1 |
| query | blood_not_stain | דם ולא כתם (blood and not a stain) | 3 | 1 |
| query | confession_order | עָוִיתִי פָּשַׁעְתִּי וְחָטָאתִי (the confession's order — the two recorded arms) | 3 | 1 |
| query | conviction_stands | נֶהֱרָג בְּדַיָּן אֶחָד ("executed by one judge..." — the procedure frame) | 3 | 5 |
| query | court_size | דִּינֵי מָמוֹנוֹת בִּשְׁלֹשָׁה (the bench size) | 3 | 6 |
| query | crown_consonants | כתיב זר וקרינן זיר (written stranger, read crown) | 3 | 1 |
| query | doubled_it | תרי הוא כתיבי (two "it"s are written) | 3 | 1 |
| query | duty_precedence | מִצְוַת פְּדִיָּה קוֹדֶמֶת (which duty precedes) | 3 | 4 |
| query | hearth_chamber | בֵּית הַמּוֹקֵד (the Hearth Chamber's fire against the habitations clause) | 3 | 1 |
| query | hospitality_rank | גדולה הכנסת אורחין מהקבלת פני שכינה (hospitality is greater than receiving the face of th… | 3 | 1 |
| query | morning_prayer_founder | אברהם תקן תפלת שחרית (Abraham instituted the morning prayer) | 3 | 1 |
| query | mother_exempt | אותו ולא אותה ("him" — and not her) | 3 | 1 |
| query | prohibition_class | אוֹסְרִין בְּכָל שֶׁהֵן (forbidding in any amount — the class question) | 3 | 1 |
| query | punished_bow_warning | כי לא תשתחוה לאל אחר (you shall not bow to another god — the warning) | 3 | 1 |
| query | red_line | חוט של סיקרא חוגרו באמצע (a crimson thread girds it at the middle) | 3 | 1 |
| query | scribes_adornment | עיטור סופרים — אחר תעבורו (the scribes' adornment — "afterward you shall pass on") | 3 | 1 |
| query | shema_evening_first | יליף מברייתו של עולם (learned from the creation of the world) | 3 | 1 |
| query | trousers_gap | מכנסים אין כתובין בפרשה (the trousers are not written in the portion) | 3 | 1 |
| sequence | owner_first | שָׁאַל הַבְּעָלִים וְאַחַר כָּךְ (the owner engaged first) | 3 | 3 |
| slaughter_time | before_midday | קֹדֶם חֲצוֹת (before midday) | 3 | 1 |
| temple | tabernacle | מִשְׁכָּן (the tabernacle — the wilderness sanctuary) | 3 | 1 |
| via | incompetent | חֵרֵשׁ שׁוֹטֶה וְקָטָן (the deaf mute, the deranged, the minor) | 3 | 1 |
| admitted_kind | different | טְעָנוֹ חִטִּין וְהוֹדָה לוֹ בִשְׂעֹרִים (admitted a different kind) | 2 | 1 |
| brother_from | slave_woman | מִן הַשִּׁפְחָה (from the slave woman) | 2 | 2 |
| case_type | fines | הָאוֹנֵס וְהַמְפַתֶּה (the fine cases) | 2 | 2 |
| commandment | procreation | פְּרִיָּה וּרְבִיָּה (procreation (be fruitful and multiply)) | 2 | 1 |
| commandment | sciatic_nerve | גִּיד הַנָּשֶׁה (the sinew of the thigh vein) | 2 | 2 |
| item | donkey_firstling | פֶּטֶר חֲמוֹר (the firstling of a donkey) | 2 | 2 |
| lifted | poor_man | הֶעָנִי (the poor man) | 2 | 2 |
| mother | slave_woman | שִׁפְחָה (a slave woman) | 2 | 2 |
| oath_scope | demanded_by_messenger | שִׁלַּח בְּיַד עַבְדּוֹ (demanded through a messenger) | 2 | 1 |
| oath_scope | oath_before_knowledge | קָדְמָה שְׁבוּעָה לָעֵדוּת (the oath preceded the knowledge) | 2 | 1 |
| oath_scope | promised_gift_claim | שֶׁעָתִיד לִתֵּן לִי (a promised gift claim) | 2 | 1 |
| placed | poor_man | הֶעָנִי (the poor man) | 2 | 2 |
| query | betrothal_with | הַמְקַדֵּשׁ בְּ (betrothal with a forbidden item) | 2 | 2 |
| query | court_error | הוֹרוּ בֵית דִּין (the court ruled in error) | 2 | 2 |
| query | craftsmen_payment | Craftsmen payment — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09… | 2 | 2 |
| query | craftsmen_payment | ועשו לי משלי (they shall make Me — from what is Mine) | 2 | 2 |
| query | day_boundary_source | מֵעֶרֶב עַד עֶרֶב (the verse fixing that the day begins at evening) | 2 | 2 |
| query | day_boundary_source | עַד יוֹם הָאֶחָד וְעֶשְׂרִים לַחֹדֶשׁ בָּעָרֶב (the day follows the night — the two deriv… | 2 | 2 |
| query | donkey_firstling | פֶּטֶר חֲמוֹר (the firstling of a donkey) | 2 | 2 |
| query | execution_mode | אֵלּוּ הֵן הַנִּסְקָלִין (the execution mode) | 2 | 2 |
| query | karpef_carrying | Karpef carrying — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-0… | 2 | 3 |
| query | noahide_executed_for | בֶּן נֹחַ נֶהֱרָג ("a Noahide is executed for..." — the count ladder frame) | 2 | 4 |
| query | partition_count | Partition count — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-0… | 2 | 3 |
| query | partition_count | והבדילה הפרכת לכם (the curtain shall divide for you) | 2 | 3 |
| query | priesthood_transfer | ביקש הקב״ה להוציא כהונה משם (the Holy One sought to bring the priesthood from Shem) | 2 | 2 |
| query | rest_roster | נוֹתֵן כִּיסוֹ לְנָכְרִי (gives his purse to a gentile — the roster question) | 2 | 2 |
| query | species_scope | דִּבֶּר הַכָּתוּב בַּהֹוֶה (the ordinary case generalization question) | 2 | 2 |
| query | tefillin_form | הָעוֹשֶׂה תְפִלָּתוֹ עֲגֻלָּה (one who makes his tefillin round — the form question) | 2 | 4 |
| query | testimony_oath | שְׁבוּעַת הָעֵדוּת (the oath of testimony) | 2 | 6 |
| shape | round | עֲגֻלָּה (round) | 2 | 1 |
| state | muad | מוּעָד (forewarned) | 2 | 2 |
| state | tam | תָּם (innocent — the un forewarned ox) | 2 | 2 |
| subject | generation_of_the_flood | דּוֹר הַמַּבּוּל (the generation of the flood) | 2 | 2 |
| touched_by | iron | בַּרְזֶל (iron) | 2 | 1 |
| via | wind | לִבְּתָה הָרוּחַ (the wind fanned it) | 2 | 1 |
| act | accepted_responsibility | קִבֵּל עָלָיו אַחֲרָיוּת (the Jew accepted responsibility for the deposit) | 1 | 1 |
| act | ate_on_pesach | הָאוֹכֵל חָמֵץ בְּפֶסַח (ate leaven on Passover) | 1 | 1 |
| act | blinded_own_slave | סִמֵּא אֶת עֵין עַבְדּוֹ (blinded his own slave's eye) | 1 | 1 |
| act | broke_bone | הַשּׁוֹבֵר אֶת הָעֶצֶם (broke the bone) | 1 | 1 |
| act | designated_room | יִחֵד לוֹ בַּיִת (a room designated for the gentile's own use) | 1 | 1 |
| act | kept_full_sabbath | שֶׁשָּׁבַת ("who rested" — kept a full day of rest) | 1 | 1 |
| act | search_by_lamp | בּוֹדְקִין… לְאוֹר הַנֵּר (search by lamplight) | 1 | 1 |
| act | studied_own_seven | בְּשֶׁבַע מִצְוֹת דִּידְהוּ ("in their own seven commandments" — the resolution's carve o… | 1 | 1 |
| act | studied_torah | שֶׁעוֹסֵק בַּתּוֹרָה ("who occupies himself with Torah") | 1 | 1 |
| addition_status | unconsecrated | an addition made without the full constitution — no sanctity conferred | 1 | 1 |
| aimed_at | beast_killed_man | נִתְכַּוֵּן לַהֲרֹג אֶת הַבְּהֵמָה וְהָרַג אֶת הָאָדָם (aimed at the beast, killed the ma… | 1 | 1 |
| amenity | pit | בוֹר (even just a pit, ditch, or cave (R. Yehudah)) | 1 | 0 |
| animal | rooster | תַּרְנְגוֹל (a rooster — the stoned one of Jerusalem) | 1 | 1 |
| animal_class | convert_uncertain | גֵּר סָפֵק (the convert's cow, conversion date uncertain) | 1 | 1 |
| animal_class | sacrificial | מֻקְדָּשִׁין (consecrated animals) | 1 | 1 |
| bearer | common_priest | הֶדְיוֹט (the common priest — serves in four) | 1 | 1 |
| bearer | cow | פָּרָה (a cow — the bearer in the species matching case) | 1 | 1 |
| bearer | high_priest | כֹּהֵן גָּדוֹל (the high priest — serves in eight vessels) | 1 | 1 |
| bench | any_three | כָּל שְׁלשָׁה וּשְׁלשָׁה (every three that stood as a court) | 1 | 1 |
| birth | caesarean_and_next | יוֹצֵא דֹּפֶן וְהַבָּא אַחֲרָיו (the caesarean and the one after it) | 1 | 1 |
| birth | two_males_together | שְׁנֵי זְכָרִים וְיָצְאוּ שְׁנֵי רָאשֵׁיהֶן כְּאֶחָד (two males, heads out together) | 1 | 1 |
| blood_license | lapsed | יֶשׁ לוֹ דָמִים (blood guilt stands) | 1 | 1 |
| blood_source | lifeblood | דָּם שֶׁהַנְּשָׁמָה יוֹצְאָה בוֹ (blood with which the soul departs) | 1 | 1 |
| blood_source | spleen_heart_eggs | דַּם הַטְּחוֹל דַּם הַלֵּב (the blood of spleen, heart, eggs...) | 1 | 1 |
| born | donkey_like | כְּמִין חֲמוֹר (young resembling another species) | 1 | 1 |
| born | horse_like | כְּמִין סוּס (horse like) | 1 | 1 |
| brought | before_shavuot | קֹדֶם לָעֲצֶרֶת (before Shavuot) | 1 | 1 |
| candidate | interest_lender | הַמַּלְוֶה בְרִבִּית (the interest lender) | 1 | 1 |
| case_type | monetary | דִּינֵי מָמוֹנוֹת (monetary cases) | 1 | 1 |
| case_type | tribe_or_high_priest | אֶת הַשֵּׁבֶט… כֹּהֵן גָּדוֹל (a tribe or the high priest — the 71 docket) | 1 | 1 |
| child_state | safek_or_androgynos | סָפֵק וְאַנְדְּרוֹגִינוֹס (a doubtful case or an androgynos) | 1 | 1 |
| child_state | third_day_after_circumcision | בַּיּוֹם הַשְּׁלִישִׁי (on the third day after circumcision) | 1 | 1 |
| contents | hidden_vessels | וְהָיוּ בּוֹ כֵלִים (vessels hidden in the stack) | 1 | 1 |
| counterparty | descendant_of_ishmael_or_esau | אֻמּוֹת הָעוֹלָם (the nations (the row's category for those outside the called line)) | 1 | 1 |
| court_state | member_disqualified | גֵּר מַמְזֵר נָתִין (an unfit member seated) | 1 | 1 |
| court_state | neither_could_alone | זֶה אֵינוֹ יָכוֹל וְזֶה אֵינוֹ יָכוֹל (neither could carry alone) | 1 | 1 |
| court_state | oath_or_tumah_ruling | שְׁמִיעַת קוֹל וּבִטּוּי וְטֻמְאָה (a graded tier ruling) | 1 | 1 |
| court_state | one_dissented | אֶחָד מֵהֶן אָמַר טוֹעִין אַתֶּם (a judge dissented) | 1 | 1 |
| court_state | same_category_doubt | מִין אֶחָד (doubt within one category) | 1 | 1 |
| damage_domain | victims | רְשׁוּת הַנִּזָּק (the victim's domain) | 1 | 1 |
| day | eve_of_sabbath | עֶרֶב שַׁבָּת (the eve of Shabbat — the day capital trials cannot open) | 1 | 1 |
| defect | missing_limb | מְחֻסַּר אֵבֶר (missing a limb) | 1 | 1 |
| depth | less_than_ten | פְּחוּתִין מֵעֲשָׂרָה טְפָחִים (less than ten handbreadths) | 1 | 1 |
| depth | ten_handbreadths | עֲשָׂרָה טְפָחִים (ten handbreadths) | 1 | 1 |
| dimension_asked | meilah_piggul_notar_tamei | מְעִילָה פִּגּוּל נוֹתָר וְטָמֵא (sacrilege, rejection, leftover, impurity liability) | 1 | 1 |
| dimension_asked | species_breadth | בְּהֵמָה חַיָּה וָעוֹף (which species the ban covers) | 1 | 1 |
| eaten | outside_curtains | חוּץ לַקְּלָעִים (eaten outside the curtains — the court hangings as the line) | 1 | 1 |
| eaten | suited_produce | פֵּרוֹת וִירָקוֹת (produce and greens — what suits the tooth) | 1 | 2 |
| eaten | within_curtains | eaten within the boundary the hangings draw | 1 | 1 |
| element | ruler_with_name | הַמּוֹשֵׁל עִם הַשֵּׁם (the ruler with the Name) | 1 | 1 |
| era | patriarchal | בֵּית דִּינוֹ שֶׁל שֵׁם (the era of the court of Shem) | 1 | 1 |
| error_scope | whole_principle | לַעֲקֹר אֶת כָּל הַגּוּף (the court uprooted a whole principle) | 1 | 1 |
| event | firstling_died | פִּדְיוֹן פֶּטֶר חֲמוֹר שֶׁמֵּת (the donkey firstling died before redemption reached the … | 1 | 1 |
| event | one_cup_exited | יָצָא אַחַד מֵהֶן לַחוּץ (one of the two blood cups carried outside) | 1 | 1 |
| event | rockslide_burial | מַפֹּלֶת (a collapse/rockslide ('one upon whom a rockslide fell')) | 1 | 3 |
| exchange | overnight_vacant | the table left bare overnight | 1 | 1 |
| exchange | same_day_gap | אֵלּוּ נוֹטְלִין וְאֵלּוּ מַנִּיחִין (these withdraw and these place later the same day) | 1 | 1 |
| exchange | simultaneous | טִפְחוֹ שֶׁל זֶה כְנֶגֶד טִפְחוֹ שֶׁל זֶה (this one's handbreadth beside that one's — wit… | 1 | 1 |
| fell | ox_with_vessels | שׁוֹר וְכֵלָיו (an ox with its vessels) | 1 | 1 |
| fell | son_or_slave | בֵּן אוֹ בַת עֶבֶד אוֹ אָמָה (a son or daughter, slave or maid) | 1 | 1 |
| food | blood_from_living | דָּם מִן הַחַי (blood from a living animal) | 1 | 1 |
| food | limb_from_living | אֵבֶר מִן הַחַי (a limb from a living animal) | 1 | 1 |
| food | swarming_limb | שְׁרָצִים (swarming creatures (posed against the limb ban)) | 1 | 1 |
| food_state | impure_sacrificial | קֹדֶשׁ טָמֵא (ritually impure sacrificial food) | 1 | 1 |
| food_state | pure_sacrificial | קֹדֶשׁ טָהוֹר (ritually pure sacrificial food) | 1 | 1 |
| food_state | slaughtered_for_unclean | נִזְרַק בְּטֻמְאָה (the Pesach sacrificed in communal impurity) | 1 | 1 |
| forgot | labors | knew the day, forgot the labors | 1 | 1 |
| forgot | none_same_kind | מֵעֵין מְלָאכָה אַחַת (many labors of one kind, nothing forgotten) | 1 | 1 |
| forgot | principle | עִקַּר שַׁבָּת (forgot the very principle of the Sabbath) | 1 | 1 |
| found | alive_mid_clearing | מְצָאוּהוּ חַי (they found him alive) | 1 | 1 |
| found | dead_mid_clearing | וְאִם מֵת (and if dead) | 1 | 1 |
| funds_source | consecrated_property | הַמַּקְדִּישׁ נְכָסָיו (one who consecrates his property) | 1 | 1 |
| grower | sharecropper | הָאֲרִיסִין (the sharecroppers) | 1 | 1 |
| guarded | adequately | וְנָעַל בְּפָנָיו כָּרָאוּי (locked before it adequately) | 1 | 1 |
| held | as_grown | דֶּרֶךְ גְּדִילָתָן (the way they grow — upright as they stood) | 1 | 1 |
| holders | two_partners | שְׁנֵי שֻׁתָּפִין (two partners) | 1 | 1 |
| intent | leave_blood_tomorrow | לְהַנִּיחַ דָּמוֹ לְמָחָר (to leave the blood or fats for the next day) | 1 | 1 |
| intent | out_of_place | חוּץ לִמְקוֹמוֹ (to eat or burn outside the designated area) | 1 | 1 |
| intent | out_of_time | חוּץ לִזְמַנּוֹ (to eat or burn beyond the designated time) | 1 | 2 |
| intent | wrong_manner | שֶׁאֵין דַּרְכּוֹ (to eat the uneatable or burn the unburnable) | 1 | 1 |
| item | disqualified_item | פְּסוּלִין (a disqualified item that had ascended) | 1 | 1 |
| item | hide_bones_gravy | הָעוֹר וְהָרֹטֶב וְהָעֲצָמוֹת (hide, gravy, spices, tendons, bones, horns, hooves) | 1 | 1 |
| item | meat_in_milk | בָשָׂר בְּחָלָב (meat in milk) | 1 | 1 |
| lineage | sons_of_esau | בְּנֵי עֵשָׂו (the sons of Esau) | 1 | 1 |
| lineage | sons_of_ishmael | בְּנֵי יִשְׁמָעֵאל (the sons of Ishmael) | 1 | 1 |
| lineage | sons_of_keturah | בְּנֵי קְטוּרָה (the sons of Keturah) | 1 | 1 |
| load | overload | יָתֵר עַל מַשָּׂאוֹ (more than its load) | 1 | 1 |
| loaf_state | blemish_found | נִמְצֵאת בַּעֲלַת מוּם (the animal found blemished) | 1 | 1 |
| loaf_state | outside_wall | חוּץ לַחוֹמָה (the loaves stood outside the wall at the slaughter) | 1 | 1 |
| loaf_state | pre_crust | עַד שֶׁלֹּא קָרְמוּ (slaughtered before the loaves crusted) | 1 | 1 |
| loaf_state | tereifah_found | נִמְצֵאת טְרֵפָה (the animal found mortally wounded) | 1 | 1 |
| made_for | market_sale | לִמְכֹּר בַּשּׁוּק (made to sell in the market) | 1 | 1 |
| material | folded_unsinged_cloth | פְּתִילַת הַבֶּגֶד שֶׁקִּפְּלָהּ וְלֹא הִבְהֲבָהּ (a cloth wick folded but not singed — t… | 1 | 1 |
| material | tree_product | כָּל הַיּוֹצֵא מִן הָעֵץ (whatever comes from the tree) | 1 | 2 |
| medium | fruit_juice | מֵי פֵרוֹת (fruit juices) | 1 | 1 |
| mixture | imparts_taste | בְּנוֹתֵן טַעַם (the stringent component imparts taste) | 1 | 1 |
| moment | after_midnight | לְאַחַר חֲצוֹת (after midnight) | 1 | 1 |
| moment | after_verdict | מִשֶּׁנִּגְמַר דִּינוֹ (after the verdict) | 1 | 1 |
| moment | before_scopus | לֹא עָבַר (not yet past Scopus) | 1 | 1 |
| moment | hour_of_anger | בִשְׁעַת כַּעֲסוֹ (the hour of his anger) | 1 | 1 |
| moment | night_of_fifteenth | לֵיל חֲמִשָּׁה עָשָׂר (the first night of the Festival) | 1 | 1 |
| moment | night_of_fourteenth | לֵיל אַרְבָּעָה עָשָׂר (the night before the removal day) | 1 | 1 |
| moment | past_scopus | עָבַר צוֹפִים (past Mount Scopus, out of sight of Jerusalem) | 1 | 1 |
| moment | verdict_voided | עַד שֶׁלֹּא נִסְקַל (the process collapsed before stoning) | 1 | 1 |
| month | nisan_in_nisan | נִיסָן בְּנִיסָן (Nisan in Nisan) | 1 | 1 |
| oath_scope | contradicts_known_fact | נִשְׁבַּע לְשַׁנּוֹת אֶת הַיָּדוּעַ (contradicting the known) | 1 | 1 |
| oath_scope | denial_in_court | כָּפְרוּ בְּבֵית דִּין (the denial before the court) | 1 | 1 |
| oath_scope | others_concern_no_harm | דָּבָר שֶׁל אֲחֵרִים (others' matters, his option) | 1 | 1 |
| occasion | second_pesach | פֶּסַח שֵׁנִי (the second Passover) | 1 | 1 |
| occupation | sailors | הַסַּפָּנִים (the sailors) | 1 | 1 |
| offender | sorcerer | הַמְכַשֵּׁף (the sorcerer) | 1 | 1 |
| offense | anointing_with_oil | הַסָּךְ בְּשֶׁמֶן הַמִּשְׁחָה (anointing with the sacred oil) | 1 | 0 |
| offense | compounding_incense | הַמְפַטֵּם אֶת הַקְּטֹרֶת (compounding the incense) | 1 | 1 |
| offense | compounding_oil | הַמְפַטֵּם אֶת הַשֶּׁמֶן (compounding the anointing oil) | 1 | 1 |
| offerer | noahide | בְּנֵי נֹחַ (the sons of Noach (as offerers)) | 1 | 2 |
| offering | bird_chatat | חַטַּאת הָעוֹף (the bird sin offering) | 1 | 1 |
| offering | gentile_offering | קָדְשֵׁי גוֹיִם (offerings consecrated by gentiles) | 1 | 1 |
| offering | inner_chatat | חַטָּאוֹת הַפְּנִימִיּוֹת (the inner burnt sin offerings) | 1 | 1 |
| offering | israelite_minchah | מִנְחַת יִשְׂרָאֵל (an Israelite's meal offering) | 1 | 1 |
| offering | lesser_sanctity | קָדָשִׁים קַלִּים (offerings of lesser sanctity) | 1 | 1 |
| offering | other_sacred | קָדָשִׁים (sacred food other than the Passover) | 1 | 1 |
| offering | priest_minchah | מִנְחַת כֹּהֲנִים (a priest's meal offering) | 1 | 1 |
| offering_state | disqualified_before_sprinkling | לֹא זָכָה הַמִּזְבֵּחַ בִּבְשָׂרָהּ (disqualified before the altar acquired its flesh) | 1 | 1 |
| offering_state | not_for_its_sake | שֶׁלֹּא לִשְׁמָהּ (slaughtered not for its own sake) | 1 | 1 |
| offspring_slaughtered | following_day | הַיּוֹם הוֹלֵךְ אַחַר הַלַּיְלָה (the following daytime ('the day goes after the night')) | 1 | 1 |
| offspring_slaughtered | following_night | הַלַּיְלָה (the following night (a new day begun)) | 1 | 1 |
| order_from | father_contrary | אָמַר לוֹ אָבִיו (his father ordered against the duty) | 1 | 1 |
| pair | designate_vs_redeem | יְעִידָה… פְּדִיָּה (designation vs redemption) | 1 | 1 |
| pair | father_vs_mother | הָאָב קוֹדֵם לָאֵם (father vs mother) | 1 | 1 |
| pair | fowl_in_milk | עוֹף (fowl in milk) | 1 | 1 |
| pair | pure_in_impure | בַּחֲלֵב בְּהֵמָה טְמֵאָה (pure meat in impure milk (and the reverse)) | 1 | 1 |
| pair | pure_in_pure | בְּשַׂר טְהוֹרָה בַּחֲלֵב טְהוֹרָה (pure meat in pure milk) | 1 | 1 |
| pair | redeem_vs_break | redemption vs neck breaking | 1 | 1 |
| pair | redeem_vs_break_neck | פְּדִיָּה… עֲרִיפָה (redemption vs neck breaking) | 1 | 1 |
| pair | yibbum_vs_chalitzah | levirate marriage vs release — the flipped order | 1 | 1 |
| part | innards | בְּנֵי מֵעָיו (its innards) | 1 | 1 |
| part | sinew_fat | וְחֶלְבּוֹ (the sinew's own fat ('and its fat is permitted')) | 1 | 1 |
| partner | fathers_side | אָבִיו ("his father" — the disputed referent (father's sister vs father's wife)) | 1 | 1 |
| partner | maternal_sister | בַּת אֵם (the mother's daughter (maternal sister)) | 1 | 1 |
| partner | neighbors_wife | אֵשֶׁת חֲבֵרוֹ (the neighbor's wife) | 1 | 1 |
| passage | calf_first_account | the first calf account — read and translated | 1 | 1 |
| passage | calf_second_account | Aaron's own account 32:21-24 — read, not translated | 1 | 1 |
| passage | david_amnon | the David and Amnon episodes — neither | 1 | 1 |
| payer | freed_slave | עֲבָדִים מְשֻׁחְרָרִים (a freed slave — pledged) | 1 | 0 |
| payment | joint_two | two paying one coin jointly | 1 | 1 |
| payment | on_behalf_of_exempt | paying for a priest, woman, slave, or minor | 1 | 1 |
| payment | sela_taking_shekel | a sela given, a shekel taken back | 1 | 1 |
| person | priest_daughter | בַּת כֹּהֵן (a priest's daughter) | 1 | 1 |
| petitioner | community_need | מִי שֶׁהַצִּבּוּר צָרִיךְ בּוֹ (one whom the community needs) | 1 | 1 |
| placement | forehead_or_palm | עַל מִצְחוֹ אוֹ עַל פַּס יָדוֹ (on his forehead or his palm) | 1 | 1 |
| proof | self_admission | הוֹדָה מֵעַצְמוֹ (he admitted on his own) | 1 | 1 |
| proof | self_admission_after_oath | הוֹדָה מֵעַצְמוֹ (own admission after the oath) | 1 | 1 |
| proof | witnesses_after_oath | וְהָעֵדִים מְעִידִין (witnesses testify after the oath) | 1 | 1 |
| provoked | by_men | וְלֹא שֶׁיַּגִּיחוּהוּ (not that they make it gore) | 1 | 1 |
| query | abduction_exploitation_edge | נִשְׁתַּמֵּשׁ בּוֹ (the sleeping man and fetus exploitation edge) | 1 | 1 |
| query | abduction_gender_scope | וְגֹנֵב אִישׁ (which abductor abductee combinations are liable) | 1 | 1 |
| query | abduction_of_slave | מִבְּנֵי יִשְׂרָאֵל (abduction of a slave or half slave) | 1 | 1 |
| query | abraham_names_exception | כל שמות האמורים בתורה באברהם קדש חוץ מזה שהוא חול (all the Names said of Abraham in the T… | 1 | 1 |
| query | abram_name_ban | כל הקורא לאברהם אברם עובר בעשה (whoever calls Abraham "Abram" transgresses a positive com… | 1 | 1 |
| query | accepting_as_god | וישתחוו לו ויזבחו לו ויאמרו (they bowed, they sacrificed, they said — chained) | 1 | 1 |
| query | actor_vs_ox | חַיָּב עַל מַעֲשֵׂה שׁוֹרוֹ וּפָטוּר עַל מַעֲשֵׂה עַצְמוֹ (liable for his ox's deed, exem… | 1 | 1 |
| query | added_soul | שָׁבַת וַיִּנָּפַשׁ (the added soul given and taken — the woe cry read) | 1 | 1 |
| query | adding_impurity_practice | לא נמנעו מלשרוף את הבשר (they never refrained from burning the flesh together) | 1 | 1 |
| query | adds_subtracts | כׇּל הַמּוֹסִיף גּוֹרֵעַ (whoever adds subtracts — the letter arithmetic exemplars) | 1 | 1 |
| query | adds_subtracts_rule | כל המוסיף גורע (whoever adds, subtracts) | 1 | 1 |
| query | adjunct_matrix_types | טְעוּנוֹת שֶׁמֶן וּלְבוֹנָה (the oil/frankincense type table) | 1 | 1 |
| query | adult_covenant_challenge | גדול דכתיב ביה ברית (an adult — of whom "covenant" is written) | 1 | 1 |
| query | afternoon_prayer_founder | יצחק תקן תפלת מנחה (Isaac instituted the afternoon prayer) | 1 | 1 |
| query | afternoon_tamid_schedule | תָּמִיד שֶׁל בֵּין הָעַרְבַּיִם (the afternoon daily offering schedule) | 1 | 1 |
| query | agency_source | בּוֹ וּבִשְׁלוּחוֹ (in person or through his agent — the doctrine's source question) | 1 | 1 |
| query | agents_of_mitzvah_sick | שְׁלוּחֵי מִצְוָה וְחוֹלִין (agents of a commandment and the sick — sukkah — round 45, th… | 1 | 1 |
| query | akavya_four_things | שער הפקודה (the returning hair) | 1 | 1 |
| query | alarm_for_evil_beast | וְעַל הַחַיָּה רָעָה (and for the evil beast — the alarm — round 46, the Behar-Bechukotai… | 1 | 1 |
| query | alarm_for_passing_army | וְעַל הַחֶרֶב (and for the sword — the alarm — round 46, the Behar-Bechukotai docket) | 1 | 1 |
| query | all_other_transgressions_route | All other transgressions route — a query row of the the day's atonement docket (round 44;… | 1 | 1 |
| query | all_small_clusters_vineyard | All small clusters vineyard — a query row of the the poor gifts docket (round 44; the Heb… | 1 | 1 |
| query | altar_build_method | מביאין מלבן… ומביא סיד וקוניא וזפת וממחה ושופך (they bring a frame... and he brings lime,… | 1 | 1 |
| query | altar_immersion | מִפְּנֵי שֶׁהֵן כַּקַּרְקַע (because they are like ground) | 1 | 1 |
| query | altar_indispensables | קרן וכבש ויסוד וריבוע מעכבין (corner, ramp, base, and square are indispensable) | 1 | 1 |
| query | altar_material_history | אבנים אבנים אבנים שלש פעמים ("stones," "stones," "stones" — three times) | 1 | 1 |
| query | altar_no_return | אִם עָלוּ יֵרְדוּ (what descends from the altar) | 1 | 1 |
| query | altar_retention_criterion | אִם עָלוּ לֹא יֵרְדוּ (what the altar keeps once it ascended) | 1 | 1 |
| query | altar_stone_fitness | שֶׁהַבַּרְזֶל פּוֹסֵל בִּנְגִיעָה (iron invalidates by touch) | 1 | 1 |
| query | altar_top_slaughter | וזבחת עליו את עולותיך ואת שלמיך ("and you shall sacrifice upon it your burnt offerings an… | 1 | 1 |
| query | altar_touch_scope | כל הנוגע במזבח יקדש (whatever touches the altar becomes holy) | 1 | 1 |
| query | amidah_patriarch_opening | אלהי אברהם אלהי יצחק ואלהי יעקב (God of Abraham, God of Isaac, and God of Jacob) | 1 | 1 |
| query | amram_aunt_scope | ויקח עמרם את יוכבד דודתו (and Amram took Jochebed his aunt) | 1 | 1 |
| query | amulet_conduct_class | Amulet conduct class — a query row of the holy shall you be docket (round 44; the Hebrew … | 1 | 1 |
| query | animal_rest_scope | בְּהֶמְתֶּךָ (which animals rest — the two-Decalogue comparison) | 1 | 1 |
| query | announced_gift | לָדַעַת כִּי אֲנִי ה׳ מְקַדִּשְׁכֶם (the giver must inform — the Shabbat gift announced) | 1 | 1 |
| query | anointed_vs_garments_difference | מְשׁוּחַ בְּשֶׁמֶן הַמִּשְׁחָה (anointed vs many garmented) | 1 | 1 |
| query | anointing_inheritance | כהן גדול בן כהן גדול טעון משיחה (a High Priest son of a High Priest requires anointing) | 1 | 1 |
| query | anokhi_denier | זה המבזה דבור שנאמר לו למשה מסיני (this is one who despises the utterance said to Moses a… | 1 | 1 |
| query | appearance_minimum | הָרְאִיָּה שְׁתֵּי כֶסֶף (the appearance minimum) | 1 | 1 |
| query | appearance_obligated | הַכֹּל חַיָּבִין בָּרְאִיָּה (who must appear) | 1 | 3 |
| query | appearance_requirement | ראיית פנים בעזרה (appearing in the courtyard — or with an offering) | 1 | 1 |
| query | arakhin_assessment_days | שׁוּם הַיְתוֹמִים שְׁלשִׁים יוֹם (the orphans' assessment thirty days — round 47, the top… | 1 | 1 |
| query | arakhin_bid_of_an_issar | הֲרֵי הִיא שֶׁלִּי בְּאִסָּר (it is mine for an issar — round 47, the topic routed docket… | 1 | 1 |
| query | arakhin_bidder_retracts | מְמַשְׁכְּנִין מִנְּכָסָיו עַד עֶשֶׂר (his property seized to ten — round 47, the topic r… | 1 | 1 |
| query | arakhin_consecrated_with_ketubah_creditor | מוֹסִיף עוֹד דִּינָר וּפוֹדֶה (he adds a dinar and redeems — round 47, the topic routed d… | 1 | 1 |
| query | arakhin_craftsman_tools_left | שְׁנֵי כְלֵי אֻמָּנוּת מִכָּל מִין וָמִין (two tools of each kind — round 47, the topic r… | 1 | 1 |
| query | arakhin_devoting_all_property | וְאִם הֶחֱרִים אֶת כֻּלָּן (and if he devoted all of them — round 47, the topic routed do… | 1 | 1 |
| query | arakhin_dying_and_condemned | הַגּוֹסֵס וְהַיּוֹצֵא לֵהָרֵג (the dying and the one going out to be executed — round 47,… | 1 | 1 |
| query | arakhin_field_redeemed_by_priest | יוֹצְאָה לְכָל אֶחָיו הַכֹּהֲנִים (it leaves to all his brother priests — round 47, the t… | 1 | 1 |
| query | arakhin_field_redeemed_by_son | גְּאָלָהּ בְּנוֹ יוֹצְאָה לְאָבִיו בַּיּוֹבֵל (his son redeemed it — it leaves to the fat… | 1 | 1 |
| query | arakhin_fifth_arithmetic_twenty_five | בַּחֲמִשָּׁה וְעֶשְׂרִים הַבְּעָלִים נוֹתְנִים שְׁלשִׁים (at twenty five the owners give … | 1 | 1 |
| query | arakhin_fifth_arithmetic_twenty_six | שְׁלשִׁים וְאַחַת וְדִינָר (thirty one and a dinar — round 47, the topic routed docket su… | 1 | 1 |
| query | arakhin_fifth_owner_only | הַבְּעָלִים נוֹתְנִים חֹמֶשׁ (the owner gives a fifth — round 47, the topic routed docket… | 1 | 1 |
| query | arakhin_five_selas_in_hand | הָיָה בְיָדָיו חָמֵשׁ סְלָעִים (he had five selas in hand — round 47, the topic routed do… | 1 | 1 |
| query | arakhin_floor_ceiling | אֵין בָּעֲרָכִין פָּחוֹת מִסֶּלַע (no valuation under a sela — round 47, the topic routed… | 1 | 1 |
| query | arakhin_gentile_valuer_valued | הַנָּכְרִי (the gentile — round 47, the topic routed docket supplement) | 1 | 1 |
| query | arakhin_half_valuation_vs_valuation_of_half | חֲצִי עֶרְכִּי עָלַי (half my valuation upon me — round 47, the topic routed docket suppl… | 1 | 1 |
| query | arakhin_hand_weight | מִשְׁקַל יָדִי עָלַי (my hand's weight upon me — round 47, the topic routed docket supple… | 1 | 1 |
| query | arakhin_house_built_in_wall | בַּיִת הַבָּנוּי בַּחוֹמָה (a house built in the wall — round 47, the topic routed docket… | 1 | 1 |
| query | arakhin_jubilee_unredeemed_field | נִקְרֵאת שְׂדֵה רְטוּשִׁים (it is called the abandoned field — round 47, the topic routed… | 1 | 1 |
| query | arakhin_limb_soul_depends | דָּבָר שֶׁהַנְּשָׁמָה תְלוּיָה בוֹ (a thing the soul depends on — round 47, the topic rou… | 1 | 1 |
| query | arakhin_many_of_one_kind_few_of_another | נוֹתְנִין לוֹ שְׁנֵי מִינִין מִן הַמְרֻבֶּה (they give him two of the many kind — round 4… | 1 | 1 |
| query | arakhin_my_weight_upon_me | מִשְׁקָלִי עָלַי (my weight upon me — round 47, the topic routed docket supplement) | 1 | 1 |
| query | arakhin_object_vow_vs_sum_vow | שׁוֹר זֶה עוֹלָה (this ox is an olah — round 47, the topic routed docket supplement) | 1 | 1 |
| query | arakhin_offering_means_windfall | אֵין לַהֶקְדֵּשׁ בָּהֶן כְּלוּם (the sanctuary has nothing of them — round 47, the topic … | 1 | 1 |
| query | arakhin_owner_and_all_at_twenty | הַבְּעָלִים קוֹדְמִים (the owners come first — round 47, the topic routed docket suppleme… | 1 | 1 |
| query | arakhin_owner_opens_first | פְּתַח אַתָּה רִאשׁוֹן (you open first — round 47, the topic routed docket supplement) | 1 | 1 |
| query | arakhin_sanctuary_place_and_hour | אֵין לַהֶקְדֵּשׁ אֶלָּא מְקוֹמוֹ וְשַׁעְתּוֹ (the sanctuary has only its place and its ho… | 1 | 1 |
| query | arakhin_seizure_leaves | נוֹתְנִין לוֹ מְזוֹן שְׁלשִׁים יוֹם (they leave him thirty days' food — round 47, the top… | 1 | 1 |
| query | arakhin_vower_or_valued_died | מֵת הַנּוֹדֵר וְהַנִּדָּר יִתְּנוּ הַיּוֹרְשִׁין (the vower and the valued died — the hei… | 1 | 1 |
| query | arakhin_walled_city_roster | מֻקָּפוֹת חוֹמָה מִימוֹת יְהוֹשֻׁעַ בִּן נוּן (walled since the days of Joshua son of Nun… | 1 | 1 |
| query | arakhin_within_wall_fields | חוּץ מִן הַשָּׂדוֹת (except the fields — round 47, the topic routed docket supplement) | 1 | 1 |
| query | arakhin_worth_of_dead | שֶׁאֵין דָּמִים לַמֵּתִים (for the dead have no worth — round 47, the topic routed docket… | 1 | 1 |
| query | ark_verbs_harmonized | ועשית לך ארון עץ / ועשו ארון עצי שטים (you shall make against they shall make — the ark's… | 1 | 1 |
| query | ash_removal_gate | קִדּוּשׁ יָדַיִם וְרַגְלַיִם (the gate before the ash removal) | 1 | 1 |
| query | asham_metzora_regime | אשם מצורע שחיטתן בצפון (the leper's asham in the north) | 1 | 1 |
| query | asham_metzora_waving_grid | טעון סמיכה ותנופה חי (laying and live waving) | 1 | 1 |
| query | ason_analogy | נאמר אסון בידי אדם ונאמר אסון בידי שמים (calamity is said by the hand of man, and calamit… | 1 | 1 |
| query | assessment_land | מֵיטַב (from which land damages are assessed) | 1 | 1 |
| query | attention_afortiori | שלא יסיח דעתו ממנו (that he not divert his attention from it) | 1 | 1 |
| query | attributes_covenant | הִנֵּה אָנֹכִי כֹּרֵת בְּרִית (the thirteen attributes' covenant — never returning empty) | 1 | 1 |
| query | atzeret_on_friday_slaughter_day | עֲצֶרֶת שֶׁחָל לִהְיוֹת בְּעֶרֶב שַׁבָּת (Atzeret falling on Friday — the slaughter day —… | 1 | 1 |
| query | atzeret_on_sabbath | עֲצֶרֶת שֶׁחָל לִהְיוֹת בְּשַׁבָּת (Atzeret falling on the Sabbath — round 45, the Emor d… | 1 | 1 |
| query | bad_intent_effect | מַחֲשָׁבָה (the effect of a disqualifying thought at a service) | 1 | 5 |
| query | baldness_on_head_liable | קָרְחָה בְרֹאשׁוֹ (baldness on his head — the whole head — round 45, the Emor docket) | 1 | 1 |
| query | bamah_offering_scope | בָּמָה (what may be offered on a private altar) | 1 | 2 |
| query | ban_window_census | שְׁלֹשָׁה קְרָאֵי (how many eating ban windows the three verses carry) | 1 | 1 |
| query | beam_taper | מלמעלן כלין והולכין עד כאצבע (tapering above to a fingerbreadth) | 1 | 1 |
| query | beard_recognition | ויכר יוסף את אחיו והם לא הכרהו ("and Joseph recognized his brothers, and they did not rec… | 1 | 1 |
| query | beast_partner_court_size | Beast partner court size — a query row of the the court's death penalties docket (round 4… | 1 | 1 |
| query | beast_that_killed | זְאֵב וַאֲרִי (the bench for a dangerous beast that killed) | 1 | 1 |
| query | beaten_oil_for_menachot | זָךְ כָּתִית לַמָּאוֹר וְלֹא לַמְּנָחוֹת (pure beaten for the light and not for the grain… | 1 | 1 |
| query | ben_dortai_reading | צֹאן וּבָקָר (the rejected flock and herd reading recorded) | 1 | 1 |
| query | benefactor_brings_kinim | קיני יולדות (the birthing mothers' bird pairs) | 1 | 1 |
| query | benefit_ban_start | אֵינוֹ מֻקְדָּשׁ (not consecrated — when does the ban start) | 1 | 2 |
| query | benefit_derivation_route | לֹא יֵאָכֵל (which recorded route grounds the benefit ban) | 1 | 1 |
| query | bestiality_passive | אם אינו ענין לשוכב תניהו ענין לנשכב (if not needed for the lier, apply it to the lain wit… | 1 | 1 |
| query | betrothal_amount_floor | בית הלל אומרים בפרוטה ובשוה פרוטה (Beit Hillel say — with a peruta or a peruta's worth) | 1 | 1 |
| query | betrothal_by_banned_fruit | Betrothal by banned fruit — a query row of the outside slaughter docket (round 44; the He… | 1 | 1 |
| query | betrothal_with_banned | הַמְקַדֵּשׁ בְּשׁוֹר הַנִּסְקָל (one who betroths with the stoned ox) | 1 | 1 |
| query | betrothed_eats_terumah_when | עַד שֶׁתִּכָּנֵס לַחֻפָּה (until she enters the canopy — when the betrothed eats — round … | 1 | 1 |
| query | betrothed_time_arrived_unmarried | הִגִּיעַ זְמָן וְלֹא נִשָּׂאוּ (the time arrived and they did not marry — round 45, the E… | 1 | 1 |
| query | betrothed_widow_then_appointed | אֵרֵס אֶת הָאַלְמָנָה וְנִתְמַנָּה (betrothed the widow and was appointed high priest — r… | 1 | 1 |
| query | betrothing_woman_and_daughter_as_one | Betrothing woman and daughter as one — a query row of the the levirate docket (round 44; … | 1 | 1 |
| query | bikkurim_brings | מֵאֵיזֶה טַעַם אֵינוֹ מֵבִיא (who brings firstfruits) | 1 | 1 |
| query | bikkurim_era | בִּפְנֵי הַבַּיִת (firstfruits with or without the Temple) | 1 | 1 |
| query | bikkurim_liability | חַיָּב בְּאַחֲרָיוּתָן (responsibility for the firstfruits) | 1 | 1 |
| query | bikkurim_timing | קֹדֶם לָעֲצֶרֶת (firstfruits before Shavuot) | 1 | 1 |
| query | bird_age_validity | כָּשֵׁר בַּתּוֹרִים פָּסוּל בִּבְנֵי יוֹנָה (the bird age windows) | 1 | 1 |
| query | bird_release_geography | אל מחוץ לעיר אל פני השדה (outside the city, over the field) | 1 | 1 |
| query | bird_rite_corner | קֶרֶן (the corner of a bird offering's rite) | 1 | 2 |
| query | bird_wing_tokens | כל צפור כל כנף ("every bird, every wing") | 1 | 1 |
| query | birds_then_remarked | הביא צפריו ונתנגע (brought his birds and was marked) | 1 | 1 |
| query | blasphemer_liability_condition | הַמְגַדֵּף אֵינוֹ חַיָּב עַד שֶׁיְּפָרֵשׁ הַשֵּׁם (the blasphemer not liable until he pro… | 1 | 1 |
| query | blasphemy_elohim_referent | אלהים חול או קודש (elohim — profane or sacred) | 1 | 1 |
| query | blasphemy_verb | מה אקב לא קבה אל (how shall I curse whom God has not cursed) | 1 | 1 |
| query | blasphemy_witness_procedure | יַכֶּה יוֹסֵי אֶת יוֹסֵי ("let Yosi strike Yosi" — the witness procedure — round 45, the … | 1 | 1 |
| query | blemished_idol_offering | לא אסרה תורה אלא כעין פנים (the Torah forbade only inside style) | 1 | 1 |
| query | blemished_offered_outside | בַּעֲלֵי מוּמִין שֶׁהִקְרִיבָן בַּחוּץ (blemished animals offered outside — round 45, the… | 1 | 1 |
| query | blessed_name_silent | התקינו שיהו אומרים אותו בחשאי (they instituted saying it silently) | 1 | 1 |
| query | blessing_before_food | וּבֵרַךְ אֶת לַחְמְךָ (the blessing before eating — the three recorded routes) | 1 | 1 |
| query | blessing_regime_table | במקדש ברכה אחת (in the Temple one blessing) | 1 | 1 |
| query | blind_one_eye_appearance | הסומא באחת מעיניו (the blind in one of his eyes, at the appearing) | 1 | 1 |
| query | blood_collection | בכהן כשר ובכלי שרת (by a fit priest and in a service vessel) | 1 | 1 |
| query | blood_karet | דָּם (karet liability for blood by its source) | 1 | 2 |
| query | blood_spilled_goat_link | Blood spilled goat link — a query row of the the Day of Atonement service docket (round 4… | 1 | 1 |
| query | blood_two_cups | Blood two cups — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-0… | 1 | 1 |
| query | bnei_canon | ובני דן חשים ("and the sons of Dan — Chushim") | 1 | 1 |
| query | bone_marrow_scope | עֶצֶם (the bone ban with or without marrow) | 1 | 1 |
| query | bone_or_leftover | הַשּׁוֹבֵר / הַמּוֹתִיר (the bone breaker / the leaver over) | 1 | 2 |
| query | bone_valid_scope | בּוֹ (which lamb keeps the bone ban) | 1 | 1 |
| query | bonfire_measure | כְּדֵי שֶׁתֶּאֱחֹז הָאוּר (how much of the bonfire must catch before dark) | 1 | 1 |
| query | bound_release_rule | בִּמְשֹׁךְ הַיֹּבֵל (a counted matter needs a counted release — the horn and the tents) | 1 | 1 |
| query | boundary_allowance | יֵשׁ לוֹ אַלְפַּיִם אַמָּה (he has two thousand cubits — the allowance question) | 1 | 1 |
| query | boundary_verb_parse | אַל־יֵצֵא (go out is written, not carry out — the ink parse) | 1 | 1 |
| query | bowing_taxonomy | השתחואה זו פשוט ידים ורגלים (prostration — that is the spreading of hands and feet) | 1 | 1 |
| query | bowing_verse_census | שלש השתחואות בעבודת כוכבים למה (three bowings in the idolatry file — why) | 1 | 1 |
| query | bread_dimensions | Bread dimensions — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-… | 1 | 2 |
| query | bread_form | Bread form — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) | 1 | 1 |
| query | bribe_taker_fate | עֵינָיו כֵּהוֹת (the bribe taker's recorded fate) | 1 | 1 |
| query | bridal_chair_midras | כסא של כלה (the bridal chair) | 1 | 1 |
| query | bride_preparation_days | תשב הנערה אתנו ימים או עשור… מאי ימים שנה ("let the maiden remain with us days or ten"...… | 1 | 1 |
| query | bull_blood_holding | Bull blood holding — a query row of the the Day of Atonement service docket (round 44; th… | 1 | 1 |
| query | burglar_hostility | זָרְחָה הַשֶּׁמֶשׁ (when the burglar may be killed on doubt) | 1 | 1 |
| query | burglar_killer_scope | וְהֻכָּה (who may strike the burglar and by what death) | 1 | 1 |
| query | burglar_location_scope | בַּמַּחְתֶּרֶת (whether the license runs beyond the breach) | 1 | 1 |
| query | burglar_shabbat | בֵּין בְּחֹל בֵּין בְּשַׁבָּת (the burglar clauses on the Sabbath) | 1 | 1 |
| query | burn_consecrated_on_festival | אין שורפין קדשים ביום טוב (consecrated things are not burned on the festival) | 1 | 1 |
| query | burn_day_routes | בֹּקֶר שֵׁנִי (the three recorded routes past the Festival burn) | 1 | 1 |
| query | burned_bulls_site | פָּרִים הַנִּשְׂרָפִים (the burned bulls' site) | 1 | 1 |
| query | burner_clothes_window | Burner clothes window — a query row of the the Day of Atonement service docket (round 44;… | 1 | 1 |
| query | burning_benefit | בִּשְׁעַת בִּעוּרוֹ (benefit taken from leaven while burning it) | 1 | 1 |
| query | burning_execution_mode | ומדליק את הפתילה וזורקה לתוך פיו (he lights the wick and throws it into his mouth) | 1 | 1 |
| query | burning_procedure | Burning procedure — a query row of the the court's death penalties docket (round 44; the … | 1 | 1 |
| query | bystander_may_kill | הַצֵּל דָּמוֹ שֶׁל זֶה בְּדָמוֹ שֶׁל זֶה ("save the blood of this one by the blood of tha… | 1 | 1 |
| query | caesarean_consecration | גמר לידה לידה מבכור (birth birth derived from the firstborn) | 1 | 1 |
| query | caesarean_status | יוצא דופן (the wall emerged) | 1 | 1 |
| query | calendar_authority | וְשִׁבְעִים מִזִּקְנֵי יִשְׂרָאֵל (every court stands as Moses' court — the unnamed seven… | 1 | 1 |
| query | calf_noahide_source | סרו מהר מן הדרך אשר צויתים (they turned quickly from the way I commanded them) | 1 | 1 |
| query | call_before_speech | וַיִּקְרָא אֶל מֹשֶׁה וַיְדַבֵּר (call before speech — the manners and confidentiality ru… | 1 | 1 |
| query | canaanite_slave_acquisition | עֶבֶד כְּנַעֲנִי נִקְנֶה (a Canaanite slave is acquired — round 46, the Behar-Bechukotai … | 1 | 1 |
| query | canaanite_slave_find | מְצִיאַת עַבְדּוֹ וְשִׁפְחָתוֹ הַכְּנַעֲנִים (the find of his Canaanite slave or maidserv… | 1 | 1 |
| query | canaanite_slave_shame | אֵין לָעֲבָדִים בֹּשֶׁת (slaves have no shame payment — round 45, the Emor docket) | 1 | 1 |
| query | candelabrum_lamp_count | של חמשה ושל ששה ושל שמונה (of five, of six, or of eight lamps) | 1 | 1 |
| query | candelabrum_method_fork | בכללי ופרטי או ברבויי ומיעוטי (by general and detail or by amplify and limit) | 1 | 1 |
| query | capital_trial_eve | capital trial eve — the row’s question | 1 | 1 |
| query | carcass_eater_lashes | Carcass eater lashes — a query row of the holy shall you be docket (round 44; the Hebrew … | 1 | 1 |
| query | carry_above_ten | לְמַעְלָה מֵעֲשָׂרָה (carrying out above ten handbreadths) | 1 | 1 |
| query | carry_between_groups | אֶל־מִחוּץ (carrying the meat from group to group) | 1 | 1 |
| query | carry_manner | כִּלְאַחַר יָד (the manner of carrying — typical or backhanded) | 1 | 1 |
| query | carrying_liability | יְצִיאוֹת הַשַּׁבָּת (the Sabbath carryings out) | 1 | 1 |
| query | carrying_out_count | carrying out count — the row’s question | 1 | 1 |
| query | carrying_out_source | הוֹצָאָה גּוּפָהּ הֵיכָא כְּתִיבָא (where carrying out itself is written) | 1 | 1 |
| query | cauldron_rim_testimony | מוסף היורה של שולקי זיתים (the rim addition of the olive cookers'' cauldron) | 1 | 1 |
| query | cause_not_do | עֲשִׂיָּה הוּא דְּאָסוּר (doing barred, causing permitted) | 1 | 1 |
| query | celestial_making | כגון חמה ולבנה כוכבים ומזלות (such as the sun, the moon, stars and constellations) | 1 | 1 |
| query | chag_meaning | ולא ילין חלב חגי (the fat of My feast shall not remain overnight) | 1 | 1 |
| query | chagigah_comparison_reach | הִקִּישׁ (how far ben Teima's comparison runs) | 1 | 1 |
| query | chain_exodus_rungs | הוּקַם הַמִּשְׁכָּן (the two Exodus rungs of the chronology chain) | 1 | 1 |
| query | chalev_exemplar | בַּחֲלֵב אִמּוֹ (the milk/fat vowel pair and its way of cooking resolution) | 1 | 1 |
| query | challah_threshold | מִקַּב לְחַלָּה (from a kav for challah — the threshold question) | 1 | 1 |
| query | chargol_egg_cure | יוצאין בביצת החרגול (one may go out with the chargol locust''s egg) | 1 | 1 |
| query | charity_cap | המבזבז אל יבזבז יותר מחומש (the spender may not spend more than a fifth) | 1 | 1 |
| query | charred_before_time | חֲרָכוֹ (leaven charred before the ban's hour) | 1 | 1 |
| query | chavitin_halves_from_house | חֲצָאִים (may the high priest bring half tenths from home) | 1 | 1 |
| query | chavitin_loaf_count | שְׁתֵּים עֶשְׂרֵה (the griddle cake offering loaf count) | 1 | 1 |
| query | chavitin_no_successor | לֹא מִנּוּ כֹּהֵן אַחֵר (no successor appointed — whose property funds it) | 1 | 1 |
| query | chavitin_successor | כֹּהֵן אַחֵר (the replacement priest mid day) | 1 | 1 |
| query | cherub_faces | ומצודדים פניהם כתלמיד הנפטר מרבו (their faces angled, like a student taking leave of his … | 1 | 1 |
| query | child_status | הַוָּלָד כְּמוֹתָהּ (the child follows her) | 1 | 1 |
| query | children_for_fathers | פֹּקֵד עֲוֺן אָבֹת (the fathers iniquity verse against each dies for his own sin) | 1 | 1 |
| query | childs_wagon_midras | עגלה של קטן (the child's wagon) | 1 | 1 |
| query | circumciser_fitness | המול לכם כל זכר ("every MALE among you shall be circumcised") | 1 | 1 |
| query | circumcision_cascade | מיד ולדורות (immediately and for the generations) | 1 | 1 |
| query | circumcision_delay | לֹא נִתְלָה לוֹ מְלֹא שָׁעָה (not suspended even a full hour) | 1 | 1 |
| query | circumcision_override_route | אוֹת-בְּרִית (why circumcision overrides Shabbat and phylacteries do not) | 1 | 1 |
| query | circumcision_site | נאמר כאן ערלתו ונאמר להלן ערלתו ("his foreskin" is stated here and "its foreskin" is stat… | 1 | 1 |
| query | circumcision_valid | מִילָה בְּעוֹבֵד כּוֹכָבִים (circumcision performed by a gentile — valid?) | 1 | 1 |
| query | clean_language_canon | עקם הכתוב שמנה אותיות (the verse bent eight letters) | 1 | 1 |
| query | cleave_word_inheritance | ידבקו תרוייהו ידבקו כתיב בהו ("they shall cleave" — in both of them "they shall cleave" i… | 1 | 1 |
| query | cloud_entry_contradiction | וַיָּבֹא מֹשֶׁה בְּתוֹךְ הֶעָנָן (could not enter against came into — the two resolutions) | 1 | 1 |
| query | cloud_purpose | וַיְכַסֵּהוּ הֶעָנָן (the covering's three recorded purposes) | 1 | 1 |
| query | coal_pan_today_vs_daily | Coal pan today vs daily — a query row of the the Day of Atonement service docket (round 4… | 1 | 1 |
| query | communal_impurity | הַפֶּסַח שֶׁבָּא בְטֻמְאָה (the Passover that comes in impurity) | 1 | 1 |
| query | communal_semichah_exception | סְמִיכָה בְּקָרְבְּנוֹת צִבּוּר (communal hand laying exceptions) | 1 | 1 |
| query | composite_liability | חֲבִיצָה וְתַנּוּר (liabilities in one crafted artifact — the census) | 1 | 1 |
| query | condemned_pregnant_delay | יוֹשֶׁבֶת עַל הַמַּשְׁבֵּר (whether execution waits for the birth) | 1 | 1 |
| query | conditional_ban_release | נידוי על תנאי צריך הפרה (a ban on condition requires release) | 1 | 1 |
| query | confession_classes | Confession classes — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-0… | 1 | 1 |
| query | confession_opener | אָנָּא (the confession opens with please — from Horeb) | 1 | 1 |
| query | consecrated_property_altar_fit_items | דְּבָרִים רְאוּיִין עַל גַּבֵּי הַמִּזְבֵּחַ (things fit for the altar among consecrated … | 1 | 1 |
| query | consolation_formula | המחזיקים בבריתו של אברהם אבינו (who hold the covenant of Abraham our father) | 1 | 1 |
| query | consumed_robbery | קשה גזל הנאכל (consumed robbery is hard) | 1 | 1 |
| query | continuous_validity | תִּהְיֶה (through which rites the lamb must stand unblemished) | 1 | 1 |
| query | contradicted_capital_witnesses | עדים שהוכחשו בנפש לוקין (witnesses contradicted in a capital case are flogged) | 1 | 1 |
| query | conversion_immersion | וְקִדַּשְׁתָּם הַיּוֹם וּמָחָר וְכִבְּסוּ שִׂמְלֹתָם (conversion's immersion from Sinai's… | 1 | 1 |
| query | convert_pesach_eve | Convert pesach eve — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-… | 1 | 1 |
| query | convict_margin | הַטָּיָתְךָ לְרָעָה (the majority needed to convict against the one to acquit) | 1 | 1 |
| query | corner_bloods | מזה בפני עצמו ומזה בפני עצמו (from this by itself and from this by itself) | 1 | 1 |
| query | court_authority | כְּבֵית דִּינוֹ שֶׁל משֶׁה (the bench's standing authority) | 1 | 1 |
| query | court_authority_like_moses | כְּבֵית דִּינוֹ שֶׁל משֶׁה (as the court of Moses — every court's authority — round 45, t… | 1 | 1 |
| query | court_collection | חַיָּבֵי חַטָּאוֹת אֵין מְמַשְׁכְּנִין (repossession and the compelled offering) | 1 | 1 |
| query | court_composition | מַתְחִילִין מִן הַצָּד (they begin from the side — the composition question) | 1 | 1 |
| query | court_erred_festival_binding | אֵין לִי מוֹעֲדוֹת אֶלָּא אֵלּוּ ("I have no festivals but these" — the court's error bin… | 1 | 1 |
| query | court_error_liability | Court error liability — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 202… | 1 | 2 |
| query | court_liability | הוֹרָאַת בֵּית דִּין (the court's erroneous ruling liability) | 1 | 4 |
| query | court_partial_uprooting | לבטל מקצת ולקים מקצת (to void a part and keep a part) | 1 | 1 |
| query | court_posture | וַיֵּשֶׁב מֹשֶׁה וַיַּעֲמֹד הָעָם (who stands and who sits in the courtroom) | 1 | 1 |
| query | court_says_sanctified | רֹאשׁ בֵּית דִּין אוֹמֵר מְקֻדָּשׁ (the head of the court says "sanctified" — round 45, t… | 1 | 1 |
| query | covenant_land_exclusion | לאפוקי קיני קניזי וקדמוני (to exclude the Kenite, the Kenizzite, and the Kadmonite) | 1 | 1 |
| query | covenants_over_circumcision | שְׁלֹשׁ עֶשְׂרֵה בְרִיתוֹת (thirteen covenants (cut over circumcision) — R. Yishmael's co… | 1 | 1 |
| query | covering_blood_on_festival | Covering blood on festival — a query row of the outside slaughter docket (round 44; the H… | 1 | 1 |
| query | covet_folk_scope | לא תחמוד לאינשי בלא דמי משמע להו ("you shall not covet" — to people it means taking witho… | 1 | 1 |
| query | cow_granddaughter_then_daughter | שְׁחָטָהּ וְאֶת בַּת בִּתָּהּ (slaughtered her and her granddaughter, then her daughter —… | 1 | 1 |
| query | cow_then_two_calves | שָׁחַט פָּרָה וְאַחַר כָּךְ שְׁנֵי בָנֶיהָ (slaughtered the cow and then her two calves —… | 1 | 1 |
| query | craft_words | מעשה רקם ומעשה חשב (embroiderer's work and designer's work) | 1 | 1 |
| query | curser_vs_striker_after_death | Curser vs striker after death — a query row of the the court's death penalties docket (ro… | 1 | 1 |
| query | cursing_with_substitute_names | הַמְקַלֵּל בְּכֻלָּן (one who curses with all the substitutes — round 45, the Emor docket) | 1 | 1 |
| query | curtain_openings | Curtain openings — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-… | 1 | 1 |
| query | cut_wart_in_temple_sabbath | חוֹתְכִין יַבֶּלֶת בַּמִּקְדָּשׁ (cutting a wart in the Temple on the Sabbath — round 45,… | 1 | 1 |
| query | daily_lamb_carriers | בְּתִשְׁעָה כֹהֲנִים (the daily lamb's carriers) | 1 | 1 |
| query | daily_lambs_equality | שיהיו שניהן שוין (that the two of them be equal) | 1 | 1 |
| query | damage_category_census | אֲבוֹת נְזִיקִין (the fathers of damage — the census question) | 1 | 1 |
| query | damage_liability | חָב הַמַּזִּיק (the damager's liability) | 1 | 2 |
| query | damaged_altar_offerings | מזבח שנפגם כל הקדשים שנשחטו שם פסולין (an altar that was damaged — all offerings slaughte… | 1 | 1 |
| query | date_vs_egg_volume | כּוֹתֶבֶת (the large date's volume against the egg's) | 1 | 1 |
| query | daughter_sale_power | כִי־יִמְכֹּר אִישׁ (who may sell a daughter as a maidservant) | 1 | 1 |
| query | day_atones_fellow_sins | Day atones fellow sins — a query row of the the day's atonement docket (round 44; the Heb… | 1 | 1 |
| query | day_old_ram | ואילי צאנך לא אכלתי ("and the rams of your flock I have not eaten") | 1 | 1 |
| query | day_old_son_terumah | תִּינוֹק בֶּן יוֹם אֶחָד (a day old boy — feeds and disqualifies — round 45, the Emor doc… | 1 | 1 |
| query | day_or_two_holder | יוֹם אוֹ יוֹמַיִם (which master holds the day or two exemption) | 1 | 1 |
| query | day_watcher_immersion_hour | שומרת יום כנגד יום לא תטבל (the day watcher shall not immerse) | 1 | 1 |
| query | dead_parent_curse | וּמְקַלֵּל אָבִיו (cursing the father after his death) | 1 | 1 |
| query | decalogue_liturgy | קָרְאוּ עֲשֶׂרֶת הַדְּבָרִים (they read the ten utterances) | 1 | 1 |
| query | decalogue_theft_object | לֹא תִגְנֹב (what the Decalogue's theft ban steals) | 1 | 1 |
| query | deed_boundary_source | ויקם שדה עפרון אשר במכפלה ("and the field of Ephron which was in Machpelah arose") | 1 | 1 |
| query | defiling_all_day_unwarned | מִטַּמֵּא לְמֵתִים כָּל הַיּוֹם (defiling for the dead all day, unwarned — round 45, the … | 1 | 1 |
| query | defiling_all_day_warned_each | אַל תִּטַּמֵּא אַל תִּטַּמֵּא ("do not defile, do not defile" — warned each time — round … | 1 | 1 |
| query | deliberate_as_error_census | Deliberate as error census — a query row of the holy shall you be docket (round 44; the H… | 1 | 1 |
| query | deliberation_start | מַתְחִילִין מִן הַצָּד (where deliberation begins) | 1 | 1 |
| query | deposit_duty | הִפְקִידוֹ (duty over a gentile's leaven in a Jew's domain) | 1 | 2 |
| query | deposit_oath_scope | שְׁבוּעַת הַפִּקָּדוֹן (the deposit oath's persons) | 1 | 1 |
| query | deposit_plea | הֵיכָן פִּקְדוֹנִי (the deposit pleadings) | 1 | 2 |
| query | desert_lost_count | הַמְהַלֵּךְ בַּמִּדְבָּר (lost track of the day in the desert — the protocol) | 1 | 1 |
| query | desert_partial_count | יוֹדֵעַ מִקְצָת הַיּוֹם (recalls the count of days since departure) | 1 | 1 |
| query | designation_consent | יְעָדָהּ (whether designation needs the maidservant's consent) | 1 | 1 |
| query | designation_minor_son | לִבְנוֹ (whether the master designates for a minor son) | 1 | 1 |
| query | detached_blade | ויקח את המאכלת לשחט ("and he took the knife to slay") | 1 | 1 |
| query | dietary_lash_layer | והאוכל נבלות וטרפות שקצים ורמשים (and the eater of carcasses, terefot, detestables and sw… | 1 | 1 |
| query | dim_priest_dark_house | כהן הסומא באחת מעיניו (the priest blind in one eye) | 1 | 1 |
| query | discharge_capacity | אֵין מוֹצִיאִין אֶת הָרַבִּים (cannot discharge the many) | 1 | 1 |
| query | dislodged_limb | פָּקְעוּ מֵעַל הַמִּזְבֵּחַ (limbs dislodged from the altar fire) | 1 | 3 |
| query | dispatched_goat_benefit | Dispatched goat benefit — a query row of the outside slaughter docket (round 44; the Hebr… | 1 | 1 |
| query | dispatched_goat_offered_outside | Dispatched goat offered outside — a query row of the outside slaughter docket (round 44; … | 1 | 1 |
| query | dispatcher_clothes_window | Dispatcher clothes window — a query row of the the Day of Atonement service docket (round… | 1 | 1 |
| query | disposal_sanctity | כשם שניסוכו בקדושה כך שריפתו בקדושה (as its pouring in sanctity, so its burning in sancti… | 1 | 1 |
| query | divination_paradigm | כל נחש שאינו כאליעזר עבד אברהם (any divination that is not like that of Eliezer, Abraham'… | 1 | 1 |
| query | division_source | חִילּוּק מְלָאכוֹת (where the division of labors is written) | 1 | 1 |
| query | divorcee_and_chalutzah_lashes | גְּרוּשָׁה וַחֲלוּצָה (a divorcee who is also a released widow — the lashes count — round… | 1 | 1 |
| query | document_form | שֶׁאַתֶּם כּוֹתְבִין אֶת הַמּוֹשֵׁל עִם הַשֵּׁם (that you write the ruler with the Name) | 1 | 1 |
| query | dominion_meaning | וּרְדוּ ("and have dominion" — eating or labor?) | 1 | 1 |
| query | donkey_redemption_material | אלא בשה (only with a seh — the lamb's own parameters) | 1 | 1 |
| query | double_payment_scope | עַל־כָּל־דְּבַר־פֶּשַׁע (what property the double payment covers) | 1 | 1 |
| query | double_sexed_male_duties | Double sexed male duties — a query row of the the levirate docket (round 44; the Hebrew o… | 1 | 1 |
| query | doubled_condition_form | אם תיטיב… ואם לא תיטיב ("if you do well... and if you do not do well") | 1 | 1 |
| query | doubt_specificity | סְפֵק יְדִיעָה (the doubt's category specificity) | 1 | 1 |
| query | doubtful_androgynous_shabbat | ספק ואנדרוגינוס (the doubtful and the androgynous) | 1 | 1 |
| query | doubtful_mark_nazirite | תגלחת הנגע דוחה (the mark's shave overrides) | 1 | 1 |
| query | dove_or_turtledove_rank | ובן יונה או תר (a young pigeon or a turtledove) | 1 | 1 |
| query | drawn_foreskin | המול ימול אפילו מאה פעמים… את בריתי הפר לרבות את המשוך ("circumcised he shall be circumci… | 1 | 1 |
| query | dread_grant_condition | ומוראכם וחתכם — כל זמן שהתינוק חי ("and the dread of you" — all the while the infant live… | 1 | 1 |
| query | dreams_follow_mouth | כל החלומות הולכים אחר הפה (all dreams follow the mouth) | 1 | 1 |
| query | dress_wash_order | או בגשתם אל המזבח (or when they approach the altar) | 1 | 1 |
| query | drinking_measure_yom_kippur | מְלֹא לֻגְמָיו (a mouthful — the drinking measure — round 45, the Emor docket) | 1 | 1 |
| query | dues_share | חוֹלְקִים (sharing in the sacrificial dues) | 1 | 1 |
| query | duration_of_judgment | מִשְׁפַּט (the judgment of — the row's repeated frame) | 1 | 2 |
| query | dusk_wound_circumciser | ואישתכח דחבורה הוא דעבד וענוש כרת (and it turns out it was a wound he made — and he is li… | 1 | 1 |
| query | duty_reason | עַל שׁוּם (because of — the reason frame) | 1 | 1 |
| query | eased_then_died | הֵקֵל מִמַּה שֶּׁהָיָה (assessed to die, eased, then died) | 1 | 1 |
| query | eating_deadline_analogy | בַּלַּיְלָה הַזֶּה (the midnight deadline by the night night analogy) | 1 | 1 |
| query | eating_eligibility | Eating eligibility — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-… | 1 | 2 |
| query | eating_hour_fence | שָׁעוֹת (through which hour of the fourteenth leaven may be eaten) | 1 | 1 |
| query | eating_liability | Eating liability — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-… | 1 | 2 |
| query | eating_measure_yom_kippur | כְּכוֹתֶבֶת הַגַּסָּה (a large date — the eating measure — round 45, the Emor docket) | 1 | 1 |
| query | egypt_altars | שְׁלֹשָׁה מִזְבְּחוֹת הָיוּ שָׁם (Egypt's three altars — the lintel and the two doorposts) | 1 | 1 |
| query | egypt_only_clauses | פֶּסַח מִצְרַיִם (which clauses were Egypt's alone) | 1 | 1 |
| query | egypt_passover_leaven_days | פֶּסַח מִצְרַיִם (how many days Egypt's own Passover banned leaven) | 1 | 1 |
| query | egypt_portions_fate | שוויסקי (Egypt's portions perhaps roasted whole — no altar needed) | 1 | 1 |
| query | egypt_sprinkling | הַזָּאָה בַּאֲגוּדַּת אֵזוֹב (the hyssop bundle sprinkling — Egypt's rite alone) | 1 | 1 |
| query | eight_have_hides | שמנה שרצים האמורים בתורה החובל בהן חייב (the eight swarmers said in the Torah — the wound… | 1 | 1 |
| query | eighth_day_clause | בן שמנת ימים (at eight days old) | 1 | 1 |
| query | elapsed_gentile_lashes | לוֹקֶה (lashes for eating a gentile's leaven kept through Passover) | 1 | 1 |
| query | elapsed_leaven_law_layer | שֶׁעָבַר עָלָיו הַפֶּסַח (which layer of law bans a Jew's leaven after Passover) | 1 | 1 |
| query | elders_semichah_count | סְמִיכַת זְקֵנִים (the elders' hand laying count) | 1 | 1 |
| query | eleven_spices | אחד עשר סממנין נאמרו לו למשה בסיני (eleven spices were stated to Moses at Sinai) | 1 | 1 |
| query | emission_viability | לְפוֹלֶטֶת שִׁכְבַת זֶרַע בַּיּוֹם הַשְּׁלִישִׁי (she who emits seed on the third day) | 1 | 1 |
| query | engraving_reading | Engraving reading — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09… | 1 | 1 |
| query | entrance_mitzvot_order | שָׁלֹשׁ מִצְוֹת (the order of the three entrance duties) | 1 | 1 |
| query | entrant_liability | Entrant liability — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09… | 1 | 1 |
| query | ephron_currency_exception | חוץ מן כספו של עפרון (except the silver of Ephron) | 1 | 1 |
| query | equinox_rule | חַג הָאָסִיף תְּקוּפַת הַשָּׁנָה (the equinox trigger for intercalation — the three arms) | 1 | 1 |
| query | er_act_source | וימת גם אתו — אף הוא באותו מיתה מת ("and He killed him TOO" — he too died the same death) | 1 | 1 |
| query | era_clause_arel | וְכׇל עָרֵל לֹא יֹאכַל בּוֹ (the uncircumcised clause tested for its era) | 1 | 1 |
| query | era_clause_bone | וְעֶצֶם לֹא יִשְׁבְּרוּ בוֹ (the bone clause tested for its era) | 1 | 1 |
| query | era_clause_circumcision_gate | וּמַלְתָּה אֹתוֹ אָז יֹאכַל בּוֹ (the circumcise then eat gate tested for its era) | 1 | 1 |
| query | era_clause_examination | לְמִשְׁמֶרֶת עַד אַרְבָּעָה עָשָׂר (the keeping until the fourteenth clause — the four da… | 1 | 1 |
| query | era_clause_foreigner | כׇּל בֶּן נֵכָר לֹא יֹאכַל בּוֹ (the foreigner clause (and sojourner hireling) tested for… | 1 | 1 |
| query | era_clause_haste | וַאֲכַלְתֶּם אֹתוֹ בְּחִפָּזוֹן (the haste clause tested for its era) | 1 | 1 |
| query | era_clause_leaven_days | הַיּוֹם אַתֶּם יֹצְאִים (the leaven ban's day count per era) | 1 | 1 |
| query | era_clause_night_eating | בַּלַּיְלָה הַזֶּה (the eat on this night clause tested for its era) | 1 | 1 |
| query | era_clause_raw | אַל תֹּאכְלוּ מִמֶּנּוּ נָא (the raw ban clause tested for its era) | 1 | 1 |
| query | era_clause_taking | בֶּעָשׂוֹר לַחֹדֶשׁ הַזֶּה (the tenth day taking clause tested for its era) | 1 | 1 |
| query | era_delta | מַה בֵּין פֶּסַח מִצְרַיִם לְפֶסַח דּוֹרוֹת (what distinguishes the Egypt Passover from t… | 1 | 1 |
| query | erech_age_crossed_before_payment | נוֹתֵן כִּזְמַן הָעֵרֶךְ (he gives as at the valuation's time — round 46, the Behar-Bechu… | 1 | 1 |
| query | erech_child_values_old | יֶלֶד שֶׁהֶעֱרִיךְ אֶת הַזָּקֵן (a child who valued an old man — round 46, the Behar-Bech… | 1 | 1 |
| query | erech_deaf_mute_imbecile_minor | חֵרֵשׁ שׁוֹטֶה וְקָטָן (the deaf mute, the imbecile, and the minor — round 46, the Behar-… | 1 | 1 |
| query | erech_field_bought_father_died_then_consecrated | מֵת אָבִיו וְאַחַר כָּךְ הִקְדִּישָׁהּ (his father died and then he consecrated it — roun… | 1 | 1 |
| query | erech_field_consecrated_near_jubilee | אֵין מַקְדִּישִׁין לִפְנֵי הַיּוֹבֵל (none consecrate before the Jubilee — the floor — ro… | 1 | 1 |
| query | erech_field_consecrated_then_father_died | הִקְדִּישָׁהּ וְאַחַר כָּךְ מֵת אָבִיו (he consecrated it and then his father died — roun… | 1 | 1 |
| query | erech_field_crevices_ten_handbreadths | נְקָעִים עֲמֻקִּים עֲשָׂרָה טְפָחִים (crevices ten handbreadths deep — round 46, the Beha… | 1 | 1 |
| query | erech_field_pay_yearly | הֲרֵינִי נוֹתֵן דְּבַר שָׁנָה בְשָׁנָה (I will give year by year — round 46, the Behar-Be… | 1 | 1 |
| query | erech_field_per_year_rate | נוֹתֵן סֶלַע וּפֻנְדְיוֹן לְשָׁנָה (he gives a sela and a pundion per year — round 46, th… | 1 | 1 |
| query | erech_field_sandy_vs_orchard | בְּחוֹלַת הַמָּחוֹז… בְּפַרְדְּסוֹת סְבַּסְטִי (in the sandy district... in the orchards … | 1 | 1 |
| query | erech_handsome_vs_ugly | אֶת הַנָּאֶה שֶׁבְּיִשְׂרָאֵל וְאֶת הַכָּעוּר (the handsomest and the ugliest in Israel —… | 1 | 1 |
| query | erech_land_assessors | וּבַקַּרְקָעוֹת תִּשְׁעָה וְכֹהֵן (and for land, nine and a priest — round 46, the Behar-… | 1 | 1 |
| query | erech_man_values_woman | אִישׁ שֶׁהֶעֱרִיךְ אֶת הָאִשָּׁה (a man who valued a woman — round 46, the Behar-Bechukot… | 1 | 1 |
| query | erech_months_reckoned | אֲבָל הַהֶקְדֵּשׁ מְחַשֵּׁב חֳדָשִׁים (but the sanctuary reckons months — round 46, the B… | 1 | 1 |
| query | erech_movable_assessors | הָעֲרָכִין הַמִּטַּלְטְלִין בִּשְׁלֹשָׁה (movable valuations by three — round 46, the Beh… | 1 | 1 |
| query | erech_poor_values_rich | עָנִי שֶׁהֶעֱרִיךְ אֶת הֶעָשִׁיר (a poor man who valued a rich man — round 46, the Behar-… | 1 | 1 |
| query | erech_priests_levites_consecrate_redeem | כֹּהֲנִים וּלְוִיִּם מַקְדִּישִׁים לְעוֹלָם (priests and Levites consecrate always — roun… | 1 | 1 |
| query | erech_purchased_field_rate | וּבִשְׂדֵה מִקְנָה נוֹתֵן אֶת שָׁוְיוֹ (and for a purchased field he gives its worth — ro… | 1 | 1 |
| query | erech_tumtum_androgynos | טֻמְטוּם וְאַנְדְּרוֹגִינוֹס (the tumtum and the androgynos — of doubtful sex — round 46,… | 1 | 1 |
| query | erech_under_a_month | פָּחוּת מִבֶּן חֹדֶשׁ (under a month old — round 46, the Behar-Bechukotai docket) | 1 | 1 |
| query | erech_worth_vow | הֲרֵי דָמָיו עָלָי (his worth is on me — round 46, the Behar-Bechukotai docket) | 1 | 1 |
| query | erech_year_five_or_twenty_boundary | שְׁנַת חָמֵשׁ וּשְׁנַת עֶשְׂרִים כִּלְמַטָּה מִמֶּנּוּ (the fifth year and the twentieth … | 1 | 1 |
| query | escort_duty | מלמד שנעשה הקב״ה שושבין לאדם הראשון (this teaches that the Holy One became best man to th… | 1 | 1 |
| query | etrog_of_pure_terumah | אֶתְרוֹג שֶׁל תְּרוּמָה טְהוֹרָה (an etrog of pure terumah — round 45, the Emor docket) | 1 | 1 |
| query | eulogy_subject_question | הספידא יקרא דחיי הוי או יקרא דשכבי הוי (is the eulogy the honor of the living, or the hon… | 1 | 1 |
| query | eve81_in_leniency_list | מקולי בית שמאי (of Beth Shammai's leniencies) | 1 | 1 |
| query | eve_of_eighty_one | אור לשמונים ואחד (the eve of the eighty first) | 1 | 1 |
| query | even_court_valid | בֵּית דִּין שָׁקוּל (whether a court of even number stands) | 1 | 1 |
| query | evening_prayer_founder | יעקב תקן תפלת ערבית (Jacob instituted the evening prayer) | 1 | 1 |
| query | execution_on_shabbat | אֵין רְצִיחָה דּוֹחָה שַׁבָּת (does execution override Shabbat) | 1 | 1 |
| query | exile_half_atonement | נע ונד… וישב בארץ נוד ("wandering and roaming"... "and he dwelt in the land of Nod") | 1 | 1 |
| query | exile_returns_to_office | וְחוֹזֵר לַשְּׂרָרָה שֶׁהָיָה בָהּ (and he returns to the office he held — round 46, the … | 1 | 1 |
| query | extension_bench | Extension bench — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-0… | 1 | 1 |
| query | extension_validity | Extension validity — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-0… | 1 | 2 |
| query | failed_slaughter_oto_veet_beno | הַשּׁוֹחֵט וְנִתְנַבְּלָה בְיָדוֹ (slaughtered and it became a carcass in his hand — roun… | 1 | 1 |
| query | false_oath_reach | שְׁבֻעַת ה׳ בֵּין שְׁנֵיהֶם (whom the false deposit oath punishes) | 1 | 1 |
| query | false_witness_lash_source | לֹא תַעֲנֶה (why the false witness needs his own lash derivation) | 1 | 1 |
| query | famine_relations_ban | אסור לאדם לשמש מטתו בשני רעבון (it is forbidden to have marital relations in famine years) | 1 | 1 |
| query | famine_scatter | רעב בעיר פזר רגליך (famine in the city — scatter your feet) | 1 | 1 |
| query | farewell_formula | לֵךְ לְשָׁלוֹם (go TO peace for the living, IN peace for the dead) | 1 | 1 |
| query | fast_day_torah_reading | בַּתַּעֲנִיּוֹת בְּרָכוֹת וּקְלָלוֹת (on fast days — blessings and curses — round 46, the… | 1 | 1 |
| query | fat_burning_window | הֶקְטֵר חֲלָבִים (the window for burning fats and limbs) | 1 | 1 |
| query | fat_overnight_window | עד בקר הוא דלא ילין (until morning it may not remain — all night it may) | 1 | 1 |
| query | fat_vs_blood | חֹמֶר בַּחֵלֶב מִבַּדָּם (the fat/blood stringency comparison) | 1 | 2 |
| query | father_mother_precedence | Father mother precedence — a query row of the holy shall you be docket (round 44; the Heb… | 1 | 1 |
| query | father_orders_defilement | אָמַר לוֹ אָבִיו הִטַּמֵּא (his father said to him "defile yourself" — round 45, the Emor… | 1 | 1 |
| query | father_robbery_oath | הַגּוֹזֵל אֶת אָבִיו (robbing the father under oath) | 1 | 1 |
| query | feather_three | הַתּוֹלֵשׁ כָּנָף (pluck, snip, pull — which labors ride the wing) | 1 | 1 |
| query | fellows_lulav_first_day | בְּלוּלָבוֹ שֶׁל חֲבֵרוֹ בְּיוֹם טוֹב הָרִאשׁוֹן (with a fellow's lulav on the first fest… | 1 | 1 |
| query | fellows_lulav_other_days | וּשְׁאָר יְמוֹת הֶחָג (and the other days of the festival — a fellow's lulav — round 45, … | 1 | 1 |
| query | festival_cover_in_leniency_list | Festival cover in leniency list — a query row of the outside slaughter docket (round 44; … | 1 | 1 |
| query | festival_eve_provision | זכרהו מאחר שבא להשכיחו (remember it in the face of another day that comes to make it forg… | 1 | 1 |
| query | festival_mark_exam | רואין את הנגעים להקל (marks examined to be lenient) | 1 | 1 |
| query | festival_offerings | סְמִיכָה בְּיוֹם טוֹב (festival offerings and hand laying) | 1 | 1 |
| query | festival_readings | Festival readings — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09… | 1 | 1 |
| query | festival_readings_rule | קוֹרִין כָּל אֶחָד וְאֶחָד בִּזְמַנּוֹ (each read in its time — the festival readings — r… | 1 | 1 |
| query | festival_shave_list | ואלו מגלחין במועד (these shave on the festival) | 1 | 1 |
| query | festival_watch_shares | חָלְקוּ כָּל הַמִּשְׁמָרוֹת (the watches' shares at the festivals) | 1 | 1 |
| query | fetus_damages_class | עם הדומה לחמור (a people like the donkey) | 1 | 1 |
| query | fifteen_women_rivals | Fifteen women rivals — a query row of the the levirate docket (round 44; the Hebrew of th… | 1 | 1 |
| query | fifth_on_gentiles_terumah | תְּרוּמַת הַנָּכְרִי (the gentile's terumah — the fifth — round 45, the Emor docket) | 1 | 1 |
| query | fifth_recursion | חוֹמֶשׁ עַל חוֹמֶשׁ (the fifth upon the fifth) | 1 | 1 |
| query | fine_with_capital | אֵין מְשַׁלֵּם מָמוֹן (pays no money — fine beside capital) | 1 | 1 |
| query | finger_placement | מקרא נדרש לפניו ולא לפני פניו (a verse is expounded on what precedes it, not before that) | 1 | 1 |
| query | fire_agency | הַשּׁוֹלֵחַ אֶת הַבְּעֵרָה (sending the fire — whose hands make liability) | 1 | 2 |
| query | fire_distance | עַד כַּמָּה תַעֲבֹר הַדְּלֵקָה (how far the blaze carries liability) | 1 | 1 |
| query | fire_rescue_cap | מַצִּילִין מְזוֹן שָׁלֹשׁ סְעוּדוֹת (how much food is rescued from the fire) | 1 | 1 |
| query | fire_scope | וְהָיוּ בּוֹ כֵלִים (what in the stack is paid for) | 1 | 1 |
| query | first_confession_formula | First confession formula — a query row of the the Day of Atonement service docket (round … | 1 | 1 |
| query | first_mention_counted | רִאשׁוֹן לְגוּפוֹ (whether a term's first mention joins a tally) | 1 | 1 |
| query | first_mention_rule | דִּבְּרָה תוֹרָה כִּלְשׁוֹן בְּנֵי אָדָם (a first mention serves the plain sense and is n… | 1 | 1 |
| query | firstborn_consecration_type | מַקְדִּישׁוֹ אַתָּה הֶקְדֵּשׁ עִלּוּי (you consecrate it as a value consecration — round … | 1 | 1 |
| query | firstborn_tracks | בְּכוֹר לַנַּחֲלָה וְאֵינוֹ בְכוֹר לַכֹּהֵן (firstborn for inheritance and not for the pr… | 1 | 1 |
| query | firstling_assignment | פָּטוּר מִן הַבְּכוֹרָה (who is the firstling — the assignment question) | 1 | 2 |
| query | firstling_liable | Firstling liable — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-… | 1 | 2 |
| query | fiscal_minimum | Fiscal minimum — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-0… | 1 | 1 |
| query | fitting_slaughter | גמר מטבח טבח והכן (derived from "slaughter a slaughtering and prepare") | 1 | 1 |
| query | five_fifths_census | Five fifths census — a query row of the holy shall you be docket (round 44; the Hebrew of… | 1 | 1 |
| query | fixed_prayer_place | אל המקום אשר עמד שם ("to the place where he had stood") | 1 | 1 |
| query | flogging_reader_verses | Flogging reader verses — a query row of the holy shall you be docket (round 44; the Hebre… | 1 | 1 |
| query | flour_market_after_omer | שׁוּק יְרוּשָׁלַיִם מָלֵא קֶמַח וְקָלִי (the market of Jerusalem full of flour and parche… | 1 | 1 |
| query | folding_spec | קִפּוּל (the folding of meal offering pieces) | 1 | 2 |
| query | food_and_drink_combine | הָאוֹכֵל וְשׁוֹתֶה אֵין מִצְטָרְפִין (eating and drinking do not combine — round 45, the … | 1 | 1 |
| query | food_permitted | לֹא הוּתַּר לוֹ בָּשָׂר לַאֲכִילָה ("meat was not permitted him to eat" — the grant timel… | 1 | 5 |
| query | forbidden_union_from_betrothal_eats | מִן הָאֵרוּסִין לֹא יֹאכְלוּ בַתְּרוּמָה (from betrothal they do not eat terumah — the fo… | 1 | 1 |
| query | forced_worship_setting | הא בצנעא והא בפרהסיא (this one in private, that one in public) | 1 | 1 |
| query | foreleg_jaw_maw | הַזְּרוֹעַ וְהַלְּחָיַיִם וְהַקֵּבָה (the chullin priestly gifts) | 1 | 2 |
| query | foreskin_name_scope | שאין הערלה קרויה אלא לשם הגוים (the foreskin named for the nations) | 1 | 1 |
| query | forewarning_source | כִּי יָזִד (where the forewarning requirement is derived) | 1 | 1 |
| query | forgiveness_ask_limit | אל יבקש ממנו יותר משלש פעמים (ask of him no more than three times) | 1 | 1 |
| query | forgot_days_offering | יוֹדֵעַ עִיקַּר שַׁבָּת (knew the principle, forgot the day — how many offerings) | 1 | 1 |
| query | forgot_essence_offering | שָׁכַח עִיקַּר שַׁבָּת (forgot the very principle of Shabbat — how many offerings) | 1 | 1 |
| query | forgot_labors_offering | הַיּוֹדֵעַ שֶׁהוּא שַׁבָּת (knew the day, forgot the labors — how many offerings) | 1 | 1 |
| query | formed_skin_rule | עור ניתן רק לנוצר (skin is given only to the formed) | 1 | 1 |
| query | found_found_chain | למדנו מציאה ממציאה ומציאה מחיפוש (we learned finding from finding, and finding from searc… | 1 | 1 |
| query | four_cubits_source | שְׁבוּ אִישׁ תַּחְתָּיו (where the four cubits are written) | 1 | 1 |
| query | four_day_examination | לְמִשְׁמֶרֶת (the four day examination and its reach) | 1 | 1 |
| query | four_faces_together | דמות ארבעה פנים בהדי הדדי (the likeness of the four faces together) | 1 | 1 |
| query | fourth_year_in_leniency_list | Fourth year in leniency list — a query row of the the poor gifts docket (round 44; the He… | 1 | 1 |
| query | fourth_year_vineyard_houses | Fourth year vineyard houses — a query row of the the poor gifts docket (round 44; the Heb… | 1 | 1 |
| query | frankincense_dishes_place | שְׁנֵי בְזִיכֵי לְבוֹנָה (the two dishes of frankincense — their place — round 45, the Em… | 1 | 1 |
| query | frankincense_donation_minimum | הֲרֵי עָלַי לְבוֹנָה (the frankincense vow's floor) | 1 | 1 |
| query | frankincense_placement | Frankincense placement — a query row of the Terumah exam (2026-09-01; the stub cleared 20… | 1 | 1 |
| query | garment_count | Garment count — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-05) | 1 | 2 |
| query | garment_craft | מעשה ארג ולא מעשה מחט (woven work and not needle work) | 1 | 1 |
| query | garment_laundering | תְּכַבֵּס (blood sprayed garment laundering) | 1 | 1 |
| query | garments_midras_ladder | בגדי עם הארץ מדרס (garments as midras by grade) | 1 | 1 |
| query | gash_and_corner_multipliers | Gash and corner multipliers — a query row of the holy shall you be docket (round 44; the … | 1 | 1 |
| query | gash_count_liability | שְׂרִיטָה אַחַת עַל חֲמִשָּׁה מֵתִים (one gash for five dead — the liability count — roun… | 1 | 1 |
| query | gatherer_doubt | מְקוֹשֵׁשׁ (what Moses did not know about the wood gatherer) | 1 | 1 |
| query | gentile_fourth_year | Gentile fourth year — a query row of the the poor gifts docket (round 44; the Hebrew of t… | 1 | 1 |
| query | gentile_liability | חַיָּב מִיתָה ("liable to death" — the gentile liability frame) | 1 | 3 |
| query | gentile_olah_from_abroad_no_libations | נָכְרִי שֶׁשִּׁלַּח עוֹלָתוֹ מִמְּדִינַת הַיָּם (a gentile who sent his burnt offering fr… | 1 | 1 |
| query | gentile_shekels | הַנָּכְרִי שֶׁשָּׁקַל (the gentile who gave shekels — round 45, the Emor docket) | 1 | 1 |
| query | gentile_strikes_israelite | וירא כי אין איש ויך את המצרי (he saw there was no man, and struck the Egyptian) | 1 | 1 |
| query | gentile_suspicion_triad | Gentile suspicion triad — a query row of the the court's death penalties docket (round 44… | 1 | 1 |
| query | gentile_vows_and_freewill | נְדָרִים וּנְדָבוֹת מְקַבְּלִין מִיָּדָן (vows and freewill offerings accepted from them … | 1 | 1 |
| query | geulah_blight_year_count | שְׁנַת שִׁדָּפוֹן וְיֵרָקוֹן (a year of blight and mildew — round 46, the Behar-Bechukota… | 1 | 1 |
| query | geulah_field_sold_in_jubilee_year | הַמּוֹכֵר אֶת שָׂדֵהוּ בִּשְׁעַת הַיּוֹבֵל (one who sells his field in the Jubilee year —… | 1 | 1 |
| query | geulah_hekdesh_borrow_or_halves | וּבַהֶקְדֵּשׁ מֻתָּר בְּכֻלָּן (and from the sanctuary all are permitted — round 46, the … | 1 | 1 |
| query | geulah_layman_borrow_or_halves | לֹא יִלְוֶה וְיִגְאַל (he shall not borrow and redeem — the layman — round 46, the Behar-… | 1 | 1 |
| query | geulah_resold_cheaper | מְכָרָהּ לָרִאשׁוֹן בְּמָאתַיִם (sold to the first at two hundred — resold cheaper — roun… | 1 | 1 |
| query | geulah_resold_dearer | מְכָרָהּ לָרִאשׁוֹן בְּמָנֶה (sold to the first at a maneh — resold dearer — round 46, th… | 1 | 1 |
| query | geulah_three_harvests_two_years | שָׁלשׁ תְּבוּאוֹת לִשְׁתֵּי שָׁנִים (three harvests in two years — round 46, the Behar-Be… | 1 | 1 |
| query | giben_definition | גִּבֵּן הָאָמוּר בַּתּוֹרָה (the giben of the Torah — defined — round 45, the Emor docket) | 1 | 1 |
| query | gift_order_advance | מלאתך ודמעך לא תאחר (your fullness and your outflow you shall not delay) | 1 | 1 |
| query | gift_order_reason | יִקְדְּמוּ בִכּוּרִים (why firstfruits precede) | 1 | 1 |
| query | gift_reordered | הַמַּקְדִים תְּרוּמָה לַבִּכּוּרִים (the reordered gifts) | 1 | 1 |
| query | giving_date | בְּשִׁשִּׁי בַּחֹדֶשׁ נִיתְּנוּ (the sixth or the seventh of Sivan — the date of giving d… | 1 | 1 |
| query | giving_date_agreements | זָכוֹר זָכוֹר (the two agreed pegs — New Moon arrival and Shabbat giving) | 1 | 1 |
| query | goat_defiles_dispatcher_not_itself | Goat defiles dispatcher not itself — a query row of the the Day of Atonement service dock… | 1 | 1 |
| query | goat_died_after_lottery | Goat died after lottery — a query row of the the Day of Atonement service docket (round 4… | 1 | 1 |
| query | gored_slave_tariff | נוֹתֵן שְׁלשִׁים סֶלַע (gives thirty sela) | 1 | 1 |
| query | goring_payment | מְשַׁלֵּם חֲצִי נֶזֶק (pays half damage — the payment question) | 1 | 4 |
| query | gravy_return | מָרָק שֶׁנָּטַף (the gravy that dripped and returned) | 1 | 1 |
| query | great_matter_meaning | הַדָּבָר הַגָּדֹל (what 'every great matter' brings to the great court) | 1 | 1 |
| query | greeting_with_name | שְׁאֵילַת שָׁלוֹם בַּשֵּׁם (greeting a fellow with the Name — instituted) | 1 | 1 |
| query | grooming_liability | Grooming liability — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-… | 1 | 1 |
| query | guarantor_source | אנכי אערבנו מידי תבקשנו ("I will be surety for him — from my hand you shall require him") | 1 | 1 |
| query | guiltless_clause_split | בית דין של מעלה אין מנקין אותו אבל בית דין של מטה מלקין… (the court above does not clear … | 1 | 1 |
| query | hair_plaiting_building | שבנאה הקב״ה לחוה — קליעת שער בשבת משום בונה (the Holy One built Eve — hair plaiting on Sh… | 1 | 1 |
| query | half_freed_thirty | חֶצְיוֹ עֶבֶד (the thirty shekel penalty for the half freed slave) | 1 | 1 |
| query | hallel_at_making | הַלֵּל בַּעֲשִׂיָּיתָן (hallel at the making, both eras) | 1 | 1 |
| query | hands_reading | וְכִי יָדָיו שֶׁל משֶׁה עוֹשׂוֹת מִלְחָמָה (and did Moses' hands make war?) | 1 | 1 |
| query | harlotry_justiciable | זְנוּת… גָּזְרוּ (harlotry — decreed against and triable?) | 1 | 1 |
| query | harvest_feast_naming | חג הבא בזמן קצירה (the feast that comes at harvest time) | 1 | 1 |
| query | harvest_rest_assignment | בֶּחָרִישׁ וּבַקָּצִיר תִּשְׁבֹּת (the plowing and harvest rest — sabbatical edges or the… | 1 | 1 |
| query | heal_license | וְרַפֹּא יְרַפֵּא (permission granted to the physician from the doubled verb) | 1 | 1 |
| query | heat_of_day_hours | כחם היום הרי שש שעות אמור ("as the heat of the day" — six hours is stated) | 1 | 1 |
| query | heaven_jurisdiction_token | מחטוא לי ("from sinning against ME") | 1 | 1 |
| query | hebrew_slave_find | מְצִיאַת עַבְדּוֹ וְשִׁפְחָתוֹ הָעִבְרִים (the find of his Hebrew slave or maidservant — … | 1 | 1 |
| query | hefker_scope | הֶבְקֵר לָעֲנִיִּים (the ownerless declaration's scope) | 1 | 1 |
| query | heirs_oath | וְלֹא בֵּין הַיּוֹרְשִׁים (the deposit oath between the parties' heirs) | 1 | 1 |
| query | hekdesh_redeemer_adds_fifth | הַפּוֹדֶה אֶת הֶקְדֵּשׁוֹ מוֹסִיף חֹמֶשׁ (one who redeems his consecrated property adds a… | 1 | 1 |
| query | hekdesh_redemption_owner_precedence | מִצְוַת גְּאֻלָּה בָּאָדוֹן (the redemption command — the owner first — round 46, the Beh… | 1 | 1 |
| query | hekdesh_supplier_price_moved | שֶׁיַּד הֶקְדֵּשׁ עַל הָעֶלְיוֹנָה (for the sanctuary's hand is on top — round 46, the Be… | 1 | 1 |
| query | herald_before_execution | וְכָרוֹז יוֹצֵא לְפָנָיו (and a herald goes out before him — round 45, the Emor docket) | 1 | 1 |
| query | herbs_planting | עֲרוּגָה אַחַת (the herb species share one bed — one class) | 1 | 1 |
| query | herbs_species | מְרֹרִים (the plural licenses many species — the bounds) | 1 | 1 |
| query | herem_by_priests_levites | כֹּהֲנִים וּלְוִיִּם אֵינָן מַחֲרִימִין (priests and Levites do not devote — round 46, th… | 1 | 1 |
| query | herem_given_to_which_priest | וְאֵלּוּ נִתָּנִין לְכָל כֹּהֵן הַחֲרָמִים (these are given to any priest — the devotions… | 1 | 1 |
| query | herem_son_or_hebrew_slave_or_purchased_field | הַמַּחֲרִים בְּנוֹ וּבִתּוֹ (one who devotes his son or daughter — round 46, the Behar-Be… | 1 | 1 |
| query | herem_unspecified_destination | סְתָם חֲרָמִים (unspecified devotions — round 46, the Behar-Bechukotai docket) | 1 | 1 |
| query | hide_acquisition | עוֹר הָעוֹלָה (who acquires the burnt offering hide) | 1 | 2 |
| query | high_priest_bogeret | בּוֹגֶרֶת (the adult woman for the high priest — round 45, the Emor docket) | 1 | 1 |
| query | high_priest_follows_bier | הֵן נִכְסִין וְהוּא נִגְלֶה (they hidden and he revealed — the high priest at a funeral —… | 1 | 1 |
| query | high_priest_levirate | חוֹלֵץ וְלֹא מְיַבֵּם (he releases but does not marry the levirate widow — round 45, the … | 1 | 1 |
| query | high_priest_widow_from_betrothal | אַלְמָנָה מִן הָאֵרוּסִין (a widow from betrothal — round 45, the Emor docket) | 1 | 1 |
| query | honor_weight | שֶׁשְּׁנֵיהֶם שְׁקוּלִים (that both are equal — the weight question) | 1 | 1 |
| query | honor_your_wife | אין ברכה מצויה בתוך ביתו של אדם אלא בשביל אשתו (blessing is found in a man's house only f… | 1 | 1 |
| query | host_refusal_ladder | מסרבין לקטן ואין מסרבין לגדול (one refuses the lesser, and one does not refuse the greate… | 1 | 1 |
| query | house_spread_grades | והחוזר בבתים כשני גריסין (the returning in houses: two beans) | 1 | 1 |
| query | household_registration | שֶׂה לַבָּיִת (who rides the household's lamb without consent) | 1 | 1 |
| query | hp_liability | מָשִׁיחַ (the anointed priest's liability) | 1 | 3 |
| query | hp_own_flesh | על בשר אדם לא ייסך (on man's flesh it shall not be poured — even his own) | 1 | 1 |
| query | human_face_alone | כל הפרצופות מותרין חוץ מפרצוף אדם (all faces are permitted except the human face) | 1 | 1 |
| query | husband_returned_after_second_betrothal | וְאַחַר כָּךְ בָּא בַעְלָהּ (and afterwards her husband came back — round 45, the Emor do… | 1 | 1 |
| query | idol_annulment_precedent | בית נמרוד הרי היא כעבודת כוכבים שהניחוה עובדיה בשעת שלום (the house of Nimrod is like an … | 1 | 1 |
| query | idol_carried_like_niddah | תזרם כמו דוה (cast them away like a menstruous thing) | 1 | 1 |
| query | idol_name_mention | ושם אלהים אחרים לא תזכירו (the name of other gods you shall not mention) | 1 | 1 |
| query | idol_service_extension | ריקן העבודות כולן לשם המיוחד (it emptied all the services to the Unique Name) | 1 | 1 |
| query | idol_service_liability | אֶחָד הָעוֹבֵד וְאֶחָד הַזּוֹבֵחַ (liability by service form) | 1 | 2 |
| query | idol_slaughter_scope | בזובח לעבודת כוכבים הכתוב מדבר (the verse speaks of idol service slaughter) | 1 | 1 |
| query | image_serving_scope | מתחת לרבות שלשול קטן ("under" includes even the tiny worm) | 1 | 1 |
| query | imitatio_ladder | להלך אחר מדותיו של הקב״ה (to walk after the attributes of the Holy One) | 1 | 1 |
| query | imitation_offering | גְּדִי מְקֻלָּס (the helmeted kid — offering lookalike outside) | 1 | 1 |
| query | impure_ate_holy_lash | הטמא שאכל את הקדש (the impure who ate the holy) | 1 | 1 |
| query | impure_pesach_flux_eaters | זָבִין וְזָבוֹת נִדּוֹת וְיוֹלְדוֹת (flux bearers who ate of a Passover brought in impuri… | 1 | 1 |
| query | impure_pesach_part_camp | מִקְצָת מַחֲנֶה (the sanctuary hall pressed into at an impure Passover) | 1 | 1 |
| query | impure_pesach_portions | אֵימוּרֵי פֶּסַח (the sacrificial portions' impurity at an impure Passover) | 1 | 1 |
| query | impure_pesach_temple_entry | בִּיאַת מִקְדָּשׁ (flux bearers who entered at a Passover brought in impurity) | 1 | 1 |
| query | in_between_derivation | אתיא מביניא (it is derived from between them — the common side of adult and minor) | 1 | 1 |
| query | incense_first | אין לך דבר שקודם לתמיד של שחר אלא קטרת (nothing precedes the morning daily offering but t… | 1 | 1 |
| query | incense_grind | Incense grind — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) | 1 | 1 |
| query | incense_start_warning | Incense start warning — a query row of the the Day of Atonement service docket (round 44;… | 1 | 1 |
| query | inference_validity | דִּין (whether a derivation stringent at its start and lenient after stands) | 1 | 1 |
| query | iniquity_transfer | כשאוחזין מעשה אבותיהם בידיהם (when they grasp their fathers' deeds in their hands) | 1 | 1 |
| query | injurer_comparison | זֶה חֹמֶר בָּאָדָם מִבַּשּׁוֹר (this is the stringency of man over the ox) | 1 | 1 |
| query | injury_heads_census | חַיָּב עָלָיו מִשּׁוּם חֲמִשָּׁה דְבָרִים (liable on five heads — the census) | 1 | 1 |
| query | inner_altar_corner_order | Inner altar corner order — a query row of the the Day of Atonement service docket (round … | 1 | 1 |
| query | inner_house_asymmetry | מטמאות בבית החיצון (defile in the inner house) | 1 | 1 |
| query | inner_outer_blood_mix | נִתְעָרְבוּ (inner altar blood mixed with outer altar blood) | 1 | 1 |
| query | innermost_entry_gradient | Innermost entry gradient — a query row of the the Day of Atonement service docket (round … | 1 | 1 |
| query | intent_gate_mishnah | עד שיתכוון ויתן (until one intends and gives) | 1 | 1 |
| query | intent_to_leave | מַחְשֶׁבֶת נוֹתָר (intent to leave over as a disqualifier) | 1 | 1 |
| query | intercalation | עִבֵּר נִיסָן בְּנִיסָן (intercalated Nisan in Nisan) | 1 | 1 |
| query | interest_violators | עוֹבְרִין בְּלֹא תַעֲשֶׂה (who transgresses in an interest loan) | 1 | 1 |
| query | intermediate_days_labor | חולו של מועד שאסור בעשיית מלאכה (the intermediate days barred from labor) | 1 | 1 |
| query | intermingled_ox_verdict | נִתְעָרֵב בַּאֲחֵרִים (the accused ox intermingled before verdict) | 1 | 1 |
| query | intermingled_pesach | נִתְעָרְבוּ פִסְחֵיהֶן (the group that shrank to its late joiners) | 1 | 1 |
| query | intimacy_vow_limit | הַמַּדִּיר אֶת אִשְׁתּוֹ מִתַּשְׁמִישׁ (one who vows his wife from intimacy) | 1 | 1 |
| query | investiture_week | שבעת ימים ילבשם הכהן תחתיו מבניו (seven days shall the priest son wear them) | 1 | 1 |
| query | invoking_heaven | המוסר דין על חבירו הוא נענש תחילה (who hands his fellow to Heaven''s judgment is punished… | 1 | 1 |
| query | israel_city_field_to_pasture | אֲבָל בְּעָרֵי יִשְׂרָאֵל (but in Israel's cities — R. Eliezer — round 46, the Behar-Bech… | 1 | 1 |
| query | israelite_heir_of_levite_grandfather | יִשְׂרָאֵל שֶׁיָּרַשׁ אֲבִי אִמּוֹ לֵוִי (an Israelite who inherited his Levite maternal … | 1 | 1 |
| query | israelite_woman_to_priest_widowed_with_son | מֵת וְלָהּ הֵימֶנּוּ בֵן (he died and she has a son by him — the Israelite woman — round … | 1 | 1 |
| query | joining_names | כל המשתף שם שמים ודבר אחר (whoever joins Heaven's name with another thing) | 1 | 1 |
| query | joint_labor_liability | שְׁנַיִם שֶׁעָשׂוּהָ (two who performed one labor) | 1 | 1 |
| query | judge_advocacy | מִדְּבַר שֶׁקֶר תִּרְחָק (the distancing cluster on the judge's own conduct) | 1 | 1 |
| query | judge_count_monetary_vs_capital | דִּינֵי מָמוֹנוֹת בִּשְׁלֹשָׁה (monetary cases by three — the judge count — round 45, the… | 1 | 1 |
| query | judge_for_payment | אֱלֹהֵי כֶסֶף (the judge appointed for silver and gold) | 1 | 1 |
| query | judge_qualification | עִמָּךְ (what 'with you' requires of an appointed judge) | 1 | 1 |
| query | judge_reveals_split_vote | Judge reveals split vote — a query row of the holy shall you be docket (round 44; the Heb… | 1 | 1 |
| query | juxtaposition_validity | וכי מפני שסמכו ענין לו (because they placed the matter beside it?) | 1 | 1 |
| query | kahal_definition | הנני מפרך והרביתך ונתתיך לקהל עמים ("behold, I will make you fruitful and multiply you an… | 1 | 1 |
| query | kalbon_owed | Kalbon owed — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) | 1 | 3 |
| query | karet_census_count | Karet census count — a query row of the the day's atonement docket (round 44; the Hebrew … | 1 | 1 |
| query | karet_listed | Karet listed — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) | 1 | 2 |
| query | karpef_limit | Karpef limit — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) | 1 | 1 |
| query | kedorlaomer_layout | בשתי תיבות פסיק להו בשני שיטין לא פסיק להו (in two words it may be split; in two lines it… | 1 | 1 |
| query | keeper_liability | אַרְבָּעָה שׁוֹמְרִין (the four keepers' liability) | 1 | 3 |
| query | kenega_humility_row | כנגע נראה לי בבית (something like a mark appears to me) | 1 | 1 |
| query | kereach_priest | הַקֵּרֵחַ פָּסוּל (the bald priest unfit — round 45, the Emor docket) | 1 | 1 |
| query | kid_definition | וישלח יהודה את גדי העזים ("and Judah sent the kid of the goats") | 1 | 1 |
| query | kiddush_exodus_mention | זְכִירָה זְכִירָה (the exodus mentioned in kiddush by the remember remember link) | 1 | 1 |
| query | kiddush_wine | זוֹכְרֵהוּ עַל הַיַּיִן (remember the Sabbath over wine — entry and day) | 1 | 1 |
| query | kidnap_elements | עַד שֶׁיַּכְנִיסֶנּוּ לִרְשׁוּתוֹ (until he brings him into his domain — the element list) | 1 | 1 |
| query | kindling_singled_out | הַבְעָרָה לְלַאו יָצָאת (why kindling alone is written — the recorded fork) | 1 | 1 |
| query | king_and_bride_wash_faces | הַמֶּלֶךְ וְהַכַּלָּה יִרְחֲצוּ אֶת פְּנֵיהֶם (the king and the bride wash their faces — … | 1 | 1 |
| query | king_judged | מֶלֶךְ לֹא דָּן (whether the king himself is judged) | 1 | 1 |
| query | king_on_bench | אֵין מוֹשִׁיבִין מֶלֶךְ (whether a king sits on the court) | 1 | 1 |
| query | kings_year_head | אֵין מוֹנִין לַמְּלָכִים אֶלָּא מִנִּיסָן (kings' years counted from Nisan — the verse la… | 1 | 1 |
| query | knowledge_end_only_route | Knowledge end only route — a query row of the the day's atonement docket (round 44; the H… | 1 | 1 |
| query | koy_class | וטעון שחיטה כזה וכזה (and it requires slaughter like this one and like that one) | 1 | 1 |
| query | koy_mixture_status | Koy mixture status — a query row of the the levirate docket (round 44; the Hebrew of the … | 1 | 1 |
| query | labor_count_39 | אֵלֶּה הַדְּבָרִים (the thirty nine from the assembly verse's own letters) | 1 | 1 |
| query | laden_animal | מְחַמֵּר (the purse on the donkey — driving a laden beast) | 1 | 1 |
| query | lambs_sun_position | שנים ליום כנגד היום (two for the day — against the day) | 1 | 1 |
| query | lamp_oil_quota | תן לה מדתה שתהא דולקת מערב עד בקר (give it its measure, to burn from evening to morning) | 1 | 1 |
| query | lamp_timing | לֹא מַקְדִּימִין וְלֹא מְאַחֲרִין (the Shabbat lamp neither early nor late) | 1 | 1 |
| query | lamps_last | אתו מערב עד בקר ואין דבר אחר (it from evening to morning, and nothing else) | 1 | 1 |
| query | land_acquisition_modes | נְכָסִים שֶׁיֵּשׁ לָהֶם אַחֲרָיוּת (property with responsibility — land — round 46, the B… | 1 | 1 |
| query | land_laws_abroad | מִצְוָה שֶׁהִיא תְלוּיָה בָאָרֶץ (a commandment dependent on the land — practiced abroad … | 1 | 1 |
| query | lashes_court | מַכּוֹת בִּשְׁלֹשָׁה (how many judges hear a lashes case) | 1 | 1 |
| query | laws_commanded_to_adam | אָדָם הָרִאשׁוֹן לֹא נִצְטַוָּה אֶלָּא ("the first man was commanded only on..." — the Ad… | 1 | 1 |
| query | le_alem_concealment | לְעֹלָם כתיב לְעַלֵּם (the defective forever word read as the concealment command) | 1 | 1 |
| query | leader_liability | נָשִׂיא (the leader's liability) | 1 | 1 |
| query | leaven_after_pesach | חָמֵץ שֶׁעָבַר עָלָיו הַפֶּסַח (leaven kept through Passover) | 1 | 2 |
| query | leaven_benefit_scope | הֲנָאָה (whether benefit from leaven is banned on Passover) | 1 | 1 |
| query | leaven_beside_scope | לא תשחט על חמץ (you shall not slaughter over leaven — anyone's) | 1 | 1 |
| query | leaven_duty | בּוֹדְקִין אֶת הֶחָמֵץ (the leaven is searched for) | 1 | 2 |
| query | leaven_full_liability | חָמֵץ דָּגָן גָּמוּר (liability for full fledged leavened bread) | 1 | 1 |
| query | leaven_liability_scope | שְׁיָרֶיהָ חָמֵץ (the leavened remainder) | 1 | 1 |
| query | leaven_measure | שְׂאֹר בְּכַזַּיִת (leaven agent at an olive's bulk — the measure question) | 1 | 1 |
| query | leaven_mixture_liability | עֵרוּבוֹ (liability for a leaven admixture) | 1 | 1 |
| query | leaven_penalty | הָאוֹכֵל חָמֵץ בְּפֶסַח (one who eats leaven on Passover) | 1 | 1 |
| query | leaven_two_words_reason | שְׂאֹר וְחָמֵץ (why the verse writes both leaven and leavened bread) | 1 | 1 |
| query | leaven_zone_scope | בְּכֹל גְּבֻלֶךָ (where the leaven bans reach beyond the house) | 1 | 1 |
| query | leavened_by_other_substance | מַחְמֶצֶת (dough leavened by another substance) | 1 | 1 |
| query | leavened_terumah_passover_deliberate | תְּרוּמַת חָמֵץ בְּפֶסַח בְּמֵזִיד (leavened terumah on Passover deliberately — round 45,… | 1 | 1 |
| query | leavened_terumah_passover_in_error | תְּרוּמַת חָמֵץ בְּפֶסַח בְּשׁוֹגֵג (leavened terumah on Passover in error — round 45, th… | 1 | 1 |
| query | leftover_burn_day | עַד־בֹּקֶר עַד־בֹּקֶר (when the leftover burns) | 1 | 1 |
| query | leftover_excision | מה להלן נותר אף כאן נותר (as there the leftover, so here the leftover) | 1 | 1 |
| query | leftover_lash_reason | נִתָּק לַעֲשֵׂה (why leaving over draws no lashes) | 1 | 1 |
| query | leftover_pesach_fate | מוֹתַר הַפֶּסַח (what becomes of the unoffered paschal animal) | 1 | 1 |
| query | lemor_frame | לֵאמֹר (the saying frame read as a prohibition marker) | 1 | 1 |
| query | lender_stumbling_block | Lender stumbling block — a query row of the holy shall you be docket (round 44; the Hebre… | 1 | 1 |
| query | leper_birds_any_amount | צפרי מצורע (the leper's birds) | 1 | 1 |
| query | leper_days_nazir_count | ימי הסגרו של מצורע עולין (the quarantine days count) | 1 | 1 |
| query | leper_four_species_withhold | ארבעה שבמצורע מעכבין (the leper's four withhold) | 1 | 1 |
| query | leper_offering_by_vower | קרבנו של מצורע זה עלי (this leper's offering is on me) | 1 | 1 |
| query | leper_purity_blood | דם טהרה של מצורעת (the leprous woman's purity blood) | 1 | 1 |
| query | leprosy_override | בשר ואף על פי שיש שם בהרת ("flesh" — even though a bright spot is there) | 1 | 1 |
| query | lesser_courts_appointer | מַעֲמִידִין (who appoints the lesser courts) | 1 | 1 |
| query | levi_kahal_exclusion | כל שיש לו אחוזה איקרי קהל וכל שאין לו אחוזה לא איקרי קהל (whoever has a holding is called… | 1 | 1 |
| query | levirate_name_meaning | נאמר כאן יקום על שם אחיו ונאמר להלן על שם אחיהם יקראו בנחלתם ("he shall arise on the name… | 1 | 1 |
| query | levirate_tie | זוֹקֵק אֶת אֵשֶׁת אָחִיו (binds his brother's wife — the tie question) | 1 | 1 |
| query | levite_city_field_to_pasture | אֵין עוֹשִׂים שָׂדֶה מִגְרָשׁ (no field is made pasture — round 46, the Behar-Bechukotai … | 1 | 1 |
| query | levite_firstborn_swap | נאמר כסף לדורות ונאמר שה לדורות (silver said for the generations, seh said for the genera… | 1 | 1 |
| query | levites_language | קוֹל קוֹל מִמֹּשֶׁה (the Levites' holy tongue from Moses' voice at Sinai) | 1 | 1 |
| query | life_override_source | פִּקּוּחַ נֶפֶשׁ דּוֹחֶה שַׁבָּת (from where does saving a life override Shabbat) | 1 | 1 |
| query | lifetime_gift_deeds | אב שנתן אגטין לבניו בחייו ושיגר זה מעל זה (a father who gave deeds to his sons in his lif… | 1 | 1 |
| query | lintel_quarantine_station | עומד על פתח הבית ומסגיר (stands at the door and shuts) | 1 | 1 |
| query | lips_covenant | ברית כרותה לשפתים (a covenant is cut to the lips) | 1 | 1 |
| query | litigant_ex_parte | לֹא תִשָּׂא שֵׁמַע שָׁוְא (hearing one litigant before the other arrives) | 1 | 1 |
| query | living_greater_than_dead | מרובה טומאת החיים (greater is the living's impurity) | 1 | 1 |
| query | loaf_consecration | קָדַשׁ הַלֶּחֶם (when the accompanying loaves become consecrated) | 1 | 4 |
| query | lobe_attachment | הָאֵצְבַּע וְהַכָּבֵד (the lobe's attachments) | 1 | 1 |
| query | locust_blessing | על הגובאי אומר שהכל (on the locust one says the shehakol blessing) | 1 | 1 |
| query | lodging_loyalty | אל המקום אשר היה שם אהלה בתחלה ("to the place where his tent had been at first") | 1 | 1 |
| query | log_and_asham_waved | לג שמן של מצורע ואשמו (the leper's log and his asham) | 1 | 1 |
| query | log_per_minchah_dispute | למנחה ולג שמן (for a minchah and a log of oil) | 1 | 1 |
| query | lost_object_in_cemetery | אֲבֵדָה בְּבֵית הַקְּבָרוֹת (a lost object in the cemetery — round 45, the Emor docket) | 1 | 1 |
| query | lot_names_exception | כל שמות האמורים בלוט חול חוץ מזה שהוא קדש (all the Names said in the Lot passage are prof… | 1 | 1 |
| query | love_fear_worship | והא המן מיראה הוה נעבד (but Haman was worshiped from fear) | 1 | 1 |
| query | lulav_in_provinces | לוּלָב נִטָּל בַּמְּדִינָה (the lulav taken in the provinces — round 45, the Emor docket) | 1 | 1 |
| query | lulav_leaves_split_or_spread | נִפְרְצוּ עָלָיו נִפְרְדוּ עָלָיו (its leaves split or spread apart — the lulav — round 4… | 1 | 1 |
| query | lulav_seven_days_when | לוּלָב שִׁבְעָה כֵּיצַד (lulav seven days — when — round 45, the Emor docket) | 1 | 1 |
| query | maaser_behemah_bought_or_gifted | הַלָּקוּחַ אוֹ שֶׁנִּתַּן לוֹ מַתָּנָה פָּטוּר (the bought or the gifted is exempt — roun… | 1 | 1 |
| query | maaser_behemah_eleventh_rule | כָּל שֶׁלֹּא נֶעֱקַר שֵׁם עֲשִׂירִי מִמֶּנּוּ (wherever the name tenth was not uprooted f… | 1 | 1 |
| query | maaser_behemah_eleventh_status | וְאַחַד עָשָׂר קָרֵב שְׁלָמִים (and the eleventh is offered a peace offering — round 47, … | 1 | 1 |
| query | maaser_behemah_error_ninth_tenth_eleventh | שְׁלָשְׁתָּן מְקֻדָּשִׁין (all three are sanctified — round 47, the topic routed docket s… | 1 | 1 |
| query | maaser_behemah_excluded_kinds | חוּץ מִן הַכִּלְאַיִם וְהַטְּרֵפָה (except the mixed kinds and the torn — round 47, the t… | 1 | 1 |
| query | maaser_behemah_joining_distance | שִׁשָּׁה עָשָׂר מִיל (sixteen mil — round 47, the topic routed docket supplement) | 1 | 1 |
| query | maaser_behemah_jordan_divides | הַיַּרְדֵּן מַפְסִיק (the Jordan divides — round 47, the topic routed docket supplement) | 1 | 1 |
| query | maaser_behemah_new_year | בְּאֶחָד בֶּאֱלוּל רֹאשׁ הַשָּׁנָה לְמַעְשַׂר בְּהֵמָה (the first of Elul is the new year… | 1 | 1 |
| query | maaser_behemah_orphan_definition | אֵיזֶהוּ יָתוֹם (what is an orphan — round 47, the topic routed docket supplement) | 1 | 1 |
| query | maaser_behemah_partners_surcharge | שֶׁחַיָּבִין בַּקָּלְבּוֹן פְּטוּרִין מִמַּעְשַׂר בְּהֵמָה (liable to the surcharge, exem… | 1 | 1 |
| query | maaser_behemah_season_office | הִגִּיעַ הַגֹּרֶן לֹא יִשְׁחֹט (the season arrived — he may not slaughter — round 47, the… | 1 | 1 |
| query | maaser_behemah_threshing_seasons | שָׁלשׁ גְּרָנוֹת לְמַעְשַׂר בְּהֵמָה (three threshing seasons for the animal tithe — roun… | 1 | 1 |
| query | maaser_behemah_two_out_as_one | יָצְאוּ שְׁנַיִם כְּאֶחָד (two came out as one — round 47, the topic routed docket supple… | 1 | 1 |
| query | maaser_behemah_year_boundary | כָּל הַנּוֹלָדִים מֵאֶחָד בְּתִשְׁרֵי (all born from the first of Tishrei — round 47, the… | 1 | 1 |
| query | maaser_cattle_on_flock | וְאֵינָן מִתְעַשְּׂרִים מִזֶּה עַל זֶה (and they are not tithed one on the other — round … | 1 | 1 |
| query | maaser_counted_lying_or_standing | שֶׁמְּנָאָם רְבוּצִים אוֹ עוֹמְדִים (he counted them lying or standing — round 46, the Be… | 1 | 1 |
| query | maaser_new_on_old | בֶּחָדָשׁ וּבַיָּשָׁן (the new and the old — round 46, the Behar-Bechukotai docket) | 1 | 1 |
| query | maaser_ninth_called_tenth | וְקָרָא לַתְּשִׁיעִי עֲשִׂירִי (and he called the ninth tenth — round 46, the Behar-Bechu… | 1 | 1 |
| query | maaser_sheep_on_goats | בַּכְּבָשִׂים וּבָעִזִּים וּמִתְעַשְּׂרִין (sheep and goats — tithed together — round 46,… | 1 | 1 |
| query | maaser_took_ten_of_hundred | הָיָה לוֹ מֵאָה וְנָטַל עֲשָׂרָה (he had a hundred and took ten — round 46, the Behar-Bec… | 1 | 1 |
| query | machar_parse | מָחָר (fight tomorrow or stand tomorrow — undecided) | 1 | 1 |
| query | maiden_virgin_definition | אין בתולה אלא נערה ("virgin" means only a maiden) | 1 | 1 |
| query | maidservant_asham_in_table | Maidservant asham in table — a query row of the holy shall you be docket (round 44; the H… | 1 | 1 |
| query | maidservant_exit_money | אֵין כָּסֶף (what the without money exit clause seeds) | 1 | 1 |
| query | mamzer_grandson_effect | מַמְזֵר פּוֹסֵל וּמַאֲכִיל (the mamzer disqualifies and feeds — round 45, the Emor docket) | 1 | 1 |
| query | man_pays_for_injury | נֶזֶק צַעַר רִפּוּי שֶׁבֶת וּבֹשֶׁת (damage, pain, healing, idleness, and shame — round 4… | 1 | 1 |
| query | manna_jar_location | אתיא שמה שמה ואתיא דורות דורות (derived there there and generations generations) | 1 | 1 |
| query | many_garmented_priest_rules | מְרֻבֶּה בְגָדִים (the many garmented high priest — his rules — round 45, the Emor docket) | 1 | 1 |
| query | marital_affliction_token | אם תענה את בנתי ("if you afflict my daughters") | 1 | 1 |
| query | marks_two_that_are_four | מראות נגעים שנים שהם ארבעה (mark shades: two that are four) | 1 | 1 |
| query | marrying_raped_womans_kin | Marrying raped womans kin — a query row of the the levirate docket (round 44; the Hebrew … | 1 | 1 |
| query | matza_after_temple | בָּעֶרֶב תֹּאכְלוּ מַצֹּת (whether matza binds with no Temple standing) | 1 | 1 |
| query | matza_dwellings_scope | מוֹשָׁב (the dwellings term — everywhere and past the Temple) | 1 | 1 |
| query | matza_first_fruits | בְּכָל מוֹשְׁבֹתֵיכֶם (first fruits wheat excluded from the obligation) | 1 | 1 |
| query | matza_first_night | בָּעֶרֶב תֹּאכְלוּ מַצֹּת (the first night's obligation and its era grade) | 1 | 1 |
| query | matza_guard_stage | לְתִיתָא מִצְוָה (guarding starts at the grain — soaking is a duty) | 1 | 1 |
| query | matza_guarded | וּשְׁמַרְתֶּם אֶת הַמַּצּוֹת (guarded for its sake — the offering loaves excluded) | 1 | 1 |
| query | matza_impure_far_traveled | טָמֵא וְדֶרֶךְ רְחוֹקָה (matza duty of the impure and the far traveled) | 1 | 1 |
| query | matza_impure_traveler | טָמֵא וְדֶרֶךְ רְחוֹקָה (the lamb barred still owe matza and herbs) | 1 | 1 |
| query | matza_post_temple | בַּעֲשֵׂה חָדָשׁ (the post-Temple obligation's two recorded routes) | 1 | 1 |
| query | matza_seven_days | שֵׁשֶׁת יָמִים (the six days optional — the singled seventh rule) | 1 | 1 |
| query | matzah_species | יוֹצֵא בָהֶן יְדֵי חוֹבָתוֹ (the species that discharge the duty) | 1 | 1 |
| query | meal_count | שָׁלֹשׁ סְעוּדוֹת (how many Shabbat meals) | 1 | 1 |
| query | meal_offering_inclusion | לכל מנחתם לרבות מנחת עומר ומנחת הקנאות (every meal offering — including the omer and the … | 1 | 1 |
| query | meal_offering_requires_crushed | Meal offering requires crushed — a query row of the Terumah exam (2026-09-01; the stub cl… | 1 | 1 |
| query | meat_left_city | יָצָא חוּץ לִירוּשָׁלַיִם (consecrated meat carried out of Jerusalem) | 1 | 2 |
| query | meat_milk | בְּשַׂר בְּהֵמָה טְהוֹרָה בַּחֲלֵב (the meat in milk species matrix) | 1 | 3 |
| query | menorah_validity | Menorah validity — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-… | 1 | 3 |
| query | meroach_ashekh_definition | מְרוֹחַ אָשֶׁךְ הָאָמוּר בַּתּוֹרָה (the crushed testicle blemish of the Torah — defined … | 1 | 1 |
| query | meshukkadim_parse | מְשֻׁקָּדִים (which noun the almond work modifies — undecided) | 1 | 1 |
| query | middle_bar | בנס היה עומד (by miracle it stood) | 1 | 1 |
| query | mikra_masoret_scope | יֵשׁ אֵם לַמִּקְרָא / לַמָּסוֹרֶת (read form vs written skeleton authority — the dispute'… | 1 | 1 |
| query | milah_day_table | נמול לשמונה לתשעה (circumcised at eight, at nine) | 1 | 1 |
| query | milah_daylight_gate | עד שתנץ החמה (until the sun rises) | 1 | 1 |
| query | milluim_loaf_kinds | לַחְמֵי הַמִּלּוּאִים (the installation ram's bread kinds) | 1 | 1 |
| query | minchah_omission_validity | לֹא יָצַק לֹא בָלַל (the omissions and validity) | 1 | 1 |
| query | minor_claim_oath | כִּי־יִתֵּן אִישׁ (a court oath on a minor's claim) | 1 | 1 |
| query | miracle_blessing_source | בָּרוּךְ ה׳ אֲשֶׁר הִצִּיל (the miracle blessing from Yitro's own words) | 1 | 1 |
| query | miracle_reliance_ban | אל יעמוד אדם במקום סכנה לומר שעושין לו נס (let a man never stand in a place of danger say… | 1 | 1 |
| query | miscarriage_form_rule | יצירה יצירה (forming forming — the verbal analogy on the forming verb) | 1 | 1 |
| query | miscarried_forms_grid | המפלת כמין (the one who miscarries a form) | 1 | 1 |
| query | missed_first_night_meal | מִי שֶׁלֹּא אָכַל לֵילֵי יוֹם טוֹב הָרִאשׁוֹן (one who did not eat on the first festival … | 1 | 1 |
| query | missed_prayer_makeup | טעה ולא התפלל מנחה מתפלל ערבית שתים (one who erred and did not pray the afternoon prays t… | 1 | 1 |
| query | misuse_liability | הַשּׁוֹלֵחַ יָד בְּפִקָּדוֹן (misuse of the deposit) | 1 | 1 |
| query | mitzvah_object_orientation | Mitzvah object orientation — a query row of the Terumah exam (2026-09-01; the stub cleare… | 1 | 2 |
| query | mixture_rule | אִם יֵשׁ בָּהֶן בְּנוֹתֵן טַעַם (mixed cooking of stringent and lenient meat) | 1 | 1 |
| query | molech_partial_acts | Molech partial acts — a query row of the the court's death penalties docket (round 44; th… | 1 | 1 |
| query | molech_verse_aramean_rendering | Molech verse aramean rendering — a query row of the the court's death penalties docket (r… | 1 | 1 |
| query | monetary_and_capital_inquiry | בִּדְרִישָׁה וּבַחֲקִירָה (by inquiry and examination — monetary and capital — round 45, … | 1 | 1 |
| query | monetary_majority | אַחֲרֵי רַבִּים (whether monetary verdicts follow a bare majority) | 1 | 1 |
| query | monetary_trial_times | בַּיּוֹם וּבַלַּיְלָה (when monetary trials open and conclude) | 1 | 2 |
| query | money_betrothal_source | גמר קיחה קיחה משדה עפרון (taking taking is derived from the field of Ephron) | 1 | 1 |
| query | month_add_vs_sanctify | כָּזֶה רְאֵה וְקַדֵּשׁ (the month added at need, sanctified only by sight) | 1 | 1 |
| query | month_sanctification | מְקֻדָּשׁ מְקֻדָּשׁ (sanctified, sanctified — the procedure question) | 1 | 1 |
| query | month_witness | כְּשֵׁרִין לְעֵדוּת הַחֹדֶשׁ (valid for month testimony) | 1 | 1 |
| query | moon_diagram_warrant | דמות צורות לבנה היו לו לרבן גמליאל בטבלא ובכותל (Rabban Gamliel had moon form diagrams on… | 1 | 1 |
| query | moon_not_seen_in_its_time | שֶׁלֹּא נִרְאָה בִזְמַנּוֹ (not seen in its time — the moon — round 45, the Emor docket) | 1 | 1 |
| query | moses_stone_station | וַיִּקְחוּ אֶבֶן וַיָּשִׂימוּ תַחְתָּיו (the stone Moses sat on — a blessing station in t… | 1 | 1 |
| query | moses_three_reasonings | שְׁלֹשָׁה דְּבָרִים עָשָׂה מֹשֶׁה מִדַּעְתּוֹ (the three things Moses reasoned himself — … | 1 | 1 |
| query | mother_double_count | Mother double count — a query row of the the court's death penalties docket (round 44; th… | 1 | 1 |
| query | mother_in_law_name_count | Mother in law name count — a query row of the the court's death penalties docket (round 4… | 1 | 1 |
| query | mother_to_groom_daughter_to_bride | הָאֵם לֶחָתָן וְהַבַּת לַכַּלָּה (the mother to the groom and the daughter to the bride —… | 1 | 1 |
| query | mourning_duration | ויעש לאביו אבל שבעת ימים ("he made for his father a mourning of seven days") | 1 | 1 |
| query | muktzeh_source | מוּקְצֶה (set aside — its source and its warning) | 1 | 1 |
| query | murder_overrides | מֵעִם מִזְבְּחִי (what a murder trial overrides) | 1 | 1 |
| query | murderer_at_altar | מֵעִם מִזְבְּחִי (taken from the altar to die — or from atop it to save) | 1 | 1 |
| query | nakedness_bars_shema | וערות אביהם לא ראו ("and their father's nakedness they did not see") | 1 | 1 |
| query | name_blessing_site | בְּכׇל הַמָּקוֹם אֲשֶׁר אַזְכִּיר אֶת שְׁמִי (where the explicit Name is spoken in the bl… | 1 | 1 |
| query | name_compounds | הַלְלוּיָהּ כֵּסְיָהּ יְדִידְיָהּ (which compound words carry the divine Name) | 1 | 1 |
| query | name_suffix_letters | הַטָּפֵל לַשֵּׁם (prefix and suffix letters around the Name — erasable or sanctified) | 1 | 1 |
| query | nazir_wine_measure | עד שישתה רביעית יין (until he drinks a quarter log of wine) | 1 | 1 |
| query | neder_opening_by_brother_live_with_you | וְחֵי אָחִיךָ עִמָּךְ (that your brother live with you — the vow's opening — round 46, th… | 1 | 1 |
| query | new_grain_after_omer | הֻתַּר הֶחָדָשׁ מִיָּד (the new grain permitted immediately — round 45, the Emor docket) | 1 | 1 |
| query | new_moon_witness_cannot_walk | מִי שֶׁרָאָה אֶת הַחֹדֶשׁ וְאֵינוֹ יָכוֹל לְהַלֵּךְ (one who saw the new moon and cannot … | 1 | 1 |
| query | nicanor_station_shared | מטהרין את המצורעים (they purify the lepers) | 1 | 1 |
| query | nightfall_license | עִם חֲשֵׁכָה (work that runs by itself started before dark) | 1 | 1 |
| query | nine_grade_order | הָרִאשׁוֹן שֶׁבָּרִאשׁוֹן (the first of the first — the nine grades — round 45, the Emor … | 1 | 1 |
| query | ninth_av_computation | הוּקַם הַמִּשְׁכָּן (the Ninth of Av computed from the erection date) | 1 | 1 |
| query | no_is_oath | לאו שבועה הן שבועה ("no" is an oath, and "yes" is an oath) | 1 | 1 |
| query | noahide_bound_by | מֻזְהָר ("warned" (bound) — is a Noahide bound by this law) | 1 | 1 |
| query | noahide_laws_census | שֶׁבַע מִצְוֹת (the seven commandments — the census question) | 1 | 1 |
| query | noahide_peace_offerings | והבל הביא גם הוא מבכרות צאנו ומחלבהן ("and Abel brought, he too, of the firstborn of his … | 1 | 1 |
| query | nose_corpse_law | לענין חיותא דכולי עלמא באפיה הוא (for the matter of life, all agree — it is in the nostri… | 1 | 1 |
| query | nose_firstborn_law | כל אשר נשמת רוח חיים באפיו ("all in whose nostrils was the breath of the spirit of life") | 1 | 1 |
| query | notar_tumah_liability | נוֹתָר וְטָמֵא (liability for leftover and impure eating on an item) | 1 | 2 |
| query | notarikon_license | אב המון ("father of a multitude") | 1 | 1 |
| query | nullified_nazirite_shelamim | הֵפֵר לָהּ בַּעְלָהּ (the nullified nazirite's peace offering) | 1 | 1 |
| query | oath_by_substitute_names | Oath by substitute names — a query row of the holy shall you be docket (round 44; the Heb… | 1 | 1 |
| query | oath_by_the_name | ואשביעך בה׳ אלהי השמים ("and I will make you swear by the LORD, God of heaven") | 1 | 1 |
| query | oath_clause_assignment | שוא ואזהרתיה מהכא לא תשא את שם ה׳ אלהיך לשוא (vain — and its warning is from here, "you s… | 1 | 1 |
| query | oath_default | נִשְׁבָּעִין וְלֹא מְשַׁלְּמִין (the Torah oath default) | 1 | 1 |
| query | oath_god_word_ambiguity | אלהי כסף ואלהי זהב ("gods of silver and gods of gold") | 1 | 1 |
| query | oath_on_claim_of | אֵין נִשְׁבָּעִין עַל טַעֲנַת (whose claim grounds an oath) | 1 | 1 |
| query | oath_subject_scope | כֶּסֶף אוֹ־כֵלִים (what property the keeper's oath covers) | 1 | 1 |
| query | oath_suspect_accessory | לֹא תַנְאִיף (the accessory read into the adultery ban) | 1 | 1 |
| query | oath_understanding | עַל דַּעַת בֵּית דִּין (on whose understanding the oath is administered) | 1 | 1 |
| query | odd_court_scope | נוֹטֶה (which case classes the odd court rule governs) | 1 | 1 |
| query | offering_count | Offering count — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) | 1 | 4 |
| query | offering_inheritance | חַטָּאת שֶׁמֵּת בְּעָלֶיהָ (the dead owner's designated offering) | 1 | 1 |
| query | offering_monies_conversion | מוֹתַר דָּמִים (offering monies across tiers) | 1 | 1 |
| query | offering_valid | מְחֻסַּר אֵבֶר… אָסוּר לִבְנֵי נֹחַ (the offering fitness question) | 1 | 2 |
| query | offering_validity | פָּסוּל / כָּשֵׁר (invalid or valid — the chapter-5 frame) | 1 | 4 |
| query | offering_vessel_source | וישלח אברהם את ידו ויקח את המאכלת ("and Abraham stretched out his hand and took the knife… | 1 | 1 |
| query | officer_census | שָׂרֵי אֲלָפִים (the wilderness officer count computed from the verse's tiers) | 1 | 1 |
| query | offspring_payment_recipient | בַּעַל הָאִשָּׁה (who receives the miscarried offspring payment) | 1 | 1 |
| query | oil_acceptable | Oil acceptable — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) | 1 | 3 |
| query | oil_grade_order | Oil grade order — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-0… | 1 | 1 |
| query | oil_on_blood_place | על מקום דם האשם (on the place of the asham's blood) | 1 | 1 |
| query | old_sukkah | סֻכָּה יְשָׁנָה (an old sukkah — round 45, the Emor docket) | 1 | 1 |
| query | olive_jar_piercing | חבית של זיתים מגלגלים (a jar of pickled olives) | 1 | 1 |
| query | olive_pressing_method | כוֹתֵשׁ וְנוֹתֵן לְתוֹךְ הַסַּל (crushes and puts into the basket — the pressing method —… | 1 | 1 |
| query | omer_minchah_oil_frankincense | מִנְחַת הָעֹמֶר (the omer's grain offering — oil and frankincense — round 45, the Emor do… | 1 | 1 |
| query | omer_minchah_waving_presenting | טְעוּנוֹת תְּנוּפָה וְהַגָּשָׁה (requiring waving and presenting — the omer's grain offer… | 1 | 1 |
| query | omer_parch_device | אָבִיב קָלוּי בָּאֵשׁ (the omer's parching device) | 1 | 1 |
| query | omer_sieve_count | הָעֹמֶר הָיָה מְנֻפֶּה בִּשְׁלשׁ עֶשְׂרֵה נָפָה (the omer sifted through thirteen sieves … | 1 | 1 |
| query | onaah_asking_price_without_buying | בְּכַמָּה חֵפֶץ זֶה (how much is this thing — with no wish to buy — round 46, the Behar-B… | 1 | 1 |
| query | onaah_measure | הָאוֹנָאָה אַרְבָּעָה כֶסֶף (overreaching is four silver — the measure — round 46, the Be… | 1 | 1 |
| query | onaah_r_tarfon_at_lod | הוֹרָה רַבִּי טַרְפוֹן בְּלוֹד (R. Tarfon ruled at Lod — round 46, the Behar-Bechukotai d… | 1 | 1 |
| query | onaah_reminding_penitent | זְכֹר מַעֲשֶׂיךָ הָרִאשׁוֹנִים (remember your former deeds — to a penitent — round 46, th… | 1 | 1 |
| query | onaah_return_window | עַד כְּדֵי שֶׁיַּרְאֶה לְתַגָּר (until he can show it to a merchant — round 46, the Behar… | 1 | 1 |
| query | onaah_slaves_documents_land_hekdesh | אֵלּוּ דְבָרִים שֶׁאֵין לָהֶם אוֹנָאָה (these things have no overreaching — round 46, the… | 1 | 1 |
| query | onah_schedule | הָעוֹנָה הָאֲמוּרָה בַתּוֹרָה (the season stated in the Torah) | 1 | 1 |
| query | onan_act_source | ושחת ארצה ("and he destroyed on the ground") | 1 | 1 |
| query | once_tokens | אחת כפרה אחת מכפר (once — one atonement it atones) | 1 | 1 |
| query | one_day_boundary_oto_veet_beno | הַיּוֹם הוֹלֵךְ אַחַר הַלָּיְלָה (the day follows the night — the one day boundary — roun… | 1 | 1 |
| query | one_furrow_ban_count | One furrow ban count — a query row of the holy shall you be docket (round 44; the Hebrew … | 1 | 1 |
| query | one_lamb_nation | קְהַל עֲדַת יִשְׂרָאֵל (the whole nation fulfilling with one lamb) | 1 | 1 |
| query | one_lapse_unification | הכתוב עשאן כולן עבודה אחת (the verse made them all one service) | 1 | 1 |
| query | one_offering_many_births | קרבן אחד על נגעים הרבה (one offering for many) | 1 | 1 |
| query | onen_mechusar_kippurim_terumah | הָאוֹנֵן וּמְחֻסַּר כִּפּוּרִים (the onen and the one lacking atonement — terumah or kode… | 1 | 1 |
| query | onen_pesach_evening | אונן טובל ואוכל את פסחו לערב (the acute mourner immerses and eats his pesach at evening) | 1 | 1 |
| query | onen_priest_split | כהן גדול מקריב אונן ולא אוכל (the high priest offers as an acute mourner and does not eat) | 1 | 1 |
| query | only_adar_intercalated | אֵין מְעַבְּרִין אֶלָּא אֲדָר (only Adar is intercalated — this one is Nisan and no other) | 1 | 1 |
| query | onyx_boundary | אבני שהם הפסיק הענין (onyx stones — the matter breaks) | 1 | 1 |
| query | operand_order_law | ובאת אל התבה אתה ובניך… צא מן התבה אתה ואשתך ("and you shall come into the ark, you and y… | 1 | 1 |
| query | oracle_access | Oracle access — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-05) | 1 | 4 |
| query | orlah_kilayim_combination | Orlah kilayim combination — a query row of the the poor gifts docket (round 44; the Hebre… | 1 | 1 |
| query | orlah_lashes_on_juice | Orlah lashes on juice — a query row of the the poor gifts docket (round 44; the Hebrew of… | 1 | 1 |
| query | orphan_groom_order | שוכרין לו בית ומציעין לו מטה… ואחר כך משיאין לו אשה (they rent him a house and arrange hi… | 1 | 1 |
| query | oto_veet_beno_common_outside | אוֹתוֹ וְאֶת בְּנוֹ חֻלִּין בַּחוּץ (it and its young — common animals outside — round 45… | 1 | 1 |
| query | oto_veet_beno_consecrated_outside | אוֹתוֹ וְאֶת בְּנוֹ קָדָשִׁים בַּחוּץ (it and its young — consecrated animals outside — r… | 1 | 1 |
| query | outside_slaughter_source | ויבן נח מזבח לה׳ ("and Noah built an altar to the LORD") | 1 | 1 |
| query | owner_with | בְּעָלָיו עִמּוֹ (the owner with him exemption) | 1 | 2 |
| query | ox_at_sinai | שׁוֹר שֶׁל סִינַי (the bench an ox at Mount Sinai would have faced) | 1 | 1 |
| query | ox_death_liability | אֵינוֹ חַיָּב מִיתָה (not liable to death — the ox question) | 1 | 2 |
| query | ox_or_donkey_scope | Ox or donkey scope — a query row of the holy shall you be docket (round 44; the Hebrew of… | 1 | 1 |
| query | ox_pays_for_injury | שׁוֹר אֵינוֹ מְשַׁלֵּם אֶלָּא נֶזֶק (the ox pays only damage — round 45, the Emor docket) | 1 | 1 |
| query | ox_shamed_vs_man_shamed | שׁוֹרוֹ שֶׁבִּיֵּשׁ פָּטוּר (his ox that shamed — exempt; he who shamed — liable — round … | 1 | 1 |
| query | ox_stoning_class | שׁוֹר הַנִּסְקָל כְּדִינֵי מָמוֹנוֹת (which capital law protections the stoned ox keeps) | 1 | 1 |
| query | ox_token_census | שׁוֹר שׁוֹר שִׁבְעָה (the seven ox tokens and their inclusions) | 1 | 1 |
| query | ox_trial_size | שׁוֹר הַנִּסְקָל בְּעֶשְׂרִים וּשְׁלֹשָׁה (the stoned ox by twenty three) | 1 | 1 |
| query | ox_wounded_parents_vs_man | שׁוֹרוֹ שֶׁחָבַל בְּאָבִיו וְאִמּוֹ (his ox that wounded his father and mother — round 45… | 1 | 1 |
| query | paid_keeper_standard | הייתי ביום אכלני חרב וקרח בלילה ("by day the heat consumed me, and the frost by night") | 1 | 1 |
| query | paired_components | מְעַכְּבוֹת זוֹ אֶת זוֹ (paired offering components preventing each other) | 1 | 1 |
| query | pan_sounding_ring | והיום היה לה ניאשתיק (and today it had a sounding ring) | 1 | 1 |
| query | pan_vow_substitution | מַחֲבַת וּמַרְחֶשֶׁת (discharging a pan vow with the other vessel) | 1 | 1 |
| query | parent_curser_substitute_names | הַמְקַלֵּל אָבִיו וְאִמּוֹ בְּכֻלָּן (one who curses his parents with the substitutes — r… | 1 | 1 |
| query | parent_curser_vs_striker_after_death | הַמְקַלֵּל לְאַחַר מִיתָה חַיָּב (the parent curser after death liable — curser vs strike… | 1 | 1 |
| query | parent_curser_warning | אזהרה מניין (the warning — from where) | 1 | 1 |
| query | parent_striker | אֵינוֹ חַיָּב עַד שֶׁיַּעֲשֶׂה בָהֶן חַבּוּרָה (not liable until he makes a wound) | 1 | 1 |
| query | parent_striker_element | מַכֵּה אָבִיו (what act makes the parent striker liable) | 1 | 1 |
| query | parent_striker_liability | הַמַּכֶּה אָבִיו וְאִמּוֹ (the striker of his father and mother — liability — round 45, t… | 1 | 1 |
| query | parent_vs_shabbat | כִּבּוּד אָב וָאֵם (the parent's command against the Shabbat keeping) | 1 | 1 |
| query | partial_admission | מִקְצָת הַטַּעֲנָה (partial admission of the claim) | 1 | 2 |
| query | parting_from_dead | ואתה תבוא אל אבתיך בשלום ("and you shall come to your fathers in peace") | 1 | 1 |
| query | paschal_dusk | מְשַׁלְשְׁלִין אֶת הַפֶּסַח (lowering the paschal lamb into the oven at dusk) | 1 | 1 |
| query | passover_torah_reading | בְּפֶסַח קוֹרִין בְּפָרָשַׁת מוֹעֲדוֹת (on Passover they read the festivals section — rou… | 1 | 1 |
| query | paternal_brotherhood | אתיא אחוה אחוה מבני יעקב (brotherhood brotherhood is derived from the sons of Jacob) | 1 | 1 |
| query | peah_tithe_implication | Peah tithe implication — a query row of the the poor gifts docket (round 44; the Hebrew o… | 1 | 1 |
| query | permitted_hatred | שׂנַאֲךָ (the lone witness may hate — the unloading verse's reading) | 1 | 1 |
| query | perpetual_fire_source | לא תהא אלא בראשו של מזבח החיצון (only on the head of the outer altar) | 1 | 1 |
| query | pesach_hallel_at_eating | הַשִּׁיר יִהְיֶה לָכֶם (song over the eaten lamb) | 1 | 1 |
| query | pesach_hu_assignments | זֶבַח־פֶּסַח הוּא (the for its name machinery's verse map) | 1 | 1 |
| query | pesach_shabbat_override | דּוֹחִין אֶת הַשַּׁבָּת (which Paschal services override Shabbat) | 1 | 2 |
| query | pesach_slaughter_order | בֵּין הָעַרְבַּיִם (where the paschal lamb falls in the day's offerings) | 1 | 1 |
| query | pesach_slaughter_with_leaven | הַשּׁוֹחֵט אֶת הַפֶּסַח עַל הֶחָמֵץ (slaughtering the Passover over leaven) | 1 | 1 |
| query | pierced_exit | הַנִּרְצָע (the pierced one) | 1 | 1 |
| query | piggul_liability | פִּגּוּל (liability for the rejected offering prohibition) | 1 | 3 |
| query | pilgrimage_protection | ולא יחמד איש את ארצך (no man shall covet your land when you go up) | 1 | 1 |
| query | pit_carcass_duty | וְהַמֵּת יִהְיֶה־לּוֹ (who raises the carcass from the pit) | 1 | 1 |
| query | pit_death_liability | הַחוֹפֵר בּוֹר (the pit digger — the death liability question) | 1 | 2 |
| query | pit_ownership | בּוֹר שֶׁל שְׁנֵי שֻׁתָּפִין (a pit of two partners) | 1 | 1 |
| query | pit_victim | נָפַל לְתוֹכוֹ שׁוֹר (an ox fell into it — the victim question) | 1 | 2 |
| query | plague_census | עֶשֶׂר מַכּוֹת (ten plagues — the census question) | 1 | 1 |
| query | plate_ordeal_use | לרצון ולא לפורענות (for acceptance and not for calamity) | 1 | 1 |
| query | plate_state_machine | בנשבר הציץ דכולי עלמא לא פליגי (with the plate broken, none dispute) | 1 | 1 |
| query | plotting_penalty | מְעִידִין אָנוּ בְאִישׁ פְּלוֹנִי (we testify against so and so — the plotting penalty) | 1 | 2 |
| query | plotting_timing | עַד שֶׁיִּגָּמֵר הַדִּין (until the verdict is concluded — the timing question) | 1 | 1 |
| query | plow_harvest_scope | Plow harvest scope — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-0… | 1 | 1 |
| query | poplar_as_willow | הַצַּפְצָפָה (the poplar as a willow — round 45, the Emor docket) | 1 | 1 |
| query | praise_in_presence | מקצת שבחו של אדם אומרים בפניו וכולו שלא בפניו (part of a man's praise is said to his face… | 1 | 1 |
| query | pray_for_fellow_first | כל המבקש רחמים על חבירו והוא צריך לאותו דבר (whoever asks mercy for his fellow while need… | 1 | 1 |
| query | prayer_time_limits | תמיד של שחר קרב והולך עד חצות (the morning daily offering is brought until midday) | 1 | 1 |
| query | pre_tabernacle_service | עַד שֶׁלֹּא הוּקַם הַמִּשְׁכָּן (who served before the tabernacle stood) | 1 | 1 |
| query | pregnancy_recognition | ויהי כמשלש חדשים ("and it came to pass, about three months later") | 1 | 1 |
| query | premourner_exemption | כיון שמוטל עליו לקוברו כמוטל לפניו דמי (since the burial lies upon him, it is as if the d… | 1 | 1 |
| query | preparation_doctrine | וְהֵכִינוּ (which day prepares for which) | 1 | 1 |
| query | preparation_mode | כֵּיצַד צוֹלִין (how is it roasted) | 1 | 2 |
| query | prepare_early | יַשְׁכִּים אָדָם (rising early on the sixth day) | 1 | 1 |
| query | presence_at_study | אָבוֹא אֵלֶיךָ וּבֵרַכְתִּיךָ (the Presence with even one who studies — the clause's seco… | 1 | 1 |
| query | presence_quorum | שְׁכִינָה שְׁרוּיָה בֵינֵיהֶם (the Presence rests among them — the quorum question) | 1 | 1 |
| query | priest_in_cemetery_furrow | כֹּהֵן וְנָזִיר בְּבֵית הַטֻּמְאָה (a priest and a nazirite in the house of impurity — ro… | 1 | 1 |
| query | priest_minchah_eating | מִנְחַת כֹּהֵן (who eats a priestly meal offering) | 1 | 2 |
| query | priest_seed_excluded | הוא כהן ואין זרעו כהן (HE is a priest — and his seed are not priests) | 1 | 1 |
| query | priest_shekel | priest shekel — the row’s question | 1 | 1 |
| query | priestess_defiles_for_dead | בְּנוֹת אַהֲרֹן מִטַּמְּאוֹת (the daughters of Aaron defile — the women exempt from the b… | 1 | 1 |
| query | priests_daughter_brought_slaves_to_israelite | בַת כֹּהֵן שֶׁנִּסֵּת לְיִשְׂרָאֵל (a priest's daughter married to an Israelite — her sla… | 1 | 1 |
| query | priests_daughter_partner_and_zomemim | זוֹמְמֵי בַת כֹּהֵן וּבוֹעֲלָהּ (the priest's daughter's perjured witnesses and her partn… | 1 | 1 |
| query | priests_daughter_son_by_israelite_died | וְשָׁבָה אֶל בֵּית אָבִיהָ (and she returns to her father's house — round 45, the Emor do… | 1 | 1 |
| query | priests_eat_atonement | הכהנים אוכלים ובעלים מתכפרין (the priests eat and the owners are atoned) | 1 | 1 |
| query | priests_return_blessing | ואברכה מברכיך ("and I will bless those who bless you") | 1 | 1 |
| query | priests_terumah_entry_time | מִשָּׁעָה שֶׁהַכֹּהֲנִים נִכְנָסִים לֶאֱכֹל בִּתְרוּמָתָן (from when the priests enter to… | 1 | 1 |
| query | private_altar_priest | בגדי שרת לשרת בקדש (service garments, to serve in the holy place) | 1 | 1 |
| query | private_altar_species | ויקח מכל הבהמה הטהרה ומכל העוף הטהר ("and he took of every clean beast and of every clean… | 1 | 1 |
| query | proclamation_day | הַעֲבָרָה-הַעֲבָרָה (was the camp proclamation passed on Shabbat) | 1 | 1 |
| query | procreation_neglect_grade | כל מי שאין עוסק בפריה ורביה כאילו שופך דמים (whoever does not engage in procreation is as… | 1 | 1 |
| query | product_benefit | קֹדֶשׁ הִיא לָכֶם (benefit from the desecration's product) | 1 | 1 |
| query | product_law_grade | דְּאוֹרָיְתָא אוֹ דְּרַבָּנַן (the product ban's grade — Torah or rabbinic) | 1 | 1 |
| query | product_unwitting | מְחַלְלֶיהָ (the unwitting worker's product) | 1 | 1 |
| query | profane_sabbath_for_moon_testimony | מְחַלְּלִין אֶת הַשַּׁבָּת לְעֵדוּת הַחֹדֶשׁ (profaning the Sabbath for the new moon test… | 1 | 1 |
| query | prosthesis_appearance | רגלים פרט לבעלי קבין (regalim — excluding prosthesis wearers) | 1 | 1 |
| query | public_impurity_scope | טומאה הותרה בציבור (impurity permitted for the public — the lone arm) | 1 | 1 |
| query | purge_venue | בְּמָקוֹם קָדוֹשׁ (where laundering, breaking, scouring happen) | 1 | 1 |
| query | pursuer_court_liability | פָּטוּר… חַיָּב (the pursuer's own court liability after the warning) | 1 | 1 |
| query | pursuer_limb_rule | יָכוֹל לְהַצִּיל בְּאֶחָד מֵאֵבָרָיו (killing a pursuer who could be stopped by a limb) | 1 | 1 |
| query | quarantine_decision_deltas | אין בין מצורע מוסגר למוחלט (between quarantined and decided) | 1 | 1 |
| query | quarter_log_water_leper | רביעית מים למצורע (a quarter log of water for the leper) | 1 | 1 |
| query | ransom_liability | מְשַׁלֵּם כֹּפֶר (pays ransom) | 1 | 1 |
| query | rapist_seducer_fool_effect | הָאוֹנֵס וְהַמְפַתֶּה וְהַשּׁוֹטֶה (the rapist, the seducer, and the fool — their effect … | 1 | 1 |
| query | redemption_lamb | Redemption lamb — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-0… | 1 | 1 |
| query | registration_indispensable | בְּמִכְסַת (whether slaughter for the unregistered merely errs or disqualifies) | 1 | 1 |
| query | relation_liability | לֹא תֵּיהָרֵג ("shall she not be executed?" — the liability frame of 57b:10) | 1 | 1 |
| query | relation_permitted | גִּלּוּי עֲרָיוֹת (forbidden relations — the membership question) | 1 | 5 |
| query | remarriage_wait | להבחין בין זרעו של ראשון לזרעו של שני (to distinguish the first husband's seed from the s… | 1 | 1 |
| query | removal_day | תַּשְׁבִּיתוּ שְּׂאֹר (on which day the remove leaven duty falls) | 1 | 1 |
| query | removal_mode | הַשְׁבָּתָה (by what means leaven is removed) | 1 | 1 |
| query | removal_night_scope | לֵיל (whether the leaven ban binds by night) | 1 | 2 |
| query | renunciation_to_poor_only | Renunciation to poor only — a query row of the the poor gifts docket (round 44; the Hebre… | 1 | 1 |
| query | repeat_warning_multiplier | Repeat warning multiplier — a query row of the holy shall you be docket (round 44; the He… | 1 | 1 |
| query | repulsive_trade_appearance | המקמץ והמצרף נחשת והבורסי (the gatherer, the copper smelter, and the tanner) | 1 | 1 |
| query | rescue_direction | מַצִּילִין לְיוֹם הַכִּפּוּרִים (rescue between holy days — which direction) | 1 | 1 |
| query | resident_stranger_identity | והגר זה גר תושב (and the stranger — this is the resident stranger) | 1 | 1 |
| query | restitution_delivery | יוֹלִיכֶנּוּ אַחֲרָיו לְמָדַי (the delivery duty to Media) | 1 | 1 |
| query | restitution_kind | מְשַׁלְּמִין מִמִּין עַל מִינוֹ (paying kind for kind — the restitution — round 45, the E… | 1 | 1 |
| query | return_for_acquittal | מַחֲזִירִין לִזְכוּת (bringing the convicted back on a claim to acquit) | 1 | 1 |
| query | return_for_liability | אֵין מַחֲזִירִין לְחוֹבָה (bringing the acquitted back on a claim to convict) | 1 | 1 |
| query | returned_hand | ויהי בלדתה ויתן יד ("and it came to pass in her birthing, that he put out a hand") | 1 | 1 |
| query | ribbit_advance_and_after | יֵשׁ רִבִּית מֻקְדֶּמֶת וְיֵשׁ רִבִּית מְאֻחֶרֶת (there is advance interest and there is … | 1 | 1 |
| query | ribbit_appraise_working_animal | שָׁמִין פָּרָה וַחֲמוֹר (they appraise a cow and a donkey — round 47, the topic routed do… | 1 | 1 |
| query | ribbit_calves_at_half | מְגַדְּלִין אוֹתָן עַד שֶׁיְּהוּ מְשַׁלְּשִׁין (raised until they reach a third — round 4… | 1 | 1 |
| query | ribbit_field_forfeit_after_three_years | וְכָךְ הָיָה בַּיְתוֹס בֶּן זוֹנִין עוֹשֶׂה (and so Boethus b. Zonin did — round 47, the … | 1 | 1 |
| query | ribbit_first_to_reapers | פּוֹסֵק עִמּוֹ עַל הַגָּדִישׁ (he fixes with him on the stack — round 47, the topic route… | 1 | 1 |
| query | ribbit_forward_price | אֵין פּוֹסְקִין עַל הַפֵּרוֹת עַד שֶׁיֵּצֵא הַשַּׁעַר (no price is fixed on produce until… | 1 | 1 |
| query | ribbit_increase_on_rent_vs_sale | מַרְבִּין עַל הַשָּׂכָר וְאֵין מַרְבִּין עַל הַמֶּכֶר (increase on rent, no increase on s… | 1 | 1 |
| query | ribbit_iron_sheep | אֵין מְקַבְּלִין צֹאן בַּרְזֶל מִיִּשְׂרָאֵל (iron sheep not accepted from an Israelite —… | 1 | 1 |
| query | ribbit_labor_exchange | נַכֵּשׁ עִמִּי וַאֲנַכֵּשׁ עִמָּךְ (weed with me and I will weed with you — round 47, the… | 1 | 1 |
| query | ribbit_lend_kor_until_threshing | הַלְוֵנִי כּוֹר חִטִּין (lend me a kor of wheat — round 47, the topic routed docket suppl… | 1 | 1 |
| query | ribbit_lender_dwells_free | לֹא יָדוּר בַּחֲצֵרוֹ חִנָּם (he may not dwell in his courtyard free — round 47, the topi… | 1 | 1 |
| query | ribbit_lending_gentiles_money | מִדַּעַת הַנָּכְרִי (with the gentile's knowledge — round 47, the topic routed docket sup… | 1 | 1 |
| query | ribbit_of_words | יֵשׁ רִבִּית דְּבָרִים (there is interest of words — round 47, the topic routed docket su… | 1 | 1 |
| query | ribbit_scribe_liability | אַף הַסּוֹפֵר (even the scribe — the Sages — round 46, the Behar-Bechukotai docket) | 1 | 1 |
| query | ribbit_sela_for_five_dinars | הַמַּלְוֶה סֶלַע בַּחֲמִשָּׁה דִינָרִין (one who lends a sela for five dinars — round 46,… | 1 | 1 |
| query | ribbit_shopkeeper_half_profit | אֵין מוֹשִׁיבִין חֶנְוָנִי לְמַחֲצִית שָׂכָר (no shopkeeper set for half the profit — rou… | 1 | 1 |
| query | ribbit_wheat_for_wheat_sharecroppers | חִטִּים בְּחִטִּין לְזֶרַע (wheat for wheat for seed — round 47, the topic routed docket … | 1 | 1 |
| query | ribbit_wheat_price_rise_wine | הַמַּרְבֶּה בְּפֵרוֹת (one who increases in produce — round 46, the Behar-Bechukotai dock… | 1 | 1 |
| query | ribbit_who_transgresses | הַמַּלְוֶה וְהַלֹּוֶה וְהֶעָרֵב וְהָעֵדִים (the lender, the borrower, the guarantor, and … | 1 | 1 |
| query | riding_order | ותלכנה אחרי האיש — ולא לפני האיש ("and they went AFTER the man" — and not before the man) | 1 | 1 |
| query | rises_not_descends | עולה עמו ואינה יורדת עמו (she rises with him and does not descend with him) | 1 | 1 |
| query | rivals_to_the_brothers | Rivals to the brothers — a query row of the the levirate docket (round 44; the Hebrew of … | 1 | 1 |
| query | rivers_below_euphrates | כל הנהרות למטה משלש נהרות ושלש נהרות למטה מפרת (all the rivers are below the three rivers… | 1 | 1 |
| query | road_engrossment_ban | אל תתעסקו בדבר הלכה שמא תרגזו עליכם הדרך (do not engross yourselves in a matter of law, l… | 1 | 1 |
| query | roast_fire_directness | צְלִי־אֵשׁ (fire itself, not heat through another) | 1 | 1 |
| query | roast_lash_matrix | נָא וּמְבֻשָּׁל (the lash counts for raw, boiled, and both) | 1 | 1 |
| query | roast_liquid_route | בָּשֵׁל מְבֻשָּׁל (how the water ban reaches all liquids) | 1 | 1 |
| query | roast_time_scope | בִּשְׁעַת קוּם אֱכֹל (when the raw ban binds) | 1 | 1 |
| query | rod_work_on_sabbath | Rod work on sabbath — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-… | 1 | 1 |
| query | rosh_hashanah_blessing_order | סֵדֶר בְּרָכוֹת (the order of blessings — Rosh Hashanah — round 45, the Emor docket) | 1 | 1 |
| query | rubble_check | בְּדִיקַת הַגַּל (how far into the rubble before stopping) | 1 | 1 |
| query | ruined_synagogue_sanctity | בֵּית הַכְּנֶסֶת שֶׁחָרַב (a synagogue that was ruined — round 46, the Behar-Bechukotai d… | 1 | 1 |
| query | ruler_curse_gate | בעושה מעשה עמך (one who does the deeds of your people) | 1 | 1 |
| query | ruling_jurisdiction | שָׁלֹשׁ פַּרְסָאוֹת כְּנֶגֶד מַחֲנֵה יִשְׂרָאֵל (the ruling license and the camp measured… | 1 | 1 |
| query | sabbath_wearing | Sabbath wearing — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-… | 1 | 1 |
| query | sabbatical_shabbat_error | אין שבת בשביעית (there is no Shabbat in the Sabbatical — the erring court) | 1 | 1 |
| query | sabbatical_verbs_split | תשמטנה מלקשקש ונטשתה מלסקל (release it — from hoeing; let it lie — from stone clearing) | 1 | 1 |
| query | sacred_baking_on_festival | לכם ולא לגבוה (for you — and not for the Most High) | 1 | 1 |
| query | salt_pillar_blessing | ותהי נציב מלח — ברוך דיין האמת ("and she became a pillar of salt" — Blessed... the true J… | 1 | 1 |
| query | salt_pillar_purity | מת מטמא ואין נציב מלח מטמא (a corpse defiles, and a pillar of salt does not defile) | 1 | 1 |
| query | sanctuary_maneh | מנה של קודש כפול היה (the sanctuary maneh was double) | 1 | 1 |
| query | satiety_display_ban | למה תתראו ("why do you show yourselves?") | 1 | 1 |
| query | savor_equality | אֶחָד הַמַּרְבֶּה וְאֶחָד הַמַּמְעִיט (the equal savor of much and little) | 1 | 1 |
| query | say_little_do_much | צדיקים אומרים מעט ועושים הרבה (the righteous say little and do much) | 1 | 1 |
| query | scepter_license | לא יסור שבט מיהודה — אלו ראשי גליות שבבבל ("the scepter shall not depart from Judah" — th… | 1 | 1 |
| query | scour_rinse_scope | מְרִיקָה וּשְׁטִיפָה (which vessels require scouring and rinsing) | 1 | 1 |
| query | script_history | כְּתָב אַשּׁוּרִית (did the Torah's script change — the three recorded positions) | 1 | 1 |
| query | sea_kilayim | אתיא למינהו למינהו מיבשה (it is derived by its kind from its kind, from the dry land) | 1 | 1 |
| query | seal_ring_states | חותמו בולט… חותמו שוקע (its seal protruding... its seal sunken) | 1 | 1 |
| query | search_count | בְּדִיקָה (how many leaven searches are owed) | 1 | 1 |
| query | second_confession_formula | Second confession formula — a query row of the the Day of Atonement service docket (round… | 1 | 1 |
| query | second_pesach_carry_out | לֹא תוֹצִיא מִן הַבַּיִת (the carry out ban at the second Passover) | 1 | 1 |
| query | second_pesach_criterion | כְּכׇל חֻקַּת הַפֶּסַח (the whole statute clause — which laws carry to the second Passove… | 1 | 1 |
| query | second_pesach_impurity | דּוֹחֶה אֶת הַטּוּמְאָה (the second Passover against impurity) | 1 | 1 |
| query | second_pesach_includes | כְּכָל־חֻקַּת הַפֶּסַח (the second Passover's include and exclude) | 1 | 1 |
| query | second_pesach_individual | יַעֲשׂוּ אֹתוֹ (the second Passover not slaughtered for an individual) | 1 | 1 |
| query | second_pesach_leaven_removal | הַשְׁבָּתַת שְׂאוֹר (the leaven removal duty at the second Passover) | 1 | 1 |
| query | second_pesach_leaven_seen | בַּל יֵרָאֶה וּבַל יִמָּצֵא (the seen/found leaven bans at the second Passover) | 1 | 1 |
| query | second_pesach_lodging | טָעוּן לִינָה (the lodging requirement at the second Passover) | 1 | 1 |
| query | second_pesach_roast | צְלִי אֵשׁ (roast with fire at the second Passover) | 1 | 1 |
| query | second_pesach_shabbat | דּוֹחֶה אֶת הַשַּׁבָּת (the second Passover against the Sabbath) | 1 | 1 |
| query | second_pesach_slaughter_over_leaven | לֹא תִשְׁחַט עַל חָמֵץ דַּם זִבְחִי (the slaughter over leaven ban at the second Passover) | 1 | 1 |
| query | seder_census | שְׁלֹשָׁה דְבָרִים אֵלּוּ (these three things — the charter census) | 1 | 1 |
| query | seen_vs_found | לֹא יֵרָאֶה / לֹא יִמָּצֵא (the assignment of the not be seen and not be found phrases) | 1 | 2 |
| query | sela_conversion | עשרים גרה השקל ומתרגמינן עשרין מעין (twenty gera the shekel — and we translate twenty ma'… | 1 | 1 |
| query | self_affliction_limit | ויהי האדם לנפש חיה — החיה נפש שנתתי בך ("and the man became a living soul" — keep alive t… | 1 | 1 |
| query | self_ascending_flame | שתהא שלהבת עולה מאיליה (that the flame ascend by itself) | 1 | 1 |
| query | self_deification_speech | כי פליגי בדיבורא בעלמא (they dispute over mere speech) | 1 | 1 |
| query | self_incrimination | קָרוֹב אֵצֶל עַצְמוֹ (testimony that would render the witness himself wicked) | 1 | 1 |
| query | self_injury_ban | אך את דמכם לנפשתיכם אדרש ("but your own blood, of your souls, I will require") | 1 | 1 |
| query | self_presenting_animals | והבאים זכר ונקבה — הבאין מאיליהן ("and those that came, male and female" — they came of t… | 1 | 1 |
| query | seller_inform_condition | בִּזְמַן שֶׁאֵין לוֹ רֶוַח (when there is no time gap — the condition — round 45, the Emo… | 1 | 1 |
| query | seller_must_inform_periods | בְּאַרְבָּעָה פְרָקִים בַּשָּׁנָה (in four periods of the year — the seller informs — rou… | 1 | 1 |
| query | separated_piece_disputes | כזית בשר הפורש מאבר מן החי (an olive of flesh parting from the limb of the living) | 1 | 1 |
| query | sequester_source | וַיְכַסֵּהוּ הֶעָנָן שֵׁשֶׁת יָמִים (the sequestering principle — six days before enterin… | 1 | 1 |
| query | seven_ways_zav_exam | בשבעה דרכים בודקין את הזב (in seven ways they examine the zav) | 1 | 1 |
| query | severed_letter_test | תִּינוֹק לֹא חָכָם וְלֹא טִפֵּשׁ (the average child as the ink validity oracle) | 1 | 1 |
| query | sex_determination_ledger | תלה הזכרים בנקבות ונקבות בזכרים (he hung the males on the females and the females on the … | 1 | 1 |
| query | shabbat_override_analogies | אות ברית ודורות (the sign, the covenant, and the generations — the three weighed analogie… | 1 | 1 |
| query | shabbat_product | מַעֲשֵׂה שַׁבָּת (may the desecration's product be eaten) | 1 | 1 |
| query | shaming_furnace | נוח לו לאדם שיפיל עצמו לתוך כבשן האש (better for a man to throw himself into a fiery furn… | 1 | 1 |
| query | share_in_world_to_come | חֵלֶק לָעוֹלָם הַבָּא (a share in the world to come — the chapter's repeated frame) | 1 | 3 |
| query | shave_sunset_offerings | מצורע טהרתו תלויה בתגלחתו (his purity hangs on his shave) | 1 | 1 |
| query | shekalim_reading | Shekalim reading — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-… | 1 | 1 |
| query | shekel_announcement | Shekel announcement — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-… | 1 | 1 |
| query | shekel_denominations | Shekel denominations — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026… | 1 | 1 |
| query | shekel_invariant | Shekel invariant — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-… | 1 | 1 |
| query | shekel_pledged | Shekel pledged — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-05) | 1 | 3 |
| query | shekels_year_head | רִאשׁוֹן הוּא לָכֶם לְחׇדְשֵׁי הַשָּׁנָה (the shekels' new year from the head of months c… | 1 | 1 |
| query | shemittah_beehive_as_land | כַּוֶּרֶת דְּבוֹרִים (a beehive — round 47, the topic routed docket supplement) | 1 | 1 |
| query | shemittah_court_acts_pledge | וְכָל מַעֲשֵׂה בֵית דִּין אֵין מְשַׁמְּטִין (and every court act is not released — round … | 1 | 1 |
| query | shemittah_money_release_loans | מְשַׁמֶּטֶת אֶת הַמִּלְוֶה (releases the loan — round 47, the topic routed docket supplem… | 1 | 1 |
| query | shemittah_plowing_in_seventh | הַחוֹרֵשׁ… וּבַשְּׁבִיעִית (one who plows in the seventh year — among the eight prohibiti… | 1 | 1 |
| query | shemittah_produce_trader_witness | סוֹחֲרֵי שְׁבִיעִית (traders in seventh year produce — as witnesses — round 46, the Behar… | 1 | 1 |
| query | shemittah_prosbul | פְּרוֹזְבּוּל אֵינוֹ מְשַׁמֵּט (a prosbul does not release — round 47, the topic routed d… | 1 | 1 |
| query | shemittah_prosbul_dating | פְּרוֹזְבּוּל הַמֻּקְדָּם כָּשֵׁר (an antedated prosbul is valid — round 47, the topic ro… | 1 | 1 |
| query | shemittah_prosbul_on_land | אֵין כּוֹתְבִין פְּרוֹזְבּוּל אֶלָּא עַל הַקַּרְקַע (a prosbul is written only on land — … | 1 | 1 |
| query | shemittah_prosbul_text | מוֹסֵר אֲנִי לָכֶם (I hand over to you — round 47, the topic routed docket supplement) | 1 | 1 |
| query | shemittah_returning_debt_in_seventh | יֹאמַר לוֹ מְשַׁמֵּט אֲנִי (he says to him: I release — round 47, the topic routed docket… | 1 | 1 |
| query | shemittah_sages_pleased | רוּחַ חֲכָמִים נוֹחָה הֵימֶנּוּ (the sages' spirit is pleased with him — round 47, the to… | 1 | 1 |
| query | shemittah_shop_credit_wage | הַקָּפַת הַחֲנוּת אֵינָהּ מְשַׁמֶּטֶת (shop credit is not released — round 47, the topic … | 1 | 1 |
| query | shemittah_trader_with_other_craft | יֵשׁ לָהֶן אֻמָּנוּת שֶׁלֹּא הִיא (he has another craft besides it — R. Yehuda's qualifie… | 1 | 1 |
| query | sheretz_found_elsewhere | Sheretz found elsewhere — a query row of the Terumah exam (2026-09-01; the stub cleared 2… | 1 | 1 |
| query | sheretz_removal_method | Sheretz removal method — a query row of the Terumah exam (2026-09-01; the stub cleared 20… | 1 | 1 |
| query | sheretz_removal_zones | Sheretz removal zones — a query row of the Terumah exam (2026-09-01; the stub cleared 202… | 1 | 1 |
| query | sheviit_addition_layers | שְׁלשִׁים יוֹם לִפְנֵי רֹאשׁ הַשָּׁנָה (thirty days before the New Year — round 47, the t… | 1 | 1 |
| query | sheviit_addition_temple_dependency | בִּזְמַן שֶׁבֵּית הַמִּקְדָּשׁ קַיָּם (while the Temple stands — round 47, the topic rout… | 1 | 1 |
| query | sheviit_aftergrowth | כָּל הַסְּפִיחִין אֲסוּרִין (all aftergrowth forbidden — round 47, the topic routed docke… | 1 | 1 |
| query | sheviit_arum_after_seventh_poor | יַעֲשֶׂה חֶשְׁבּוֹן עִם הָעֲנִיִּים (he reckons with the poor — round 47, the topic route… | 1 | 1 |
| query | sheviit_arum_eve_uprooting_tool | בְּמַאֲרוּפוֹת שֶׁל עֵץ (with wooden rakes — round 47, the topic routed docket supplement) | 1 | 1 |
| query | sheviit_balsam_sanctity | אֵין לַקְּטָף שְׁבִיעִית (balsam has no seventh sanctity — round 47, the topic routed doc… | 1 | 1 |
| query | sheviit_barren_tree_threshold | רוֹאִין אוֹתָן כְּאִלּוּ הֵם תְּאֵנִים (they are viewed as if they were figs — round 47, … | 1 | 1 |
| query | sheviit_bathhouse_heated_with_straw | מֶרְחָץ שֶׁהֻסְּקָה בְּתֶבֶן (a bathhouse heated with straw — round 47, the topic routed … | 1 | 1 |
| query | sheviit_burying_arum_measure | הַטּוֹמֵן אֶת הַלּוּף (one burying arum — round 47, the topic routed docket supplement) | 1 | 1 |
| query | sheviit_buying_arum_after | מִשֶּׁיִּרְבֶּה הֶחָדָשׁ (when the new is plentiful — round 47, the topic routed docket s… | 1 | 1 |
| query | sheviit_buying_greens_after | מִשֶּׁיַּעֲשֶׂה כַיּוֹצֵא בוֹ (when its like has grown — round 47, the topic routed docke… | 1 | 1 |
| query | sheviit_buying_land_slaves_with_money | אֵין לוֹקְחִים עֲבָדִים וְקַרְקָעוֹת (no buying slaves and land — round 47, the topic rou… | 1 | 1 |
| query | sheviit_chanced_impure_kinds_sale | מִי שֶׁנִּתְמַנָּה לוֹ לְפִי דַרְכּוֹ (one who chanced on them casually — round 47, the t… | 1 | 1 |
| query | sheviit_changed_manner_processing | אֵין דּוֹרְכִין עֲנָבִים בַּגַּת (grapes not trodden in the press — round 47, the topic r… | 1 | 1 |
| query | sheviit_commerce_in_produce | שֶׁאֵין עוֹשִׂין סְחוֹרָה בְּפֵרוֹת שְׁבִיעִית (no commerce in seventh produce — round 47… | 1 | 1 |
| query | sheviit_cooking_in_priestly_oil | אֵין מְבַשְּׁלִין יָרָק שֶׁל שְׁבִיעִית (no cooking seventh greens — round 47, the topic … | 1 | 1 |
| query | sheviit_cutoffs_abolished | נִמְנוּ עַל שְׁנֵי פְרָקִים הַלָּלוּ וּבִטְּלוּם (voted on these two periods and abolishe… | 1 | 1 |
| query | sheviit_cutting_fruit_tree_when_banned | מֵאֵימָתַי אֵין קוֹצְצִין אֶת הָאִילָן (from when may the tree not be cut — round 47, the… | 1 | 1 |
| query | sheviit_debt_paid_from_produce_money | שֶׁאֵין פּוֹרְעִין חוֹב מִדְּמֵי שְׁבִיעִית (no debt is paid from seventh money — round 4… | 1 | 1 |
| query | sheviit_derivative_labors_layer | מִדְּרַבָּנָן וּקְרָא אַסְמַכְתָּא בְּעָלְמָא (rabbinic, and the verse a mere support — r… | 1 | 1 |
| query | sheviit_dung_carried_to_heaps_when | מֵאֵימָתַי מוֹצִיאִין זְבָלִים (from when do they carry out dung — round 47, the topic ro… | 1 | 1 |
| query | sheviit_dung_heaps_measure | שָׁלשׁ שָׁלשׁ אַשְׁפַּתּוֹת לְבֵית סְאָה (three heaps to the standard plot — round 47, th… | 1 | 1 |
| query | sheviit_eat_on_guarded | אוֹכְלִין עַל הַמֻּפְקָר אֲבָל לֹא עַל הַשָּׁמוּר (eat on the ownerless not the guarded —… | 1 | 1 |
| query | sheviit_eating_after_removal | עֲנִיִּים אוֹכְלִין אַחַר הַבִּעוּר (the poor eat after the removal — round 47, the topic… | 1 | 1 |
| query | sheviit_egyptian_bean_sown_for_seed | פּוֹל הַמִּצְרִי שֶׁזְּרָעוֹ לְזֶרַע (the Egyptian bean sown for seed — round 47, the top… | 1 | 1 |
| query | sheviit_enduring_in_ground | וּמִתְקַיֵּם בָּאָרֶץ (and endures in the ground — round 47, the topic routed docket supp… | 1 | 1 |
| query | sheviit_export_abroad | אֵין מוֹצִיאִין מֵהָאָרֶץ לְחוּץ לָאָרֶץ (not exported from the land abroad — round 47, t… | 1 | 1 |
| query | sheviit_fence_earth_public_domain | מַה יַּעֲשֶׂה בֶעָפָר (what does he do with the earth — round 47, the topic routed docket… | 1 | 1 |
| query | sheviit_fence_ten_two_man_stones | עֶשֶׂר אֲבָנִים שֶׁל מַשּׂאוֹי שְׁנַיִם שְׁנַיִם (ten stones of two man loads — round 47,… | 1 | 1 |
| query | sheviit_fertilize_hoe_beds_eve | מְזַבְּלִין וּמְעַדְּרִין עַד רֹאשׁ הַשָּׁנָה (they fertilize and hoe until the New Year … | 1 | 1 |
| query | sheviit_gather_wood_stones_own_field | מִשֶּׁרַבּוּ עוֹבְרֵי עֲבֵרָה הִתְקִינוּ (when transgressors multiplied they ordained — r… | 1 | 1 |
| query | sheviit_gathered_greens_sold_by_son | הוּא לוֹקֵט וּבְנוֹ מוֹכֵר (he gathers and his son sells — round 47, the topic routed doc… | 1 | 1 |
| query | sheviit_gathering_grass_until | עַד שֶׁיִּיבַשׁ הַמָּתוֹק (until the sweet dries — round 47, the topic routed docket supp… | 1 | 1 |
| query | sheviit_gourds_kept_for_seed_hardened | אִם הִקְשׁוּ לִפְנֵי רֹאשׁ הַשָּׁנָה (if they hardened before the New Year — round 47, th… | 1 | 1 |
| query | sheviit_graft_taking_time | כָּל הַרְכָּבָה שֶׁאֵינָהּ קוֹלֶטֶת (any graft that does not take — round 47, the topic r… | 1 | 1 |
| query | sheviit_grain_field_plow_cutoff_eve | עַד שֶׁתִּכְלֶה הַלֵּחָה (until the moisture ends — round 47, the topic routed docket sup… | 1 | 1 |
| query | sheviit_grapes_eaten_when | הַבֹּסֶר מִשֶּׁהֵבִיא מַיִם (unripe grapes from when they hold juice — round 47, the topi… | 1 | 1 |
| query | sheviit_great_rule_sanctity_removal | כְּלָל גָּדוֹל אָמְרוּ בַּשְּׁבִיעִית (a great rule they stated for the seventh — round 4… | 1 | 1 |
| query | sheviit_helping_after_water_added | מִשֶּׁתַּטִּיל הַמַּיִם לֹא תִגַּע (once she adds water she may not touch — round 47, the… | 1 | 1 |
| query | sheviit_hide_oiled | עוֹר שֶׁסָּכוֹ בְּשֶׁמֶן שֶׁל שְׁבִיעִית (a hide oiled with seventh oil — round 47, the t… | 1 | 1 |
| query | sheviit_lease_plowed_from_gentiles | חוֹכְרִין נִירִין מִן הַנָּכְרִים (they lease plowed fields from gentiles — round 47, the… | 1 | 1 |
| query | sheviit_lending_sieve_to_suspect | מַשְׁאֶלֶת אִשָּׁה לַחֲבֶרְתָּהּ (a woman lends her neighbor — round 47, the topic routed… | 1 | 1 |
| query | sheviit_mixture_rule | כָּל שֶׁהוּא בְּנוֹתֵן טַעַם (whatever imparts taste — round 47, the topic routed docket … | 1 | 1 |
| query | sheviit_money_chain | וְאַחֲרוֹן אַחֲרוֹן נִתְפָּשׂ (and the last and last is seized — round 47, the topic rout… | 1 | 1 |
| query | sheviit_more_than_three_heaps | יָתֵר מִכָּאן מַחְצִיב (more than this — quarrying — round 47, the topic routed docket su… | 1 | 1 |
| query | sheviit_new_quarry_threshold | שִׁעוּרָן עֶשְׂרִים וְשֶׁבַע אֲבָנִים (their measure twenty seven stones — round 47, the … | 1 | 1 |
| query | sheviit_oil_unripe_figs_crossing_year | לֹא סָכִין וְלֹא מְנַקְּבִין (not oiled and not pierced — round 47, the topic routed dock… | 1 | 1 |
| query | sheviit_olives_eaten_when | מִשֶּׁיַּכְנִיסוּ רְבִיעִית לִסְאָה (from when they yield a quarter log to the seah — rou… | 1 | 1 |
| query | sheviit_onions_sprouted_after_rain | אִם הָיוּ הֶעָלִין שֶׁלָּהֶם שְׁחוֹרִין (if their leaves were black — round 47, the topic… | 1 | 1 |
| query | sheviit_orchard_definition | שְׁלשָׁה אִילָנוֹת לְבֵית סְאָה (three trees to the standard plot — round 47, the topic r… | 1 | 1 |
| query | sheviit_orchard_plow_cutoff_eve | עַד אֵימָתַי חוֹרְשִׁין בִּשְׂדֵה הָאִילָן (until when do they plow an orchard on the eve… | 1 | 1 |
| query | sheviit_other_fruit_season_rule | כְּעוֹנָתָן לְמַעַשְׂרוֹת (as their tithe season — round 47, the topic routed docket supp… | 1 | 1 |
| query | sheviit_paying_bath_attendant | לֹא לְבַלָּן וְלֹא לְסַפָּר (not to the bath attendant nor the barber — round 47, the top… | 1 | 1 |
| query | sheviit_penning_cattle_fold | עוֹשֶׂה סַהַר לְבֵית סָאתַיִם (he makes a fold of two seahs — round 47, the topic routed … | 1 | 1 |
| query | sheviit_plant_sink_graft_before_new_year | פָּחוֹת מִשְּׁלשִׁים יוֹם (less than thirty days — round 47, the topic routed docket supp… | 1 | 1 |
| query | sheviit_plowing_cow_to_suspect | לֹא יִמְכֹּר לוֹ פָרָה חוֹרֶשֶׁת (he may not sell him a plowing cow — round 47, the topic… | 1 | 1 |
| query | sheviit_plowing_lashes | הַחוֹרֵשׁ בַּשְּׁבִיעִית (one who plows in the seventh — round 47, the topic routed docke… | 1 | 1 |
| query | sheviit_potter_jars | חֲמִשָּׁה כַדֵּי שֶׁמֶן וַחֲמִשָּׁה עָשָׂר כַּדֵּי יַיִן (five oil jars and fifteen wine … | 1 | 1 |
| query | sheviit_poultice_rule | אֵין עוֹשִׂין מִמֶּנּוּ מְלוּגְמָא (no poultice is made from it — round 47, the topic rou… | 1 | 1 |
| query | sheviit_produce_eaten_as_favor | פֵּרוֹת שְׁבִיעִית בְּטוֹבָה (seventh produce as a favor — round 47, the topic routed doc… | 1 | 1 |
| query | sheviit_produce_inherited | אֵין הַחוֹטֵא נִשְׂכָּר (the sinner does not profit — round 47, the topic routed docket s… | 1 | 1 |
| query | sheviit_produce_uses | נִתְּנָה לַאֲכִילָה וְלִשְׁתִיָּה וּלְסִיכָה (given for eating, drinking, and anointing —… | 1 | 1 |
| query | sheviit_r_shimon_fixed_cutoffs | בִּשְׂדֵה הַלָּבָן עַד הַפֶּסַח (in the grain field until Passover — round 47, the topic … | 1 | 1 |
| query | sheviit_rainfed_water_withheld_seasons | שֶׁמָּנַע מֵהֶם מַיִם שְׁתֵּי עוֹנוֹת (denied water two seasons — round 47, the topic rou… | 1 | 1 |
| query | sheviit_removal_olives_dates | כְּאַחַת לַזֵּיתִים וְלַתְּמָרִים (as one for olives and dates — round 47, the topic rout… | 1 | 1 |
| query | sheviit_removal_protocol | מְחַלֵּק מְזוֹן שָׁלשׁ סְעֻדּוֹת (he distributes three meals' food — round 47, the topic … | 1 | 1 |
| query | sheviit_removal_three_lands | שָׁלשׁ אֲרָצוֹת לַבִּעוּר (three lands for the removal — round 47, the topic routed docke… | 1 | 1 |
| query | sheviit_removal_why_three_lands | עַד שֶׁיִּכְלֶה הָאַחֲרוֹן שֶׁבָּהּ (until the last in it is gone — round 47, the topic r… | 1 | 1 |
| query | sheviit_remove_leaf_from_cluster_in_seventh | אַף נוֹטֵל הוּא אֶת הֶעָלֶה (he even removes the leaf — round 47, the topic routed docket… | 1 | 1 |
| query | sheviit_rice_millet_rooted_before_new_year | שֶׁהִשְׁרִישׁוּ לִפְנֵי רֹאשׁ הַשָּׁנָה (that rooted before the New Year — round 47, the … | 1 | 1 |
| query | sheviit_sale_by_measure | לֹא בְמִדָּה וְלֹא בְמִשְׁקָל וְלֹא בְמִנְיָן (not by measure, weight, or number — round … | 1 | 1 |
| query | sheviit_sale_in_bundles | אַף לֹא אֲגֻדּוֹת (not even in bundles — round 47, the topic routed docket supplement) | 1 | 1 |
| query | sheviit_sale_to_suspect_explicit | וְכֻלָּן בְּפֵרוּשׁ אֲסוּרִין (all of them, explicitly, forbidden — round 47, the topic r… | 1 | 1 |
| query | sheviit_saplings_and_gourds | הַנְּטִיעוֹת וְהַדְּלוּעִים מִצְטָרְפִין (the saplings and the gourds combine — round 47,… | 1 | 1 |
| query | sheviit_seedless_onions_water_withheld | שֶׁמָּנַע מֵהֶם מַיִם שְׁלשִׁים יוֹם (denied water thirty days — round 47, the topic rout… | 1 | 1 |
| query | sheviit_shoulder_stones | אַבְנֵי כָתֵף (shoulder stones — round 47, the topic routed docket supplement) | 1 | 1 |
| query | sheviit_sprouts_removal | לוּלְבֵי זְרָדִים וְהֶחָרוּבִין (sprouts of the shoot tree and carobs — round 47, the top… | 1 | 1 |
| query | sheviit_steps_at_ravines_eve_after_rains | אֵין בּוֹנִין מַדְרֵגוֹת (no steps are built — round 47, the topic routed docket suppleme… | 1 | 1 |
| query | sheviit_stones_turned_by_plow | נוֹטֵל אֶת הָעֶלְיוֹנוֹת (he takes the top ones — round 47, the topic routed docket suppl… | 1 | 1 |
| query | sheviit_syria_work | עוֹשִׂין בְּתָלוּשׁ בְּסוּרְיָא (they work detached produce in Syria — round 47, the topi… | 1 | 1 |
| query | sheviit_ten_saplings_scattered | עֶשֶׂר נְטִיעוֹת מְפֻזָּרוֹת (ten saplings scattered — round 47, the topic routed docket … | 1 | 1 |
| query | sheviit_thinning_olives | הַמֵּדֵל בְּזֵיתִים (one thinning olives — round 47, the topic routed docket supplement) | 1 | 1 |
| query | sheviit_thorn_cleared_field_after | שָׂדֶה שֶׁנִּתְקַוְּצָה (a field cleared of thorns — round 47, the topic routed docket su… | 1 | 1 |
| query | sheviit_three_lands | שָׁלשׁ אֲרָצוֹת לַשְּׁבִיעִית (three lands for the seventh — round 47, the topic routed d… | 1 | 1 |
| query | sheviit_three_pickled_one_jar | הַכּוֹבֵשׁ שְׁלשָׁה כְבָשִׁים (one pickling three kinds — round 47, the topic routed dock… | 1 | 1 |
| query | sheviit_three_trees_three_owners | כְּדֵי שֶׁיְּהֵא הַבָּקָר עוֹבֵר בְּכֵלָיו (so that the ox passes with its gear — round 4… | 1 | 1 |
| query | sheviit_tools_sale_rule | כָּל שֶׁמְּלַאכְתּוֹ מְיֻחֶדֶת לַעֲבֵרָה (all whose work is specific to transgression — r… | 1 | 1 |
| query | sheviit_torah_labors | שָׂדְךָ לֹא תִזְרָע וְכַרְמְךָ לֹא תִזְמֹר (your field you shall not sow, your vineyard n… | 1 | 1 |
| query | sheviit_trim_prune_shoots_eve | מְקַרְסְמִין מְזָרְדִין מְפַסְּלִין (trimming, pruning shoots, cutting dead wood — round … | 1 | 1 |
| query | sheviit_trimming_vines_cutting_reeds | הַמְזַנֵּב בַּגְּפָנִים (one trimming vines — round 47, the topic routed docket supplemen… | 1 | 1 |
| query | sheviit_two_hoeings | תְּרֵי קִשְׁקוּשֵׁי הָווּ (there are two hoeings — round 47, the topic routed docket supp… | 1 | 1 |
| query | sheviit_unguarded_herbs_bought_from_anyone | שֶׁאֵין כַּיּוֹצֵא בָהֶם נִשְׁמָר (for their like is not guarded — round 47, the topic ro… | 1 | 1 |
| query | sheviit_unripe_figs_eaten_when | הַפַּגִּים מִשֶּׁיַּזְרִיחוּ (unripe figs from when they glisten — round 47, the topic ro… | 1 | 1 |
| query | sheviit_until_the_rains_idiom | עַד שֶׁתֵּרֵד רְבִיעָה שְׁנִיָּה (until the second rain falls — round 47, the topic route… | 1 | 1 |
| query | sheviit_virgin_sycamore_cut | אֵין קוֹצְצִין בְּתוּלַת שִׁקְמָה (no cutting a virgin sycamore — round 47, the topic rou… | 1 | 1 |
| query | sheviit_wage_for_gathering | הֵא לְךָ אִסָּר זֶה וּלְקֹט לִי יָרָק הַיּוֹם (take this coin and gather me greens today … | 1 | 1 |
| query | sheviit_water_foliage_in_seventh | מַשְׁקֶה הוּא אֶת הַנּוֹף (he waters the foliage — round 47, the topic routed docket supp… | 1 | 1 |
| query | sheviit_water_saplings_eve | וּמַשְׁקִין אוֹתָן עַד רֹאשׁ הַשָּׁנָה (and water them until the New Year — round 47, the… | 1 | 1 |
| query | sheviit_when_sapling_becomes_tree | עַד אֵימָתַי נִקְרְאוּ נְטִיעוֹת (until when are they called saplings — round 47, the top… | 1 | 1 |
| query | sheviit_white_figs_year | בְּנוֹת שׁוּחַ שְׁבִיעִית שֶׁלָּהֶן שְׁנִיָּה (white figs — their seventh is the second —… | 1 | 1 |
| query | shofar_voice | וְהַעֲבַרְתָּ שׁוֹפַר (the shofar's passing learned to be a sound) | 1 | 1 |
| query | shoulder_stones | ששה משמותם על האבן האחת (six of their names on the one stone) | 1 | 1 |
| query | showbread_table_dimensions | הַשֻּׁלְחָן אָרְכּוֹ עֲשָׂרָה (the showbread table ten long — its dimensions — round 45, … | 1 | 1 |
| query | sick_slave_exit | חָלָה (whether sickness extends the slave's clock) | 1 | 1 |
| query | sign_correlations | כל שיש לו קשקשת יש לו סנפיר (whatever has a scale has a fin) | 1 | 1 |
| query | silver_grades | כל כסף קצוב האמור בתורה כסף צורי ושל דבריהם כסף מדינה (every fixed silver stated in the T… | 1 | 1 |
| query | sinai_beast_court | אִם בְּהֵמָה אִם אִישׁ לֹא יִחְיֶה (the boundary's beast tried by twenty three) | 1 | 1 |
| query | sinew_subject_scope | על כן לא יאכלו בני ישראל כתיב ("therefore the CHILDREN OF ISRAEL shall not eat" is what i… | 1 | 1 |
| query | six_seasons | חצי תשרי מרחשון וחצי כסליו זרע (half Tishrei, Marcheshvan, and half Kislev — seedtime) | 1 | 1 |
| query | skill_not_labor | חָכְמָה וְאֵינָהּ מְלָאכָה (acts that are skill, not labor) | 1 | 1 |
| query | slaughter_atop_altar | עַל גַּבֵּי הַמִּזְבֵּחַ (most sacred offerings slaughtered atop the altar) | 1 | 1 |
| query | slaughter_cohorts | נִשְׁחָט בְּשָׁלֹשׁ כִּתּוֹת (slaughtered in three cohorts — the census question) | 1 | 1 |
| query | slaughter_whole_day | בֵּין הָעַרְבַּיִם (ben Beteira's whole day slaughter window) | 1 | 1 |
| query | slaughtered_found_terefah_oto_veet_beno | הַשּׁוֹחֵט וְנִמְצָא טְרֵפָה (slaughtered and found torn — it and its young — round 45, t… | 1 | 1 |
| query | slave_acquisition_modes | עֶבֶד עִבְרִי נִקְנֶה (the Hebrew slave is acquired) | 1 | 1 |
| query | slave_appearance | מי שאין לו אלא אדון אחד (one who has only one Master) | 1 | 1 |
| query | slave_disqualifies_by | הָעֶבֶד פּוֹסֵל מִשּׁוּם בִּיאָה (the slave disqualifies by intercourse — round 45, the E… | 1 | 1 |
| query | slave_exit_events | וְקוֹנֶה אֶת עַצְמוֹ (and acquires himself — the exit question) | 1 | 1 |
| query | slave_killer_mode | נָקֹם יִנָּקֵם (the slave killer's mode of execution) | 1 | 1 |
| query | slave_lineage_reach | הָאִשָּׁה וִילָדֶיהָ (how far the child follows the mother rule reaches) | 1 | 1 |
| query | slave_property_doctrine | עבד שקנה נכסים עבד למי ונכסים למי (a slave who acquired property — the slave to whom, and… | 1 | 1 |
| query | slave_resale | בִּגְנֵבָתוֹ (for what and how often the thief is sold) | 1 | 1 |
| query | slave_year_semantics | שֵׁשׁ שָׁנִים (how the slave's six years are counted) | 1 | 1 |
| query | song_recitation | וַיֹּאמְרוּ לֵאמֹר (how the Sea Song was recited — the two modes) | 1 | 1 |
| query | sotah_minchah_rite | מִנְחַת סוֹטָה (the suspected wife's meal offering rite) | 1 | 1 |
| query | speech_lash_exception | חוץ מנשבע ומימר ומקלל את חבירו בשם (except the swearer, the exchanger, and one who curses… | 1 | 1 |
| query | speech_permitted | אוֹנָאָה בִדְבָרִים (wronging by words) | 1 | 2 |
| query | spin_on_animal | הַטּוֹוֶה עַל גַּבֵּי בְהֵמָה (spinning wool on the animal's back — liable or atypical) | 1 | 1 |
| query | spit_material | שַׁפּוּד שֶׁל רִמּוֹן (why the spit is pomegranate wood) | 1 | 1 |
| query | split_household_appearance | לא ליסקו האידנא חמשה ולמחר חמשה (not five ascend today and five tomorrow) | 1 | 1 |
| query | split_verse_condition | וּמָכְרוּ אֶת הַשּׁוֹר הַחַי (and they shall sell the live ox — the condition question) | 1 | 1 |
| query | sprinkle_geometry_count | Sprinkle geometry count — a query row of the the Day of Atonement service docket (round 4… | 1 | 1 |
| query | standing_oath_bar | אם תשקר לי ולניני ולנכדי ("if you deal falsely with me, with my offspring, or with my pos… | 1 | 1 |
| query | staves_prohibitions | לא יזח ולא יסורו (it shall not detach; they shall not be removed) | 1 | 1 |
| query | stolen_or_dry_lulav | לוּלָב הַגָּזוּל וְהַיָּבֵשׁ (the stolen or dry lulav — round 45, the Emor docket) | 1 | 1 |
| query | stone_engraving_method | Stone engraving method — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2… | 1 | 1 |
| query | stoned_clothing | מַפְשִׁיטִין אוֹתוֹ אֶת בְּגָדָיו (they strip him of his clothes — the stoned — round 45,… | 1 | 1 |
| query | stoned_list_membership | Stoned list membership — a query row of the the court's death penalties docket (round 44;… | 1 | 1 |
| query | stoning_place_location | בֵּית הַסְּקִילָה הָיָה חוּץ לְבֵית דִּין (the stoning place was outside the court — roun… | 1 | 1 |
| query | stoning_procedure | סָקוֹל יִסָּקֵל אוֹ יָרֹה יִיָּרֶה (stoning includes pushing — the boundary's double verb) | 1 | 1 |
| query | stoning_scope | שֶׁנִּסְקַל תַּרְנְגוֹל (that a rooster was stoned) | 1 | 1 |
| query | strangulation_procedure | Strangulation procedure — a query row of the the court's death penalties docket (round 44… | 1 | 1 |
| query | strip_of_benjamin | רצועה היתה יוצאה מחלקו של יהודה ונכנסת בחלקו של בנימין (a strip went out of Judah's porti… | 1 | 1 |
| query | struck_parents_without_wound | וְלֹא עָשָׂה בָהֶם חַבּוּרָה (and made no wound in them — the parents struck — round 45, … | 1 | 1 |
| query | study_window | שׁוֹאֲלִין וְדוֹרְשִׁין (how long before Passover its laws are expounded) | 1 | 1 |
| query | substitute_wife_condition | Substitute wife condition — a query row of the the Day of Atonement service docket (round… | 1 | 1 |
| query | suction_requirement | האי אומנא דלא מייץ סכנה הוא ומעברינן ליה (a craftsman who does not suction is a danger, a… | 1 | 1 |
| query | sukka_walls_count | בסכת בסכת בסוכות (the booth walls count by spellings vs read forms) | 1 | 1 |
| query | sukkah_above_twenty_cubits | סֻכָּה שֶׁהִיא גְבוֹהָה לְמַעְלָה מֵעֶשְׂרִים אַמָּה (a sukkah higher than twenty cubits … | 1 | 1 |
| query | sukkah_among_trees_walls | סֻכָּתוֹ בֵּין הָאִילָנוֹת (his sukkah among the trees as walls — round 45, the Emor dock… | 1 | 1 |
| query | sukkah_covering_class | Sukkah covering class — a query row of the the poor gifts docket (round 44; the Hebrew of… | 1 | 1 |
| query | sukkah_meal_count | אַרְבַּע עֶשְׂרֵה סְעוּדוֹת (fourteen meals — the sukkah meal count — round 45, the Emor … | 1 | 1 |
| query | surplus_offering | Surplus offering — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-… | 1 | 1 |
| query | sustain_from_lamb | הַחֲיֵיהוּ מִשֶּׂה (selling shares in the lamb to fund the Festival) | 1 | 1 |
| query | swept_oven_roast | גָּרַף אֶת הַתַּנּוּר (the swept oven against the doubled roasted in fire) | 1 | 1 |
| query | table_dimensions | Table dimensions — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-… | 1 | 2 |
| query | table_order | Table order — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-05) | 1 | 1 |
| query | table_promotion | מעלין בקודש ולא מורידין (promote in sanctity, never demote) | 1 | 1 |
| query | takhosu_meaning | תָּכֹסּוּ (what the count verb itself says) | 1 | 1 |
| query | taking_as_acquisition | וקיחה איקרי קניין דכתיב השדה אשר קנה אברהם (and taking is called acquisition, as it is wr… | 1 | 1 |
| query | taking_funding | קח לך משלך ויקחו אליך משל צבור (take yourself from your own; they shall take from the pub… | 1 | 1 |
| query | talui_for_meilah_doubt | סְפֵק מְעִילָה (doubt of sacrilege and the talui) | 1 | 1 |
| query | talui_liability | אָשָׁם תָּלוּי (the suspended guilt offering's liability) | 1 | 2 |
| query | tamid_leaven_ban | זבח המיוחד לי (the offering unique to Me — the daily offering) | 1 | 1 |
| query | tamid_satisfied | Tamid satisfied — a query row of the Terumah exam (2026-09-01; the stub cleared 2026-09-0… | 1 | 3 |
| query | targum_permitted | Targum permitted — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09-… | 1 | 3 |
| query | targum_voice | בְּקוֹלוֹ שֶׁל מֹשֶׁה (the translator may not out voice the reader) | 1 | 1 |
| query | tariff_liability | מְשַׁלֵּם תַּשְׁלוּמֵי כֶפֶל (pays the double — which tariff applies) | 1 | 1 |
| query | tariff_scope | אֶלָּא בְּשׁוֹר וָשֶׂה בִּלְבַד (only in ox and sheep — the tariff scope) | 1 | 1 |
| query | tattoo_partial_acts | Tattoo partial acts — a query row of the holy shall you be docket (round 44; the Hebrew o… | 1 | 1 |
| query | teeth_removed_priest | שֶׁנִּטְּלוּ שִׁנָּיו (whose teeth were removed — round 45, the Emor docket) | 1 | 1 |
| query | tefillin_arm_hides | לְאוֹת (the arm's one hide — one sign outside and in) | 1 | 1 |
| query | tefillin_arm_side | יָדְכָה (which arm — the heh spelling and its readings) | 1 | 1 |
| query | tefillin_coming_term | בִּיאָה (the coming term's reward reading) | 1 | 1 |
| query | tefillin_head_hides | לְזִכָּרוֹן (the head's four hides in one hide housing) | 1 | 1 |
| query | tefillin_material | בְּפִיךָ (what the passages may be written and sewn with) | 1 | 1 |
| query | tefillin_on_festival | מימים ולא כל ימים (from days — and not all days) | 1 | 1 |
| query | tefillin_placement_height | קִבֹּרֶת (where on the arm — the hand word's registers) | 1 | 1 |
| query | tefillin_positives_census | שְׁמוֹנֶה עֲשֵׂה (how many positive commands ride the four passages) | 1 | 1 |
| query | tefillin_slot | שערו היה נראה בין ציץ למצנפת (his hair showed between plate and turban) | 1 | 1 |
| query | tefillin_time_shabbat | יָמִים שֶׁהֵן עַצְמָן אוֹת (are Shabbat and festivals tefillin time) | 1 | 1 |
| query | telling_lifting | מַגְבִּיהַּ (what is lifted at the naming — and what never) | 1 | 1 |
| query | telling_pointing | זֶה (the this word needs pointing — the blind at the telling) | 1 | 1 |
| query | telling_self_view | בַּעֲבוּר זֶה עָשָׂה יְהוָה לִי (every generation views itself as leaving) | 1 | 1 |
| query | temperance_source | לֹא תַעֲלֶה בְמַעֲלֹת (the temperance in judgment juxtaposition) | 1 | 1 |
| query | temple_furniture_replica | שלחן כנגד שלחן מנורה כנגד מנורה (a table matching the Table, a candelabrum matching the C… | 1 | 1 |
| query | temple_mount_conduct | שַׁל נְעָלֶיךָ (the mount's conduct list from remove your shoe) | 1 | 1 |
| query | temple_service_blessing | ברכו את העם ברכה אחת (they blessed the people one blessing) | 1 | 1 |
| query | temple_swarmer_removal | שרץ שנמצא במקדש (a swarmer found in the Temple) | 1 | 1 |
| query | temurah_altar_holy_vs_upkeep | שֶׁקָּדְשֵׁי מִזְבֵּחַ עוֹשִׂים תְּמוּרָה (the altar's consecrations make substitutes — r… | 1 | 1 |
| query | temurah_birds_meal_offerings | הָעוֹפוֹת וְהַמְּנָחוֹת (the birds and the meal offerings — round 46, the Behar-Bechukota… | 1 | 1 |
| query | temurah_cattle_for_flock | מְמִירִין מִן הַבָּקָר עַל הַצֹּאן (they substitute cattle for flock — round 46, the Beha… | 1 | 1 |
| query | temurah_community_offerings | וְקָרְבְּנוֹת הַצִּבּוּר אֵינָם עוֹשִׂים תְּמוּרָה (and the community's offerings make no… | 1 | 1 |
| query | temurah_consecrated_died | וְאִם מֵתוּ יִקָּבְרוּ (and if they died they are buried — round 47, the topic routed doc… | 1 | 1 |
| query | temurah_female_for_olah_bore_male | הַמַּפְרִישׁ נְקֵבָה לְעוֹלָה (one setting aside a female for an olah — round 47, the top… | 1 | 1 |
| query | temurah_firstborn_tithe_redemption | חוּץ מִן הַבְּכוֹר וּמִן הַמַּעֲשֵׂר (except the firstborn and the tithe — round 47, the … | 1 | 1 |
| query | temurah_firstborn_tithe_substitute | הֲרֵי אֵלּוּ כִּבְכוֹר וּכְמַעֲשֵׂר (these are as firstborn and as tithe — round 47, the … | 1 | 1 |
| query | temurah_formulas | הֲרֵי זוֹ תַחַת זוֹ (this instead of that — round 47, the topic routed docket supplement) | 1 | 1 |
| query | temurah_holiness_on_permanent_blemish | שֶׁהַקְּדֻשָּׁה חָלָה עַל בַּעֲלַת מוּם קָבוּעַ (the holiness lands on a permanent blemis… | 1 | 1 |
| query | temurah_inadvertent_as_deliberate | עָשָׂה שׁוֹגֵג כְּמֵזִיד בַּתְּמוּרָה (inadvertent as deliberate in substitution — round … | 1 | 1 |
| query | temurah_limbs_embryos | אֵין מְמִירִין אֵבָרִים בְּעֻבָּרִים (no substituting limbs for embryos — round 47, the t… | 1 | 1 |
| query | temurah_one_for_a_hundred | אֶחָד בְּמֵאָה וּמֵאָה בְּאֶחָד (one for a hundred and a hundred for one — round 46, the … | 1 | 1 |
| query | temurah_outwitting_firstborn | כֵּיצַד מַעֲרִימִים עַל הַבְּכוֹר (how does one outwit the firstborn — round 47, the topi… | 1 | 1 |
| query | temurah_penalty | מוּמָר וְסוֹפֵג אֶת הָאַרְבָּעִים (substituted, and he receives the forty — round 46, the… | 1 | 1 |
| query | temurah_priest_substitutes_firstborn | אֵין הַכֹּהֲנִים מְמִירִים… בִּבְכוֹר (the priests do not substitute the firstborn — roun… | 1 | 1 |
| query | temurah_public_or_partners | הַצִּבּוּר וְהַשֻּׁתָּפִים (the public and the partners — round 46, the Behar-Bechukotai … | 1 | 1 |
| query | temurah_shelamim_offspring_class | וְלַד שְׁלָמִים (a peace offering's offspring — round 47, the topic routed docket supplem… | 1 | 1 |
| query | temurah_substitute_makes_substitute | וְלֹא תְמוּרָה עוֹשָׂה תְמוּרָה (and no substitute makes a substitute — round 47, the top… | 1 | 1 |
| query | temurah_substitute_of_olah_and_shelamim | תְּמוּרַת עוֹלָה וּתְמוּרַת שְׁלָמִים (the substitute of an olah and of a peace offering … | 1 | 1 |
| query | temurah_temple_upkeep | קָרְבְּנוֹת בֶּדֶק הַבַּיִת (Temple upkeep offerings — round 46, the Behar-Bechukotai doc… | 1 | 1 |
| query | temurah_two_males_born | יָלְדָה שְׁנֵי זְכָרִים (she bore two males — round 47, the topic routed docket supplemen… | 1 | 1 |
| query | temurah_unnamed_object | תַּחַת חַטָּאת לֹא אָמַר כְּלוּם (instead of a sin offering — he said nothing — round 47,… | 1 | 1 |
| query | temurah_unspecified_consecration | שֶׁסְּתָם הֶקְדֵּשׁוֹת לְבֶדֶק הַבַּיִת (unspecified consecrations to the upkeep — round … | 1 | 1 |
| query | temurah_utterance_order | הָאוֹמֵר וְלָדָהּ שֶׁל זוֹ עוֹלָה (one saying: her offspring is an olah — round 47, the t… | 1 | 1 |
| query | temurah_who_substitutes | הַכֹּל מְמִירִים (all substitute — round 46, the Behar-Bechukotai docket) | 1 | 1 |
| query | temurah_whole_for_blemished | מִן הַתְּמִימִים עַל בַּעֲלֵי מוּמִין (the whole for the blemished — round 46, the Behar-… | 1 | 1 |
| query | tend_burn_order | בבקר בבקר בהיטיבו את הנרות (in the morning, in the morning, when he tends the lamps) | 1 | 1 |
| query | tent_uncleanness | tent uncleanness — the row’s question | 1 | 1 |
| query | tereifa_ox_trial | שׁוֹר טְרֵפָה (the mortally flawed ox or owner at trial) | 1 | 1 |
| query | terumah_portion_for_betrothed | מֶחֱצָה חֻלִּין וּמֶחֱצָה תְרוּמָה (half common and half terumah — the portion — round 45… | 1 | 1 |
| query | tevel_eating_measure | כַּמָּה יֹאכַל מִן הַטֶּבֶל (how much untithed produce to be liable — round 45, the Emor … | 1 | 1 |
| query | theft_agency | וּטְבָחוֹ אוֹ מְכָרוֹ (liability when another slaughters or sells for the thief) | 1 | 1 |
| query | theft_payment | תַּשְׁלוּמֵי כֶפֶל (the theft payment ladder) | 1 | 2 |
| query | theft_utterance_scope | דבר הלמד מענינו (a matter derived from its context) | 1 | 1 |
| query | thigh_bone_grid | קולית נבלה וקולית השרץ הנוגע בהן סתומים טהורים (the carcass''s and the swarmer''s thigh b… | 1 | 1 |
| query | third_confession_formula | Third confession formula — a query row of the the Day of Atonement service docket (round … | 1 | 1 |
| query | third_day_discharge_sinai | היו נכונים לשלשת ימים (be ready for three days) | 1 | 1 |
| query | third_loaf_yitma | אינו אומר טמא אלא יטמא (it does not say impure but shall render impure) | 1 | 1 |
| query | three_judges_source | שְׁלֹשָׁה אֱלֹהִים (which recorded derivation grounds the three judge court) | 1 | 1 |
| query | three_olives_three_oils | שְׁלשָׁה זֵיתִים וּבָהֶן שְׁלשָׁה שְׁלשָׁה שְׁמָנִים (three olives with three oils each —… | 1 | 1 |
| query | three_prayers_source | תפלות אבות תקנום… תפלות כנגד תמידין תקנום (the patriarchs instituted the prayers... the p… | 1 | 1 |
| query | three_time_chazakah | והוא דאיתחזק תלתא זימני (and that is when it is established three times) | 1 | 1 |
| query | timing_prohibited | Timing prohibited — a query row of the Ki Tisa exam (2026-09-01; the stub cleared 2026-09… | 1 | 2 |
| query | tithe_passing_export | עברה עברה מבכור (passing passing derived from the firstborn) | 1 | 1 |
| query | tochacha_reading_interruption | אֵין מַפְסִיקִין בַּקְּלָלוֹת (no interruption in the curses — round 46, the Behar-Bechuk… | 1 | 1 |
| query | todah_flour_total | חָמֵשׁ סְאִין יְרוּשַׁלְמִיּוֹת (the thanksgiving flour total) | 1 | 1 |
| query | todah_leavened_count | חָמֵץ (how many thanksgiving loaves are leavened) | 1 | 1 |
| query | todah_loaf_challah | חַלָּה (dough gift liability of todah loaves) | 1 | 1 |
| query | todah_offspring | וְלַד תּוֹדָה (offspring and substitutes of a thanks offering) | 1 | 1 |
| query | torah_blessing_source | וְאֶתְּנָה לְךָ אֶת לֻחֹת הָאֶבֶן (the Torah blessing from the giving pair) | 1 | 1 |
| query | tosefet_fences | שַׁבָּתוֹן שַׁבַּת־קֹדֶשׁ (adding from the weekday at entry and exit) | 1 | 1 |
| query | totafot_compartments | לְטֹטָפֹת (how many compartments — and from where) | 1 | 1 |
| query | town_court_minimum | עִיר שֶׁל מָאתַיִם וּשְׁלֹשִׁים (how many residents earn a town its lesser court) | 1 | 1 |
| query | transferred_intent_liability | נִתְכַּוֵּן לַהֲרֹג אֶת זֶה (killing the wrong victim) | 1 | 1 |
| query | travelers_ruse | ירחיב לו את הדרך כדרך שעשה יעקב אבינו לעשו (let him widen the road for him, as our father… | 1 | 1 |
| query | tribal_double_portion | אפרים ומנשה כראובן ושמעון יהיו לי ("Ephraim and Manasseh shall be to me like Reuben and S… | 1 | 1 |
| query | tumah_awareness_count | יְדִיעוֹת הַטֻּמְאָה (the tumah awarenesses' census) | 1 | 1 |
| query | tumah_hidden_variable | וְנֶעְלַם מִמֶּנּוּ (which hiddenness triggers) | 1 | 1 |
| query | tumah_in_courtyard_exit | נִטְמָא בָּעֲזָרָה (became unclean inside the court) | 1 | 1 |
| query | tunic_atonement | כתונת מכפרת על שפיכות דם (the tunic atones for bloodshed) | 1 | 1 |
| query | tunneler_payment | נִדּוֹן עַל שֵׁם סוֹפוֹ (the tunneler's payment liability) | 1 | 2 |
| query | twenty_three_derivation | עֵדָה שׁוֹפֶטֶת (how the twenty three judge bench is counted out) | 1 | 1 |
| query | twilight_census | נִבְרְאוּ בְּעֶרֶב שַׁבָּת בֵּין הַשְּׁמָשׁוֹת (created on the eve of the Sabbath at twil… | 1 | 1 |
| query | two_atzeret_lambs_block | שְׁנֵי כִבְשֵׂי עֲצֶרֶת מְעַכְּבִין (the two Atzeret lambs block each other — round 45, t… | 1 | 1 |
| query | two_bans_one_karet | שני לאוין וכרת אחד חלק חטאת ביניהן (two prohibitions and one karet — the sin offering div… | 1 | 1 |
| query | two_bought_cow_and_calf | שְׁנַיִם שֶׁלָּקְחוּ פָרָה וּבְנָהּ (two who bought a cow and her calf — round 45, the Em… | 1 | 1 |
| query | two_brothers_two_sisters | Two brothers two sisters — a query row of the the levirate docket (round 44; the Hebrew o… | 1 | 1 |
| query | two_calves_then_cow | שָׁחַט שְׁנֵי בָנֶיהָ וְאַחַר כָּךְ שְׁחָטָהּ (slaughtered her two calves and then her — … | 1 | 1 |
| query | two_goats_indispensable | Two goats indispensable — a query row of the the Day of Atonement service docket (round 4… | 1 | 1 |
| query | two_groups_one_lamb | עַל־הַבָּתִּים (one lamb eaten by two groups) | 1 | 1 |
| query | two_loaves_oil_frankincense | שְׁתֵּי הַלֶּחֶם (the two loaves — oil and frankincense — round 45, the Emor docket) | 1 | 1 |
| query | two_loaves_waving_placement | נוֹתֵן שְׁתֵּי הַלֶּחֶם עַל גַּבֵּי שְׁנֵי כְבָשִׂים (he puts the two loaves on the two l… | 1 | 1 |
| query | two_thousand_source | אַל־יֵצֵא אִישׁ מִמְּקֹמוֹ (where the two thousand cubits are written) | 1 | 1 |
| query | tzevaot_erasure | צְבָאוֹת (is the Hosts name erasable — the dispute and its ruling) | 1 | 1 |
| query | uncircumcised_eats_terumah | עָרֵל אֵינוֹ אוֹכֵל בַּתְּרוּמָה (the uncircumcised does not eat terumah — round 45, the … | 1 | 1 |
| query | uncircumcised_rite_scope | כׇּל־עָרֵל (which rites all uncircumcised disqualifies) | 1 | 1 |
| query | uncircumcised_slave_keeping | מקיימין עבדים שאינם מלין (may one keep uncircumcised slaves) | 1 | 1 |
| query | unclaimed_wage_violation | Unclaimed wage violation — a query row of the holy shall you be docket (round 44; the Heb… | 1 | 1 |
| query | unconditional_guarantor | תנה אתו על ידי ואני אשיבנו ("give him into my hand and I will return him") | 1 | 1 |
| query | undecided_census | אֵין לָהֶן הֶכְרֵעַ (the tradition's census of undecidable verses) | 1 | 1 |
| query | undefined_claim_oath | דָּבָר שֶׁבְּמִדָּה (an oath on an undefined amount) | 1 | 1 |
| query | under_age_offered_outside | מְחֻסַּר זְמָן שֶׁהִקְרִיבוֹ בַּחוּץ (the under age offered outside — round 45, the Emor … | 1 | 1 |
| query | unequal_goats_validity | Unequal goats validity — a query row of the the Day of Atonement service docket (round 44… | 1 | 1 |
| query | unfit_animal_offered_outside | Unfit animal offered outside — a query row of the outside slaughter docket (round 44; the… | 1 | 1 |
| query | unintentional_kill_payments | שֶׁלֹּא בְּכַוָּנָה (the thirty and the ransom when the killing was unintentional) | 1 | 1 |
| query | union_ban | להיות לך לאלהים ולזרעך אחריך ("to be God to you and to your seed after you") | 1 | 1 |
| query | unload_duty | עָזֹב תַּעֲזֹב (the unloading duty) | 1 | 4 |
| query | unvested_priest | בזמן שבגדיהם עליהם כהונתם עליהם (while their vestments are on them, their priesthood is o… | 1 | 1 |
| query | unwashed_death | ירחצו מים ולא ימותו (they shall wash with water, that they die not) | 1 | 1 |
| query | unwitting_parent_wound | חוֹבֵל בְּאָבִיו בְּשׁוֹגֵג (exile for the unwitting parent wounder) | 1 | 1 |
| query | utterance_oath_count | שְׁבוּעוֹת שְׁתַּיִם שֶׁהֵן אַרְבַּע (the utterance oaths' census) | 1 | 1 |
| query | vain_false_utterance | שוא ושקר בדיבור אחד נאמרו (vain and false were spoken in one utterance) | 1 | 1 |
| query | vav_pillars_witness | וָוֵי הָעַמֻּדִים (the hooks of the pillars — the letter's own name as the script witness) | 1 | 1 |
| query | verbal_analogy_license | גְּזֵרָה שָׁוָה (a verbal analogy may not be reasoned fresh — received only) | 1 | 1 |
| query | verdict_conclusion | verdict conclusion — the row’s question | 1 | 1 |
| query | verse_as_incantation | הַלּוֹחֵשׁ עַל הַמַּכָּה (one who whispers over a wound) | 1 | 1 |
| query | vessel_rest | שְׁבִיתַת כֵּלִים (must one's vessels rest) | 1 | 1 |
| query | vestment_personal_use | לא היו ישנים בבגדי קודש (they did not sleep in sacred garments) | 1 | 1 |
| query | village_house_definition | שְׁתֵּי חֲצֵרוֹת שֶׁל שְׁנֵי שְׁנֵי בָתִּים (two courtyards of two houses each — round 46… | 1 | 1 |
| query | village_house_status | בָּתֵּי הַחֲצֵרִים (the houses of the open villages — round 46, the Behar-Bechukotai dock… | 1 | 1 |
| query | visited_sarah_status | פקדונות הרי הן כזכרונות (visitings are like remembrances) | 1 | 1 |
| query | vow_in_idol_name | הַנּוֹדֵר בִּשְׁמוֹ (vowing in an idol's name) | 1 | 1 |
| query | vow_normalization | הֲרֵי עָלַי מִנְחָה מִן שְׂעֹרִים (the malformed minchah vow) | 1 | 1 |
| query | vow_opened_by_our_verses | Vow opened by our verses — a query row of the holy shall you be docket (round 44; the Heb… | 1 | 1 |
| query | wage_collection_windows | Wage collection windows — a query row of the holy shall you be docket (round 44; the Hebr… | 1 | 1 |
| query | wage_paid_in_kind_refused | Wage paid in kind refused — a query row of the holy shall you be docket (round 44; the He… | 1 | 1 |
| query | walking_acquisition | קום התהלך בארץ ("arise, walk the land") | 1 | 1 |
| query | walled_city_buyer_hides | הִתְקִין הִלֵּל הַזָּקֵן (Hillel the Elder ordained — round 46, the Behar-Bechukotai dock… | 1 | 1 |
| query | walled_city_house_given_as_gift | וְאֶחָד שֶׁנִּתַּן לוֹ מַתָּנָה (and one to whom it was given as a gift — round 46, the B… | 1 | 1 |
| query | walled_city_house_redemption_window | גוֹאֵל מִיָּד וְגוֹאֵל כָּל שְׁנֵים עָשָׂר חֹדֶשׁ (redeems at once and through twelve mon… | 1 | 1 |
| query | walled_city_intercalated_year | לְהָבִיא חֹדֶשׁ הָעִבּוּר (to include the intercalary month — round 46, the Behar-Bechuko… | 1 | 1 |
| query | walled_city_year_count_start | מִשָּׁעָה שֶׁמָּכַר לוֹ (from the hour he sold it — round 46, the Behar-Bechukotai docket) | 1 | 1 |
| query | watches_equal_at_atzeret | הֵילָךְ מַצָּה הֵילָךְ חָמֵץ ("here is matzah, here is leaven" — the watches at Atzeret —… | 1 | 1 |
| query | watchings_night | לֵיל שִׁמֻּרִים (the guarded night suspends the pairs concern) | 1 | 1 |
| query | wave_required_list | אלו טעונין תנופה ואין טעונין הגשה (these require waving and do not require presentation) | 1 | 1 |
| query | waving_day_after_destruction | יוֹם הָנֵף כֻּלּוֹ אָסוּר (the whole waving day forbidden — after the destruction — round… | 1 | 1 |
| query | waving_geography | Waving geography — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09… | 1 | 1 |
| query | waving_motions | Waving motions — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-0… | 1 | 1 |
| query | waving_required | Waving required — a query row of the Tetzaveh exam (2026-09-01; the stub cleared 2026-09-… | 1 | 2 |
| query | weapon_assessment | בְּאֶבֶן אוֹ בְאֶגְרֹף (whether the striking item must reach the court) | 1 | 1 |
| query | weighing_protocol | הקדוש ברוך הוא יודע הכרעות (the Holy One knows the tippings) | 1 | 1 |
| query | which_token_yields | מְנָהָנֵי מִילֵי ("from where are these words" — the derivation question) | 1 | 2 |
| query | who_is_bound | לָזֶה וְלָזֶה נֶאֶמְרָה ("said to both" — the repeated at-Sinai frame) | 1 | 8 |
| query | who_is_the_maidservant | Who is the maidservant — a query row of the holy shall you be docket (round 44; the Hebre… | 1 | 1 |
| query | whole_day_leper_purification | ולטהרת המצורע (and for the leper's purification) | 1 | 1 |
| query | why_the_beast_dies | Why the beast dies — a query row of the the court's death penalties docket (round 44; the… | 1 | 1 |
| query | wick_permitted | wick permitted — the row’s question | 1 | 3 |
| query | widow_and_divorcee_lashes | אַלְמָנָה וּגְרוּשָׁה (a widow who is also a divorcee — the lashes count — round 45, the … | 1 | 1 |
| query | widow_to_high_priest_war | אַלְמָנָה לְכֹהֵן גָּדוֹל (a widow married to a high priest — the war return — round 45, … | 1 | 1 |
| query | widowed_from_forbidden_marriage | נִתְאַרְמְלוּ אוֹ נִתְגָּרְשׁוּ (widowed or divorced from the forbidden union — round 45,… | 1 | 1 |
| query | wife_brought_slaves_to_priest | הִכְנִיסָה לוֹ עֲבָדִים (she brought him slaves — the priest's wife — round 45, the Emor … | 1 | 1 |
| query | wilderness_sanctification | קדשו בכורות במדבר (were the firstborn sanctified in the wilderness) | 1 | 1 |
| query | willow_of_field | עֲרָבָה שֶׁל בַּעַל (a willow of the field — round 45, the Emor docket) | 1 | 1 |
| query | willow_rite_on_sabbath | מְלַקְּטִין אוֹתָן מֵעֶרֶב שַׁבָּת (gathered from the Sabbath eve — the willow rite — rou… | 1 | 1 |
| query | witch_death_mode | מיתתן במה (their death — by which mode) | 1 | 1 |
| query | witch_gender_scope | מכשפה אחד האיש ואחד האשה (the witch — whether man or woman) | 1 | 1 |
| query | withdrawal_window | מִהְיוֹת מִשֶּׂה (until when a registrant may withdraw) | 1 | 1 |
| query | witness_fit | וְאֵלּוּ הֵן הַפְּסוּלִין (witness fitness) | 1 | 2 |
| query | woman_and_daughter_scope | Woman and daughter scope — a query row of the the court's death penalties docket (round 4… | 1 | 1 |
| query | women_and_the_razor_bans | Women and the razor bans — a query row of the holy shall you be docket (round 44; the Heb… | 1 | 1 |
| query | women_grace | בְּתֵת ה׳ לָכֶם בָּעֶרֶב בָּשָׂר (women and the Grace — the time bound challenge and the … | 1 | 1 |
| query | women_kiddush | זָכוֹר וְשָׁמוֹר (women owe kiddush by Torah law — the keep remember pair) | 1 | 1 |
| query | women_pesach_duty | לְפִי נַפְשֹׁת (women at the first and second Passover) | 1 | 1 |
| query | women_slaves_minors_sukkah | נָשִׁים וַעֲבָדִים וּקְטַנִּים פְּטוּרִים מִן הַסֻּכָּה (women, slaves, and minors exempt… | 1 | 1 |
| query | women_timebound_engine | הֻקְּשָׁה כָּל הַתּוֹרָה לִתְפִלִּין (the women's-exemption engine on the mouth clause) | 1 | 1 |
| query | wood_donation_minimum | הֲרֵי עָלַי עֵצִים (the wood vow's floor) | 1 | 1 |
| query | wood_pile_count | מַעֲרָכוֹת (the daily wood pile count on the altar) | 1 | 1 |
| query | wrong_intent_fitness | שֶׁלֹּא לִשְׁמָן (slaughtered not for their own sake — the fitness question) | 1 | 4 |
| query | yavam_feeds_terumah | הַיָּבָם אֵינוֹ מַאֲכִיל בַּתְּרוּמָה (the levir does not feed terumah — round 45, the Em… | 1 | 1 |
| query | year_seam_third | בְּצֵאת הַשָּׁנָה (the year seam at the ingathering — the one third growth threshold) | 1 | 1 |
| query | yellow_hair_turned_dispute | שער צהוב דק (thin yellow hair) | 1 | 1 |
| query | yevamah_maamar_then_appointed | שׁוֹמֶרֶת יָבָם שֶׁעָשָׂה בָהּ מַאֲמָר (the levirate widow after the levirate betrothal —… | 1 | 1 |
| query | yireh_counter_exemplar | יִרְאֶה / יֵרָאֶה (the see/be seen revocalization — the equal forms counter exemplar) | 1 | 1 |
| query | yk_affliction_warning | שַׁבַּת שַׁבָּתוֹן (the affliction's warning learned by analogy) | 1 | 1 |
| query | yk_reading_protocol | Yk reading protocol — a query row of the the Day of Atonement service docket (round 44; t… | 1 | 1 |
| query | yk_shabbat_trimming | קְנִיבַת יָרָק (trimming vegetables when Yom Kippur falls on Shabbat) | 1 | 1 |
| query | yom_kippur_forbidden_list | יוֹם הַכִּפּוּרִים אָסוּר בַּאֲכִילָה וּבִשְׁתִיָּה (Yom Kippur forbidden in eating and d… | 1 | 1 |
| query | yom_kippur_hp_preparation | שִׁבְעַת יָמִים (the high priest before Yom Kippur) | 1 | 1 |
| query | young_men_parse | נַעֲרֵי בְּנֵי יִשְׂרָאֵל (the young men's offerings — the indeterminate antecedent) | 1 | 1 |
| query | yovel_blast_obligation_scope | כָּךְ כָּל יָחִיד וְיָחִיד חַיָּב (so every individual is obligated — round 46, the Behar… | 1 | 1 |
| query | yovel_blast_order | סֵדֶר תְּקִיעוֹת (the order of blasts — round 46, the Behar-Bechukotai docket) | 1 | 1 |
| query | yovel_shofar_of_a_cow | חוּץ מִשֶּׁל פָּרָה (except the cow's — the disqualified shofar — round 46, the Behar-Bec… | 1 | 1 |
| query | zealous_timing | זריזין מקדימין למצות (the zealous are early to commandments) | 1 | 1 |
| query | zomemim_execution_timing | עַד שֶׁיִּגָּמֵר הַדִּין (until the verdict is finished — the perjured — round 45, the Em… | 1 | 1 |
| query | zomemim_son_of_divorcee | בֶּן גְּרוּשָׁה אוֹ בֶן חֲלוּצָה ("a son of a divorcee or of a released widow" — the perj… | 1 | 1 |
| query | zonah_definition | אֵין זוֹנָה אֶלָּא (the zonah defined — round 45, the Emor docket) | 1 | 1 |
| ruling_scope | deed_without_ruling | הֶעְלֵם דָּבָר עִם שִׁגְגַת הַמַּעֲשֶׂה (a deed slip without a ruling) | 1 | 1 |
| ruling_scope | removed_after_sin | עָבַר מִמְּשִׁיחוּתוֹ (removed from office after the sin) | 1 | 1 |
| ruling_scope | self_ruled_self_acted | הוֹרָה בִּפְנֵי עַצְמוֹ (ruled and acted alone) | 1 | 1 |
| said | on_that_condition | עַל מְנָת כֵּן אֲנִי עוֹשֶׂה ("on that condition I act" — full acceptance of the warning) | 1 | 1 |
| sale | minus_one_hundredth | חוּץ מֵאֶחָד מִמֵּאָה שֶׁבּוֹ (short one hundredth of it) | 1 | 1 |
| scope | carrying_only | הַמּוֹצִיא מֵרְשׁוּת לִרְשׁוּת (carrying between domains only) | 1 | 1 |
| seen_by | court_itself | רָאוּהוּ בֵית דִּין (the court itself saw it) | 1 | 1 |
| sequence | cow_first | שָׁאַל אֶת הַפָּרָה וְאַחַר כָּךְ (the cow borrowed first) | 1 | 1 |
| service | embrace_kiss | הַמְגַפֵּף וְהַמְנַשֵּׁק (embracing and kissing) | 1 | 1 |
| service | roasting_washing | צְלִיָּתוֹ וַהֲדָחַת קְרָבָיו (its roasting and the washing of its intestines) | 1 | 1 |
| service | slaughter_sprinkle_fats | שְׁחִיטָתוֹ וּזְרִיקַת דָּמוֹ (its slaughter, blood sprinkling, intestine cleaning, fat b… | 1 | 1 |
| service | temple_style | אֶחָד הַזּוֹבֵחַ (slaughter and its Temple style kin) | 1 | 1 |
| situation | asleep_at_nightfall | מִי שֶׁיָּשֵׁן בַּדֶּרֶךְ וְלֹא יָדַע שֶׁחֲשֵׁכָה (asleep on the road, unaware of nightfa… | 1 | 1 |
| slaughtered_for | eaters_and_non | לְאוֹכְלָיו וְשֶׁלֹּא לְאוֹכְלָיו (for eaters and non eaters) | 1 | 1 |
| slaughtered_for | non_eaters_only | שֶׁלֹּא לְאוֹכְלָיו (not for its eaters) | 1 | 1 |
| speech | remind_deeds | זְכֹר מַעֲשֶׂיךָ הָרִאשׁוֹנִים (remember your former deeds) | 1 | 1 |
| speech | remind_fathers_deeds | זְכֹר מַעֲשֵׂה אֲבוֹתֶיךָ (remember your fathers'' deeds) | 1 | 1 |
| stage | intent_only | הַחוֹשֵׁב לִשְׁלֹחַ יָד (intended misuse, no act yet) | 1 | 1 |
| stage | trial_open | מַשָּׂא וּמַתָּן (the trial's deliberation stage) | 1 | 1 |
| subject | generation_of_the_dispersion | דּוֹר הַפַּלָּגָה (the generation of the dispersion (Babel)) | 1 | 1 |
| subject | men_of_sodom | אַנְשֵׁי סְדוֹם (the men of Sodom) | 1 | 1 |
| subject | the_wicked_in_gehinom | רְשָׁעִים בְּגֵיהִנֹּם (the wicked in Gehinnom) | 1 | 1 |
| target | converts_son | בֶן גֵּרִים (a convert's son) | 1 | 1 |
| target | penitent | בַעַל תְּשׁוּבָה (a penitent) | 1 | 1 |
| temple | second_temple | מִקְדָּשׁ שֵׁנִי (the Second Temple) | 1 | 1 |
| testified | money_debt | שֶׁחַיָּב לַחֲבֵרוֹ מָאתַיִם זוּז (that he owes two hundred zuz) | 1 | 1 |
| times | repeated | אֲפִלּוּ אַרְבָּעָה וַחֲמִשָּׁה פְעָמִים (even four and five times) | 1 | 1 |
| token | every_tree | מִכֹּל עֵץ הַגָּן ("of every tree of the garden" — the robbery leg) | 1 | 1 |
| token | vayetzav | וַיְצַו ("and He commanded" — the disputed token (courts vs idolatry)) | 1 | 1 |
| use | ritual_immersion | מִקְוֶה (use as a mikveh (ritual immersion pool)) | 1 | 1 |
| via | hand_or_teeth | זוֹ בָזוֹ אוֹ בְשִׁנָּיו (by hand or teeth — no implement) | 1 | 1 |
| vow | no_benefit_from_seed_of_abraham | שֶׁאֵינִי נֶהֱנֶה לְזֶרַע אַבְרָהָם (konam vow — no benefit from the seed of Abraham) | 1 | 1 |
| vow | no_benefit_from_sons_of_noah | קוֹנָם שֶׁאֵינִי נֶהֱנֶה לִבְנֵי נֹחַ (konam vow — no benefit from the sons of Noah) | 1 | 1 |
| water_body | great_sea | הַיָּם הַגָּדוֹל (the Great Sea (the Mediterranean) — R. Yehudah's carve out) | 1 | 0 |
| amenity | near_town | סְמוּכָה לָעִיר (near the town) | 0 | 0 |
| amenity | watch_hut | שׁוֹמֵירָה (a watch hut) | 0 | 0 |
| dish | helmeted_kid | גְּדִי מְקֻלָּס (the helmeted kid) | 0 | 1 |
| judges | 1 | דַּיָּן אֶחָד (one judge) | 0 | 4 |
| length_to_width | over_by_cubit | יָתֵר עַל רָחְבָּהּ אֲפִלּוּ אַמָּה אַחַת (length exceeds width even by one cubit (R. Eli… | 0 | 0 |
| made_for | oneself | לְעַצְמוֹ (made for oneself) | 0 | 0 |
| moment | from_hour_six | מִשֵּׁשׁ שָׁעוֹת (from the sixth hour of the fourteenth onward) | 0 | 1 |
| petitioner | private_person | a private petitioner — the oracle does not answer | 0 | 1 |
| uncertain | victim_alive | סָפֵק חַי סָפֵק מֵת (doubt alive, doubt dead) | 0 | 1 |
| uncertain | victim_jewish | סָפֵק נָכְרִי סָפֵק יִשְׂרָאֵל (doubt gentile, doubt Jew) | 0 | 1 |
| uncertain | victim_present | סָפֵק הוּא שָׁם סָפֵק אֵינוֹ שָׁם (doubt he is there, doubt he is not) | 0 | 1 |
| wearer | princes_sons | בְנֵי מְלָכִים (princes' sons — the prevalent case; and anyone (ba hoveh)) | 0 | 1 |
| witnesses | 1 | עֵד אֶחָד (one witness) | 0 | 4 |

## 3. The effects — what a law writes on a ledger, sorted by writes on the main tape

*Ledger op* is the shape of the entry: status, heaven (a divine promise or decree held open), debit, transfer, timer, body, block, destroy.

| effect | ledger op | English | writes on the main tape | daemons naming it in a watch | quoted uses in the Python |
|---|---|---|---|---|---|
| begotten | status | begotten — the STATUS every birth of the stretch writes on the child, with the parent as … | 72 | 5 | 127 |
| name_given | status | a name given — the STATUS the naming act writes on the named: 'and she called his name Mo… | 62 | 5 | 87 |
| commanded | debit | commanded — the DEBIT a SPEC writes on its addressee: the census commanded (Num 1:2-3), t… | 54 | 69 | 362 |
| encamped_at | status | encamped at — the STATUS the journey writes on the people's position: 'and the sons of Is… | 44 | 18 | 59 |
| musaf_owed | debit | the additional offering owed — the PERIOD TIMER of the altar for each appointed day: 'the… | 36 | 7 | 43 |
| counted | status | counted — the STATUS the run writes with THE NUMBER: 'and all the counted were six hundre… | 22 | 14 | 126 |
| circumcision_due | debit | circumcision due — the DEBIT the command writes on every male of the house, and the per p… | 22 | 2 | 61 |
| wife_taken | status | the wife taken — the STATUS the marriage formula writes on the pair: 'and he took Rebekah… | 19 | 9 | 78 |
| plea_made | status | a plea made — the STATUS a spoken request writes on the one asked, with no close of its o… | 18 | 22 | 58 |
| conceived | status | conceived — the STATUS the union writes on Hagar: 'and he went in to Hagar, and she conce… | 15 | 3 | 24 |
| plague_struck | heaven | plague struck — the HEAVEN entry the calf's close writes on the people: 'and the LORD pla… | 13 | 7 | 90 |
| heart_hardened | status | the heart hardened — the STATUS on Pharaoh at the fifteen seats of the ink census (the ve… | 13 | 1 | 22 |
| wept | status | wept — the STATUS the weeping writes on Esau: 'and Esau lifted his voice and wept' — Bere… | 12 | 8 | 46 |
| dedication_offered | status | the dedication offered — the STATUS each prince's day writes on him with HIS DAY and his … | 12 | 1 | 7 |
| accepted | heaven | accepted for him — the offering's acceptance state | 9 | 113 | 1803 |
| buried | status | buried — the STATUS the burial writes on the dead and closes on the mourner: 'and after t… | 9 | 9 | 91 |
| altar_built | status | an altar built — the STATUS the building writes on the altar, the builder the counterpart… | 8 | 3 | 25 |
| sent_out | transfer | sent out — the TRANSFER Pharaoh's release writes on the people: 'rise, go out from among … | 8 | 5 | 25 |
| reigned_in_edom | status | reigned in Edom — the STATUS the kings' ledger writes on the kings of Edom: 'and these ar… | 8 | 2 | 8 |
| put_to_death | body | put to death — the court docket opens a capital entry (mode per the compiled law) | 7 | 29 | 209 |
| atoned_forgiven | heaven | the priest atones and the offerer is forgiven — Heaven's docket entry closes | 7 | 36 | 193 |
| refused | status | refused — the STATUS the chain refusal writes on Joseph: 'and he refused, and said to his… | 7 | 9 | 37 |
| rule_installed | status | the rule installed — the STATUS the tent's OUTPUT verse writes on the institution: the ca… | 7 | 7 | 31 |
| glory_appeared | heaven | the glory appeared — the HEAVEN entry written on the whole people when the glory of the L… | 7 | 7 | 30 |
| tested_the_lord | status | tested the LORD — the STATUS counter on the people for the trials the ink narrates: 'why … | 7 | 2 | 14 |
| invested_office | status | invested with office — the installation transaction commits: the priest holds the priesth… | 6 | 9 | 89 |
| fear_not_promised | heaven | fear not promised — the HEAVEN entry the night appearance writes on Isaac: 'I am the God … | 6 | 7 | 35 |
| land_promised | heaven | the land promised — the HEAVEN entry each promise statement writes on Abram: 'to your see… | 6 | 4 | 31 |
| land_possessed | status | the land possessed — the STATUS the conquest writes on Israel: 'and possessed his land fr… | 6 | 8 | 26 |
| day_counted | status | the day counted — the STATUS the refrain writes on the world's clock: 'and there was even… | 6 | 1 | 17 |
| set_apart_before_me | transfer | set apart before Me — the TRANSFER written on the giver's account when the willing heart'… | 6 | 1 | 17 |
| given_by_the_heart | transfer | given by the heart — the TRANSFER the donation's clause makes binding: 'take from among y… | 6 | 1 | 16 |
| bound_to_the_word | status | bound to the word — the STATUS the word formula writes on Balaam at its six seats: 'only … | 6 | 7 | 13 |
| gathered_to_his_people | status | gathered to his people — the STATUS the death notice writes: 'and he expired and was gath… | 5 | 6 | 47 |
| heaven_and_earth_witness | status | heaven and earth called to witness — the STATUS the case's evidence clause writes on Isra… | 5 | 5 | 43 |
| slain | destroy | slain — the DESTROY entry the killing writes on Abel, Cain the counterparty: 'and Cain ro… | 5 | 5 | 40 |
| charge_kept | status | the charge kept — the STATUS the ground clause writes on Abraham, dead: 'because Abraham … | 5 | 8 | 39 |
| mark_of_anger | status | the mark of anger — the STATUS Zevachim 102a reads off 4:14's 'and the anger of the LORD … | 5 | 9 | 29 |
| holding_given | transfer | a holding given — the TRANSFER the settling writes to the sons: 'and Joseph settled his f… | 5 | 5 | 26 |
| oath_sworn | status | an oath sworn — the STATUS the swearing writes on the swearer at the stretch's seats: Esa… | 5 | 2 | 19 |
| plague_removed | status | a plague removed — the STATUS the removal writes on Egypt for the four plagues Pharaoh en… | 5 | 2 | 15 |
| in_force | status | in force — the STATUS the installing act writes on an INSTITUTION (the tent, the priestho… | 5 | 6 | 14 |
| sign_in_the_flesh | status | the sign in the flesh — the STATUS the rite writes on the circumcised: 'and you shall cir… | 5 | 1 | 14 |
| blessing_promised | heaven | the blessing promised — the HEAVEN entry the ladder writes on Abram: 'and I will bless yo… | 5 | 5 | 13 |
| gathered_against | status | gathered against — the STATUS the gathering writes on the gatherers: 'and they gathered a… | 5 | 4 | 12 |
| smoked_to_the_lord | heaven | turned to smoke to the LORD — the fat parts (the covering fat, the kidneys with their fat… | 4 | 9 | 51 |
| rejoicing_before_the_lord_commanded | status | the rejoicing before the LORD commanded — the STATUS the line place_chosen_declared write… | 4 | 4 | 45 |
| tablets_delivered | transfer | the tablets delivered — the TRANSFER of the written program into Moses' hand: 'and He gav… | 4 | 3 | 40 |
| declaration_owed | debit | a declaration owed — the DEBIT the halt writes on the COURT'S DOCKET when a case arises t… | 4 | 3 | 36 |
| entered_the_covenant | status | entered the covenant — the STATUS the sprinkled blood writes on the people: 'behold the b… | 4 | 3 | 27 |
| in_custody | body | in custody — the BODY entry the giving writes on the two officers: 'and he gave them into… | 4 | 2 | 24 |
| feast_made | status | a feast made — the STATUS the feast writes on its maker: Isaac for Abimelech's party 'and… | 4 | 2 | 22 |
| fruitfulness_blessed | heaven | fruitfulness blessed — the HEAVEN entry the blessing writes on the fish, the man, and Noa… | 4 | 2 | 15 |
| land_granted | status | the land granted — the STATUS the covenant's perfect writes on the seed of Abraham: 'to y… | 4 | 4 | 15 |
| offered_burnt_and_sacrifices | status | offered a burnt offering and sacrifices — the STATUS on Jethro: 'and Jethro, Moses' fathe… | 4 | 5 | 15 |
| oracle_blessed | heaven | blessed by the oracle — HEAVEN's entry the parables write on Israel: 'how shall I curse w… | 4 | 5 | 15 |
| due_to_priest | transfer | due to the priest — a priestly portion transfers (hide, dues, minchah remainder) under it… | 3 | 27 | 169 |
| anointed | status | anointed — the STATUS the holy anointing oil writes on a person or a vessel: poured on Aa… | 3 | 2 | 67 |
| lamp_arranged | timer | the lamp arranged — the standing TIMER of the sanctuary's light: pure beaten olive oil, t… | 3 | 5 | 65 |
| confessed | status | confessed — the status entry that opens the recovery branch: the iniquity and the fathers… | 3 | 10 | 44 |
| blessings_for_hearing | heaven | the blessings for hearing — the conditional HEAVEN entry the chapter's second line writes… | 3 | 3 | 43 |
| cleaving_commanded | status | the cleaving commanded — the STATUS the line cleaving_commanded writes on Israel: 'the LO… | 3 | 3 | 32 |
| gifts_given | transfer | the gifts given — the TRANSFER the servant's two gift moments write: the ring and the two… | 3 | 3 | 29 |
| waved | status | waved before the LORD — the offering lifted forward and back, up and down: the status wri… | 3 | 6 | 27 |
| covenant_cut | status | the covenant cut — the STATUS the covenant clause writes on the community: 'behold I cut … | 3 | 3 | 26 |
| hands_feet_sanctified | status | hands and feet sanctified — the STATUS the laver writes on the priest before every servic… | 3 | 1 | 26 |
| high_places_banned | block | high places banned — the BLOCK written on the LAND's era from the day the tabernacle stoo… | 3 | 3 | 23 |
| destroyed | body | utterly destroyed — the idolatrous sacrificer's ban | 3 | 5 | 21 |
| inspected_as_commanded | status | inspected as commanded — the STATUS Moses' inspection writes on the delivered work: 'and … | 3 | 3 | 21 |
| hated | status | hated — the STATUS the brothers' seeing writes on them, thrice: 'and they hated him, and … | 3 | 1 | 20 |
| no_share_in_the_world_to_come | heaven | no share in the world to come — the HEAVEN entry Mishnah Sanhedrin 10:3 writes on three c… | 3 | 3 | 20 |
| decree_issued | debit | a decree issued — the DEBIT the king's word lays on its addressee (the midwives at 1:16; … | 3 | 2 | 19 |
| kings_smitten | status | the kings smitten — the STATUS the pursuit writes on the four kings: 'and smote them, and… | 3 | 4 | 19 |
| spirit_rested | status | the spirit rested — the STATUS the LORD's setting apart writes on the seventy elders and … | 3 | 4 | 19 |
| taken_captive | body | taken captive — the BODY entry the taking writes on Lot, the four kings the counterparty:… | 3 | 4 | 18 |
| believed | status | believed — the STATUS the two faith clauses write on the people: 'and the people believed… | 3 | 2 | 16 |
| called_on_the_name | status | called on the name — the STATUS the calling writes on Abram at the Bethel altar: 'and he … | 3 | 2 | 16 |
| oral_law_unwritten | block | the oral law unwritten — the BLOCK the covenant's medium clause writes on the two channel… | 3 | 3 | 16 |
| cities_built | status | cities built — the STATUS the table's building writes on Asshur: 'from that land Asshur w… | 3 | 3 | 15 |
| name_changed | status | the name changed — the STATUS the renaming writes on the person: 'your name shall no more… | 3 | 2 | 15 |
| seed_as_stars | heaven | seed as the stars — the HEAVEN entry the count writes on Abram: 'look now toward the heav… | 3 | 3 | 15 |
| famine | status | a famine — the STATUS the narrator writes on the land: 'and there was a famine in the lan… | 3 | 3 | 14 |
| barren | status | barren — the STATUS the doubled absence writes on Sarai: 'and Sarai was barren; she had n… | 3 | 3 | 13 |
| great_nation_promised | heaven | a great nation promised — the HEAVEN entry the call's ladder writes on Abram: 'and I will… | 3 | 3 | 11 |
| return_owed | debit | the return owed — the DEBIT the angel's command lays on Hagar: 'return to your mistress a… | 3 | 3 | 11 |
| sacrifice_offered | status | a sacrifice offered — the STATUS the Torah's first 'and he sacrificed a sacrifice' writes… | 3 | 3 | 11 |
| contending_barred | block | contending barred — the BLOCK the bypass writes on a people Israel may not war with: 'do … | 3 | 3 | 10 |
| altars_built | status | altars built — the STATUS the building writes on Balak at each stand: 'build me here seve… | 3 | 4 | 9 |
| parted | status | parted — the STATUS the separation writes on Abram and on Lot: 'and they separated each f… | 3 | 2 | 9 |
| presented_as_sister | status | presented as a sister — the STATUS Abram's request writes on Sarai: 'say, I pray you, tha… | 3 | 2 | 8 |
| remembered_by_god | status | remembered by God — the STATUS the remembering writes on Noah: 'and God remembered Noah a… | 3 | 2 | 8 |
| blessed_by_the_lord | status | blessed by the LORD — the STATUS the blessing writes on Isaac: 'and it was after the deat… | 3 | 3 | 7 |
| hand_laid | body | hands laid — the BODY act that opens every animal of the installation: 'and Aaron and his… | 3 | 1 | 7 |
| dove_returned | status | the dove returned — the STATUS each sending writes on the dove: found no rest for the sol… | 3 | 1 | 5 |
| garments_torn | status | garments torn — the STATUS the tearing writes, three times in the stretch: Reuben at the … | 3 | 1 | 4 |
| stoned | body | stoned — the death mode named in ink; for the ox, the beast's own docket entry | 2 | 17 | 156 |
| holding_owed | debit | a holding owed — the DEBIT the daughters' plea and the tent's output write on the heirs o… | 2 | 8 | 51 |
| immersed | status | immersed — the STATUS flip that closes an impurity: the zav in living water, his vessels … | 2 | 9 | 51 |
| barred_from_the_land | heaven | barred from the land — HEAVEN's BLOCK the sentence at Meribah writes on Moses and on Aaro… | 2 | 2 | 43 |
| incense_continual | timer | the continual incense — the standing TIMER of the inner altar, paired to the lamp's clock… | 2 | 3 | 42 |
| work_of_the_hand_blessed | heaven | the work of the hand blessed — the HEAVEN entry the lines hand_opening_commanded and hebr… | 2 | 2 | 40 |
| appointed_to_serve | status | appointed to serve — the STATUS the chief's appointment writes on Joseph: 'and the chief … | 2 | 6 | 39 |
| blessing_and_curse_set | status | the blessing and the curse set — the STATUS the line blessing_and_curse_set writes on Isr… | 2 | 2 | 36 |
| confined_seven_days | timer | confined seven days — the installation vigil at the door, day and night; the template for… | 2 | 6 | 35 |
| sent_outside_the_camp | status | sent outside the camp — the STATUS the send out writes on the unclean of the camp BY CLAS… | 2 | 5 | 33 |
| inheritance_barred | block | an inheritance barred — the BLOCK on the priests and the Levites in the land's division: … | 2 | 3 | 31 |
| levirate_owed | debit | the levirate owed — the DEBIT the father's word writes on the surviving brother: 'come to… | 2 | 3 | 31 |
| levite_forsaking_barred | block | the Levite's forsaking barred — the BLOCK the line profane_slaughter_permitted writes on … | 2 | 2 | 31 |
| rain_in_its_season | heaven | the rain in its season — the conditional HEAVEN entry the line second_paragraph_declared … | 2 | 2 | 31 |
| corpse_unclean_seven_days | timer | corpse unclean seven days — the TIMER the touch sets on the toucher, due the day + 7: 'he… | 2 | 3 | 30 |
| cry_heard | heaven | the cry heard — the HEAVEN entry written when the afflicted widow, orphan, or pledged poo… | 2 | 4 | 29 |
| healed | status | healed — the STATUS the healing writes on Abimelech's house: 'and God healed Abimelech an… | 2 | 4 | 29 |
| poor_tithe_owed | status | the poor man's tithe owed — the STATUS the line third_year_tithe_declared writes on Israe… | 2 | 2 | 27 |
| holy_things_in_the_gates_barred | block | the holy things in the gates barred — the BLOCK the line profane_slaughter_permitted writ… | 2 | 2 | 26 |
| arrayed_by_banners | status | arrayed by banners — the STATUS the camp's run writes on the people: 'so they camped by t… | 2 | 3 | 24 |
| became_the_lords_people_this_day | status | Israel became the LORD's people this day — the STATUS the line people_this_day_declared w… | 2 | 2 | 24 |
| burned_outside_camp | destroy | burned outside the camp — the inner sin offering's carcass (skin, flesh, head, legs, inna… | 2 | 5 | 23 |
| evil_speech_spoken | status | evil speech spoken — the STATUS Miriam's and Aaron's words write on them: 'and Miriam spo… | 2 | 2 | 23 |
| face_hidden_and_forsaken_foretold | heaven | the face hidden and the forsaking foretold — the conditional HEAVEN entry the line aposta… | 2 | 2 | 23 |
| length_of_days_on_the_land_promised | heaven | the length of days on the land promised — the conditional HEAVEN entry the line life_and_… | 2 | 2 | 23 |
| pity_barred | block | pity barred — the BLOCK the chapter's second line writes on Israel: 'your eye shall not p… | 2 | 2 | 23 |
| veil_divides | status | the veil divides — the STATUS the partition writes on the house: 'and the veil shall divi… | 2 | 2 | 23 |
| blessed_the_people | heaven | blessed the people — the HEAVEN entry written on the people by the priestly blessing: Aar… | 2 | 2 | 21 |
| firstborn_by_the_head | status | the firstborn by the head — the STATUS the birth's order writes on the twin who came out … | 2 | 2 | 19 |
| majority_decides | status | the majority decides — the STATUS written on the court's docket: the verdict follows the … | 2 | 4 | 19 |
| birthright_transferred | transfer | the birthright transferred — the TRANSFER the testament writes from the firstborn to anot… | 2 | 2 | 18 |
| envied | status | envied — the STATUS the envy writes on the Philistines: 'and the Philistines envied him' … | 2 | 2 | 17 |
| olah_offered | status | burnt offerings offered — the STATUS the first offering on an altar writes on Noah: 'and … | 2 | 2 | 17 |
| sentence_pronounced | status | the sentence pronounced — the STATUS the father in law's word writes on the accused: 'bri… | 2 | 3 | 17 |
| sprinkling_due_seventh_day | timer | the sprinkling due on the seventh day — the TIMER the schedule sets on the corpse unclean… | 2 | 3 | 17 |
| sprinkling_due_third_day | timer | the sprinkling due on the third day — the TIMER the schedule sets on the corpse unclean, … | 2 | 3 | 17 |
| beaten | body | beaten — the BODY act on the officers of the sons of Israel: 'and the officers of the son… | 2 | 3 | 16 |
| field_acquired | transfer | the field acquired — the TRANSFER the purchase's record writes from the seller to the buy… | 2 | 2 | 16 |
| watch_owed | status | the watch owed — the standing STATUS the grant writes on Aaron and on the Levites: 'they … | 2 | 3 | 16 |
| water_from_the_rock | status | water from the rock — the STATUS the striking writes on the people: 'you shall strike the… | 2 | 3 | 16 |
| adding_barred | block | adding barred — the BLOCK the chapter's one law writes on Israel: 'you shall not add to t… | 2 | 2 | 15 |
| camp_moves_by_the_cloud | status | the camp moves by the cloud — the STATUS the book's last verses write on the whole people… | 2 | 1 | 14 |
| slain_by_sword | body | slain by the sword — the BODY act the Levites' order writes: 'put every man his sword on … | 2 | 3 | 14 |
| staves_fixed | block | the staves fixed — the BLOCK written on the ark: its poles stay in their rings, 'they sha… | 2 | 2 | 14 |
| work_completed | status | the work completed — the STATUS the run writes on the whole sanctuary when its last garme… | 2 | 2 | 14 |
| adopted_as_sons | status | adopted as sons — the STATUS the grandfather's word writes on the two grandsons: 'your tw… | 2 | 1 | 13 |
| release_demanded | debit | the release demanded — the DEBIT the demand lays on Pharaoh toward the people: 'let My pe… | 2 | 2 | 13 |
| report_given | status | the report given — the STATUS the return writes on the sons: 'and they came to Jacob thei… | 2 | 2 | 13 |
| womb_opened | status | the womb opened — the STATUS the opening writes on the mother: Leah 'and He opened her wo… | 2 | 1 | 13 |
| river_crossed | status | the river crossed — the STATUS the crossing writes on Jacob: 'and he arose and crossed th… | 2 | 2 | 12 |
| covenant_proposed | status | a covenant proposed — the STATUS the proposal writes on the proposer: Abimelech 'let ther… | 2 | 1 | 11 |
| enslaved | status | enslaved — the STATUS the labor clause writes on the people: 'and Egypt made the sons of … | 2 | 2 | 11 |
| given_to_aaron | status | given to Aaron — the STATUS on the tribe of Levi: 'and you shall give the Levites to Aaro… | 2 | 3 | 11 |
| lie_with_me_demanded | status | lie with me demanded — the STATUS the mistress's demand writes on Potiphar's wife: 'and h… | 2 | 1 | 11 |
| maid_given | transfer | a maid given — the TRANSFER the father's gift writes on the daughter: 'and Laban gave her… | 2 | 1 | 11 |
| comforted | status | comforted — the STATUS that closes the mourning: 'and Isaac was comforted after his mothe… | 2 | 2 | 10 |
| delicacies_brought | status | delicacies brought — the STATUS the bringing writes on the bringer: Jacob 'and he came to… | 2 | 1 | 10 |
| divination_claimed | status | divination claimed — the STATUS the ruse writes on Joseph: 'is not this that from which m… | 2 | 1 | 10 |
| dwelling_granted | status | dwelling granted — the STATUS the grant writes on Abraham: 'behold, my land is before you… | 2 | 2 | 10 |
| expelled | status | expelled — the STATUS the two verbs write on the man: 'and the LORD God sent him out of t… | 2 | 2 | 10 |
| pillar_anointed | status | the pillar anointed — the STATUS the morning act writes on the pillar of Bethel: 'and Jac… | 2 | 2 | 10 |
| wage_asked | status | the wage asked — the STATUS the question writes on Laban: 'because you are my brother, sh… | 2 | 1 | 10 |
| contract_accepted | status | the contract accepted — the STATUS the acceptance writes on Laban: 'better that I give he… | 2 | 1 | 9 |
| deep_sleep_fell | status | a deep sleep fell — the STATUS the falling writes on the sleeper at its two seats of the … | 2 | 1 | 9 |
| defeated | status | defeated — the STATUS the battle writes on the five kings: 'and the king of Sodom and Gom… | 2 | 3 | 9 |
| slain_by_heaven | heaven | slain by Heaven — the HEAVEN entry the narrator's verdict writes: 'and Er, Judah's firstb… | 2 | 1 | 9 |
| word_put_in_mouth | heaven | a word put in the mouth — HEAVEN's entry on Balaam: 'and the LORD put a word in Balaam's … | 2 | 3 | 9 |
| appointed_by_name | status | appointed by name — the STATUS the call writes on the craftsman: 'see, I have called by n… | 2 | 1 | 8 |
| breached_the_first_rule | status | the first rule breached — the STATUS the eating writes on the woman and the man: 'and she… | 2 | 1 | 8 |
| faces_downcast | status | faces downcast — the STATUS the morning writes on the two: 'and Joseph came to them in th… | 2 | 1 | 8 |
| guilt_acknowledged | status | guilt acknowledged — the STATUS the confession writes on the sons: 'truly we are guilty c… | 2 | 2 | 8 |
| spoil_taken | transfer | the spoil taken — the TRANSFER the plunder writes to the sons: 'the sons of Jacob came up… | 2 | 2 | 8 |
| test_set | status | a test set — the STATUS the oath writes on the sons: 'by this you shall be tested — by th… | 2 | 2 | 8 |
| troubled_charged | status | troubled charged — the STATUS Jacob's rebuke writes on Simeon and Levi: 'you have trouble… | 2 | 1 | 8 |
| blood_on_extremities | body | blood on the extremities — the BODY act of the installation ram: the blood put on the rid… | 2 | 1 | 7 |
| dominion_granted | transfer | dominion granted — the TRANSFER the blessing writes from the creatures to man: 'and have … | 2 | 2 | 7 |
| kissed_and_wept | status | kissed and wept — the STATUS the kiss writes on Jacob: 'and Jacob kissed Rachel, and lift… | 2 | 2 | 7 |
| scattered_in_israel | status | scattered in Israel — the STATUS the testament writes on two tribes' holdings: 'I will di… | 2 | 1 | 7 |
| sustenance_promised | heaven | sustenance promised — the HEAVEN entry the message writes on Jacob: 'and I will sustain y… | 2 | 2 | 7 |
| dreams_in_one_night | status | dreams in one night — the STATUS the paired dreams write on the cupbearer and the baker: … | 2 | 1 | 6 |
| loved_by_the_father | status | loved by the father — the STATUS the split loves write on Esau: 'and Isaac loved Esau, fo… | 2 | 2 | 6 |
| seed_as_dust | heaven | seed as the dust — the HEAVEN entry the measure writes on Abram: 'and I will make your se… | 2 | 2 | 6 |
| covenant_between_men | status | a covenant between men — the STATUS the cutting writes on the parties: Isaac with Abimele… | 2 | 1 | 5 |
| hamor_and_shechem_slain | body | Hamor and Shechem slain — the BODY entry the swords write on the two: 'and Hamor and Shec… | 2 | 1 | 5 |
| heard_by_god | status | heard by God — the STATUS the hearing writes on the mother: Leah 'and God heard Leah, and… | 2 | 2 | 5 |
| spirit_filled | status | filled with spirit — the STATUS the call writes on the craftsman's mind: 'and I have fill… | 2 | 1 | 5 |
| fell_before_him | status | fell before him — the STATUS the return writes on the sons: 'and Judah and his brothers c… | 2 | 1 | 4 |
| interpretation_given | status | an interpretation given — the STATUS Joseph's reading writes on him: 'this is its interpr… | 2 | 1 | 4 |
| made_drunk | status | made drunk — the STATUS the daughters' two nights write on Lot: 'and they made their fath… | 2 | 1 | 4 |
| maid_offered_as_wife | status | a maid offered as a wife — the STATUS the offer writes on the mistress: Rachel 'behold my… | 2 | 2 | 4 |
| offended_the_king | status | offended the king — the STATUS the two offenses write on the cupbearer and the baker: 'th… | 2 | 1 | 4 |
| quarreled_over | status | quarreled over — the STATUS the strife writes on the herdsmen of Gerar at two wells: 'and… | 2 | 1 | 4 |
| wages_changed_ten_times | status | the wages changed ten times — the STATUS the charge writes on Laban, the value ten, parse… | 2 | 1 | 4 |
| prospering | status | prospering — the STATUS the presence writes on Joseph: 'and the LORD was with Joseph, and… | 2 | 1 | 3 |
| pharaoh_blessed | status | Pharaoh blessed — the STATUS Jacob's blessing writes on Pharaoh: 'and Joseph brought Jaco… | 2 | 1 | 2 |
| exempt | status | exempt — no entry opens; the ledger stays clean | 1 | 139 | 1048 |
| pays | debit | pays — a money debt opens against the liable party | 1 | 24 | 173 |
| barred_from_it | block | barred — a person class may not eat of it; a block on the eater, not the offering | 1 | 22 | 171 |
| consecrated | status | consecrated — the status flag the vow writes on an animal, a house, a field, or a tithe: … | 1 | 12 | 112 |
| released | status | released by the master's hand — the sending itself | 1 | 8 | 73 |
| labor_barred | block | labor barred — the seventh day's act ban on the whole household, the generic prohibition … | 1 | 11 | 71 |
| most_holy | status | most holy — the status flag on the remainder: eaten by Aaron and his sons only, in the ho… | 1 | 13 | 55 |
| tamid_owed | debit | the daily offering owed — the standing TIMER of the altar: 'two yearling lambs each day, … | 1 | 3 | 47 |
| burn_remainder | transfer | burn what remains — the leftover leaves the world by fire; a duty on the object's holder | 1 | 8 | 40 |
| bears_sin | status | bears his sin — the debt opens on the divine ledger, not a court docket: no earthly execu… | 1 | 6 | 36 |
| bread_set_weekly | timer | the bread set weekly — the TIMER of the table: twelve loaves of two tenths in two rows of… | 1 | 2 | 35 |
| bribe_barred | block | the bribe barred — the BLOCK on the judge: no bribe, even to judge truly; the bribe blind… | 1 | 2 | 35 |
| love_owed | debit | owes love — the positive duty toward the neighbor as toward oneself, said again for the c… | 1 | 3 | 34 |
| hand_opening_commanded | status | the hand's opening commanded — the STATUS the line hand_opening_commanded writes on Israe… | 1 | 1 | 31 |
| hanged | body | hanged — the BODY entry the birthday writes on the baker: 'and the chief of the bakers he… | 1 | 3 | 30 |
| accounts_rendered | status | the accounts rendered — the STATUS written on the treasury when the books are published: … | 1 | 2 | 29 |
| israel_hears_and_fears | status | Israel hears and fears — the STATUS the line inciter_law_declared writes on Israel: 'AND … | 1 | 1 | 29 |
| see_the_land_from_afar_not_go_there | heaven | see the land from afar, not go there — the HEAVEN entry the line meribah_trespass_not_go_… | 1 | 2 | 28 |
| other_gods_barred | block | other gods barred — the BLOCK the second word writes on Israel: 'you shall have no other … | 1 | 1 | 26 |
| sinew_barred | block | the sinew barred — the BLOCK the narrator's clause writes on the sons of Israel: 'therefo… | 1 | 1 | 26 |
| souls_counted | status | the souls counted — the STATUS the census writes on the sons of Israel: 'these are the na… | 1 | 3 | 26 |
| treasured_people | heaven | a treasured people — the conditional HEAVEN entry the offer writes on the people: 'if you… | 1 | 1 | 26 |
| lusted | status | lusted — the STATUS the rabble's craving writes: 'and the rabble that was among them lust… | 1 | 2 | 25 |
| second_passover_due | debit | the second Passover due — the DEBIT the case law writes on one who was unclean by a corps… | 1 | 4 | 25 |
| covenant_remembered | status | covenant remembered — the recovery's ledger entry: the covenant with the fathers recalled… | 1 | 3 | 24 |
| shema_commanded | status | the Shema commanded — the STATUS the chapter's own line writes on Israel: the creed 'hear… | 1 | 1 | 24 |
| azkarah_to_fire | heaven | the memorial goes to the fire — the fistful (and all the frankincense) burned on the alta… | 1 | 6 | 23 |
| blood_required | heaven | blood required — the HEAVEN entry the reckoning clause opens on the shedder: 'and surely … | 1 | 1 | 22 |
| defiles_garments | status | defiles garments — the status entry on the BURNER (and the dispatcher) of the outer burne… | 1 | 4 | 22 |
| gerizim_ebal_ceremony_owed | debit | the ceremony at Gerizim and Ebal owed — the DEBIT the line blessing_and_curse_set writes … | 1 | 1 | 22 |
| plate_propitiates | status | the plate propitiates — the STATUS the gold plate on the forehead writes on the offerings… | 1 | 1 | 22 |
| scepter_held | status | the scepter held — the STATUS the testament writes on Judah's line: 'the scepter shall no… | 1 | 1 | 22 |
| brought_out | transfer | brought out — the TRANSFER the day's act writes on the people: 'on this very day the LORD… | 1 | 1 | 21 |
| childless | heaven | dies childless — Heaven's docket entry on the aunt's and the brother's wife's partners: n… | 1 | 2 | 21 |
| cursing_barred | block | cursing barred — HEAVEN's BLOCK on Balaam: 'you shall not go with them; you shall not cur… | 1 | 2 | 21 |
| custody_three_days | timer | custody three days — the TIMER the gathering sets on the sons: 'and he gathered them into… | 1 | 1 | 21 |
| portion_added | transfer | one portion added — the TRANSFER the dying father's gift writes to one son above his brot… | 1 | 2 | 21 |
| profane_slaughter_permitted | status | the profane slaughter permitted — the STATUS the line profane_slaughter_permitted writes … | 1 | 1 | 21 |
| redeemed | status | redeemed — the STATUS the run writes on the firstborn of Israel: 'the redemption of the t… | 1 | 1 | 21 |
| waits_for_the_levir | debit | waits for the levir — the DEBIT and per person TIMER the father in law's word writes on t… | 1 | 1 | 21 |
| manna_provided | status | the manna provided — the STATUS the bread from heaven writes on the people: 'behold I rai… | 1 | 1 | 20 |
| mourned_thirty_days | timer | mourned thirty days — the TIMER the weeping sets on Israel, due the death's day + 30: 'an… | 1 | 2 | 20 |
| presented | body | presented — the offering brought to the altar and touched to it before the fistful is tak… | 1 | 5 | 20 |
| afflicted | body | afflicted — the BODY entry the affliction writes on Hagar, Sarai the counterparty: 'and S… | 1 | 1 | 19 |
| agent_commissioned | status | the agent commissioned — the STATUS the commission writes on the servant: 'to my land and… | 1 | 1 | 19 |
| judges_charged | status | the judges charged — the STATUS Moses' charge writes on the court: 'and I charged your ju… | 1 | 1 | 19 |
| courts_established | status | the courts established — the STATUS the appointment writes on the people: 'rulers of thou… | 1 | 1 | 18 |
| heart_circumcision_commanded | status | the circumcision of the heart commanded — the STATUS the line heart_circumcision_commande… | 1 | 1 | 18 |
| honor_owed | debit | owes honor — the DEBIT toward the elder's face: not sitting in his seat, not speaking in … | 1 | 3 | 18 |
| stricken_with_leprosy | status | stricken with leprosy — the STATUS the cloud's departing writes on Miriam: 'and the cloud… | 1 | 2 | 18 |
| tithe_granted | status | the tithe granted — the standing STATUS the grant writes on the Levites: 'to the sons of … | 1 | 2 | 18 |
| house_abomination_barred | block | the abomination barred from the house — the BLOCK the chapter's third line writes on Isra… | 1 | 1 | 17 |
| second_tithe_owed | status | the second tithe owed — the STATUS the line second_tithe_declared writes on Israel: 'TITH… | 1 | 1 | 17 |
| three_pilgrimages_commanded | status | the three pilgrimages commanded — the STATUS the line three_pilgrimages_declared writes o… | 1 | 1 | 17 |
| as_aaron_died_in_hor_and_was_gathered | status | as Aaron died in Hor and was gathered — the STATUS the line nebo_summons_die_as_aaron wri… | 1 | 1 | 16 |
| condemned_city_inquiry_required | status | the condemned city's inquiry required — the STATUS the line condemned_city_law_declared w… | 1 | 1 | 16 |
| corruption_after_moses_death_foretold | heaven | the corruption after Moses' death foretold — the conditional HEAVEN entry the line assemb… | 1 | 1 | 16 |
| debt_release_owed | status | the debts' release owed — the STATUS the line release_law_declared writes on Israel: 'AT … | 1 | 1 | 16 |
| doctrine_as_rain_and_dew_likened | status | the doctrine likened to the rain and the dew — the STATUS the line song_witnesses_called_… | 1 | 1 | 16 |
| exaction_barred | block | the exaction barred — the BLOCK the line release_law_declared writes on Israel: 'HE SHALL… | 1 | 1 | 16 |
| false_prophet_hearing_barred | block | the false prophet's hearing barred — the BLOCK the line prophet_test_declared writes on I… | 1 | 1 | 16 |
| firstling_sanctification_commanded | status | the firstling's sanctification commanded — the STATUS the line firstling_law_declared wri… | 1 | 1 | 16 |
| foreign_rite_inquiry_barred | block | the inquiry after the nations' gods barred — the BLOCK the line nations_cut_off_warned wr… | 1 | 1 | 16 |
| forgetting_barred | block | the forgetting barred — the BLOCK the chapter's second line writes on Israel: 'take heed … | 1 | 1 | 16 |
| go_up_to_nebo_see_the_land_commanded | status | go up to Nebo and see the land, commanded — the STATUS the line nebo_summons_die_as_aaron… | 1 | 1 | 16 |
| heavens_good_treasure_opened | heaven | the heavens' good treasure opened — the HEAVEN entry the line heavens_treasure_lending_de… | 1 | 1 | 16 |
| land_brimstone_salt_like_sodom | heaven | the land brimstone and salt like Sodom — the conditional HEAVEN entry the line land_desol… | 1 | 1 | 16 |
| moses_to_sleep_with_the_fathers | status | Moses to sleep with the fathers — the STATUS the line apostasy_and_hidden_face_foretold w… | 1 | 1 | 16 |
| nations_dispossessed_as_sihon_and_og_promised | heaven | the nations dispossessed as Sihon and Og promised — the conditional HEAVEN entry the line… | 1 | 1 | 16 |
| no_plague_at_counting | status | no plague at the counting — the STATUS the ransom writes on the counted people: 'they sha… | 1 | 3 | 16 |
| presence_dwells | heaven | the Presence dwells among them — the HEAVEN entry the sanctuary command PROMISES on the p… | 1 | 1 | 16 |
| scattered_among_all_peoples | heaven | scattered among all peoples — the HEAVEN entry the line plagues_scattered_declared writes… | 1 | 1 | 16 |
| base_thought_barred | block | the base thought barred — the BLOCK the line hand_opening_commanded writes on Israel: 'BE… | 1 | 1 | 15 |
| borders_declared | status | the borders declared — the STATUS the spec of the land's extent writes ON THE LAND: 'this… | 1 | 2 | 15 |
| counsel_given | status | the counsel given — the STATUS the counsel writes on Balak: 'come, I will counsel you wha… | 1 | 2 | 15 |
| covenant_barred | block | the covenant barred — the BLOCK on the people entering the land: no covenant with the nat… | 1 | 3 | 15 |
| covenant_declared | status | the covenant declared — the STATUS the ten words' speaking writes on Israel: 'and he decl… | 1 | 1 | 15 |
| cursed_coming_in_and_going_out | heaven | cursed in coming in and in going out — the HEAVEN entry the line curses_condition_declare… | 1 | 1 | 15 |
| cuttings_for_the_dead_barred | block | the cuttings for the dead barred — the BLOCK the line sons_and_mourning_declared writes o… | 1 | 1 | 15 |
| die_in_the_mountain_gathered_to_your_people_commanded | status | die in the mountain and be gathered to your people, commanded — the STATUS the line nebo_… | 1 | 1 | 15 |
| empty_sending_barred | block | the empty sending barred — the BLOCK the line hebrew_slave_law_declared writes on Israel:… | 1 | 1 | 15 |
| few_in_number_left | heaven | left few in number — the HEAVEN entry the line plagues_scattered_declared writes on Israe… | 1 | 1 | 15 |
| fire_sank | status | the fire sank — the STATUS Taberah writes on Israel: 'the fire of the LORD burned among t… | 1 | 2 | 15 |
| hand_shutting_barred | block | the hand's shutting barred — the BLOCK the line hand_opening_commanded writes on Israel: … | 1 | 1 | 15 |
| judgment_wresting_barred | block | the wresting of judgment barred — the BLOCK the line judges_in_every_gate_commanded write… | 1 | 1 | 15 |
| lend_not_borrow | heaven | lend and not borrow — the HEAVEN entry the line heavens_treasure_lending_declared writes … | 1 | 1 | 15 |
| meeting_appointed | heaven | the meeting appointed at the cover — the HEAVEN entry the ark's spec PROMISES: 'and I wil… | 1 | 2 | 15 |
| molten_image_barred | block | a molten image barred — the BLOCK the covenant's clause writes on the maker: 'molten gods… | 1 | 1 | 15 |
| names_borne | status | the names borne — the STATUS the shoulder stones and the breastplate write on the high pr… | 1 | 1 | 15 |
| return_to_egypt_barred | block | the return to Egypt barred — the BLOCK the line king_law_declared writes on Israel: 'NOR … | 1 | 1 | 15 |
| seventh_day_blessed | status | the seventh day blessed and sanctified — the STATUS the chapter's last verse writes on th… | 1 | 1 | 15 |
| song_spoken_to_the_assembly_to_its_end | status | the song spoken to the assembly to its end — the STATUS the line assembly_and_song_spoken… | 1 | 1 | 15 |
| talion_pity_barred | block | the talion's pity barred — the BLOCK the line witnesses_law_declared writes on Israel: 'A… | 1 | 1 | 15 |
| abomination_eating_barred | block | the abomination's eating barred — the BLOCK the line food_law_declared writes on Israel: … | 1 | 1 | 14 |
| blessed_coming_in_and_going_out | heaven | blessed in coming in and in going out — the HEAVEN entry the line blessings_condition_dec… | 1 | 1 | 14 |
| bones_oath | debit | the bones' oath — the DEBIT the oath writes on the sons of Israel: 'and Joseph made the s… | 1 | 1 | 14 |
| carcass_eating_barred | block | the carcass's eating barred — the BLOCK the line carcass_and_kid_declared writes on Israe… | 1 | 1 | 14 |
| demoted | status | demoted — the STATUS the rebuke writes on the son: 'unstable as water, you shall not exce… | 1 | 1 | 14 |
| devoted_thing_cleaving_barred | block | the devoted thing's cleaving barred — the BLOCK the line condemned_city_law_declared writ… | 1 | 1 | 14 |
| dividers_named | status | the dividers named — the STATUS the commission writes on the party 32:28 charged as a bod… | 1 | 2 | 14 |
| eagle_nation_devours | heaven | the eagle nation devours — the HEAVEN entry the line eagle_nation_siege_declared writes o… | 1 | 1 | 14 |
| enemies_flee_seven_ways | heaven | the enemies flee by seven ways — the HEAVEN entry the line enemies_storehouses_blessing_d… | 1 | 1 | 14 |
| fragments_in_the_ark | status | the fragments in the ark — the STATUS the retrograde line fragments_placed_in_the_ark wri… | 1 | 1 | 14 |
| heart_turning_to_other_gods_barred | block | a heart turning to other gods barred — the BLOCK the line hidden_idolater_curse_declared … | 1 | 1 | 14 |
| heavens_shut_for_turning | heaven | the heavens shut for turning — the conditional HEAVEN entry the line second_paragraph_dec… | 1 | 1 | 14 |
| joshua_commissioned_to_bring_israel_in | status | Joshua commissioned to bring Israel in — the STATUS the line joshua_commissioned_at_tent … | 1 | 1 | 14 |
| judgment_borne | status | the judgment borne — the STATUS the breastplate of judgment writes on the high priest whe… | 1 | 1 | 14 |
| justice_pursuit_commanded | status | the pursuit of justice commanded — the STATUS the line judges_in_every_gate_commanded wri… | 1 | 1 | 14 |
| levites_portion_given | transfer | the Levites' portion given — the TRANSFER the congregation's fiftieth writes on the Levit… | 1 | 2 | 14 |
| marries_within_tribe | status | marries within the tribe — the STATUS the second output writes on an heiress of the gener… | 1 | 3 | 14 |
| one_witness_barred | block | one witness barred — the BLOCK the line idolater_trial_declared writes on Israel: 'HE SHA… | 1 | 1 | 14 |
| passover_in_the_gates_barred | block | the Passover in the gates barred — the BLOCK the line passover_at_the_place_declared writ… | 1 | 1 | 14 |
| pestilence_cleaving | heaven | the pestilence cleaving — the HEAVEN entry the line curse_diseases_brass_declared writes … | 1 | 1 | 14 |
| plagues_made_wonderful | heaven | the plagues made wonderful — the HEAVEN entry the line plagues_scattered_declared writes … | 1 | 1 | 14 |
| prophet_like_moses_promised | heaven | a prophet like Moses promised — the HEAVEN entry the line prophet_law_declared writes on … | 1 | 1 | 14 |
| rain_turned_to_dust | heaven | the rain turned to powder and dust — the HEAVEN entry the line curse_diseases_brass_decla… | 1 | 1 | 14 |
| sanctified_by_contact | status | sanctified by contact — what absorbs from the offering becomes like it, under its stringe… | 1 | 3 | 14 |
| serving_wood_and_stone_among_nations | heaven | serving wood and stone among the nations — the HEAVEN entry the line plagues_scattered_de… | 1 | 1 | 14 |
| smitten_before_enemies_seven_ways | heaven | smitten before the enemies, fleeing by seven ways — the HEAVEN entry the line defeat_carc… | 1 | 1 | 14 |
| song_sung | status | the song sung — the STATUS on the people: 'then sang Moses and the sons of Israel this so… | 1 | 1 | 14 |
| trembling_heart_no_rest | heaven | a trembling heart and no rest — the HEAVEN entry the line trembling_ships_covenant_declar… | 1 | 1 | 14 |
| tried | heaven | tried — the HEAVEN entry the test writes on Abraham: 'and it was after these things, that… | 1 | 1 | 14 |
| two_witnesses_required | status | two witnesses required — the STATUS the line idolater_trial_declared writes on Israel: 'B… | 1 | 1 | 14 |
| abominations_learning_barred | block | the learning of the abominations barred — the BLOCK the line diviners_barred writes on Is… | 1 | 1 | 13 |
| blessing_given_before_moses_death | status | the blessing given before Moses' death — the STATUS the line moses_blessed_israel_before_… | 1 | 1 | 13 |
| book_a_witness_against_israel | status | the book a witness against Israel — the STATUS the line book_beside_the_ark_declared writ… | 1 | 1 | 13 |
| booths_at_the_place_commanded | status | the feast of booths at the place commanded — the STATUS the line weeks_and_booths_declare… | 1 | 1 | 13 |
| burned_in_fire | destroy | burned in fire — the malignant garment's destruction, with the benefit ban riding it | 1 | 3 | 13 |
| grave_holding | status | a holding of a grave — the STATUS the purchase writes on the field: 'give me a holding of… | 1 | 1 | 13 |
| hakhel_children_hear_and_learn_commanded | status | the hakhel's children to hear and learn commanded — the STATUS the line hakhel_reading_de… | 1 | 1 | 13 |
| hidden_idolater_unpardoned | heaven | the hidden idolater unpardoned — the conditional HEAVEN entry the line hidden_idolater_cu… | 1 | 1 | 13 |
| innocent_blood_atoned | heaven | the innocent blood atoned — the HEAVEN entry the line heifer_rite_declared writes on Isra… | 1 | 1 | 13 |
| intermarriage_barred | block | intermarriage barred — the BLOCK the covenant's clause writes at the border: 'and you tak… | 1 | 2 | 13 |
| landmark_removal_barred | block | the landmark's removal barred — the BLOCK the line landmark_declared writes on Israel: 'Y… | 1 | 1 | 13 |
| moses_days_approach_to_die | status | Moses' days approach to die — the STATUS the line tent_summons_cloud_appeared writes on M… | 1 | 1 | 13 |
| name_erasure_barred | block | the Name's erasure barred — the BLOCK the line demolition_restated writes on Israel: 'YOU… | 1 | 1 | 13 |
| reprieve_of_a_hundred_and_twenty | timer | the reprieve of a hundred and twenty years — the TIMER the decree sets on the generation … | 1 | 1 | 13 |
| serpents_sent | heaven | the serpents sent — the HEAVEN entry the sending writes on Israel: 'and the LORD sent amo… | 1 | 2 | 13 |
| sons_flesh_eaten_in_siege | heaven | the sons' flesh eaten in the siege — the HEAVEN entry the line sons_flesh_siege_declared … | 1 | 1 | 13 |
| tabernacle_erected | status | the tabernacle erected — the STATUS the erection's timestamp writes on the house: 'and it… | 1 | 1 | 13 |
| test_barred | block | testing barred — the BLOCK the chapter's second line writes on Israel: 'you shall not tes… | 1 | 1 | 13 |
| acquitted | status | acquitted — the STATUS the recognition writes in place of the sentence: 'and Judah recogn… | 1 | 1 | 12 |
| amalek_weakened | body | Amalek weakened — the BODY act on Amalek: 'and Joshua weakened Amalek and his people by t… | 1 | 1 | 12 |
| consent_given | status | the consent given — the STATUS the asking writes on the match: 'we will call the girl and… | 1 | 1 | 12 |
| covenant_breaking_foretold | heaven | the covenant's breaking foretold — the conditional HEAVEN entry the line apostasy_and_hid… | 1 | 1 | 12 |
| curses_for_not_hearkening | heaven | the curses for not hearkening — the conditional HEAVEN entry the line curses_condition_de… | 1 | 1 | 12 |
| curses_of_the_book_on_the_idolater | heaven | the curses of the book on the idolater — the conditional HEAVEN entry the line hidden_ido… | 1 | 1 | 12 |
| decree_relented | heaven | the decree relented — the HEAVEN entry the intercession wins: 'and the LORD relented of t… | 1 | 1 | 12 |
| defiled | status | defiled — the STATUS the defile verb writes on Dinah, thrice: 'and Jacob heard that he ha… | 1 | 1 | 12 |
| empty_appearance_barred | block | the empty appearance barred — the BLOCK the line three_pilgrimages_declared writes on Isr… | 1 | 1 | 12 |
| entry_announced | status | the entry announced — the STATUS the robe's hem writes at the threshold of the Holy: 'and… | 1 | 1 | 12 |
| established_holy_people | heaven | established as a holy people — the HEAVEN entry the line holy_people_fear_declared writes… | 1 | 1 | 12 |
| evils_and_troubles_befall_foretold | heaven | evils and troubles befall foretold — the conditional HEAVEN entry the line apostasy_and_h… | 1 | 1 | 12 |
| exiled_with_king_to_serve_wood_and_stone | heaven | exiled with the king to serve wood and stone — the HEAVEN entry the line wife_house_viney… | 1 | 1 | 12 |
| fathers_wife_barred | block | the father's wife barred — the BLOCK the line fathers_wife_assembly_declared writes on Is… | 1 | 1 | 12 |
| furnishing_commanded | status | the furnishing commanded — the STATUS the line hebrew_slave_law_declared writes on Israel… | 1 | 1 | 12 |
| future_whoring_after_foreign_gods_foretold | heaven | the future whoring after foreign gods foretold — the conditional HEAVEN entry the line ap… | 1 | 1 | 12 |
| garments_transferred | transfer | the garments transferred — the TRANSFER Moses' act writes from Aaron to Eleazar: 'strip A… | 1 | 2 | 12 |
| high_court_at_the_place_commanded | status | the high court at the place commanded — the STATUS the line high_court_declared writes on… | 1 | 1 | 12 |
| horses_multiplying_barred | block | the multiplying of horses barred — the BLOCK the line king_law_declared writes on Israel:… | 1 | 1 | 12 |
| lord_with_joshua_promised | heaven | the LORD with Joshua promised — the HEAVEN entry the line joshua_commissioned_at_tent wri… | 1 | 1 | 12 |
| made_one | status | made one — the STATUS written on the tabernacle when the fifty clasps join the two sets o… | 1 | 1 | 12 |
| peace_call_commanded | status | the peace call commanded — the STATUS the line siege_law_declared writes on Israel: 'WHEN… | 1 | 1 | 12 |
| perpetual_fire_duty | timer | perpetual fire duty — a standing never extinguish obligation on the altar, renewed every … | 1 | 2 | 12 |
| person_respecting_barred | block | the respecting of persons barred — the BLOCK the line judges_in_every_gate_commanded writ… | 1 | 1 | 12 |
| six_tribes_on_gerizim_to_bless | status | the six tribes on Gerizim to bless — the STATUS the line gerizim_ebal_tribes_declared wri… | 1 | 1 | 12 |
| storehouses_blessed | heaven | the storehouses blessed — the HEAVEN entry the line enemies_storehouses_blessing_declared… | 1 | 1 | 12 |
| sword_blight_mildew_sent | heaven | the sword, the blight and the mildew sent — the HEAVEN entry the line curse_diseases_bras… | 1 | 1 | 12 |
| amalek_to_be_blotted | heaven | Amalek to be blotted — the HEAVEN entry the oath writes on Amalek: 'write this a memorial… | 1 | 1 | 11 |
| asherah_beside_the_altar_barred | block | the asherah beside the altar barred — the BLOCK the line asherah_and_pillar_barred writes… | 1 | 1 | 11 |
| attributes_proclaimed | heaven | the attributes proclaimed — the HEAVEN entry the theophany writes as a standing formula: … | 1 | 1 | 11 |
| blotted_from_the_book | heaven | blotted from the book — the HEAVEN entry the registry refuses to transfer: 'whoever has s… | 1 | 1 | 11 |
| book_of_the_law_beside_the_ark_commanded | status | the book of the law beside the ark commanded — the STATUS the line book_beside_the_ark_de… | 1 | 1 | 11 |
| burial_in_canaan_sworn | debit | burial in Canaan sworn — the DEBIT the oath writes on Joseph: 'put, please, your hand und… | 1 | 1 | 11 |
| carcasses_fall_in_the_wilderness | timer | the carcasses fall in the wilderness — the TIMER the decree writes on the generation: 'an… | 1 | 2 | 11 |
| cherem_vowed | debit | the cherem vowed — the DEBIT Israel's vow lays on itself toward HEAVEN: 'and Israel vowed… | 1 | 2 | 11 |
| covenant_words_in_moab_declared | status | the words of the covenant in Moab declared — the STATUS the line trembling_ships_covenant… | 1 | 1 | 11 |
| flesh_till_morning_barred | block | the flesh till morning barred — the BLOCK the line passover_at_the_place_declared writes … | 1 | 1 | 11 |
| hidden_things_the_lords | status | the hidden things the LORD's — the STATUS the line hidden_and_revealed_declared writes on… | 1 | 1 | 11 |
| high_above_all_nations_promised | heaven | high above all the nations promised — the HEAVEN entry the line covenant_formula_declared… | 1 | 1 | 11 |
| holy_people_promised | heaven | a holy people promised — the HEAVEN entry the line covenant_formula_declared writes on Is… | 1 | 1 | 11 |
| iron_yoke_on_neck | heaven | an iron yoke on the neck — the HEAVEN entry the line curses_pursue_iron_yoke_declared wri… | 1 | 1 | 11 |
| joshua_charged_to_bring_israel_in | status | Joshua charged to bring Israel in — the STATUS the line joshua_charged_before_israel writ… | 1 | 1 | 11 |
| judges_and_officers_commanded | status | judges and officers commanded — the STATUS the line judges_in_every_gate_commanded writes… | 1 | 1 | 11 |
| law_copy_commanded | status | the copy of the law commanded — the STATUS the line king_law_declared writes on Israel: '… | 1 | 1 | 11 |
| leaven_with_the_passover_barred | block | leaven with the Passover barred — the BLOCK the line passover_at_the_place_declared write… | 1 | 1 | 11 |
| lord_declared_israel_treasure_people | status | the LORD has declared Israel His treasured people — the STATUS the line covenant_formula_… | 1 | 1 | 11 |
| lords_portion_his_people_jacob | status | the LORD's portion His people, Jacob — the STATUS the line song_nations_divided_lords_por… | 1 | 1 | 11 |
| pillar_barred | block | the pillar barred — the BLOCK the line asherah_and_pillar_barred writes on Israel: 'AND Y… | 1 | 1 | 11 |
| presumed_to_go_up | status | presumed to go up — the STATUS on Israel: 'and they presumed to go up to the top of the m… | 1 | 2 | 11 |
| priestly_dues_granted | status | the priestly dues granted — the standing STATUS the grant writes on Aaron: 'and I, behold… | 1 | 2 | 11 |
| six_tribes_on_ebal_for_the_curse | status | the six tribes on Ebal for the curse — the STATUS the line gerizim_ebal_tribes_declared w… | 1 | 1 | 11 |
| sold_and_none_buys | heaven | sold and none buys — the HEAVEN entry the line trembling_ships_covenant_declared writes o… | 1 | 1 | 11 |
| song_a_witness_against_israel | status | the song a witness against Israel — the STATUS the line song_witness_commanded writes on … | 1 | 1 | 11 |
| song_writing_commanded | status | the song's writing commanded — the STATUS the line song_witness_commanded writes on Israe… | 1 | 1 | 11 |
| song_written_and_taught_by_moses | status | the song written and taught by Moses — the STATUS the line song_written_taught writes on … | 1 | 1 | 11 |
| stiffening_barred | block | the stiffening barred — the BLOCK the line heart_circumcision_commanded writes on Israel:… | 1 | 1 | 11 |
| strange_offering_barred | block | a strange offering barred — the BLOCK on the inner altar's input: 'you shall not offer on… | 1 | 2 | 11 |
| sworn_by_himself | status | sworn by Himself — the STATUS the divine oath writes on Abraham: 'by Myself I have sworn,… | 1 | 1 | 11 |
| the_lord_alone_led_no_foreign_god | status | the LORD alone led him, no foreign god — the STATUS the line song_found_in_the_desert_dec… | 1 | 1 | 11 |
| two_or_three_witnesses_required | status | two or three witnesses required for any matter — the STATUS the line witnesses_law_declar… | 1 | 1 | 11 |
| visitation_promised | heaven | visitation promised — the HEAVEN entry Joseph's last word writes on the sons of Israel: '… | 1 | 1 | 11 |
| wholeness_owed | debit | wholeness owed — the DEBIT the opening charge writes on Abraham: 'walk before Me and be w… | 1 | 1 | 11 |
| whored_after | status | whored after — the STATUS the whoring writes on Israel: 'and the people began to whore af… | 1 | 2 | 11 |
| witnesses_hand_first_commanded | status | the witnesses' hand first commanded — the STATUS the line idolater_trial_declared writes … | 1 | 1 | 11 |
| yoke_of_the_commandments_accepted | status | the yoke of the commandments accepted — the STATUS the line second_paragraph_declared wri… | 1 | 1 | 11 |
| abounding_in_fruit_of_body_cattle_ground | heaven | abounding in the fruit of body, cattle and ground — the conditional HEAVEN entry the line… | 1 | 1 | 10 |
| bless_after_eating_commanded | status | the blessing after the meal commanded — the STATUS the chapter's first line writes on Isr… | 1 | 1 | 10 |
| blessed_in_city_and_field | heaven | blessed in the city and in the field — the HEAVEN entry the line blessings_condition_decl… | 1 | 1 | 10 |
| blotting_out_stayed_by_the_enemys_boast | heaven | the blotting out stayed by the enemy's boast — the HEAVEN entry the line song_enemys_boas… | 1 | 1 | 10 |
| bride_switched | status | the bride switched — the STATUS the evening and the morning write on Jacob: 'and it was i… | 1 | 1 | 10 |
| bringing_halted | block | the bringing halted — the BLOCK Moses' herald writes on the whole camp when the craftsmen… | 1 | 1 | 10 |
| brought_into_the_fathers_land_again | heaven | brought into the fathers' land again — the conditional HEAVEN entry the line return_and_g… | 1 | 1 | 10 |
| burial_owed | debit | the burial owed — the DEBIT the dying father's command writes on his sons: 'bury me with … | 1 | 1 | 10 |
| captivity_returned_on_return | heaven | the captivity returned on the return — the conditional HEAVEN entry the line return_and_g… | 1 | 1 | 10 |
| ceased_bearing | status | ceased bearing — the STATUS the fourth birth writes on Leah: 'this time I will praise the… | 1 | 1 | 10 |
| cohabits_with_an_aramean | body | cohabits with an Aramean woman — the BODY entry the act writes on Zimri, in the Mishnah's… | 1 | 2 | 10 |
| covenant_of_peace | heaven | the covenant of peace — HEAVEN's entry the word writes on Phinehas: 'therefore say: behol… | 1 | 2 | 10 |
| covenant_words_keeping_commanded | status | the words of this covenant kept commanded — the STATUS the line moab_recital_declared wri… | 1 | 1 | 10 |
| curses_put_on_the_enemies | heaven | the curses put on the enemies — the conditional HEAVEN entry the line heart_circumcised_d… | 1 | 1 | 10 |
| dedication_brought | debit | the dedication brought — the DEBIT the princes' bringing writes on their body: 'the princ… | 1 | 1 | 10 |
| descent_commanded | status | the descent commanded — the STATUS the father's word writes on the sons: 'why do you look… | 1 | 1 | 10 |
| destruction_halved | status | the destruction halved — the STATUS the retrograde line prayed_for_aaron writes on aaron:… | 1 | 1 | 10 |
| equal_portions_commanded | status | equal portions commanded — the STATUS the line levite_at_the_place_declared writes on Isr… | 1 | 1 | 10 |
| evil_report_spread | status | the evil report spread — the STATUS on the ten: 'and they brought out an evil report of t… | 1 | 2 | 10 |
| evils_heaped_arrows_spent | heaven | evils heaped, the arrows spent — the HEAVEN entry the line song_evils_heaped_declared wri… | 1 | 1 | 10 |
| face_radiant | status | the face radiant — the STATUS the second descent writes on Moses: 'and Moses did not know… | 1 | 1 | 10 |
| false_prophet_fear_barred | block | the fear of the false prophet barred — the BLOCK the line prophet_law_declared writes on … | 1 | 1 | 10 |
| fire_kindled_to_the_lowest_sheol | heaven | a fire kindled to the lowest Sheol — the HEAVEN entry the line song_face_hidden_foolish_n… | 1 | 1 | 10 |
| first_fleece_owed | status | the first of the fleece owed — the STATUS the line priests_dues_declared writes on Israel… | 1 | 1 | 10 |
| firstling_work_and_shearing_barred | block | the firstling's work and shearing barred — the BLOCK the line firstling_law_declared writ… | 1 | 1 | 10 |
| forgiveness_asked | status | forgiveness asked — the STATUS the plea writes on the sons: 'your father commanded before… | 1 | 1 | 10 |
| gathered_from_the_end_of_heaven | heaven | gathered from the end of heaven — the conditional HEAVEN entry the line return_and_gather… | 1 | 1 | 10 |
| healer_promised | heaven | the healer promised — the conditional HEAVEN entry on the people: 'if you will diligently… | 1 | 1 | 10 |
| heart_circumcised_by_the_lord | heaven | the heart circumcised by the LORD — the conditional HEAVEN entry the line heart_circumcis… | 1 | 1 | 10 |
| hunger_beasts_serpents_sword_terror_sent | heaven | hunger, beasts, serpents, the sword and terror sent — the HEAVEN entry the line song_evil… | 1 | 1 | 10 |
| idolater_inquiry_required | status | the idolater's inquiry required — the STATUS the line idolater_trial_declared writes on I… | 1 | 1 | 10 |
| imprisoned | body | imprisoned — the BODY entry the master's anger writes on Joseph: 'and Joseph's master too… | 1 | 1 | 10 |
| jealousy_by_no_people_foolish_nation | heaven | jealousy by a no people, a foolish nation — the HEAVEN entry the line song_face_hidden_fo… | 1 | 1 | 10 |
| judah_sent_ahead | status | Judah sent ahead — the STATUS the vanguard writes on Judah: 'and Judah he sent before him… | 1 | 1 | 10 |
| king_from_the_brothers_commanded | status | the king from among the brothers commanded — the STATUS the line king_law_declared writes… | 1 | 1 | 10 |
| levite_service_at_the_place_permitted | status | the Levite's service at the place permitted — the STATUS the line levite_at_the_place_dec… | 1 | 1 | 10 |
| levites_loud_voice_commanded | status | the Levites' loud voice commanded — the STATUS the line twelve_curses_declared writes on … | 1 | 1 | 10 |
| living_and_multiplying_for_hearkening | heaven | living and multiplying for hearkening — the conditional HEAVEN entry the line life_and_de… | 1 | 1 | 10 |
| lord_judges_his_people_repents_himself | heaven | the LORD judges His people and repents Himself — the HEAVEN entry the line song_vengeance… | 1 | 1 | 10 |
| nakedness_covered | status | the nakedness covered — the STATUS the linen breeches write on the priest's body: 'make t… | 1 | 1 | 10 |
| nations_question_answered_covenant_forsaken | heaven | the nations' question answered — the covenant forsaken — the conditional HEAVEN entry the… | 1 | 1 | 10 |
| nations_sing_with_his_people_land_atones | heaven | the nations sing with His people, the land atones — the HEAVEN entry the line song_i_am_h… | 1 | 1 | 10 |
| ox_ass_flock_taken | heaven | the ox, the ass and the flock taken — the HEAVEN entry the line wife_house_vineyard_king_… | 1 | 1 | 10 |
| passover_at_the_place_commanded | status | the Passover at the place commanded — the STATUS the line passover_at_the_place_declared … | 1 | 1 | 10 |
| perishing_for_turning_away | heaven | perishing for turning away — the conditional HEAVEN entry the line life_and_death_choice_… | 1 | 1 | 10 |
| place_chosen_required | status | the place chosen required — the STATUS the line place_chosen_declared writes on Israel: '… | 1 | 1 | 10 |
| plan_revised | status | the plan revised — the STATUS the third day writes on Joseph: 'this do, and live — I fear… | 1 | 1 | 10 |
| plotting_witness_talion_commanded | status | the plotting witness's talion commanded — the STATUS the line witnesses_law_declared writ… | 1 | 1 | 10 |
| prophet_declared | status | a prophet declared — the STATUS the dream's verdict writes on Abraham: 'for he is a proph… | 1 | 1 | 10 |
| return_promised | heaven | the return promised — the HEAVEN entry the promise's fifth clause writes on Jacob: 'and I… | 1 | 1 | 10 |
| sea_split | status | the sea split — the STATUS on the sea: 'and the LORD led the sea with a strong east wind … | 1 | 1 | 10 |
| seated_by_birth_order | status | seated by birth order — the STATUS the seating writes on the sons: 'and they sat before h… | 1 | 1 | 10 |
| separated_for_evil_from_all_tribes | heaven | separated for evil from all the tribes — the conditional HEAVEN entry the line hidden_ido… | 1 | 1 | 10 |
| song_taught_and_put_in_mouths_commanded | status | the song taught and put in their mouths commanded — the STATUS the line song_witness_comm… | 1 | 1 | 10 |
| stubborn_self_blessing_barred | block | the stubborn self blessing barred — the BLOCK the line hidden_idolater_curse_declared wri… | 1 | 1 | 10 |
| sword_whetted_vengeance_rendered | heaven | the sword whetted, vengeance rendered — the HEAVEN entry the line song_i_am_he_declared w… | 1 | 1 | 10 |
| uprooted_and_cast_into_another_land | heaven | uprooted and cast into another land — the conditional HEAVEN entry the line land_desolati… | 1 | 1 | 10 |
| vengeance_laid_up_in_store_sealed | heaven | vengeance laid up in store, sealed — the HEAVEN entry the line song_vengeance_in_store_de… | 1 | 1 | 10 |
| weeks_at_the_place_commanded | status | the feast of weeks at the place commanded — the STATUS the line weeks_and_booths_declared… | 1 | 1 | 10 |
| well_given | status | the well given — the STATUS the well's verse writes on Israel: 'that is the well of which… | 1 | 2 | 10 |
| witness_declared | status | a witness declared — the STATUS the declaration writes on the heap: 'this heap is witness… | 1 | 1 | 10 |
| witnesses_inquiry_commanded | status | the witnesses' inquiry commanded — the STATUS the line witnesses_law_declared writes on I… | 1 | 1 | 10 |
| younger_set_first | status | the younger set first — the STATUS the crossed hands write on the two brothers' order: 'a… | 1 | 1 | 10 |
| abominations_teaching_barred | block | the abominations' teaching barred — the BLOCK the line seven_nations_herem_declared write… | 1 | 1 | 9 |
| appointed_over_the_house | status | appointed over the house — the STATUS the trust writes on Joseph: 'and Joseph found favor… | 1 | 1 | 9 |
| astonishment_proverb_byword | heaven | an astonishment, a proverb and a byword — the HEAVEN entry the line wife_house_vineyard_k… | 1 | 1 | 9 |
| blemished_offering_barred | block | the blemished offering barred — the BLOCK the line blemished_sacrifice_barred writes on I… | 1 | 1 | 9 |
| blessed_basket_and_trough | heaven | the basket and the kneading trough blessed — the HEAVEN entry the line blessings_conditio… | 1 | 1 | 9 |
| blessed_fruit_of_womb_ground_beast | heaven | the fruit of the womb, the ground and the beast blessed — the HEAVEN entry the line bless… | 1 | 1 | 9 |
| blessed_with_dew_and_fat | heaven | blessed with dew and fat — the HEAVEN entry the blessing's first clause writes on Jacob: … | 1 | 1 | 9 |
| boil_of_egypt_hemorrhoids_scab_itch | heaven | the boil of Egypt, the hemorrhoids, the scab and the itch — the HEAVEN entry the line def… | 1 | 1 | 9 |
| bow_set | status | the bow set — the STATUS the sign clause writes on the cloud: 'My bow I have set in the c… | 1 | 1 | 9 |
| breastplate_fixed | block | the breastplate fixed — the BLOCK written on the ephod's hardware: the breastplate bound … | 1 | 1 | 9 |
| captive_wife_permitted | status | the captive wife permitted — the STATUS the line captive_wife_declared writes on Israel: … | 1 | 1 | 9 |
| carcass_food_for_birds | heaven | the carcass food for the birds — the HEAVEN entry the line defeat_carcass_boil_madness_de… | 1 | 1 | 9 |
| charmer_barred | block | the charmer barred — the BLOCK the line diviners_barred writes on Israel: 'A CHARMER OF C… | 1 | 1 | 9 |
| cities_set_apart | status | cities set apart — the STATUS Moses' act writes on Israel: 'then Moses set apart three ci… | 1 | 1 | 9 |
| coat_recognized | status | the coat recognized — the STATUS the father's word writes on Jacob: 'and he recognized it… | 1 | 1 | 9 |
| consumption_fever_inflammation_sent | heaven | consumption, fever and inflammation sent — the HEAVEN entry the line curse_diseases_brass… | 1 | 1 | 9 |
| corpse_overnight_barred | block | the corpse's staying overnight barred — the BLOCK the line hanged_burial_declared writes … | 1 | 1 | 9 |
| coveting_barred | block | coveting barred — the BLOCK the tenth word writes on Israel: 'and you shall not covet you… | 1 | 1 | 9 |
| cross_dressing_barred | block | cross dressing barred — the BLOCK the line garments_nest_parapet_declared writes on Israe… | 1 | 1 | 9 |
| curse_confusion_rebuke_sent | heaven | the curse, the confusion and the rebuke sent — the HEAVEN entry the line curse_diseases_b… | 1 | 1 | 9 |
| cursed_basket_and_trough | heaven | the basket and the kneading trough cursed — the HEAVEN entry the line curses_condition_de… | 1 | 1 | 9 |
| cursed_fruit_of_womb_ground_beast | heaven | the fruit of the womb and the ground cursed — the HEAVEN entry the line curses_condition_… | 1 | 1 | 9 |
| cursed_in_city_and_field | heaven | cursed in the city and in the field — the HEAVEN entry the line curses_condition_declared… | 1 | 1 | 9 |
| curses_pursue_until_destroyed | heaven | the curses pursue until destroyed — the HEAVEN entry the line curses_pursue_iron_yoke_dec… | 1 | 1 | 9 |
| diseases_of_egypt_returned | heaven | the diseases of Egypt returned — the HEAVEN entry the line plagues_scattered_declared wri… | 1 | 1 | 9 |
| elders_hands_washed_commanded | status | the elders' hands washed commanded — the STATUS the line heifer_rite_declared writes on I… | 1 | 1 | 9 |
| eyes_uncovered | status | the eyes uncovered — the STATUS the uncovering writes on Balaam: 'and the LORD uncovered … | 1 | 2 | 9 |
| firstborn_double_portion_commanded | status | the firstborn's double portion commanded — the STATUS the line firstborn_portion_declared… | 1 | 1 | 9 |
| firstborn_right_transfer_barred | block | the firstborn's right's transfer barred — the BLOCK the line firstborn_portion_declared w… | 1 | 1 | 9 |
| five_presented | status | five presented — the STATUS the choice writes on the sons: 'and from the edge of his brot… | 1 | 1 | 9 |
| foreign_king_barred | block | the foreign king barred — the BLOCK the line king_law_declared writes on Israel: 'YOU MAY… | 1 | 1 | 9 |
| fruit_eaten_by_unknown_nation | heaven | the fruit eaten by a people you know not — the HEAVEN entry the line wife_house_vineyard_… | 1 | 1 | 9 |
| fruit_tree_cutting_barred | block | the fruit tree's cutting barred — the BLOCK the line siege_trees_declared writes on Israe… | 1 | 1 | 9 |
| fruitful_in_goshen | status | fruitful in Goshen — the STATUS the chapter's close writes on Israel: 'and Israel dwelt i… | 1 | 1 | 9 |
| gathered_from_all_the_peoples | heaven | gathered from all the peoples — the conditional HEAVEN entry the line return_and_gatherin… | 1 | 1 | 9 |
| hakhel_reading_commanded | status | the hakhel's reading commanded — the STATUS the line hakhel_reading_declared writes on Is… | 1 | 1 | 9 |
| head_not_tail | heaven | the head and not the tail — the HEAVEN entry the line heavens_treasure_lending_declared w… | 1 | 1 | 9 |
| heart_lifting_barred | block | the lifting of the heart barred — the BLOCK the line king_law_declared writes on Israel: … | 1 | 1 | 9 |
| heavens_brass_earth_iron | heaven | the heavens brass and the earth iron — the HEAVEN entry the line curse_diseases_brass_dec… | 1 | 1 | 9 |
| heifer_neck_broken_commanded | status | the heifer's neck breaking commanded — the STATUS the line heifer_rite_declared writes on… | 1 | 1 | 9 |
| innocent_blood_purge_commanded | status | the innocent blood's purge commanded — the STATUS the line manslayer_and_murderer_declare… | 1 | 1 | 9 |
| iron_on_altar_barred | block | iron upon the altar's stones barred — the BLOCK the line stones_altar_declared writes on … | 1 | 1 | 9 |
| ishmael_announced | heaven | Ishmael announced — the HEAVEN entry the annunciation writes on Hagar: 'behold, you are w… | 1 | 1 | 9 |
| joshua_to_cross_before_israel | status | Joshua to cross before Israel — the STATUS the line crossing_charge_declared writes on Is… | 1 | 1 | 9 |
| journey_halted | debit | the journey halted — the BLOCK Miriam's week writes on the people: 'and the people did no… | 1 | 2 | 9 |
| life_hanging_in_doubt | heaven | the life hanging in doubt — the HEAVEN entry the line trembling_ships_covenant_declared w… | 1 | 1 | 9 |
| madness_blindness_astonishment | heaven | madness, blindness and astonishment of heart — the HEAVEN entry the line defeat_carcass_b… | 1 | 1 | 9 |
| multiplied_above_the_fathers | heaven | multiplied above the fathers — the conditional HEAVEN entry the line return_and_gathering… | 1 | 1 | 9 |
| murderer_pity_barred | block | the murderer's pity barred — the BLOCK the line manslayer_and_murderer_declared writes on… | 1 | 1 | 9 |
| name_blotted_from_under_heaven | heaven | the name blotted from under heaven — the conditional HEAVEN entry the line hidden_idolate… | 1 | 1 | 9 |
| passing_through_fire_barred | block | the passing through the fire barred — the BLOCK the line diviners_barred writes on Israel… | 1 | 1 | 9 |
| peoples_fear_israel | heaven | the peoples fear Israel — the HEAVEN entry the line holy_people_fear_declared writes on I… | 1 | 1 | 9 |
| rebellious_son_seized_commanded | status | the rebellious son's seizing commanded — the STATUS the line rebellious_son_declared writ… | 1 | 1 | 9 |
| rejoiced_over_as_over_the_fathers | heaven | rejoiced over as over the fathers — the conditional HEAVEN entry the line heart_circumcis… | 1 | 1 | 9 |
| restraint_failed | status | restraint failed — the STATUS the unmasking's opening writes on Joseph: 'and Joseph could… | 1 | 1 | 9 |
| return_to_the_lord_the_condition | status | the return to the LORD the condition — the STATUS the line return_and_gathering_declared … | 1 | 1 | 9 |
| returned_to_egypt_in_ships | heaven | returned to Egypt in ships — the HEAVEN entry the line trembling_ships_covenant_declared … | 1 | 1 | 9 |
| righteousness_before_the_lord | heaven | righteousness before the LORD — the HEAVEN entry the line pledge_wage_declared writes on … | 1 | 1 | 9 |
| rushed_from_the_pit | status | rushed from the pit — the STATUS the summons writes on Joseph: 'and Pharaoh sent and call… | 1 | 1 | 9 |
| scattered | status | scattered — the STATUS the scattering writes on the builders: 'and the LORD scattered the… | 1 | 1 | 9 |
| seed_vines_olives_lost | heaven | the seed, the vines and the olives lost — the HEAVEN entry the line harvests_failed_stran… | 1 | 1 | 9 |
| seventh_day_assembly_commanded | status | the seventh day's assembly commanded — the STATUS the line passover_at_the_place_declared… | 1 | 1 | 9 |
| shoulder_cheeks_maw_owed | status | the shoulder, the cheeks and the maw owed — the STATUS the line priests_dues_declared wri… | 1 | 1 | 9 |
| siege_in_all_gates_walls_fall | heaven | the siege in all the gates until the walls fall — the HEAVEN entry the line eagle_nation_… | 1 | 1 | 9 |
| silence_kept | status | silence kept — the STATUS the father's hearing writes on Jacob: 'and Jacob heard ... and … | 1 | 1 | 9 |
| slain_found_measuring_commanded | status | the slain man's measuring commanded — the STATUS the line heifer_rite_declared writes on … | 1 | 1 | 9 |
| sons_daughters_given_to_another_people | heaven | the sons and daughters given to another people — the HEAVEN entry the line wife_house_vin… | 1 | 1 | 9 |
| sons_daughters_into_captivity | heaven | the sons and daughters into captivity — the HEAVEN entry the line harvests_failed_strange… | 1 | 1 | 9 |
| sore_boils_sole_to_crown | heaven | sore boils from the sole to the crown — the HEAVEN entry the line wife_house_vineyard_kin… | 1 | 1 | 9 |
| stranger_head_israel_tail | heaven | the stranger the head and Israel the tail — the HEAVEN entry the line harvests_failed_str… | 1 | 1 | 9 |
| teraphim_stolen | transfer | the teraphim stolen — the TRANSFER the theft writes on Rachel, Laban the counterparty: 'a… | 1 | 1 | 9 |
| terumah_of_the_tithe_owed | status | the terumah of the tithe owed — the standing STATUS the command writes on the Levites: 'w… | 1 | 2 | 9 |
| the_lord_came_from_sinai_seir_paran_declared | status | the LORD came from Sinai, Seir and Paran declared — the STATUS the line moses_blessed_isr… | 1 | 1 | 9 |
| tithe_given | transfer | a tithe given — the TRANSFER the tenth writes from Abram to Melchizedek: 'and he gave him… | 1 | 1 | 9 |
| turning_aside_barred | block | turning aside barred — the BLOCK the line heavens_treasure_lending_declared writes on Isr… | 1 | 1 | 9 |
| turning_from_the_word_barred | block | the turning from the word barred — the BLOCK the line high_court_declared writes on Israe… | 1 | 1 | 9 |
| vow_refraining_permitted | status | refraining from vows permitted — the STATUS the line vows_law_declared writes on Israel: … | 1 | 1 | 9 |
| wagons_brought | status | the wagons brought — the STATUS the princes' bringing writes on their body: 'and they bro… | 1 | 1 | 9 |
| war_fear_barred | block | the war's fear barred — the BLOCK the line war_speech_declared writes on Israel: 'and see… | 1 | 1 | 9 |
| widow_outsider_marriage_barred | block | the widow's marriage to an outsider barred — the BLOCK the line levirate_declared writes … | 1 | 1 | 9 |
| wife_house_vineyard_taken | heaven | the wife, the house and the vineyard taken — the HEAVEN entry the line wife_house_vineyar… | 1 | 1 | 9 |
| wives_multiplying_barred | block | the multiplying of wives barred — the BLOCK the line king_law_declared writes on Israel: … | 1 | 1 | 9 |
| word_required_of_the_hearer | heaven | the word required of the hearer — the HEAVEN entry the line prophet_law_declared writes o… | 1 | 1 | 9 |
| as_an_eagle_stirring_its_nest_borne | status | borne as an eagle stirring its nest — the STATUS the line song_found_in_the_desert_declar… | 1 | 1 | 8 |
| asher_blessed_above_sons_foot_dipped_in_oil | status | Asher blessed above sons, his foot dipped in oil — the STATUS the line blessing_dan_napht… | 1 | 1 | 8 |
| be_strong_and_courageous_commanded | status | be strong and of good courage commanded — the STATUS the line crossing_charge_declared wr… | 1 | 1 | 8 |
| benjamin_beloved_dwells_in_safety_between_his_shoulders_blessed | status | Benjamin the beloved dwells in safety between His shoulders blessed — the STATUS the line… | 1 | 1 | 8 |
| bitterness_of_spirit | status | a bitterness of spirit — the STATUS Esau's two Hittite wives write on Isaac and Rebekah: … | 1 | 1 | 8 |
| bowed_to_their_gods | status | bowed to their gods — the STATUS the bowing writes on Israel: 'and they called the people… | 1 | 2 | 8 |
| building_ceased | status | the building ceased — the STATUS on the city and tower: 'and they ceased building the cit… | 1 | 1 | 8 |
| buried_in_peace | heaven | buried in peace — the HEAVEN entry the decree writes on Abram: 'and you shall go to your … | 1 | 1 | 8 |
| captive_mourning_month_commanded | status | the captive's mourning month commanded — the STATUS the line captive_wife_declared writes… | 1 | 1 | 8 |
| captive_release_commanded | status | the captive's release commanded — the STATUS the line captive_wife_declared writes on Isr… | 1 | 1 | 8 |
| captive_sale_barred | block | the captive's sale barred — the BLOCK the line captive_wife_declared writes on Israel: 'Y… | 1 | 1 | 8 |
| children_divided | status | the children divided — the STATUS the order of love writes on Jacob: 'and he put the maid… | 1 | 1 | 8 |
| choose_life_commanded | status | choose life commanded — the STATUS the line life_and_death_choice_declared writes on Isra… | 1 | 1 | 8 |
| coat_dipped | status | the coat dipped — the STATUS the deception writes on the sons: 'and they took Joseph's co… | 1 | 1 | 8 |
| commandment_in_mouth_and_heart_to_do | status | the commandment in the mouth and in the heart, to do it — the STATUS the line commandment… | 1 | 1 | 8 |
| commandment_not_in_heaven_nor_beyond_the_sea | status | the commandment not in heaven nor beyond the sea — the STATUS the line commandment_near_d… | 1 | 1 | 8 |
| commandment_not_too_hard_nor_far | status | the commandment not too hard nor far — the STATUS the line commandment_near_declared writ… | 1 | 1 | 8 |
| covenant_oath_sworn_this_day | status | the covenant's oath sworn this day — the STATUS the line covenant_oath_entered_declared w… | 1 | 1 | 8 |
| covenant_with_those_not_here | status | the covenant with those not here — the STATUS the line covenant_oath_entered_declared wri… | 1 | 1 | 8 |
| dan_lions_whelp_leaps_from_bashan_blessed | status | Dan the lion's whelp that leaps from Bashan blessed — the STATUS the line blessing_dan_na… | 1 | 1 | 8 |
| days_of_old_remember_commanded | status | the days of old remembered, commanded — the STATUS the line song_nations_divided_lords_po… | 1 | 1 | 8 |
| demons_and_new_gods_sacrificed | status | demons and new gods sacrificed to — the STATUS the line song_jeshurun_fat_kicked_declared… | 1 | 1 | 8 |
| drunk | status | drunk — the STATUS the drinking writes on Noah: 'and he drank of the wine and became drun… | 1 | 1 | 8 |
| elders_and_officers_assembled_commanded | status | the elders and the officers assembled commanded — the STATUS the line assembly_and_song_s… | 1 | 1 | 8 |
| enemies_served_in_want | heaven | the enemies served in want — the HEAVEN entry the line curses_pursue_iron_yoke_declared w… | 1 | 1 | 8 |
| escaped_slave_return_barred | block | the escaped slave's return barred — the BLOCK the line slave_hire_interest_declared write… | 1 | 1 | 8 |
| eternal_god_dwelling_everlasting_arms_enemy_driven_out_declared | status | the eternal God a dwelling place, the everlasting arms, the enemy driven out declared — t… | 1 | 1 | 8 |
| father_who_acquired_you_requited | status | the Father who acquired you, requited — the STATUS the line song_crooked_generation_decla… | 1 | 1 | 8 |
| fathers_for_sons_death_barred | block | fathers' death for sons barred — the BLOCK the line fathers_sons_stranger_gleanings_decla… | 1 | 1 | 8 |
| fear_of_heaven_asked | status | the fear of Heaven asked — the STATUS the line demand_declared writes on Israel: 'and now… | 1 | 1 | 8 |
| feast_of_curd_milk_fat_and_wine_given | status | the feast of curd, milk, fat and wine given — the STATUS the line song_heights_honey_rock… | 1 | 1 | 8 |
| first_fruits_basket_commanded | status | the first fruits in a basket commanded — the STATUS the line first_fruits_declared writes… | 1 | 1 | 8 |
| first_fruits_set_before_altar_commanded | status | the first fruits set before the altar commanded — the STATUS the line first_fruits_declar… | 1 | 1 | 8 |
| firstborn_death_decreed | heaven | the firstborn's death decreed — the HEAVEN entry the threat writes on Pharaoh: 'behold I … | 1 | 1 | 8 |
| flesh_for_a_month | timer | flesh for a month — the TIMER the LORD's word writes on Israel: 'not one day, nor two day… | 1 | 2 | 8 |
| flock_bore_striped | status | the flock bore striped — the STATUS the outcome writes on the flock: 'and the flock conce… | 1 | 1 | 8 |
| found_in_the_desert_encircled_and_kept | status | found in the desert, encircled and kept — the STATUS the line song_found_in_the_desert_de… | 1 | 1 | 8 |
| gad_came_with_the_heads_righteousness_of_the_lord_executed | status | Gad came with the heads of the people, the righteousness of the LORD executed — the STATU… | 1 | 1 | 8 |
| gad_enlarged_lioness_first_part_lawgivers_portion_blessed | status | Gad enlarged, the lioness, the first part and the lawgiver's portion blessed — the STATUS… | 1 | 1 | 8 |
| generation_crooked_not_his_children | status | the crooked generation, not His children — the STATUS the line song_crooked_generation_de… | 1 | 1 | 8 |
| great_stones_commanded | status | the great stones commanded — the STATUS the line stones_altar_declared writes on Israel: … | 1 | 1 | 8 |
| hakhel_assembly_of_all_commanded | status | the hakhel's assembly of all commanded — the STATUS the line hakhel_reading_declared writ… | 1 | 1 | 8 |
| hand_lifted_to_heaven_live_forever_sworn | status | the hand lifted to heaven, as I live forever sworn — the STATUS the line song_i_am_he_dec… | 1 | 1 | 8 |
| happy_are_you_israel_shield_and_sword_high_places_trodden_declared | status | happy are you, Israel — the shield and the sword, the high places trodden — declared — th… | 1 | 1 | 8 |
| head_lifted_up_due | timer | the head to be lifted up — the TIMER the interpretation sets on the cupbearer: 'in yet th… | 1 | 1 | 8 |
| heap_made | status | a heap made — the STATUS the gathering writes on the heap: 'and Jacob said to his kinsmen… | 1 | 1 | 8 |
| heave_offering_given | transfer | the heave offering given — the TRANSFER the tribute's delivery writes on Eleazar the prie… | 1 | 2 | 8 |
| heights_of_the_land_ridden_honey_from_the_rock | status | the heights of the land ridden, honey from the rock — the STATUS the line song_heights_ho… | 1 | 1 | 8 |
| hormah_named | status | Hormah named — the STATUS the naming writes on the place: 'and he called the name of the … | 1 | 2 | 8 |
| hundredfold_found | status | a hundredfold found — the STATUS the harvest writes on Isaac, the value a hundred, parsed… | 1 | 1 | 8 |
| i_i_am_he_no_god_beside_me | status | I, I am He, no god beside Me — the STATUS the line song_i_am_he_declared writes on Israel… | 1 | 1 | 8 |
| inheritance_stayed_in_tribe | status | the inheritance stayed in the tribe — the STATUS the execution writes on the heiresses wh… | 1 | 1 | 8 |
| iron_and_brass_bars_strength_as_your_days_blessed | status | iron and brass bars, strength as your days, blessed — the STATUS the line blessing_dan_na… | 1 | 1 | 8 |
| israel_dwells_in_safety_alone_fountain_of_jacob_declared | status | Israel dwells in safety alone, the fountain of Jacob, declared — the STATUS the line bles… | 1 | 1 | 8 |
| jeshurun_fat_kicked_forsook_god | status | Jeshurun grew fat and kicked, forsook God — the STATUS the line song_jeshurun_fat_kicked_… | 1 | 1 | 8 |
| joseph_firstling_ox_horns_ephraim_myriads_manasseh_thousands | status | Joseph's firstling ox and horns, Ephraim's myriads and Manasseh's thousands — the STATUS … | 1 | 1 | 8 |
| joseph_land_blessed_with_the_precious_things | status | Joseph's land blessed with the precious things — the STATUS the line blessing_joseph_decl… | 1 | 1 | 8 |
| joseph_the_bush_dweller_favor_on_the_crown_separate_from_his_brethren | status | the bush dweller's favor on the crown of him separate from his brethren — the STATUS the … | 1 | 1 | 8 |
| judahs_voice_heard_brought_to_his_people_blessed | status | Judah's voice heard and Judah brought to his people blessed — the STATUS the line blessin… | 1 | 1 | 8 |
| king_in_jeshurun_when_the_heads_gathered_declared | status | the king in Jeshurun when the heads gathered declared — the STATUS the line blessing_prol… | 1 | 1 | 8 |
| kings_promised | heaven | kings promised — the HEAVEN entry the second appearance writes on Jacob: 'a nation and an… | 1 | 1 | 8 |
| law_commanded_the_inheritance_of_jacob_declared | status | the law commanded, the inheritance of Jacob declared — the STATUS the line blessing_prolo… | 1 | 1 | 8 |
| law_written_and_given_to_priests_and_elders | status | the law written and given to the priests and the elders — the STATUS the line law_written… | 1 | 1 | 8 |
| levi_father_and_mother_unseen_covenant_kept | status | Levi's father and mother unseen, the covenant kept — the STATUS the line blessing_levi_de… | 1 | 1 | 8 |
| levi_substance_blessed_loins_of_his_foes_smitten | status | Levi's substance blessed, the loins of his foes smitten — the STATUS the line blessing_le… | 1 | 1 | 8 |
| levi_teaches_jacob_incense_and_whole_offering | status | Levi teaches Jacob, the incense and the whole offering — the STATUS the line blessing_lev… | 1 | 1 | 8 |
| levi_thummim_and_urim_proved_at_massah_blessed | status | Levi's Thummim and Urim, proved at Massah, blessed — the STATUS the line blessing_levi_de… | 1 | 1 | 8 |
| life_and_death_set_before_israel | status | life and death set before Israel — the STATUS the line life_and_death_choice_declared wri… | 1 | 1 | 8 |
| lover_of_the_peoples_holy_ones_in_his_hand_declared | status | the lover of the peoples, His holy ones in His hand declared — the STATUS the line blessi… | 1 | 1 | 8 |
| made_to_drink | body | made to drink — the BODY act of the calf's water: 'and he scattered it on the water and m… | 1 | 2 | 8 |
| name_of_the_lord_proclaimed_greatness_ascribed | status | the Name proclaimed and greatness ascribed — the STATUS the line song_witnesses_called_de… | 1 | 1 | 8 |
| naphtali_sated_with_favor_sea_and_south_blessed | status | Naphtali sated with favor, the sea and the south, blessed — the STATUS the line blessing_… | 1 | 1 | 8 |
| nation_void_of_counsel | status | a nation void of counsel — the STATUS the line song_enemys_boast_declared writes on Israe… | 1 | 1 | 8 |
| nations_bounds_set_by_number_of_israel | status | the nations' bounds set by the number of Israel — the STATUS the line song_nations_divide… | 1 | 1 | 8 |
| none_like_the_god_of_jeshurun_rider_of_the_heaven_declared | status | none like the God of Jeshurun, the rider of the heaven, declared — the STATUS the line bl… | 1 | 1 | 8 |
| officers_exemptions_commanded | status | the officers' exemptions commanded — the STATUS the line war_speech_declared writes on Is… | 1 | 1 | 8 |
| one_chasing_a_thousand_rock_sold_them | status | one chasing a thousand — their Rock sold them — the STATUS the line song_one_chasing_a_th… | 1 | 1 | 8 |
| ox_muzzling_barred | block | the ox's muzzling barred — the BLOCK the line muzzle_declared writes on Israel: 'YOU SHAL… | 1 | 1 | 8 |
| peoples_called_to_the_mountain_sacrifices_of_righteousness | status | the peoples called to the mountain, the sacrifices of righteousness — the STATUS the line… | 1 | 1 | 8 |
| pledge_entry_barred | block | entering for the pledge barred — the BLOCK the line pledge_wage_declared writes on Israel… | 1 | 1 | 8 |
| pledge_held | status | the pledge held — the STATUS the pledge writes on the tokens given: 'your seal and your c… | 1 | 1 | 8 |
| return_and_hearken_and_do_commanded | status | return, hearken and do commanded — the STATUS the line heart_circumcised_declared writes … | 1 | 1 | 8 |
| reuben_to_live_and_not_die_blessed | status | Reuben to live and not die blessed — the STATUS the line blessing_reuben_and_judah_declar… | 1 | 1 | 8 |
| rock_that_begot_you_forgotten | status | the Rock that begot you forgotten — the STATUS the line song_jeshurun_fat_kicked_declared… | 1 | 1 | 8 |
| sent_to_pharaoh | debit | sent to Pharaoh — the DEBIT the commission writes on Moses toward Heaven: 'and I will sen… | 1 | 1 | 8 |
| set_over_egypt | status | set over Egypt — the STATUS the appointment writes on Joseph: 'see, I have set you over a… | 1 | 1 | 8 |
| set_your_heart_to_these_words_commanded | status | set your heart to these words, commanded — the STATUS the line set_your_heart_no_empty_ma… | 1 | 1 | 8 |
| song_spoken_in_the_ears_of_the_people | status | the song spoken in the ears of the people — the STATUS the line song_spoken_by_moses_and_… | 1 | 1 | 8 |
| spirit_troubled | status | the spirit troubled — the STATUS the morning writes on Pharaoh: 'and it was in the mornin… | 1 | 1 | 8 |
| spoken_to_from_the_ark | status | spoken to from the ark — the STATUS the Voice writes on Moses: 'he heard the Voice speaki… | 1 | 1 | 8 |
| standing_before_the_lord_this_day | status | standing before the LORD this day — the STATUS the line covenant_oath_entered_declared wr… | 1 | 1 | 8 |
| stranger_orphan_justice_commanded | status | the stranger's and the orphan's justice commanded — the STATUS the line fathers_sons_stra… | 1 | 1 | 8 |
| surety_undertaken | debit | a surety undertaken — the DEBIT Judah's word writes on him toward his father: 'I will be … | 1 | 1 | 8 |
| sworn_by_the_name | status | sworn by the Name — the STATUS the oath writes on the swearer: 'and I will make you swear… | 1 | 1 | 8 |
| tents_searched | status | the tents searched — the STATUS the search writes on Laban: 'and Laban came into Jacob's … | 1 | 1 | 8 |
| tested_by_the_lord | status | tested by the LORD — the STATUS the line prophet_test_declared writes on Israel: 'FOR THE… | 1 | 1 | 8 |
| the_rock_perfect_and_just_declared | status | the Rock whose work is perfect declared — the STATUS the line song_witnesses_called_decla… | 1 | 1 | 8 |
| tithe_for_the_dead_barred | block | the tithe given for the dead barred — the BLOCK the line tithe_confession_declared writes… | 1 | 1 | 8 |
| tithe_in_mourning_barred | block | the tithe eaten in mourning barred — the BLOCK the line tithe_confession_declared writes … | 1 | 1 | 8 |
| tithe_in_uncleanness_barred | block | the tithe removed in uncleanness barred — the BLOCK the line tithe_confession_declared wr… | 1 | 1 | 8 |
| tithe_vowed | debit | the tithe vowed — the DEBIT the vow's last clause lays on Jacob: 'and all that You give m… | 1 | 1 | 8 |
| trespassed_at_meribath_kadesh_not_sanctified | status | the trespass at Meribath kadesh, not sanctified — the STATUS the line meribah_trespass_no… | 1 | 1 | 8 |
| two_sons_before_the_famine | status | two sons before the famine — the STATUS the births' verse writes on Joseph: 'and to Josep… | 1 | 1 | 8 |
| vine_of_sodom_gall_grapes | status | the vine of Sodom, grapes of gall — the STATUS the line song_one_chasing_a_thousand_decla… | 1 | 1 | 8 |
| vineyard_mixed_seed_barred | block | the vineyard's mixed seed barred — the BLOCK the line mixtures_tassels_declared writes on… | 1 | 1 | 8 |
| vow_delay_barred | block | the vow's delay barred — the BLOCK the line vows_law_declared writes on Israel: 'When you… | 1 | 1 | 8 |
| week_of_the_feast | timer | the week of the feast — the TIMER the demand sets on Jacob, due seven days on: 'fulfill t… | 1 | 1 | 8 |
| wells_redug | status | the wells redug — the STATUS the redigging writes on the wells of Abraham: 'and Isaac dug… | 1 | 1 | 8 |
| where_are_their_gods_asked | status | where are their gods, asked — the STATUS the line song_vengeance_in_store_declared writes… | 1 | 1 | 8 |
| yoked_to_baal_peor | status | yoked to Baal peor — the STATUS the yoking writes on Israel: 'and Israel yoked itself to … | 1 | 2 | 8 |
| zebulun_going_out_issachar_in_tents_blessed | status | Zebulun in his going out and Issachar in his tents blessed — the STATUS the line blessing… | 1 | 1 | 8 |
| adulterers_death_commanded | status | the adulterers' death commanded — the STATUS the line adultery_betrothed_seducer_declared… | 1 | 1 | 7 |
| adversary_in_the_way | heaven | an adversary in the way — HEAVEN's entry on Balaam: 'and the angel of the LORD stationed … | 1 | 2 | 7 |
| altar_purged | status | the altar purged — the STATUS the daily bull writes on the altar through the seven days: … | 1 | 1 | 7 |
| amalek_remembrance_commanded | status | Amalek's remembrance commanded — the STATUS the line amalek_remembrance_declared writes o… | 1 | 1 | 7 |
| apple_of_his_eye_kept | status | kept as the apple of His eye — the STATUS the line song_found_in_the_desert_declared writ… | 1 | 1 | 7 |
| ate_and_lodged | status | ate and lodged — the STATUS the meal writes on Jacob and his kin: 'and they ate bread and… | 1 | 1 | 7 |
| audience_prepared | status | the audience prepared — the STATUS the script writes on the sons: 'and it shall be, when … | 1 | 1 | 7 |
| augur_barred | block | the augur barred — the BLOCK the line diviners_barred writes on Israel: 'AN AUGUR' (18:10… | 1 | 1 | 7 |
| benjamin_withheld | status | Benjamin withheld — the STATUS the father's fear writes on Benjamin: 'but Benjamin, Josep… | 1 | 1 | 7 |
| bill_of_divorce_commanded | status | the bill of divorce commanded — the STATUS the line divorce_declared writes on Israel: 'H… | 1 | 1 | 7 |
| birthright_despised | status | the birthright despised — the STATUS the verdict writes on Esau: 'and Esau despised the b… | 1 | 1 | 7 |
| births_told | status | the births told — the STATUS the report writes on Abraham: 'and it was told to Abraham: b… | 1 | 1 | 7 |
| blessing_demanded | status | a blessing demanded — the STATUS the refusal to release writes on Jacob: 'I will not let … | 1 | 1 | 7 |
| booths_made | status | booths made — the STATUS the second vector writes on Jacob: 'and Jacob journeyed to Sukko… | 1 | 1 | 7 |
| bowed_as_the_sheaves | status | bowed as the sheaves — the STATUS the fulfillment writes on the sons: 'and Joseph's broth… | 1 | 1 | 7 |
| bread_and_lentils_given | transfer | bread and lentils given — the TRANSFER the meal writes on Esau, Jacob the counterparty: '… | 1 | 1 | 7 |
| bribe_for_blood_taker_cursed | status | the taker of a bribe for blood cursed — the STATUS the line twelve_curses_declared writes… | 1 | 1 | 7 |
| brought_up_promised | heaven | to be brought up promised — the HEAVEN entry the night vision writes on Jacob: 'I will go… | 1 | 1 | 7 |
| camp_evil_thing_guarded | status | the camp guarded from every evil thing — the STATUS the line camp_holiness_declared write… | 1 | 1 | 7 |
| captains_appointed_commanded | status | the captains' appointment commanded — the STATUS the line war_speech_declared writes on I… | 1 | 1 | 7 |
| children_demanded | status | children demanded — the STATUS the demand writes on Rachel: 'give me children, and if not… | 1 | 1 | 7 |
| clothed_in_skins | status | clothed in skins — the STATUS the making writes on the two: 'and the LORD God made for th… | 1 | 1 | 7 |
| convoy_declined | status | the convoy declined — the STATUS the refusal writes on Jacob: 'let me station with you so… | 1 | 1 | 7 |
| court_justification_commanded | status | the court's justification commanded — the STATUS the line lashes_declared writes on Israe… | 1 | 1 | 7 |
| covenant_of_salt | status | a covenant of salt — the STATUS the grant's close writes on Aaron: 'all the terumot of th… | 1 | 2 | 7 |
| cup_planted | status | the cup planted — the STATUS the order writes on the steward: 'fill the men's bags with f… | 1 | 1 | 7 |
| descent_refused | status | the descent refused — the STATUS the refusal writes on Jacob: 'my son shall not go down w… | 1 | 1 | 7 |
| diviner_barred | block | the diviner barred — the BLOCK the line diviners_barred writes on Israel: 'A DIVINER OF D… | 1 | 1 | 7 |
| ebal_offerings_commanded | status | the offerings on Ebal commanded — the STATUS the line stones_altar_declared writes on Isr… | 1 | 1 | 7 |
| elders_declaration_commanded | status | the elders' declaration commanded — the STATUS the line heifer_rite_declared writes on Is… | 1 | 1 | 7 |
| evil_report_brought | status | an evil report brought — the STATUS the header's clause writes on Joseph: 'and Joseph bro… | 1 | 1 | 7 |
| false_word_test_declared | status | the false word's test declared — the STATUS the line prophet_law_declared writes on Israe… | 1 | 1 | 7 |
| familiar_spirit_barred | block | the familiar spirit barred — the BLOCK the line diviners_barred writes on Israel: 'OR A F… | 1 | 1 | 7 |
| far_cities_scope_declared | status | the far cities' scope declared — the STATUS the line siege_law_declared writes on Israel:… | 1 | 1 | 7 |
| fathers_wife_lier_cursed | status | he who lies with his father's wife cursed — the STATUS the line twelve_curses_declared wr… | 1 | 1 | 7 |
| feared | status | feared — the STATUS the fear writes on the Moabites: 'and Moab feared greatly before the … | 1 | 1 | 7 |
| feared_joseph | status | feared Joseph — the STATUS the father's death writes on the sons: 'and Joseph's brothers … | 1 | 1 | 7 |
| fearful_exemption_commanded | status | the fearful man's exemption commanded — the STATUS the line war_speech_declared writes on… | 1 | 1 | 7 |
| fell_before_his_brothers | status | fell before his brothers — the STATUS the geographical close writes on Ishmael: 'and they… | 1 | 1 | 7 |
| fiery_law_from_his_right_hand_declared | status | the fiery law from His right hand declared — the STATUS the line moses_blessed_israel_bef… | 1 | 1 | 7 |
| fire_from_before_the_lord | status | fire from before the LORD — the STATUS written on the altar when the new fire descends an… | 1 | 1 | 7 |
| first_fruits_declaration_commanded | status | the first fruits' declaration commanded — the STATUS the line first_fruits_declared write… | 1 | 1 | 7 |
| first_fruits_recital_commanded | status | the first fruits' recital commanded — the STATUS the line first_fruits_declared writes on… | 1 | 1 | 7 |
| flock_removed | status | the flock removed — the STATUS the same day removal writes on Laban, with the three days'… | 1 | 1 | 7 |
| flood_barred | block | the flood barred — the BLOCK the covenant's first clause writes on the earth: 'all flesh … | 1 | 1 | 7 |
| ghost_consulting_barred | block | the consulting of a ghost barred — the BLOCK the line diviners_barred writes on Israel: '… | 1 | 1 | 7 |
| gift_presented | transfer | the gift presented — the TRANSFER to Joseph: 'and they made ready the gift against Joseph… | 1 | 1 | 7 |
| grave_marked | status | the grave marked — the STATUS the pillar writes on Rachel's grave: 'and Jacob set up a pi… | 1 | 1 | 7 |
| grudge_held | status | a grudge held — the STATUS the hatred writes on Esau: 'and Esau bore a grudge against Jac… | 1 | 1 | 7 |
| gulp_demanded | status | the gulp demanded — the STATUS the cry writes on Esau: 'let me gulp, please, of this red,… | 1 | 1 | 7 |
| hanging_after_death_commanded | status | the hanging after death commanded — the STATUS the line hanged_burial_declared writes on … | 1 | 1 | 7 |
| head_lifted_off_due | timer | the head to be lifted off — the TIMER the interpretation sets on the baker: 'in yet three… | 1 | 1 | 7 |
| hearken_and_do_commanded | status | hearken and do commanded — the STATUS the line people_this_day_declared writes on Israel:… | 1 | 1 | 7 |
| heart_stolen | status | the heart stolen — the STATUS the second theft writes on Laban: 'and Jacob stole the hear… | 1 | 1 | 7 |
| held_in_custody | body | held in custody — the BODY entry the binding writes on Simeon: 'and he took Simeon from t… | 1 | 1 | 7 |
| hoshea_speaks_the_song_beside_moses | status | Hoshea speaks the song beside Moses — the STATUS the line song_spoken_by_moses_and_hoshea… | 1 | 1 | 7 |
| house_charged | status | the house charged — the STATUS the divine soliloquy writes on Abraham: 'for I have known … | 1 | 1 | 7 |
| house_ordered | status | the house ordered — the STATUS Joseph's order writes on the steward: 'bring the men home,… | 1 | 1 | 7 |
| i_kill_and_make_alive_none_delivers | status | I kill and I make alive, none delivers — the STATUS the line song_i_am_he_declared writes… | 1 | 1 | 7 |
| interpreter_between | status | the interpreter between — the STATUS the aside writes on Joseph: 'and they did not know t… | 1 | 1 | 7 |
| it_is_your_life_no_empty_matter | status | it is your life, no empty matter — the STATUS the line set_your_heart_no_empty_matter_dec… | 1 | 1 | 7 |
| josephs_hand_on_the_eyes | heaven | Joseph's hand on the eyes — the HEAVEN entry the vision writes on Jacob: 'and Joseph shal… | 1 | 1 | 7 |
| journey_of_three_days | timer | a journey of three days — the TIMER the ark's setting out writes on the ark's body: 'and … | 1 | 2 | 7 |
| kept_for_a_sign | status | kept for a sign — the STATUS the return writes on Aaron's staff: 'return Aaron's staff be… | 1 | 2 | 7 |
| kin_told | status | the kin told — the STATUS the telling writes on Rachel: 'and Jacob told Rachel that he wa… | 1 | 1 | 7 |
| laborer_eating_permitted | status | the laborer's eating permitted — the STATUS the line laborer_vineyard_grain_declared writ… | 1 | 1 | 7 |
| land_defilement_barred | block | the land's defilement barred — the BLOCK the line hanged_burial_declared writes on Israel… | 1 | 1 | 7 |
| laughed_within | status | laughed within herself — the STATUS on Sarah: 'and Sarah laughed within herself, saying: … | 1 | 1 | 7 |
| law_written_very_plainly_commanded | status | the law written very plainly commanded — the STATUS the line stones_altar_declared writes… | 1 | 1 | 7 |
| leave_granted | status | leave granted — the STATUS Pharaoh's answer writes on Joseph: 'and Pharaoh said: go up an… | 1 | 1 | 7 |
| leprosy_priests_teaching_commanded | status | the leprosy's charge by the priests' teaching commanded — the STATUS the line leprosy_mir… | 1 | 1 | 7 |
| let_me_die_said | status | let me die said — the STATUS the reunion writes on Jacob: 'and Joseph bound his chariot, … | 1 | 1 | 7 |
| lost_thing_return_commanded | status | the lost thing's return commanded — the STATUS the line lost_thing_declared writes on Isr… | 1 | 1 | 7 |
| mandrakes_found | status | mandrakes found — the STATUS the find writes on Reuben: 'and Reuben went in the days of t… | 1 | 1 | 7 |
| manslayer_flight_permitted | status | the manslayer's flight permitted — the STATUS the line manslayer_and_murderer_declared wr… | 1 | 1 | 7 |
| memorial_before_the_lord | status | a memorial before the LORD — the STATUS the officers' gold writes on the children of Isra… | 1 | 2 | 7 |
| month_dwelt | status | a month dwelt — the STATUS the month writes on Jacob: 'and he dwelt with him a month of d… | 1 | 1 | 7 |
| murderer_extradition_commanded | status | the murderer's extradition commanded — the STATUS the line manslayer_and_murderer_declare… | 1 | 1 | 7 |
| name_declared | status | the Name declared — the STATUS the bush's answer writes on God's own entry: 'I will be wh… | 1 | 1 | 7 |
| necromancer_barred | block | the necromancer barred — the BLOCK the line diviners_barred writes on Israel: 'OR ONE WHO… | 1 | 1 | 7 |
| newlywed_year_exemption_commanded | status | the newlywed's year of exemption commanded — the STATUS the line newlywed_millstone_kidna… | 1 | 1 | 7 |
| nothing_alive_left_commanded | status | nothing alive left commanded — the STATUS the line seven_nations_herem_declared writes on… | 1 | 1 | 7 |
| offering_of_the_son_owed | debit | the offering of the son owed — the DEBIT the command lays on Abraham: 'take now your son,… | 1 | 1 | 7 |
| omer_kept | status | the omer kept — the STATUS on the jar: 'take one jar and put there the fill of the omer o… | 1 | 1 | 7 |
| outcry_to_be_seen | heaven | the outcry to be seen — the HEAVEN entry the descent resolve writes on Sodom: 'the cry of… | 1 | 1 | 7 |
| pardoned | status | pardoned — the STATUS the LORD's word writes on Israel: 'and the LORD said: I have pardon… | 1 | 2 | 7 |
| peace_given | status | peace given — the STATUS the steward's answer writes on the sons: 'peace to you, fear not… | 1 | 1 | 7 |
| pieces_cut | status | the pieces cut — the STATUS the rite writes on the pieces: 'and he took him all these and… | 1 | 1 | 7 |
| place_seen_on_the_third_day | status | the place seen on the third day — the STATUS the sighting writes on Abraham: 'on the thir… | 1 | 1 | 7 |
| priest_war_speech_commanded | status | the priest's war speech commanded — the STATUS the line war_speech_declared writes on Isr… | 1 | 1 | 7 |
| priests_approach_commanded | status | the priests' approach commanded — the STATUS the line heifer_rite_declared writes on Isra… | 1 | 1 | 7 |
| priests_standing_chosen | status | the priests chosen to stand — the STATUS the line priests_dues_declared writes on Israel:… | 1 | 1 | 7 |
| rebellious_son_stoning_commanded | status | the rebellious son's stoning commanded — the STATUS the line rebellious_son_declared writ… | 1 | 1 | 7 |
| remembrance_asked | status | remembrance asked — the STATUS the petition writes on Joseph: 'but if you remember me wit… | 1 | 1 | 7 |
| rescue_urged | status | rescue urged — the STATUS Reuben's redirect writes on him: 'and Reuben heard, and rescued… | 1 | 1 | 7 |
| return_at_the_season | timer | the return at the season — the TIMER the promise sets on Sarah, due one year on: 'at the … | 1 | 1 | 7 |
| revealed_things_ours_to_do | status | the revealed things ours to do — the STATUS the line hidden_and_revealed_declared writes … | 1 | 1 | 7 |
| rods_peeled | status | the rods peeled — the STATUS the device writes on Jacob: 'and Jacob took himself fresh ro… | 1 | 1 | 7 |
| room_made | status | room made — the STATUS the third well writes on Isaac: 'and he moved from there and dug a… | 1 | 1 | 7 |
| rose_and_loaded | status | rose and loaded — the STATUS the departure writes on Jacob: 'and Jacob arose and lifted h… | 1 | 1 | 7 |
| sale_proposed | status | the sale proposed — the STATUS Judah's question writes on him: 'what profit if we kill ou… | 1 | 1 | 7 |
| sanctified_for_the_third_day | timer | sanctified for the third day — the TIMER the command sets on the people: 'sanctify them t… | 1 | 1 | 7 |
| sentence_binding_commanded | status | the sentence binding commanded — the STATUS the line high_court_declared writes on Israel… | 1 | 1 | 7 |
| shepherds_rebuked | status | the shepherds rebuked — the STATUS the rebuke writes on Jacob: 'behold, the day is still … | 1 | 1 | 7 |
| shield_promised | heaven | a shield promised — the HEAVEN entry the word writes on Abram: 'fear not, Abram; I am a s… | 1 | 1 | 7 |
| siege_males_smitten_commanded | status | the siege's males smitten commanded — the STATUS the line siege_law_declared writes on Is… | 1 | 1 | 7 |
| siege_works_permitted | status | the siege works permitted — the STATUS the line siege_trees_declared writes on Israel: 'o… | 1 | 1 | 7 |
| signs_in_hand | status | the signs in hand — the STATUS the three signs write on Moses: the staff, the hand, the w… | 1 | 1 | 7 |
| silver_and_gold_multiplying_barred | block | the multiplying of silver and gold barred — the BLOCK the line king_law_declared writes o… | 1 | 1 | 7 |
| slander_fine_commanded | status | the slanderer's fine commanded — the STATUS the line slandered_bride_declared writes on I… | 1 | 1 | 7 |
| son_promised_at_the_season | heaven | a son promised at the season — the HEAVEN entry the promise writes on Sarah: 'I will sure… | 1 | 1 | 7 |
| sons_words_heard | status | the sons' words heard — the STATUS the murmur writes on Jacob: 'and he heard the words of… | 1 | 1 | 7 |
| soothsayer_barred | block | the soothsayer barred — the BLOCK the line diviners_barred writes on Israel: 'A SOOTHSAYE… | 1 | 1 | 7 |
| sorcerer_barred | block | the sorcerer barred — the BLOCK the line diviners_barred writes on Israel: 'A SORCERER' (… | 1 | 1 | 7 |
| speech_restrained | debit | the speech restrained — the DEBIT the night dream lays on Laban: 'and God came to Laban t… | 1 | 1 | 7 |
| spies_charged | status | charged as spies — the STATUS the accusation writes on the sons: 'you are spies! to see t… | 1 | 1 | 7 |
| spoil_permitted | status | the spoil permitted — the STATUS the line siege_law_declared writes on Israel: 'only the … | 1 | 1 | 7 |
| statutes_this_day_commanded | status | the statutes commanded this day — the STATUS the line covenant_formula_declared writes on… | 1 | 1 | 7 |
| stew_boiled | status | the stew boiled — the STATUS the cooking writes on Jacob: 'and Jacob boiled a stew' — Bav… | 1 | 1 | 7 |
| stones_plastered_written_commanded | status | the stones plastered and written commanded — the STATUS the line stones_altar_declared wr… | 1 | 1 | 7 |
| stood_before_the_lord | status | stood before the LORD — the STATUS the standing writes on Abraham: 'and Abraham was still… | 1 | 1 | 7 |
| storehouses_opened | status | the storehouses opened — the STATUS the selling writes on Joseph: 'and the people cried t… | 1 | 1 | 7 |
| struggled_in_the_womb | status | struggled in the womb — the STATUS on Rebekah: 'and the children struggled within her, an… | 1 | 1 | 7 |
| surplus_to_the_house | transfer | the surplus to the house — the TRANSFER written when the work is 'enough... and there was… | 1 | 1 | 7 |
| terror_of_god | status | a terror of God — the STATUS the journey's verse writes on the cities around: 'and they j… | 1 | 1 | 7 |
| three_cities_separated_commanded | status | three cities separated commanded — the STATUS the line refuge_cities_declared writes on I… | 1 | 1 | 7 |
| three_more_cities_conditioned | status | three more cities conditioned — the STATUS the line refuge_cities_declared writes on Isra… | 1 | 1 | 7 |
| tithe_removal_commanded | status | the tithe's removal commanded — the STATUS the line tithe_confession_declared writes on I… | 1 | 1 | 7 |
| told_on_the_third_day | status | told on the third day — the STATUS the report writes on Laban, the ordinal parsed: 'and i… | 1 | 1 | 7 |
| torah_through_moses | status | the Torah through Moses — the STATUS the request for a mediator writes on Israel: 'go you… | 1 | 1 | 7 |
| trembled | status | trembled — the STATUS the trembling writes on Isaac: 'and Isaac trembled a very great tre… | 1 | 1 | 7 |
| tribute_service_commanded | status | tribute and service commanded — the STATUS the line siege_law_declared writes on Israel: … | 1 | 1 | 7 |
| twelve_princes | status | twelve princes — the STATUS the closing count writes on Ishmael: 'these are the sons of I… | 1 | 1 | 7 |
| vineyard_planted | status | a vineyard planted — the STATUS the planting writes on Noah: 'and Noah the man of the gro… | 1 | 1 | 7 |
| wagons_assigned | transfer | the wagons assigned — the TRANSFER Moses' distribution writes to the Levites by house: tw… | 1 | 1 | 7 |
| way_prepared_commanded | status | the way prepared commanded — the STATUS the line refuge_cities_declared writes on Israel:… | 1 | 1 | 7 |
| well_dug | status | a well dug — the STATUS the digging writes on Isaac at Beersheba: 'and Isaac's servants d… | 1 | 1 | 7 |
| wells_stopped | status | the wells stopped — the STATUS the stopping writes on the wells of Abraham: 'and all the … | 1 | 1 | 7 |
| whole_stones_altar_commanded | status | the altar of whole stones commanded — the STATUS the line stones_altar_declared writes on… | 1 | 1 | 7 |
| wholeness_commanded | status | wholeness commanded — the STATUS the line diviners_barred writes on Israel: 'WHOLE SHALL … | 1 | 1 | 7 |
| widows_garment_pledge_barred | block | the widow's garment in pledge barred — the BLOCK the line fathers_sons_stranger_gleanings… | 1 | 1 | 7 |
| wife_seizing_hand_cut_commanded | status | the seizing wife's hand cut off commanded — the STATUS the line wrestlers_weights_declare… | 1 | 1 | 7 |
| with_you_promised | heaven | with you promised — the HEAVEN entry the promise's fourth clause writes on Jacob: 'and be… | 1 | 1 | 7 |
| wombs_shut | status | the wombs shut — the STATUS the narrator's flashback writes on Abimelech's house: 'for th… | 1 | 1 | 7 |
| years_confessed | status | the years confessed — the STATUS the answer writes on Jacob: 'how many are the days of th… | 1 | 1 | 7 |
| all_is_mine_claimed | status | all is mine claimed — the STATUS the answer writes on Laban: 'the daughters are my daught… | 1 | 1 | 6 |
| amalek_forgetting_barred | block | forgetting Amalek barred — the BLOCK the line amalek_remembrance_declared writes on Israe… | 1 | 1 | 6 |
| amen_answered_commanded | status | Amen answered commanded — the STATUS the line twelve_curses_declared writes on Israel: 'A… | 1 | 1 | 6 |
| ammon_moab_peace_barred | block | seeking Ammon's and Moab's peace barred — the BLOCK the line fathers_wife_assembly_declar… | 1 | 1 | 6 |
| beast_lier_cursed | status | he who lies with any beast cursed — the STATUS the line twelve_curses_declared writes on … | 1 | 1 | 6 |
| benjamin_seen | status | Benjamin seen — the STATUS the sight writes on Joseph: 'and he lifted his eyes and saw Be… | 1 | 1 | 6 |
| birthright_dismissed | status | the birthright dismissed — the STATUS the speech writes on Esau: 'behold, I am going to d… | 1 | 1 | 6 |
| blessing_returned | transfer | the blessing returned — the TRANSFER to Esau at Jacob's urging: 'take, please, my blessin… | 1 | 1 | 6 |
| blind_misleader_cursed | status | the blind man's misleader cursed — the STATUS the line twelve_curses_declared writes on I… | 1 | 1 | 6 |
| boundary_witnessed | status | the boundary witnessed — the STATUS the oath's content writes on the heap and pillar: 'wi… | 1 | 1 | 6 |
| brother_degradation_barred | block | the brother's degradation barred — the BLOCK the line lashes_declared writes on Israel: '… | 1 | 1 | 6 |
| canaan_cursed | status | Canaan cursed — the STATUS the first human curse writes on Canaan: 'cursed be Canaan; a s… | 1 | 1 | 6 |
| charges_laid | status | the charges laid — the STATUS the quarrel words write on Laban: 'what have you done, that… | 1 | 1 | 6 |
| city_built | status | a city built — the STATUS on the city, Cain the builder: 'and he was building a city and … | 1 | 1 | 6 |
| concubine_lain_with | status | the concubine lain with — the STATUS the act writes on Reuben: 'and Reuben went and lay w… | 1 | 1 | 6 |
| counsel_accepted | status | the counsel accepted — the STATUS the court's approval writes on Pharaoh: 'and the word w… | 1 | 1 | 6 |
| covenant_promised | heaven | the covenant promised — the HEAVEN entry the word writes on Noah: 'and I will establish M… | 1 | 1 | 6 |
| cult_prostitution_barred | block | cult prostitution barred — the BLOCK the line slave_hire_interest_declared writes on Isra… | 1 | 1 | 6 |
| cup_found | status | the cup found — the STATUS the search writes on Benjamin: 'and he searched, at the eldest… | 1 | 1 | 6 |
| daughter_born | status | a daughter born — the STATUS the one daughter writes on Leah: 'and afterward she bore a d… | 1 | 1 | 6 |
| daughters_offered | status | the daughters offered — the STATUS the vile offer writes on Lot: 'behold now, I have two … | 1 | 1 | 6 |
| dead_before_him | status | the dead before him — the STATUS the death writes on the mourner until the burial: 'Abrah… | 1 | 1 | 6 |
| descended_on_the_mountain | status | descended on the mountain — the STATUS the descent writes on the mountain: 'and the LORD … | 1 | 1 | 6 |
| died_before_his_father | status | died before his father — the STATUS the ledger's deviant death writes on Haran: 'and Hara… | 1 | 1 | 6 |
| diverse_measures_barred | block | diverse measures barred — the BLOCK the line wrestlers_weights_declared writes on Israel:… | 1 | 1 | 6 |
| diverse_weights_barred | block | diverse weights barred — the BLOCK the line wrestlers_weights_declared writes on Israel: … | 1 | 1 | 6 |
| dreams_remembered | status | the dreams remembered — the STATUS the memory writes on Joseph: 'and Joseph remembered th… | 1 | 1 | 6 |
| egypt_emptied | transfer | Egypt emptied — the TRANSFER the asking writes from the Egyptians to the people: 'and the… | 1 | 1 | 6 |
| errand_given | status | the errand given — the STATUS the summons writes on Joseph: 'go now, see the peace of you… | 1 | 1 | 6 |
| exit_owed | debit | the exit owed — the DEBIT the command lays on Noah: 'go out from the ark, you and your wi… | 1 | 1 | 6 |
| eyes_opened | status | the eyes opened — the STATUS on the two: 'and the eyes of both of them were opened and th… | 1 | 1 | 6 |
| famine_seven_years | timer | the famine's seven years — the TIMER the famine's beginning sets on the land of Egypt: 'a… | 1 | 1 | 6 |
| fear_answered | status | fear answered — the STATUS the answer writes on Jacob: 'because I was afraid, for I said:… | 1 | 1 | 6 |
| feared_at_the_door | status | feared at the door — the STATUS the fear writes on the sons: 'and the men feared, for the… | 1 | 1 | 6 |
| feet_washed | status | feet washed — the STATUS the hospitality writes on the sons: 'and the man brought the men… | 1 | 1 | 6 |
| fifth_to_pharaoh | status | a fifth to Pharaoh — the STATUS the statute writes on Egypt: 'and you shall give a fifth … | 1 | 1 | 6 |
| finder_a_slave_ruled | status | the finder a slave ruled — the STATUS the steward's softening writes on him: 'now also, a… | 1 | 1 | 6 |
| first_husband_retaking_barred | block | the first husband's retaking barred — the BLOCK the line divorce_declared writes on Israe… | 1 | 1 | 6 |
| five_years_of_famine_left | timer | five years of famine left — the TIMER Joseph's word sets on the land of Egypt at the unma… | 1 | 1 | 6 |
| flocks_separated | status | the flocks separated — the STATUS the sorting writes on Jacob: 'and Jacob separated the l… | 1 | 1 | 6 |
| found_wandering | status | found wandering — the STATUS the man's finding writes on Joseph: 'and a man found him, an… | 1 | 1 | 6 |
| fugitive_and_wanderer | status | a fugitive and a wanderer — Cain's sentence: 'when you work the ground it shall no more g… | 1 | 1 | 6 |
| go_owed | debit | the going owed — the DEBIT the call lays on Abram toward Heaven: 'go you from your land a… | 1 | 1 | 6 |
| hand_cutting_pity_barred | block | the hand cutting's pity barred — the BLOCK the line wrestlers_weights_declared writes on … | 1 | 1 | 6 |
| harlots_hire_dogs_price_barred | block | the harlot's hire and the dog's price barred — the BLOCK the line slave_hire_interest_dec… | 1 | 1 | 6 |
| hiding_from_lost_thing_barred | block | hiding from the lost thing barred — the BLOCK the line lost_thing_declared writes on Isra… | 1 | 1 | 6 |
| hireling_oppression_barred | block | the hireling's oppression barred — the BLOCK the line pledge_wage_declared writes on Isra… | 1 | 1 | 6 |
| honesty_pleaded | status | honesty pleaded — the STATUS the defense writes on the sons: 'we are all sons of one man;… | 1 | 1 | 6 |
| house_bloodguilt_barred | block | the house's bloodguilt barred — the BLOCK the line garments_nest_parapet_declared writes … | 1 | 1 | 6 |
| house_of_unshod_named | status | the house of the unshod named — the STATUS the line levirate_declared writes on Israel: '… | 1 | 1 | 6 |
| house_surrounded | status | the house surrounded — the STATUS the ring writes on Lot: 'the men of the city, the men o… | 1 | 1 | 6 |
| houses_made | status | houses made — the STATUS the reward writes on the midwives: 'and He made them houses' — S… | 1 | 1 | 6 |
| image_maker_cursed | status | the image's maker cursed — the STATUS the line twelve_curses_declared writes on Israel: '… | 1 | 1 | 6 |
| in_the_pit | body | in the pit — the BODY entry the throwing writes on Joseph: 'and they took him and threw h… | 1 | 1 | 6 |
| interest_to_brother_barred | block | interest to your brother barred — the BLOCK the line slave_hire_interest_declared writes … | 1 | 1 | 6 |
| israel_declared_the_lord_god | status | Israel has declared the LORD its God — the STATUS the line covenant_formula_declared writ… | 1 | 1 | 6 |
| journeys_recorded | status | the journeys recorded — the STATUS the writing writes on the people: 'and Moses wrote the… | 1 | 2 | 6 |
| judgment_perverter_cursed | status | the judgment's perverter cursed — the STATUS the line twelve_curses_declared writes on Is… | 1 | 1 | 6 |
| keeper_account | status | the keeper's account — the STATUS the twenty years' reckoning writes on Jacob, THE PAID K… | 1 | 1 | 6 |
| kingdom_founded | status | a kingdom founded — the STATUS the table's one narrative writes on Nimrod: 'and the begin… | 1 | 1 | 6 |
| knife_taken | status | the knife taken — the STATUS the reach writes on Abraham: 'and Abraham sent his hand and … | 1 | 1 | 6 |
| laborer_vessel_barred | block | the laborer's vessel barred — the BLOCK the line laborer_vineyard_grain_declared writes o… | 1 | 1 | 6 |
| lads_left | status | the lads left — the STATUS the instruction writes on the two lads: 'stay here with the do… | 1 | 1 | 6 |
| lamb_asked | status | the lamb asked — the STATUS the question and its answer write on Isaac: 'here is the fire… | 1 | 1 | 6 |
| land_caused_to_sin_barred | block | causing the land to sin barred — the BLOCK the line divorce_declared writes on Israel: 'A… | 1 | 1 | 6 |
| landmark_mover_cursed | status | the landmark's mover cursed — the STATUS the line twelve_curses_declared writes on Israel… | 1 | 1 | 6 |
| laugh_denied | status | the laugh denied — the STATUS the denial and the correction write on Sarah: 'and Sarah de… | 1 | 1 | 6 |
| law_non_upholder_cursed | status | he who does not uphold the words of this law cursed — the STATUS the line twelve_curses_d… | 1 | 1 | 6 |
| levirate_marriage_commanded | status | the levirate marriage commanded — the STATUS the line levirate_declared writes on Israel:… | 1 | 1 | 6 |
| lingered | status | lingered — the STATUS the delay writes on Lot: 'and he lingered' — the verb's only seat i… | 1 | 1 | 6 |
| loathing_stated | status | the loathing stated — the STATUS the pretext writes on Rebekah: 'I loathe my life because… | 1 | 1 | 6 |
| millstone_pledge_barred | block | the millstone's pledge barred — the BLOCK the line newlywed_millstone_kidnapper_declared … | 1 | 1 | 6 |
| mohar_offered_unbounded | status | the mohar offered without bound — the STATUS Shechem's blank check writes on him: 'multip… | 1 | 1 | 6 |
| mother_in_law_lier_cursed | status | he who lies with his mother in law cursed — the STATUS the line twelve_curses_declared wr… | 1 | 1 | 6 |
| mouth_opened | heaven | the mouth opened — HEAVEN's entry on the she ass: 'and the LORD opened the mouth of the s… | 1 | 2 | 6 |
| not_heard | status | not heard — the STATUS the people's state writes at the speaking: 'and they did not hear … | 1 | 1 | 6 |
| now_you_will_see | heaven | now you will see — the HEAVEN entry Sanhedrin 111a reads off 6:1's 'NOW you will see what… | 1 | 1 | 6 |
| offenses_recalled | status | the offenses recalled — the STATUS the cupbearer's speech writes on him: 'my offenses I r… | 1 | 1 | 6 |
| olive_second_beating_barred | block | the olive's second beating barred — the BLOCK the line fathers_sons_stranger_gleanings_de… | 1 | 1 | 6 |
| one_dream | status | one dream — the STATUS the interpretation writes on Pharaoh: 'the dream of Pharaoh is one… | 1 | 1 | 6 |
| only_noah_remained | status | only Noah remained — the STATUS the remnant clause writes on Noah: 'and only Noah remaine… | 1 | 1 | 6 |
| overheard | status | overheard — the STATUS the listening writes on Rebekah: 'and Rebekah was listening when I… | 1 | 1 | 6 |
| ox_ass_plowing_barred | block | plowing with an ox and an ass barred — the BLOCK the line mixtures_tassels_declared write… | 1 | 1 | 6 |
| parent_dishonorer_cursed | status | the parents' dishonorer cursed — the STATUS the line twelve_curses_declared writes on Isr… | 1 | 1 | 6 |
| passed_between_the_pieces | status | passed between the pieces — the STATUS the fire writes on the pieces: 'and behold, a smok… | 1 | 1 | 6 |
| pillar_leads | status | the pillar leads — the STATUS on the camp: 'and the LORD went before them by day in a pil… | 1 | 1 | 6 |
| quarreled_with_laban | status | quarreled with Laban — the STATUS the burning writes on Jacob: 'and it burned for Jacob, … | 1 | 1 | 6 |
| rapist_divorce_barred | block | the rapist's divorce barred — the BLOCK the line adultery_betrothed_seducer_declared writ… | 1 | 1 | 6 |
| rebelled | status | rebelled — the STATUS the annal's clock writes on the five kings: 'twelve years they serv… | 1 | 1 | 6 |
| recognized_one_way | status | recognized one way — the STATUS the meeting writes on Joseph: 'and Joseph saw his brother… | 1 | 1 | 6 |
| regarded | heaven | regarded — the HEAVEN entry the offering's acceptance writes on Abel: 'and the LORD regar… | 1 | 1 | 6 |
| resolved_to_go | status | resolved to go — the STATUS the resolve writes on Jacob: 'and Israel said: enough! Joseph… | 1 | 1 | 6 |
| returned_to_egypt | status | returned to Egypt — the STATUS the return writes on the sons: 'and Joseph returned to Egy… | 1 | 1 | 6 |
| robe_uncut | block | the robe uncut — the BLOCK written on the robe's collar: its opening woven with a border … | 1 | 1 | 6 |
| sale_demanded | status | the sale demanded — the STATUS the push writes on Jacob: 'sell me as of this day your bir… | 1 | 1 | 6 |
| savor_smelled | status | the savor smelled — the STATUS the smelling writes on God's own entry: 'and the LORD smel… | 1 | 1 | 6 |
| secret_smiter_cursed | status | the secret smiter cursed — the STATUS the line twelve_curses_declared writes on Israel: '… | 1 | 1 | 6 |
| seed_given | transfer | seed given — the TRANSFER the third exchange writes to Egypt: 'behold, I have bought you … | 1 | 1 | 6 |
| seed_to_serve_four_hundred | heaven | the seed to serve four hundred years — the HEAVEN entry the decree writes on the seed of … | 1 | 1 | 6 |
| seen_sporting | status | seen sporting — the STATUS the window writes on Isaac: 'and it was, when the days were lo… | 1 | 1 | 6 |
| seir_promised | heaven | Seir promised — the HEAVEN entry Jacob's word writes on himself: 'until I come to my lord… | 1 | 1 | 6 |
| service_audited | status | the service audited — the STATUS the audit writes on Jacob: 'you know how I have served y… | 1 | 1 | 6 |
| seven_days_reprieve | timer | the seven days' reprieve — the TIMER the call sets: 'for in yet seven days I will rain on… | 1 | 1 | 6 |
| seven_years_owed | debit | seven years owed — the DEBIT the wage agreement lays on Jacob toward Laban: 'I will serve… | 1 | 1 | 6 |
| seven_years_service | timer | the seven years' service — the TIMER the agreement sets on Jacob, due seven years on: 'an… | 1 | 1 | 6 |
| sevenfold_vengeance | heaven | sevenfold vengeance — the HEAVEN entry the handler writes on Cain's account: 'therefore w… | 1 | 1 | 6 |
| shepherds_questioned | status | the shepherds questioned — the STATUS the three questions write on Jacob: 'my brothers, f… | 1 | 1 | 6 |
| shoe_loosening_rite_declared | status | the shoe's loosening rite declared — the STATUS the line levirate_declared writes on Isra… | 1 | 1 | 6 |
| sickle_swinging_barred | block | the sickle's swinging barred — the BLOCK the line laborer_vineyard_grain_declared writes … | 1 | 1 | 6 |
| sister_lier_cursed | status | he who lies with his sister cursed — the STATUS the line twelve_curses_declared writes on… | 1 | 1 | 6 |
| slanderer_divorce_barred | block | the slanderer's divorce barred — the BLOCK the line slandered_bride_declared writes on Is… | 1 | 1 | 6 |
| slave_oppression_barred | block | the slave's oppression barred — the BLOCK the line slave_hire_interest_declared writes on… | 1 | 1 | 6 |
| staff_budded | status | the staff budded — the STATUS the morrow writes on Aaron's staff: 'the staff of Aaron for… | 1 | 2 | 6 |
| substituted_for_the_firstborn | status | substituted for the firstborn — the STATUS on the tribe of Levi: 'I have taken the Levite… | 1 | 1 | 6 |
| tassels_commanded | status | the tassels commanded — the STATUS the line mixtures_tassels_declared writes on Israel: '… | 1 | 1 | 6 |
| terms_accepted | status | the terms accepted — the STATUS the delight writes on Hamor and Shechem: 'and their words… | 1 | 1 | 6 |
| theft_denied | status | the theft denied — the STATUS the answer writes on the sons: 'far be it from your servant… | 1 | 1 | 6 |
| tithe_confession_commanded | status | the tithe's confession commanded — the STATUS the line tithe_confession_declared writes o… | 1 | 1 | 6 |
| told_pharaoh | status | Pharaoh told — the STATUS the briefing writes on Joseph: 'and Joseph came and told Pharao… | 1 | 1 | 6 |
| torn_borne_beyond_duty | status | the torn borne beyond the duty — the STATUS the ordinances engine's row writes on Jacob: … | 1 | 1 | 6 |
| undertook_to_do | status | undertook to do — the STATUS the people's answer writes: 'all that the LORD has spoken we… | 1 | 1 | 6 |
| vineyard_gleaning_barred | block | the vineyard's gleaning barred — the BLOCK the line fathers_sons_stranger_gleanings_decla… | 1 | 1 | 6 |
| violated | body | violated — the BODY entry the taking writes on Dinah: 'and Shechem son of Hamor the Hivit… | 1 | 1 | 6 |
| vow_of_bethel | debit | the vow of Bethel — the DEBIT the Torah's first vow lays on Jacob toward Heaven, its valu… | 1 | 1 | 6 |
| wagons_given | transfer | wagons given — the TRANSFER the mouth of Pharaoh writes to the sons: 'and the sons of Isr… | 1 | 1 | 6 |
| warning_cited | status | the warning cited — the STATUS Judah's citation writes on him: 'the man solemnly warned u… | 1 | 1 | 6 |
| waters_sweetened | status | the waters sweetened — the STATUS the tree writes on Marah's waters: 'and the LORD showed… | 1 | 1 | 6 |
| welfare_asked | status | welfare asked — the STATUS the greeting writes on Joseph: 'is your father well, the old m… | 1 | 1 | 6 |
| wickedness_great | status | the wickedness great — the STATUS the inspection writes on humankind: 'and the LORD saw t… | 1 | 1 | 6 |
| wife_demanded | status | the wife demanded — the STATUS the demand writes on Jacob at the timer's fire: 'give my w… | 1 | 1 | 6 |
| wood_laid | status | the wood laid — the STATUS the loading writes on Isaac: 'and Abraham took the wood of the… | 1 | 1 | 6 |
| wool_linen_barred | block | wool and linen together barred — the BLOCK the line mixtures_tassels_declared writes on I… | 1 | 1 | 6 |
| work_asked | status | the work asked — the STATUS the audience writes on the sons: 'what is your work? and they… | 1 | 1 | 6 |
| work_counted | status | work counted — the STATUS the work count writes on the tribe of Levi with THE FOUR NUMBER… | 1 | 1 | 6 |
| altar_owed | debit | an altar owed — the DEBIT the command writes on Jacob: 'and make there an altar to the Go… | 1 | 1 | 5 |
| altar_plated | status | the altar plated — the STATUS the beaten censers write on the altar: 'let them be made be… | 1 | 2 | 5 |
| amalek_memory_blotting_commanded | status | the blotting of Amalek's memory commanded — the STATUS the line amalek_remembrance_declar… | 1 | 1 | 5 |
| ammon_moab_barred_forever | status | Ammon and Moab barred for ever — the STATUS the line fathers_wife_assembly_declared write… | 1 | 1 | 5 |
| ark_spec | status | the ark's spec — the STATUS the blueprint writes on the ark: three hundred cubits its len… | 1 | 1 | 5 |
| ascent_to_bethel_owed | debit | the ascent to Bethel owed — the DEBIT the command writes on Jacob: 'arise, go up to Bethe… | 1 | 1 | 5 |
| betrothed_girl_city_field_declared | status | the betrothed girl's city and field declared — the STATUS the line adultery_betrothed_sed… | 1 | 1 | 5 |
| bloods_cry | heaven | the bloods cry — the HEAVEN entry the question writes on Cain: 'the voice of your brother… | 1 | 1 | 5 |
| bones_carried | status | the bones carried — the STATUS the act writes on Moses: 'and Moses took the bones of Jose… | 1 | 1 | 5 |
| came_whole | status | came whole — the STATUS the arrival writes on Jacob: 'and Jacob came whole to the city of… | 1 | 1 | 5 |
| camp_holiness_required | status | the camp's holiness required — the STATUS the line camp_holiness_declared writes on Israe… | 1 | 1 | 5 |
| camp_latrine_commanded | status | the camp's latrine commanded — the STATUS the line camp_holiness_declared writes on Israe… | 1 | 1 | 5 |
| circumcised_by_the_condition | status | circumcised by the condition — the STATUS the gate's consent writes on the men of Shechem… | 1 | 1 | 5 |
| covenant_terms | status | the covenant's terms — the STATUS the two clauses write on Jacob: 'if you afflict my daug… | 1 | 1 | 5 |
| crushed_barred_from_assembly | status | the crushed man barred from the assembly — the STATUS the line fathers_wife_assembly_decl… | 1 | 1 | 5 |
| custom_of_the_place | status | the custom of the place — the STATUS the answer writes on Laban: 'it is not done so in ou… | 1 | 1 | 5 |
| death_decreed_over_the_woman | heaven | death decreed over the woman — the HEAVEN entry the dream writes on Abimelech: 'behold, y… | 1 | 1 | 5 |
| death_oath_on_the_thief | heaven | the death oath on the thief — the HEAVEN entry Jacob's warrant writes on Rachel, whom the… | 1 | 1 | 5 |
| divorced_wife_remarriage_permitted | status | the divorced wife's remarriage permitted — the STATUS the line divorce_declared writes on… | 1 | 1 | 5 |
| dwelt_in_seir | status | dwelt in Seir — the STATUS the withdrawal writes on Esau: 'and Esau took his wives and hi… | 1 | 1 | 5 |
| edom_egypt_third_generation_admitted | status | Edom's and Egypt's third generation admitted — the STATUS the line fathers_wife_assembly_… | 1 | 1 | 5 |
| egypt_drowned | destroy | Egypt drowned — the DESTROY entry the returning sea writes on Pharaoh's host: 'and the wa… | 1 | 1 | 5 |
| egypt_wept_seventy | timer | Egypt wept seventy — the TIMER the mourning sets on Egypt: 'and Egypt wept for him sevent… | 1 | 1 | 5 |
| embalming_forty_days | timer | the embalming's forty days — the TIMER the physicians' work sets on Jacob: 'and Joseph co… | 1 | 1 | 5 |
| evacuation_owed | debit | the evacuation owed — the DEBIT the angels' command lays on Lot: 'whoever you have here —… | 1 | 1 | 5 |
| fallen_beast_raising_commanded | status | the fallen beast's raising commanded — the STATUS the line lost_thing_declared writes on … | 1 | 1 | 5 |
| famine_in_all_lands | status | famine in all the lands — the STATUS the famine writes on the lands: 'and there was famin… | 1 | 1 | 5 |
| favor_barred | block | favor barred — the BLOCK the chapter's first line writes on Israel: 'and show them no fav… | 1 | 1 | 5 |
| firstborn_on_dead_name_commanded | status | the firstborn on the dead brother's name commanded — the STATUS the line levirate_declare… | 1 | 1 | 5 |
| five_hands | status | five hands — the STATUS the portions write on Benjamin: 'and he lifted portions from befo… | 1 | 1 | 5 |
| flight_owed | debit | the flight owed — the DEBIT the mother's counsel lays on Jacob: 'and now, my son, listen … | 1 | 1 | 5 |
| forbidden_union_offspring_barred | status | the forbidden union's offspring barred — the STATUS the line fathers_wife_assembly_declar… | 1 | 1 | 5 |
| foreign_gods_removal_owed | debit | the foreign gods' removal owed — the DEBIT the purge command writes on the house of Jacob… | 1 | 1 | 5 |
| forgotten_sheaf_commanded | status | the forgotten sheaf commanded — the STATUS the line fathers_sons_stranger_gleanings_decla… | 1 | 1 | 5 |
| fountains_split | status | the fountains split — the STATUS the date's double breach writes on the earth: 'on this d… | 1 | 1 | 5 |
| good_of_egypt_promised | heaven | the good of Egypt promised — the HEAVEN entry Pharaoh's word writes on the sons: 'and tak… | 1 | 1 | 5 |
| goshen_promised | heaven | Goshen promised — the HEAVEN entry Joseph's message writes on the house of Jacob: 'and yo… | 1 | 1 | 5 |
| ground_and_scattered | destroy | ground and scattered — the DESTROY act on the made idol: 'and he took the calf which they… | 1 | 1 | 5 |
| ground_seen_dry | status | the ground seen dry — the STATUS the uncovering writes on Noah: 'and Noah removed the cov… | 1 | 1 | 5 |
| handed_to_the_agent | transfer | handed to the husband's agent — the TRANSFER of domain the sending writes on the road: 'a… | 1 | 1 | 5 |
| hireling_wage_same_day_commanded | status | the hireling's wage on his day commanded — the STATUS the line pledge_wage_declared write… | 1 | 1 | 5 |
| house_blessed_for_joseph | status | the house blessed for Joseph's sake — the STATUS the blessing writes on the house of Poti… | 1 | 1 | 5 |
| interest_to_foreigner_permitted | status | interest to the foreigner permitted — the STATUS the line slave_hire_interest_declared wr… | 1 | 1 | 5 |
| israel_heard | status | Israel heard — the STATUS the verse's mid clause writes on Jacob: 'and Israel heard; and … | 1 | 1 | 5 |
| kidnapper_death_commanded | status | the kidnapper's death commanded — the STATUS the line newlywed_millstone_kidnapper_declar… | 1 | 1 | 5 |
| land_divided_in_three_commanded | status | the land divided in three commanded — the STATUS the line refuge_cities_declared writes o… | 1 | 1 | 5 |
| lashes_by_number_commanded | status | the lashes by number commanded — the STATUS the line lashes_declared writes on Israel: 't… | 1 | 1 | 5 |
| lashes_forty_cap_declared | status | the lashes' cap of forty declared — the STATUS the line lashes_declared writes on Israel:… | 1 | 1 | 5 |
| limb_from_living_barred | block | the limb from the living barred — the BLOCK the restrictor writes one verse after the gra… | 1 | 1 | 5 |
| limping | status | limping — the STATUS the sunrise verse writes on Jacob: 'and the sun rose upon him as he … | 1 | 1 | 5 |
| lips_utterance_binding | status | the lips' utterance binding — the STATUS the line vows_law_declared writes on Israel: 'WH… | 1 | 1 | 5 |
| living_soul | status | a living soul — the STATUS the forming writes on the man: 'and the LORD God formed the ma… | 1 | 1 | 5 |
| miriam_remembrance_commanded | status | Miriam's remembrance commanded — the STATUS the line leprosy_miriam_declared writes on Is… | 1 | 1 | 5 |
| morning_prayer_founded | status | the morning prayer founded — the STATUS the dawn return writes on Abraham: 'and Abraham r… | 1 | 1 | 5 |
| mother_bird_sending_commanded | status | the mother bird's sending commanded — the STATUS the line garments_nest_parapet_declared … | 1 | 1 | 5 |
| mourned_many_days | status | mourned many days — the STATUS the mourning writes on Jacob: 'and Jacob tore his garments… | 1 | 1 | 5 |
| mouth_appointed | status | a mouth appointed — the STATUS the LORD's word writes on Aaron toward Moses: 'and he shal… | 1 | 1 | 5 |
| nation_to_be_judged | heaven | the nation to be judged — the HEAVEN entry the decree writes on the seed of Abraham: 'and… | 1 | 1 | 5 |
| nocturnal_unclean_exit_commanded | status | the nocturnally unclean man's exit commanded — the STATUS the line camp_holiness_declared… | 1 | 1 | 5 |
| not_i_god | status | not I, God — the STATUS the disclaimer writes on Joseph: 'and Joseph answered Pharaoh, sa… | 1 | 1 | 5 |
| not_regarded | status | not regarded — the STATUS on Cain: 'but to Cain and to his offering He did not regard, an… | 1 | 1 | 5 |
| parapet_commanded | status | the parapet commanded — the STATUS the line garments_nest_parapet_declared writes on Isra… | 1 | 1 | 5 |
| pieces_owed | debit | the pieces owed — the DEBIT the command lays on Abram: 'take Me a three year old heifer, … | 1 | 1 | 5 |
| pillar_of_salt | status | a pillar of salt — the STATUS the look writes on Lot's wife: 'and his wife looked back fr… | 1 | 1 | 5 |
| pillar_raised | status | a pillar raised — the STATUS the raising writes on the pillar of Gilead: 'and Jacob took … | 1 | 1 | 5 |
| plenty_seven_years | timer | the plenty's seven years — the TIMER the counsel sets on the land of Egypt at the plenty'… | 1 | 1 | 5 |
| poor_mans_pledge_return_commanded | status | the poor man's pledge returned commanded — the STATUS the line pledge_wage_declared write… | 1 | 1 | 5 |
| prayed_for_abimelech | status | prayed for Abimelech — the STATUS the Torah's first 'and he prayed' writes on Abraham: 'a… | 1 | 1 | 5 |
| prophet_hearkening_commanded | status | the hearkening to the prophet commanded — the STATUS the line prophet_law_declared writes… | 1 | 1 | 5 |
| question_unanswered | status | the question unanswered — the STATUS the last word writes on the sons: 'and they said: sh… | 1 | 1 | 5 |
| rapist_fifty_commanded | status | the rapist's fifty commanded — the STATUS the line adultery_betrothed_seducer_declared wr… | 1 | 1 | 5 |
| refusal_at_gate_declared | status | the refusal at the gate declared — the STATUS the line levirate_declared writes on Israel… | 1 | 1 | 5 |
| restored_to_the_cup | status | restored to the cup — the STATUS the birthday writes on the cupbearer: 'and he restored t… | 1 | 1 | 5 |
| return_to_dust | heaven | to return to dust — the HEAVEN entry the mortality clause writes on the man: 'until you r… | 1 | 1 | 5 |
| same_day_burial_commanded | status | the same day burial commanded — the STATUS the line hanged_burial_declared writes on Isra… | 1 | 1 | 5 |
| second_seven_owed | debit | the second seven owed — the DEBIT the week's condition lays on Jacob toward Laban: 'for t… | 1 | 1 | 5 |
| second_seven_service | timer | the second seven years' service — the TIMER the second contract sets on Jacob, due seven … | 1 | 1 | 5 |
| seed_multiplied | heaven | the seed multiplied — the HEAVEN entry the angel's promise writes on Hagar: 'I will great… | 1 | 1 | 5 |
| set_on_the_pole | status | set on the pole — the STATUS the making writes on the copper serpent: 'and Moses made a s… | 1 | 2 | 5 |
| sought_to_kill | body | sought to kill — the BODY threat the king's pursuit writes on Moses: 'and he sought to ki… | 1 | 1 | 5 |
| spared_for_the_ten | heaven | spared for the ten — the HEAVEN entry the last grant writes on Sodom: 'I will not destroy… | 1 | 1 | 5 |
| speckled_wage_agreed | debit | the speckled wage agreed — the DEBIT the new contract lays on Laban toward Jacob: 'you sh… | 1 | 1 | 5 |
| stone_rolled_alone | status | the stone rolled alone — the STATUS the deed writes on Jacob: 'and Jacob drew near and ro… | 1 | 1 | 5 |
| straw_withheld | status | straw withheld — the STATUS the decree writes on the labor: 'you shall no longer give the… | 1 | 1 | 5 |
| sustained_by_the_mouth | status | sustained by the mouth of the little ones — the STATUS the provision writes on the house … | 1 | 1 | 5 |
| taken_to_pharaohs_house | body | taken to Pharaoh's house — the BODY entry the passive taking writes on Sarai, Pharaoh the… | 1 | 1 | 5 |
| thirty_at_the_standing | status | thirty at the standing — the STATUS the age verse writes on Joseph: 'and Joseph was thirt… | 1 | 1 | 5 |
| to_be_brought_out | heaven | to be brought out — the first of the five expressions of 6:6-8 as a HEAVEN entry on the p… | 1 | 1 | 5 |
| to_be_delivered | heaven | to be delivered — the second expression: 'and I will deliver you from their service' — cl… | 1 | 1 | 5 |
| to_be_redeemed | heaven | to be redeemed — the third expression: 'and I will redeem you with an outstretched arm an… | 1 | 1 | 5 |
| to_be_taken_as_a_people | heaven | to be taken as a people — the fourth expression: 'and I will take you to Me for a people'… | 1 | 1 | 5 |
| to_be_wiped | heaven | to be wiped — the HEAVEN entry the resolve writes on the generation of the flood: 'I will… | 1 | 1 | 5 |
| to_go_out_with_substance | heaven | to go out with great substance — the HEAVEN entry the decree writes on the seed of Abraha… | 1 | 1 | 5 |
| torah_expounded | status | the Torah expounded — the STATUS the frame writes on Israel at the speech's opening: 'bey… | 1 | 1 | 5 |
| tower_undertaken | status | the tower undertaken — the STATUS the two proposals write on the builders: 'come, let us … | 1 | 1 | 5 |
| unchaste_bride_stoning_commanded | status | the unchaste bride's stoning commanded — the STATUS the line slandered_bride_declared wri… | 1 | 1 | 5 |
| visitors_received | status | visitors received — the STATUS the running, bowing and serving write on Abraham: 'and he … | 1 | 1 | 5 |
| whole_just_weight_commanded | status | a whole and just weight commanded — the STATUS the line wrestlers_weights_declared writes… | 1 | 1 | 5 |
| wife_from_paddan_owed | debit | a wife from Paddan owed — the DEBIT the command lays on Jacob: 'arise, go to Paddan aram,… | 1 | 1 | 5 |
| wiped_out | destroy | wiped out — the DESTROY entry the execution writes on the generation of the flood: 'and H… | 1 | 1 | 5 |
| word_kept | status | the word kept — the STATUS the father's keeping writes on Jacob: 'and his brothers envied… | 1 | 1 | 5 |
| all_given_to_isaac | transfer | all given to Isaac — the TRANSFER the one verse writes on Isaac, Abraham the counterparty… | 1 | 1 | 4 |
| amorite_not_full | status | the Amorite's iniquity not full — the STATUS the decree's reason writes on the Amorite: '… | 1 | 1 | 4 |
| ark_intercourse_barred | block | intercourse barred in the ark — the BLOCK the tradition reads off the call's word order o… | 1 | 1 | 4 |
| ark_owed | debit | the ark owed — the DEBIT the command lays on Noah toward Heaven: 'make yourself an ark of… | 1 | 1 | 4 |
| bereavement_charged | status | bereavement charged — the STATUS the father's cry writes on Jacob: 'me you have bereaved:… | 1 | 1 | 4 |
| boarding_owed | debit | the boarding owed — the DEBIT the call lays on Noah: 'come, you and all your house, into … | 1 | 1 | 4 |
| born_on_the_knees | status | born on the knees — the STATUS the grandsons' verse writes on the sons of Machir: 'and Jo… | 1 | 1 | 4 |
| bought_by_potiphar | transfer | bought by Potiphar — the TRANSFER the purchase writes on Joseph: 'and Potiphar, Pharaoh's… | 1 | 1 | 4 |
| bound_on_the_altar | body | bound on the altar — the BODY entry the binding writes on Isaac, Abraham the counterparty… | 1 | 1 | 4 |
| bowed_on_the_bed | status | bowed on the bed's head — the STATUS the oath's close writes on Jacob: 'and Israel bowed … | 1 | 1 | 4 |
| bowed_seven_times | status | bowed seven times — the STATUS the approach writes on Jacob: 'and he himself passed befor… | 1 | 1 | 4 |
| bread_and_wine | status | bread and wine — the STATUS the priest king's bringing writes on Abram: 'and Melchizedek … | 1 | 1 | 4 |
| buried_by_both_sons | status | buried by both sons — the STATUS the burial writes on Isaac: 'and Esau and Jacob his sons… | 1 | 1 | 4 |
| called_the_hebrew | status | called the Hebrew — the STATUS the escapee's report writes on Abram: 'and the escapee cam… | 1 | 1 | 4 |
| camp_of_god_seen | status | the camp of God seen — the STATUS the meeting writes on Jacob: 'and the angels of God met… | 1 | 1 | 4 |
| comfort_refused | status | comfort refused — the STATUS the refusal writes on Jacob: 'and all his sons and all his d… | 1 | 1 | 4 |
| cursed_from_the_ground | status | cursed from the ground — Cain's sentence: 'and now cursed are you from the ground which o… | 1 | 1 | 4 |
| deceived | status | deceived — the STATUS the woman's own admission writes: 'the serpent deceived me and I at… | 1 | 1 | 4 |
| died_in_good_old_age | status | died in a good old age — the STATUS the death writes on Abraham: 'and Abraham expired and… | 1 | 1 | 4 |
| dream_of_sheaves | status | the dream of the sheaves — the STATUS the first dream writes on Joseph: 'behold, we were … | 1 | 1 | 4 |
| embalmed_and_coffined | status | embalmed and coffined — the STATUS the book's last verse writes on Joseph: 'and Joseph di… | 1 | 1 | 4 |
| embraced_and_housed | status | embraced and housed — the STATUS the welcome writes on Laban: 'and it was, when Laban hea… | 1 | 1 | 4 |
| esau_saw_the_command | status | Esau saw the command — the STATUS the two seeings write on Esau: 'and Esau saw that Isaac… | 1 | 1 | 4 |
| eyes_dim | status | the eyes dim — the STATUS the age writes on Isaac: 'and it was, when Isaac was old, that … | 1 | 1 | 4 |
| forgiven | status | forgiven — the STATUS the answer writes on the sons: 'fear not, for am I in God's place?'… | 1 | 1 | 4 |
| full_of_days | status | full of days — the STATUS the death formula writes on Isaac: 'and Isaac expired and died,… | 1 | 1 | 4 |
| funeral_ascended | status | the funeral ascended — the STATUS the procession writes on the sons: 'and Joseph went up … | 1 | 1 | 4 |
| gift_sent_ahead | transfer | a gift sent ahead — the TRANSFER of the droves from Jacob toward Esau: 'and he took from … | 1 | 1 | 4 |
| ground_cursed | status | the ground cursed — the man's sentence written on the ground: 'cursed is the ground for y… | 1 | 1 | 4 |
| hard_cases_to_moses | status | the hard cases to Moses — the STATUS on the court: 'the hard matter they brought to Moses… | 1 | 1 | 4 |
| helper_made | status | a helper made — the STATUS the building writes on the man: 'and the LORD God built the si… | 1 | 1 | 4 |
| hunt_owed | debit | the hunt owed — the DEBIT the compound command lays on Esau: 'take your gear, your quiver… | 1 | 1 | 4 |
| japheth_enlarged | heaven | Japheth enlarged — the HEAVEN entry the blessing writes on Japheth: 'God enlarge Japheth,… | 1 | 1 | 4 |
| judgments_executed_on_their_gods | status | the judgments executed on their gods — the STATUS the itinerary's record writes on Egypt … | 1 | 1 | 4 |
| ladder_dreamed | status | the ladder dreamed — the STATUS the Torah's first narrated dream writes on Jacob: 'and he… | 1 | 1 | 4 |
| loathed | status | loathed — the STATUS the loathing writes on the Moabites: 'and Moab loathed the children … | 1 | 1 | 4 |
| meat_permitted | status | meat permitted — the STATUS the second grant writes on the sons of Noah: 'every moving th… | 1 | 1 | 4 |
| muster_of_three_hundred_and_eighteen | status | the muster of three hundred and eighteen — the STATUS the mustering writes on Abram: 'and… | 1 | 1 | 4 |
| no_interpreter | status | no interpreter — the STATUS the failure writes on the magicians: 'and Pharaoh told them h… | 1 | 1 | 4 |
| out_of_the_ark | status | out of the ark — the STATUS the exit writes on Noah and his house: 'and Noah went out, an… | 1 | 1 | 4 |
| outrage_in_israel | status | an outrage in Israel — the STATUS the sons' anger writes on them: 'for he had done an out… | 1 | 1 | 4 |
| prayed_for_the_wife | status | prayed for the wife — the STATUS the entreaty writes on Isaac: 'and Isaac entreated the L… | 1 | 1 | 4 |
| priests_ground_exempt | status | the priests' ground exempt — the STATUS the exception writes on the priests of Egypt: 'on… | 1 | 1 | 4 |
| pursued_by_egypt | body | pursued by Egypt — the BODY threat on the people: 'and Egypt pursued after them and overt… | 1 | 1 | 4 |
| ram_caught | status | the ram caught — the STATUS the sighting writes on the ram: 'and Abraham lifted his eyes … | 1 | 1 | 4 |
| reckoned_righteousness | status | reckoned as righteousness — the STATUS the faith clause writes on Abram: 'and he believed… | 1 | 1 | 4 |
| returned_to_tents | status | returned to your tents — the STATUS the answer writes on Israel: 'go say to them: return … | 1 | 1 | 4 |
| revealed_to_his_brothers | status | revealed to his brothers — the STATUS the two words write on Joseph: 'I am Joseph! is my … | 1 | 1 | 4 |
| righteous_count_pleaded | status | the righteous count pleaded — the STATUS the six pleas write on Abraham, the value the la… | 1 | 1 | 4 |
| sent_by_god_declared | status | sent by God declared — the STATUS the providence speech writes on Joseph: 'do not be grie… | 1 | 1 | 4 |
| serpent_cursed | status | the serpent cursed — the first sentence: 'because you have done this, cursed are you abov… | 1 | 1 | 4 |
| settled_in_nod | status | settled in Nod — the STATUS the going out writes on Cain: 'and Cain went out from before … | 1 | 1 | 4 |
| seven_days_mourning | timer | seven days' mourning — the TIMER the threshing floor sets on the sons: 'and they came to … | 1 | 1 | 4 |
| seventy_sevenfold_claimed | status | seventy sevenfold claimed — the STATUS Lamech's song writes on himself: 'if Cain shall be… | 1 | 1 | 4 |
| shepherds_abhorred | status | shepherds abhorred — the STATUS the audience script writes on Egypt: 'for every shepherd … | 1 | 1 | 4 |
| sold_into_egypt | transfer | sold into Egypt — the TRANSFER the sale writes on Joseph: 'and Midianite men, merchants, … | 1 | 1 | 4 |
| stone_pillow | status | the stone pillow — the STATUS the stones write on Jacob: 'and he took of the stones of th… | 1 | 1 | 4 |
| strife_between_herdsmen | status | strife between the herdsmen — the STATUS the quarrel writes on the herdsmen: 'and there w… | 1 | 1 | 4 |
| substitution_offered | status | substitution offered — the STATUS the speech's end writes on Judah: 'and now, let your se… | 1 | 1 | 4 |
| surety_invoked | status | the surety invoked — the STATUS the speech writes on Judah: 'for your servant became sure… | 1 | 1 | 4 |
| sworn_to_take_nothing | status | sworn to take nothing — the STATUS the raised hand writes on Abram: 'I have lifted my han… | 1 | 1 | 4 |
| ten_donkeys_sent | transfer | ten donkeys sent — the TRANSFER to the father: 'and to his father he sent after this mann… | 1 | 1 | 4 |
| ten_went_down | status | ten went down — the STATUS the descent writes on the sons: 'and the ten brothers of Josep… | 1 | 1 | 4 |
| ten_years_childless | status | ten years childless — the STATUS the giving's clause writes on Sarai: 'at the end of ten … | 1 | 1 | 4 |
| thigh_dislocated | body | the thigh dislocated — the BODY entry the wrestling writes on Jacob: 'and he touched the … | 1 | 1 | 4 |
| thousand_silver_covering | transfer | a thousand silver as a covering — the TRANSFER the king's word writes on Sarah: 'behold, … | 1 | 1 | 4 |
| to_be_brought_to_the_land | heaven | to be brought to the land — the fifth expression: 'and I will bring you to the land ... a… | 1 | 1 | 4 |
| to_work_and_keep | status | to work and to keep — the STATUS the placing writes on the man, the first office: 'and th… | 1 | 1 | 4 |
| twelve_sons_listed | status | twelve sons listed — the STATUS the roster writes on Jacob: 'and the sons of Jacob were t… | 1 | 1 | 4 |
| twenty_years_served | status | twenty years served — the STATUS the ledger's total writes on Jacob, the value twenty, pa… | 1 | 1 | 4 |
| uncovered | status | uncovered — the STATUS on Noah: 'and he was uncovered within his tent' — Bereshit Rabbah … | 1 | 1 | 4 |
| waits_for_the_word | body | waits for the word — the BODY entry the halt of a STANDING case writes on the persons: 's… | 1 | 1 | 4 |
| waters_receding | status | the waters receding — the STATUS the reversal writes on the earth: 'and the waters subsid… | 1 | 1 | 4 |
| well_with_the_stone | status | the well with the stone — the STATUS the sight writes on the well of Haran, with its prot… | 1 | 1 | 4 |
| accused_falsely | status | accused falsely — the STATUS the two tellings write on Joseph: to the men of her house 's… | 1 | 1 | 3 |
| adjudicated_last_night | status | adjudicated last night — the STATUS the verdict claim writes on Laban: 'were it not that … | 1 | 1 | 3 |
| angels_lodged | status | the angels lodged — the STATUS the urging and the turning in write on Lot: 'and he urged … | 1 | 1 | 3 |
| another_son_asked | heaven | another son asked — the HEAVEN entry the naming's prayer writes on Rachel: 'and she calle… | 1 | 1 | 3 |
| appointed_over_the_prisoners | status | appointed over the prisoners — the STATUS the second trust writes on Joseph: 'and the chi… | 1 | 1 | 3 |
| ark_built | status | the ark built — the STATUS the receipt writes on the ark: 'thus did Noah; according to al… | 1 | 1 | 3 |
| asenath_given | status | Asenath given — the STATUS the new name and the wife write on Joseph: 'and Pharaoh called… | 1 | 1 | 3 |
| assembly_of_nations_promised | heaven | an assembly of nations promised — the HEAVEN entry the blessing writes on Jacob: 'be frui… | 1 | 1 | 3 |
| blessed_at_the_ford | status | blessed at the ford — the STATUS the blessing writes on Jacob: 'why is it that you ask my… | 1 | 1 | 3 |
| blessed_by_the_priest | status | blessed by the priest — the STATUS the blessing writes on Abram, Melchizedek the counterp… | 1 | 1 | 3 |
| blessed_by_the_sword | heaven | blessed by the sword — the HEAVEN entry the anti blessing writes on Esau: 'behold, of the… | 1 | 1 | 3 |
| blessing_of_abraham_given | heaven | the blessing of Abraham given — the HEAVEN entry the send off writes on Jacob: 'and may G… | 1 | 1 | 3 |
| blessing_ratified | status | the blessing ratified — the STATUS the trembling verdict writes on Jacob: 'who then is he… | 1 | 1 | 3 |
| bodies_and_ground_offered | status | bodies and ground offered — the STATUS the second year writes on Egypt: 'and that year en… | 1 | 1 | 3 |
| bone_and_flesh | status | bone and flesh — the STATUS the kinship claim writes on Jacob: 'and Laban said to him: su… | 1 | 1 | 3 |
| broke_out_exceedingly | status | broke out exceedingly — the STATUS the wealth writes on Jacob: 'and the man broke out exc… | 1 | 1 | 3 |
| brought_out_of_ur | status | brought out of Ur — the STATUS the self naming writes on Abram: 'I am the LORD who brough… | 1 | 1 | 3 |
| burial_leave_asked | status | burial leave asked — the STATUS the request writes on Joseph: 'and the days of his weepin… | 1 | 1 | 3 |
| came_in_weary | status | came in weary — the STATUS the arrival writes on Esau: 'and Esau came in from the field, … | 1 | 1 | 3 |
| came_to_egypt | status | came to Egypt — the STATUS the descent writes on the sons of Israel: 'and Jacob arose fro… | 1 | 1 | 3 |
| canaanite_wife_barred | block | a Canaanite wife barred — the BLOCK the father's command writes on Jacob: 'and Isaac call… | 1 | 1 | 3 |
| chose_the_plain | status | chose the plain — the STATUS the choice writes on Lot: 'and Lot chose him all the plain o… | 1 | 1 | 3 |
| circumcision_conditioned | status | circumcision conditioned — the STATUS the deceitful answer writes on the sons: 'only in t… | 1 | 1 | 3 |
| coat_of_stripes_made | status | a coat of stripes made — the STATUS the father's love writes on Joseph: 'and Israel loved… | 1 | 1 | 3 |
| counsel_of_the_fifth | status | the counsel of the fifth — the STATUS Joseph's counsel writes on him: 'let Pharaoh look f… | 1 | 1 | 3 |
| covered_the_father | status | covered the father — the STATUS the backward covering writes on Shem and Japheth: 'and Sh… | 1 | 1 | 3 |
| daughters_conceived | status | the daughters conceived — the STATUS on the two daughters of Lot: 'and the two daughters … | 1 | 1 | 3 |
| death_and_slavery_offered | status | death and slavery offered — the STATUS the rash sentence writes on the sons: 'with whomev… | 1 | 1 | 3 |
| death_day_unknown | status | the death day unknown — the STATUS the speech writes on Isaac: 'behold now, I am old; I d… | 1 | 1 | 3 |
| deceit_charged | status | deceit charged — the STATUS the accusation writes on Laban: 'what is this you have done t… | 1 | 1 | 3 |
| deliverance_prayed | status | deliverance prayed — the STATUS the prayer writes on Jacob: 'deliver me, I pray, from the… | 1 | 1 | 3 |
| descended_to_see | status | descended to see — the STATUS the descent writes on the city and tower: 'and the LORD cam… | 1 | 1 | 3 |
| descent_to_egypt_barred | block | the descent to Egypt barred — the BLOCK the appearance writes on Isaac: 'do not go down t… | 1 | 1 | 3 |
| died_in_childbirth | status | died in childbirth — the STATUS the two names write on Rachel: 'and it was, as her soul w… | 1 | 1 | 3 |
| divined_blessing | status | the blessing divined — the STATUS the confession writes on Laban: 'if now I have found fa… | 1 | 1 | 3 |
| double_silver_taken | status | double silver taken — the STATUS the caravan plan writes on the sons: 'and double silver … | 1 | 1 | 3 |
| dream_of_sun_moon_stars | status | the dream of the sun, the moon and the stars — the STATUS the second dream writes on Jose… | 1 | 1 | 3 |
| dwelt_in_egypt | status | dwelt in Egypt — the STATUS the settling writes on Joseph: 'and Joseph dwelt in Egypt, he… | 1 | 1 | 3 |
| earth_corrupted | status | the earth corrupted — the STATUS the inspection writes on the earth: 'and the earth was c… | 1 | 1 | 3 |
| egyptians_eat_apart | status | the Egyptians eat apart — the STATUS the table writes on Egypt: 'and they set for him alo… | 1 | 1 | 3 |
| elder_to_serve_the_younger | heaven | the elder to serve the younger — the HEAVEN entry the oracle's last clause writes on Esau… | 1 | 1 | 3 |
| embittered | status | embittered — the STATUS on the people's lives: 'and they embittered their lives with hard… | 1 | 1 | 3 |
| enriched_for_her_sake | transfer | enriched for her sake — the TRANSFER the dealing writes from Pharaoh to Abram: 'and he de… | 1 | 1 | 3 |
| esau_approaching | status | Esau approaching — the STATUS the messengers' report writes on Jacob: 'we came to your br… | 1 | 1 | 3 |
| face_changed | status | the face changed — the STATUS the seeing writes on Laban: 'and Jacob saw the face of Laba… | 1 | 1 | 3 |
| face_fallen_on | status | the face fallen on — the STATUS the death's first act writes on Jacob: 'and Joseph fell o… | 1 | 1 | 3 |
| famine_heavy | status | the famine heavy — the STATUS the famine's weight writes on the land of Canaan: 'and the … | 1 | 2 | 3 |
| favor_in_the_keepers_eyes | status | favor in the keeper's eyes — the STATUS the kindness writes on Joseph: 'and the LORD was … | 1 | 1 | 3 |
| fear_on_beasts | status | the fear on the beasts — the STATUS Noah's blessing writes on every creature toward man: … | 1 | 1 | 3 |
| feared_god | status | feared God — the STATUS the ink states twice of the midwives as the cause of the refusal … | 1 | 1 | 3 |
| few_days_promised | heaven | a few days promised — the HEAVEN entry the mother's word writes on Rebekah: 'and you shal… | 1 | 1 | 3 |
| fled_from_the_mistress | status | fled from the mistress — the STATUS the flight writes on Hagar: 'and she fled from before… | 1 | 1 | 3 |
| fled_outside | status | fled outside — the STATUS the flight writes on Joseph: 'and he fled and went outside' (39… | 1 | 1 | 3 |
| food_gathered_as_sand | status | the food gathered as sand — the STATUS the plenty writes on Joseph: 'and the land produce… | 1 | 1 | 3 |
| foreign_gods_buried | status | the foreign gods buried — the STATUS the hiding writes on Jacob: 'and they gave to Jacob … | 1 | 1 | 3 |
| found_favor | status | found favor — the STATUS the five word verse writes on Noah: 'but Noah found favor in the… | 1 | 1 | 3 |
| fourth_generation_return | heaven | the fourth generation to return — the HEAVEN entry the decree writes on the seed of Abrah… | 1 | 1 | 3 |
| garment_left | status | the garment left — the STATUS the seizure writes on Potiphar's wife: 'and she seized him … | 1 | 1 | 3 |
| gate_of_enemies_promised | heaven | the gate of enemies promised — the HEAVEN entry the oath writes on Abraham's seed: 'and y… | 1 | 1 | 3 |
| gift_declined | status | the gift declined — the STATUS Esau's answer writes on him: 'I have much, my brother, let… | 1 | 1 | 3 |
| god_fearing_known | status | the fear of God known — the STATUS the verdict writes on Abraham: 'for now I know that yo… | 1 | 1 | 3 |
| god_of_bethel_recalled | status | the God of Bethel recalled — the STATUS the self naming writes on Jacob: 'I am the God of… | 1 | 1 | 3 |
| god_with_me | status | God with me — the STATUS Jacob's statement writes on himself, and the ink's fulfillment o… | 1 | 1 | 3 |
| goods_brought_back | transfer | the goods brought back — the TRANSFER the return writes to the king of Sodom from Abram: … | 1 | 1 | 3 |
| great_and_bitter_cry | status | a great and bitter cry — the STATUS the cry writes on Esau: 'when Esau heard his father's… | 1 | 1 | 3 |
| ground_not_cursed_again | status | the ground not cursed again — the STATUS the resolve in the heart writes on the ground: '… | 1 | 1 | 3 |
| ground_of_egypt_acquired | transfer | the ground of Egypt acquired — the TRANSFER the purchase writes to Pharaoh: 'and Joseph b… | 1 | 1 | 3 |
| half_sister_claimed | status | the half sister claimed — the STATUS the explanation writes on Sarah: 'and indeed she is … | 1 | 1 | 3 |
| hand_stayed | status | the hand stayed — the STATUS the countermand writes on Abraham: 'and he said: do not send… | 1 | 1 | 3 |
| he_goats_dreamed | status | the he goats dreamed — the STATUS the second dream writes on Jacob: 'and it was at the ti… | 1 | 1 | 3 |
| heart_numb | status | the heart numb — the STATUS the news writes on Jacob: 'and they told him, saying: Joseph … | 1 | 1 | 3 |
| heel_held | status | the heel held — the STATUS the birth writes on Jacob: 'and after that his brother came ou… | 1 | 1 | 3 |
| heir_from_the_loins | heaven | an heir from the loins — the HEAVEN entry the correction writes on Abram: 'this one shall… | 1 | 1 | 3 |
| hidden_three_months | timer | hidden three months — the TIMER the mother's act sets on the child: 'and she hid him thre… | 1 | 1 | 3 |
| holy_ground | status | holy ground — the STATUS the voice writes on the place: 'the place on which you stand is … | 1 | 1 | 3 |
| horites_listed | status | the Horites listed — the STATUS the third ledger writes on the sons of Seir: 'these are t… | 1 | 1 | 3 |
| identity_falsely_claimed | status | the identity falsely claimed — the STATUS the two claims write on Jacob: 'I am Esau your … | 1 | 1 | 3 |
| idolatry_begun | status | idolatry begun — the STATUS the agentless clause writes on Enosh's generation: 'then it w… | 1 | 1 | 3 |
| inheritance_questioned | status | the inheritance questioned — the STATUS the wives' answer writes on Rachel and Leah: 'hav… | 1 | 1 | 3 |
| intercourse_permitted | status | intercourse permitted — the STATUS the exit command's reversed order writes on Noah and h… | 1 | 1 | 3 |
| judgment_invoked | heaven | the judgment invoked — the HEAVEN entry Sarai's grievance writes on herself toward Abram:… | 1 | 1 | 3 |
| kill_intent_after_the_mourning | heaven | the kill intent after the mourning — the HEAVEN entry the heart's speech writes on Esau: … | 1 | 1 | 3 |
| land_walk_commanded | debit | the land's walk commanded — the DEBIT the command lays on Abram toward Heaven: 'arise, wa… | 1 | 1 | 3 |
| language_confounded | status | the language confounded — the STATUS the counter command writes on the builders: 'come, l… | 1 | 1 | 3 |
| led_out_of_sodom | transfer | led out of Sodom — the TRANSFER the seizing writes on Lot and his house, the angels the c… | 1 | 1 | 3 |
| libation_poured | status | a libation poured — the STATUS the pillar rite writes on the pillar of Bethel: 'and he po… | 1 | 1 | 3 |
| livestock_rescued | transfer | the livestock rescued — the TRANSFER the account writes on Jacob, Laban the counterparty:… | 1 | 1 | 3 |
| livestock_to_pharaoh | transfer | the livestock to Pharaoh — the TRANSFER the second exchange writes: 'give your livestock,… | 1 | 1 | 3 |
| looking_back_barred | block | looking back barred — the BLOCK the escape order writes on Lot and his house: 'escape for… | 1 | 1 | 3 |
| mark_set | status | a mark set — the STATUS the protective handler writes on Cain: 'and the LORD set a mark f… | 1 | 1 | 3 |
| marriage_demanded | status | marriage demanded — the STATUS the demand after the deed writes on Shechem: 'take me this… | 1 | 1 | 3 |
| master_made | status | made master — the STATUS the father's answer writes on Jacob: 'behold, I have made him ma… | 1 | 1 | 3 |
| matzot_made | status | unleavened bread baked — the STATUS the feast writes on Lot: 'and he made them a feast, a… | 1 | 1 | 3 |
| mercy_prayed | status | mercy prayed — the STATUS the father's blessing writes on Jacob: 'and El Shaddai give you… | 1 | 1 | 3 |
| mistress_despised | status | the mistress despised — the STATUS the seeing writes on Hagar toward Sarai: 'and when she… | 1 | 1 | 3 |
| mountain_barred | block | the mountain barred — the BLOCK the boundary writes on the people: 'guard yourselves agai… | 1 | 1 | 3 |
| multiplied_on_the_earth | status | multiplied on the earth — the STATUS on humankind at the prologue: 'and it was, when man … | 1 | 1 | 3 |
| night_divided | status | the night divided — the STATUS the night attack writes on Abram: 'and he divided himself … | 1 | 1 | 3 |
| night_hired_for_mandrakes | transfer | a night hired for the mandrakes — the TRANSFER the trade writes on Leah, Rachel the count… | 1 | 1 | 3 |
| not_recognized | status | not recognized — the STATUS the feeling writes on Isaac: 'and Jacob drew near to Isaac hi… | 1 | 1 | 3 |
| nurse_died | status | the nurse died — the STATUS the death notice writes on Deborah: 'and Deborah, Rebekah's n… | 1 | 1 | 3 |
| oath_to_abraham_upheld | status | the oath to Abraham upheld — the STATUS the promise's ground writes on Isaac: 'for to you… | 1 | 1 | 3 |
| overthrown | destroy | overthrown — the DESTROY entry the fire and the overturning write on the cities of the pl… | 1 | 1 | 3 |
| peleg_named_for_the_division | status | Peleg named for the division — the STATUS the naming's reason writes on Peleg: 'the name … | 1 | 1 | 3 |
| peoples_to_serve | heaven | peoples to serve — the HEAVEN entry the blessing's second clause writes on Jacob: 'may pe… | 1 | 1 | 3 |
| petition_forgotten | status | the petition forgotten — the STATUS the forgetting writes on the cupbearer: 'and the chie… | 1 | 1 | 3 |
| pharaohs_dream_doubled | status | Pharaoh's dream doubled — the STATUS the two dreams write on Pharaoh: the seven cows and … | 1 | 1 | 3 |
| pledge_offered | status | a pledge offered — the STATUS Reuben's pledge writes on him: 'my two sons you may kill if… | 1 | 1 | 3 |
| portion_reserved | status | the portion reserved — the STATUS the exception writes on the allies: 'save only what the… | 1 | 1 | 3 |
| prevailed | status | prevailed — the STATUS the hands write on Israel: 'and it was, when Moses raised his hand… | 1 | 1 | 3 |
| priesthood_removed | status | the priesthood removed — the STATUS the blessing's order writes on Melchizedek: the offic… | 1 | 1 | 3 |
| pursued_seven_days | status | pursued seven days — the STATUS the pursuit writes on Laban, the value seven, parsed: 'an… | 1 | 1 | 3 |
| quarrel_barred | block | a quarrel barred — the BLOCK Joseph's parting word sets on the sons: 'and he sent his bro… | 1 | 1 | 3 |
| raven_sent | status | the raven sent — the STATUS the first sending writes on the raven: 'and he sent out the r… | 1 | 1 | 3 |
| regretted_making_man | status | regretted making man — the STATUS the divine interior writes: 'and the LORD regretted tha… | 1 | 1 | 3 |
| rested_on_ararat | status | rested on Ararat — the STATUS the arrival writes on the ark: 'and the ark rested in the s… | 1 | 1 | 3 |
| restored_with_gifts | transfer | restored with gifts — the TRANSFER the restitution writes on Abraham, Abimelech the count… | 1 | 1 | 3 |
| righteousness_to_answer | status | righteousness to answer — the STATUS the clause writes on Jacob: 'and my righteousness sh… | 1 | 1 | 3 |
| ring_given | transfer | the ring given — the TRANSFER the investiture writes on Joseph: 'and Pharaoh removed his … | 1 | 1 | 3 |
| ruled_by_the_husband | status | ruled by the husband — the woman's sentence: 'and to your husband shall be your desire, a… | 1 | 1 | 3 |
| saved | status | saved — the STATUS the day writes on Israel: 'and the LORD saved Israel that day from the… | 1 | 1 | 3 |
| saw_and_told | status | saw and told — the STATUS the seeing writes on Ham: 'and Ham the father of Canaan saw the… | 1 | 1 | 3 |
| sealed_for_violence | status | sealed for violence — the STATUS the end decree writes on the generation: 'the end of all… | 1 | 1 | 3 |
| seasons_pledged | status | the seasons pledged — the STATUS the invariant writes on the earth: 'while the earth rema… | 1 | 1 | 3 |
| servants_to_pharaoh | status | servants to Pharaoh — the STATUS the people's answer writes on Egypt: 'you have kept us a… | 1 | 1 | 3 |
| shem_blessed | status | Shem blessed — the STATUS the first human blessing writes on Shem: 'blessed be the LORD, … | 1 | 1 | 3 |
| silver_gathered_to_pharaoh | transfer | the silver gathered to Pharaoh — the TRANSFER the famine's first year writes from Egypt t… | 1 | 1 | 3 |
| sin_at_the_door | status | sin at the door — the STATUS the counsel writes on Cain, the corpus's first IF: 'if you d… | 1 | 1 | 3 |
| slavery_of_the_finder_ruled | status | the slavery of the finder ruled — the STATUS Joseph's verdict writes on Benjamin: 'far be… | 1 | 1 | 3 |
| sold_to_potiphar | transfer | sold to Potiphar — the TRANSFER the second sale writes on Joseph: 'and the Medanites sold… | 1 | 1 | 3 |
| spied_forty_days | timer | forty days of spying — the TIMER the sending writes on the twelve, due the sending's day … | 1 | 1 | 3 |
| spirit_revived | status | the spirit revived — the STATUS the wagons write on Jacob: 'and they spoke to him all the… | 1 | 1 | 3 |
| staff_budding_awaited | timer | the staff's budding awaited — the TIMER the laying sets on Aaron's staff, due the day + 1… | 1 | 1 | 3 |
| staff_of_god | status | the staff of God — the STATUS the return writes on the staff: 'and Moses took the staff o… | 1 | 1 | 3 |
| statute_set_at_marah | status | a statute set at Marah — the STATUS the narrator's clause writes on the people: 'there He… | 1 | 1 | 3 |
| stripped_of_the_coat | status | stripped of the coat — the STATUS the arrival writes on Joseph: 'and it was, when Joseph … | 1 | 1 | 3 |
| struck_with_blindness | body | struck with blindness — the BODY entry the smiting writes on the men of Sodom: 'and the m… | 1 | 1 | 3 |
| sun_set_at_the_place | status | the sun set at the place — the STATUS the lodging writes on the place: 'and he lit upon t… | 1 | 1 | 3 |
| supplanted_twice | status | supplanted twice — the STATUS Esau's count writes on himself, the value two: 'is he not r… | 1 | 1 | 3 |
| sweat_bread | status | bread by sweat — the man's sentence: 'by the sweat of your face you shall eat bread' — Be… | 1 | 1 | 3 |
| taken_by_god | status | taken by God — the STATUS the ledger's seventh row writes on Enoch, whose verb is 'walked… | 1 | 1 | 3 |
| terrified | status | terrified — the STATUS the disclosure writes on the sons: 'and his brothers could not ans… | 1 | 1 | 3 |
| three_hundred_silver | transfer | three hundred silver — the TRANSFER to Benjamin: 'to all of them he gave, to each man, ch… | 1 | 1 | 3 |
| two_daughters | status | the two daughters — the STATUS the description writes on Laban: 'and Laban had two daught… | 1 | 1 | 3 |
| two_kids_counselled | status | the two kids counselled — the STATUS the counsel writes on Rebekah: 'go now to the flock … | 1 | 1 | 3 |
| two_nations_in_the_womb | heaven | two nations in the womb — the HEAVEN entry the oracle writes on Rebekah: 'two nations are… | 1 | 1 | 3 |
| waters_prevailed_a_hundred_and_fifty | status | the waters prevailed a hundred and fifty days — the STATUS on the earth: 'and the waters … | 1 | 1 | 3 |
| way_guarded | block | the way guarded — the BLOCK the stationing writes on the garden: 'and He stationed at the… | 1 | 1 | 3 |
| wife_acknowledged | status | the wife acknowledged — the STATUS the summons writes on Isaac: 'behold, surely she is yo… | 1 | 1 | 3 |
| wild_ass_of_a_man | status | a wild ass of a man — the STATUS the oracle writes on Ishmael: 'and he shall be a wild as… | 1 | 1 | 3 |
| withheld_from_sin | status | withheld from sin — the STATUS the concession writes on Abimelech: 'I also withheld you f… | 1 | 1 | 3 |
| wives_and_children_claimed | status | the wives and children claimed — the STATUS the demand writes on Jacob at the second time… | 1 | 1 | 3 |
| wives_summoned_to_the_field | status | the wives summoned to the field — the STATUS the summons writes on Jacob: 'and Jacob sent… | 1 | 1 | 3 |
| barred_from_the_face | block | barred from the face — the BLOCK Pharaoh's word writes on Moses: 'do not again see my fac… | 1 | 1 | 2 |
| cave_dwelt | status | the cave dwelt in — the STATUS the ascent writes on Lot: 'and Lot went up from Zoar and d… | 1 | 1 | 2 |
| censers_test_awaited | timer | the censers' test awaited — the TIMER Moses' word sets on Korach, due the day + 1: 'put i… | 1 | 1 | 2 |
| chiefs_by_places_listed | status | the chiefs by their places listed — the STATUS the closing ledger writes on the chiefs of… | 1 | 1 | 2 |
| city_persuaded | status | the city persuaded — the STATUS the gate speech writes on the men of Shechem: 'and Hamor … | 1 | 1 | 2 |
| conspired_to_kill | status | conspired to kill — the STATUS the sighting writes on the sons: 'and they saw him from af… | 1 | 1 | 2 |
| curse_taken_upon_herself | status | the curse taken upon herself — the STATUS the mother's word writes on Rebekah: 'upon me b… | 1 | 1 | 2 |
| dinah_taken_back | transfer | Dinah taken back — the TRANSFER out of Shechem's house: 'and they took Dinah from the hou… | 1 | 1 | 2 |
| disguised_in_esaus_garments | status | disguised in Esau's garments — the STATUS the dressing writes on Jacob: 'and Rebekah took… | 1 | 1 | 2 |
| do_all_god_said | status | do all God said — the STATUS the wives' assent writes on Rachel and Leah: 'and now, all t… | 1 | 1 | 2 |
| drawn_out | status | drawn out — the STATUS the naming's reason writes on the child: 'for from the water I dre… | 1 | 1 | 2 |
| dread_and_darkness | status | a dread of great darkness — the STATUS the sleep writes on Abram: 'and it was, as the sun… | 1 | 1 | 2 |
| dweller_in_tents | status | a dweller in tents — the STATUS the growing writes on Jacob: 'and Jacob was a whole man, … | 1 | 1 | 2 |
| enmity_set | status | enmity set — the STATUS between the serpent and the woman and their seeds: 'and I will pu… | 1 | 1 | 2 |
| envied_her_sister | status | envied her sister — the STATUS the envy writes on Rachel: 'and Rachel saw that she bore J… | 1 | 1 | 2 |
| fear_of_god_doubted | status | the fear of God doubted — the STATUS Abraham's answer writes on himself: 'because I said:… | 1 | 1 | 2 |
| fled_from_laban | status | fled from Laban — the STATUS the flight writes on Jacob: 'and he fled, he and all that wa… | 1 | 1 | 2 |
| girdles_made | status | girdles made — the STATUS on the two: 'and they sewed fig leaves and made themselves gird… | 1 | 1 | 2 |
| good_in_pharaohs_eyes | status | good in Pharaoh's eyes — the STATUS the report writes on Pharaoh: 'and the voice was hear… | 1 | 1 | 2 |
| great_sin_charged | status | a great sin charged — the STATUS the rebuke writes on Abraham: 'what have you done to us,… | 1 | 1 | 2 |
| grew_very_great | status | grew very great — the STATUS the growth writes on Isaac: 'and the man grew great, and wen… | 1 | 1 | 2 |
| hated_seen | status | the hatred seen — the STATUS the seeing writes on Leah: 'and the LORD saw that Leah was h… | 1 | 1 | 2 |
| house_of_god_recognized | status | the house of God recognized — the STATUS the waking writes on Jacob: 'and Jacob awoke fro… | 1 | 1 | 2 |
| hunter_of_the_field | status | a hunter of the field — the STATUS the growing writes on Esau: 'and the lads grew, and Es… | 1 | 1 | 2 |
| in_gods_place_refused | status | in God's place refused — the STATUS the anger's answer writes on Jacob: 'and Jacob's ange… | 1 | 1 | 2 |
| in_the_ark | status | in the ark — the STATUS the entry writes on Noah and his house: 'and Noah came, and his s… | 1 | 1 | 2 |
| inquired_of_the_lord | status | inquired of the LORD — the STATUS the going writes on Rebekah: 'and she went to inquire o… | 1 | 1 | 2 |
| integrity_pleaded | status | integrity pleaded — the STATUS the king's plea writes on Abimelech: 'Lord, will You slay … | 1 | 1 | 2 |
| intermarriage_proposed | status | intermarriage proposed — the STATUS Hamor's offer writes on him: 'intermarry with us: you… | 1 | 1 | 2 |
| living_water_found | status | living water found — the STATUS the digging writes on Isaac: 'and Isaac's servants dug in… | 1 | 1 | 2 |
| loved_by_the_mother | status | loved by the mother — the STATUS the split loves write on Jacob: 'and Rebekah loved Jacob… | 1 | 1 | 2 |
| loved_more | status | loved more — the STATUS the preference writes on Rachel: 'and he loved Rachel more than L… | 1 | 1 | 2 |
| loved_rachel | status | loved Rachel — the STATUS the love writes on Jacob: 'and Jacob loved Rachel' (29:18); 'an… | 1 | 1 | 2 |
| midwife_comforted | status | comforted by the midwife — the STATUS the hard birth writes on Rachel: 'fear not, for thi… | 1 | 1 | 2 |
| mocked | status | mocked — the STATUS the sons in law's eyes write on Lot: 'and he was as one jesting in th… | 1 | 1 | 2 |
| objection_hairy_smooth | status | the objection hairy and smooth — the STATUS the objection writes on Jacob: 'behold, Esau … | 1 | 1 | 2 |
| overtaken_at_gilead | status | overtaken at Gilead — the STATUS the two camps write on Jacob: 'and Laban overtook Jacob;… | 1 | 1 | 2 |
| overtaken_with_the_cup | status | overtaken with the cup — the STATUS the pursuit writes on the sons: 'the morning was ligh… | 1 | 1 | 2 |
| pain_multiplied | status | the pain multiplied — the woman's sentence: 'I will greatly multiply your pain and your t… | 1 | 1 | 2 |
| people_moved_to_cities | status | the people moved to the cities — the STATUS the resettlement writes on Egypt: 'and the pe… | 1 | 1 | 2 |
| reproach_gathered | status | the reproach gathered — the STATUS the first son writes on Rachel: 'and she conceived and… | 1 | 1 | 2 |
| sent_to_spy | status | sent to spy — the STATUS the sending writes on the twelve: 'and Moses sent them from the … | 1 | 1 | 2 |
| servants_feared | status | the servants feared — the STATUS the morning report writes on Abimelech's house: 'and Abi… | 1 | 1 | 2 |
| served_as_few_days | status | served as a few days — the STATUS the seven years write on Jacob: 'and Jacob served seven… | 1 | 1 | 2 |
| set_over_the_house | status | set over the house — the STATUS Pharaoh's word writes on Joseph: 'you shall be over my ho… | 1 | 1 | 2 |
| shut_in | status | shut in — the STATUS the LORD's act writes on Noah: 'and the LORD shut him in' — the shut… | 1 | 1 | 2 |
| silver_returned_in_the_sacks | status | the silver returned in the sacks — the STATUS the order writes on the sons: 'and Joseph c… | 1 | 1 | 2 |
| sojourn_commanded | status | the sojourn commanded — the STATUS the second imperative writes on Isaac: 'sojourn in thi… | 1 | 1 | 2 |
| sons_of_esau_listed | status | the sons of Esau listed — the STATUS the second header's ledger writes on the chiefs of E… | 1 | 1 | 2 |
| spoke_against_god_and_moses | status | spoke against God and Moses — the STATUS the murmur writes on Israel: 'and the people spo… | 1 | 1 | 2 |
| strength_served | status | served with all his strength — the STATUS the account writes on Jacob: 'and you know that… | 1 | 1 | 2 |
| taken_by_the_king | body | taken by the king — the BODY entry the sending and taking writes on Sarah, Abimelech the … | 1 | 1 | 2 |
| tribunal_demanded | status | a tribunal demanded — the STATUS the demand writes on Jacob: 'set it here before my kinsm… | 1 | 1 | 2 |
| two_camps_made | status | two camps made — the STATUS the fear writes on Jacob: 'and Jacob feared greatly and was d… | 1 | 1 | 2 |
| wage_flip | status | the wage flip — the STATUS the rule writes on the flock: 'if he said thus: the speckled s… | 1 | 1 | 2 |
| watch_between_us | heaven | the watch between us — the HEAVEN entry Laban's word writes on himself: 'may the LORD wat… | 1 | 1 | 2 |
| went_to_moriah | status | went to Moriah — the STATUS the dawn departure writes on Abraham: 'and Abraham rose early… | 1 | 1 | 2 |
| words_told_to_rebekah | status | the words told to Rebekah — the STATUS the leak writes on Rebekah: 'and the words of Esau… | 1 | 1 | 2 |
| zoar_spared | status | Zoar spared — the STATUS the grant writes on the little city: 'behold, I have accepted yo… | 1 | 1 | 2 |
| lashes | body | liable to lashes — the flogging entry on the court docket | 0 | 34 | 283 |
| disqualified | block | disqualified — the offering or rite is void; a block entry, no state advances | 0 | 42 | 205 |
| karet_cut_off | heaven | cut off — the gravest entry on Heaven's docket, written by Heaven's own hand, no court ac… | 0 | 27 | 192 |
| impure_until_evening | status | impure until the evening — the timed status flag on the person or vessel, cleared at suns… | 0 | 10 | 82 |
| adds_fifth | debit | adds the fifth — the principal plus its recorded surcharge | 0 | 10 | 72 |
| goes_free | status | goes free — the slave's status ends; a person status flip | 0 | 10 | 61 |
| not_accepted | block | not accepted — the offering is rejected (pigul: the rejection entered at the offering, wi… | 0 | 7 | 60 |
| left_for_the_poor | transfer | left for the poor and the convert — the transfer entry on the field's edge, its fallen ea… | 0 | 2 | 57 |
| restores | transfer | restores — the principal itself returns to its owner | 0 | 6 | 55 |
| eating_window | timer | the eating window — open at nightfall, shut by the law's own clock; a timer on the meal | 0 | 10 | 54 |
| death_by_heaven | heaven | death by Heaven — the priest who enters the tent or serves after wine is written on HEAVE… | 0 | 7 | 53 |
| vow_bound | debit | the vow bound — the DEBIT the vow writes on the vower toward HEAVEN, its value the vow's … | 0 | 7 | 51 |
| vow_annulled | heaven | the vow annulled — HEAVEN's entry the authority's restraint on the hearing day writes on … | 0 | 5 | 50 |
| rest_required | timer | rest required — the recurring seventh day stop on the household, the beasts, the stranger | 0 | 8 | 48 |
| sanctify_day | heaven | sanctify the day — the standing duty to declare the seventh day holy, discharged weekly o… | 0 | 4 | 46 |
| suspends | status | suspends — the offense held open pending knowledge: no atonement entry closes, no offerin… | 0 | 9 | 44 |
| consecrated_firstborn | status | consecrated — the firstborn belongs to the Lord from the womb; a status written at birth | 0 | 5 | 41 |
| substitution | debit | in place of — the talion table's operator, carried as money per the compiled law | 0 | 4 | 39 |
| evil_purged_from_the_midst | body | the evil purged from the midst — THE PURGE FORMULA'S FIRST SEAT OF NINE: 'AND YOU SHALL P… | 0 | 1 | 38 |
| washes_and_bathes | status | washes his garments and bathes — the STATUS entry on the toucher of the bed, the seat, th… | 0 | 7 | 38 |
| stranger_barred | block | stranger barred — the BLOCK on every non priest, the priest's resident and hireling, and … | 0 | 5 | 37 |
| gives_fixed_sum | debit | gives a fixed sum — the ink states the number (thirty shekels; the lost time payment) | 0 | 5 | 36 |
| jubilee_release | timer | the jubilee frees — a world clock timer that overrides even the pierced slave's "forever" | 0 | 4 | 36 |
| redemption_right | status | holds a redemption right — the standing option on a parcel or a person: the seller, his k… | 0 | 6 | 36 |
| declared_pure | status | declared pure — the status the cleansing rite writes at each of its gates: pure from defi… | 0 | 6 | 35 |
| mixture_barred | block | mixture barred — the three verb BLOCK of Lev 19:19 on the household's beast, field, and g… | 0 | 1 | 35 |
| vow_confirmed | status | the vow confirmed — the STATUS the authority's silence or words write on the vower's vow … | 0 | 5 | 34 |
| half_shekel_owed | debit | the half shekel owed — the flat DEBIT the census writes on every counted man: 'this they … | 0 | 1 | 33 |
| interest_barred | block | interest barred — the block on the lender toward his brother: no bite on money, no increa… | 0 | 3 | 33 |
| nazirite_vow_bound | status | bound by the nazirite vow — the STATUS the vow writes on the vower with his TERM (thirty … | 0 | 1 | 33 |
| judgment_perverted | heaven | judgment perverted — the judge's (and the measurer's) entry on Heaven's docket: the tradi… | 0 | 4 | 32 |
| land_release | timer | the land released — the seventh year timer on a LAND entity; the produce goes ownerless t… | 0 | 2 | 30 |
| returns_to_holding | transfer | returns to his holding — the Jubilee's TRANSFER: the sold land reverts to its original ho… | 0 | 4 | 30 |
| bed_and_seat_defile | status | makes bed and seat impure — the STATUS on the zav, the menstruant, the zavah, the birther… | 0 | 4 | 29 |
| cover_owed | debit | owes the covering — the positive duty on the slaughterer of a wild animal or bird: pour o… | 0 | 1 | 29 |
| flees_to_refuge | status | flees to the appointed place — a location status flip protecting the unintentional killer | 0 | 3 | 27 |
| pair_owed | debit | owes the pair — the DEBIT on the birther, the zav, and the zavah at the count's end: two … | 0 | 3 | 27 |
| redeem_or_break | transfer | redeem with a lamb, or break the neck — the donkey's fork, both arms effects | 0 | 4 | 27 |
| tested_by_the_waters | status | tested by the waters — the STATUS the drinking writes on the suspected wife: 'and he shal… | 0 | 1 | 27 |
| name_profaned | heaven | the Name profaned — Heaven's docket entry on the false swearer: the oath by the Name turn… | 0 | 3 | 26 |
| niddah_seven | timer | the seven of separation — the TIMER on the woman (and on her partner): seven days impure … | 0 | 3 | 26 |
| burned_by_court | body | burned by the court — the capital docket entry in the burning mode: the one mode the span… | 0 | 3 | 25 |
| scattered_among_nations | transfer | scattered among the nations — the TRANSFER entry on the PEOPLE entity: its location moves… | 0 | 3 | 25 |
| land_desolate | status | land desolate — the status flag on the LAND entity: astonished, unworked, its cities wast… | 0 | 3 | 24 |
| oath_imposed | status | the oath of the LORD — an oath obligation opens and, sworn, closes the claim without paym… | 0 | 4 | 24 |
| wage_due_by_morning | timer | the wage due by morning — the timer on the hired man's pay: it may not stay overnight wit… | 0 | 1 | 24 |
| blemish_barred | block | blemish barred — the BLOCK on the blemished priest: he shall not approach to offer the br… | 0 | 1 | 23 |
| goes_out_in_the_jubilee | status | goes out in the jubilee — the ENTITLEMENT the sale's timer writes on the sold field or th… | 0 | 5 | 23 |
| orlah_years | timer | the orlah years — three years from the planting during which the food tree's fruit is 'un… | 0 | 1 | 23 |
| purge_deadline | timer | the removal deadline — leaven must be gone by the appointed hour; a timer against the per… | 0 | 3 | 23 |
| term_clock | timer | the term runs — six years of service, freedom fires in the seventh; the simulator's first… | 0 | 4 | 23 |
| libation_owed | debit | a libation owed — the DEBIT an offering that takes libations writes on its bringer: 'and … | 0 | 3 | 22 |
| terumah_fed | status | fed terumah — the STATUS written on the priest's household: the wife, the slaves bought w… | 0 | 2 | 22 |
| appearance_owed | heaven | the appearing owed — three times a year the male appears before the Lord; a standing duty… | 0 | 2 | 19 |
| defiled_for_kin | status | defiled for kin — the STATUS the command writes on the priest at the death of one of the … | 0 | 1 | 19 |
| pays_double | debit | pays double — the theft multiple, two for one | 0 | 3 | 19 |
| barred_from_holies | block | barred from holies — the BLOCK on the birthing mother in her purity days: she touches no … | 0 | 4 | 18 |
| demolished | destroy | demolished — the returning house torn down: stones, timbers, and all its dust out of the … | 0 | 3 | 18 |
| forewarned | status | the ox turns forewarned — the recidivism status flip that re routes every later verdict | 0 | 2 | 18 |
| profaned_seed | status | profaned — the chalal STATUS written on the seed of a forbidden priestly union (and on th… | 0 | 1 | 18 |
| salted | body | salted — the offering's body carries the covenant salt before it goes to the fire; a body… | 0 | 3 | 18 |
| blessed_by_the_priests | status | blessed by the priests — the STATUS the priests' blessing writes on Israel, and God's on … | 0 | 1 | 17 |
| has_blood | status | has blood — the STATUS on the thief found in the tunnel: 'he has no blood' (22:1 — his ki… | 0 | 2 | 17 |
| pledge_returned_by_sunset | timer | the pledge returned by sunset — the TIMER on a taken garment: the day garment back for th… | 0 | 1 | 17 |
| service_profaned | block | service profaned — the BLOCK entry on the drunk priest's act: the service he performed is… | 0 | 4 | 17 |
| birds_die | destroy | the birds die — the DESTROY entry of the pairs engine: birds that can no longer be placed… | 0 | 2 | 16 |
| count_voided | status | the count voided — the STATUS a defilement writes on the nazirite: 'and the former days s… | 0 | 1 | 16 |
| eighth_day_fit | timer | fit from the eighth day — the TIMER on the newborn ox, sheep, or goat: seven days under i… | 0 | 2 | 16 |
| forbidden_to_her_husband | status | forbidden to her husband — the STATUS the doubt writes on the warned and secluded wife un… | 0 | 1 | 16 |
| sprinkled_seven | body | sprinkled seven times — the body act on the one being cleansed (the bird's blood on the l… | 0 | 4 | 16 |
| compounding_barred | block | compounding barred — the BLOCK on the two protected formulas: 'on the flesh of a man it s… | 0 | 2 | 15 |
| dwells_in_refuge | body | dwells in refuge — THE TERM: the BODY entry the court's deliverance writes on the manslay… | 0 | 1 | 15 |
| given_to_the_heart | heaven | given to the heart — the tradition's own phrase for a matter no court can see: the entry … | 0 | 2 | 15 |
| registered_to_lamb | status | registered — the eater joins a lamb's count; the group status the eating rides on | 0 | 3 | 15 |
| garments_inherited | status | the garments inherited — the STATUS the succession clause writes on the office: 'the holy… | 0 | 1 | 14 |
| unloading_owed | debit | the unloading owed — the DEBIT written on the passer by when an enemy's donkey lies under… | 0 | 1 | 14 |
| counts_seven_clean | timer | counts seven clean days — the TIMER on the zav and the zavah after the flow stops: seven … | 0 | 1 | 13 |
| nazirite_term_fulfilled | status | the nazirite's term fulfilled — the STATUS the completion writes: 'and this is the law of… | 0 | 1 | 13 |
| sabbath_of_the_land | status | the sabbath of the land — the STATUS the count's timer writes on the LAND at the seventh … | 0 | 1 | 13 |
| face_set_against | heaven | the face set against him — Heaven turns from all its affairs to deal with this one: the d… | 0 | 2 | 12 |
| same_day_slaughter_barred | block | same day slaughter barred — the BLOCK on slaughtering the mother (ox or sheep) and her yo… | 0 | 1 | 12 |
| sign_between | status | a sign between — the STATUS the Sabbath writes on the covenant: 'My Sabbaths you shall ke… | 0 | 1 | 12 |
| takes_four_species | status | takes the four species — the first day's taking, whole or nothing, of one's own | 0 | 1 | 12 |
| torn_flesh_to_dogs | transfer | the torn flesh to the dogs — the TRANSFER written on a terefah: not eaten by the men of h… | 0 | 2 | 12 |
| warned_specifying_the_labor | status | warned, the labor specified — the STATUS the finders' warning writes on the person: 'and … | 0 | 2 | 12 |
| beast_killed | destroy | the beast killed — the animal partner's own docket entry: it dies because the stumbling c… | 0 | 2 | 11 |
| blood_of_purity | timer | sits in the blood of purity — the TIMER on the birthing mother after her seven or fourtee… | 0 | 1 | 11 |
| chastised_sevenfold | status | chastised sevenfold — the escalation entry on the covenant ledger: the sanction stage adv… | 0 | 1 | 11 |
| covenant_upheld | status | covenant upheld — the blessing branch's ledger entry: the standing covenant confirmed on … | 0 | 1 | 11 |
| ketubah_forfeited | transfer | the marriage contract forfeited — the TRANSFER the exam's rows write on the wife who neit… | 0 | 1 | 11 |
| land_repays_sabbaths | timer | land repays its sabbaths — the TIMER on the LAND entity: the desolation runs one year per… | 0 | 1 | 11 |
| land_vomits | transfer | the land vomits — the transfer entry against the inhabitants of a defiled land: exile wri… | 0 | 2 | 11 |
| pinched | body | pinched — the bird's slaughter form: the head nipped at the nape by the priest's own hand… | 0 | 1 | 11 |
| sabbath_debt | debit | sabbath debt — the DEBIT on the LAND's account: one release owed for each seventh year th… | 0 | 1 | 11 |
| shaved_whole | body | shaved whole — the razor over all the hair (head, beard, eyebrows), twice: the body act o… | 0 | 2 | 11 |
| appearance_gift_owed | debit | the appearance gift owed — the DEBIT the migrated clause writes on the pilgrim: 'and they… | 0 | 1 | 10 |
| avenged | body | avenged — the slave killer's penalty, the tradition reading the sword in the verb | 0 | 1 | 10 |
| beheaded | body | beheaded — the court's SWORD, the second of the four deaths (Mishnah Sanhedrin 7:1; 7:3 t… | 0 | 2 | 10 |
| blood_reckoned | status | blood reckoned to him — the outside slaughterer is charged as a shedder of blood: the sta… | 0 | 1 | 10 |
| city_devoted | destroy | the city devoted — the DESTROY effect the exam's case writes on the condemned city: 'SMIT… | 0 | 1 | 10 |
| eaten_to_atone | heaven | eaten to atone — HEAVEN's entry written by the priests' eating: the sin offering whose bl… | 0 | 2 | 10 |
| pays_four_five | debit | pays fourfold or fivefold — the slaughtered or sold multiple | 0 | 2 | 10 |
| severance_gift_owed | debit | the severance gift owed — the DEBIT the exam's case writes on the master toward the slave… | 0 | 1 | 9 |
| break_earthen_vessel | status | break the earthen vessel — the absorbing pot is destroyed in the holy place | 0 | 2 | 8 |
| buried_by_the_lord_grave_unknown | status | buried by the LORD, the grave unknown — the STATUS the line moses_died_and_was_buried wri… | 0 | 1 | 8 |
| clear_before_the_lord_and_israel | status | clear before the LORD and before Israel — the STATUS the condition's positive arm names a… | 0 | 1 | 8 |
| days_of_weeping_for_moses_ended | status | the days of weeping for Moses ended — the STATUS the line moses_hundred_and_twenty_israel… | 0 | 1 | 8 |
| died_at_a_hundred_and_twenty_eye_undimmed | status | died at a hundred and twenty, the eye undimmed — the STATUS the line moses_hundred_and_tw… | 0 | 1 | 8 |
| dwells_in_booths | timer | dwells in booths — the seven day dwelling obligation on every native, nights as days by t… | 0 | 1 | 8 |
| false_report_barred | block | the false report barred — the BLOCK on the judge and the litigant: no receiving of slande… | 0 | 1 | 8 |
| fourth_year_holy | status | fourth year holy — the STATUS the fourth year writes on the tree's whole fruit: holy, 'pr… | 0 | 1 | 8 |
| horns_atoned_yearly | timer | the horns atoned yearly — the inner altar's once-a-year TIMER: 'Aaron shall atone on its … | 0 | 1 | 8 |
| iniquity_borne | heaven | her iniquity borne — HEAVEN's entry the annulment AFTER the confirmation writes on THE HU… | 0 | 2 | 8 |
| kindling_barred | block | kindling barred — the one labor the Sabbath's law layer NAMES: 'you shall not kindle fire… | 0 | 1 | 8 |
| land_sworn_to_the_fathers_shown_at_the_end_declared | status | the land sworn to the fathers shown at the end declared — the STATUS the line oath_land_s… | 0 | 1 | 8 |
| moses_died_by_the_mouth_of_the_lord | status | Moses died by the mouth of the LORD — the STATUS the line moses_died_and_was_buried write… | 0 | 1 | 8 |
| moses_went_up_to_nebo_as_commanded | status | Moses went up to Nebo as commanded — the STATUS the line moses_went_up_to_nebo_and_saw_th… | 0 | 1 | 8 |
| no_prophet_like_moses_face_to_face_declared | status | no prophet like Moses, face to face, declared — the STATUS the line no_prophet_like_moses… | 0 | 1 | 8 |
| returns_to_his_possession | status | returns to the land of his possession — the STATUS the office holder's death writes on th… | 0 | 2 | 8 |
| rise_owed | debit | owes rising — the standing DEBIT toward the hoary head and the elder: rise when he comes … | 0 | 1 | 8 |
| serves_for_ever | status | the pierced slave serves for ever — the STATUS the exam's case writes on the pierced slav… | 0 | 1 | 8 |
| signs_mighty_hand_great_terror_in_the_sight_of_all_israel_declared | status | the signs, the mighty hand and the great terror in the sight of all Israel declared — the… | 0 | 1 | 8 |
| spirit_of_wisdom_by_the_hands_laid | status | the spirit of wisdom by the hands laid — the STATUS the line joshua_full_of_the_spirit_is… | 0 | 1 | 8 |
| the_whole_land_shown_to_moses_gilead_to_zoar | status | the whole land shown to Moses, Gilead to Zoar — the STATUS the line moses_went_up_to_nebo… | 0 | 1 | 8 |
| bread_and_water_blessed | heaven | bread and water blessed — the HEAVEN entry written on the people who serve the LORD in th… | 0 | 1 | 7 |
| counts_omer | timer | counts the omer — the forty nine day count from the sheaf's morrow, each person's own tim… | 0 | 1 | 7 |
| israel_hearkened_to_joshua_as_the_lord_commanded_moses | status | Israel hearkened to Joshua as the LORD commanded Moses — the STATUS the line joshua_full_… | 0 | 1 | 7 |
| jubilee_year | status | the year of the jubilee — the STATUS the count's timer writes on the LAND at the fiftieth… | 0 | 1 | 7 |
| rebuke_owed | debit | owes the rebuke — the positive duty toward the brother, doubled in the ink, bounded where… | 0 | 1 | 7 |
| rescue_owed | debit | owes the rescue — the positive duty read off 'stand not on your fellow's blood': testify … | 0 | 1 | 7 |
| teaching_barred | block | teaching barred — the BLOCK entry on the drunk's rulings: 'and to teach' stands beside 'd… | 0 | 1 | 7 |
| three_gifts_merits_withdrawn_at_the_third_death | status | the three gifts' merits withdrawn at the third death — the STATUS the line moses_died_and… | 0 | 1 | 7 |
| fined_by_assessment | debit | fined as the court assesses — the amount is a computed parameter | 0 | 1 | 6 |
| gift_order_barred | block | the gifts' order — the BLOCK on separating a later gift before an earlier one: first frui… | 0 | 1 | 6 |
| isolated_outside_camp | status | isolated outside the camp — the decreed leper's status composite: garments rent, hair loo… | 0 | 1 | 6 |
| land_polluted_by_blood | status | the land polluted by blood — the STATUS shed blood writes ON THE LAND while the shedder s… | 0 | 1 | 6 |
| not_purified | status | not purified — the STATUS the omission writes on the corpse unclean: 'if he does not puri… | 0 | 1 | 6 |
| pilgrim_land_guarded | heaven | the pilgrim's land guarded — the HEAVEN entry the inserted warranty writes on the land: '… | 0 | 1 | 6 |
| supports_kinsman | debit | supports the kinsman — the obligation entry on the neighbor: the faltering brother is hel… | 0 | 1 | 6 |
| ashes_kept_for_niddah_water | status | the ashes kept for waters of niddah — the STATUS the gathering writes on the heifer's ash… | 0 | 1 | 5 |
| iniquity_paid | debit | iniquity paid — the DEBIT cleared on the people's account by the humbled heart; the same … | 0 | 1 | 5 |
| jubilee_holds | status | the jubilee holds — the VERDICT the proclamation's daemon writes on the LAND after readin… | 0 | 1 | 5 |
| nations_driven_out | transfer | the nations driven out — the TRANSFER the covenant promises on the land: 'behold I drive … | 0 | 1 | 5 |
| not_diminished | status | not diminished — the STATUS the designation writes on the husband toward the wife: 'her f… | 0 | 1 | 5 |
| oil_on_the_blood | body | the oil on the blood — the log's oil put on the right ear lobe, thumb, and toe over the g… | 0 | 1 | 5 |
| outside_his_tent | timer | outside his tent seven days — the leper's counting week after the first shave: inside the… | 0 | 1 | 5 |
| sold_for_theft | status | sold — the insolvent thief enters servitude; status flip with a term timer | 0 | 1 | 5 |
| abandoned_field | status | an abandoned field — the STATUS Rabbi Eliezer's arm writes on the consecrated holding the… | 0 | 1 | 4 |
| crop_cast_to_ash_place | destroy | the crop cast to the ash place — the bird's crop with its feathers removed and thrown bes… | 0 | 1 | 4 |
| dispatched_to_wilderness | transfer | dispatched to the wilderness — the transfer entry: the ledger's iniquities loaded on the … | 0 | 1 | 4 |
| open_vessel_unclean | status | the open vessel unclean — the STATUS the tent's death writes on the uncovered vessel: 'an… | 0 | 1 | 4 |
| ransom_imposed | debit | ransom — a life debt redeemed in money when the court imposes it | 0 | 1 | 4 |
| sent_over_the_field | transfer | sent over the open field — the live bird released outside the city: a TRANSFER out of the… | 0 | 1 | 4 |
| sold_in_perpetuity | status | sold in perpetuity — the walled city house's status after its unredeemed year: irrevocabl… | 0 | 1 | 4 |
| taken_from_altar | body | taken from the altar — the BODY act on the deliberate killer even at the service: 'from M… | 0 | 1 | 4 |
| tent_unclean | status | the tent unclean — the STATUS the death in a tent writes on the tent's enterers and conte… | 0 | 1 | 4 |
| launder_blood_spot | status | launder the blood spot — the sprayed garment must be washed in the holy place | 0 | 1 | 3 |
| scour_and_rinse | status | scour and rinse — the metal vessel is purged with water in the holy place | 0 | 1 | 3 |
| passover_in_its_time | status | the Passover in its appointed time — the STATUS the people's keeping of the Passover writ… | 0 | 1 | 2 |
| very_rich | status | very rich — the STATUS the return writes on Abram: 'and Abram was very rich in cattle, in… | 0 | 0 | 1 |
| abel_mizraim_named | status | Abel mizraim named — the STATUS the Canaanites' seeing writes on the threshing floor of A… | 0 | 0 | 0 |
| comfort_named | status | named for comfort — the STATUS the naming's reason writes on Noah: 'this one shall comfor… | 0 | 0 | 0 |

## 4. The event kinds — what the tape can carry, sorted by submissions on the main tape

*Form*: act (a deed the story records), speech (a command, blessing, oath or plea uttered), statute (the narrator's own law sentence), case (the law's "when / if" clause, replayed as a test scene). *Witness runs*: the Hebrew word-runs in the register, each machine-checked in its verse.

| event kind | form | English | submitted on the main tape | daemons watching | witness runs | quoted uses in the Python |
|---|---|---|---|---|---|---|
| named | act | named — 'and she called his name Moses' — the naming act at six seats of the span (Moses … | 61 | 4 | 43 | 208 |
| journeyed | act | journeyed — 'and the sons of Israel journeyed from Rameses to Succoth' and the stations a… | 41 | 4 | 44 | 120 |
| begot | act | begot — the father's verb of the ledgers: Adam begot Seth (5:3) ... Lamech begot a son (5… | 31 | 2 | 8 | 54 |
| born | act | born — a birth the text records; the eighth day timer starts (per person) at the birth | 20 | 3 | 12 | 90 |
| married | act | married — the taking and 'she became his wife' (the formula's verbs; the comfort that clo… | 18 | 5 | 16 | 79 |
| bore | act | bore — the mother's verb at the stretch's births: Cain (4:1), Abel (4:2), Enoch (4:17), J… | 14 | 3 | 11 | 39 |
| heart_hardened | act | the heart hardened — the fifteen seats of the ink census (strong / heavy with 'heart'); t… | 13 | 1 | 7 | 22 |
| vessel_made | act | a vessel made — the making's own verb over each vessel of the house (curtains, boards, ve… | 12 | 1 | 3 | 16 |
| plague_struck | act | a plague struck — the ten plagues on Egypt: the water to blood (7:20), the frogs (8:2), t… | 10 | 1 | 10 | 90 |
| bowed | act | bowed — the prostrations of the stretch: Jacob seven times to the ground (33:3), the maid… | 10 | 1 | 9 | 33 |
| died | act | died — a death the text records; the survivor's status opens ('my dead before me', the on… | 8 | 4 | 8 | 55 |
| altar_erected | act | an altar erected — Noah's (8:20), Abram's at Shechem (12:7), east of Bethel (12:8), at He… | 8 | 3 | 8 | 24 |
| garment_made | act | a garment made — the making's verb over each vestment (the ephod, the breastplate, the ro… | 8 | 1 | 4 | 10 |
| sent_away | act | sent away — 'and Pharaoh commanded men concerning him, and they sent him away, and his wi… | 7 | 3 | 8 | 24 |
| dreamed | act | dreamed — 'and he dreamed, and behold, a ladder set on the earth, and its top reached to … | 7 | 2 | 7 | 23 |
| reign_passed | act | a reign passed — 'and Bela died, and Jobab son of Zerah from Bozrah reigned in his place'… | 7 | 1 | 7 | 22 |
| buried | act | buried — the burial act the text records (Sarah's the first act on the purchased field; J… | 6 | 3 | 6 | 91 |
| wept | act | wept — 'and Esau said to his father: have you but one blessing, my father? bless me, me a… | 6 | 2 | 6 | 46 |
| kissed | act | kissed — 'and Isaac his father said to him: draw near, please, and kiss me, my son; and h… | 6 | 2 | 6 | 20 |
| murmured | act | murmured — the trials the ink narrates: 'were there no graves in Egypt' (14:11), 'and the… | 6 | 1 | 6 | 14 |
| offering_brought | act | the offering brought — the freewill offering still brought morning by morning (two mornin… | 6 | 2 | 3 | 14 |
| evening_and_morning | act | evening and morning — the day boundary the creation tape counts six times (none on the se… | 6 | 1 | 2 | 9 |
| offering_done | act | an offering done — the eighth day's offerings run 'as prescribed' against the spec engine… | 6 | 1 | 3 | 8 |
| blessed | speech | blessed — Isaac over Jacob: 'see, the smell of my son is as the smell of a field which th… | 5 | 2 | 6 | 22 |
| sworn | act | sworn — 'and Jacob said: swear to me as of this day; and he swore to him' (25:33); 'and t… | 5 | 2 | 5 | 20 |
| appeared | act | appeared — 'and the LORD appeared to Abram' (12:7) | 5 | 3 | 5 | 18 |
| circumcised | act | circumcised — the act the run records (Abraham, Ishmael and the household on that very da… | 5 | 1 | 3 | 17 |
| dream_told | speech | a dream told — Joseph's sheaves to his brothers (37:6-7), the sun, the moon and eleven st… | 5 | 1 | 5 | 16 |
| sentenced | speech | sentenced — the court's word on the accused ('bring her out and let her be burned') | 5 | 2 | 5 | 13 |
| land_promised | speech | the land promised — 'to your seed I will give this land' (12:7); 'lift up your eyes ... f… | 4 | 2 | 4 | 31 |
| gifts_given | act | gifts given — the ring and bracelets at the well, the vessels and garments at the house: … | 4 | 3 | 5 | 29 |
| feast_made | act | a feast made — 'and he made them a feast, and they ate and drank' (26:30); 'and Laban gat… | 4 | 2 | 4 | 22 |
| fled | act | fled — 'and Pharaoh heard this thing and sought to kill Moses, and Moses fled from Pharao… | 4 | 4 | 4 | 16 |
| anger_burned | act | anger burned — 'and Cain was very angry, and his face fell' | 4 | 3 | 4 | 15 |
| plague_removed | act | a plague removed — the frogs died (8:9), the swarms removed (8:27), the hail ceased (9:33… | 4 | 1 | 4 | 15 |
| rebuked | speech | rebuked — Abimelech to Abraham: 'what have you done to us, and how have I sinned against … | 4 | 2 | 4 | 14 |
| fell_on_the_neck | act | fell on the neck — 'and Esau ran to meet him and embraced him, and fell on his neck and k… | 4 | 1 | 4 | 13 |
| blessed_be_fruitful | speech | blessed to be fruitful — the blessing's command 'be fruitful and multiply' (to the man wi… | 4 | 2 | 4 | 12 |
| bird_sent | act | a bird sent — the raven (8:7); the dove that found no rest and returned (8:8-9); the dove… | 4 | 1 | 4 | 9 |
| people_answered | speech | the people answered with one voice — 'and all the people answered with one voice and said… | 3 | 2 | 3 | 25 |
| hated | act | hated — 'and his brothers saw that their father loved him more than all his brothers, and… | 3 | 1 | 3 | 20 |
| decree_issued | speech | a decree issued — the king's word to the midwives (1:16) and to all his people (1:22); So… | 3 | 2 | 3 | 19 |
| hands_laid | act | hands laid — Aaron and his sons lay their hands on the head of the bull and of each ram | 3 | 1 | 2 | 18 |
| envied | act | envied — 'and the Philistines envied him' (26:14); 'and Rachel envied her sister' (30:1) | 3 | 2 | 3 | 17 |
| believed | act | believed — 'and the people believed' (4:31); 'and they believed in the LORD and in Moses … | 3 | 3 | 3 | 16 |
| called_on_the_name | act | called on the name — 'and he built there an altar to the LORD and called on the name of t… | 3 | 2 | 3 | 16 |
| famine_came | act | a famine came — 'and there was a famine in the land, and Abram went down to Egypt to sojo… | 3 | 3 | 4 | 14 |
| purchased | act | purchased — the silver weighed to the seller before the witnesses at the gate: the money … | 3 | 2 | 3 | 14 |
| prayed | act | prayed — 'and Abraham prayed to God' (20:17 — the Torah's first 'and he prayed'); 'and Is… | 3 | 2 | 3 | 13 |
| pursued | act | pursued — 'and he pursued after the sons of Israel' (14:8); 'and Egypt pursued after them… | 3 | 3 | 4 | 12 |
| remembered | act | remembered — 'and God remembered Noah and every living thing and all the cattle that were… | 3 | 2 | 3 | 12 |
| renamed | speech | renamed — a name changed by the speaker's word (Abram to Abraham, Sarai to Sarah, Jacob t… | 3 | 2 | 3 | 12 |
| pillar_set_and_anointed | act | the pillar set and anointed — 'and Jacob rose early in the morning and took the stone whi… | 3 | 2 | 4 | 11 |
| sister_asked | speech | the sister asked — 'behold now, I know that you are a woman of beautiful appearance' (12:… | 3 | 2 | 4 | 11 |
| guilt_confessed | speech | guilt confessed — 'truly we are guilty concerning our brother' (42:21), Reuben's 'did I n… | 3 | 1 | 3 | 10 |
| identity_claimed | speech | identity claimed — Jacob: 'I am Esau your firstborn; I have done as you spoke to me; aris… | 3 | 1 | 3 | 10 |
| interpreted | speech | interpreted — 'this is its interpretation: the three branches, three days are they' (40:1… | 3 | 1 | 3 | 10 |
| roster_listed | act | a roster listed — the generations of Esau in Seir (36:9-19), the sons of Seir the Horite … | 3 | 1 | 3 | 10 |
| tore_garments | act | garments torn — Reuben at the pit (37:29), Jacob at the coat (37:34), the brothers at the… | 3 | 1 | 3 | 10 |
| craftsman_called | speech | a craftsman called by name — 'see, I have called by name Bezalel son of Uri son of Hur of… | 3 | 1 | 2 | 7 |
| bound | act | bound — 'and they came to the place which God had told him, and Abraham built the altar t… | 2 | 2 | 2 | 40 |
| slain | act | slain — a death by Heaven the text records ('and the LORD put him to death') | 2 | 1 | 2 | 40 |
| olah_offered | act | burnt offerings offered — 'and he took of every clean beast and of every clean fowl and o… | 2 | 2 | 2 | 17 |
| restored | act | restored — 'and Abimelech took flock and herd and menservants and maidservants and gave t… | 2 | 2 | 2 | 17 |
| moses_interceded | speech | Moses interceded — 'and Moses beseeched the face of the LORD his God' and 'and now, if Yo… | 2 | 1 | 2 | 16 |
| statute_set | statute | a statute set — the narrator's clause 'there He set for him a statute and an ordinance, a… | 2 | 2 | 2 | 16 |
| counsel_given | speech | the counsel given — the corpus's first IF: 'why are you angry? if you do well, is there n… | 2 | 2 | 3 | 15 |
| served | act | served — 'and Jacob served seven years for Rachel, and they were in his eyes as a few day… | 2 | 1 | 2 | 15 |
| sold | act | sold — 'and they drew and lifted Joseph out of the pit, and sold Joseph to the Ishmaelite… | 2 | 1 | 2 | 14 |
| report_given | speech | the report given — 'and they came to Jacob their father, to the land of Canaan, and they … | 2 | 2 | 1 | 13 |
| womb_opened | act | the womb opened — 'and the LORD saw that Leah was hated, and He opened her womb; and Rach… | 2 | 1 | 2 | 13 |
| river_crossed | act | the river crossed — 'and he arose and crossed the river, and set his face toward the moun… | 2 | 2 | 3 | 12 |
| covenant_proposed | speech | a covenant proposed — Abimelech: 'we have surely seen that the LORD is with you, and we s… | 2 | 1 | 3 | 11 |
| embalmed | act | embalmed — 'and Joseph commanded his servants the physicians to embalm his father, and th… | 2 | 1 | 2 | 11 |
| lie_with_me_demanded | speech | lie with me demanded — 'and his master\'s wife lifted her eyes to Joseph, and said: lie w… | 2 | 1 | 2 | 11 |
| lord_descended | act | the LORD descended — 'because the LORD descended on it in fire' (19:18); 'and the LORD de… | 2 | 2 | 3 | 11 |
| maid_given | act | a maid given — 'and Laban gave her Zilpah his maid, to Leah his daughter as a maid' (29:2… | 2 | 1 | 2 | 11 |
| bride_switched | act | the bride switched — 'and it was in the evening that he took Leah his daughter and brough… | 2 | 1 | 2 | 10 |
| ceased_bearing | act | ceased bearing — 'and she ceased bearing' (29:35); 'and Leah saw that she had ceased bear… | 2 | 1 | 2 | 10 |
| delicacies_brought | act | delicacies brought — 'and she gave the delicacies and the bread which she had made into t… | 2 | 1 | 3 | 10 |
| descent_commanded | speech | the descent commanded — 'and Jacob saw that there was grain in Egypt, and Jacob said to h… | 2 | 1 | 2 | 10 |
| divination_claimed | speech | divination claimed — 'is not this that from which my lord drinks, and by which he surely … | 2 | 1 | 2 | 10 |
| imprisoned | act | imprisoned — 'and Joseph\'s master took him and gave him to the prison house, the place w… | 2 | 1 | 2 | 10 |
| moses_ascended | act | Moses ascended for forty days — 'and Moses came into the cloud and went up the mountain, … | 2 | 1 | 2 | 10 |
| sacrificed | act | sacrificed — 'and Jacob sacrificed a sacrifice on the mountain, and called his kinsmen to… | 2 | 2 | 2 | 10 |
| wage_asked | speech | the wage asked — 'and Laban said to Jacob: because you are my brother, should you serve m… | 2 | 1 | 2 | 10 |
| appointed_over_the_house | act | appointed over the house — 'and Joseph found favor in his eyes, and he served him, and he… | 2 | 1 | 2 | 9 |
| contract_accepted | speech | the contract accepted — 'and Laban said: better that I give her to you than that I give h… | 2 | 1 | 2 | 9 |
| deep_sleep_fell | act | a deep sleep fell — 'and the LORD God caused a deep sleep to fall on the man, and he slep… | 2 | 1 | 2 | 9 |
| incense_burned | act | the incense burned — incense of spices burned on the golden altar | 2 | 2 | 3 | 9 |
| mourned | act | mourned — 'and Jacob tore his garments and put sackcloth on his loins, and mourned his so… | 2 | 1 | 2 | 9 |
| ate_and_drank | act | ate and drank — 'and he said: bring it near to me, and I will eat of my son's game, so th… | 2 | 2 | 2 | 8 |
| came_in_a_dream | speech | came in a dream — 'and God came to Abimelech in a dream of the night and said to him: beh… | 2 | 1 | 2 | 8 |
| cloud_lifted | act | the cloud lifted — when the cloud is taken up from over the tabernacle the sons of Israel… | 2 | 2 | 2 | 8 |
| dwelt | act | dwelt — 'and Isaac dwelt in Gerar' | 2 | 2 | 2 | 8 |
| embraced | act | embraced — 'and it was, when Laban heard the report of Jacob his sister's son, that he ra… | 2 | 2 | 3 | 8 |
| lamps_raised | act | the lamps raised — the lamps set up before the LORD | 2 | 3 | 4 | 8 |
| loved_apart | act | loved apart — 'and Isaac loved Esau, for game was in his mouth; and Rebekah loved Jacob' | 2 | 2 | 2 | 8 |
| return_commanded | speech | the return commanded — 'and the angel of the LORD said to her: return to your mistress an… | 2 | 2 | 2 | 8 |
| sentence_declared | speech | the sentence declared — THE TENT'S OUTPUT: 'and the LORD spoke to Moses saying: bring out… | 2 | 1 | 3 | 8 |
| silver_given | speech | silver given — 'and to Sarah he said: behold, I have given a thousand pieces of silver to… | 2 | 2 | 2 | 8 |
| woman_taken | act | the woman taken — 'and the princes of Pharaoh saw her and praised her to Pharaoh, and the… | 2 | 2 | 2 | 8 |
| account_given | speech | the account given — to the wives: 'I see your father's face, that it is not toward me as … | 2 | 1 | 10 | 7 |
| burial_commanded | speech | the burial commanded — 'bury me with my fathers': the debit on the sons, closed by the ru… | 2 | 2 | 3 | 7 |
| called_from_heaven | speech | called from heaven — 'and the angel of the LORD called to him from heaven and said: Abrah… | 2 | 1 | 3 | 7 |
| covenant_cut_between_men | act | a covenant cut between men — 'and they rose early in the morning and swore each to his br… | 2 | 1 | 1 | 7 |
| cried_for_bread | act | cried for bread — 'and all the land of Egypt hungered, and the people cried to Pharaoh fo… | 2 | 1 | 2 | 7 |
| hospitality_offered | speech | hospitality offered — 'my lord, if now I have found favor in your eyes, pass not away, I … | 2 | 1 | 3 | 7 |
| made_the_father_drink | act | made the father drink — 'and they made their father drink wine that night, and the firstb… | 2 | 1 | 3 | 7 |
| marriage_proposed | speech | marriage proposed — Hamor's 'give her, please, to him as a wife; and intermarry with us' … | 2 | 1 | 2 | 7 |
| mother_counselled | speech | the mother counselled — 'behold, I heard your father speaking to Esau your brother ... an… | 2 | 1 | 4 | 7 |
| prospered | act | prospered — 'and the LORD was with Joseph, and he was a prospering man' (39:2), 'and his … | 2 | 1 | 2 | 7 |
| quarreled | act | quarreled — 'and the herdsmen of Gerar quarreled with Isaac's herdsmen, saying: the water… | 2 | 1 | 2 | 7 |
| ran_and_bowed | act | ran and bowed — 'and he saw, and ran to meet them from the tent door, and bowed to the ea… | 2 | 1 | 2 | 7 |
| silver_found | act | the silver found — 'and the one opened his sack to give fodder to his donkey at the lodgi… | 2 | 1 | 2 | 7 |
| statute_declared | speech | the statute declared — THE TENT'S OUTPUT, second form: 'and the LORD spoke to Moses sayin… | 2 | 1 | 3 | 7 |
| stoned_as_commanded | act | stoned as commanded — THE EXECUTION: 'and Moses spoke to the children of Israel, and they… | 2 | 2 | 2 | 7 |
| sustained | act | sustained — 'and Joseph sustained his father, and his brothers, and all his father\'s hou… | 2 | 1 | 2 | 7 |
| wage_named | speech | the wage named — 'and Jacob loved Rachel, and he said: I will serve you seven years for R… | 2 | 1 | 3 | 7 |
| well_found | act | a well found — 'and Isaac's servants dug in the wadi and found there a well of living wat… | 2 | 1 | 2 | 7 |
| went_down | act | went down — 'and the ten brothers of Joseph went down to buy grain from Egypt' (42:3), 'a… | 2 | 1 | 2 | 7 |
| first_offerings_brought | act | the first offerings brought — 'and Cain brought of the fruit of the ground an offering to… | 2 | 1 | 2 | 6 |
| moses_went_up | act | Moses went up — 'and Moses went up to God' (19:3); 'and the LORD called Moses to the top … | 2 | 1 | 2 | 5 |
| placed_in_custody | act | placed in custody — THE HALT: 'and they placed him in the guard, to be declared to them b… | 2 | 1 | 2 | 5 |
| wickedness_seen | act | the wickedness seen — 'and the LORD saw that the wickedness of man was great on the earth… | 2 | 1 | 2 | 5 |
| erected | act | the tabernacle erected — on the first of the first month of the second year Moses raises … | 1 | 2 | 2 | 47 |
| appointed_to_serve | act | appointed to serve — 'and the chief of the slaughterers appointed Joseph with them, and h… | 1 | 1 | 1 | 39 |
| refused | speech | refused — 'and he refused, and said to his master\'s wife: behold, my master knows not wh… | 1 | 1 | 1 | 37 |
| blessing_and_curse_set | statute | the blessing and the curse set — 'SEE, I SET BEFORE YOU TODAY A BLESSING AND A CURSE: the… | 1 | 1 | 10 | 36 |
| cleaving_commanded | statute | the cleaving commanded — 'THE LORD YOUR GOD YOU SHALL FEAR, HIM YOU SHALL SERVE, AND TO H… | 1 | 1 | 8 | 32 |
| hand_opening_commanded | statute | the hand's opening commanded — 'IF THERE BE A NEEDY MAN AMONG YOU, one of your brothers, … | 1 | 1 | 11 | 31 |
| hanged | act | hanged — 'and the chief of the bakers he hanged, as Joseph had interpreted to them' (40:2… | 1 | 1 | 1 | 30 |
| accounts_rendered | act | the accounts rendered — 'these are the accounts of the tabernacle' by Ithamar's hand: the… | 1 | 1 | 1 | 29 |
| healed | act | healed — 'and God healed Abimelech and his wife and his maidservants, and they bore' | 1 | 1 | 1 | 29 |
| sinew_barred | statute | the sinew barred — the narrator's own law sentence: the sons of Israel do not eat the sin… | 1 | 1 | 1 | 26 |
| installation_commanded | speech | the installation commanded — the intake of the whole set (Aaron, his sons, the garments, … | 1 | 1 | 1 | 25 |
| sent_out | act | sent out — 'rise, go out from among my people' (12:31); 'and Egypt pressed upon the peopl… | 1 | 1 | 2 | 25 |
| blood_required | speech | blood required — 'your blood of your lives I will require': the Noahide court and Heaven'… | 1 | 1 | 1 | 22 |
| brought_out | act | brought out — 'and it was on this very day that the LORD brought out the sons of Israel f… | 1 | 1 | 1 | 21 |
| custody_three_days | act | custody three days — 'and he gathered them into custody three days' (42:17) | 1 | 1 | 1 | 21 |
| profane_slaughter_permitted | statute | the profane slaughter permitted, the blood barred, the gates barred and the Levite kept —… | 1 | 1 | 24 | 21 |
| afflicted | act | afflicted — 'and Sarai afflicted her, and she fled from before her' | 1 | 1 | 1 | 19 |
| judges_charged | speech | the judges charged — 'and I charged your judges at that time, saying: hear the causes bet… | 1 | 1 | 3 | 19 |
| heart_circumcision_commanded | statute | the circumcision of the heart commanded — 'AND YOU SHALL CIRCUMCISE THE FORESKIN OF YOUR … | 1 | 1 | 4 | 18 |
| inciter_law_declared | statute | the inciter's law declared — 'WHEN YOUR BROTHER, THE SON OF YOUR MOTHER, or your son or y… | 1 | 1 | 12 | 16 |
| cities_built | act | cities built — 'from that land Asshur went out and built Nineveh and Rehoboth ir and Cala… | 1 | 1 | 1 | 15 |
| garments_transferred_and_aaron_died | act | the garments transferred and Aaron died — 'and Moses stripped Aaron of his garments and p… | 1 | 1 | 1 | 15 |
| ram_olah | act | the burnt offering ram — brought near, slaughtered, its blood dashed around the altar, cu… | 1 | 1 | 2 | 15 |
| shema_declared | statute | the Shema declared — 'HEAR, O ISRAEL: THE LORD OUR GOD, THE LORD IS ONE; and you shall lo… | 1 | 1 | 6 | 15 |
| witnesses_called | speech | heaven and earth called to witness — 'WHEN you beget sons and sons' sons and have grown o… | 1 | 1 | 7 | 15 |
| covenant_blood_thrown | act | the covenant's blood thrown — 'and Moses took half the blood and put it in basins, and ha… | 1 | 2 | 2 | 14 |
| dividers_named | speech | the dividers named — 'and the LORD spoke to Moses, saying: these are the names of the men… | 1 | 1 | 14 | 14 |
| hearing_blessed | statute | hearing blessed — 'AND IT SHALL BE, BECAUSE YOU HEAR these judgments and keep and do them… | 1 | 1 | 10 | 14 |
| levites_portion_given | act | the congregation's half and the Levites' portion given — 'and from the half of the childr… | 1 | 1 | 6 | 14 |
| tablets_broken | act | the tablets broken — 'and it was when he came near the camp and saw the calf and the danc… | 1 | 1 | 1 | 14 |
| tamid_offered | act | the daily offering offered — the burnt offering and the meal offering offered on the alta… | 1 | 1 | 1 | 14 |
| ten_words_declared | speech | the ten words declared — 'the day you stood before the LORD your God at Horeb … and you c… | 1 | 2 | 5 | 14 |
| work_completed | act | the work completed — 'all the work of the tabernacle of the tent of meeting was completed… | 1 | 1 | 1 | 14 |
| barren | act | barren — 'and Sarai was barren; she had no child' | 1 | 1 | 3 | 13 |
| covenant_offered | speech | the covenant offered — 'if you will surely hear My voice and keep My covenant, you shall … | 1 | 1 | 2 | 13 |
| king_law_declared | statute | the king's law declared — 'WHEN YOU COME INTO THE LAND which the LORD your God gives you,… | 1 | 1 | 12 | 13 |
| manna_fell | act | the manna fell — 'and in the morning there was a layer of dew round the camp' (16:13), 'f… | 1 | 1 | 2 | 13 |
| milluim_blood_sprinkled | act | the installation blood sprinkled (UNIFIED at W3 with the investiture daemon's garments_sp… | 1 | 3 | 2 | 13 |
| release_demanded | speech | release demanded — 'and it was, when Rachel had borne Joseph, that Jacob said to Laban: s… | 1 | 1 | 2 | 13 |
| separated | act | separated — 'and they separated each from his brother; Abram dwelt in the land of Canaan,… | 1 | 1 | 2 | 13 |
| amalek_weakened | act | Amalek weakened — 'and Joshua weakened Amalek and his people by the mouth of the sword' | 1 | 1 | 1 | 12 |
| nations_devoted | statute | the seven nations devoted — 'WHEN THE LORD YOUR GOD BRINGS YOU INTO THE LAND … and clears… | 1 | 1 | 13 | 12 |
| release_law_declared | statute | the release declared — 'AT THE END OF SEVEN YEARS YOU SHALL MAKE A RELEASE; and this is t… | 1 | 1 | 19 | 12 |
| second_paragraph_declared | statute | the second paragraph declared — 'AND IT SHALL BE, IF YOU HEARKEN, HEARKEN TO MY COMMANDME… | 1 | 1 | 18 | 12 |
| place_chosen_declared | statute | the place chosen declared — 'BUT TO THE PLACE WHICH THE LORD YOUR GOD WILL CHOOSE FROM AL… | 1 | 1 | 14 | 11 |
| plagues_scattered_declared | statute | the plagues made wonderful and the scattering declared — 'IF YOU WILL NOT KEEP TO DO ALL … | 1 | 1 | 13 | 11 |
| presumed_to_go_up | act | the presumption — 'and Moses spoke these words to all the children of Israel, and the peo… | 1 | 1 | 4 | 11 |
| sworn_by_himself | speech | sworn by Himself — 'by Myself I have sworn, says the LORD, because you have done this thi… | 1 | 1 | 3 | 11 |
| visitation_promised | speech | visitation promised — 'and Joseph said to his brothers: I die, and God will surely visit … | 1 | 1 | 1 | 11 |
| war_speech_declared | statute | the war's speech declared — 'WHEN YOU GO OUT TO WAR against your enemies and see horse an… | 1 | 1 | 14 | 11 |
| dedication_brought | act | the dedication brought — 'and the princes brought near the dedication of the altar on the… | 1 | 1 | 1 | 10 |
| dwelling_granted | speech | dwelling granted — 'behold, my land is before you; dwell where it is good in your eyes' | 1 | 1 | 1 | 10 |
| evil_report_spread | speech | the evil report spread — 'but the men who went up with him said: we are not able to go up… | 1 | 1 | 3 | 10 |
| expelled | act | expelled — 'and the LORD God sent him out of the garden of Eden to work the ground from w… | 1 | 1 | 2 | 10 |
| forgiveness_asked | speech | forgiveness asked — 'and they commanded to Joseph, saying: your father commanded before h… | 1 | 1 | 2 | 10 |
| gathered | act | gathered to his people — the death formula of the patriarchs ('he expired and was gathere… | 1 | 1 | 1 | 10 |
| healer_promised | speech | the healer promised — 'if you will diligently listen ... for I am the LORD your healer' | 1 | 1 | 1 | 10 |
| judah_sent_ahead | act | Judah sent ahead — 'and Judah he sent before him to Joseph, to point the way before him t… | 1 | 1 | 1 | 10 |
| plan_revised | speech | the plan revised — 'and Joseph said to them on the third day: this do, and live; I fear G… | 1 | 1 | 1 | 10 |
| prophet_declared | speech | the prophet declared — 'I also know that in the integrity of your heart you did this, and… | 1 | 1 | 2 | 10 |
| sea_split | act | the sea split — 'and the LORD led the sea with a strong east wind all the night, and made… | 1 | 1 | 1 | 10 |
| seated_by_birth_order | act | seated by birth order — 'and they sat before him, the firstborn according to his birthrig… | 1 | 1 | 1 | 10 |
| stand_here_commanded | speech | stand here with me — 'and the LORD heard the voice of your words when you spoke to me; an… | 1 | 1 | 6 | 10 |
| tablets_given | act | the tablets given — 'and he wrote them on two tablets of stone' (Deut 4:13, the tablets P… | 1 | 1 | 2 | 10 |
| went | act | went — 'and Abram went as the LORD had spoken to him, and Lot went with him' (12:4); 'and… | 1 | 1 | 2 | 10 |
| witness_declared | speech | the witness declared — 'and Laban said: this heap is witness between me and you today — t… | 1 | 1 | 3 | 10 |
| abomination_barred | statute | the abomination barred — 'THE GRAVEN IMAGES OF THEIR GODS YOU SHALL BURN WITH FIRE; you s… | 1 | 1 | 3 | 9 |
| bow_set | speech | the bow set — 'My bow I have set in the cloud': the sign of the covenant | 1 | 1 | 1 | 9 |
| calf_made | act | the molten calf made — 'and he took from their hand and fashioned it with a graving tool … | 1 | 1 | 2 | 9 |
| census_taken | act | the census taken — THE RUN of the first count: 'and Moses and Aaron took these men who we… | 1 | 2 | 2 | 9 |
| coat_recognized | act | the coat recognized — 'and he recognized it and said: my son\'s coat; an evil beast devou… | 1 | 1 | 1 | 9 |
| crossing_charge_declared | statute | the charge and the crossing declared — 'And MOSES WENT and spoke these words to all Israe… | 1 | 1 | 15 | 9 |
| decree_declared | speech | the decree declared — 'say to them: as I live, says the LORD, surely as you have spoken i… | 1 | 1 | 6 | 9 |
| five_presented | act | five presented — 'and from the edge of his brothers he took five men, and presented them … | 1 | 1 | 1 | 9 |
| forgot | act | forgot — 'and the chief of the cupbearers did not remember Joseph, and he forgot him' (40… | 1 | 1 | 1 | 9 |
| fruitful_in_goshen | act | fruitful in Goshen — 'and Israel dwelt in the land of Egypt, in the land of Goshen; and t… | 1 | 1 | 1 | 9 |
| hebrew_slave_law_declared | statute | the Hebrew slave's law declared — 'IF YOUR BROTHER, A HEBREW MAN OR A HEBREW WOMAN, BE SO… | 1 | 1 | 20 | 9 |
| ishmael_announced | speech | Ishmael announced — 'and the angel of the LORD said to her: behold, you are with child an… | 1 | 1 | 2 | 9 |
| judges_appointed | act | the judges appointed — 'and Moses chose men of valor from all Israel and set them heads o… | 1 | 2 | 2 | 9 |
| judges_in_every_gate_commanded | statute | the judges in every gate commanded — 'JUDGES AND OFFICERS YOU SHALL SET FOR YOURSELF IN A… | 1 | 1 | 11 | 9 |
| prophet_test_declared | statute | the prophet's test declared — 'WHEN A PROPHET ARISES AMONG YOU, OR A DREAMER OF A DREAM, … | 1 | 1 | 11 | 9 |
| restraint_failed | act | restraint failed — 'and Joseph could not restrain himself before all who stood by him, an… | 1 | 1 | 1 | 9 |
| rushed_from_the_pit | act | rushed from the pit — 'and Pharaoh sent and called Joseph, and they rushed him from the p… | 1 | 1 | 1 | 9 |
| second_tithe_declared | statute | the second tithe declared — 'TITHE, YOU SHALL TITHE all the yield of your seed that comes… | 1 | 1 | 11 | 9 |
| silence_kept | act | silence kept — 'and Jacob heard that he had defiled Dinah his daughter, and his sons were… | 1 | 1 | 1 | 9 |
| teraphim_stolen | act | the teraphim stolen — 'and Laban had gone to shear his flock, and Rachel stole the teraph… | 1 | 1 | 1 | 9 |
| tested | act | tested — 'and it was after these things, that God tested Abraham, and said to him: Abraha… | 1 | 1 | 1 | 9 |
| third_year_tithe_declared | statute | the third year's tithe declared — 'AT THE END OF THREE YEARS you shall bring out all the … | 1 | 1 | 6 | 9 |
| tithe_given | act | a tithe given — 'and he gave him a tenth of all' | 1 | 1 | 1 | 9 |
| wagons_brought | act | the wagons brought — 'and the princes of Israel, the heads of their fathers' houses — the… | 1 | 1 | 2 | 9 |
| apostasy_and_hidden_face_foretold | speech | the apostasy and the hidden face foretold — 'And THE LORD SAID TO MOSES: behold, YOU SHAL… | 1 | 1 | 12 | 8 |
| assembly_and_song_spoken_declared | statute | the assembly and the song spoken declared — 'ASSEMBLE TO ME ALL THE ELDERS OF YOUR TRIBES… | 1 | 1 | 8 | 8 |
| bitterness_of_spirit | act | a bitterness of spirit — 'and Esau was forty years old, and he took as a wife Judith the … | 1 | 1 | 1 | 8 |
| called_from_the_tent | speech | called from the tent — the LORD calls to Moses and speaks to him from the tent of meeting… | 1 | 2 | 1 | 8 |
| children_divided | act | the children divided — 'and he divided the children unto Leah and unto Rachel and unto th… | 1 | 1 | 1 | 8 |
| coat_dipped | act | the coat dipped — 'and they took Joseph\'s coat, and slaughtered a goat of the goats, and… | 1 | 1 | 2 | 8 |
| covenant_oath_entered_declared | statute | the covenant and the oath entered declared — 'YOU STAND THIS DAY, ALL OF YOU, BEFORE THE … | 1 | 1 | 10 | 8 |
| faces_downcast | act | faces downcast — 'and Joseph came to them in the morning, and saw them, and behold, they … | 1 | 1 | 2 | 8 |
| firstborn_death_decreed | speech | the firstborn's death decreed — 'My son, My firstborn, Israel' (4:22); 'behold I kill you… | 1 | 1 | 2 | 8 |
| flock_bore_striped | act | the flock bore striped — 'and the flock conceived at the rods, and the flock bore striped… | 1 | 1 | 1 | 8 |
| forgetting_warned | statute | the forgetting warned — 'TAKE HEED TO YOURSELF LEST YOU FORGET THE LORD YOUR GOD, so as n… | 1 | 1 | 13 | 8 |
| hakhel_reading_declared | statute | the hakhel's reading declared — 'And Moses commanded them saying: AT THE END OF EVERY SEV… | 1 | 1 | 14 | 8 |
| heap_made | act | the heap made — 'and Jacob said to his kinsmen: gather stones; and they took stones and m… | 1 | 1 | 1 | 8 |
| hundredfold_found | act | a hundredfold found — 'and Isaac sowed in that land and found in that year a hundredfold,… | 1 | 1 | 1 | 8 |
| joshua_commissioned | act | Joshua commissioned — 'and Moses did as the LORD commanded him; and he took Joshua and se… | 1 | 1 | 2 | 8 |
| joshua_encouraged | speech | Joshua encouraged — 'and I commanded Joshua at that time, saying: your eyes have seen all… | 1 | 1 | 2 | 8 |
| law_written_given | act | the law written and given — 'And MOSES WROTE THIS LAW AND GAVE IT TO THE PRIESTS THE SONS… | 1 | 1 | 5 | 8 |
| life_and_death_choice_declared | statute | life and death set and the choice declared — 'SEE, I HAVE SET BEFORE YOU THIS DAY LIFE AN… | 1 | 1 | 12 | 8 |
| perishing_testified | statute | the perishing testified — 'AND IT SHALL BE, IF YOU SURELY FORGET THE LORD YOUR GOD and go… | 1 | 1 | 5 | 8 |
| sent_to_pharaoh | speech | sent to Pharaoh — 'go, and I will send you to Pharaoh, and bring out My people the sons o… | 1 | 1 | 1 | 8 |
| set_over_egypt | act | set over Egypt — 'you shall be over my house' (41:40), 'see, I have set you over all the … | 1 | 1 | 3 | 8 |
| sihon_smitten_land_possessed | act | Sihon smitten and his land possessed — 'and Israel smote him with the edge of the sword a… | 1 | 1 | 2 | 8 |
| song_witness_commanded | speech | the song commanded as a witness — 'Now therefore WRITE THIS SONG FOR YOURSELVES AND TEACH… | 1 | 1 | 10 | 8 |
| sons_and_mourning_declared | statute | the sons and the mourning declared — 'SONS YOU ARE TO THE LORD YOUR GOD; YOU SHALL NOT CU… | 1 | 1 | 6 | 8 |
| speech_opened | speech | the speech opened — 'these are the words which Moses spoke to all Israel beyond the Jorda… | 1 | 1 | 5 | 8 |
| spirit_troubled | act | the spirit troubled — 'and it was in the morning, and his spirit was troubled; and he sen… | 1 | 1 | 1 | 8 |
| stranger_love_commanded | statute | the love of the stranger commanded — 'FOR THE LORD YOUR GOD IS THE GOD OF GODS AND THE LO… | 1 | 1 | 9 | 8 |
| tents_searched | act | the tents searched — 'and Laban came into Jacob's tent and into Leah's tent and into the … | 1 | 1 | 2 | 8 |
| test_set | speech | a test set — 'by this you shall be tested: by the life of Pharaoh! you shall not go out f… | 1 | 1 | 1 | 8 |
| trembling_ships_covenant_declared | statute | the trembling heart, the ships and the covenant's words declared — 'And among those natio… | 1 | 1 | 10 | 8 |
| vowed | speech | vowed — 'and Jacob vowed a vow, saying: if God will be with me and keep me on this way th… | 1 | 1 | 2 | 8 |
| washed | act | washed — Moses washes Aaron and his sons with water: the BODY's washing before the dressi… | 1 | 1 | 1 | 8 |
| wells_redug | act | the wells redug — 'and Isaac dug again the wells of water which they had dug in the days … | 1 | 1 | 2 | 8 |
| witnesses_law_declared | statute | the witnesses' law declared — 'ONE WITNESS SHALL NOT RISE against a man for any iniquity … | 1 | 1 | 13 | 8 |
| aaron_buried | act | Aaron buried — 'THERE AARON DIED, AND HE WAS BURIED THERE, AND ELEAZAR HIS SON MINISTERED… | 1 | 1 | 5 | 7 |
| ark_rested | act | the ark rested — 'and the ark rested in the seventh month, on the seventeenth day of the … | 1 | 1 | 1 | 7 |
| ate_and_lodged | act | ate and lodged — 'and they ate bread and lodged on the mountain' | 1 | 1 | 1 | 7 |
| audience_prepared | speech | the audience prepared — 'I will go up and tell Pharaoh' (46:31), 'and the men are shepher… | 1 | 1 | 1 | 7 |
| benjamin_withheld | act | Benjamin withheld — 'but Benjamin, Joseph\'s brother, Jacob did not send with his brother… | 1 | 1 | 1 | 7 |
| birthright_despised | act | the birthright despised — 'and Esau despised the birthright' | 1 | 1 | 1 | 7 |
| births_told | speech | the births told — 'and it was after these things, that it was told to Abraham: behold, Mi… | 1 | 1 | 2 | 7 |
| blemished_sacrifice_barred | statute | the blemished sacrifice barred — 'YOU SHALL NOT SACRIFICE TO THE LORD YOUR GOD AN OX OR A… | 1 | 1 | 8 | 7 |
| blessing_demanded | speech | a blessing demanded — 'and he said: let me go, for the dawn has risen; and he said: I wil… | 1 | 1 | 1 | 7 |
| book_beside_the_ark_declared | statute | the book beside the ark declared — 'And it came to pass, WHEN MOSES HAD FINISHED WRITING … | 1 | 1 | 12 | 7 |
| booths_made | act | booths made — 'and Jacob journeyed to Sukkot, and built himself a house, and for his catt… | 1 | 1 | 1 | 7 |
| bread_and_lentils_given | act | bread and lentils given — 'and Jacob gave Esau bread and a stew of lentils, and he ate an… | 1 | 1 | 1 | 7 |
| captive_wife_declared | statute | the captive wife declared — 'WHEN YOU GO OUT TO WAR against your enemies and the LORD you… | 1 | 1 | 9 | 7 |
| carcass_and_kid_declared | statute | the carcass and the kid declared — 'YOU SHALL NOT EAT ANY CARCASS; to the sojourner in yo… | 1 | 1 | 5 | 7 |
| children_demanded | speech | children demanded — 'and Rachel saw that she bore Jacob no children, and Rachel envied he… | 1 | 1 | 2 | 7 |
| clothed_in_skins | act | clothed in skins — 'and the LORD God made for the man and for his wife garments of skin, … | 1 | 1 | 1 | 7 |
| commandment_near_declared | statute | the commandment near declared — 'For THIS COMMANDMENT which I command you this day IS NOT… | 1 | 1 | 10 | 7 |
| convoy_declined | speech | the convoy declined — 'let us journey and go, and I will go opposite you' (33:12), the te… | 1 | 1 | 2 | 7 |
| cup_planted | act | the cup planted — 'and he commanded the one over his house, saying: fill the men\'s bags … | 1 | 1 | 1 | 7 |
| curses_condition_declared | statute | the curses' condition declared — 'And it shall be, IF YOU WILL NOT HEARKEN TO THE VOICE O… | 1 | 1 | 9 | 7 |
| demand_declared | statute | the demand declared — 'AND NOW, ISRAEL, WHAT DOES THE LORD YOUR GOD ASK OF YOU, BUT TO FE… | 1 | 1 | 6 | 7 |
| descent_refused | speech | the descent refused — 'and he said: my son shall not go down with you, for his brother is… | 1 | 1 | 1 | 7 |
| diviners_barred | statute | the diviners barred — 'WHEN YOU COME INTO THE LAND which the LORD your God gives you, YOU… | 1 | 1 | 12 | 7 |
| eagle_nation_siege_declared | statute | the eagle nation and the siege declared — 'The LORD WILL BRING A NATION AGAINST YOU FROM … | 1 | 1 | 8 | 7 |
| enemies_storehouses_blessing_declared | statute | the enemies' flight and the storehouses' blessing declared — 'The LORD will cause YOUR EN… | 1 | 1 | 5 | 7 |
| evil_report_brought | act | an evil report brought — 'and Joseph brought their evil report to their father' (37:2) | 1 | 1 | 1 | 7 |
| fathers_sons_stranger_gleanings_declared | statute | fathers and sons, the stranger and the gleanings declared — 'FATHERS SHALL NOT BE PUT TO … | 1 | 1 | 14 | 7 |
| fathers_wife_assembly_declared | statute | the father's wife and the assembly declared — 'A MAN SHALL NOT TAKE HIS FATHER'S WIFE, an… | 1 | 1 | 14 | 7 |
| feared_joseph | speech | feared Joseph — 'and Joseph\'s brothers saw that their father was dead, and they said: pe… | 1 | 1 | 1 | 7 |
| fell_before_his_brothers | act | fell before his brothers — 'and they dwelt from Havilah to Shur, which is before Egypt as… | 1 | 1 | 1 | 7 |
| fire_rained | act | fire rained — 'the sun had risen over the earth when Lot came to Zoar; and the LORD raine… | 1 | 1 | 1 | 7 |
| firstling_law_declared | statute | the firstling's law declared — 'EVERY FIRSTLING MALE that is born of your herd and of you… | 1 | 1 | 21 | 7 |
| flock_removed | act | the flock removed — 'and he removed on that day the striped and spotted he goats and all … | 1 | 1 | 2 | 7 |
| food_law_declared | statute | the food law declared — 'YOU SHALL NOT EAT ANY ABOMINATION. This is the beast which you m… | 1 | 1 | 22 | 7 |
| fragments_placed_in_the_ark | act | the fragments placed in the ark — 'AND YOU SHALL PUT THEM IN THE ARK' (Deut 10:2; 10:5 'a… | 1 | 1 | 5 | 7 |
| gift_presented | act | the gift presented — 'and they made ready the gift against Joseph\'s coming at noon' (43:… | 1 | 1 | 1 | 7 |
| grudge_held | act | a grudge held — 'and Esau bore a grudge against Jacob over the blessing with which his fa… | 1 | 1 | 2 | 7 |
| gulp_demanded | speech | the gulp demanded — 'and Esau said to Jacob: let me gulp, please, of this red, this red, … | 1 | 1 | 1 | 7 |
| hanged_burial_declared | statute | the hanged man's burial declared — 'WHEN A MAN HAS COMMITTED A SIN WORTHY OF DEATH and is… | 1 | 1 | 8 | 7 |
| heart_circumcised_declared | statute | the heart circumcised declared — 'And THE LORD YOUR GOD WILL CIRCUMCISE YOUR HEART and th… | 1 | 1 | 9 | 7 |
| heart_stolen | act | the heart stolen — 'and Jacob stole the heart of Laban the Aramean, in that he did not te… | 1 | 1 | 1 | 7 |
| heavens_treasure_lending_declared | statute | the heavens' treasure, the lending and the head declared — 'The LORD will make you PLENTE… | 1 | 1 | 8 | 7 |
| hidden_and_revealed_declared | statute | the hidden and the revealed declared — 'THE HIDDEN THINGS ARE THE LORD OUR GOD'S, AND THE… | 1 | 1 | 3 | 7 |
| hidden_idolater_curse_declared | statute | the hidden idolater's curse declared — 'LEST THERE BE AMONG YOU a man or woman or family … | 1 | 1 | 10 | 7 |
| house_charged | speech | the house charged — 'shall I hide from Abraham what I am doing? Abraham shall surely beco… | 1 | 1 | 2 | 7 |
| house_ordered | speech | the house ordered — 'and Joseph saw Benjamin with them, and said to the one over his hous… | 1 | 1 | 1 | 7 |
| idolater_trial_declared | statute | the idolater's trial declared — 'WHEN THERE IS FOUND in your midst, in one of your gates,… | 1 | 1 | 10 | 7 |
| inquired | act | inquired — 'and she went to inquire of the LORD' | 1 | 1 | 1 | 7 |
| interpreter_between | act | the interpreter between — 'and they did not know that Joseph heard, for the interpreter w… | 1 | 1 | 1 | 7 |
| joshua_charged_before_israel | act | Joshua charged before all Israel — 'And MOSES CALLED JOSHUA and said to him IN THE SIGHT … | 1 | 1 | 12 | 7 |
| joshua_commissioned_at_tent | speech | Joshua commissioned at the Tent — 'And HE COMMISSIONED JOSHUA the son of Nun and said: BE… | 1 | 1 | 6 | 7 |
| journeys_written | act | the journeys written — 'these are the journeys of the children of Israel who went out of … | 1 | 1 | 2 | 7 |
| kin_told | act | the kin told — 'and Jacob told Rachel that he was her father's brother and that he was Re… | 1 | 1 | 2 | 7 |
| land_desolation_answer_declared | statute | the land's desolation and the nations' answer declared — 'THE LATER GENERATION … AND THE … | 1 | 1 | 13 | 7 |
| landmark_declared | statute | the landmark declared — 'YOU SHALL NOT MOVE YOUR NEIGHBOR'S LANDMARK which the first ones… | 1 | 1 | 3 | 7 |
| laughed_within | act | laughed within herself — 'and Sarah laughed within herself, saying: after I am worn out s… | 1 | 1 | 1 | 7 |
| leave_granted | speech | leave granted — 'and Pharaoh said: go up and bury your father, as he made you swear' (50:… | 1 | 1 | 1 | 7 |
| let_me_die_said | speech | let me die said — 'and Israel said to Joseph: let me die this time, after I have seen you… | 1 | 1 | 1 | 7 |
| mandrakes_found | act | mandrakes found — 'and Reuben went in the days of the wheat harvest and found mandrakes i… | 1 | 1 | 1 | 7 |
| manslayer_and_murderer_declared | statute | the manslayer and the murderer declared — 'AND THIS IS THE WORD OF THE MANSLAYER who flee… | 1 | 1 | 12 | 7 |
| mediator_requested | speech | the request for a mediator — 'and it came to pass, when you heard the voice out of the mi… | 1 | 1 | 7 | 7 |
| moab_recital_declared | statute | the Moab recital declared — 'And MOSES CALLED TO ALL ISRAEL and said to them: YOU HAVE SE… | 1 | 1 | 12 | 7 |
| month_dwelt | act | a month dwelt — 'and he dwelt with him a month of days' | 1 | 1 | 1 | 7 |
| moses_pleaded_on_the_attributes | speech | Moses pleaded on the attributes — 'and the LORD said to Moses: how long will this people … | 1 | 1 | 6 | 7 |
| moses_told_to_ascend_abarim | speech | Moses told to ascend Abarim — 'and the LORD said to Moses: go up to this mountain of Abar… | 1 | 1 | 3 | 7 |
| name_declared | speech | the Name declared — 'I will be what I will be' (3:14) and 'this is My name forever' (3:15) | 1 | 1 | 2 | 7 |
| nations_cut_off_warned | statute | the nations cut off and the inquiry after their gods barred — 'WHEN THE LORD YOUR GOD CUT… | 1 | 1 | 7 | 7 |
| nebo_summons_die_as_aaron | speech | the summons to Nebo, to die as Aaron died (a SPEECH of the LORD) — 'AND THE LORD SPOKE TO… | 1 | 1 | 10 | 7 |
| omer_kept | act | the omer kept — 'take one jar and put there the fill of the omer of manna' (16:33); 'and … | 1 | 1 | 2 | 7 |
| peace_given | speech | peace given — 'and he said: peace to you, fear not; your God and the God of your father g… | 1 | 1 | 1 | 7 |
| people_this_day_declared | statute | the people this day declared — 'And MOSES AND THE PRIESTS THE LEVITES SPOKE to all Israel… | 1 | 1 | 5 | 7 |
| pieces_cut | act | the pieces cut — 'and he took him all these and cut them in the middle, and laid each pie… | 1 | 1 | 2 | 7 |
| place_seen_on_the_third_day | act | the place seen on the third day — 'on the third day Abraham lifted his eyes and saw the p… | 1 | 1 | 1 | 7 |
| portion_declared | speech | the portion declared — 'and the LORD said to Aaron: in their land you shall not inherit, … | 1 | 1 | 5 | 7 |
| prophet_law_declared | statute | the prophet's law declared — 'A PROPHET FROM YOUR MIDST, OF YOUR BROTHERS, LIKE ME, the L… | 1 | 1 | 22 | 7 |
| refuge_law_given | speech | the refuge law given — 'and the LORD spoke to Moses, saying: speak to the children of Isr… | 1 | 1 | 26 | 7 |
| remembrance_asked | speech | remembrance asked — 'but if you remember me with you when it is well with you, do, please… | 1 | 1 | 1 | 7 |
| rescue_urged | speech | rescue urged — 'and Reuben heard, and rescued him from their hand, and said: let us not s… | 1 | 1 | 2 | 7 |
| return_and_gathering_declared | statute | the return and the gathering declared — 'And it shall be, WHEN ALL THESE THINGS COME UPON… | 1 | 1 | 12 | 7 |
| rock_struck | act | the rock struck — 'and you shall strike the rock and water shall come out of it, and the … | 1 | 1 | 1 | 7 |
| rods_peeled | act | the rods peeled — 'and Jacob took himself fresh rods of poplar and almond and plane, and … | 1 | 1 | 2 | 7 |
| room_made | act | room made — 'and he moved from there and dug another well, and they did not quarrel over … | 1 | 1 | 1 | 7 |
| rose_and_loaded | act | rose and loaded — 'and Jacob arose and lifted his sons and his wives onto the camels; and… | 1 | 1 | 2 | 7 |
| sale_proposed | speech | the sale proposed — 'and Judah said to his brothers: what profit if we kill our brother a… | 1 | 1 | 2 | 7 |
| sentence_at_meribah | speech | the sentence at Meribah — 'and the LORD said to Moses and to Aaron: because you did not b… | 1 | 1 | 2 | 7 |
| shepherds_rebuked | speech | the shepherds rebuked — 'behold, the day is still great; it is not the time for the cattl… | 1 | 1 | 2 | 7 |
| siege_law_declared | statute | the siege's law declared — 'WHEN YOU DRAW NEAR TO A CITY to fight against it, YOU SHALL C… | 1 | 1 | 12 | 7 |
| song_written_taught | act | the song written and taught — 'And MOSES WROTE THIS SONG THE SAME DAY AND TAUGHT IT to th… | 1 | 1 | 4 | 7 |
| sons_words_heard | act | the sons' words heard — 'and he heard the words of Laban's sons, saying: Jacob has taken … | 1 | 1 | 2 | 7 |
| spies_charged | speech | charged as spies — 'you are spies! to see the nakedness of the land you have come' (42:9)… | 1 | 1 | 2 | 7 |
| stew_boiled | act | the stew boiled — 'and Jacob boiled a stew; and Esau came in from the field, and he was w… | 1 | 1 | 1 | 7 |
| stood_before_the_lord | act | stood before the LORD — 'and the men turned from there and went toward Sodom, and Abraham… | 1 | 1 | 1 | 7 |
| storehouses_opened | act | the storehouses opened — 'and the famine was over all the face of the land; and Joseph op… | 1 | 1 | 2 | 7 |
| struggled_in_the_womb | act | struggled in the womb — 'and the children struggled within her, and she said: if so, why … | 1 | 1 | 1 | 7 |
| tent_summons_cloud_appeared | act | the Tent's summons and the cloud's appearance — 'And THE LORD SAID TO MOSES: behold, YOUR… | 1 | 1 | 10 | 7 |
| three_pilgrimages_declared | statute | the three pilgrimages declared — 'THREE TIMES A YEAR ALL YOUR MALES SHALL APPEAR before t… | 1 | 1 | 9 | 7 |
| told_on_the_third_day | act | told on the third day — 'and it was told to Laban on the third day that Jacob had fled' | 1 | 1 | 1 | 7 |
| trembled | act | trembled — 'and Isaac trembled a very great trembling, and said: who then is he who hunte… | 1 | 1 | 1 | 7 |
| vineyard_planted | act | a vineyard planted — 'and Noah the man of the ground began, and planted a vineyard' | 1 | 1 | 1 | 7 |
| wagons_assigned | act | the wagons assigned — 'and Moses took the wagons and the oxen and gave them to the Levite… | 1 | 1 | 2 | 7 |
| well_dug | act | a well dug — 'and Isaac's servants dug a well there' | 1 | 1 | 1 | 7 |
| wells_stopped | act | the wells stopped — 'and all the wells which his father's servants had dug in the days of… | 1 | 1 | 1 | 7 |
| wombs_shut | act | the wombs shut — 'for the LORD had fast shut every womb of the house of Abimelech because… | 1 | 1 | 1 | 7 |
| accused | speech | accused — to the men of her house: 'see, he brought us a Hebrew man to mock us' (39:14-15… | 1 | 1 | 2 | 6 |
| add_nothing_commanded | statute | the exhortation with the one law — 'and now, Israel, hear the statutes and the judgments … | 1 | 1 | 8 | 6 |
| adultery_betrothed_seducer_declared | statute | the adulterer, the betrothed girl and the seducer declared — 'WHEN A MAN IS FOUND LYING W… | 1 | 1 | 13 | 6 |
| all_is_mine_claimed | speech | all is mine claimed — 'and Laban answered and said to Jacob: the daughters are my daughte… | 1 | 1 | 1 | 6 |
| amalek_remembrance_declared | statute | Amalek's remembrance declared — 'REMEMBER WHAT AMALEK DID TO YOU in the way when you came… | 1 | 1 | 8 | 6 |
| asherah_and_pillar_barred | statute | the asherah and the pillar barred — 'YOU SHALL NOT PLANT FOR YOURSELF AN ASHERAH OF ANY T… | 1 | 1 | 6 | 6 |
| benjamin_seen | act | Benjamin seen — 'and he lifted his eyes and saw Benjamin his brother, his mother\'s son, … | 1 | 1 | 1 | 6 |
| birthright_dismissed | speech | the birthright dismissed — 'and Esau said: behold, I am going to die, and what is this bi… | 1 | 1 | 1 | 6 |
| blessing_benjamin_declared | speech | Benjamin blessed — the beloved between His shoulders: 'Of Benjamin he said: THE BELOVED O… | 1 | 1 | 4 | 6 |
| blessing_dan_naphtali_asher_declared | speech | Dan, Naphtali and Asher blessed — the lion's whelp, the sated one, the foot in oil, the b… | 1 | 1 | 9 | 6 |
| blessing_gad_declared | speech | Gad blessed — the lioness, the first part and the lawgiver's portion, the heads of the pe… | 1 | 1 | 5 | 6 |
| blessing_israel_dwells_alone_declared | speech | Israel dwells alone declared — the chapter's close: 'AND ISRAEL DWELLS IN SAFETY, THE FOU… | 1 | 1 | 6 | 6 |
| blessing_joseph_declared | speech | Joseph blessed — the precious things, the bush dweller's favor, the firstling ox: 'Of Jos… | 1 | 1 | 10 | 6 |
| blessing_levi_declared | speech | Levi blessed — the Urim, the unseen father, the teaching and the incense, the substance a… | 1 | 1 | 10 | 6 |
| blessing_prologue_law_and_king_declared | speech | the prologue declared — the love of the peoples, the law the inheritance, the king in Jes… | 1 | 1 | 6 | 6 |
| blessing_reuben_and_judah_declared | speech | Reuben and Judah blessed: 'LET REUBEN LIVE, AND NOT DIE, and let his men be a number. And… | 1 | 1 | 9 | 6 |
| blessing_rider_of_the_heaven_declared | speech | the rider of the heaven declared — the coda's praise: 'THERE IS NONE LIKE THE GOD OF JESH… | 1 | 1 | 5 | 6 |
| blessing_zebulun_and_issachar_declared | speech | Zebulun and Issachar blessed — the going out, the tents, the mountain: 'Of Zebulun he sai… | 1 | 1 | 6 | 6 |
| blessings_condition_declared | statute | the blessings' condition declared — 'And it shall be, IF YOU DILIGENTLY HEARKEN TO THE VO… | 1 | 1 | 14 | 6 |
| camp_holiness_declared | statute | the camp's holiness declared — 'WHEN THE CAMP GOES OUT AGAINST YOUR ENEMIES, YOU SHALL KE… | 1 | 1 | 11 | 6 |
| charges_laid | speech | the charges laid — 'and Laban said to Jacob: what have you done, that you stole my heart … | 1 | 1 | 2 | 6 |
| city_built | act | a city built — 'and he was building a city, and called the city's name after his son's na… | 1 | 1 | 1 | 6 |
| condemned_city_law_declared | statute | the condemned city's law declared — 'WHEN YOU HEAR IN ONE OF YOUR CITIES which the LORD y… | 1 | 1 | 13 | 6 |
| congregation_wept | act | the congregation wept that night — 'and all the congregation lifted up and gave their voi… | 1 | 1 | 3 | 6 |
| counsel_accepted | act | the counsel accepted — 'and the word was good in the eyes of Pharaoh and in the eyes of a… | 1 | 1 | 1 | 6 |
| covenant_formula_declared | statute | the covenant formula declared — 'THIS DAY THE LORD YOUR GOD COMMANDS YOU TO DO THESE STAT… | 1 | 1 | 9 | 6 |
| crossed | act | the hands crossed — the right hand on the younger's head, the younger set before the elder | 1 | 1 | 2 | 6 |
| curse_diseases_brass_declared | statute | the curse, the diseases and the brass heavens declared — 'The LORD WILL SEND UPON YOU THE… | 1 | 1 | 10 | 6 |
| curses_pursue_iron_yoke_declared | statute | the curses' pursuit and the iron yoke declared — 'And ALL THESE CURSES SHALL COME UPON YO… | 1 | 1 | 6 | 6 |
| daughters_offered | speech | the daughters offered — 'behold now, I have two daughters who have not known a man; let m… | 1 | 1 | 1 | 6 |
| defeat_carcass_boil_madness_declared | statute | the defeat, the carcass, the boil and the madness declared — 'The LORD WILL CAUSE YOU TO … | 1 | 1 | 9 | 6 |
| delivered | act | delivered — the tabernacle and its every vessel brought to Moses (the inventory of 39:33-… | 1 | 1 | 1 | 6 |
| demolition_restated | statute | the demolition restated and the Name's erasure barred — 'THESE ARE THE STATUTES AND THE J… | 1 | 1 | 7 | 6 |
| divorce_declared | statute | the divorce declared — 'WHEN A MAN TAKES A WIFE and marries her, and it comes to pass tha… | 1 | 1 | 6 | 6 |
| dreams_remembered | act | the dreams remembered — 'and Joseph remembered the dreams which he dreamed of them' (42:9) | 1 | 1 | 1 | 6 |
| earth_swallowed | act | the earth swallowed — 'and it was, as he finished speaking all these words, the ground un… | 1 | 1 | 4 | 6 |
| enoch_taken | act | Enoch taken — 'and Enoch walked with God, and he was not, for God took him' | 1 | 1 | 1 | 6 |
| errand_given | speech | an errand given — 'and Israel said to Joseph: are not your brothers pasturing in Shechem?… | 1 | 1 | 1 | 6 |
| eyes_opened | act | the eyes opened — 'and the eyes of both of them were opened, and they knew that they were… | 1 | 1 | 1 | 6 |
| fear_answered | speech | fear answered — 'and Jacob answered and said to Laban: because I was afraid, for I said: … | 1 | 1 | 1 | 6 |
| feared_at_the_door | speech | feared at the door — 'and the men feared, for they were brought to Joseph\'s house' (43:1… | 1 | 1 | 2 | 6 |
| feet_washed | act | feet washed — 'and the man brought the men into Joseph\'s house, and he gave water, and t… | 1 | 1 | 1 | 6 |
| fiery_serpents_sent | act | the fiery serpents sent — 'and the LORD sent among the people the fiery serpents, and the… | 1 | 1 | 1 | 6 |
| first_fruits_declared | statute | the first fruits declared — 'WHEN YOU COME INTO THE LAND which the LORD your God gives yo… | 1 | 1 | 14 | 6 |
| firstborn_portion_declared | statute | the firstborn's portion declared — 'WHEN A MAN HAS TWO WIVES, the one loved and the one h… | 1 | 1 | 9 | 6 |
| flocks_separated | act | the flocks separated — 'and Jacob separated the lambs ... and he set his own droves apart… | 1 | 1 | 2 | 6 |
| found_wandering | act | found wandering — 'and a man found him, and behold, wandering in the field ... they have … | 1 | 1 | 2 | 6 |
| garments_nest_parapet_declared | statute | the garments, the nest and the parapet declared — 'A MAN'S GEAR SHALL NOT BE ON A WOMAN, … | 1 | 1 | 7 | 6 |
| gerizim_ebal_tribes_declared | statute | Gerizim's six and Ebal's six declared — 'And MOSES COMMANDED THE PEOPLE THAT DAY saying: … | 1 | 1 | 6 | 6 |
| gifts_granted | speech | the gifts granted — 'and the LORD spoke to Aaron: and I, behold, I have given you the wat… | 1 | 1 | 12 | 6 |
| harvests_failed_stranger_head_declared | statute | the harvests failed and the stranger the head declared — 'MUCH SEED YOU SHALL CARRY OUT T… | 1 | 1 | 11 | 6 |
| heifer_rite_declared | statute | the broken necked heifer's rite declared — 'WHEN ONE IS FOUND SLAIN in the land … lying i… | 1 | 1 | 12 | 6 |
| high_court_declared | statute | the high court declared — 'WHEN A MATTER IS TOO HARD FOR YOU IN JUDGMENT, between blood a… | 1 | 1 | 11 | 6 |
| holy_people_fear_declared | statute | the holy people established and the peoples' fear declared — 'The LORD WILL ESTABLISH YOU… | 1 | 1 | 5 | 6 |
| honesty_pleaded | speech | honesty pleaded — 'no, my lord; your servants have come to buy food; we are all sons of o… | 1 | 1 | 2 | 6 |
| house_surrounded | act | the house surrounded — 'before they lay down, the men of the city, the men of Sodom, surr… | 1 | 1 | 1 | 6 |
| houses_made | act | houses made — 'and it was, because the midwives feared God, that He made them houses' (So… | 1 | 1 | 1 | 6 |
| joshua_commission_commanded | speech | Joshua's commission commanded — 'and the LORD said to Moses: take you Joshua the son of N… | 1 | 1 | 4 | 6 |
| knife_taken | act | the knife taken — 'and Abraham sent his hand and took the knife to slaughter his son' | 1 | 1 | 1 | 6 |
| laborer_vineyard_grain_declared | statute | the laborer in the vineyard and the standing grain declared — 'WHEN YOU COME INTO YOUR NE… | 1 | 1 | 2 | 6 |
| lads_left | speech | the lads left — 'and Abraham said to his lads: stay here with the donkey, and I and the l… | 1 | 1 | 1 | 6 |
| lamb_asked | speech | the lamb asked — 'and Isaac spoke to Abraham his father and said: my father; and he said:… | 1 | 1 | 2 | 6 |
| land_granted_east | act | the land granted east of the Jordan — 'and Moses gave to them — to the sons of Gad and to… | 1 | 1 | 1 | 6 |
| lashes_declared | statute | the lashes declared — 'WHEN THERE IS A DISPUTE BETWEEN MEN and they come to judgment and … | 1 | 1 | 5 | 6 |
| laugh_denied | speech | the laugh denied — 'and Sarah denied, saying: I did not laugh — for she was afraid; and H… | 1 | 1 | 1 | 6 |
| leprosy_miriam_declared | statute | the leprosy's charge and Miriam's remembrance declared — 'TAKE HEED IN THE PLAGUE OF LEPR… | 1 | 1 | 9 | 6 |
| levirate_declared | statute | the levirate declared — 'WHEN BROTHERS DWELL TOGETHER AND ONE OF THEM DIES AND HE HAS NO … | 1 | 1 | 13 | 6 |
| levite_at_the_place_declared | statute | the Levite at the place declared — 'AND WHEN THE LEVITE COMES FROM ONE OF YOUR GATES, fro… | 1 | 1 | 6 | 6 |
| levites_gathered | act | the Levites gathered at the gate — 'and Moses stood in the gate of the camp and said: who… | 1 | 1 | 3 | 6 |
| limb_barred | speech | the limb barred — 'flesh with its life, its blood, you shall not eat' (the limb from the … | 1 | 1 | 1 | 6 |
| lingered | act | lingered — 'and he lingered' | 1 | 1 | 1 | 6 |
| loathing_stated | speech | the loathing stated — 'and Rebekah said to Isaac: I loathe my life because of the daughte… | 1 | 1 | 1 | 6 |
| lost_thing_declared | statute | the lost thing declared — 'YOU SHALL NOT SEE YOUR BROTHER'S OX OR HIS SHEEP STRAYING AND … | 1 | 1 | 6 | 6 |
| meribah_trespass_not_go_there_declared | speech | Meribah's trespass and the seeing declared (a SPEECH of the LORD) — 'BECAUSE YOU TRESPASS… | 1 | 1 | 7 | 6 |
| milluim_leftover | speech | the installation's leftover (UNIFIED at W3 with the investiture daemon's meal — one comma… | 1 | 2 | 2 | 6 |
| mixtures_tassels_declared | statute | the mixtures and the tassels declared — 'YOU SHALL NOT SOW YOUR VINEYARD WITH TWO KINDS, … | 1 | 1 | 7 | 6 |
| moab_spared_commanded | speech | Moab spared commanded — 'and the LORD said to me: do not harass Moab nor contend with the… | 1 | 1 | 1 | 6 |
| moses_besought | speech | Moses besought — 'and I besought the LORD at that time, saying: O Lord GOD, You have begu… | 1 | 1 | 4 | 6 |
| moses_blessed_israel_before_his_death | act | Moses blessed the children of Israel before his death — the frame's ACT: 'AND THIS IS THE… | 1 | 1 | 5 | 6 |
| muzzle_declared | statute | the muzzle declared — 'YOU SHALL NOT MUZZLE AN OX IN ITS TREADING' (Deut 25:4) — an ox: e… | 1 | 1 | 2 | 6 |
| newlywed_millstone_kidnapper_declared | statute | the newlywed, the millstone and the kidnapper declared — 'WHEN A MAN TAKES A NEW WIFE, HE… | 1 | 1 | 6 | 6 |
| not_heard | act | not heard — 'and they did not hear Moses from shortness of spirit and from hard labor' | 1 | 1 | 1 | 6 |
| now_you_will_see | speech | now you will see — 'now you will see what I do to Pharaoh' (Sanhedrin 111a:10: Pharaoh's … | 1 | 1 | 1 | 6 |
| offenses_recalled | speech | the offenses recalled — 'and the chief of the cupbearers spoke to Pharaoh, saying: my off… | 1 | 1 | 1 | 6 |
| overheard | act | overheard — 'and Rebekah was listening when Isaac spoke to Esau his son; and Esau went to… | 1 | 1 | 1 | 6 |
| passed_between_the_pieces | act | passed between the pieces — 'and it was, when the sun went down and it was dark, that beh… | 1 | 1 | 1 | 6 |
| passover_at_the_place_declared | statute | the Passover at the place declared — 'OBSERVE THE MONTH OF AVIV AND KEEP THE PASSOVER to … | 1 | 1 | 18 | 6 |
| pledge_wage_declared | statute | the pledge and the wage declared — 'WHEN YOU LEND YOUR NEIGHBOR ANY LOAN, YOU SHALL NOT G… | 1 | 1 | 10 | 6 |
| prayed_for_aaron | act | Moses prayed for Aaron — 'AND WITH AARON THE LORD WAS VERY ANGRY, TO DESTROY HIM; AND I P… | 1 | 1 | 6 | 6 |
| priests_dues_declared | statute | the priests' dues declared — 'THE PRIESTS THE LEVITES, ALL THE TRIBE OF LEVI, SHALL HAVE … | 1 | 1 | 10 | 6 |
| quarreled_with_laban | act | quarreled with Laban — 'and it burned for Jacob, and he quarreled with Laban; and Jacob a… | 1 | 1 | 2 | 6 |
| rebellious_son_declared | statute | the stubborn and rebellious son declared — 'WHEN A MAN HAS A STUBBORN AND REBELLIOUS SON … | 1 | 1 | 9 | 6 |
| refuge_cities_declared | statute | the cities of refuge declared — 'WHEN THE LORD YOUR GOD CUTS OFF THE NATIONS … THREE CITI… | 1 | 1 | 13 | 6 |
| resolved_to_go | speech | resolved to go — 'and Israel said: enough! Joseph my son still lives; I will go and see h… | 1 | 1 | 1 | 6 |
| returned_to_egypt | act | returned to Egypt — 'and Moses took his wife and his sons ... and returned to the land of… | 1 | 1 | 1 | 6 |
| sale_demanded | speech | the sale demanded — 'and Jacob said: sell me as of this day your birthright' | 1 | 1 | 1 | 6 |
| sang | act | sang — 'then sang Moses and the sons of Israel this song to the LORD' (15:1); 'and Miriam… | 1 | 1 | 2 | 6 |
| savor_smelled | act | the savor smelled — 'and the LORD smelled the pleasing savor' | 1 | 1 | 1 | 6 |
| sea_returned | act | the sea returned — 'and the sea returned at the turn of morning to its strength' (14:27);… | 1 | 1 | 2 | 6 |
| second_census_taken | act | the second census taken — the roll by families with its twelve counts: 'Reuben the firstb… | 1 | 1 | 47 | 6 |
| seed_given | speech | seed given — 'and Joseph said to the people: behold, I have bought you this day and your … | 1 | 1 | 2 | 6 |
| seen_sporting | act | seen sporting — 'and it was, when the days were long for him there, that Abimelech king o… | 1 | 1 | 1 | 6 |
| service_audited | speech | the service audited — 'and he said to him: you know how I have served you, and how your l… | 1 | 1 | 2 | 6 |
| set_your_heart_no_empty_matter_declared | statute | set your heart, no empty matter declared (the STATUTE) — 'SET YOUR HEART TO ALL THE WORDS… | 1 | 1 | 7 | 6 |
| seven_nations_herem_declared | statute | the seven nations' ban (herem) declared — 'ONLY OF THE CITIES OF THESE PEOPLES which the … | 1 | 1 | 6 | 6 |
| shepherds_questioned | speech | the shepherds questioned — 'and Jacob said to them: my brothers, from where are you? and … | 1 | 1 | 2 | 6 |
| siege_trees_declared | statute | the siege's trees declared — 'WHEN YOU BESIEGE A CITY MANY DAYS to fight against it to se… | 1 | 1 | 3 | 6 |
| slandered_bride_declared | statute | the slandered bride declared — 'WHEN A MAN TAKES A WIFE and goes in to her AND HATES HER,… | 1 | 1 | 16 | 6 |
| slave_hire_interest_declared | statute | the slave, the hire and the interest declared — 'YOU SHALL NOT DELIVER A SLAVE TO HIS MAS… | 1 | 1 | 12 | 6 |
| song_crooked_generation_declared | speech | the crooked generation declared — 'IS CORRUPTION HIS? NO — HIS CHILDREN'S IS THE BLEMISH,… | 1 | 1 | 5 | 6 |
| song_enemys_boast_declared | speech | the enemy's boast declared — 'I SAID: I WOULD MAKE AN END OF THEM, I WOULD MAKE THEIR MEM… | 1 | 1 | 9 | 6 |
| song_evils_heaped_declared | speech | the evils heaped declared — 'I WILL HEAP EVILS UPON THEM, I WILL SPEND MY ARROWS UPON THE… | 1 | 1 | 7 | 6 |
| song_face_hidden_foolish_nation_declared | speech | the hidden face and the foolish nation declared — 'AND THE LORD SAW AND SPURNED, from the… | 1 | 1 | 8 | 6 |
| song_found_in_the_desert_declared | speech | found in the desert declared — 'HE FOUND HIM IN A DESERT LAND, and in the waste, the howl… | 1 | 1 | 8 | 6 |
| song_heights_honey_rock_declared | speech | the heights and the feast declared — 'HE MADE HIM RIDE ON THE HIGH PLACES OF THE EARTH, a… | 1 | 1 | 5 | 6 |
| song_i_am_he_declared | speech | I am He and the land atones declared — 'SEE NOW THAT I, EVEN I, AM HE, AND THERE IS NO GO… | 1 | 1 | 11 | 6 |
| song_jeshurun_fat_kicked_declared | speech | Jeshurun fat and the demons declared — 'BUT JESHURUN GREW FAT AND KICKED — YOU GREW FAT, … | 1 | 1 | 10 | 6 |
| song_nations_divided_lords_portion_declared | speech | the nations divided and the LORD's portion declared — 'REMEMBER THE DAYS OF OLD, consider… | 1 | 1 | 7 | 6 |
| song_one_chasing_a_thousand_declared | speech | one chasing a thousand and the vine of Sodom declared — 'IF THEY WERE WISE THEY WOULD UND… | 1 | 1 | 11 | 6 |
| song_spoken_by_moses_and_hoshea | act | the song spoken by Moses and Hoshea (an ACT) — 'AND MOSES CAME AND SPOKE ALL THE WORDS OF… | 1 | 1 | 6 | 6 |
| song_vengeance_in_store_declared | speech | the cup in store and the vengeance declared — 'IS NOT THIS LAID UP IN STORE WITH ME, SEAL… | 1 | 1 | 10 | 6 |
| song_witnesses_called_declared | speech | the witnesses called and the Rock declared — 'GIVE EAR, O HEAVENS, AND I WILL SPEAK, AND … | 1 | 1 | 8 | 6 |
| sons_flesh_siege_declared | statute | the sons' flesh in the siege declared — 'And YOU SHALL EAT THE FRUIT OF YOUR OWN WOMB, TH… | 1 | 1 | 7 | 6 |
| stones_altar_declared | statute | the stones and the altar declared — 'And MOSES AND THE ELDERS OF ISRAEL COMMANDED THE PEO… | 1 | 1 | 13 | 6 |
| terms_accepted | act | the terms accepted — 'and their words were good in the eyes of Hamor and in the eyes of S… | 1 | 1 | 1 | 6 |
| testament | speech | the testament — the dying father's words over the twelve: the firstborn demoted, two scat… | 1 | 1 | 3 | 6 |
| theft_denied | speech | the theft denied — 'why does my lord speak according to these words? far be it from your … | 1 | 1 | 1 | 6 |
| three_cities_set_apart | act | three cities set apart — 'THEN Moses set apart three cities beyond the Jordan toward the … | 1 | 1 | 3 | 6 |
| tithe_confession_declared | statute | the tithe's removal and confession declared — 'WHEN YOU HAVE FINISHED TITHING all the tit… | 1 | 1 | 8 | 6 |
| told_pharaoh | speech | Pharaoh told — 'and Joseph came and told Pharaoh, and said: my father and my brothers, wi… | 1 | 1 | 1 | 6 |
| twelve_curses_declared | statute | the twelve curses declared — 'And THE LEVITES SHALL ANSWER AND SAY TO EVERY MAN OF ISRAEL… | 1 | 1 | 19 | 6 |
| vows_law_declared | statute | the vows' law declared — 'WHEN YOU VOW A VOW TO THE LORD YOUR GOD, YOU SHALL NOT DELAY TO… | 1 | 1 | 5 | 6 |
| vows_law_spoken | speech | the vows' law spoken — MOSES' ONE SPEECH to the heads of the tribes, Num 30:2-17, A LAW I… | 1 | 1 | 16 | 6 |
| wagons_given | act | wagons given — 'and the sons of Israel did so; and Joseph gave them wagons according to t… | 1 | 1 | 1 | 6 |
| warning_cited | speech | the warning cited — 'and Judah said to him, saying: the man solemnly warned us, saying: y… | 1 | 1 | 1 | 6 |
| waters_sweetened | act | the waters sweetened — 'and the LORD showed him a tree, and he cast it into the waters, a… | 1 | 1 | 1 | 6 |
| weeks_and_booths_declared | statute | the feasts of weeks and of booths declared — 'SEVEN WEEKS YOU SHALL COUNT FOR YOURSELF: f… | 1 | 1 | 15 | 6 |
| welfare_asked | speech | welfare asked — 'and he asked them of their welfare, and said: is your father well, the o… | 1 | 1 | 1 | 6 |
| wife_demanded | speech | the wife demanded — 'and Jacob said to Laban: give my wife, for my days are fulfilled, th… | 1 | 1 | 1 | 6 |
| wife_house_vineyard_king_taken_declared | statute | the wife, the house, the vineyard and the king taken declared — 'A WIFE YOU SHALL BETROTH… | 1 | 1 | 15 | 6 |
| wood_laid | act | the wood laid — 'and Abraham took the wood of the burnt offering and laid it on Isaac his… | 1 | 1 | 1 | 6 |
| word_sealed | statute | the word sealed — 'ALL THE WORD THAT I COMMAND YOU, IT YOU SHALL KEEP TO DO; YOU SHALL NO… | 1 | 1 | 2 | 6 |
| work_asked | speech | the work asked — 'and Pharaoh said to his brothers: what is your work? and they said to P… | 1 | 1 | 1 | 6 |
| wrestlers_weights_declared | statute | the wrestlers and the weights declared — 'WHEN MEN STRIVE TOGETHER, a man and his brother… | 1 | 1 | 11 | 6 |
| a_shepherd_asked | speech | a shepherd asked — 'and Moses spoke to the LORD, saying: let the LORD, the God of the spi… | 1 | 1 | 3 | 5 |
| aaron_mourned_thirty_days | act | Aaron mourned thirty days — 'and all the congregation saw that Aaron had expired, and the… | 1 | 1 | 1 | 5 |
| all_flesh_expired | act | all flesh expired — 'and all flesh expired that moved on the earth' (7:21); 'and He wiped… | 1 | 1 | 2 | 5 |
| amalek_came | act | Amalek came — 'and Amalek came and fought with Israel in Rephidim' | 1 | 1 | 1 | 5 |
| ammon_spared_commanded | speech | Ammon spared commanded — 'and the LORD spoke to me, saying: you are this day to pass over… | 1 | 1 | 3 | 5 |
| attributes_proclaimed_at_sinai | speech | the attributes proclaimed — 'and the LORD passed before him and proclaimed: the LORD, the… | 1 | 1 | 2 | 5 |
| borders_commanded | speech | the borders commanded — 'and the LORD spoke to Moses, saying: command the children of Isr… | 1 | 1 | 12 | 5 |
| bread_arranged | act | the bread arranged — the row of bread set on the table before the LORD (the table initiat… | 1 | 2 | 5 | 5 |
| captives_and_spoil_taken | act | the captives and the spoil taken — 'and the children of Israel took captive the women of … | 1 | 1 | 4 | 5 |
| commission_charged | speech | the commission charged — 'and Moses commanded concerning them Eleazar the priest, and Jos… | 1 | 1 | 3 | 5 |
| condition_stipulated | speech | the condition stipulated — 'and Moses said to them: if you do this thing, if you arm your… | 1 | 1 | 5 | 5 |
| daughters_approached | act | the daughters drew near — THE PLEA: 'and the daughters of Zelophehad drew near... and the… | 1 | 1 | 2 | 5 |
| dispossession_commanded | speech | the dispossession commanded — 'and the LORD spoke to Moses in the plains of Moab by the J… | 1 | 1 | 7 | 5 |
| fire_of_the_lord_burned | act | the fire of the LORD burned — 'and the people were as murmurers, evil in the ears of the … | 1 | 1 | 3 | 5 |
| gilead_taken_by_machir | act | Gilead taken by the sons of Machir — 'and the sons of Machir son of Manasseh went to Gile… | 1 | 1 | 2 | 5 |
| glory_filled | act | the glory filled — the cloud covers the tent of meeting and the glory of the LORD fills t… | 1 | 1 | 1 | 5 |
| grace_commanded | statute | the grace after the meal commanded — 'FOR THE LORD YOUR GOD BRINGS YOU TO A GOOD LAND, a … | 1 | 1 | 8 | 5 |
| hanging_commanded | speech | the hanging commanded — 'and the LORD said to Moses: take all the heads of the people and… | 1 | 1 | 1 | 5 |
| head_anointed | act | the head anointed — the anointing oil poured on Aaron's head to sanctify him | 1 | 2 | 3 | 5 |
| horeb_departure_commanded | speech | the departure from Horeb commanded — 'the LORD our God spoke to us in Horeb, saying: you … | 1 | 1 | 3 | 5 |
| journeyed_oboth_to_arnon | act | the stations from Oboth to the Arnon — 'and the children of Israel journeyed and camped a… | 1 | 1 | 4 | 5 |
| judgment_brought_near | act | the judgment brought near — THE HALT'S THIRD FORM: 'and Moses brought their judgment near… | 1 | 1 | 1 | 5 |
| land_division_commanded | speech | the land's division commanded — 'and the LORD spoke to Moses, saying: to these the land s… | 1 | 1 | 5 | 5 |
| levite_cities_commanded | speech | the Levite cities commanded — 'and the LORD spoke to Moses in the plains of Moab by the J… | 1 | 1 | 8 | 5 |
| levites_counted | act | the Levites counted — 'and Moses counted them by the mouth of the LORD, as he was command… | 1 | 2 | 2 | 5 |
| levites_counted_second | act | the Levites counted the second time — 'and these are the counted of the Levites by their … | 1 | 1 | 6 | 5 |
| messengers_sent_to_sihon | speech | messengers sent to Sihon — 'and Israel sent messengers to Sihon king of the Amorite sayin… | 1 | 1 | 2 | 5 |
| moses_wroth_at_the_officers | speech | Moses wroth with the officers of the host — 'and Moses and Eleazar the priest and all the… | 1 | 1 | 6 | 5 |
| mouth_appointed | speech | a mouth appointed — 'is there not Aaron your brother the Levite' (4:14), 'and he shall be… | 1 | 1 | 2 | 5 |
| offerings_calendar_commanded | speech | the offerings calendar commanded — ONE speech, 28:1 to 29:39 (the register's one verb; 30… | 1 | 1 | 70 | 5 |
| og_came_out_and_fear_not | speech | Og came out and 'fear not' — 'and they turned and went up by the way of Bashan; and Og ki… | 1 | 1 | 2 | 5 |
| og_smitten | act | Og smitten — 'and they smote him and his sons and all his people until no survivor was le… | 1 | 1 | 1 | 5 |
| ogs_cities_devoted | act | Og's cities devoted — 'and we utterly destroyed them, as we did to Sihon king of Heshbon,… | 1 | 1 | 2 | 5 |
| outraged | act | outraged — 'and the sons of Jacob came from the field when they heard, and the men were g… | 1 | 1 | 1 | 5 |
| pardoned_and_decreed | speech | pardoned, and the decree's rider — 'and the LORD said: I have pardoned according to your … | 1 | 1 | 4 | 5 |
| quail_and_plague | act | the quail and the plague — 'and a wind went out from the LORD and brought quail from the … | 1 | 1 | 5 | 5 |
| ram_miluim | act | the installation ram — the second ram brought near, its blood on the right ear, thumb and… | 1 | 1 | 3 | 5 |
| rolls_compared | act | the two rolls compared — 'these are the counted by Moses and Eleazar the priest, who coun… | 1 | 1 | 3 | 5 |
| second_census_commanded | speech | the second census commanded — 'and it was after the plague; and the LORD said to Moses an… | 1 | 1 | 4 | 5 |
| sihon_came_out_and_fought | act | Sihon came out and fought — 'and Sihon did not let Israel pass through his border, and Si… | 1 | 1 | 1 | 5 |
| sihon_war_commanded | speech | the war on Sihon commanded — 'rise up, take your journey, and pass over the valley of Arn… | 1 | 1 | 3 | 5 |
| sihons_cities_devoted | act | Sihon's cities devoted — 'and we took all his cities at that time, and utterly destroyed … | 1 | 1 | 2 | 5 |
| slave_bought | act | a slave bought — 'and Joseph was brought down to Egypt; and Potiphar, Pharaoh\'s officer,… | 1 | 1 | 1 | 5 |
| straw_withheld | speech | straw withheld — 'you shall no longer give the people straw' (5:7), told to the people by… | 1 | 1 | 2 | 5 |
| testimony_placed | act | the testimony placed — the tablets put into the ark, the staves set, the cover laid on ab… | 1 | 1 | 1 | 5 |
| testing_barred | statute | testing barred — 'YOU SHALL NOT TEST THE LORD YOUR GOD, AS YOU TESTED HIM AT MASSAH; you … | 1 | 1 | 10 | 5 |
| tribes_approached | act | the tribes' heads drew near — THE SECOND PLEA on the same case: 'and the heads of the fat… | 1 | 1 | 2 | 5 |
| turn_northward_commanded | speech | the turn northward commanded — 'and the LORD spoke to me, saying: you have compassed this… | 1 | 1 | 6 | 5 |
| villages_taken_by_jair | act | the villages taken by Jair — 'and Jair son of Manasseh went and took their villages, and … | 1 | 1 | 1 | 5 |
| zered_crossing_commanded | speech | the crossing of the Zered commanded — 'now rise up and get you over the brook Zered; and … | 1 | 1 | 1 | 5 |
| all_given | act | all given — 'and Abraham gave all that he had to Isaac' | 1 | 1 | 1 | 4 |
| altar_commanded | speech | an altar commanded — 'and God said to Jacob: arise, go up to Bethel and dwell there, and … | 1 | 1 | 1 | 4 |
| angels_met | act | angels met — 'and Jacob went on his way, and the angels of God met him' (32:2) | 1 | 1 | 1 | 4 |
| answered_back | speech | answered back — 'and they said: should he treat our sister like a whore?' (34:31) | 1 | 1 | 1 | 4 |
| answered_the_king | speech | answered the king — 'because I said: surely there is no fear of God in this place, and th… | 1 | 1 | 2 | 4 |
| appeared_in_the_bush | act | appeared in the bush — 'and the angel of the LORD appeared to him in a flame of fire from… | 1 | 1 | 1 | 4 |
| arad_fought_and_took_captives | act | Arad fought and took captives — 'and the Canaanite, the king of Arad, who dwelt in the Ne… | 1 | 1 | 1 | 4 |
| awoke_and_feared | act | awoke and feared — 'and Jacob awoke from his sleep and said: surely the LORD is in this p… | 1 | 1 | 2 | 4 |
| bags_searched | act | the bags searched — 'and they hurried, and each man lowered his bag to the earth, and eac… | 1 | 1 | 1 | 4 |
| balaam_and_balak_parted | act | Balaam and Balak parted — 'and Balaam rose and went and returned to his place, and Balak … | 1 | 1 | 1 | 4 |
| balak_sent_for_balaam | speech | Balak sent for Balaam — 'and he sent messengers to Balaam son of Beor, to Pethor which is… | 1 | 1 | 2 | 4 |
| bereaved_cried | speech | bereaved cried — 'and Jacob their father said to them: me you have bereaved: Joseph is no… | 1 | 1 | 1 | 4 |
| birthright_sold | act | the birthright sold — 'and he sold his birthright to Jacob' | 1 | 1 | 1 | 4 |
| blessed_after_the_death | act | blessed after the death — 'and it was after the death of Abraham that God blessed Isaac h… | 1 | 1 | 1 | 4 |
| blotting_sworn | speech | the blotting sworn — 'write this a memorial in the book ... for I will surely blot out th… | 1 | 1 | 2 | 4 |
| bones_taken | act | the bones taken — 'and Moses took the bones of Joseph with him, for he had surely sworn t… | 1 | 2 | 1 | 4 |
| born_twins | act | twins born — the hand put out first and the brother out first: the firstborn by the head … | 1 | 1 | 2 | 4 |
| boundary_sworn | speech | the boundary sworn — 'and Laban said to Jacob: behold this heap and behold the pillar whi… | 1 | 1 | 2 | 4 |
| bread_set | act | bread set — 'and he washed his face and went out, and restrained himself, and said: set b… | 1 | 1 | 2 | 4 |
| broke_out | act | broke out — 'and the man broke out exceedingly, exceedingly, and he had many flocks and m… | 1 | 1 | 1 | 4 |
| brothers_recognized | act | the brothers recognized — 'and Joseph saw his brothers and recognized them, and made hims… | 1 | 1 | 2 | 4 |
| brought_back | act | brought back — 'and he brought back all the goods, and also Lot his brother and his goods… | 1 | 1 | 1 | 4 |
| cakes_ordered | speech | the cakes ordered — 'and Abraham hastened into the tent to Sarah and said: hurry, three m… | 1 | 1 | 1 | 4 |
| calf_destroyed | act | the calf destroyed in four verbs — 'and he took the calf which they had made and burned i… | 1 | 1 | 1 | 4 |
| calf_prepared | act | the calf prepared — 'and Abraham ran to the herd and took a calf tender and good and gave… | 1 | 1 | 1 | 4 |
| came_to_speak | act | came to speak — 'and Hamor, the father of Shechem, went out to Jacob, to speak with him' … | 1 | 1 | 1 | 4 |
| camp_explained | speech | the camp explained — 'what to you is all this camp which I met? and he said: to find grac… | 1 | 1 | 1 | 4 |
| canaanites_devoted_hormah_named | act | the Canaanites devoted and Hormah named — 'and the LORD heard the voice of Israel and gav… | 1 | 1 | 1 | 4 |
| caravan_planned | speech | the caravan planned — 'if so, then, this do: take of the land\'s best fruits in your vess… | 1 | 1 | 2 | 4 |
| caravan_seen | act | a caravan seen — 'and they sat down to eat bread; and they lifted their eyes and saw, beh… | 1 | 1 | 1 | 4 |
| cast_into_the_pit | act | cast into the pit — 'and they took him and threw him into the pit; and the pit was empty,… | 1 | 1 | 1 | 4 |
| census_listed | act | a census listed — 'and these are the names of the sons of Israel who came to Egypt, Jacob… | 1 | 1 | 7 | 4 |
| children_declared | speech | the children declared — 'and he said: who are these to you? and he said: the children wit… | 1 | 1 | 1 | 4 |
| cities_built_east | act | the cities built — 'and the sons of Gad built Dibon and Ataroth and Aroer, and Atroth sho… | 1 | 1 | 5 | 4 |
| city_plundered | act | the city plundered — 'the sons of Jacob came upon the slain and plundered the city' (34:2… | 1 | 1 | 1 | 4 |
| city_spared | speech | the city spared — 'behold, I have accepted you in this thing also, not to overthrow the c… | 1 | 1 | 2 | 4 |
| city_struck | act | the city struck — 'and it was on the third day, when they were in pain, that two of Jacob… | 1 | 1 | 2 | 4 |
| coat_made | act | a coat made — 'and he made him a coat of stripes' (37:3) | 1 | 1 | 1 | 4 |
| come_to_me_commanded | speech | come to me commanded — 'say to your brothers: this do: load your beasts, and go, come to … | 1 | 1 | 1 | 4 |
| command_relayed | speech | the command relayed — THE SECOND OUTPUT ON THE SAME CASE, the output's FOURTH FRAME FORM:… | 1 | 1 | 2 | 4 |
| confined | speech | confined — 'from the door of the tent of meeting you shall not go out seven days': the se… | 1 | 1 | 1 | 4 |
| confounded_and_scattered | act | confounded and scattered — 'come, let us go down and there confound their language' (11:7… | 1 | 1 | 3 | 4 |
| conspired | act | conspired — 'and they saw him from afar, and before he drew near to them, they conspired … | 1 | 1 | 1 | 4 |
| cried_out | act | cried out — 'when Esau heard his father's words he cried a great and very bitter cry, and… | 1 | 1 | 1 | 4 |
| cry_went_up | act | the cry went up — 'and the sons of Israel groaned from the labor and cried out, and their… | 1 | 1 | 2 | 4 |
| curse_taken_on | speech | the curse taken on — 'and his mother said to him: upon me be your curse, my son; only lis… | 1 | 1 | 1 | 4 |
| custom_stated | speech | the custom stated — 'and Laban said: it is not done so in our place, to give the younger … | 1 | 1 | 1 | 4 |
| days_asked | speech | the days asked — 'and Pharaoh said to Jacob: how many are the days of the years of your l… | 1 | 1 | 2 | 4 |
| death_oath_sworn | speech | the death oath sworn — 'with whomever you find your gods — he shall not live; before our … | 1 | 1 | 2 | 4 |
| deceit_answered | speech | answered with deceit — 'and the sons of Jacob answered Shechem and Hamor his father with … | 1 | 1 | 1 | 4 |
| decree_of_the_sojourn | speech | the decree of four hundred years — 'know surely that your seed shall be a stranger in a l… | 1 | 1 | 4 | 4 |
| descent_barred | speech | the descent barred — 'and the LORD appeared to him and said: do not go down to Egypt; dwe… | 1 | 1 | 1 | 4 |
| descent_urged | speech | the descent urged — 'hurry, and go up to my father, and say to him: thus says your son Jo… | 1 | 1 | 2 | 4 |
| disguised | act | disguised — 'and Rebekah took the garments of Esau her elder son, the precious ones that … | 1 | 1 | 2 | 4 |
| divination_confessed | speech | the divination confessed — 'and Laban said to him: if now I have found favor in your eyes… | 1 | 1 | 1 | 4 |
| dwelt_in_the_cave | act | dwelt in the cave — 'and Lot went up from Zoar and dwelt in the hills, and his two daught… | 1 | 1 | 1 | 4 |
| edom_refused | speech | Edom refused — 'and Edom said to him: you shall not pass through me, lest I come out agai… | 1 | 1 | 1 | 4 |
| encamped_in_the_plains_of_moab | act | encamped in the plains of Moab — 'and the children of Israel journeyed and camped in the … | 1 | 1 | 1 | 4 |
| entered_the_ark | act | entered the ark — 'and Noah came, and his sons and his wife and his sons' wives with him,… | 1 | 1 | 3 | 4 |
| esau_saw | act | Esau saw — 'and Esau saw that Isaac had blessed Jacob and sent him to Paddan aram to take… | 1 | 1 | 2 | 4 |
| esau_seen | act | Esau seen — 'and Jacob lifted his eyes and saw, and behold, Esau was coming, and with him… | 1 | 1 | 1 | 4 |
| escape_commanded | speech | the escape commanded — 'and it was, when they had brought them outside, that he said: esc… | 1 | 1 | 1 | 4 |
| escorted | act | escorted — 'and the men rose up from there and looked out toward Sodom, and Abraham went … | 1 | 1 | 1 | 4 |
| evacuation_commanded | speech | the evacuation commanded — 'whoever you have here — son in law, your sons, your daughters… | 1 | 1 | 2 | 4 |
| eyes_dimmed | act | the eyes dimmed — 'and it was, when Isaac was old, that his eyes were dim from seeing; an… | 1 | 1 | 1 | 4 |
| feared_greatly | act | feared greatly — 'and Jacob feared greatly and was distressed, and he divided the people … | 1 | 1 | 1 | 4 |
| felt | act | felt — 'draw near, please, that I may feel you, my son: are you this my son Esau or not? … | 1 | 1 | 3 | 4 |
| first_parable_taken_up | speech | the first parable taken up — 'and he took up his parable and said: from Aram Balak led me… | 1 | 1 | 4 | 4 |
| flock_watered | act | the flock watered — 'and watered the sheep of Laban his mother's brother' | 1 | 1 | 1 | 4 |
| flood_came | act | the flood came — 'on this day all the fountains of the great deep were split, and the win… | 1 | 1 | 2 | 4 |
| food_gathered | act | the food gathered — 'and the land produced in the seven years of plenty by handfuls' (41:… | 1 | 1 | 2 | 4 |
| forgave | speech | forgave — 'and Joseph said to them: fear not, for am I in God\'s place?' (50:19), 'you me… | 1 | 1 | 2 | 4 |
| garment_seized | act | the garment seized — 'and she seized him by his garment ... and he left his garment in he… | 1 | 1 | 2 | 4 |
| gate_addressed | speech | the gate addressed — 'and Hamor and Shechem his son came to the gate of their city, and s… | 1 | 1 | 1 | 4 |
| gathered_wood_on_the_sabbath | act | gathered wood on the Sabbath — THE CASE'S ACT: 'and the children of Israel were in the wi… | 1 | 2 | 2 | 4 |
| gift_prepared | act | a gift prepared — 'and he lodged there that night, and he took from what came to his hand… | 1 | 1 | 2 | 4 |
| gift_urged | speech | the gift urged — 'take, please, my blessing that was brought to you, for God has graced m… | 1 | 1 | 1 | 4 |
| god_heard | act | God heard — 'and God heard Leah, and she conceived and bore Jacob a fifth son' | 1 | 1 | 1 | 4 |
| god_went_up | act | God went up — 'and God went up from him, in the place where He had spoken with him' (35:1… | 1 | 1 | 1 | 4 |
| gods_hidden | act | the gods hidden — 'and they gave to Jacob all the foreign gods that were in their hand, a… | 1 | 1 | 1 | 4 |
| gods_judged_at_the_departure | act | the judgments on the gods recorded at the departure — 'and they journeyed from Rameses in… | 1 | 1 | 2 | 4 |
| goshen_granted | speech | Goshen granted — 'and Pharaoh said to Joseph, saying: your father and your brothers have … | 1 | 1 | 1 | 4 |
| grandsons_seen | act | the grandsons seen — 'and Joseph saw Ephraim\'s sons of the third generation; also the so… | 1 | 1 | 1 | 4 |
| grave_pillar_set | act | a grave pillar set — 'and Jacob set up a pillar upon her grave, it is the pillar of Rache… | 1 | 1 | 1 | 4 |
| grew_great | act | grew great — 'and the man grew great, and went on growing until he was very great; and he… | 1 | 1 | 1 | 4 |
| grew_up | act | grew up — 'and the lads grew, and Esau was a man who knew hunting, a man of the field; an… | 1 | 1 | 1 | 4 |
| handed | act | handed — the bride sent with her nurse and taken by the agent on the road (Ketubot 4:5's … | 1 | 1 | 2 | 4 |
| hard_birth | act | a hard birth — 'and Rachel gave birth, and her birthing was hard; and it was, in her hard… | 1 | 1 | 2 | 4 |
| heifer_statute_given | speech | the statute of the red heifer given — 'this is the statute of the Torah that the LORD com… | 1 | 1 | 22 | 4 |
| hidden | act | hidden — 'and she hid him three months' (the number parsed from the ink; Sotah 12a:18) | 1 | 1 | 1 | 4 |
| hunt_commanded | speech | the hunt commanded — 'behold now, I am old; I do not know the day of my death; and now, t… | 1 | 1 | 2 | 4 |
| identity_revealed | speech | the identity revealed — 'and Joseph said to his brothers: I am Joseph! is my father yet a… | 1 | 1 | 2 | 4 |
| israel_yoked_to_baal_peor | act | Israel yoked itself to Baal peor and the anger burned — 'and Israel yoked itself to Baal … | 1 | 1 | 1 | 4 |
| joshua_and_caleb_pleaded | speech | Joshua and Caleb pleaded — 'and Moses and Aaron fell on their faces before all the assemb… | 1 | 1 | 4 | 4 |
| journeyed_by_the_red_sea_way | act | the journey by the Red Sea way — 'and they journeyed from Mount Hor by the way of the Red… | 1 | 1 | 1 | 4 |
| journeyed_to_mount_hor | act | the journey to Mount Hor — 'and they journeyed from Kadesh, and the children of Israel, t… | 1 | 1 | 1 | 4 |
| judah_pleaded | speech | Judah pleaded — 'and Judah drew near to him and said: please, my lord, let your servant s… | 1 | 1 | 3 | 4 |
| kenath_taken_by_nobah | act | Kenath taken by Nobah — 'and Nobah went and took Kenath and its daughters, and called it … | 1 | 1 | 1 | 4 |
| kids_fetched | act | the kids fetched — 'and he went and took and brought to his mother, and his mother made d… | 1 | 1 | 1 | 4 |
| killed | act | killed — 'and it was, when they were in the field, that Cain rose up against Abel his bro… | 1 | 1 | 1 | 4 |
| kindness_extended | act | kindness extended — 'and the LORD was with Joseph, and extended kindness to him, and gave… | 1 | 1 | 1 | 4 |
| king_pleaded | speech | the king pleaded — 'Lord, will You slay even a righteous nation? did he not say to me: sh… | 1 | 1 | 2 | 4 |
| kings_and_balaam_slain | act | the kings of Midian and Balaam slain — 'and the kings of Midian they killed upon their sl… | 1 | 1 | 1 | 4 |
| land_requested | speech | the land requested — 'and the sons of Reuben and the sons of Gad had much cattle, very nu… | 1 | 1 | 5 | 4 |
| lay_with_the_concubine | act | lay with the concubine — 'and it was, while Israel dwelt in that land, that Reuben went a… | 1 | 1 | 1 | 4 |
| leave_asked | speech | leave asked — 'and Joseph spoke to the house of Pharaoh, saying: if now I have found favo… | 1 | 1 | 1 | 4 |
| led_out | act | led out — 'and the men seized his hand and his wife's hand and the hand of his two daught… | 1 | 1 | 1 | 4 |
| levirate_commanded | speech | the levirate commanded — the father's charge to the brother: go in to your brother's wife… | 1 | 1 | 1 | 4 |
| little_city_pleaded | speech | the little city pleaded — 'oh, not so, my lord; behold now, your servant has found favor … | 1 | 1 | 2 | 4 |
| livestock_taken_for_bread | act | livestock taken for bread — 'give your livestock, and I will give you for your livestock,… | 1 | 1 | 1 | 4 |
| lodged_at_the_place | act | lodged at the place — 'and he lit upon the place and lodged there, for the sun had set; a… | 1 | 1 | 2 | 4 |
| lodging_urged | act | lodging urged — 'and he urged them greatly, and they turned in to him and came into his h… | 1 | 1 | 1 | 4 |
| looked_back | act | looked back — 'and his wife looked back from behind him, and she became a pillar of salt' | 1 | 1 | 1 | 4 |
| lord_departed | act | the LORD departed — 'and the LORD went when He had finished speaking to Abraham, and Abra… | 1 | 1 | 1 | 4 |
| lot_chose | act | Lot chose — 'and Lot lifted up his eyes and saw all the plain of the Jordan, that it was … | 1 | 1 | 2 | 4 |
| maid_offered | speech | a maid offered — 'and she said: behold my maid Bilhah; go in to her, that she may bear on… | 1 | 1 | 2 | 4 |
| males_circumcised | act | the males circumcised — 'and all who went out of the gate of his city heeded Hamor and Sh… | 1 | 1 | 1 | 4 |
| mandrakes_traded | speech | the mandrakes traded — 'and Rachel said to Leah: give me, please, of your son's mandrakes… | 1 | 1 | 3 | 4 |
| matzot_baked | act | unleavened bread baked — 'and he made them a feast, and baked unleavened bread, and they … | 1 | 1 | 1 | 4 |
| meal_served | act | the meal served — 'and he took curd and milk and the calf which he had prepared and set i… | 1 | 1 | 1 | 4 |
| men_demanded | speech | the men demanded — 'and they called to Lot and said to him: where are the men who came to… | 1 | 1 | 1 | 4 |
| messengers_sent | act | messengers sent — 'and Jacob sent messengers before him to Esau his brother, to the land … | 1 | 1 | 2 | 4 |
| midian_army_mustered | act | the army mustered — Moses' relay 'arm yourselves men from among you for the army, and let… | 1 | 1 | 4 | 4 |
| midian_vengeance_commanded | speech | the vengeance commanded — 'and the LORD spoke to Moses saying: avenge the vengeance of th… | 1 | 1 | 2 | 4 |
| midian_warred | act | the war — 'and they warred against Midian AS THE LORD COMMANDED MOSES, and they killed ev… | 1 | 1 | 1 | 4 |
| miriam_stricken_and_shut_out | act | Miriam stricken and shut out seven days — 'and the cloud departed from over the tent, and… | 1 | 1 | 4 | 4 |
| mocked_by_sons_in_law | act | mocked by the sons in law — 'and Lot went out and spoke to his sons in law who were to ta… | 1 | 1 | 1 | 4 |
| moses_commanded_the_nine_and_a_half | speech | Moses' restatement to the nine and a half — 'and Moses commanded the children of Israel, … | 1 | 1 | 3 | 4 |
| moses_rebuked_the_tribes | speech | Moses' rebuke and the oath retold — 'shall your brothers go to war and you sit here? why … | 1 | 1 | 10 | 4 |
| name_asked | speech | the name asked — 'and Jacob asked and said: tell me, please, your name; and he said: why … | 1 | 1 | 1 | 4 |
| night_vision | speech | a night vision — 'and God said to Israel in the visions of the night, and He said: Jacob,… | 1 | 1 | 2 | 4 |
| oath_upheld | speech | the oath upheld — 'sojourn in this land, and I will be with you and bless you; for to you… | 1 | 1 | 3 | 4 |
| objected | speech | objected — 'behold, Esau my brother is a hairy man and I am a smooth man; perhaps my fath… | 1 | 1 | 2 | 4 |
| offended | act | offended — 'the cupbearer of the king of Egypt and the baker offended their lord, the kin… | 1 | 1 | 1 | 4 |
| offering_commanded | speech | the offering commanded — 'take now your son, your only one, whom you love, Isaac, and go … | 1 | 1 | 2 | 4 |
| officers_gold_brought | act | the officers' gold brought — 'and the officers who were over the thousands of the army, t… | 1 | 1 | 7 | 4 |
| oracle_given | speech | the oracle given — 'and the LORD said to her: two nations are in your womb, and two peopl… | 1 | 1 | 2 | 4 |
| outcry_declared | speech | the outcry declared — 'the cry of Sodom and Gomorrah is great, and their sin is very heav… | 1 | 1 | 2 | 4 |
| overflow_reported | speech | the overflow reported — the craftsmen's report 'the people bring much more than enough' (… | 1 | 1 | 1 | 4 |
| overtaken | act | overtaken — 'and Laban overtook Jacob; and Jacob had pitched his tent in the mountain, an… | 1 | 1 | 1 | 4 |
| overturned | act | overturned — 'and He overthrew those cities and all the plain and all the dwellers of the… | 1 | 1 | 1 | 4 |
| paran_reached | act | the people journeyed from Hazeroth to Paran — 'and afterward the people journeyed from Ha… | 1 | 1 | 2 | 4 |
| passover_kept | act | the Passover kept — 'and they kept the Passover in the first [month], on the fourteenth d… | 1 | 1 | 1 | 4 |
| people_moved | act | the people moved — 'and the people, he moved them to the cities, from one end of the bord… | 1 | 1 | 1 | 4 |
| people_sanctified | act | the people sanctified — 'sanctify them today and tomorrow' (19:10); 'and Moses went down … | 1 | 1 | 2 | 4 |
| pit_found_empty | act | the pit found empty — 'and Reuben returned to the pit, and behold, Joseph was not in the … | 1 | 1 | 1 | 4 |
| pleaded_for_the_righteous | speech | pleaded for the righteous — 'and Abraham drew near and said: will You indeed sweep away t… | 1 | 1 | 3 | 4 |
| pledge_of_sons_offered | speech | a pledge of sons offered — 'and Reuben said to his father, saying: my two sons you may ki… | 1 | 1 | 1 | 4 |
| plenty_ended | act | the plenty ended — 'and the seven years of plenty which was in the land of Egypt ended' (… | 1 | 1 | 1 | 4 |
| plot_spoken | speech | the plot spoken — 'behold, this master of dreams comes; and now come, let us kill him and… | 1 | 1 | 1 | 4 |
| portion_given | speech | a portion given — 'one portion above your brothers': the gift form of the extra share (Ba… | 1 | 1 | 1 | 4 |
| portions_lifted | act | portions lifted — 'and he lifted portions from before his face to them; and Benjamin\'s p… | 1 | 1 | 1 | 4 |
| pressed_at_the_door | act | pressed at the door — 'and they said: stand back; this one came to sojourn and he will su… | 1 | 1 | 1 | 4 |
| prey_counted | act | the prey counted — 'and Moses and Eleazar the priest did AS THE LORD COMMANDED MOSES' (31… | 1 | 1 | 5 | 4 |
| prey_division_commanded | speech | the division of the prey commanded — 'and the LORD said to Moses, saying: take the sum of… | 1 | 1 | 6 | 4 |
| priests_exempted | act | the priests exempted — 'only the ground of the priests he did not buy, for the priests ha… | 1 | 1 | 1 | 4 |
| princes_counted | act | the princes counted — 'these are the sons of Ishmael and these are their names by their v… | 1 | 1 | 1 | 4 |
| promised_at_bethel | speech | promised at Bethel — 'and behold, the LORD stood over him and said: I am the LORD, the Go… | 1 | 1 | 4 | 4 |
| providence_declared | speech | providence declared — 'do not be grieved ... for God sent me before you for the preservat… | 1 | 1 | 2 | 4 |
| pulled_in | act | pulled in — 'and the men put out their hand and brought Lot in to them into the house, an… | 1 | 1 | 1 | 4 |
| purge_commanded | speech | a purge commanded — 'and Jacob said to his house and to all who were with him: remove the… | 1 | 1 | 1 | 4 |
| ram_seen | act | the ram seen — 'and Abraham lifted his eyes and saw, and behold, a ram behind, caught in … | 1 | 1 | 1 | 4 |
| rash_sentence_offered | speech | a rash sentence offered — 'with whomever of your servants it be found, let him die, and w… | 1 | 1 | 1 | 4 |
| recognized | act | recognized — the pledge's tokens identified and the accused acquitted by the accuser's ow… | 1 | 1 | 1 | 4 |
| reigned | act | reigned — 'and Bela son of Beor reigned in Edom, and the name of his city was Dinhabah' (… | 1 | 1 | 1 | 4 |
| rock_struck_twice | act | the rock struck twice — 'and Moses and Aaron assembled the assembly before the rock, and … | 1 | 1 | 2 | 4 |
| rose_early_and_went | act | rose early and went — 'and Abraham rose early in the morning and saddled his donkey and t… | 1 | 1 | 1 | 4 |
| rose_to_the_place | act | rose early to the place — 'and Abraham rose early in the morning to the place where he ha… | 1 | 1 | 2 | 4 |
| ruling_given | speech | the ruling given — 'and he said: far be it from me to do this; the man in whose hand the … | 1 | 1 | 1 | 4 |
| ruling_softened | speech | the ruling softened — 'and he said: now also, according to your words, so be it: with who… | 1 | 1 | 1 | 4 |
| second_year_came | act | the second year came — 'and that year ended, and they came to him the second year and sai… | 1 | 1 | 1 | 4 |
| seized_and_violated | act | seized and violated — 'and Shechem son of Hamor the Hivite, prince of the land, saw her, … | 1 | 1 | 1 | 4 |
| send_out_commanded | speech | the unclean sent out — the command: 'command the children of Israel that they send out of… | 1 | 1 | 2 | 4 |
| sent_to_paddan_aram | act | sent to Paddan aram — 'and Isaac called Jacob and blessed him, and commanded him and said… | 1 | 1 | 2 | 4 |
| servants_told | act | the servants told — 'and Abimelech rose early in the morning and called all his servants … | 1 | 1 | 1 | 4 |
| servitude_accepted | speech | servitude accepted — 'and they said: you have kept us alive; let us find favor in the eye… | 1 | 1 | 1 | 4 |
| settled | act | settled — 'and Joseph settled his father and his brothers, and gave them a holding in the… | 1 | 1 | 1 | 4 |
| signs_shown | act | the signs shown — the staff cast down (4:3), the hand in the bosom (4:6), the water to bl… | 1 | 1 | 3 | 4 |
| silver_gathered | act | the silver gathered — 'and Joseph gleaned all the silver found in the land of Egypt and i… | 1 | 1 | 1 | 4 |
| silver_returned | act | the silver returned — 'and Joseph commanded, and they filled their vessels with grain, an… | 1 | 1 | 1 | 4 |
| smitten_to_hormah | act | smitten to Hormah — 'and the Amalekite and the Canaanite who dwelt in that mountain came … | 1 | 1 | 1 | 4 |
| sodom_wicked | act | Sodom wicked — the narrator's verdict clause, the Mishnah's own proof text (Sanhedrin 10:… | 1 | 1 | 1 | 4 |
| son_promised | speech | a son promised — 'I will surely return to you at this living season, and behold, a son fo… | 1 | 1 | 2 | 4 |
| sons_counted | act | the sons counted — 'and the sons of Jacob were twelve' (35:22): Leah's six, Rachel's two,… | 1 | 1 | 2 | 4 |
| soul_cleaved | act | the soul cleaved — 'and his soul cleaved to Dinah, daughter of Jacob, and he loved the gi… | 1 | 1 | 1 | 4 |
| spies_sent | act | the spies sent — 'and Moses sent them from the wilderness of Paran by the mouth of the LO… | 1 | 1 | 2 | 4 |
| stone_rolled | act | the stone rolled — 'and it was, when Jacob saw Rachel the daughter of Laban his mother's … | 1 | 1 | 1 | 4 |
| stood_before_pharaoh | act | stood before Pharaoh — 'and Joseph brought Jacob his father, and stood him before Pharaoh… | 1 | 1 | 1 | 4 |
| stripped | act | stripped — 'and it was, when Joseph came to his brothers, that they stripped Joseph of hi… | 1 | 1 | 1 | 4 |
| struck_blind | act | struck with blindness — 'and the men at the door of the house they struck with blindness,… | 1 | 1 | 1 | 4 |
| sun_rose | act | the sun rose — 'and the sun rose upon him as he passed Penuel, and he limped on his thigh… | 1 | 1 | 1 | 4 |
| supplanted_charged | speech | supplanted charged — 'and he said: your brother came with deceit and has taken your bless… | 1 | 1 | 3 | 4 |
| surety_offered | speech | surety offered — 'and Judah said to Israel his father: send the lad with me, and we will … | 1 | 1 | 1 | 4 |
| tent_pitched | act | the tent pitched — 'and he built an altar there and called on the name of the LORD, and p… | 1 | 1 | 1 | 4 |
| tent_pitched_outside | act | the tent pitched outside the camp — 'and Moses took the tent and pitched it for himself o… | 1 | 1 | 2 | 4 |
| tithe_of_the_tithe_commanded | speech | the tithe of the tithe commanded — 'and the LORD spoke to Moses saying: and to the Levite… | 1 | 1 | 8 | 4 |
| told_joseph_lives | speech | told Joseph lives — 'and they told him, saying: Joseph still lives! and that he rules ove… | 1 | 1 | 1 | 4 |
| tribes_accepted_the_condition | speech | the acceptance — 'and the sons of Gad and the sons of Reuben spoke to Moses, saying: your… | 1 | 1 | 3 | 4 |
| tribes_answered_so_will_we_do | speech | the answer — 'and the sons of Gad and the sons of Reuben answered, saying: that which the… | 1 | 1 | 2 | 4 |
| tribes_offered_to_arm | speech | the offer — 'and they drew near to him and said: folds for our cattle we will build here,… | 1 | 1 | 4 | 4 |
| tribute_given | act | the warriors' portion and the tribute given — 'and the half, the portion of those who wen… | 1 | 1 | 6 | 4 |
| unclean_sent_out | act | the unclean sent out — the run: 'and the children of Israel did so, and sent them out, ou… | 1 | 1 | 1 | 4 |
| vessels_statute_spoken | speech | Eleazar's statute of the vessels — 'and Eleazar the priest said to the men of war who wen… | 1 | 1 | 4 | 4 |
| visited | act | visited — 'and Abimelech went to him from Gerar, with Ahuzzath his friend and Phicol the … | 1 | 1 | 2 | 4 |
| voice_heard | act | the voice heard — 'and the voice was heard in Pharaoh\'s house, saying: Joseph\'s brother… | 1 | 1 | 1 | 4 |
| wagons_seen | act | the wagons seen — 'and they spoke to him all the words of Joseph which he had spoken to t… | 1 | 1 | 1 | 4 |
| walk_commanded | speech | walking commanded — 'walk before Me and be whole': the wholeness owed, closed at the circ… | 1 | 1 | 1 | 4 |
| warriors_purification_commanded | speech | the warriors' purification commanded — 'and you, encamp outside the camp seven days; whoe… | 1 | 1 | 2 | 4 |
| wealth_promised | speech | the wealth promised — 'you shall not go empty' (3:21), 'let them ask each man of his neig… | 1 | 1 | 3 | 4 |
| week_demanded | speech | the week demanded — 'fulfill the week of this one, and we will give you this one too, for… | 1 | 1 | 1 | 4 |
| week_fulfilled | act | the week fulfilled — 'and Jacob did so and fulfilled her week; and he gave him Rachel his… | 1 | 1 | 1 | 4 |
| well_seen | act | the well seen — 'and he looked, and behold, a well in the field, and behold, three flocks… | 1 | 1 | 2 | 4 |
| went_out_over_egypt | act | went out over Egypt — 'and Joseph went out from before Pharaoh, and passed through all th… | 1 | 1 | 1 | 4 |
| went_out_to_see | act | went out to see — 'and Dinah, the daughter of Leah, whom she had borne to Jacob, went out… | 1 | 1 | 1 | 4 |
| widow_sent | speech | the widow sent to wait — 'sit as a widow in your father's house until Shelah grows': the … | 1 | 1 | 1 | 4 |
| wife_asked | speech | a wife asked — 'and Shechem said to Hamor his father, saying: take me this girl as a wife… | 1 | 1 | 1 | 4 |
| withdrew | act | withdrew — 'and Esau took his wives and his sons and his daughters and all the souls of h… | 1 | 1 | 2 | 4 |
| wives_answered | speech | the wives answered — 'and Rachel and Leah answered and said to him: have we still a porti… | 1 | 1 | 2 | 4 |
| wives_summoned | act | the wives summoned — 'and Jacob sent and called Rachel and Leah to the field, to his floc… | 1 | 1 | 1 | 4 |
| words_told | act | the words told — 'and the words of Esau her elder son were told to Rebekah; and she sent … | 1 | 1 | 1 | 4 |
| wrestled | act | wrestled — 'and Jacob was left alone, and a man wrestled with him until the rising of the… | 1 | 1 | 2 | 4 |
| youths_offered | act | the youths offered — 'and he sent the youths of the children of Israel, and they offered … | 1 | 1 | 1 | 4 |
| aaron_brought_up_mount_hor | act | Aaron brought up Mount Hor — 'take Aaron and Eleazar his son and bring them up Mount Hor;… | 1 | 1 | 3 | 3 |
| aarons_gathering_decreed | speech | Aaron's gathering decreed — 'and the LORD said to Moses and to Aaron at Mount Hor at the … | 1 | 1 | 2 | 3 |
| aarons_staff_kept | act | Aaron's staff kept — 'and the LORD said to Moses: return Aaron's staff before the testimo… | 1 | 1 | 2 | 3 |
| adopted | speech | adopted — the grandsons made sons ('like Reuben and Simeon they shall be mine'), later so… | 1 | 1 | 1 | 3 |
| angel_found | act | the angel found her — 'and the angel of the LORD found her by a spring of water in the wi… | 1 | 1 | 2 | 3 |
| angel_stood_as_adversary | act | the angel stood as an adversary — 'and God's anger burned because he was going, and the a… | 1 | 1 | 1 | 3 |
| ark_commanded | speech | the ark commanded — 'make yourself an ark of gopher wood' (6:14); the blueprint (6:15-16)… | 1 | 1 | 4 | 3 |
| ark_journeyed | act | the ark journeyed before them — 'and they journeyed from the mountain of the LORD three d… | 1 | 1 | 3 | 3 |
| ark_made | act | the ark made — 'and Noah did according to all that God commanded him, so he did' | 1 | 1 | 1 | 3 |
| ass_saw_the_angel_thrice | act | the she ass saw the angel three times and was struck three times — 'and the she ass saw t… | 1 | 1 | 5 | 3 |
| ate_of_the_tree | act | ate of the tree — 'and she took of its fruit and ate, and gave also to her husband with h… | 1 | 1 | 1 | 3 |
| awoke_and_knew | act | awoke and knew — 'and Noah awoke from his wine, and knew what his youngest son had done t… | 1 | 1 | 1 | 3 |
| balaam_answered_house_of_silver | speech | Balaam answered: his house full of silver and gold — 'and Balaam answered and said to Bal… | 1 | 1 | 2 | 3 |
| balaam_brought_to_bamoth_baal | act | Balaam brought up to Bamoth baal — 'and it was in the morning, and Balak took Balaam and … | 1 | 1 | 1 | 3 |
| balaam_confessed_and_sent_on | speech | Balaam confessed and was sent on — 'and Balaam said to the angel of the LORD: I have sinn… | 1 | 1 | 2 | 3 |
| balaam_counselled_balak | speech | Balaam answered and counselled Balak — 'and Balaam said to Balak: did I not speak also to… | 1 | 1 | 3 | 3 |
| balaam_refused_the_first | speech | Balaam refused the first embassy — 'and Balaam rose in the morning and said to Balak's pr… | 1 | 1 | 2 | 3 |
| balaam_saddled_and_went | act | Balaam saddled and went — 'and Balaam rose in the morning and saddled his she ass and wen… | 1 | 1 | 1 | 3 |
| balaams_eyes_uncovered | act | the LORD uncovered Balaam's eyes — 'and the LORD uncovered Balaam's eyes and he saw the a… | 1 | 1 | 3 | 3 |
| balak_clapped_and_dismissed | act | Balak's anger: he clapped his hands and dismissed Balaam — 'and Balak's anger burned agai… | 1 | 1 | 2 | 3 |
| balak_met_balaam_at_arnon | act | Balak met Balaam at the Arnon — 'and Balak heard that Balaam had come, and he went out to… | 1 | 1 | 5 | 3 |
| balak_protested_first | speech | Balak protested the first time — 'and Balak said to Balaam: what have you done to me? to … | 1 | 1 | 2 | 3 |
| balak_protested_second | speech | Balak protested the second time — 'and Balak said to Balaam: neither curse him at all nor… | 1 | 1 | 2 | 3 |
| balak_sent_again | speech | Balak sent again — 'and Balak sent yet again princes, more and weightier than these; and … | 1 | 1 | 3 | 3 |
| blasphemed_the_name | act | the Name blasphemed — the chapter's own case AS THE NARRATIVE ACT: 'and the son of the Is… | 1 | 1 | 1 | 3 |
| blessed_shem_and_japheth | speech | Shem and Japheth blessed — 'blessed be the LORD, the God of Shem; and let Canaan be a sla… | 1 | 1 | 2 | 3 |
| blessing_lifted | act | the blessing lifted — Aaron lifts his hands toward the people and blesses them; Moses and… | 1 | 1 | 1 | 3 |
| boarding_commanded | speech | the boarding commanded — 'and the LORD said to Noah: come, you and all your house, into t… | 1 | 1 | 3 | 3 |
| book_of_the_wars_cited | speech | the Book of the Wars cited — 'therefore it is said in the Book of the Wars of the LORD: V… | 1 | 1 | 2 | 3 |
| bounds_set | act | the bounds set — 'and you shall set bounds for the people round about' (19:12); 'set boun… | 1 | 1 | 2 | 3 |
| bread_and_wine_brought | act | bread and wine brought — 'and Melchizedek king of Salem brought out bread and wine; and h… | 1 | 1 | 3 | 3 |
| bull_offered | act | the bull offered — the sin offering bull slaughtered, its blood on the altar's horns with… | 1 | 1 | 3 | 3 |
| caleb_hushed_the_people | speech | Caleb hushed the people — 'and Caleb hushed the people toward Moses and said: we shall su… | 1 | 1 | 1 | 3 |
| call_given | speech | the call given — 'and the LORD said to Abram: go you from your land and from your birthpl… | 1 | 1 | 3 | 3 |
| camp_arrayed | act | the camp arrayed — THE RUN of chapter 2 in one verse: 'and the children of Israel did acc… | 1 | 1 | 1 | 3 |
| camp_commanded | speech | the camp commanded — 'each man by his banner with the signs of their fathers' house shall… | 1 | 1 | 2 | 3 |
| ceased_and_blessed | act | ceased and blessed — God ceases on the seventh day and blesses and sanctifies it | 1 | 1 | 2 | 3 |
| censers_beaten_into_plates | act | the censers beaten into plates — 'and the LORD spoke to Moses saying: say to Eleazar son … | 1 | 1 | 5 | 3 |
| censers_commanded | speech | the censers commanded — 'and Moses said to Korach: you and all your congregation, be befo… | 1 | 1 | 2 | 3 |
| censers_offered_at_the_tent | act | the censers offered at the tent — 'and they took each his censer and put fire on them and… | 1 | 1 | 2 | 3 |
| census_commanded | speech | the census commanded — THE SPEC of the first count: 'lift the head of all the congregatio… | 1 | 1 | 2 | 3 |
| circumcision_commanded | speech | circumcision commanded — 'every male among you shall be circumcised... at eight days old'… | 1 | 1 | 2 | 3 |
| commissioned | speech | commissioned — the principal's charge to his agent with the hand under the thigh and the … | 1 | 1 | 3 | 3 |
| conceived_and_despised | act | conceived, and the mistress despised — 'and he went in to Hagar, and she conceived; and w… | 1 | 1 | 1 | 3 |
| congregation_despaired | speech | the congregation despaired — 'and the children of Israel said to Moses saying: behold, we… | 1 | 1 | 2 | 3 |
| congregation_murmured_you_killed | act | the congregation murmured 'you have killed' — 'and all the congregation of the children o… | 1 | 1 | 2 | 3 |
| congregation_strove_for_water | speech | the congregation strove for water — 'and there was no water for the congregation, and the… | 1 | 1 | 4 | 3 |
| congregation_withdrew | act | the congregation withdrew — 'and Moses rose and went to Dathan and Abiram, and the elders… | 1 | 1 | 3 | 3 |
| consented | speech | consented — the family's 'take and go' and the girl's own 'I will go' (her mouth asked, 2… | 1 | 1 | 2 | 3 |
| copper_serpent_made | act | the copper serpent made — 'and Moses made a serpent of copper and set it on the pole; and… | 1 | 1 | 1 | 3 |
| could_not_enter | act | Moses could not enter — the cloud dwelling on the tent bars him | 1 | 1 | 1 | 3 |
| covenant_cut_at_sinai | speech | the covenant cut at Sinai — 'and He said: behold I cut a covenant, before all your people… | 1 | 1 | 2 | 3 |
| covenant_cut_with_abram | act | the covenant cut with Abram — 'on that day the LORD cut a covenant with Abram saying: to … | 1 | 1 | 1 | 3 |
| covenant_of_peace_given | speech | the covenant of peace given — 'and the LORD spoke to Moses saying: Phinehas son of Eleaza… | 1 | 1 | 4 | 3 |
| cover_removed | act | the cover removed — 'and Noah removed the covering of the ark and looked, and behold, the… | 1 | 1 | 1 | 3 |
| covered_backward | act | covered backward — 'and Shem and Japheth took the garment and laid it on both their shoul… | 1 | 1 | 1 | 3 |
| creation_test_declared | speech | the new creation's test — 'and Moses said: by this you shall know that the LORD has sent … | 1 | 1 | 3 | 3 |
| cursed_canaan | speech | Canaan cursed — 'and he said: cursed be Canaan; a slave of slaves shall he be to his brot… | 1 | 1 | 1 | 3 |
| dathan_and_abiram_refused | speech | Dathan and Abiram refused — 'and Moses sent to call Dathan and Abiram sons of Eliab, and … | 1 | 1 | 3 | 3 |
| daughters_married | act | the daughters married — THE EXECUTION as a marriage: 'as the LORD commanded Moses, so did… | 1 | 1 | 2 | 3 |
| dealt_well | act | dealt well — 'and he dealt well with Abram for her sake, and he had sheep and oxen and he… | 1 | 1 | 1 | 3 |
| decree_of_the_reprieve | speech | the decree of a hundred and twenty years — 'and the LORD said: My spirit shall not abide … | 1 | 1 | 2 | 3 |
| decree_refused | act | the decree refused — 'and the midwives feared God and did not do as the king of Egypt spo… | 1 | 1 | 1 | 3 |
| dedication_order_commanded | speech | the dedication's order commanded — 'and the LORD said to Moses: one prince per day, one p… | 1 | 1 | 1 | 3 |
| did_all | act | did all — Aaron and his sons did all the things the LORD commanded by the hand of Moses: … | 1 | 1 | 1 | 3 |
| double_gathered | act | double gathered — 'and it was on the sixth day that they gathered double bread, two omers… | 1 | 1 | 1 | 3 |
| drawn_from_the_water | act | drawn from the water — the daughter of Pharaoh sent her maid and took the ark (2:5), and … | 1 | 1 | 2 | 3 |
| dressed | act | dressed — Aaron clothed in the tunic, the sash, the robe, the ephod, the breastplate with… | 1 | 1 | 1 | 3 |
| driven_from_court | act | driven from court — 'and he drove them out from before Pharaoh' | 1 | 1 | 1 | 3 |
| drunk_and_uncovered | act | drunk and uncovered — 'and he drank of the wine and became drunk, and he was uncovered wi… | 1 | 1 | 1 | 3 |
| edom_came_out_against | act | Edom came out against them — 'and he said: you shall not pass; and Edom came out against … | 1 | 1 | 2 | 3 |
| egyptian_struck | act | the Egyptian struck — 'and he struck the Egyptian and hid him in the sand' (the exam's ro… | 1 | 1 | 1 | 3 |
| elders_ascended | act | the elders ascended — 'come up to the LORD, you and Aaron, Nadab and Abihu, and seventy o… | 1 | 1 | 2 | 3 |
| elders_came_with_divinations | act | the elders came with divinations — 'and the elders of Moab and the elders of Midian went … | 1 | 1 | 2 | 3 |
| elders_commanded | speech | the seventy commanded, and flesh for a month — 'gather to Me seventy men of the elders of… | 1 | 1 | 4 | 3 |
| elders_prophesied | act | the seventy prophesied, and the two in the camp — 'and the LORD came down in the cloud an… | 1 | 1 | 4 | 3 |
| end_decreed | speech | the end decreed — 'and God said to Noah: the end of all flesh has come before Me, for the… | 1 | 1 | 1 | 3 |
| escapee_told | act | the escapee told — 'and the escapee came and told Abram the Hebrew; and he was dwelling b… | 1 | 1 | 1 | 3 |
| exit_commanded | speech | the exit commanded — 'and God spoke to Noah saying: go out from the ark, you and your wif… | 1 | 1 | 3 | 3 |
| exited_the_ark | act | exited the ark — 'and Noah went out, and his sons and his wife and his sons' wives with h… | 1 | 1 | 2 | 3 |
| face_barred | speech | the face barred — 'go from me; guard yourself, do not again see my face, for on the day y… | 1 | 1 | 1 | 3 |
| favor_found | act | favor found — 'but Noah found favor in the eyes of the LORD' | 1 | 1 | 1 | 3 |
| fear_set | speech | the fear set — 'the fear of you and the dread of you shall be on every beast': the grant … | 1 | 1 | 1 | 3 |
| fire_consumed_the_two_hundred_fifty | act | the fire on the two hundred and fifty — 'and fire went out from with the LORD and consume… | 1 | 1 | 1 | 3 |
| fire_descended | act | fire descended — fire comes out from before the LORD and consumes the burnt offering and … | 1 | 1 | 1 | 3 |
| firstborn_count_commanded | speech | the firstborn count commanded — 'and the LORD SAID to Moses: count every firstborn male o… | 1 | 1 | 1 | 3 |
| firstborn_counted | act | the firstborn counted — 'and Moses counted, as the LORD commanded him, every firstborn am… | 1 | 1 | 2 | 3 |
| firstborn_redeemed | act | the firstborn redeemed — 'and Moses took the redemption money from those who exceeded the… | 1 | 1 | 2 | 3 |
| flood_sworn_off | speech | the flood sworn off — the covenant established: no flood again to destroy the earth ('no … | 1 | 1 | 1 | 3 |
| formed_from_dust | act | formed from dust — 'and the LORD God formed the man of dust from the ground and breathed … | 1 | 1 | 1 | 3 |
| fourth_parable_taken_up | speech | the fourth parable taken up, and the small ones — 'and he took up his parable and said: t… | 1 | 1 | 10 | 3 |
| gershon_service_commanded | speech | the Gershonites' count and service commanded — 'lift the head of the sons of Gershon, the… | 1 | 1 | 1 | 3 |
| get_up_commanded | speech | the withdrawal commanded — 'and the LORD spoke to Moses saying: speak to the congregation… | 1 | 1 | 2 | 3 |
| glory_appeared_at_the_threat | act | the glory appeared at the stoning threat — 'and all the congregation said to stone them w… | 1 | 1 | 1 | 3 |
| glory_seen | act | the glory seen — the glory of the LORD appears to all the people (the promise of 9:4 and … | 1 | 1 | 1 | 3 |
| god_came_at_night_go | speech | God came at night: go, but only the word — 'and God came to Balaam at night and said to h… | 1 | 1 | 1 | 3 |
| god_came_to_balaam_first | speech | God came to Balaam the first time — 'and God came to Balaam and said: who are these men w… | 1 | 1 | 4 | 3 |
| god_met_balaam_first | act | God met Balaam and put a word in his mouth — 'and Balaam said to Balak: stand by your bur… | 1 | 1 | 4 | 3 |
| hagar_offered | speech | Hagar offered — 'and Sarai said to Abram: behold now, the LORD has restrained me from bea… | 1 | 1 | 1 | 3 |
| halt_proclaimed | speech | the halt proclaimed — a voice passed through the camp: no more work for the offering; the… | 1 | 1 | 2 | 3 |
| hands_feet_washed | act | the hands and feet washed — Moses, Aaron and his sons wash their hands and their feet fro… | 1 | 1 | 2 | 3 |
| hands_raised | act | the hands raised — 'when Moses raised his hand Israel prevailed' (17:11); 'Aaron and Hur … | 1 | 1 | 2 | 3 |
| heir_declared | speech | the heir declared — 'and behold, the word of the LORD came to him saying: this one shall … | 1 | 1 | 1 | 3 |
| heir_questioned | speech | the heir questioned — 'and Abram said: Lord GOD, what will You give me, seeing I go child… | 1 | 1 | 2 | 3 |
| heshbon_and_the_parable | speech | Heshbon's history and the parable — 'for Heshbon was the city of Sihon king of the Amorit… | 1 | 1 | 5 | 3 |
| hid_from_the_voice | act | hid from the voice — 'and they heard the voice of the LORD God walking in the garden in t… | 1 | 1 | 1 | 3 |
| hobab_asked | speech | Hobab asked — 'and Moses said to Hobab son of Reuel the Midianite, Moses' father in law: … | 1 | 1 | 3 | 3 |
| holy_ground_declared | speech | holy ground declared — 'remove your sandals from your feet, for the place on which you st… | 1 | 1 | 1 | 3 |
| inspected | act | inspected — Moses sees all the work, done as the LORD commanded, and blesses them | 1 | 1 | 2 | 3 |
| interrogated | speech | interrogated — 'where are you?' (3:9); 'who told you that you were naked? have you eaten … | 1 | 1 | 3 | 3 |
| israel_dwelt_and_jazer_taken | act | Israel dwelt and Jazer taken — 'and Israel dwelt in the land of the Amorite; and Moses se… | 1 | 1 | 2 | 3 |
| israel_pleaded_the_highway | speech | Israel pleaded the highway — 'and the children of Israel said to him: by the highway we w… | 1 | 1 | 1 | 3 |
| israel_vowed_the_cherem | speech | Israel vowed the cherem — 'and Israel vowed a vow to the LORD and said: if You will indee… | 1 | 1 | 1 | 3 |
| jethro_came | act | Jethro came — 'and Jethro, Moses' father in law, came with his sons and his wife to Moses… | 1 | 1 | 1 | 3 |
| jethro_sacrificed | act | Jethro sacrificed — 'and Jethro, Moses' father in law, took a burnt offering and sacrific… | 1 | 1 | 1 | 3 |
| journeyed_to_pisgah | act | the stations to Pisgah — 'and from the wilderness to Mattanah; and from Mattanah to Nahal… | 1 | 1 | 2 | 3 |
| judges_commanded_to_slay | speech | Moses to the judges of Israel: slay each his men — 'and Moses said to the judges of Israe… | 1 | 1 | 1 | 3 |
| king_arose | act | a king arose — 'and there arose a new king over Egypt who did not know Joseph' (Sotah 11a… | 1 | 1 | 1 | 3 |
| king_died | act | the king died — 'and it was in those many days that the king of Egypt died' — the pursuit… | 1 | 1 | 1 | 3 |
| kingdom_begun | act | a kingdom begun — 'and the beginning of his kingdom was Babel and Erech and Accad and Cal… | 1 | 1 | 1 | 3 |
| kings_demand_refused | speech | the king's demand refused — 'and the king of Sodom said to Abram: give me the persons, an… | 1 | 1 | 4 | 3 |
| kohath_service_commanded | speech | the Kohathites' service commanded — 'lift the head of the sons of Kohath from among the s… | 1 | 1 | 3 | 3 |
| korach_gathered_against | speech | Korach's taking and the gathering — 'and Korach son of Izhar son of Kohath son of Levi to… | 1 | 1 | 3 | 3 |
| lamech_sang | speech | Lamech sang — 'and Lamech said to his wives: Adah and Zillah, hear my voice ... for I hav… | 1 | 1 | 2 | 3 |
| lamps_commanded | speech | the lamps commanded — 'speak to Aaron and say to him: when you raise the lamps, toward th… | 1 | 1 | 2 | 3 |
| levite_age_rule | statute | the Levites' ages — 'this is what belongs to the Levites: from twenty five years old and … | 1 | 1 | 3 | 3 |
| levite_count_commanded | speech | the Levite count commanded — 'count the sons of Levi by their fathers' houses, by their f… | 1 | 1 | 1 | 3 |
| levites_exempted | speech | the Levites exempted and posted — 'only the tribe of Levi you shall not count, and their … | 1 | 1 | 3 | 3 |
| levites_given | speech | the Levites given — THE SUBSTITUTION DECLARED: 'bring near the tribe of Levi and stand it… | 1 | 1 | 2 | 3 |
| levites_purification_commanded | speech | the Levites' purification commanded — 'take the Levites from among the children of Israel… | 1 | 1 | 3 | 3 |
| levites_purified_and_given | act | the Levites purified, waved and given — 'and Moses and Aaron and all the congregation of … | 1 | 1 | 3 | 3 |
| levites_rebuked | speech | the Levites rebuked — 'and Moses said to Korach: hear now, sons of Levi: is it too little… | 1 | 1 | 4 | 3 |
| levites_work_counted | act | the work count taken — 'and Moses and Aaron and the princes of the congregation counted t… | 1 | 1 | 2 | 3 |
| lives_embittered | act | lives embittered — 'and they embittered their lives with hard labor' — Mishnah Pesachim 1… | 1 | 1 | 1 | 3 |
| lot_taken | act | Lot taken — 'and they took Lot, Abram's brother's son, and his goods, and went; and he wa… | 1 | 1 | 1 | 3 |
| lust_and_weeping | act | the lust and the weeping — 'and the rabble that was among them lusted a lust, and the chi… | 1 | 1 | 2 | 3 |
| made_to_serve | act | made to serve — 'and Egypt made the sons of Israel serve with rigor' (Sotah 11b:1: with s… | 1 | 1 | 1 | 3 |
| maid_released | speech | the maid released to her — 'and Abram said to Sarai: behold, your maid is in your hand; d… | 1 | 1 | 1 | 3 |
| march_in_order | act | the first march in the camp's order — 'and they journeyed first by the mouth of the LORD … | 1 | 1 | 5 | 3 |
| mark_promised | speech | the mark promised — 'therefore whoever slays Cain, sevenfold shall he be avenged; and the… | 1 | 1 | 1 | 3 |
| meat_granted | speech | meat granted — 'every moving thing that lives shall be food for you, as the green herb' | 1 | 1 | 1 | 3 |
| merari_service_commanded | speech | the Merarites' count and service commanded — 'the sons of Merari by their families, by th… | 1 | 1 | 1 | 3 |
| messengers_sent_to_edom | speech | messengers sent to Edom — 'and Moses sent messengers from Kadesh to the king of Edom: thu… | 1 | 1 | 4 | 3 |
| midian_harassment_commanded | speech | harass the Midianites — 'and the LORD spoke to Moses saying: harass the Midianites and st… | 1 | 1 | 3 | 3 |
| midianite_brought_near | act | a man of Israel brought near the Midianite woman — 'and behold, a man of the children of … | 1 | 1 | 1 | 3 |
| miriam_died_at_kadesh | act | Miriam died at Kadesh — 'and the children of Israel, the whole congregation, came to the … | 1 | 1 | 1 | 3 |
| miriam_spoke | speech | Miriam and Aaron spoke against Moses — 'and Miriam spoke, and Aaron, against Moses becaus… | 1 | 1 | 4 | 3 |
| moab_feared_and_loathed | act | Moab feared and loathed — 'Balak son of Zippor saw all that Israel had done to the Amorit… | 1 | 1 | 3 | 3 |
| moses_and_aaron_fell_and_the_glory | act | Moses and Aaron fell and the glory appeared — 'and Moses and Aaron came from before the a… | 1 | 1 | 1 | 3 |
| moses_and_aaron_pleaded | speech | Moses and Aaron pleaded — 'and they fell on their faces and said: O God, God of the spiri… | 1 | 1 | 1 | 3 |
| moses_set_the_test | speech | Moses fell and set the test — 'and Moses heard and fell on his face; and he spoke to Kora… | 1 | 1 | 4 | 3 |
| moses_swore | speech | Moses' oath — 'and it was hot to Moses, very, and he said to the LORD: do not turn to the… | 1 | 1 | 1 | 3 |
| mouth_of_the_ass_opened | speech | the LORD opened the mouth of the she ass — 'and the LORD opened the mouth of the she ass,… | 1 | 1 | 3 | 3 |
| multiplied | act | multiplied — 'and it was, when man began to multiply on the face of the ground, and daugh… | 1 | 1 | 1 | 3 |
| mustered_and_pursued | act | mustered and pursued — 'and Abram heard that his brother was taken captive, and he led ou… | 1 | 1 | 2 | 3 |
| nakedness_seen_and_told | act | the nakedness seen and told — 'and Ham the father of Canaan saw the nakedness of his fath… | 1 | 1 | 1 | 3 |
| never_again_resolved | speech | never again resolved — 'and the LORD said to His heart: I will not again curse the ground… | 1 | 1 | 2 | 3 |
| officers_beaten | act | the officers beaten — 'and the officers of the sons of Israel were beaten, whom Pharaoh's… | 1 | 1 | 1 | 3 |
| people_confessed_and_moses_prayed | speech | the people confessed and Moses prayed — 'and the people came to Moses and said: we have s… | 1 | 1 | 1 | 3 |
| people_spoke_against_god_and_moses | speech | the people spoke against God and Moses — 'and the people spoke against God and against Mo… | 1 | 1 | 1 | 3 |
| people_whored_and_bowed_at_shittim | act | Israel at Shittim: the people whored after the daughters of Moab and bowed to their gods … | 1 | 1 | 2 | 3 |
| pharaoh_protested | speech | Pharaoh protested — 'and Pharaoh called Abram and said: what is this you have done to me?… | 1 | 1 | 2 | 3 |
| phinehas_pierced_both | act | Phinehas rose, took the spear and pierced both, and the plague was stayed — 'and Phinehas… | 1 | 1 | 2 | 3 |
| pieces_commanded | speech | the pieces commanded — 'and He said to him: take Me a three year old heifer, a three year… | 1 | 1 | 1 | 3 |
| pillar_set | act | the pillar set — 'and the LORD went before them by day in a pillar of cloud ... and by ni… | 1 | 1 | 2 | 3 |
| placed_in_the_ark | act | placed in the ark — 'and she took for him an ark of bulrushes ... and put the child in it… | 1 | 1 | 1 | 3 |
| placed_in_the_garden | act | placed in the garden — 'and He put there the man whom He had formed' (2:8); 'and the LORD… | 1 | 1 | 2 | 3 |
| plague_begun_and_stayed | act | the plague and the incense — 'and Moses and Aaron came before the tent of meeting; and th… | 1 | 1 | 8 | 3 |
| plague_dead_counted | act | the dead in the plague counted — 'and the dead in the plague were twenty and four thousan… | 1 | 1 | 1 | 3 |
| plagued | act | plagued — 'and the LORD plagued Pharaoh with great plagues, and his house, because of Sar… | 1 | 1 | 1 | 3 |
| pledge_given | act | a pledge given — the seal, the cord and the staff handed as surety (the ordinances engine… | 1 | 1 | 2 | 3 |
| pole_commanded | speech | the pole commanded — 'and the LORD said to Moses: make yourself a fiery one and set it on… | 1 | 1 | 1 | 3 |
| profanation_begun | act | the profanation begun — 'then it was begun to call on the name of the LORD' — the agentle… | 1 | 1 | 1 | 3 |
| redemption_commanded | speech | the redemption commanded — 'take the Levites instead of every firstborn... and the redemp… | 1 | 1 | 2 | 3 |
| redemption_promised | speech | the redemption promised — the five expressions of 6:6-8: I will bring out, deliver, redee… | 1 | 1 | 3 | 3 |
| regretted | act | regretted — 'and the LORD regretted that He had made man on the earth, and He was grieved… | 1 | 1 | 1 | 3 |
| release_refused | speech | the release refused — 'let My people go' (5:1) answered 'I do not know the LORD, and Isra… | 1 | 1 | 2 | 3 |
| rested_on_the_seventh | act | rested on the seventh — 'and the people rested on the seventh day' | 1 | 1 | 1 | 3 |
| rock_commanded | speech | the rock commanded — 'and the LORD spoke to Moses saying: take the staff and assemble the… | 1 | 1 | 2 | 3 |
| saved_at_the_sea | act | saved at the sea — 'and the LORD saved Israel that day from the hand of Egypt' | 1 | 1 | 1 | 3 |
| second_parable_taken_up | speech | the second parable taken up — 'and he took up his parable and said: rise, Balak, and hear… | 1 | 1 | 7 | 3 |
| seed_promised_to_hagar | speech | the seed promised to Hagar — 'and the angel of the LORD said to her: I will greatly multi… | 1 | 1 | 1 | 3 |
| separation_commanded | speech | the separation commanded — 'and the LORD spoke to Moses and to Aaron saying: separate you… | 1 | 1 | 2 | 3 |
| separation_proposed | speech | the separation proposed — 'and Abram said to Lot: let there be no strife, I pray you, bet… | 1 | 1 | 2 | 3 |
| serpent_spoke | speech | the serpent spoke — 'and he said to the woman: has God indeed said, you shall not eat of … | 1 | 1 | 2 | 3 |
| seven_altars_built_first | act | seven altars built at the first stand — 'and Balaam said to Balak: build me here seven al… | 1 | 1 | 2 | 3 |
| shelah_grown | act | Shelah had grown — 'for she saw that Shelah had grown, and she was not given to him as a … | 1 | 1 | 1 | 3 |
| sign_asked | speech | a sign asked — 'and he said: Lord GOD, whereby shall I know that I shall inherit it?' | 1 | 1 | 1 | 3 |
| sons_dressed | act | the sons dressed — tunics, sashes, caps: the sons' four (no office written until the spri… | 1 | 1 | 1 | 3 |
| spies_commanded | speech | the spies commanded — 'send for yourself men that they may spy out the land of Canaan whi… | 1 | 1 | 1 | 3 |
| spies_instructed | speech | the questionnaire — 'go up this way by the south and go up into the mountain; and see the… | 1 | 1 | 3 | 3 |
| spies_returned | act | the spies returned — 'and they returned from spying out the land at the end of forty days… | 1 | 1 | 2 | 3 |
| spies_went_up | act | the spies went up — 'and they went up and spied out the land from the wilderness of Zin t… | 1 | 1 | 3 | 3 |
| spirit_of_god_upon_balaam | act | the spirit of God was upon Balaam — 'and Balaam saw that it was good in the eyes of the L… | 1 | 1 | 2 | 3 |
| staff_swallowed | act | the staff swallowed — 'and Aaron's staff swallowed their staffs' | 1 | 1 | 1 | 3 |
| staff_taken_from_before_the_lord | act | the staff taken from before the LORD — 'and Moses took the staff from before the LORD as … | 1 | 1 | 1 | 3 |
| staffs_commanded | speech | the staffs commanded — 'and the LORD spoke to Moses saying: speak to the children of Isra… | 1 | 1 | 5 | 3 |
| staffs_laid_and_budded | act | the staffs laid and Aaron's budded — 'and Moses spoke to the children of Israel, and all … | 1 | 1 | 4 | 3 |
| stars_shown | act | the stars shown — 'and He brought him outside and said: look now toward the heavens and c… | 1 | 1 | 1 | 3 |
| stood_to_hear | speech | stood to hear — THE HALT of a standing case: 'and Moses said to them: stand, and I will h… | 1 | 1 | 1 | 3 |
| strife_arose | act | strife arose — 'and there was strife between the herdsmen of Abram's cattle and the herds… | 1 | 1 | 1 | 3 |
| taken_to_peor_third_stand | act | taken to the top of Peor — the third stand — 'and Balak said to Balaam: come, I will take… | 1 | 1 | 4 | 3 |
| taken_to_pisgah_second_stand | act | taken to the field of Zophim at the top of Pisgah — the second stand — 'and Balak said to… | 1 | 1 | 3 | 3 |
| taskmasters_set | act | taskmasters set — 'and they set over him taskmasters of levies to afflict him with their … | 1 | 1 | 1 | 3 |
| ten_spies_died_by_plague | act | the ten spies died by the plague — 'and the men whom Moses sent to spy out the land, who … | 1 | 1 | 3 | 3 |
| the_lord_met_balaam_second | act | the LORD met Balaam the second time — 'and the LORD met Balaam and put a word in his mout… | 1 | 1 | 2 | 3 |
| third_parable_taken_up | speech | the third parable taken up — 'and he took up his parable and said: the utterance of Balaa… | 1 | 1 | 7 | 3 |
| thunder_and_horn | act | the thunder and the horn — 'and it was on the third day, when it was morning, that there … | 1 | 1 | 1 | 3 |
| tower_proposed | speech | the tower proposed — 'and they said one to another: come, let us make bricks and burn the… | 1 | 1 | 2 | 3 |
| trumpets_commanded | speech | the trumpets commanded — 'make for yourself two trumpets of silver, of beaten work you sh… | 1 | 1 | 3 | 3 |
| unclean_at_the_passover | act | unclean at the Passover — THE CASE: 'and there were men who were unclean by a human corps… | 1 | 1 | 3 | 3 |
| veil_hung | act | the veil hung — the ark brought in and the veil of the screen set to divide | 1 | 1 | 1 | 3 |
| vessels_anointed | act | the vessels anointed — the tabernacle and all in it anointed and sanctified; the altar sp… | 1 | 1 | 3 | 3 |
| vessels_asked | act | the vessels asked — 'and they asked of Egypt vessels of silver and vessels of gold and ga… | 1 | 1 | 2 | 3 |
| voice_heard_from_the_ark | act | the Voice heard from the ark — 'and when Moses came into the tent of meeting to speak wit… | 1 | 1 | 1 | 3 |
| wagons_accepted_commanded | speech | the wagons accepted — 'and the LORD said to Moses: take from them, and they shall be for … | 1 | 1 | 1 | 3 |
| war_waged | act | war waged — 'they made war with Bera king of Sodom' (14:2); 'in the fourteenth year came … | 1 | 1 | 4 | 3 |
| watch_given_to_aaron | speech | the watch given to Aaron — 'and the LORD said to Aaron: you and your sons and your father… | 1 | 1 | 7 | 3 |
| waters_prevailed | act | the waters prevailed — 'and the waters prevailed on the earth a hundred and fifty days' | 1 | 1 | 1 | 3 |
| waters_receded | act | the waters receded — 'and God passed a wind over the earth, and the waters subsided' (8:1… | 1 | 1 | 3 | 3 |
| well_given_at_beer | speech | the well given at Beer — 'and from there to Beer: that is the well of which the LORD said… | 1 | 1 | 3 | 3 |
| went_out_from_the_presence | act | went out from the presence — 'and Cain went out from before the LORD and dwelt in the lan… | 1 | 1 | 1 | 3 |
| wipe_resolved | speech | the wiping resolved — 'and the LORD said: I will wipe out man whom I have created from th… | 1 | 1 | 1 | 3 |
| woman_built | act | the woman built — 'and He took one of his sides and closed up the flesh in its place' (2:… | 1 | 1 | 2 | 3 |
| word_came | speech | the word came — 'after these things the word of the LORD came to Abram in a vision saying… | 1 | 1 | 1 | 3 |
| work_finished | act | the work finished — Moses finishes the erection's work: the court raised, the screen of t… | 1 | 1 | 1 | 3 |
| wrong_claimed | speech | the wrong claimed — 'and Sarai said to Abram: my wrong be on you; I gave my maid into you… | 1 | 1 | 2 | 3 |
| release_firstborn_case | case | the exam's case on chapter 15 — a person brought to a cell's ask (the docket's crowns as … | 0 | 1 | 1 | 83 |
| food_tithe_case | case | the exam's case on chapter 14 — a person brought to a cell's ask (the docket's crowns as … | 0 | 1 | 1 | 72 |
| seducers_case | case | the exam's case on chapter 13 — a person brought to a cell's ask (the docket's crowns as … | 0 | 1 | 1 | 41 |
| speech_case | case | the exam's rows on the speech's other cells (Deut 1:1-8, 1:19-3:29; Num 27:12-23 — the fr… | 0 | 1 | 5 | 35 |
| judges_case | case | the exam's rows on the judges' charge (Deut 1:9-18 — Mishnah Sanhedrin 1:1-6 the courts' … | 0 | 1 | 10 | 33 |
| place_name_case | case | the exam's case on chapter 12 — a person brought to a cell's ask (the docket's crowns as … | 0 | 1 | 1 | 30 |
| altar_built | case | an altar built — the clauses 'an altar of earth you shall make for Me' and 'and if an alt… | 0 | 1 | 2 | 25 |
| second_tablets_case | case | the exam's rows on chapter 10 (Deut 10:1-22 — the ark one and its contents: Bava Batra 14… | 0 | 1 | 22 | 25 |
| blessing_curse_case | case | the exam's case on chapter 11 — a person brought to a cell's ask (the docket's crowns as … | 0 | 1 | 1 | 20 |
| horeb_case | case | the exam's rows on chapter 4 (Deut 4:1-49 — bal tosif: Rosh Hashanah 28b:8-24, Eruvin 95b… | 0 | 1 | 11 | 20 |
| vow_uttered | case | a vow uttered — THE STATE MACHINE's first event: 'a man, when he vows a vow to the LORD o… | 0 | 1 | 2 | 18 |
| not_righteousness_case | case | the exam's rows on chapter 9 (Deut 9:1-29 — the hyperbole rule on 9:1: Chullin 90b:12, Ta… | 0 | 1 | 29 | 16 |
| killer_case | case | the exam's rows on the murderer and the manslayer (Num 35:11-28 — Mishnah Makkot 2:1-3 wi… | 0 | 1 | 20 | 15 |
| seven_nations_case | case | the exam's rows on chapter 7 (Deut 7:1-26 — the three readings of 'show them no favor': A… | 0 | 1 | 26 | 15 |
| shema_case | case | the exam's rows on chapter 6 (Deut 6:1-25 — the recitation's times, postures, intention, … | 0 | 1 | 25 | 15 |
| entered_the_land | case | the people brought into the land — the case clause 'when My angel goes before you and bri… | 0 | 4 | 7 | 14 |
| good_land_case | case | the exam's rows on chapter 8 (Deut 8:1-20 — the grace after meals by Torah law and its fo… | 0 | 1 | 20 | 14 |
| doubtful_sin | case | a doubtful sin — 'and if a soul sins and does one of all the commandments of the LORD whi… | 0 | 2 | 2 | 12 |
| head_counted | case | the head lifted for a count — the chapter's head 'when you lift the head of the children … | 0 | 1 | 2 | 12 |
| horeb_covenant_case | case | the exam's rows on chapter 5 (Deut 5:1-33 — the second word: Mishnah Sanhedrin 7:6, Sanhe… | 0 | 1 | 25 | 12 |
| vow_heard | case | the vow heard — THE STATE MACHINE's second event, the trigger of the hearing day clock: '… | 0 | 1 | 3 | 12 |
| vow_restrained | case | the vow restrained — THE STATE MACHINE's third event, the annulment's act: 'and if her fa… | 0 | 1 | 4 | 12 |
| dividers_case | case | the exam's rows on the dividers (Num 34:13-29 — Kiddushin 42a:6-8 on 34:18 the law of age… | 0 | 1 | 17 | 11 |
| holy_convocation_proclaimed | case | a holy convocation proclaimed — 'the appointed times of the LORD, which you shall proclai… | 0 | 1 | 4 | 11 |
| journeys_case | case | the exam's rows on the journeys (Num 33:1-49 — Rosh Hashanah 2b:9-3a:13; Kiddushin 37b:14… | 0 | 1 | 8 | 11 |
| sworn_denial_admitted | case | a sworn denial admitted — the case clause 'and denies to his fellow a deposit... and swea… | 0 | 2 | 5 | 11 |
| terumah_eaten | case | the holy food eaten — 'and no stranger shall eat a holy thing, a priest's tenant or a hir… | 0 | 1 | 5 | 11 |
| anointing_oil_misused | case | the anointing oil compounded or applied — 'on the flesh of a man it shall not be poured, … | 0 | 1 | 2 | 10 |
| corpse_tumah_case | case | the exam's rows on the corpse's uncleanness and the sprinkling (Num 19:11-22 — Mishnah Oh… | 0 | 1 | 3 | 10 |
| covenant_kept | case | the covenant kept — the chapter's head 'if in My statutes you walk and My commandments yo… | 0 | 1 | 2 | 10 |
| cursed_the_name | case | the Name cursed — the chapter's own case ('and the son of the Israelite woman pronounced … | 0 | 1 | 3 | 10 |
| harvest_reaped | case | the harvest reaped in the land — the case clause 'when you come into the land which I giv… | 0 | 2 | 4 | 10 |
| jubilee_proclaimed | case | the jubilee proclaimed — 'you shall proclaim liberty in the land... it is a jubilee': the… | 0 | 2 | 2 | 10 |
| peor_case | case | the exam's rows on Peor, the hanging, the judges and the zealot (Num 25:1-9 — Mishnah San… | 0 | 1 | 2 | 10 |
| stipulation_case | case | the exam's rows on the doubled condition and the law of conditions (Num 32:20-24, 32:29-3… | 0 | 1 | 7 | 10 |
| borders_case | case | the exam's rows on the borders (Num 34:1-12 — Gittin 8a:4-7 on 34:6 the sea within the bo… | 0 | 1 | 11 | 9 |
| daughter_sold | case | a daughter sold as a maidservant — the case clause 'and when a man sells his daughter as … | 0 | 1 | 5 | 9 |
| field_consecrated | case | a field of the holding consecrated — 'and if a man sanctifies to the LORD of the field of… | 0 | 1 | 4 | 9 |
| firstborn_redemption_case | case | a firstborn's redemption asked — the exam's rows on THIS SPAN'S SEATS (the firstborn engi… | 0 | 1 | 1 | 9 |
| meal_offering_brought | case | a meal offering brought — 'and when a soul brings a meal offering to the LORD', 'and when… | 0 | 2 | 5 | 9 |
| blood_eaten | case | blood eaten — 'and you shall eat no blood in all your dwellings, of fowl or of beast' and… | 0 | 2 | 4 | 8 |
| burglar_found | case | a thief found in the tunnel — the case clause 'if in the tunnel the thief is found and is… | 0 | 1 | 2 | 8 |
| dispossession_case | case | the exam's rows on the command (Num 33:50-56 — Sotah 34a:5; Megillah 11a:13-14, 22b:11-13… | 0 | 1 | 7 | 8 |
| holy_flesh_eaten | case | holy flesh eaten — 'and the flesh of his thanksgiving peace offering shall be eaten on th… | 0 | 1 | 4 | 8 |
| judgment_rendered | case | a judgment rendered — 'you shall do no wrong in judgment, you shall not lift the face of … | 0 | 2 | 2 | 8 |
| land_east_case | case | the exam's rows on the grant east of the Jordan, the cities and the conquerors (Num 32:1-… | 0 | 1 | 15 | 8 |
| nazirite_case | case | the nazirite — the exam's case on 6:1-21: the vow (substitutes, intimations, conditions, … | 0 | 1 | 1 | 8 |
| neighbor_endangered | case | a neighbor endangered, misled, hated, or loved — 'before the blind you shall not put a st… | 0 | 1 | 4 | 8 |
| phinehas_case | case | the exam's rows on the covenant of peace, the priesthood by the deed and the Midian comma… | 0 | 1 | 2 | 8 |
| refuge_statute_case | case | the exam's rows on the statute's clauses (Num 35:29-34 — Mishnah Sanhedrin 1:4 with 2a:14… | 0 | 1 | 6 | 8 |
| sinned_unwittingly | case | a soul sins unwittingly — the chapter's head 'a soul, when it sins unwittingly of all the… | 0 | 1 | 5 | 8 |
| yom_kippur_kept | case | the Day of Atonement kept — 'you shall afflict your souls', 'for any soul that is not aff… | 0 | 2 | 8 | 8 |
| bird_pair_brought | case | a bird pair brought — 'and on the eighth day he shall take for himself two turtledoves or… | 0 | 1 | 4 | 7 |
| body_marked | case | the head rounded, the beard destroyed, the flesh gashed or tattooed — 'you shall not roun… | 0 | 1 | 2 | 7 |
| court_ruled_in_error | case | the court rules in error — 'and if the whole congregation of Israel errs and a thing be h… | 0 | 1 | 3 | 7 |
| heifer_case | case | the exam's rows on the red heifer's rite (Num 19:1-10 — Mishnah Parah 1-4, 7-8; Yoma 42a-… | 0 | 1 | 3 | 7 |
| land_sown | case | the land sown — 'six years you shall sow your land and gather its produce, but the sevent… | 0 | 2 | 6 | 7 |
| levite_service_case | case | a Levite's or a priest's fitness for the service asked — the exam's case on THE AGES AND … | 0 | 1 | 1 | 7 |
| man_struck_dead | case | a man struck dead — the case clause 'and a man, when he strikes any human life, shall sur… | 0 | 2 | 4 | 7 |
| mans_vow_case | case | the exam's rows on the man's vow and oath (Num 30:2-3 — Nedarim 2b-3b, 10a-16b, 77b-78b, … | 0 | 1 | 2 | 7 |
| neighbor_robbed | case | a neighbor robbed — 'you shall not oppress your neighbor and you shall not rob': the rest… | 0 | 1 | 1 | 7 |
| oath_retold_case | case | the exam's rows on the oath retold (Num 32:6-15 — Sanhedrin 111a:6, 111a:12-13; Bava Batr… | 0 | 1 | 10 | 7 |
| priest_ate_holy | case | a priest eats the holy — 'take the meal offering that remains of the fire offerings of th… | 0 | 1 | 3 | 7 |
| sotah_case | case | the suspected wife — the exam's case on 5:11-31: warned before witnesses, secluded the me… | 0 | 1 | 1 | 7 |
| affliction_oath_case | case | the exam's rows on the affliction oath and the day (Num 30:14-16 — Nedarim 76b-77b, 79a-8… | 0 | 1 | 3 | 6 |
| arad_serpent_case | case | the exam's rows on Arad, the vow and the cherem, the serpents and the copper serpent (Num… | 0 | 1 | 2 | 6 |
| ass_case | case | the exam's rows on the she ass and the angel (Num 22:21-41 — Mishnah Avot 5:6; Sanhedrin … | 0 | 1 | 1 | 6 |
| bowed_to_another_god | case | bowed to another god — the calf's case 'they have turned quickly from the way I commanded… | 0 | 1 | 2 | 6 |
| field_sold | case | a field of the holding sold — 'and when you sell a sale to your fellow or buy from your f… | 0 | 1 | 5 | 6 |
| ghost_pit_consulted | case | a ghost pit or familiar spirit turned to, borne, or consulted — 'do not turn to the ghost… | 0 | 2 | 3 | 6 |
| incense_compounded | case | the incense compounded — 'and the incense which you shall make, in its formula you shall … | 0 | 1 | 2 | 6 |
| joshua_full_of_the_spirit_israel_hearkened | act | Joshua full of the spirit of wisdom, Israel hearkened — the receipt's ACT: 'AND JOSHUA TH… | 0 | 1 | 10 | 6 |
| lamb_slaughtered | case | the lamb slaughtered — 'and all the assembly of the congregation of Israel shall slaughte… | 0 | 1 | 2 | 6 |
| lamb_taken | case | the lamb taken — the statute 'on the tenth of this month they shall take for themselves e… | 0 | 1 | 2 | 6 |
| land_division_case | case | the exam's rows on the land's division (Num 26:52-56 — Bava Batra 117a-119b, 121b:12-122b… | 0 | 1 | 1 | 6 |
| leper_offering_brought | case | the leper's offering brought on the eighth day — 'and on the eighth day he shall take two… | 0 | 1 | 7 | 6 |
| man_had_discharge | case | a man has a discharge — the chapter's head 'a man, a man, when there is a discharge from … | 0 | 1 | 2 | 6 |
| midian_war_case | case | the exam's rows on the vengeance, the muster and the war (Num 31:1-12 — Sotah 43a:1-3; Sa… | 0 | 1 | 12 | 6 |
| moses_died_and_was_buried | act | Moses died and was buried — the death's ACT: 'AND MOSES THE SERVANT OF THE LORD DIED THER… | 0 | 1 | 9 | 6 |
| moses_hundred_and_twenty_israel_wept_thirty_days | act | Moses a hundred and twenty at his death, Israel wept thirty days — the years' and the wee… | 0 | 1 | 7 | 6 |
| moses_went_up_to_nebo_and_saw_the_land | act | Moses went up to Nebo and the LORD showed him the land — the ascent's ACT: 'AND MOSES WEN… | 0 | 1 | 7 | 6 |
| no_prophet_like_moses_declared | act | no prophet like Moses declared — the epilogue's ACT: 'AND THERE AROSE NOT A PROPHET SINCE… | 0 | 1 | 10 | 6 |
| oath_land_shown_not_crossed_declared | speech | the oath and the denial declared — the LORD's SPEECH: 'AND THE LORD SAID TO HIM: THIS IS … | 0 | 1 | 7 | 6 |
| ox_gores | case | an ox gores — the case clause 'and when an ox gores a man or a woman': the goring count, … | 0 | 1 | 2 | 6 |
| sin_became_known | case | a sin becomes known — 'or his sin wherein he sinned be made known to him' (the leader) an… | 0 | 1 | 2 | 6 |
| stands_case | case | the exam's rows on the three stands and the four parables (Num 23:1-24:25 — Sanhedrin 105… | 0 | 1 | 1 | 6 |
| stranger_wronged | case | a stranger, widow, or orphan wronged — the clauses 'and a stranger you shall not wrong no… | 0 | 2 | 5 | 6 |
| sukkot_case | case | the exam's rows on Sukkot and the eighth day (Num 29:12-38 — Sukkah 47a-51a, 55b; Taanit … | 0 | 1 | 1 | 6 |
| tamid_case | case | the exam's rows on the continual offering (Num 28:1-8 — Mishnah Tamid 4:1; Menachot 4:4; … | 0 | 1 | 1 | 6 |
| trumpet_case | case | the exam's rows on the trumpets (Num 10:1-10 — the sounds, the identity with the shofar, … | 0 | 1 | 1 | 6 |
| virgin_seduced | case | a virgin seduced — the case clause 'and when a man seduces a virgin who is not betrothed … | 0 | 1 | 2 | 6 |
| wage_withheld | case | a wage withheld overnight — 'the work of a hired one shall not stay overnight with you un… | 0 | 1 | 1 | 6 |
| warriors_purification_case | case | the exam's rows on the purification (Num 31:19-20, 31:24 — Bava Kamma 25b:6, 25b:13; Chul… | 0 | 1 | 3 | 6 |
| woman_gave_birth | case | a woman gives birth — the chapter's head 'a woman, when she conceives and bears a male, s… | 0 | 1 | 3 | 6 |
| acquire_hebrew_slave | case | a Hebrew slave acquired — the case clause 'when you buy a Hebrew slave': the six year ter… | 0 | 1 | 1 | 5 |
| acted_on_ruling | case | an individual acts on the court's ruling — 'in his doing one of the commandments of the L… | 0 | 1 | 1 | 5 |
| atonement_silver_given | case | the silver of the atonements given to the service — 'and you shall take the silver of the… | 0 | 1 | 1 | 5 |
| bailment_claim | case | a bailment claim — the case clauses 'when a man gives to his neighbor silver or vessels t… | 0 | 2 | 3 | 5 |
| betrothed_vow_case | case | the exam's rows on the betrothed maiden (Num 30:7-9 — Nedarim 66b-72a, 74a-76b; Shevuot 2… | 0 | 1 | 3 | 5 |
| bird_offering_brought | case | a bird burnt offering brought — 'and if his offering to the LORD is a burnt offering of b… | 0 | 1 | 3 | 5 |
| call_case | case | the exam's rows on Balak's call and Balaam's answers (Num 22:1-20 — Makkot 10b; Sanhedrin… | 0 | 1 | 2 | 5 |
| captive_sentence_case | case | the exam's rows on Moses' wrath and the sentence (Num 31:13-18 — Pesachim 66b:6-9; Eruvin… | 0 | 1 | 6 | 5 |
| census_roll_case | case | the exam's rows on the roll (Num 26:5-51 — Bava Batra 143b:6, 123a:4-10; Sanhedrin 110a:9… | 0 | 1 | 1 | 5 |
| clearance_case | case | the exam's rows on the clearance (Num 32:22 — Mishnah Shekalim 3:2; Yoma 38a:9, 38a:12; P… | 0 | 1 | 1 | 5 |
| consecrated_redeemed | case | a consecrated thing redeemed — 'and if he redeems it, he shall add its fifth to the valua… | 0 | 2 | 5 | 5 |
| daughters_vow_case | case | the exam's rows on the daughter in her father's house (Num 30:4-6 — Nedarim 67b-70b, 72b-… | 0 | 1 | 3 | 5 |
| firstborn_son | case | a firstborn son given — the clause 'the firstborn of your sons you shall give to Me': con… | 0 | 1 | 1 | 5 |
| firstling_born | case | a firstling born — the clause 'so you shall do with your ox and your sheep: seven days it… | 0 | 2 | 2 | 5 |
| fistful_scooped | case | the fistful scooped — 'and he shall scoop from there his full fist of its flour and of it… | 0 | 1 | 2 | 5 |
| house_sold | case | a house sold — 'and a man, when he sells a dwelling house in a walled city, its redemptio… | 0 | 1 | 5 | 5 |
| kinds_mixed | case | two kinds mixed — 'your cattle you shall not breed as mixed kinds, your field you shall n… | 0 | 1 | 1 | 5 |
| lay_with_beast | case | lying with a beast — the clause 'whoever lies with a beast shall surely be put to death':… | 0 | 2 | 4 | 5 |
| lay_with_menstruant | case | a man lies with a menstruant — 'and if a man lies with her, and her separation is upon hi… | 0 | 2 | 2 | 5 |
| levite_cities_case | case | the exam's rows on the Levite cities (Num 35:1-8 — Mishnah Sotah 5:3 / Sotah 27b:8-10 R. … | 0 | 1 | 8 | 5 |
| levite_rite_case | case | the exam's rows on the Levites' rite and ages (Num 8:5-26 — the fitness by age and blemis… | 0 | 1 | 1 | 5 |
| meal_offering_leavened | case | a meal offering leavened — 'any meal offering that you bring to the LORD shall not be mad… | 0 | 2 | 2 | 5 |
| miriam_case | case | the exam's rows on Miriam (Num 12:1-16 — evil speech, the Cushite, mouth to mouth, who de… | 0 | 1 | 1 | 5 |
| new_moon_case | case | the exam's rows on the new moon's offering (Num 28:11-15 — Menachot 45a, 89a; Shevuot 2a-… | 0 | 1 | 1 | 5 |
| officers_gold_case | case | the exam's rows on the officers' gold (Num 31:48-54 — Shabbat 64a:20-64b:2, 60a:3, 63b:6,… | 0 | 1 | 7 | 5 |
| person_valued | case | a person's valuation vowed — the chapter's head 'a man, when he utters a vow of the valua… | 0 | 1 | 3 | 5 |
| platform_offering_brought | case | an offering brought on a platform or at the door — 'which they sacrifice on the face of t… | 0 | 1 | 1 | 5 |
| prey_division_case | case | the exam's rows on the division, the tribute and the Levites' share (Num 31:25-47 — Menac… | 0 | 1 | 6 | 5 |
| priest_married | case | a priest takes a wife — 'a harlot or a profaned woman they shall not take, and a woman di… | 0 | 1 | 4 | 5 |
| priest_succeeded | case | a priest succeeded in the garments — 'and the holy garments of Aaron shall be his sons' a… | 0 | 1 | 2 | 5 |
| send_out_case | case | who is sent out and from which camp — the exam's case on 5:2-3: the leper (out of all thr… | 0 | 1 | 1 | 5 |
| silver_lent | case | silver lent — the clause 'if silver you lend to My people, to the poor with you, you shal… | 0 | 2 | 4 | 5 |
| sin_offering_designated | case | a sin offering designated — 'and he shall bring his offering, a she goat without blemish,… | 0 | 1 | 2 | 5 |
| slave_struck_by_master | case | a slave struck by his master — the case clause 'and when a man strikes his slave or his m… | 0 | 1 | 2 | 5 |
| strange_input_offered | case | a strange input offered on the golden altar — 'you shall not offer on it strange incense,… | 0 | 1 | 1 | 5 |
| stranger_approached | case | a stranger approached the service — the exam's case on THE CLAUSE 'and the stranger who a… | 0 | 1 | 1 | 5 |
| tree_planted | case | a food tree planted in the land — the case head 'and when you come into the land and plan… | 0 | 1 | 3 | 5 |
| vessel_of_war_case | case | the exam's rows on Eleazar's statute of the vessels (Num 31:21-23 — Mishnah Avodah Zarah … | 0 | 1 | 3 | 5 |
| well_kings_case | case | the exam's rows on the stations, the well, Sihon and Og (Num 21:10-35 — Berakhot 54a-b; N… | 0 | 1 | 1 | 5 |
| wine_drunk_before_service | case | wine drunk before the service — 'wine and strong drink do not drink, you and your sons wi… | 0 | 1 | 2 | 5 |
| woman_had_flux | case | a woman has a flux — the chapter's head 'and a woman, when her blood flows a discharge ma… | 0 | 1 | 2 | 5 |
| altar_fire_tended | case | the altar's fire tended — 'this is the law of the burnt offering: it is the burnt offerin… | 0 | 1 | 2 | 4 |
| animal_stolen | case | an ox or a sheep stolen — the case clause 'when a man steals an ox or a sheep and slaught… | 0 | 1 | 2 | 4 |
| blemished_priest_approached | case | a blemished priest approaches to offer — 'a man of your seed for their generations in who… | 0 | 1 | 5 | 4 |
| blessing_case | case | the priests' blessing — the exam's case on 6:22-27: the form (the holy tongue, standing, … | 0 | 1 | 1 | 4 |
| brother_sold_as_slave | case | a brother sold as a slave — 'and when your brother grows poor with you and is sold to you… | 0 | 1 | 8 | 4 |
| calendar_case | case | the exam's rows on the calendar as one table (Num 29:39 and the span whole — Menachot 49b… | 0 | 1 | 1 | 4 |
| carcass_eaten | case | a carcass or torn flesh eaten — 'and every soul that eats a carcass or torn flesh, citize… | 0 | 1 | 2 | 4 |
| census_command_case | case | the exam's rows on the second census's command (Num 25:19-26:4 — Seder Olam 9:2's order; … | 0 | 1 | 1 | 4 |
| court_split | case | a court split — the clause 'you shall not follow the many for evil, and you shall not ans… | 0 | 1 | 1 | 4 |
| discharge_ceased | case | a discharge ceases — 'and when the man with the discharge is clean of his discharge, he s… | 0 | 1 | 2 | 4 |
| estate_claimed | case | an estate claimed — the exam's case on THE LADDER (Num 27:8-11): the decedent, the surviv… | 0 | 1 | 1 | 4 |
| forbidden_union | case | a forbidden union — the chapter's head 'a man, a man, to any near kin of his flesh you sh… | 0 | 1 | 7 | 4 |
| four_species_taken | case | the four species taken — 'and you shall take for yourselves on the first day the fruit of… | 0 | 1 | 2 | 4 |
| garment_mark_seen | case | a mark seen in a garment — 'and the garment, when there is in it a mark of leprosy, in a … | 0 | 1 | 5 | 4 |
| guilt_offering_brought | case | a guilt offering brought — 'and this is the law of the guilt offering: it is most holy', … | 0 | 1 | 3 | 4 |
| iniquity_confessed | case | the iniquity confessed and the heart humbled — 'and they shall confess their iniquity and… | 0 | 1 | 3 | 4 |
| leper_cleansing_begun | case | the leper's cleansing begun — 'this shall be the law of the leper on the day of his clean… | 0 | 1 | 5 | 4 |
| leper_shaved_seventh | case | the leper shaved on the seventh day — 'and it shall be on the seventh day, he shall shave… | 0 | 1 | 1 | 4 |
| levite_roll_case | case | the exam's rows on the Levites' roll (Num 26:57-62 — Bava Batra 120a:1-3, 123b:1; Sotah 1… | 0 | 1 | 1 | 4 |
| libation_case | case | the exam's rows on the libations (Num 15:1-13 — the table by beast in logs, the mixing, w… | 0 | 1 | 1 | 4 |
| maidservant_lain_with | case | a designated maidservant lain with — the case head 'and a man, when he lies with a woman … | 0 | 1 | 3 | 4 |
| meribah_case | case | the exam's rows on Miriam's death and the waters of Meribah (Num 20:1-13 — Taanit 9a; Moe… | 0 | 1 | 1 | 4 |
| missed_the_first_passover | case | missed the first Passover — the exam's case: 'any man who is unclean by a corpse or on a … | 0 | 1 | 2 | 4 |
| mother_and_young_slaughtered | case | an ox or a sheep and its young slaughtered on one day — 'and an ox or a sheep, it and its… | 0 | 1 | 1 | 4 |
| offering_slaughtered_over_leaven | case | My offering slaughtered over leaven — 'you shall not slaughter the blood of My offering o… | 0 | 1 | 3 | 4 |
| omer_brought | case | the omer brought and the count begun — 'and you shall bring the sheaf, the first of your … | 0 | 2 | 5 | 4 |
| parent_cursed | case | a father or mother cursed — the head 'for a man, a man who curses his father and his moth… | 0 | 1 | 2 | 4 |
| parent_struck | case | a father or mother struck — the head 'and he who strikes his father and his mother shall … | 0 | 1 | 1 | 4 |
| people_exiled | case | the people exiled and the land left — 'and you I will scatter among the nations and draw … | 0 | 1 | 3 | 4 |
| pesach_shavuot_case | case | the exam's rows on Pesach's seven days and the day of firstfruits (Num 28:16-31 — Menacho… | 0 | 1 | 1 | 4 |
| priest_body_marked | case | a priest's head made bald, beard shaved, or flesh gashed — 'they shall not make a baldnes… | 0 | 1 | 1 | 4 |
| priest_impure_approached_holy | case | an impure priest approaches or eats the holy things — 'any man who approaches, of all you… | 0 | 1 | 4 | 4 |
| priestly_due_claimed | case | a priestly due claimed — 'and the priest that offers any man's burnt offering, the skin o… | 0 | 1 | 3 | 4 |
| priestly_gifts_case | case | the exam's rows on the gifts (Num 18:8-19 — the twenty four, eaten in greatness, the most… | 0 | 1 | 1 | 4 |
| purification_offering_brought | case | the birthing mother's offering brought — 'and when the days of her purity are fulfilled, … | 0 | 1 | 3 | 4 |
| sabbath_labor | case | labor on the seventh day — the clause 'and the seventh day is a Sabbath to the LORD your … | 0 | 1 | 2 | 4 |
| sabbath_musaf_case | case | the exam's rows on the Sabbath's additional offering (Num 28:9-10 — Mishnah Tamid 7:3; Me… | 0 | 1 | 1 | 4 |
| sabbath_profaned | case | the Sabbath profaned — 'its profaners shall surely be put to death, for whoever does work… | 0 | 1 | 4 | 4 |
| seed_emitted | case | seed emitted — 'and a man, when seed goes out from him, he shall bathe all his flesh in w… | 0 | 1 | 3 | 4 |
| seed_given_to_molech | case | seed given to Molech — 'and of your seed you shall not give to pass to Molech', 'who give… | 0 | 1 | 5 | 4 |
| shelamim_slaughtered_for_acceptance | case | a peace offering slaughtered to acceptance — the chapter's head 'and when you slaughter a… | 0 | 1 | 4 | 4 |
| sin_offering_inquired | case | the sin offering inquired after — 'and the goat of the sin offering Moses diligently inqu… | 0 | 1 | 3 | 4 |
| slave_maimed | case | a slave maimed — the case clause 'and when a man strikes the eye of his slave or the eye … | 0 | 1 | 2 | 4 |
| statutes_case | case | the exam's rows on the footer and the chapter whole (Num 30:17 and 30:1 — Nedarim 68a, 70… | 0 | 1 | 2 | 4 |
| theft_confessed_case | case | the confessed theft and its restitution — the exam's case on 5:6-8: the confession, the p… | 0 | 1 | 1 | 4 |
| tishri_case | case | the exam's rows on the day of blowing and the tenth (Num 29:1-11 — Rosh Hashanah 16a, 32a… | 0 | 1 | 1 | 4 |
| two_rolls_case | case | the exam's rows on the two rolls (Num 26:63-65 — Bava Batra 118b:3, 121a:9-121b:11; Seder… | 0 | 1 | 1 | 4 |
| wifes_vow_case | case | the exam's rows on the married woman (Num 30:11-13 — Nedarim 67a-67b, 69a-69b, 72b-73a, 7… | 0 | 1 | 3 | 4 |
| woman_menstruated | case | a woman menstruates — the chapter's head 'and a woman, when she has a discharge, blood sh… | 0 | 1 | 1 | 4 |
| ascent_barred | case | the mountain closed for the ascent — 'and no man shall go up with you, nor let any man be… | 0 | 1 | 1 | 3 |
| booths_dwelt | case | dwelling in booths — 'on the fifteenth day of this seventh month is the feast of booths, … | 0 | 1 | 2 | 3 |
| carcass_touched | case | a carcass touched or carried — 'whoever touches their carcass shall be unclean until even… | 0 | 1 | 3 | 3 |
| daughters_taken | case | the inhabitants' daughters taken — 'and you take of their daughters for your sons, and th… | 0 | 1 | 1 | 3 |
| decree_case | case | the exam's rows on the decree (Num 14:1-45 — that night, the congregation of ten, the cen… | 0 | 1 | 1 | 3 |
| dedication_case | case | the dedication offering — the exam's case on 7:10-88: the order (by the journeying, not b… | 0 | 1 | 1 | 3 |
| discharge_source_touched | case | a discharge's source touched — the propagation lattice: 'and a man who touches his bed sh… | 0 | 1 | 9 | 3 |
| donkey_under_burden | case | a hated man's donkey under its burden — the case clause 'when you see the donkey of one w… | 0 | 1 | 2 | 3 |
| edom_hor_case | case | the exam's rows on Edom's refusal, Mount Hor, Aaron's death and the succession, the mourn… | 0 | 1 | 2 | 3 |
| elder_approached | case | an elder approached — 'before the hoary head you shall rise, and you shall honor the face… | 0 | 1 | 1 | 3 |
| elders_case | case | the exam's rows on the seventy and the two (Num 11:16-30 — the lots, the seventy one, Eld… | 0 | 1 | 1 | 3 |
| estate_divided | case | an estate divided — the exam's case on THE SHARES (Num 27:7; Deut 21:17): the heirs, the … | 0 | 1 | 1 | 3 |
| fat_eaten | case | fat eaten — 'all fat and all blood you shall not eat', 'all fat of ox or sheep or goat yo… | 0 | 1 | 3 | 3 |
| forewarned_before_the_act | case | forewarned before the act — the exam's case on THE WARNING: 'those who found him gatherin… | 0 | 1 | 1 | 3 |
| god_or_ruler_cursed | case | a judge or a ruler cursed — the clause 'a judge you shall not curse, and a ruler among yo… | 0 | 1 | 1 | 3 |
| high_priest_died | case | the high priest's death — THE TERM'S CLOSER: 'and he shall dwell in it until the death of… | 0 | 1 | 4 | 3 |
| horns_atoned | case | the golden altar's horns atoned — 'and Aaron shall atone on its horns once a year from th… | 0 | 1 | 1 | 3 |
| impurity_hidden | case | an impurity hidden — 'or a soul that touches any unclean thing', 'and it be hidden from h… | 0 | 1 | 4 | 3 |
| inheritance_crossed_tribes | case | an inheritance crossed tribes — the exam's case on THE TRANSFER BAR and its REACH (Num 36… | 0 | 1 | 1 | 3 |
| korach_case | case | the exam's rows on the rebellion (Num 16:1-35 — the congregation of ten, the court's summ… | 0 | 1 | 1 | 3 |
| leaven_found | case | leaven found or seen — 'seven days leaven shall not be found in your houses' and 'no leav… | 0 | 1 | 2 | 3 |
| levirate_claimed | case | a levirate bond claimed — the exam's case on THE SECOND HORN of the daughters' dilemma (B… | 0 | 1 | 2 | 3 |
| march_case | case | the exam's rows on the march and the ark (Num 10:11-36 — the order, the tent on the march… | 0 | 1 | 1 | 3 |
| name_sworn_in_vain | case | the Name sworn in vain — the clause 'you shall not take the name of the LORD your God in … | 0 | 1 | 1 | 3 |
| oath_uttered | case | an oath uttered — 'or a soul, when it swears, speaking with the lips, to do evil or to do… | 0 | 1 | 2 | 3 |
| offered_on_altar | case | an offering brought up on the altar — the clause 'and you shall sacrifice on it your burn… | 0 | 1 | 1 | 3 |
| paschal_offered | case | the Passover offered between the evenings — 'in the first month, on the fourteenth of the… | 0 | 1 | 1 | 3 |
| perpetual_griddle_brought | case | the high priest's perpetual griddle offering brought — 'this is the offering of Aaron and… | 0 | 1 | 3 | 3 |
| person_stolen | case | a person stolen — the utterance 'you shall not steal' amid 'you shall not murder' and 'yo… | 0 | 1 | 2 | 3 |
| plague_staff_case | case | the exam's rows on the plague and the staffs (Num 17:1-28 — the censers elevated, maintai… | 0 | 1 | 1 | 3 |
| pregnant_woman_struck | case | a pregnant woman struck — the case clause 'and when men fight and strike a pregnant woman… | 0 | 1 | 2 | 3 |
| priest_daughter_whored | case | a priest's daughter profaned by harlotry — the case head 'and the daughter of a priest, w… | 0 | 1 | 1 | 3 |
| quail_case | case | the exam's rows on Taberah, the lust and the quail (Num 11:1-15, 11:31-35 — the murmurers… | 0 | 1 | 1 | 3 |
| sacrilege_committed | case | sacrilege committed — 'a soul, when it commits a trespass and sins unwittingly in the hol… | 0 | 1 | 2 | 3 |
| seventh_day_rest | case | the seventh day's cessation — 'six days you shall do your deeds and on the seventh day yo… | 0 | 1 | 3 | 3 |
| shut_house_entered | case | a shut house entered — 'and he who comes into the house all the days it is shut up shall … | 0 | 1 | 2 | 3 |
| skin_mark_seen | case | a mark seen in the skin — the chapter's heads 'a man, when there is in the skin of his fl… | 0 | 1 | 7 | 3 |
| sorcery_done | case | sorcery done — the clause 'a sorceress you shall not let live' (man and woman alike, the … | 0 | 1 | 1 | 3 |
| tithe_case | case | the exam's rows on the tithe (Num 18:20-32 — no inheritance and the exclusion table, the … | 0 | 1 | 1 | 3 |
| widows_vow_case | case | the exam's rows on the widow and the divorcee (Num 30:10 — Nedarim 88b-89b; Ketubot 49a; … | 0 | 1 | 1 | 3 |
| withdrew_from_lamb | case | a registrant withdraws — 'each according to his eating you shall count for the lamb' read… | 0 | 1 | 1 | 3 |
| witness_oath_heard | case | a witness hears the adjuration — 'and a soul, when it sins, and hears the voice of adjura… | 0 | 1 | 3 | 3 |
| work_count_case | case | the Levites' work — the exam's case on 4:21-49: the ages (thirty to fifty — Bamidbar's fi… | 0 | 1 | 1 | 3 |
| acquitted_retried | case | the acquitted brought back — the clause 'keep far from a false matter, and the innocent a… | 0 | 1 | 1 | 2 |
| appeared_at_the_feast | case | one appears at the feast — 'three pilgrim feasts you shall keep to Me in the year' and 't… | 0 | 1 | 5 | 2 |
| beast_struck_dead | case | a beast struck dead — the clause 'and he who strikes a beast's life shall pay for it, lif… | 0 | 1 | 1 | 2 |
| blemish_given | case | a blemish given in a fellow — the case clause 'and a man, when he gives a blemish in his … | 0 | 1 | 2 | 2 |
| bribe_offered | case | a bribe offered to the judge — the clauses 'you shall not pervert the judgment of your ne… | 0 | 1 | 2 | 2 |
| brother_grew_poor | case | a brother grown poor whose hand falters — 'and when your brother grows poor and his hand … | 0 | 1 | 1 | 2 |
| case_brought_to_deputies | case | a case brought to the deputies — 'and to the elders he said: sit for us here until we ret… | 0 | 1 | 1 | 2 |
| challah_case | case | the exam's rows on the challah (Num 15:17-21 — the five species, the entry gate, the mini… | 0 | 1 | 1 | 2 |
| converted_between_the_passovers | case | converted between the Passovers — the exam's case: 'and if a proselyte sojourns with you … | 0 | 1 | 1 | 2 |
| daughter_profaned | case | a daughter profaned to harlotry — 'you shall not profane your daughter to make her a harl… | 0 | 1 | 1 | 2 |
| enemys_animal_met | case | an enemy's animal met straying — the case clause 'when you meet the ox of your enemy or h… | 0 | 1 | 1 | 2 |
| error_case | case | the exam's rows on the communal and individual error (Num 15:22-29 — idolatry by the delt… | 0 | 1 | 1 | 2 |
| false_report_carried | case | a false report carried — the clause 'you shall not carry a false report; do not set your … | 0 | 1 | 1 | 2 |
| feast_of_matzot_kept | case | the feast of unleavened bread kept — 'the feast of unleavened bread you shall keep: seven… | 0 | 1 | 2 | 2 |
| field_grazed | case | a field grazed — the case clause 'when a man causes a field or a vineyard to be grazed an… | 0 | 1 | 2 | 2 |
| fire_spread | case | a fire spread — the case clause 'when fire goes out and finds thorns and a stack or the s… | 0 | 1 | 2 | 2 |
| first_fruits_brought | case | the first fruits brought — 'the first of the first fruits of your land you shall bring to… | 0 | 1 | 2 | 2 |
| first_month_begun | case | the first month begun — the utterance 'this month shall be for you the beginning of month… | 0 | 1 | 1 | 2 |
| firstborn_born | case | a firstborn born — 'sanctify to Me every firstborn, opener of every womb, among the child… | 0 | 1 | 3 | 2 |
| flesh_torn | case | flesh torn in the field — the clause 'and men of holiness you shall be to Me; and flesh i… | 0 | 1 | 1 | 2 |
| forbidden_kind_eaten | case | a kind eaten — 'but these you shall not eat of those that chew the cud or of those that p… | 0 | 1 | 3 | 2 |
| fullness_delayed | case | the fullness delayed — the clause 'your fullness and your outflow you shall not delay': t… | 0 | 1 | 1 | 2 |
| game_blood_poured | case | a hunted beast's or bird's blood poured out — 'who hunts a catch of wild animal or bird w… | 0 | 1 | 1 | 2 |
| garment_pledged | case | a garment taken in pledge — the clause 'if you take in pledge the garment of your fellow,… | 0 | 1 | 2 | 2 |
| gifts_case | case | the priest's gifts — the exam's case on 5:9-10: 'every man's hallowed things shall be his… | 0 | 1 | 1 | 2 |
| goat_dispatched | case | the goat dispatched — 'and the goat on which the lot fell for Azazel shall be stood alive… | 0 | 1 | 4 | 2 |
| herd_tithed | case | the herd and the flock tithed, the land's tithe — 'and all the tithe of the land, of the … | 0 | 1 | 2 | 2 |
| high_hand_case | case | the exam's rows on the high hand (Num 15:30-31 — the karet class, the blasphemer's offeri… | 0 | 1 | 2 | 2 |
| holy_absorbed | case | the sin offering's blood or flesh absorbed — 'whatever touches its flesh shall become hol… | 0 | 1 | 3 | 2 |
| house_mark_seen | case | a mark seen in a house — 'and I put a mark of leprosy in a house of the land of your poss… | 0 | 1 | 6 | 2 |
| inner_service_performed | case | the Day's inner service performed — the service order as the ink's own program counter: '… | 0 | 1 | 7 | 2 |
| kid_boiled_in_milk | case | a kid in its mother's milk — 'you shall not boil a kid in its mother's milk', written thr… | 0 | 1 | 2 | 2 |
| lamb_eaten | case | the lamb eaten — 'and they shall eat the flesh on this night, roasted with fire', 'eat no… | 0 | 1 | 3 | 2 |
| lamps_case | case | the exam's rows on the lamps (Num 8:1-4 — the geometry, the western lamp, beaten / the ma… | 0 | 1 | 1 | 2 |
| land_defiled | case | the land defiled by the abominations — 'do not defile yourselves in any of these, for in … | 0 | 1 | 4 | 2 |
| leaven_eaten | case | leaven eaten in the window — the case clause 'for whoever eats leaven, that soul shall be… | 0 | 1 | 2 | 2 |
| men_quarrel | case | men quarrel and one strikes his fellow — the case clause 'and when men quarrel and a man … | 0 | 1 | 2 | 2 |
| offering_slaughtered | case | an offering slaughtered — the span's head 'when a man of you brings an offering to the LO… | 0 | 1 | 5 | 2 |
| offering_slaughtered_outside | case | an offering slaughtered or raised outside — the chapter's head 'a man, a man of the house… | 0 | 1 | 4 | 2 |
| offering_vowed | case | an offering vowed or given freely — the head 'a man, a man of the house of Israel and of … | 0 | 1 | 8 | 2 |
| pit_opened | case | a pit opened — the case clause 'and when a man opens a pit, or when a man digs a pit and … | 0 | 1 | 2 | 2 |
| priest_defiled_for_dead | case | a priest defiled for a dead soul — the chapter's head 'say to the priests the sons of Aar… | 0 | 1 | 5 | 2 |
| redeemed_by_deduction | case | the slave redeemed by deduction — the maidservant's clause 'and he shall let her be redee… | 0 | 1 | 1 | 2 |
| rival_wife_taken | case | the rival wife taken — the case clause 'and a woman to her sister you shall not take as a… | 0 | 1 | 1 | 2 |
| sabbath_kept_as_sign | case | the Sabbath kept as the sign — 'but My Sabbaths you shall keep, for it is a sign between … | 0 | 1 | 3 | 2 |
| sabbath_remembered | case | the Sabbath remembered — the clause 'remember the Sabbath day to sanctify it': the duty i… | 0 | 1 | 1 | 2 |
| sacrifice_of_inhabitant_eaten | case | the inhabitant's sacrifice eaten — 'lest you cut a covenant with the inhabitant of the la… | 0 | 1 | 1 | 2 |
| sacrificed_to_gods | case | sacrificed to gods — the clause 'he who sacrifices to gods shall be devoted to destructio… | 0 | 1 | 1 | 2 |
| sanctuary_built_on_sabbath | case | the sanctuary's building meeting the Sabbath — 'My Sabbaths you shall keep and My sanctua… | 0 | 1 | 1 | 2 |
| sanctuary_defiled | case | the sanctuary defiled — 'and he shall atone for the holy place from the impurities of the… | 0 | 1 | 1 | 2 |
| second_passover_kept | case | the second Passover kept — the exam's case on the scope: 'in the second month, on the fou… | 0 | 1 | 2 | 2 |
| served_the_lord | case | the people serve the LORD in the land — the clause 'and you shall serve the LORD your God… | 0 | 1 | 1 | 2 |
| slave_pierced | case | the slave pierced — the case clause 'and if the slave says... his master shall pierce his… | 0 | 1 | 2 | 2 |
| sought_to_eat | case | one seeks to eat of the lamb — the ordinance's access clauses: 'no stranger shall eat of … | 0 | 1 | 4 | 2 |
| spies_case | case | the exam's rows on the spies (Num 13:1-33 — send for yourself, the names, the questionnai… | 0 | 1 | 1 | 2 |
| stoning_carried_out | case | the stoning carried out — the exam's case on THE PROTOCOL: 'and all the congregation brou… | 0 | 1 | 1 | 2 |
| stranger_case | case | the exam's rows on the stranger (Num 15:14-16 — the convert's entry by circumcision, imme… | 0 | 1 | 1 | 2 |
| stranger_service_case | case | the exam's rows on the stranger who served (Num 18:4, 18:7 with 17:5 and 17:28 — the warn… | 0 | 1 | 2 | 2 |
| substitute_declared | case | a substitute declared — 'he shall not exchange it nor substitute it, good for bad or bad … | 0 | 1 | 2 | 2 |
| thing_consecrated | case | a thing consecrated — 'and if a beast of which they bring an offering to the LORD, all th… | 0 | 1 | 4 | 2 |
| thing_devoted | case | a thing devoted — 'only every devoted thing that a man devotes to the LORD, of all that h… | 0 | 1 | 2 | 2 |
| two_loaves_brought | case | the two loaves brought with their animals — 'from your dwellings you shall bring two loav… | 0 | 1 | 3 | 2 |
| warning_refused | case | a warning refused — the entry gate 'and if you do not listen to Me and do not do all thes… | 0 | 1 | 5 | 2 |
| watch_case | case | the exam's rows on the watch (Num 18:1-7 — the song, the two way fence, the priests above… | 0 | 1 | 1 | 2 |

## 5. The laws (daemons) — sorted by writes on the main tape

*Given at*: the verse where the law is spoken. *Installed by*: boot (in force from creation) or the act that switches its institution on.

| law | file | given at | installed by | kinds watched | effects named | writes on the main tape |
|---|---|---|---|---|---|---|
| law_mamre | cold_run_mamre.py | Gen 18:1 | boot | 202 | 274 | 372 |
| law_joseph | cold_run_joseph.py | Gen 32:1 | boot | 209 | 257 | 314 |
| law_primeval | cold_run_primeval.py | Gen 2:4 | boot | 112 | 152 | 224 |
| law_exodus_story | cold_run_exodus_story.py | Exod 1:1 | boot | 72 | 65 | 109 |
| law_firstfruits_ebal_curses | cold_run_firstfruits_ebal_curses.py | Deut 26:1 | boot | 21 | 96 | 96 |
| law_persons_poor_court | cold_run_persons_poor_court.py | Deut 22:1 | boot | 20 | 79 | 79 |
| law_covenant_return_charge | cold_run_covenant_return_charge.py | Deut 29:1 | boot | 20 | 68 | 68 |
| law_erection | cold_run_erection.py | Exod 24:1 | boot | 34 | 58 | 58 |
| law_balak | cold_run_balak.py | Num 22:1 | boot | 46 | 98 | 53 |
| law_pre_sinai | cold_run_pre_sinai.py | Gen 1:1 | boot | 14 | 17 | 49 |
| law_refuge_war_family | cold_run_refuge_war_family.py | Deut 19:1 | boot | 13 | 45 | 45 |
| law_song_charge_nebo | cold_run_song_charge_nebo.py | Deut 32:1 | boot | 16 | 45 | 45 |
| law_chukat | cold_run_chukat.py | Num 19:1 | boot | 43 | 93 | 42 |
| law_midian | cold_run_midian.py | Num 31:21 | boot | 19 | 52 | 41 |
| law_courts_prophet | cold_run_courts_prophet.py | Deut 17:1 | boot | 8 | 37 | 37 |
| law_korach | cold_run_korach.py | Num 16:1 | boot | 31 | 79 | 37 |
| law_musafim | cold_run_musafim.py | Num 28:1 | called_from_the_tent | 8 | 38 | 36 |
| law_family | cold_run_family.py | Gen 23:1 | boot | 24 | 30 | 34 |
| law_blessing_of_moses | cold_run_blessing_of_moses.py | Deut 33:1 | boot | 11 | 28 | 28 |
| law_beha | cold_run_beha.py | Num 8:1 | boot | 25 | 64 | 24 |
| law_investiture | cold_run_incense_shekel.py | Exod 29:1 | erected | 22 | 43 | 24 |
| law_eighth_day | cold_run_shemini_day.py | Lev 9:1 | erected | 4 | 13 | 23 |
| law_naso | cold_run_naso.py | Num 4:21 | boot | 19 | 46 | 22 |
| law_shelach | cold_run_shelach.py | Num 13:1 | boot | 24 | 56 | 21 |
| law_census | cold_run_bamidbar.py | Num 1:1 | boot | 16 | 27 | 20 |
| law_opening_speech | cold_run_opening_speech.py | Deut 1:16 | boot | 18 | 25 | 20 |
| law_tent | world_engine.py | Exod 18:25 | boot | 13 | 18 | 20 |
| law_festivals_judges | cold_run_festivals_judges.py | Deut 16:1 | boot | 5 | 16 | 16 |
| law_release_firstborn | cold_run_release_firstborn.py | Deut 15:1 | boot | 5 | 23 | 15 |
| law_gad_reuben | cold_run_gad_reuben.py | Num 32:20 | boot | 16 | 25 | 13 |
| law_sanctuary_build | cold_run_sanctuary_build.py | Exod 25:1 | covenant_blood_thrown | 5 | 8 | 13 |
| law_place_name | cold_run_place_name.py | Deut 12:1 | boot | 5 | 11 | 8 |
| law_seducers | cold_run_seducers.py | Deut 13:1 | boot | 5 | 15 | 8 |
| law_food_tithe | cold_run_food_tithe.py | Deut 14:1 | boot | 6 | 14 | 7 |
| law_second_tablets | cold_run_second_tablets.py | Deut 10:1 | boot | 7 | 9 | 7 |
| law_seven_nations | cold_run_seven_nations.py | Deut 7:1 | boot | 4 | 10 | 7 |
| law_vestments | cold_run_vestments.py | Exod 28:1 | covenant_blood_thrown | 4 | 6 | 6 |
| law_blessing_and_curse | cold_run_blessing_and_curse.py | Deut 11:1 | boot | 3 | 7 | 5 |
| law_covenant_at_horeb | cold_run_covenant_at_horeb.py | Exod 20:3 | covenant_blood_thrown | 4 | 8 | 5 |
| law_obey_horeb | cold_run_obey_horeb.py | Deut 4:2 | boot | 6 | 7 | 5 |
| law_installation | world_engine.py | Lev 8:1 | erected | 3 | 4 | 4 |
| law_journeys | cold_run_journeys.py | Num 33:50 | boot | 5 | 9 | 4 |
| law_second_census | cold_run_second_census.py | Num 26:1 | boot | 12 | 22 | 4 |
| law_borders | cold_run_borders.py | Num 34:1 | boot | 5 | 10 | 3 |
| law_good_land | cold_run_good_land.py | Deut 8:1 | boot | 4 | 6 | 3 |
| law_sabbath | cold_run_incense_shekel.py | Exod 31:12 | covenant_blood_thrown | 3 | 11 | 3 |
| law_zelophehad | cold_run_zelophehad.py | Num 27:1 | statute_declared | 7 | 12 | 3 |
| law_hear_o_israel | cold_run_hear_o_israel.py | Deut 6:4 | boot | 3 | 4 | 2 |
| law_refuge | cold_run_refuge.py | Num 35:1 | boot | 6 | 17 | 2 |
| law_not_righteousness | cold_run_not_righteousness.py | Deut 9:1 | boot | 2 | 3 | 1 |
| law_vows | cold_run_vows.py | Num 30:2 | boot | 11 | 38 | 1 |
| law_calendar | cold_run_calendar.py | Exod 23:10 | covenant_blood_thrown | 7 | 12 | 0 |
| law_chatat | cold_run_chatat.py | Lev 4:1 | called_from_the_tent | 9 | 39 | 0 |
| law_clocks | cold_run_clocks.py | Lev 12:1 | called_from_the_tent | 10 | 31 | 0 |
| law_decalogue | cold_run_decalogue.py | Exod 20:1 | covenant_blood_thrown | 4 | 5 | 0 |
| law_deposit_oath | world_engine.py | Lev 5:20 | called_from_the_tent | 1 | 4 | 0 |
| law_goring_ox | world_engine.py | Exod 21:28 | covenant_blood_thrown | 1 | 5 | 0 |
| law_guardians | world_engine.py | Exod 22:6 | covenant_blood_thrown | 1 | 2 | 0 |
| law_holiness | cold_run_holiness.py | Lev 19:1 | called_from_the_tent | 7 | 28 | 0 |
| law_holiness_b | cold_run_holiness_b.py | Lev 19:19 | called_from_the_tent | 10 | 29 | 0 |
| law_lev24 | cold_run_lev24.py | Lev 24:10 | sentence_declared | 5 | 7 | 0 |
| law_mekoshesh | cold_run_mekoshesh.py | Num 15:32 | sentence_declared | 4 | 9 | 0 |
| law_metzora | cold_run_metzora.py | Lev 14:1 | called_from_the_tent | 3 | 25 | 0 |
| law_minchah | cold_run_minchah.py | Lev 1:14 | called_from_the_tent | 5 | 25 | 0 |
| law_mishpatim | cold_run_mishpatim.py | Exod 21:1 | covenant_blood_thrown | 6 | 10 | 0 |
| law_mishpatim_2 | cold_run_mishpatim_2.py | Exod 21:22 | covenant_blood_thrown | 3 | 7 | 0 |
| law_mishpatim_3 | cold_run_mishpatim_3.py | Exod 21:7 | covenant_blood_thrown | 5 | 22 | 0 |
| law_moadim | cold_run_moadim.py | Lev 23:1 | called_from_the_tent | 8 | 21 | 0 |
| law_moses_death | cold_run_moses_death.py | Deut 34:1 | boot | 6 | 15 | 0 |
| law_negaim | cold_run_negaim.py | Lev 13:1 | called_from_the_tent | 4 | 11 | 0 |
| law_offerings | cold_run_offerings.py | Lev 1:1 | called_from_the_tent | 2 | 8 | 0 |
| law_ordinances | cold_run_ordinances.py | Exod 20:19 | covenant_blood_thrown | 21 | 36 | 0 |
| law_pesach | cold_run_pesach.py | Exod 12:1 | pending | 9 | 20 | 0 |
| law_pesach_sheni | cold_run_pesach_sheni.py | Num 9:1 | statute_declared | 5 | 10 | 0 |
| law_priesthood | cold_run_priesthood.py | Lev 21:1 | milluim_blood_sprinkled | 13 | 44 | 0 |
| law_sanctions | cold_run_sanctions.py | Lev 17:1 | called_from_the_tent | 13 | 52 | 0 |
| law_shemini | cold_run_shemini.py | Lev 11:1 | called_from_the_tent | 2 | 2 | 0 |
| law_slave_term | world_engine.py | Exod 21:2 | covenant_blood_thrown | 3 | 4 | 0 |
| law_temurah | cold_run_temurah.py | Lev 27:9 | called_from_the_tent | 5 | 14 | 0 |
| law_tochacha | cold_run_tochacha.py | Lev 26:1 | covenant_blood_thrown | 4 | 14 | 0 |
| law_tzav | cold_run_tzav.py | Lev 6:1 | called_from_the_tent | 9 | 28 | 0 |
| law_vayikra5 | cold_run_vayikra5.py | Lev 5:1 | called_from_the_tent | 5 | 16 | 0 |
| law_yoma | cold_run_yoma.py | Lev 16:1 | called_from_the_tent | 4 | 14 | 0 |
| law_yovel | cold_run_yovel.py | Lev 25:1 | entered_the_land | 11 | 39 | 0 |

## 6. The entities — who and what the ledgers are kept on, sorted by writes

*Tokens linked*: the text tokens the registry points at this entity (linked, never merged). Subjects on the tape that no registry row names are counted in the print.

| entity | kind | English | tokens linked | ledger writes on it | events with it as subject |
|---|---|---|---|---|---|
| israel_people | collective | the children of Israel (the people, as a body) | 6 | 601 | 233 |
| jacob | person | Jacob / Israel | 3 | 140 | 124 |
| abraham | person | Abraham | 3 | 77 | 70 |
| joseph | person | Joseph (Tzafnat-paneach) | 3 | 72 | 80 |
| moses | person | Moses | 2 | 53 | 104 |
| the_altar_of_moses | object | the altar Moses built, 'the LORD is my banner' (Exod 17:15) | 1 | 45 | 2 |
| isaac | person | Isaac | 2 | 43 | 37 |
| aaron | person | Aaron | 2 | 30 | 18 |
| esau | person | Esau | 2 | 28 | 24 |
| the_levites | people | the tribe of Levi — the Levites as a tribe and a class (NOT Levi the person, Jacob's son … | 1 | 28 | 16 |
| egypt_people | collective | the Egyptians, as a body (the struck party of the plagues; the drowned host) | 3 | 25 | 24 |
| laban | person | Laban | 2 | 25 | 19 |
| noach | person | Noah | 2 | 21 | 23 |
| rachel | person | Rachel | 2 | 19 | 14 |
| the_tent_of_meeting | institution | the tent of meeting — the tabernacle erected (Exod 40:17), the LORD's speech from it (Lev… | 1 | 19 | 4 |
| rebekah | person | Rebekah | 2 | 18 | 12 |
| balaam | person | Balaam son of Beor of Pethor — 'to Balaam son of Beor, to Pethor which is by the river' (… | 1 | 17 | 13 |
| sarah | person | Sarah | 3 | 16 | 16 |
| lot | person | Lot | 2 | 16 | 15 |
| leah | person | Leah | 2 | 16 | 8 |
| the_sons_of_keturah | collective | Keturah's six sons and their lines (Gen 25:2-4): Zimran, Jokshan, Medan, Midian, Ishbak, … | 17 | 16 | 3 |
| paro_exodus_era | person | Pharaoh (the refuser, Exod 5:1+) | 3 | 15 | 18 |
| balak | person | Balak son of Zippor, king of Moab — 'Balak son of Zippor saw all that Israel had done to … | 1 | 11 | 11 |
| paro_joseph_era | person | Pharaoh of Joseph's days, who dreamed, raised Joseph and welcomed Jacob (Gen 40:1-47:10, … | 1 | 11 | 10 |
| the_sons_of_nahor | collective | the eight sons of Nahor by Milcah and the four by Reumah (Gen 22:20-24): Uz, Buz, Kemuel,… | 12 | 11 | 0 |
| judah | person | Judah | 3 | 10 | 7 |
| reuben | person | Reuben | 3 | 9 | 9 |
| cain | person | Cain | 2 | 9 | 8 |
| the_human | person | Adam (the human) | 4 | 9 | 7 |
| benjamin | person | Benjamin (Ben-oni) | 1 | 9 | 4 |
| yehoshua | person | Joshua (Exod 17:9) | 2 | 9 | 4 |
| the_court | institution | the court — the judges appointed over the people who judged at all times (Exod 18:25-26),… | 1 | 9 | 3 |
| the_kings_of_edom | collective | the eight kings who reigned in Edom before a king reigned for the sons of Israel (Gen 36:… | 9 | 8 | 8 |
| hagar | person | Hagar | 2 | 8 | 7 |
| ishmael | person | Ishmael | 3 | 8 | 5 |
| the_cupbearer | person | the chief of the cupbearers of the king of Egypt (Gen 40:1-23, 41:9-13) | 1 | 8 | 4 |
| the_ark | object | Noah's ark (Gen 6-8) | 2 | 8 | 3 |
| levi | person | Levi | 2 | 8 | 2 |
| the_earth | place | the earth (eretz — the pre-Sinai scene's token joins here) | 3 | 7 | 5 |
| the_men_of_war | collective | the men of war — 'the men of the army' / 'the men of war who went out to the army' (Num 3… | 1 | 7 | 0 |
| eve | person | Eve (the woman) | 4 | 6 | 7 |
| the_heap | object | the heap of stones Jacob and his kin made, named Jegar-sahadutha and Galeed (Gen 31:46-48) | 1 | 6 | 6 |
| the_generation_of_the_flood | collective | the generation of the flood (Mishnah Sanhedrin 10:3) | 2 | 6 | 4 |
| the_baker | person | the chief of the bakers of the king of Egypt, hanged (Gen 40:1-22) | 1 | 6 | 2 |
| adam_and_eve | collective | the two of them (Adam and Eve together) | 2 | 5 | 6 |
| the_firstborn_of_israel | people | the firstborn of Israel — the firstborn males from a month old counted at Num 3:42-43 (22… | 1 | 5 | 4 |
| simeon | person | Simeon | 2 | 5 | 3 |
| the_builders | collective | the builders of Babel, the generation of the dispersion (Gen 11:1-9; Mishnah Sanhedrin 10… | 3 | 5 | 3 |
| god | divine | God (the LORD) | 8 | 4 | 20 |
| tamar | person | Tamar | 1 | 4 | 6 |
| the_daughters_of_zelophehad | people | the daughters of Zelophehad — Mahlah, Noah, Hoglah, Milcah and Tirzah (Num 27:1, the orde… | 1 | 4 | 5 |
| the_twelve_spies | people | the twelve spies — one man per tribe, princes, sent from Paran by the mouth of the LORD (… | 1 | 4 | 5 |
| the_wood_gatherer | person | the wood-gatherer — the man found gathering wood on the Sabbath day in the wilderness, br… | 1 | 4 | 4 |
| avimelekh_abraham_era | person | Avimelech of Gerar (Abraham's era, Gen 20-21) | 2 | 4 | 3 |
| dinah | person | Dinah | 2 | 4 | 3 |
| miriam | person | Miriam — Moses' and Aaron's sister: the song at the sea (Exod 15:20-21), the speaking aga… | 1 | 4 | 3 |
| miryam | person | Miriam the prophetess, sister of Aaron (Exod 15:20) | 2 | 4 | 3 |
| seth | person | Seth | 2 | 4 | 3 |
| the_place_luz_bethel | place | the place where Jacob lodged, Luz, named Bethel (Gen 28:11, 28:19) | 1 | 4 | 3 |
| asher | person | Asher | 2 | 4 | 2 |
| edom | people | Edom the nation — Esau's descendants at Seir, 'your brother Israel' (Num 20:14): the king… | 1 | 4 | 2 |
| gad | person | Gad | 2 | 4 | 2 |
| noah_and_sons | collective | Noah and his sons | 3 | 4 | 2 |
| the_land_of_canaan | place | the land of Canaan (Gen 12:5 onward) | 2 | 4 | 2 |
| the_moabites | people | Moab the nation — 'and Moab feared greatly before the people... and Moab loathed the chil… | 1 | 4 | 2 |
| korach | person | Korach son of Izhar son of Kohath son of Levi — 'and Korach took' (Num 16:1, no object; O… | 1 | 4 | 1 |
| the_captives_of_midian | collective | the captives of Midian — 'the women of Midian and their little ones' taken captive (Num 3… | 1 | 4 | 0 |
| the_sons_of_gad_and_reuben | collective | the sons of Gad and the sons of Reuben — THE INK'S COMPOUND PARTY at six seats (Num 32:2,… | 1 | 3 | 5 |
| the_steward | person | the one over Joseph's house, who ran the meal and planted the cup (Gen 43:16-24, 44:1-12) | 1 | 3 | 5 |
| hamor | person | Hamor the Hivite, father of Shechem (Gen 33:19, 34:2-26) | 1 | 3 | 4 |
| shechem_son_of_hamor | person | Shechem son of Hamor, prince of the land (Gen 34:2-26) | 1 | 3 | 4 |
| the_house_of_abimelech | collective | Abimelech's house — his wife and his maidservants, healed (Gen 20:17-18); his servants wh… | 1 | 3 | 3 |
| the_wells_of_isaac | object | the wells Isaac's servants dug in the wadi of Gerar: Esek, Sitnah, Rehoboth (Gen 26:19-22) | 3 | 3 | 3 |
| aarons_staff | object | Aaron's staff — 'Aaron's staff among their staffs' (Num 17:21), laid before the LORD (17:… | 1 | 3 | 2 |
| amaleq | people | Amalek (Exod 17:8) | 2 | 3 | 2 |
| dan_son | person | Dan (the son) | 2 | 3 | 2 |
| dathan | person | Dathan son of Eliab, of Reuben — with Abiram: 'we will not go up' (Num 16:12, 16:14); the… | 1 | 3 | 2 |
| issachar | person | Issachar | 2 | 3 | 2 |
| naphtali | person | Naphtali | 2 | 3 | 2 |
| the_amorite | collective | the Amorite (Gen 15:16, 15:21) | 2 | 3 | 2 |
| the_chiefs_of_esau | collective | the chiefs of the sons of Esau (Gen 36:15-19) and the chiefs by their places (36:40-43): … | 1 | 3 | 2 |
| the_midwives | collective | the Hebrew midwives Shiphrah and Puah (Exod 1:15-21) | 1 | 3 | 2 |
| the_pillar_of_bethel | object | the stone Jacob set as a pillar and anointed at Bethel (Gen 28:18, 31:13, 35:14) | 1 | 3 | 2 |
| the_wells_of_abraham | object | the wells Abraham's servants dug, stopped by the Philistines and redug by Isaac (Gen 26:1… | 1 | 3 | 2 |
| zebulun | person | Zebulun | 2 | 3 | 2 |
| abel | person | Abel | 2 | 3 | 1 |
| bilhah | person | Bilhah, Rachel's maid, given to Jacob as a wife (Gen 29:29, 30:3-8) | 1 | 3 | 1 |
| caleb | person | Caleb son of Jephunneh — the spy of Judah (Num 13:6; the hushing 13:30; the plea with Jos… | 1 | 3 | 1 |
| the_city_and_tower | place | the city and the tower of Babel (Gen 11:1-9) | 2 | 3 | 1 |
| the_house_of_jacob | collective | Jacob's house and all who were with him (Gen 35:2-6, 46:27, 47:12) | 1 | 3 | 1 |
| the_land_of_egypt | place | the land of Egypt of the plenty and the famine (Gen 41:29-57, 47:13-26) | 2 | 3 | 1 |
| the_men_of_shechem | collective | the men of the city of Shechem, circumcised by the condition and slain on the third day (… | 1 | 3 | 1 |
| the_sons_of_machir | collective | the sons of Machir son of Manasseh, born on Joseph's knees (Gen 50:23) | 1 | 3 | 1 |
| zilpah | person | Zilpah, Leah's maid, given to Jacob as a wife (Gen 29:24, 30:9-13) | 1 | 3 | 1 |
| abiram | person | Abiram son of Eliab, of Reuben — Dathan's brother in the refusal (Num 16:1, 16:12-14, 16:… | 1 | 3 | 0 |
| the_dividers_of_the_land | collective | the dividers of the land — 'Eleazar the priest, and Joshua son of Nun, and the heads of t… | 1 | 3 | 0 |
| the_dove | creature | the dove (Gen 8:8-12) | 2 | 3 | 0 |
| the_blasphemer | person | the blasphemer — the son of Shelomith daughter of Dibri of the tribe of Dan, the son of a… | 1 | 2 | 4 |
| the_men_of_sodom | collective | the men of Sodom (Gen 13:13; Mishnah Sanhedrin 10:3) | 2 | 2 | 4 |
| avimelekh_isaac_era | person | Avimelech of Gerar (Isaac's era, Gen 26) | 3 | 2 | 3 |
| the_princes_of_israel | people | the princes of Israel as a body — 'the princes of Israel, the heads of their fathers' hou… | 1 | 2 | 3 |
| the_unclean_men | people | the unclean men at the Passover — the men unclean by a human corpse who could not keep th… | 1 | 2 | 3 |
| deborah_the_nurse | person | Deborah, Rebekah's nurse, died and buried below Bethel under the oak (Gen 35:8; 24:59) | 1 | 2 | 2 |
| eleazar_son_of_aaron | person | Eleazar son of Aaron the priest — lifted the censers from the burning and beat them into … | 1 | 2 | 2 |
| enoch | person | Enoch son of Jared (Gen 5:18-24) | 2 | 2 | 2 |
| enosh | person | Enosh | 1 | 2 | 2 |
| gershom | person | Gershom, Moses' first son (Exod 2:22; 18:3) | 1 | 2 | 2 |
| haran | person | Haran son of Terah | 1 | 2 | 2 |
| humankind | collective | humankind as a body (Gen 6:1, 6:5) | 2 | 2 | 2 |
| lot_and_his_house | collective | Lot, his wife and his two daughters, led out of Sodom (Gen 19:16-17) | 1 | 2 | 2 |
| pinchas | person | Pinchas, son of Elazar, son of Aaron (Exod 6:25) | 1 | 2 | 2 |
| reuel_yitro | person | Reuel/Jethro, priest of Midian, Moses' father-in-law | 4 | 2 | 2 |
| shem | person | Shem | 1 | 2 | 2 |
| terah | person | Terah | 2 | 2 | 2 |
| the_altar_of_el_elohe_israel | object | the altar Jacob set up at Shechem and named (Gen 33:20) — a second altar at Shechem besid… | 1 | 2 | 2 |
| the_beasts | collective | the beasts named by the man (Gen 2:20) and feared after the flood (9:2 — the pre-Sinai sc… | 2 | 2 | 2 |
| the_herdsmen_of_gerar | collective | the herdsmen of Gerar who quarreled with Isaac's herdsmen (Gen 26:20) | 1 | 2 | 2 |
| the_serpent | creature | the serpent (Gen 3) | 2 | 2 | 2 |
| the_she_ass | creature | Balaam's she-ass — 'and Balaam rose in the morning and saddled his she-ass' (Num 22:21); … | 1 | 2 | 2 |
| the_sons_of_the_concubines | collective | the sons of Abraham's concubines, sent eastward with gifts (Gen 25:6) | 1 | 2 | 2 |
| the_ten_spies | people | the ten spies — 'the men who brought out an evil report of the land' (Num 13:32, 14:36-37… | 1 | 2 | 2 |
| the_two_hundred_fifty | people | the two hundred and fifty — 'princes of the congregation, called to the assembly, men of … | 1 | 2 | 2 |
| zoar | place | Zoar, the little city spared (Gen 19:20-23, 13:10) | 1 | 2 | 2 |
| ben_ammi | person | Ben-ammi, son of the younger daughter, father of the children of Ammon (Gen 19:38) | 1 | 2 | 1 |
| ham | person | Ham | 2 | 2 | 1 |
| lamech_son_of_methushael | person | Lamech son of Methushael, of the line of Cain (Gen 4:18-24) | 2 | 2 | 1 |
| moab | person | Moab, son of the firstborn daughter, father of the Moabites (Gen 19:37) | 1 | 2 | 1 |
| nimrod | person | Nimrod | 1 | 2 | 1 |
| peleg | person | Peleg | 1 | 2 | 1 |
| rachel_and_leah | collective | Rachel and Leah answering together | 2 | 2 | 1 |
| servant_of_abraham | person | Abraham's servant (the wooing of Rebekah) | 3 | 2 | 1 |
| shelah | person | Shelah son of Arpachshad | 2 | 2 | 1 |
| sihon | person | Sihon king of the Amorite at Heshbon — refused Israel's passage, went out to Jahaz and wa… | 1 | 2 | 1 |
| sodom | place | Sodom (Gen 13:10-13, 18:20-19:29) | 1 | 2 | 1 |
| the_city_of_enoch | place | the city Cain built and named Enoch (Gen 4:17) | 2 | 2 | 1 |
| the_flock | collective | Laban's flock under Jacob's hand, bearing striped, speckled and spotted (Gen 30:31-43, 31… | 1 | 2 | 1 |
| the_lands | collective | all the lands, all the earth, that came to Egypt to buy (Gen 41:54-57) | 1 | 2 | 1 |
| the_lusters | people | the lusters — 'the people that lusted', struck with the flesh between their teeth and bur… | 1 | 2 | 1 |
| the_officers_of_the_host | collective | the officers of the host — 'the officers of the host, the captains of thousands and the c… | 1 | 2 | 1 |
| the_pieces | object | the pieces of the covenant (Gen 15:10, 15:17) | 2 | 2 | 1 |
| the_sons_of_ammon | people | the sons of Ammon — Lot's younger daughter's people: 'and the younger, she also bore a so… | 1 | 2 | 1 |
| zimri | person | Zimri son of Salu, prince of a father's house of the Simeonites — 'a man of the children … | 1 | 2 | 1 |
| japheth | person | Japheth | 2 | 2 | 0 |
| the_five_kings | collective | the five kings of the plain (Gen 14:2, 14:8) | 2 | 2 | 0 |
| the_ground | place | the ground (adamah — cursed at Gen 3:17, not cursed again at 8:21) | 2 | 2 | 0 |
| the_priesthood | institution | the priesthood — the OFFICE consummated at the blood of the installation (Lev 8:30; Sifra… | 1 | 2 | 0 |
| the_sons_of_gad | collective | the sons of Gad — the tribe as one grantee of the land east (Num 32:33 'to the sons of Ga… | 1 | 2 | 0 |
| the_sons_of_reuben | collective | the sons of Reuben — the tribe as one grantee of the land east (Num 32:33 'to the sons of… | 1 | 2 | 0 |
| paro_abram_era | person | Pharaoh (Abram's descent, Gen 12) | 3 | 1 | 4 |
| nahor_son_of_serug | person | Nahor son of Serug (Gen 11:22-25) | 2 | 1 | 3 |
| the_mountain | place | Mount Sinai (Exod 19) | 1 | 1 | 3 |
| adah | person | Adah, wife of Lamech | 1 | 1 | 2 |
| keturah | person | Keturah, Abraham's wife after Sarah (Gen 25:1-4) | 1 | 1 | 2 |
| the_cities_of_the_plain | place | Sodom, Gomorrah and the cities of the plain, overthrown (Gen 19:24-25) | 1 | 1 | 2 |
| the_four_kings | collective | the four kings — Amraphel, Arioch, Chedorlaomer, Tidal (Gen 14:1, 14:9) | 3 | 1 | 2 |
| the_sea | place | the Reed Sea (Exod 14) | 1 | 1 | 2 |
| the_two_daughters_of_lot | collective | Lot's two daughters (Gen 19:8, 19:30-38) | 1 | 1 | 2 |
| zillah | person | Zillah, wife of Lamech | 2 | 1 | 2 |
| arpachshad | person | Arpachshad | 2 | 1 | 1 |
| asenath | person | Asenath, daughter of Poti-phera priest of On, wife of Joseph, mother of Manasseh and Ephr… | 1 | 1 | 1 |
| asshur | person | Asshur (Gen 10:11) | 2 | 1 | 1 |
| basemath | person | Basemath daughter of Elon the Hittite, wife of Esau (Gen 26:34) | 1 | 1 | 1 |
| beer_sheva_place | place | Beersheba | 3 | 1 | 1 |
| bethuel | person | Bethuel son of Nahor, father of Rebekah and Laban (Gen 22:22-23, 28:2, 28:5) | 1 | 1 | 1 |
| canaan | person | Canaan son of Ham | 2 | 1 | 1 |
| eber | person | Eber | 2 | 1 | 1 |
| enoch_son_of_cain | person | Enoch son of Cain (Gen 4:17) | 2 | 1 | 1 |
| hobab | person | Hobab son of Reuel the Midianite, Moses' father-in-law (Num 10:29 — Jethro's house; Judg … | 1 | 1 | 1 |
| irad | person | Irad | 1 | 1 | 1 |
| isaac_and_abimelech | collective | Isaac and Abimelech's party, who swore each to his brother (Gen 26:28-31) | 1 | 1 | 1 |
| isaac_and_rebekah | collective | Isaac and Rebekah together, to whom Esau's wives were a bitterness of spirit (Gen 26:35) | 1 | 1 | 1 |
| jacob_and_his_kin | collective | Jacob and his kinsmen who ate bread and lodged on the mountain (Gen 31:46, 31:54) | 1 | 1 | 1 |
| jair_son_of_manasseh | person | Jair son of Manasseh — 'and Jair son of Manasseh went and took their villages, and called… | 1 | 1 | 1 |
| jared | person | Jared | 2 | 1 | 1 |
| judith | person | Judith daughter of Beeri the Hittite, wife of Esau (Gen 26:34) | 1 | 1 | 1 |
| kenan | person | Kenan | 2 | 1 | 1 |
| lamech | person | Lamech son of Methuselah (Gen 5:25-31) | 2 | 1 | 1 |
| lots_wife | person | Lot's wife, who looked back and became a pillar of salt (Gen 19:26) | 1 | 1 | 1 |
| mahalalel | person | Mahalalel | 1 | 1 | 1 |
| mahalath | person | Mahalath daughter of Ishmael, sister of Nebaioth, wife of Esau (Gen 28:9) | 1 | 1 | 1 |
| mehujael | person | Mehujael | 2 | 1 | 1 |
| melchizedek | person | Melchizedek king of Salem | 2 | 1 | 1 |
| methuselah | person | Methuselah | 2 | 1 | 1 |
| methushael | person | Methushael | 2 | 1 | 1 |
| milcah | person | Milcah, wife of Nahor | 2 | 1 | 1 |
| nobah | person | Nobah — 'and Nobah went and took Kenath and its daughters, and called it Nobah after his … | 1 | 1 | 1 |
| og | person | Og king of Bashan — came out to Edrei, 'do not fear him' said to Moses, smitten with his … | 1 | 1 | 1 |
| reu | person | Reu | 1 | 1 | 1 |
| serug | person | Serug | 1 | 1 | 1 |
| shem_and_japheth | collective | Shem and Japheth together (Gen 9:23) | 2 | 1 | 1 |
| the_altar_at_bethel_again | object | the altar Jacob built at Bethel on his return, the place named El-Bethel (Gen 35:1-7) | 1 | 1 | 1 |
| the_camp_of_god | collective | the camp of God — the angels who met Jacob at Mahanaim (Gen 32:2-3) | 1 | 1 | 1 |
| the_daughters_of_men | collective | the daughters of men (Gen 6:2) | 2 | 1 | 1 |
| the_generation_of_enosh | collective | the generation of Enosh (Gen 4:26; Bereshit Rabbah 23:7) | 1 | 1 | 1 |
| the_heap_and_pillar | object | the heap and the pillar of Gilead as one witness (Gen 31:51-52) | 1 | 1 | 1 |
| the_herdsmen | collective | the herdsmen of Abram's and of Lot's cattle (Gen 13:7) | 2 | 1 | 1 |
| the_jar | object | the jar of manna laid before the Testimony (Exod 16:33-34) | 1 | 1 | 1 |
| the_king_of_arad | person | the Canaanite, the king of Arad, who dwelt in the Negev — 'heard that Israel came by the … | 1 | 1 | 1 |
| the_manna | object | the manna (Exod 16:15, 16:31) | 1 | 1 | 1 |
| the_officers | collective | the officers of the sons of Israel (Exod 5:14-21) | 2 | 1 | 1 |
| the_people_of_gerar | collective | all the people of Gerar under the touch ban (Gen 26:11) | 1 | 1 | 1 |
| the_philistines | collective | the Philistines of Gerar who envied Isaac and stopped the wells (Gen 26:14-15, 26:18) | 2 | 1 | 1 |
| the_pillar_of_gilead | object | the stone Jacob raised as a pillar at the heap (Gen 31:45, 31:51-52) | 1 | 1 | 1 |
| the_place_marah | place | Marah, the place named for its waters (Exod 15:23) | 1 | 1 | 1 |
| the_place_of_the_bush | place | the place of the bush — holy ground (Exod 3:5) | 1 | 1 | 1 |
| the_place_rephidim | place | Rephidim, named Massah and Meribah (Exod 17:1, 17:7) | 1 | 1 | 1 |
| the_rabble | people | the rabble — 'the mixed multitude that was among them lusted a lust' (Num 11:4; Onkelos '… | 1 | 1 | 1 |
| the_ram | creature | the ram caught in the thicket, offered in place of Isaac (Gen 22:13) | 1 | 1 | 1 |
| the_seventy_elders | people | the seventy elders as a body — 'seventy men of the elders of Israel... and they shall bea… | 1 | 1 | 1 |
| the_son_at_the_lodging | person | the son circumcised at the lodging (Exod 4:25 'her son' — UNCERTAIN) | 1 | 1 | 1 |
| the_sons_of_seir | collective | the sons of Seir the Horite, the dwellers of the land, and their chiefs (Gen 36:20-30): L… | 1 | 1 | 1 |
| the_staff | object | the staff of God (Exod 4:2-20; 7:12; 17:9) | 1 | 1 | 1 |
| the_threshing_floor_of_atad | place | the threshing floor of Atad beyond the Jordan, named Abel-mizraim (Gen 50:10-11) | 1 | 1 | 1 |
| the_two_lads | collective | Abraham's two lads left with the donkey (Gen 22:3, 22:5, 22:19) | 1 | 1 | 1 |
| the_unclean_of_the_camp | people | the unclean of the camp as one body — 'every leper and everyone with an issue and everyon… | 1 | 1 | 1 |
| the_waters_of_marah | place | the waters of Marah (Exod 15:23-25) | 1 | 1 | 1 |
| the_well_lachai_roi | place | the well Beer-lahai-roi (Gen 16:14) | 2 | 1 | 1 |
| the_well_of_haran | place | the well in the field with the great stone on its mouth (Gen 29:2-10) | 1 | 1 | 1 |
| yokheved | person | Yokheved, Amram's wife, mother of Aaron and Moses (Exod 6:20) | 2 | 1 | 1 |
| zipporah | person | Zipporah, Jethro's daughter, Moses' wife (Exod 2:21; 4:25; 18:2) | 1 | 1 | 1 |
| abidan_ben_gideoni | person | Abidan son of Gideoni, the prince of Benjamin — the ninth day (7:60-65; 1:11, 2:22; 10:24… | 1 | 1 | 0 |
| ahiezer_ben_ammishaddai | person | Ahiezer son of Ammishaddai, the prince of Dan — the tenth day (7:66-71; 1:12, 2:25; 10:25… | 1 | 1 | 0 |
| ahira_ben_enan | person | Ahira son of Enan, the prince of Naphtali — the twelfth day (7:78-83; 1:15, 2:29; 10:27) … | 1 | 1 | 0 |
| amalek | person | Amalek, son of Eliphaz by Timna the concubine (Gen 36:12, 36:16) — the exodus story's ama… | 1 | 1 | 0 |
| cozbi | person | Cozbi daughter of Zur — 'and the name of the slain Midianite woman was Cozbi daughter of … | 1 | 1 | 0 |
| eldad_and_medad | people | Eldad and Medad — the two who remained in the camp, 'and the spirit rested on them, and t… | 1 | 1 | 0 |
| eliab_ben_helon | person | Eliab son of Helon, the prince of Zebulun — the third day (7:24-29; 1:9, 2:7; 10:16 with … | 1 | 1 | 0 |
| eliasaph_ben_deuel | person | Eliasaph son of Deuel, the prince of Gad — the sixth day (7:42-47 with the dalet; 1:14 De… | 1 | 1 | 0 |
| eliphaz | person | Eliphaz, Esau's firstborn by Adah (Gen 36:4, 36:10-12, 36:15-16) | 1 | 1 | 0 |
| elishama_ben_ammihud | person | Elishama son of Ammihud, the prince of Ephraim — the seventh day (7:48-53; 1:10, 2:18; 10… | 1 | 1 | 0 |
| elizur_ben_shedeur | person | Elizur son of Shedeur, the prince of Reuben — the fourth day (7:30-35; 1:5, 2:10; 10:18) … | 1 | 1 | 0 |
| gamaliel_ben_pedahzur | person | Gamaliel son of Pedahzur, the prince of Manasseh — the eighth day (7:54-59, Pedah-zur two… | 1 | 1 | 0 |
| hormah | place | Hormah — 'and they beat them down to Hormah' (Num 14:45): the name used SIX CHAPTERS BEFO… | 1 | 1 | 0 |
| jabal | person | Jabal | 2 | 1 | 0 |
| joktan | person | Joktan | 2 | 1 | 0 |
| nahor_son_of_terah | person | Nahor son of Terah (Gen 11:26-29) | 2 | 1 | 0 |
| nahshon_ben_amminadab | person | Nahshon son of Amminadab, the prince of Judah — the first day (Num 7:12-17; 1:7, 2:3; 10:… | 1 | 1 | 0 |
| nethanel_ben_zuar | person | Nethanel son of Zuar, the prince of Issachar — the second day (7:18-23; 1:8, 2:5; 10:15) … | 1 | 1 | 0 |
| pagiel_ben_ochran | person | Pagiel son of Ochran, the prince of Asher — the eleventh day (7:72-77; 1:13, 2:27; 10:26)… | 1 | 1 | 0 |
| reuel | person | Reuel, Esau's son by Basemath (Gen 36:4, 36:10, 36:13, 36:17) | 1 | 1 | 0 |
| shelumiel_ben_zurishaddai | person | Shelumiel son of Zurishaddai, the prince of Simeon — the fifth day (7:36-41; 1:6, 2:12; 1… | 1 | 1 | 0 |
| the_allies | collective | Aner, Eshcol and Mamre, the allies of Abram (Gen 14:13, 14:24) | 2 | 1 | 0 |
| the_altar_at_bethel | object | Abram's altar east of Bethel (Gen 12:8, 13:4) | 2 | 1 | 0 |
| the_altar_at_hebron | object | Abram's altar at Hebron (Gen 13:18) | 2 | 1 | 0 |
| the_altar_at_shechem | object | Abram's altar at Shechem (Gen 12:7) | 2 | 1 | 0 |
| the_altar_of_noah | object | Noah's altar (Gen 8:20) | 2 | 1 | 0 |
| the_cities_around_shechem | collective | the cities around, on whom a terror of God fell (Gen 35:5) | 1 | 1 | 0 |
| the_copper_serpent | object | the copper serpent — 'and Moses made a serpent of copper and set it on the pole; and it w… | 1 | 1 | 0 |
| the_covenant_at_sinai | institution | the covenant at Sinai — cut upon all these words by the blood thrown on the people (Exod … | 1 | 1 | 0 |
| the_field_at_shechem | object | the portion of the field Jacob bought from the sons of Hamor for a hundred kesitah (Gen 3… | 1 | 1 | 0 |
| the_garden | place | the garden of Eden | 3 | 1 | 0 |
| the_grave_of_rachel | place | Rachel's grave on the way to Ephrath, with its pillar to this day (Gen 35:19-20; 48:7) | 1 | 1 | 0 |
| the_half_tribe_of_manasseh | collective | the half tribe of Manasseh son of Joseph — FIRST NAMED AT THE GRANT (Num 32:33 'and to ha… | 1 | 1 | 0 |
| the_house_of_potiphar | collective | Potiphar's house, blessed for Joseph's sake (Gen 39:2-6, 39:14) | 1 | 1 | 0 |
| the_king_of_sodom | person | the king of Sodom, Bera (Gen 14:2, 14:17-24) | 2 | 1 | 0 |
| the_kings_of_midian | collective | the five kings of Midian — Evi, Rekem, Zur, Hur and Reba, 'the five kings of Midian' (Num… | 1 | 1 | 0 |
| the_magicians | collective | the magicians of Egypt and its wise men, who could not interpret (Gen 41:8, 41:24) | 1 | 1 | 0 |
| the_midianites | collective | the Midianite men, merchants, who passed by (Gen 37:28) | 1 | 1 | 0 |
| the_priests_of_egypt | collective | the priests of Egypt, whose ground was not bought (Gen 47:22, 47:26) | 1 | 1 | 0 |
| the_raven | creature | the raven (Gen 8:7) | 2 | 1 | 0 |
| tubal_cain | person | Tubal-cain | 2 | 1 | 0 |
| paro_oppression_era | person | Pharaoh (the oppression king, Exod 1:8-2:23) | 4 | 0 | 4 |
| the_two_officers | collective | Pharaoh's two officers in custody, the chief cupbearer and the chief baker (Gen 40:1-23, … | 1 | 0 | 4 |
| esaus_wives | collective | Esau's wives of the Edom ledger: Adah daughter of Elon, Oholibamah daughter of Anah, Base… | 3 | 0 | 3 |
| potiphar | person | Potiphar, Pharaoh's officer, the chief of the slaughterers, an Egyptian man (Gen 37:36, 3… | 1 | 0 | 2 |
| angel_of_the_lord | divine | the angel of the LORD | 3 | 0 | 1 |
| cains_wife | person | Cain's wife (Gen 4:17) | 2 | 0 | 1 |
| cush | person | Cush son of Ham | 2 | 0 | 1 |
| simeon_and_levi | collective | Simeon and Levi, Dinah's brothers, each with his sword (Gen 34:25-31; 49:5-7 the family e… | 1 | 0 | 1 |
| the_angel_at_the_bush | divine | the angel of the LORD in the flame of the bush (Exod 3:2) | 1 | 0 | 1 |
| the_escapee | person | the escapee who told Abram (Gen 14:13) | 2 | 0 | 1 |
| the_firstborn_daughter_of_lot | person | Lot's firstborn daughter, the mother of Moab (Gen 19:31-37) | 1 | 0 | 1 |
| the_heads_of_gilead | people | the heads of the fathers of the family of the sons of Gilead son of Machir son of Manasse… | 1 | 0 | 1 |
| the_maids_and_their_children | collective | Bilhah and Zilpah with their children, first in the order of the meeting (Gen 33:2, 33:6) | 1 | 0 | 1 |
| the_medanites | collective | the Medanites who sold Joseph to Potiphar (Gen 37:36) | 1 | 0 | 1 |
| the_physicians | collective | Joseph's servants the physicians, who embalmed Israel (Gen 50:2) | 1 | 0 | 1 |
| the_rock | place | the rock at Horeb (Exod 17:6) | 1 | 0 | 1 |
| the_sellers_of_joseph | collective | the sellers of Joseph at 37:28 — 'and they drew and lifted Joseph out of the pit, and sol… | 1 | 0 | 1 |
| the_younger_daughter | person | Lot's younger daughter, the mother of Ben-ammi (Gen 19:34-38) | 1 | 0 | 1 |
| timna | person | Timna, concubine of Eliphaz, sister of Lotan (Gen 36:12, 36:22) — Sanhedrin 99b:7-8: the … | 1 | 0 | 1 |
| abrahams_serving_lad | person | Abraham's serving lad (Gen 18:7) | 2 | 0 | 0 |
| achot_moshe | person | the sister of Moses (Exod 2:4-8, unnamed) | 1 | 0 | 0 |
| ahuzzath | person | Ahuzzath, Abimelech's friend (Gen 26:26) | 2 | 0 | 0 |
| amram | person | Amram, son of Kohath, father of Aaron and Moses (Exod 6:18-20) | 1 | 0 | 0 |
| beeri | person | Beeri the Hittite (Gen 26:34) | 1 | 0 | 0 |
| bnei_ha_elohim | collective | the sons of God (Gen 6:2,4) | 2 | 0 | 0 |
| chur | person | Hur (Exod 17:10) | 2 | 0 | 0 |
| damascus | place | Damascus | 2 | 0 | 0 |
| eliezer_ben_moshe | person | Eliezer, Moses' second son (Exod 18:4) | 1 | 0 | 0 |
| elisheva | person | Elisheva, daughter of Amminadav, sister of Nachshon, Aaron's wife (Exod 6:23) | 1 | 0 | 0 |
| elon | person | Elon the Hittite (Gen 26:34) | 1 | 0 | 0 |
| eshcol | place | the wadi of Eshcol — 'and they came to the wadi of Eshcol and cut from there a branch wit… | 1 | 0 | 0 |
| fikhol_abraham_era | person | Pikhol, captain of the host (Abraham's era) | 1 | 0 | 0 |
| fikhol_isaac_era | person | Pikhol, captain of the host (Isaac's era) | 2 | 0 | 0 |
| gerar | place | Gerar, the city of Abimelech (Gen 20:1, 26:1-17) | 1 | 0 | 0 |
| goshen | place | the land of Goshen (Gen 45:10, 46:28-34, 47:1-6, 47:27) | 1 | 0 | 0 |
| ha_ish_peniel | person | the man who wrestled at Peniel (Gen 32:25) | 1 | 0 | 0 |
| iscah | person | Iscah daughter of Haran (Gen 11:29) | 2 | 0 | 0 |
| josephs_brothers | collective | Joseph's brothers (as a body) | 4 | 0 | 0 |
| jubal | person | Jubal | 2 | 0 | 0 |
| kohath | person | Kohath son of Levi, father of Amram (Exod 6:16-18; Gen 46:11) | 1 | 0 | 0 |
| laban_and_bethuel | collective | Laban and Bethuel answering together (Gen 24:50) | 1 | 0 | 0 |
| mitzrayim_son_of_ham | person | Mitzrayim (son of Ham, the nations table) | 1 | 0 | 0 |
| moshe_ve_aharon_compound | compound | Moses-and-Aaron (compound speaker, Exod 5:1) | 1 | 0 | 0 |
| naamah | person | Naamah, sister of Tubal-cain | 1 | 0 | 0 |
| on_son_of_peleth | person | On son of Peleth, of Reuben — named once, at the taking (Num 16:1), and never again: writ… | 1 | 0 | 0 |
| paro_yosef_era | person | Pharaoh (Joseph's era, Gen 39-41) | 1 | 0 | 0 |
| pharaohs_daughter | person | the daughter of Pharaoh (Exod 2:5-10) | 1 | 0 | 0 |
| poti_phera | person | Poti-phera priest of On, father of Asenath (Gen 41:45, 41:50, 46:20) | 1 | 0 | 0 |
| potiphars_wife | person | the wife of Joseph's master (Gen 39) | 1 | 0 | 0 |
| rameses | place | the land of Rameses, the best of the land (Gen 47:11) | 1 | 0 | 0 |
| reumah | person | Reumah, Nahor's concubine (Gen 22:24) | 1 | 0 | 0 |
| servant_and_men | collective | the servant and his men | 2 | 0 | 0 |
| shechem_son_of_chamor | person | Shechem son of Hamor | 2 | 0 | 0 |
| shechem_town | place | Shechem (the town) | 1 | 0 | 0 |
| the_cherubim | object | the cherubim stationed at the garden (Gen 3:24) | 2 | 0 | 0 |
| the_city_of_shechem | place | the city of Shechem, plundered (Gen 33:18, 34:27-29) | 1 | 0 | 0 |
| the_coat_of_stripes | object | Joseph's coat of stripes, stripped, dipped in blood, recognized (Gen 37:3, 37:23, 37:31-3… | 1 | 0 | 0 |
| the_fiery_serpents | creature | the fiery serpents — 'and the LORD sent among the people the fiery serpents, and they bit… | 1 | 0 | 0 |
| the_ground_of_egypt | object | the ground of Egypt, bought for Pharaoh, under the statute of the fifth (Gen 47:19-26) | 1 | 0 | 0 |
| the_interpreter | person | the interpreter between Joseph and his brothers (Gen 42:23) | 1 | 0 | 0 |
| the_ishmaelites | collective | the caravan of Ishmaelites from Gilead who bought Joseph and brought him to Egypt (Gen 37… | 1 | 0 | 0 |
| the_man_at_shechem | person | the man who found Joseph wandering in the field and sent him to Dothan (Gen 37:15-17) | 1 | 0 | 0 |
| the_midwife | person | the midwife at Rachel's hard birth (Gen 35:17) | 1 | 0 | 0 |
| the_pit | place | the empty pit in the wilderness, no water in it (Gen 37:20-29) | 1 | 0 | 0 |
| the_prison_keeper | person | the chief of the prison-house (Gen 39:21-23) | 1 | 0 | 0 |
| the_rock_of_kadesh | place | the rock of Kadesh — the SELA (סלע) of Num 20:8-11: 'speak to the rock before their eyes'… | 1 | 0 | 0 |
| the_servants_of_isaac | collective | Isaac's servants who dug the wells (Gen 26:19, 26:25, 26:32) | 1 | 0 | 0 |
| the_silver_cup | object | Joseph's silver cup, planted in Benjamin's bag (Gen 44:2-17) | 1 | 0 | 0 |
| the_sons_of_ishmael | collective | Ishmael's twelve princes (Gen 25:13-16): Nebaioth, Kedar, Adbeel, Mibsam, Mishma, Dumah, … | 13 | 0 | 0 |
| the_terebinth_at_shechem | place | the terebinth by Shechem under which Jacob hid the foreign gods (Gen 35:4) | 1 | 0 | 0 |
| the_thief_of_the_teraphim | person | the one with whom Laban's gods would be found (Gen 31:32) — the machine knows her from 31… | 1 | 0 | 0 |
| the_vineyard | place | Noah's vineyard (Gen 9:20) | 2 | 0 | 0 |
| the_wagons | object | the wagons Pharaoh commanded and Joseph sent, that revived Jacob's spirit (Gen 45:19-27, … | 1 | 0 | 0 |
| the_well_of_beer | object | the well of Beer — 'that is the well of which the LORD said to Moses: assemble the people… | 1 | 0 | 0 |
| the_widow_of_zelophehad | person | the widow of Zelophehad — 'our mother' of the daughters' own argument (Bava Batra 119b:10… | 1 | 0 | 0 |
| three_visitors | collective | the three men at Mamre (Gen 18) | 2 | 0 | 0 |
| two_angels_sodom | collective | the two angels at Sodom (Gen 19) | 3 | 0 | 0 |
| zelophehad | person | Zelophehad son of Hepher son of Gilead son of Machir son of Manasseh — the decedent: 'our… | 1 | 0 | 0 |

## 7. The cross-span edges — one row per calling and called runner

*CALL*: a live import in the code. *reference*: the text itself names the thing called. *transfer*: a named teacher moved the rule. *hypothesis*: ours, untaught, labeled. *FALSE*: a lookalike word the census matched and the reading refused.

| from runner | to runner | edges | CALL | reference | transfer | hypothesis | FALSE | what crosses |
|---|---|---|---|---|---|---|---|---|
| balak | bamidbar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| balak | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| balak | erection | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| balak | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| balak | family | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| balak | korach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| balak | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| balak | mamre | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| balak | mekoshesh | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| balak | offerings | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| balak | priesthood | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| balak | primeval | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| balak | sanctions | 1 | 0 | 0 | 0 | 0 | 1 |  |
| balak | shelach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| bamidbar | incense_shekel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| bamidbar | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| bamidbar | minchah | 1 | 0 | 1 | 0 | 0 | 0 |  |
| bamidbar | offerings | 1 | 0 | 0 | 0 | 0 | 1 |  |
| bamidbar | pesach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| bamidbar | sanctuary_build | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| beha | bamidbar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| beha | chatat | 1 | 0 | 1 | 0 | 0 | 0 |  |
| beha | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| beha | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| beha | minchah | 1 | 0 | 1 | 0 | 0 | 0 |  |
| beha | moadim | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| beha | negaim | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| beha | offerings | 1 | 0 | 1 | 0 | 0 | 0 |  |
| beha | pesach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| beha | sanctuary_build | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_and_curse | borders | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_and_curse | covenant_at_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_and_curse | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_and_curse | good_land | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_and_curse | hear_o_israel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_and_curse | korach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_and_curse | not_righteousness | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_and_curse | obey_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_and_curse | ordinances | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_and_curse | primeval | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_and_curse | sanctions | 1 | 0 | 0 | 0 | 0 | 1 |  |
| blessing_and_curse | second_census | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_and_curse | second_tablets | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_and_curse | seven_nations | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_and_curse | tochacha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | balak | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | bamidbar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | blessing_and_curse | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | borders | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | courts_prophet | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | covenant_return_charge | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | erection | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | family | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | festivals_judges | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | firstfruits_ebal_curses | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | gad_reuben | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | good_land | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | hear_o_israel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | incense_shekel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | joseph | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | journeys | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | korach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| blessing_of_moses | mamre | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | midian | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | moadim | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | naso | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | obey_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | offerings | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | opening_speech | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | persons_poor_court | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | pesach | 1 | 0 | 0 | 0 | 0 | 1 |  |
| blessing_of_moses | place_name | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | pre_sinai | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | priesthood | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | refuge_war_family | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | release_firstborn | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | sanctions | 1 | 0 | 0 | 0 | 0 | 1 |  |
| blessing_of_moses | second_census | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | second_tablets | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | seven_nations | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | shelach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | song_charge_nebo | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | vestments | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| blessing_of_moses | zelophehad | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| borders | bamidbar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| borders | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| borders | family | 1 | 0 | 1 | 0 | 0 | 0 |  |
| borders | gad_reuben | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| borders | journeys | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| borders | korach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| borders | naso | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| borders | offerings | 1 | 0 | 0 | 0 | 0 | 1 |  |
| borders | second_census | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| borders | shelach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| borders | zelophehad | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| calendar | moadim | 1 | 0 | 0 | 1 | 0 | 0 |  |
| calendar | pesach | 1 | 1 | 1 | 0 | 0 | 0 | window |
| calendar | yovel | 1 | 1 | 1 | 0 | 0 | 0 | count |
| chatat | incense_shekel | 1 | 0 | 1 | 0 | 0 | 0 | place |
| chatat | minchah | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| chatat | offerings | 1 | 1 | 1 | 0 | 0 | 0 | inventory |
| chatat | pre_sinai | 1 | 0 | 0 | 0 | 0 | 1 |  |
| chatat | tzav | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| chatat | vayikra5 | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| chukat | chatat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| chukat | clocks | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| chukat | metzora | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| chukat | offerings | 1 | 0 | 0 | 0 | 0 | 1 |  |
| chukat | pre_sinai | 1 | 0 | 0 | 0 | 0 | 1 |  |
| chukat | priesthood | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| chukat | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| chukat | temurah | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| chukat | vayikra5 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| chukat | vestments | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| chukat | yoma | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| chukat | yovel | 1 | 0 | 0 | 0 | 0 | 1 |  |
| clocks | chatat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| clocks | minchah | 1 | 1 | 1 | 0 | 0 | 0 | place |
| clocks | offerings | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| clocks | pre_sinai | 1 | 0 | 1 | 0 | 0 | 0 |  |
| clocks | vayikra5 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| courts_prophet | balak | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| courts_prophet | covenant_at_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| courts_prophet | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| courts_prophet | family | 1 | 0 | 0 | 0 | 0 | 1 |  |
| courts_prophet | festivals_judges | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| courts_prophet | good_land | 1 | 0 | 1 | 0 | 0 | 0 | value |
| courts_prophet | holiness_b | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| courts_prophet | korach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| courts_prophet | mekoshesh | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| courts_prophet | obey_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| courts_prophet | opening_speech | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| courts_prophet | ordinances | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| courts_prophet | place_name | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| courts_prophet | pre_sinai | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| courts_prophet | priesthood | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| courts_prophet | refuge | 1 | 0 | 1 | 0 | 0 | 0 | value |
| courts_prophet | release_firstborn | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| courts_prophet | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| courts_prophet | second_tablets | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| courts_prophet | seducers | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| courts_prophet | seven_nations | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_at_horeb | decalogue | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_at_horeb | erection | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_at_horeb | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_at_horeb | holiness | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_at_horeb | mishpatim_3 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_at_horeb | obey_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_at_horeb | opening_speech | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_at_horeb | ordinances | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_at_horeb | pre_sinai | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_at_horeb | refuge | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_at_horeb | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | beha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | blessing_and_curse | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | calendar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | courts_prophet | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | covenant_at_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | erection | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | family | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | festivals_judges | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | firstfruits_ebal_curses | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | food_tithe | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | gad_reuben | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | good_land | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | hear_o_israel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | journeys | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| covenant_return_charge | mamre | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | moadim | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | musafim | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | not_righteousness | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | obey_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | opening_speech | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | place_name | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | pre_sinai | 1 | 0 | 0 | 0 | 0 | 1 |  |
| covenant_return_charge | priesthood | 1 | 0 | 0 | 0 | 0 | 1 |  |
| covenant_return_charge | primeval | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | refuge_war_family | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | release_firstborn | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | sanctions | 1 | 0 | 0 | 0 | 0 | 1 |  |
| covenant_return_charge | second_tablets | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | seducers | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | seven_nations | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | shelach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | tochacha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | vestments | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| covenant_return_charge | yovel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| decalogue | pre_sinai | 1 | 0 | 1 | 0 | 0 | 0 |  |
| erection | calendar | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| erection | chatat | 1 | 0 | 0 | 0 | 0 | 1 |  |
| erection | family | 1 | 0 | 0 | 0 | 0 | 1 |  |
| erection | incense_shekel | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| erection | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| erection | minchah | 1 | 0 | 1 | 0 | 0 | 0 |  |
| erection | mishpatim | 1 | 0 | 0 | 0 | 0 | 1 |  |
| erection | moadim | 1 | 1 | 0 | 1 | 0 | 0 | procedure |
| erection | offerings | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| erection | ordinances | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| erection | pesach | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| erection | priesthood | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| erection | sanctions | 1 | 0 | 0 | 0 | 0 | 1 |  |
| erection | sanctuary_build | 1 | 1 | 1 | 0 | 0 | 0 | inventory |
| erection | shemini_day | 1 | 1 | 0 | 1 | 0 | 0 | status |
| erection | tzav | 1 | 1 | 0 | 1 | 0 | 0 | window |
| erection | vestments | 1 | 1 | 1 | 0 | 0 | 0 | count |
| exodus_story | chatat | 1 | 0 | 0 | 0 | 0 | 1 |  |
| exodus_story | family | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| exodus_story | mishpatim | 1 | 0 | 0 | 0 | 0 | 1 |  |
| exodus_story | moadim | 1 | 0 | 0 | 0 | 0 | 1 |  |
| exodus_story | negaim | 1 | 0 | 1 | 0 | 0 | 0 |  |
| exodus_story | offerings | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| exodus_story | pesach | 1 | 1 | 1 | 0 | 0 | 0 | status |
| exodus_story | pre_sinai | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| exodus_story | sanctions | 1 | 0 | 0 | 0 | 0 | 1 |  |
| exodus_story | yovel | 1 | 0 | 0 | 0 | 0 | 1 |  |
| family | clocks | 1 | 1 | 0 | 1 | 0 | 0 | count |
| family | guardians | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| family | holiness | 1 | 1 | 0 | 0 | 1 | 0 | verdict |
| family | holiness_b | 1 | 1 | 0 | 0 | 1 | 0 | verdict |
| family | incense_shekel | 1 | 1 | 1 | 0 | 0 | 0 | value |
| family | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| family | minchah | 1 | 0 | 0 | 0 | 0 | 1 |  |
| family | mishpatim | 1 | 1 | 0 | 0 | 1 | 0 | count |
| family | mishpatim_2 | 1 | 1 | 0 | 1 | 0 | 0 | value |
| family | moadim | 1 | 0 | 0 | 0 | 0 | 1 |  |
| family | offerings | 1 | 0 | 0 | 0 | 0 | 1 |  |
| family | ordinances | 1 | 1 | 0 | 0 | 1 | 0 | procedure |
| family | persons_poor_court | 1 | 0 | 1 | 0 | 0 | 0 | verdict |
| family | pesach | 1 | 1 | 1 | 0 | 0 | 0 | status |
| family | pre_sinai | 1 | 0 | 0 | 0 | 0 | 1 |  |
| family | priesthood | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| family | sanctions | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| family | sanctuary_build | 1 | 1 | 0 | 1 | 0 | 0 | value |
| family | yovel | 1 | 1 | 0 | 0 | 1 | 0 | procedure |
| family | zelophehad | 1 | 0 | 1 | 0 | 0 | 0 |  |
| festivals_judges | calendar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| festivals_judges | covenant_at_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| festivals_judges | erection | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| festivals_judges | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| festivals_judges | holiness | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| festivals_judges | journeys | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| festivals_judges | moadim | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| festivals_judges | musafim | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| festivals_judges | opening_speech | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| festivals_judges | ordinances | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| festivals_judges | pesach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| festivals_judges | pesach_sheni | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| festivals_judges | place_name | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| festivals_judges | priesthood | 1 | 0 | 0 | 0 | 0 | 1 |  |
| festivals_judges | second_tablets | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| festivals_judges | seven_nations | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | blessing_and_curse | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | borders | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | calendar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | chatat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | courts_prophet | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | covenant_at_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | decalogue | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | family | 1 | 0 | 0 | 0 | 0 | 1 |  |
| firstfruits_ebal_curses | festivals_judges | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | food_tithe | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | good_land | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | hear_o_israel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | holiness | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | joseph | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | journeys | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | korach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| firstfruits_ebal_curses | mishpatim_3 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | naso | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | obey_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | offerings | 1 | 0 | 1 | 0 | 0 | 0 |  |
| firstfruits_ebal_curses | opening_speech | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | ordinances | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | persons_poor_court | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | place_name | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | priesthood | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | primeval | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | refuge_war_family | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | release_firstborn | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | sanctuary_build | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | second_tablets | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | seducers | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | seven_nations | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | temurah | 1 | 0 | 1 | 0 | 0 | 0 |  |
| firstfruits_ebal_curses | tochacha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| firstfruits_ebal_curses | yovel | 1 | 0 | 1 | 0 | 0 | 0 |  |
| food_tithe | calendar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| food_tithe | erection | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| food_tithe | family | 1 | 0 | 0 | 0 | 0 | 1 |  |
| food_tithe | holiness | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| food_tithe | holiness_b | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| food_tithe | korach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| food_tithe | mamre | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| food_tithe | moadim | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| food_tithe | ordinances | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| food_tithe | place_name | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| food_tithe | priesthood | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| food_tithe | primeval | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| food_tithe | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| food_tithe | second_tablets | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| food_tithe | seducers | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| food_tithe | seven_nations | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| food_tithe | shemini | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| food_tithe | temurah | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| food_tithe | yovel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| gad_reuben | bamidbar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| gad_reuben | chatat | 1 | 0 | 0 | 0 | 0 | 1 |  |
| gad_reuben | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| gad_reuben | family | 1 | 0 | 1 | 0 | 0 | 0 |  |
| gad_reuben | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| gad_reuben | sanctions | 1 | 0 | 0 | 0 | 0 | 1 |  |
| gad_reuben | second_census | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| gad_reuben | shelach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| gad_reuben | vows | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| gad_reuben | yovel | 1 | 0 | 1 | 0 | 0 | 0 | place |
| good_land | beha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| good_land | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| good_land | covenant_at_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| good_land | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| good_land | hear_o_israel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| good_land | joseph | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| good_land | mamre | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| good_land | obey_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| good_land | opening_speech | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| good_land | ordinances | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| good_land | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| good_land | seven_nations | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| good_land | shelach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| hear_o_israel | covenant_at_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| hear_o_israel | decalogue | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| hear_o_israel | erection | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| hear_o_israel | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| hear_o_israel | joseph | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| hear_o_israel | mamre | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| hear_o_israel | mekoshesh | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| hear_o_israel | obey_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| hear_o_israel | opening_speech | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| hear_o_israel | pesach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| hear_o_israel | tzav | 1 | 0 | 0 | 0 | 0 | 1 |  |
| holiness | offerings | 1 | 0 | 1 | 0 | 0 | 0 |  |
| holiness | pre_sinai | 1 | 0 | 1 | 0 | 0 | 0 |  |
| holiness | tzav | 1 | 1 | 1 | 0 | 0 | 0 | window |
| holiness | vayikra5 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| holiness | yovel | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| holiness_b | chatat | 1 | 0 | 0 | 0 | 0 | 1 |  |
| holiness_b | holiness | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| holiness_b | pre_sinai | 1 | 0 | 0 | 1 | 0 | 0 |  |
| holiness_b | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| holiness_b | tzav | 1 | 1 | 1 | 0 | 0 | 0 | place |
| holiness_b | vayikra5 | 1 | 1 | 0 | 1 | 0 | 0 | value |
| incense_shekel | calendar | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| incense_shekel | chatat | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| incense_shekel | decalogue | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| incense_shekel | guardians | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| incense_shekel | mekoshesh | 1 | 0 | 1 | 0 | 0 | 0 | the_mode |
| incense_shekel | metzora | 1 | 1 | 1 | 0 | 0 | 0 | inventory |
| incense_shekel | minchah | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| incense_shekel | mishpatim | 1 | 1 | 0 | 1 | 0 | 0 | value |
| incense_shekel | moadim | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| incense_shekel | offerings | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| incense_shekel | pesach | 1 | 0 | 0 | 0 | 0 | 1 |  |
| incense_shekel | pre_sinai | 1 | 0 | 1 | 0 | 0 | 0 |  |
| incense_shekel | priesthood | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| incense_shekel | sanctuary_build | 1 | 1 | 1 | 0 | 0 | 0 | place |
| incense_shekel | tzav | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| incense_shekel | vayikra5 | 1 | 1 | 1 | 0 | 0 | 0 | value |
| incense_shekel | vestments | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| incense_shekel | yoma | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| incense_shekel | yovel | 1 | 1 | 1 | 0 | 0 | 0 | value |
| joseph | chatat | 1 | 0 | 0 | 0 | 0 | 1 |  |
| joseph | family | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| joseph | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| joseph | minchah | 1 | 0 | 0 | 0 | 0 | 1 |  |
| joseph | mishpatim | 1 | 0 | 0 | 0 | 0 | 1 |  |
| joseph | mishpatim_2 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| joseph | mishpatim_3 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| joseph | offerings | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| joseph | pesach | 1 | 0 | 0 | 0 | 0 | 1 |  |
| joseph | pre_sinai | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| joseph | sanctions | 1 | 0 | 0 | 0 | 0 | 1 |  |
| joseph | vestments | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| joseph | yovel | 1 | 0 | 0 | 0 | 0 | 1 |  |
| journeys | balak | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| journeys | beha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| journeys | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| journeys | erection | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| journeys | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| journeys | family | 1 | 0 | 1 | 0 | 0 | 0 |  |
| journeys | gad_reuben | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| journeys | holiness | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| journeys | pesach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| journeys | sanctions | 1 | 0 | 0 | 0 | 0 | 1 |  |
| journeys | second_census | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| journeys | shelach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| journeys | tochacha | 1 | 0 | 1 | 0 | 0 | 0 |  |
| korach | bamidbar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| korach | chatat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| korach | family | 1 | 0 | 1 | 0 | 0 | 0 |  |
| korach | holiness_b | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| korach | incense_shekel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| korach | minchah | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| korach | moadim | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| korach | naso | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| korach | offerings | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| korach | pesach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| korach | priesthood | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| korach | temurah | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| korach | tzav | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| korach | vayikra5 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| korach | yovel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| korach | zelophehad | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| lev24 | offerings | 1 | 0 | 0 | 0 | 0 | 1 |  |
| mamre | chatat | 1 | 0 | 0 | 0 | 0 | 1 |  |
| mamre | family | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| mamre | guardians | 1 | 1 | 0 | 1 | 0 | 0 |  |
| mamre | incense_shekel | 1 | 0 | 0 | 0 | 0 | 1 |  |
| mamre | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| mamre | moadim | 1 | 0 | 0 | 0 | 0 | 1 |  |
| mamre | offerings | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| mamre | pesach | 1 | 0 | 0 | 0 | 0 | 1 |  |
| mamre | pre_sinai | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| mamre | sanctions | 1 | 0 | 0 | 0 | 0 | 1 |  |
| mamre | temurah | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| mamre | yovel | 1 | 0 | 0 | 0 | 0 | 1 |  |
| mekoshesh | incense_shekel | 1 | 1 | 1 | 0 | 0 | 0 | liability_and_mode |
| mekoshesh | pre_sinai | 1 | 0 | 1 | 0 | 0 | 0 |  |
| metzora | chatat | 1 | 1 | 1 | 0 | 0 | 0 | value |
| metzora | minchah | 1 | 1 | 1 | 0 | 0 | 0 | place |
| metzora | negaim | 1 | 0 | 1 | 0 | 0 | 0 |  |
| metzora | offerings | 1 | 1 | 1 | 0 | 0 | 0 | place |
| metzora | tzav | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| metzora | vayikra5 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| midian | balak | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| midian | bamidbar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| midian | beha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| midian | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| midian | clocks | 1 | 0 | 0 | 0 | 0 | 1 |  |
| midian | incense_shekel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| midian | sanctions | 1 | 0 | 0 | 0 | 0 | 1 |  |
| midian | shemini | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| minchah | moadim | 1 | 0 | 0 | 1 | 0 | 0 |  |
| minchah | offerings | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| minchah | vayikra5 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| mishpatim | family | 1 | 0 | 0 | 0 | 1 | 0 |  |
| mishpatim | incense_shekel | 1 | 0 | 0 | 1 | 0 | 0 | value |
| mishpatim | lev24 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| mishpatim_2 | family | 1 | 0 | 0 | 1 | 0 | 0 |  |
| mishpatim_2 | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| mishpatim_3 | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| mishpatim_3 | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moadim | calendar | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| moadim | chatat | 1 | 0 | 1 | 0 | 0 | 0 |  |
| moadim | minchah | 1 | 1 | 1 | 0 | 0 | 0 | value |
| moadim | offerings | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| moadim | pesach | 1 | 1 | 1 | 0 | 0 | 0 | window |
| moadim | pre_sinai | 1 | 0 | 0 | 1 | 0 | 0 |  |
| moadim | yovel | 1 | 0 | 0 | 0 | 0 | 1 |  |
| moses_death | beha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | blessing_of_moses | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | courts_prophet | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | covenant_return_charge | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | erection | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | family | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | gad_reuben | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | hear_o_israel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | joseph | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | journeys | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | mamre | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | naso | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | obey_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | opening_speech | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | second_tablets | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | shelach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | song_charge_nebo | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| moses_death | zelophehad | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| musafim | calendar | 1 | 0 | 1 | 0 | 0 | 0 |  |
| musafim | chatat | 1 | 0 | 1 | 0 | 0 | 0 |  |
| musafim | incense_shekel | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| musafim | minchah | 1 | 1 | 1 | 0 | 0 | 0 | value |
| musafim | moadim | 1 | 1 | 1 | 0 | 0 | 0 | window |
| musafim | offerings | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| musafim | pesach | 1 | 0 | 1 | 0 | 0 | 0 |  |
| musafim | pre_sinai | 1 | 0 | 1 | 0 | 0 | 0 |  |
| musafim | shelach | 1 | 1 | 1 | 0 | 0 | 0 | value |
| musafim | yoma | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| naso | bamidbar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| naso | chatat | 1 | 0 | 1 | 0 | 0 | 0 |  |
| naso | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| naso | clocks | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| naso | family | 1 | 0 | 0 | 0 | 0 | 1 |  |
| naso | incense_shekel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| naso | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| naso | metzora | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| naso | minchah | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| naso | negaim | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| naso | offerings | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| naso | pesach | 1 | 0 | 0 | 0 | 0 | 1 |  |
| naso | priesthood | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| naso | tzav | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| naso | vayikra5 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| negaim | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| negaim | pre_sinai | 1 | 0 | 0 | 0 | 0 | 1 |  |
| negaim | yovel | 1 | 0 | 1 | 0 | 0 | 0 | place |
| not_righteousness | beha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| not_righteousness | chatat | 1 | 0 | 0 | 0 | 0 | 1 |  |
| not_righteousness | covenant_at_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| not_righteousness | erection | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| not_righteousness | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| not_righteousness | family | 1 | 0 | 0 | 0 | 0 | 1 |  |
| not_righteousness | good_land | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| not_righteousness | hear_o_israel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| not_righteousness | obey_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| not_righteousness | opening_speech | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| not_righteousness | seven_nations | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| not_righteousness | shelach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| not_righteousness | shemini_day | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| obey_horeb | balak | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| obey_horeb | borders | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| obey_horeb | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| obey_horeb | decalogue | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| obey_horeb | erection | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| obey_horeb | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| obey_horeb | family | 1 | 0 | 0 | 0 | 0 | 1 |  |
| obey_horeb | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| obey_horeb | mishpatim | 1 | 0 | 0 | 0 | 0 | 1 |  |
| obey_horeb | opening_speech | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| obey_horeb | pre_sinai | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| obey_horeb | primeval | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| obey_horeb | refuge | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| obey_horeb | sanctions | 1 | 0 | 0 | 0 | 0 | 1 |  |
| obey_horeb | tochacha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| offerings | pesach | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| opening_speech | balak | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| opening_speech | bamidbar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| opening_speech | beha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| opening_speech | borders | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| opening_speech | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| opening_speech | erection | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| opening_speech | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| opening_speech | gad_reuben | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| opening_speech | holiness | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| opening_speech | joseph | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| opening_speech | journeys | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| opening_speech | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| opening_speech | mamre | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| opening_speech | offerings | 1 | 0 | 0 | 0 | 0 | 1 |  |
| opening_speech | ordinances | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| opening_speech | pre_sinai | 1 | 0 | 0 | 0 | 0 | 1 |  |
| opening_speech | primeval | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| opening_speech | refuge | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| opening_speech | sanctions | 1 | 0 | 0 | 0 | 0 | 1 |  |
| opening_speech | second_census | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| opening_speech | shelach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| opening_speech | zelophehad | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| ordinances | decalogue | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| ordinances | family | 1 | 0 | 0 | 0 | 0 | 1 |  |
| ordinances | holiness | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| ordinances | holiness_b | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| ordinances | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| ordinances | offerings | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| ordinances | pesach | 1 | 1 | 1 | 0 | 0 | 0 | status |
| ordinances | priesthood | 1 | 0 | 0 | 0 | 1 | 0 |  |
| ordinances | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| ordinances | yovel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | balak | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | beha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | courts_prophet | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | covenant_at_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | family | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | festivals_judges | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | good_land | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | hear_o_israel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | holiness | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | holiness_b | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | joseph | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | lev24 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | mekoshesh | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | metzora | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | mishpatim | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | mishpatim_2 | 1 | 0 | 1 | 0 | 0 | 0 | value |
| persons_poor_court | musafim | 1 | 0 | 1 | 0 | 0 | 0 | value |
| persons_poor_court | naso | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | negaim | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | offerings | 1 | 0 | 0 | 0 | 0 | 1 |  |
| persons_poor_court | ordinances | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | pesach | 1 | 0 | 0 | 0 | 0 | 1 |  |
| persons_poor_court | place_name | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | pre_sinai | 1 | 0 | 0 | 0 | 0 | 1 |  |
| persons_poor_court | priesthood | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | primeval | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | refuge_war_family | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | release_firstborn | 1 | 0 | 1 | 0 | 0 | 0 | value |
| persons_poor_court | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | second_tablets | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | seducers | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | seven_nations | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | vows | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | yovel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| persons_poor_court | zelophehad | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| pesach | moadim | 1 | 0 | 1 | 0 | 0 | 0 |  |
| pesach | offerings | 1 | 0 | 0 | 0 | 0 | 1 |  |
| pesach | pre_sinai | 1 | 0 | 1 | 0 | 0 | 0 |  |
| pesach_sheni | moadim | 1 | 0 | 1 | 0 | 0 | 0 | window |
| pesach_sheni | pesach | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| place_name | beha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| place_name | blessing_and_curse | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| place_name | borders | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| place_name | calendar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| place_name | covenant_at_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| place_name | erection | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| place_name | family | 1 | 0 | 0 | 0 | 0 | 1 |  |
| place_name | good_land | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| place_name | hear_o_israel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| place_name | journeys | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| place_name | korach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| place_name | obey_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| place_name | offerings | 1 | 0 | 1 | 0 | 0 | 0 |  |
| place_name | ordinances | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| place_name | pre_sinai | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| place_name | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| place_name | seven_nations | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| place_name | shemini_day | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| place_name | temurah | 1 | 0 | 0 | 0 | 0 | 1 |  |
| place_name | tochacha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| place_name | yovel | 1 | 0 | 0 | 0 | 0 | 1 |  |
| pre_sinai | calendar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| pre_sinai | clocks | 1 | 1 | 1 | 0 | 0 | 0 | count |
| pre_sinai | decalogue | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| pre_sinai | erection | 1 | 1 | 0 | 1 | 0 | 0 | procedure |
| pre_sinai | holiness | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| pre_sinai | holiness_b | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| pre_sinai | incense_shekel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| pre_sinai | mishpatim | 1 | 1 | 0 | 1 | 0 | 0 | count |
| pre_sinai | moadim | 1 | 1 | 0 | 1 | 0 | 0 | procedure |
| pre_sinai | offerings | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| pre_sinai | ordinances | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| pre_sinai | pesach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| pre_sinai | priesthood | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| pre_sinai | sanctions | 1 | 1 | 0 | 1 | 0 | 0 | procedure |
| pre_sinai | tochacha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| pre_sinai | tzav | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| pre_sinai | yoma | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| pre_sinai | yovel | 1 | 1 | 0 | 0 | 1 | 0 | status |
| priesthood | clocks | 1 | 1 | 1 | 0 | 0 | 0 | status |
| priesthood | holiness_b | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| priesthood | incense_shekel | 1 | 0 | 1 | 0 | 0 | 0 | verdict |
| priesthood | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| priesthood | minchah | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| priesthood | offerings | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| priesthood | ordinances | 1 | 1 | 0 | 1 | 0 | 0 | window |
| priesthood | pesach | 1 | 0 | 0 | 0 | 0 | 1 |  |
| priesthood | pre_sinai | 1 | 0 | 1 | 0 | 0 | 0 |  |
| priesthood | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| priesthood | tzav | 1 | 0 | 0 | 0 | 0 | 1 |  |
| priesthood | vayikra5 | 1 | 1 | 0 | 1 | 0 | 0 | value |
| primeval | chatat | 1 | 0 | 0 | 0 | 0 | 1 |  |
| primeval | family | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| primeval | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| primeval | minchah | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| primeval | negaim | 1 | 0 | 0 | 1 | 0 | 0 |  |
| primeval | offerings | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| primeval | pre_sinai | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| primeval | priesthood | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| primeval | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| primeval | shemini | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| primeval | temurah | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| primeval | yovel | 1 | 0 | 1 | 0 | 0 | 0 |  |
| refuge | balak | 1 | 0 | 0 | 0 | 0 | 1 |  |
| refuge | bamidbar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge | borders | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge | family | 1 | 0 | 1 | 0 | 0 | 0 |  |
| refuge | gad_reuben | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge | journeys | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge | lev24 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge | mishpatim | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge | mishpatim_3 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge | naso | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge | pre_sinai | 1 | 0 | 1 | 0 | 0 | 0 |  |
| refuge | priesthood | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge | primeval | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge | second_census | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge | shelach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge | yovel | 1 | 0 | 1 | 0 | 0 | 0 | place |
| refuge | zelophehad | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | balak | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | chatat | 1 | 0 | 0 | 0 | 0 | 1 |  |
| refuge_war_family | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | courts_prophet | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | family | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | festivals_judges | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | good_land | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | incense_shekel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | lev24 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | mamre | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | mekoshesh | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | midian | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | obey_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | opening_speech | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | ordinances | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | pesach | 1 | 0 | 0 | 0 | 0 | 1 |  |
| refuge_war_family | place_name | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | pre_sinai | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | primeval | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | refuge | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | release_firstborn | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | seducers | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | seven_nations | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| refuge_war_family | zelophehad | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| release_firstborn | blessing_and_curse | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| release_firstborn | calendar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| release_firstborn | covenant_at_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| release_firstborn | erection | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| release_firstborn | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| release_firstborn | family | 1 | 0 | 0 | 0 | 0 | 1 |  |
| release_firstborn | food_tithe | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| release_firstborn | good_land | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| release_firstborn | holiness | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| release_firstborn | korach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| release_firstborn | metzora | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| release_firstborn | mishpatim | 1 | 0 | 1 | 0 | 0 | 0 | value |
| release_firstborn | mishpatim_2 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| release_firstborn | mishpatim_3 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| release_firstborn | ordinances | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| release_firstborn | pesach | 1 | 0 | 1 | 0 | 0 | 0 |  |
| release_firstborn | place_name | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| release_firstborn | priesthood | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| release_firstborn | primeval | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| release_firstborn | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| release_firstborn | seducers | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| release_firstborn | temurah | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| release_firstborn | yovel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| sanctions | chatat | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| sanctions | clocks | 1 | 1 | 1 | 0 | 0 | 0 | status |
| sanctions | offerings | 1 | 1 | 1 | 0 | 0 | 0 | window |
| sanctions | pre_sinai | 1 | 0 | 0 | 1 | 0 | 0 |  |
| sanctions | shemini | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| sanctuary_build | chatat | 1 | 1 | 0 | 1 | 0 | 0 | place |
| sanctuary_build | incense_shekel | 1 | 0 | 1 | 0 | 0 | 0 | procedure |
| sanctuary_build | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| sanctuary_build | offerings | 1 | 1 | 1 | 0 | 0 | 0 | place |
| sanctuary_build | ordinances | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| sanctuary_build | priesthood | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| sanctuary_build | tzav | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| second_census | balak | 1 | 1 | 1 | 0 | 0 | 0 | count |
| second_census | bamidbar | 1 | 1 | 1 | 0 | 0 | 0 | count |
| second_census | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_census | family | 1 | 0 | 1 | 0 | 0 | 0 |  |
| second_census | joseph | 1 | 1 | 1 | 0 | 0 | 0 | count |
| second_census | korach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_census | moadim | 1 | 0 | 0 | 0 | 0 | 1 |  |
| second_census | offerings | 1 | 0 | 0 | 0 | 0 | 1 |  |
| second_census | pesach | 1 | 0 | 0 | 0 | 0 | 1 |  |
| second_census | shelach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_census | shemini_day | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_census | zelophehad | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_tablets | bamidbar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_tablets | beha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_tablets | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_tablets | covenant_at_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_tablets | erection | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_tablets | family | 1 | 0 | 0 | 0 | 0 | 1 |  |
| second_tablets | good_land | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_tablets | hear_o_israel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_tablets | holiness_b | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_tablets | joseph | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_tablets | journeys | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_tablets | korach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_tablets | naso | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_tablets | not_righteousness | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_tablets | obey_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_tablets | offerings | 1 | 0 | 0 | 0 | 0 | 1 |  |
| second_tablets | ordinances | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_tablets | pre_sinai | 1 | 0 | 0 | 0 | 0 | 1 |  |
| second_tablets | priesthood | 1 | 0 | 0 | 0 | 0 | 1 |  |
| second_tablets | sanctuary_build | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| second_tablets | seven_nations | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | balak | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | beha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | blessing_and_curse | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | covenant_at_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | erection | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | good_land | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | hear_o_israel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | holiness | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | lev24 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | mamre | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | mekoshesh | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | not_righteousness | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | obey_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | ordinances | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | place_name | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | second_tablets | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | seven_nations | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seducers | temurah | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| sequence | balak | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | bamidbar | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | beha | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | blessing_and_curse | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | blessing_of_moses | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | borders | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | calendar | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | chatat | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | chukat | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | clocks | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | courts_prophet | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | covenant_at_horeb | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | covenant_return_charge | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | decalogue | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | erection | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | exodus_story | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | family | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | festivals_judges | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | firstfruits_ebal_curses | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | food_tithe | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | gad_reuben | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | good_land | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | hear_o_israel | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | holiness | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | holiness_b | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | incense_shekel | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | joseph | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | journeys | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | korach | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | lev24 | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | mamre | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | mekoshesh | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | metzora | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | midian | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | minchah | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | mishpatim | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | mishpatim_2 | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | mishpatim_3 | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | moadim | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | moses_death | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | musafim | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | naso | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | negaim | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | not_righteousness | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | obey_horeb | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | offerings | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | opening_speech | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | ordinances | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | persons_poor_court | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | pesach | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | pesach_sheni | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | place_name | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | pre_sinai | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | priesthood | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | primeval | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | refuge | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | refuge_war_family | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | release_firstborn | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | sanctions | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | sanctuary_build | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | second_census | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | second_tablets | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | seducers | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | seven_nations | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | shelach | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | shemini | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | shemini_day | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | song_charge_nebo | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | temurah | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | tochacha | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | tzav | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | vayikra5 | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | vestments | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | vows | 1 | 1 | 0 | 0 | 0 | 0 |  |
| sequence | yoma | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | yovel | 1 | 1 | 0 | 0 | 0 | 0 | procedure |
| sequence | zelophehad | 1 | 1 | 0 | 0 | 0 | 0 |  |
| seven_nations | balak | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seven_nations | covenant_at_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seven_nations | decalogue | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seven_nations | erection | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seven_nations | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seven_nations | hear_o_israel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seven_nations | joseph | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seven_nations | journeys | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seven_nations | mamre | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seven_nations | obey_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seven_nations | opening_speech | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seven_nations | ordinances | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| seven_nations | sanctions | 1 | 0 | 0 | 0 | 0 | 1 |  |
| seven_nations | shemini | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| shelach | bamidbar | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| shelach | chatat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| shelach | korach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| shelach | minchah | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| shelach | moadim | 1 | 0 | 0 | 0 | 0 | 1 |  |
| shelach | offerings | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| shelach | pesach | 1 | 0 | 0 | 0 | 0 | 1 |  |
| shelach | priesthood | 1 | 0 | 0 | 0 | 0 | 1 |  |
| shelach | sanctions | 1 | 0 | 0 | 0 | 0 | 1 |  |
| shemini_day | chatat | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| shemini_day | minchah | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| shemini_day | offerings | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| shemini_day | tzav | 1 | 1 | 1 | 0 | 0 | 0 | status |
| song_charge_nebo | balak | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | beha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | blessing_and_curse | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | borders | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | chukat | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | courts_prophet | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | covenant_at_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | covenant_return_charge | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | decalogue | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | erection | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | exodus_story | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | family | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | festivals_judges | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | firstfruits_ebal_curses | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | food_tithe | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | gad_reuben | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | good_land | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | hear_o_israel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | holiness | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | incense_shekel | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | journeys | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | mamre | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | mekoshesh | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | moadim | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | naso | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | not_righteousness | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | obey_horeb | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | offerings | 1 | 0 | 0 | 0 | 0 | 1 |  |
| song_charge_nebo | opening_speech | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | ordinances | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | persons_poor_court | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | pre_sinai | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | primeval | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | refuge | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | refuge_war_family | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | second_tablets | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | seducers | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | seven_nations | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | shelach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | tochacha | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | vayikra5 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | vows | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| song_charge_nebo | yovel | 1 | 0 | 0 | 0 | 0 | 1 |  |
| temurah | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| temurah | pesach | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| temurah | yovel | 1 | 1 | 1 | 0 | 0 | 0 | value |
| tochacha | offerings | 1 | 0 | 0 | 0 | 0 | 1 |  |
| tochacha | pesach | 1 | 0 | 0 | 0 | 0 | 1 |  |
| tochacha | pre_sinai | 1 | 0 | 1 | 0 | 0 | 0 |  |
| tzav | chatat | 1 | 0 | 1 | 0 | 0 | 0 |  |
| tzav | incense_shekel | 1 | 0 | 1 | 0 | 0 | 0 | procedure |
| tzav | minchah | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| tzav | offerings | 1 | 1 | 1 | 0 | 0 | 0 | inventory |
| tzav | pesach | 1 | 0 | 0 | 0 | 0 | 1 |  |
| vayikra5 | chatat | 1 | 1 | 1 | 0 | 0 | 0 | value |
| vayikra5 | incense_shekel | 1 | 0 | 1 | 0 | 0 | 0 | value |
| vayikra5 | minchah | 1 | 1 | 1 | 0 | 0 | 0 | place |
| vayikra5 | offerings | 1 | 0 | 1 | 0 | 0 | 0 |  |
| vayikra5 | tzav | 1 | 1 | 1 | 0 | 0 | 0 | place |
| vayikra5 | yovel | 1 | 0 | 1 | 0 | 0 | 0 |  |
| vestments | incense_shekel | 1 | 0 | 1 | 0 | 0 | 0 | inventory |
| vestments | ordinances | 1 | 1 | 0 | 1 | 0 | 0 | verdict |
| vestments | priesthood | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| vestments | sanctuary_build | 1 | 1 | 1 | 0 | 0 | 0 | inventory |
| vestments | yoma | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| vows | moadim | 1 | 1 | 1 | 0 | 0 | 0 | value |
| vows | musafim | 1 | 1 | 1 | 0 | 0 | 0 | value |
| vows | naso | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| vows | ordinances | 1 | 0 | 1 | 0 | 0 | 0 |  |
| vows | priesthood | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| vows | vayikra5 | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| yoma | chatat | 1 | 1 | 1 | 0 | 0 | 0 | status |
| yoma | incense_shekel | 1 | 0 | 1 | 0 | 0 | 0 | procedure |
| yoma | lev24 | 1 | 0 | 0 | 0 | 0 | 1 |  |
| yoma | moadim | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| yoma | offerings | 1 | 1 | 1 | 0 | 0 | 0 | procedure |
| yoma | pre_sinai | 1 | 0 | 1 | 0 | 0 | 0 |  |
| yovel | calendar | 1 | 0 | 1 | 0 | 0 | 0 |  |
| yovel | family | 1 | 0 | 0 | 0 | 1 | 0 |  |
| yovel | incense_shekel | 1 | 0 | 1 | 0 | 0 | 0 | value |
| yovel | pre_sinai | 1 | 0 | 1 | 0 | 0 | 0 |  |
| yovel | tochacha | 1 | 1 | 0 | 1 | 0 | 0 | procedure |
| zelophehad | family | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| zelophehad | sanctions | 1 | 1 | 1 | 0 | 0 | 0 | verdict |
| zelophehad | yovel | 1 | 0 | 1 | 0 | 0 | 0 |  |

## 7b. The runners — one row per compiled span

| runner | span | edges out | edges in | imports of other runners | lines | probes (Hebrew tokens verified before the run) | cell() calls |
|---|---|---|---|---|---|---|---|
| balak | Numbers 22:1-41; Numbers 23:1-30; Numbers 24:1-25; Numbers 25:1-19 | 14 | 14 | 12 | 950 | 102 | 0 |
| bamidbar | Numbers 1:1-54; Numbers 2:1-34; Numbers 3:1-51; Numbers 4:1-20 | 6 | 14 | 3 | 700 | 36 | 0 |
| beha | Numbers 8:1-26; Numbers 10:1-36; Numbers 11:1-35; Numbers 12:1-16 | 10 | 13 | 6 | 1112 | 79 | 0 |
| blessing_and_curse | Deuteronomy 11:1-32 | 15 | 8 | 14 | 973 | 0 | 0 |
| blessing_of_moses | Deuteronomy 33:1-29 | 42 | 2 | 39 | 1156 | 0 | 0 |
| borders | Numbers 34:1-29 | 11 | 9 | 9 | 918 | 123 | 0 |
| calendar | Exodus 23:10-19 | 3 | 13 | 2 | 384 | 13 | 0 |
| chatat | Leviticus 4:1-35; Leviticus 10:8-20 | 6 | 27 | 4 | 1411 | 57 | 176 |
| chukat | Numbers 19:1-22; Numbers 20:1-29; Numbers 21:1-35 | 12 | 21 | 9 | 1353 | 142 | 0 |
| clocks | Leviticus 12:1-8; Leviticus 15:1-33 | 5 | 8 | 4 | 1289 | 57 | 161 |
| courts_prophet | Deuteronomy 17:1-20; Deuteronomy 18:1-22 | 21 | 8 | 20 | 1047 | 0 | 0 |
| covenant_at_horeb | Deuteronomy 5:1-33 | 11 | 16 | 11 | 771 | 0 | 0 |
| covenant_return_charge | Deuteronomy 29:1-28; Deuteronomy 30:1-20; Deuteronomy 31:1-30 | 37 | 4 | 33 | 1567 | 0 | 0 |
| decalogue | Exodus 20:1-17 | 1 | 10 | 0 | 293 | 7 | 0 |
| erection | Exodus 24:1-18; Exodus 31:1-11; Exodus 31:18-18; Exodus 32:1-35; Exodus 33:1-23; Exodus 3… | 17 | 20 | 11 | 1806 | 96 | 301 |
| exodus_story | Exodus 1:1-22; Exodus 2:1-25; Exodus 3:1-22; Exodus 4:1-31; Exodus 5:1-23; Exodus 6:1-30;… | 10 | 20 | 4 | 745 | 90 | 128 |
| family | Genesis 23:1-20; Genesis 24:1-67; Genesis 32:25-33; Genesis 38:1-30; Genesis 48:1-22; Gen… | 20 | 33 | 13 | 1403 | 112 | 235 |
| festivals_judges | Deuteronomy 16:1-22 | 16 | 8 | 15 | 875 | 0 | 0 |
| firstfruits_ebal_curses | Deuteronomy 26:1-19; Deuteronomy 27:1-26; Deuteronomy 28:1-69 | 39 | 4 | 34 | 1481 | 0 | 0 |
| food_tithe | Deuteronomy 14:1-29 | 19 | 5 | 18 | 1267 | 0 | 0 |
| gad_reuben | Numbers 32:1-42 | 10 | 9 | 5 | 983 | 121 | 0 |
| good_land | Deuteronomy 8:1-20 | 13 | 14 | 13 | 874 | 0 | 0 |
| guardians | Exodus 22:6-14 | 0 | 3 | 0 | 218 | 10 | 0 |
| hear_o_israel | Deuteronomy 6:1-25 | 11 | 14 | 10 | 710 | 0 | 0 |
| holiness | Leviticus 19:1-18 | 5 | 15 | 3 | 1264 | 41 | 160 |
| holiness_b | Leviticus 19:19-37 | 6 | 10 | 4 | 1274 | 45 | 174 |
| incense_shekel | Exodus 29:1-46; Exodus 30:1-38; Exodus 31:12-17; Exodus 35:1-3 | 19 | 23 | 16 | 1794 | 61 | 315 |
| joseph | Genesis 32:1-33; Genesis 33:1-20; Genesis 34:1-31; Genesis 35:1-29; Genesis 36:1-43; Gene… | 13 | 11 | 6 | 1993 | 442 | 306 |
| journeys | Numbers 33:1-56 | 13 | 13 | 10 | 863 | 111 | 0 |
| korach | Numbers 16:1-35; Numbers 17:1-28; Numbers 18:1-32 | 16 | 13 | 15 | 1091 | 100 | 0 |
| lev24 | Leviticus 24:10-23 | 1 | 29 | 0 | 395 | 21 | 0 |
| mamre | Genesis 18:1-33; Genesis 19:1-38; Genesis 20:1-18; Genesis 22:1-24; Genesis 25:1-34; Gene… | 12 | 13 | 5 | 1833 | 387 | 240 |
| mekoshesh | Numbers 15:32-36 | 2 | 9 | 1 | 490 | 17 | 0 |
| metzora | Leviticus 14:1-32 | 6 | 6 | 5 | 690 | 39 | 84 |
| midian | Numbers 31:1-54 | 8 | 3 | 6 | 1073 | 112 | 0 |
| minchah | Leviticus 1:14-17; Leviticus 2:1-16 | 3 | 20 | 2 | 837 | 66 | 102 |
| mishpatim | Exodus 21:1-37; Exodus 22:1-16 | 3 | 11 | 1 | 294 | 26 | 0 |
| mishpatim_2 | Exodus 21:22-22; Exodus 21:26-27; Exodus 22:15-16 | 2 | 5 | 0 | 182 | 6 | 0 |
| mishpatim_3 | Exodus 21:7-11; Exodus 21:13-15; Exodus 21:17-17; Exodus 21:20-21; Exodus 22:1-2 | 2 | 6 | 1 | 544 | 36 | 40 |
| moadim | Leviticus 23:1-44 | 7 | 23 | 4 | 612 | 35 | 58 |
| moses_death | Deuteronomy 34:1-12 | 20 | 1 | 20 | 909 | 0 | 0 |
| musafim | Numbers 28:1-31; Numbers 29:1-39 | 10 | 5 | 6 | 963 | 54 | 0 |
| naso | Numbers 4:21-49; Numbers 5:1-31; Numbers 6:1-27; Numbers 7:1-89 | 15 | 11 | 11 | 1588 | 46 | 0 |
| negaim | Leviticus 13:1-59; Leviticus 14:33-57 | 3 | 7 | 0 | 448 | 22 | 0 |
| not_righteousness | Deuteronomy 9:1-29 | 13 | 6 | 11 | 923 | 0 | 0 |
| obey_horeb | Deuteronomy 4:1-49 | 15 | 17 | 11 | 816 | 0 | 0 |
| offerings | Leviticus 1:1-13; Leviticus 3:1-17 | 1 | 43 | 1 | 576 | 50 | 52 |
| opening_speech | Numbers 27:12-23; Deuteronomy 1:1-46; Deuteronomy 2:1-37; Deuteronomy 3:1-29 | 22 | 15 | 18 | 1378 | 164 | 0 |
| ordinances | Exodus 20:19-26; Exodus 22:17-30; Exodus 23:1-9; Exodus 23:20-33 | 10 | 24 | 7 | 1050 | 37 | 137 |
| persons_poor_court | Deuteronomy 22:1-29; Deuteronomy 23:1-26; Deuteronomy 24:1-22; Deuteronomy 25:1-19 | 36 | 5 | 33 | 1521 | 0 | 0 |
| pesach | Exodus 12:1-51; Exodus 13:1-16 | 3 | 31 | 0 | 521 | 18 | 0 |
| pesach_sheni | Numbers 9:1-14 | 2 | 2 | 1 | 428 | 17 | 0 |
| place_name | Deuteronomy 12:1-31 | 21 | 11 | 17 | 1056 | 0 | 0 |
| pre_sinai | Genesis 1:1-31; Genesis 2:1-3; Genesis 2:16-17; Genesis 2:24-24; Genesis 9:1-17; Genesis … | 18 | 35 | 18 | 1347 | 75 | 219 |
| priesthood | Leviticus 21:1-24; Leviticus 22:1-33; Leviticus 24:1-9 | 12 | 25 | 7 | 1521 | 58 | 224 |
| primeval | Genesis 2:4-15; Genesis 2:18-23; Genesis 2:25-25; Genesis 3:1-24; Genesis 4:1-26; Genesis… | 12 | 13 | 8 | 1122 | 137 | 227 |
| refuge | Numbers 35:1-34 | 19 | 7 | 15 | 883 | 84 | 0 |
| refuge_war_family | Deuteronomy 19:1-21; Deuteronomy 20:1-20; Deuteronomy 21:1-23 | 25 | 6 | 23 | 1138 | 0 | 0 |
| release_firstborn | Deuteronomy 15:1-23 | 23 | 7 | 21 | 1434 | 0 | 0 |
| sanctions | Leviticus 17:1-16; Leviticus 18:1-30; Leviticus 20:1-27 | 5 | 37 | 4 | 1926 | 67 | 210 |
| sanctuary_build | Exodus 25:1-40; Exodus 26:1-37; Exodus 27:1-21; Exodus 35:30-35; Exodus 36:1-38; Exodus 3… | 7 | 9 | 5 | 1286 | 44 | 267 |
| second_census | Numbers 25:19-19; Numbers 26:1-65 | 12 | 8 | 8 | 800 | 35 | 0 |
| second_tablets | Deuteronomy 10:1-22 | 21 | 12 | 17 | 1039 | 0 | 0 |
| seducers | Deuteronomy 13:1-19 | 20 | 9 | 20 | 1009 | 0 | 0 |
| sequence | (no span — the sequence) | 77 | 0 | 87 | 4052 | 0 | 0 |
| seven_nations | Deuteronomy 7:1-26 | 14 | 16 | 13 | 828 | 0 | 0 |
| shelach | Numbers 13:1-33; Numbers 14:1-45; Numbers 15:1-31 | 9 | 15 | 5 | 1143 | 86 | 0 |
| shemini | Leviticus 11:1-47 | 0 | 6 | 0 | 257 | 16 | 0 |
| shemini_day | Leviticus 9:1-24 | 4 | 5 | 4 | 916 | 24 | 113 |
| song_charge_nebo | Deuteronomy 32:1-52 | 44 | 3 | 42 | 1501 | 0 | 0 |
| temurah | Leviticus 27:9-15; Leviticus 27:26-34 | 3 | 10 | 2 | 534 | 39 | 54 |
| tochacha | Leviticus 26:1-46 | 3 | 10 | 0 | 734 | 55 | 44 |
| tzav | Leviticus 6:1-23; Leviticus 7:1-38; Leviticus 8:1-36 | 5 | 15 | 2 | 891 | 19 | 0 |
| vayikra5 | Leviticus 5:1-26 | 6 | 14 | 3 | 671 | 18 | 0 |
| vestments | Exodus 28:1-43; Exodus 39:1-43 | 5 | 7 | 4 | 1122 | 38 | 205 |
| vows | Numbers 30:1-17 | 6 | 4 | 5 | 1186 | 55 | 0 |
| yoma | Leviticus 16:1-34 | 6 | 6 | 6 | 418 | 14 | 23 |
| yovel | Leviticus 25:1-55; Leviticus 27:1-8; Leviticus 27:16-25 | 5 | 27 | 1 | 1329 | 82 | 112 |
| zelophehad | Numbers 27:1-11; Numbers 36:1-12 | 3 | 11 | 2 | 638 | 39 | 0 |

## 8. The pointer formulas — "as the LORD commanded", "as prescribed", "one law" at their verses

*RUN_CITATION*: a narrated act citing its spec. *INTERNAL*: the pointer resolves inside the same span. *CALL*: resolves to another runner, live. *PARAMETER*: points at a quantity. *False*: the form without the sense.

| verse | form | runner | disposition | link |
|---|---|---|---|---|
| Num 22:8 | AS_WHEN | balak | INTERNAL | reference |
| Num 23:2 | AS_WHEN | balak | INTERNAL | reference |
| Num 23:30 | AS_WHEN | balak | INTERNAL | reference |
| Num 1:19 | AS_WHEN | bamidbar | RUN_CITATION | reference |
| Num 2:17 | AS_WHEN | bamidbar | INTERNAL | reference |
| Num 2:33 | AS_WHEN | bamidbar | RUN_CITATION | reference |
| Num 3:16 | AS_WHEN | bamidbar | RUN_CITATION | reference |
| Num 3:42 | AS_WHEN | bamidbar | RUN_CITATION | reference |
| Num 3:51 | AS_WHEN | bamidbar | RUN_CITATION | reference |
| Num 11:12 | AS_WHEN | beha | INTERNAL | reference |
| Num 8:22 | AS_WHEN | beha | RUN_CITATION | reference |
| Num 8:3 | AS_WHEN | beha | RUN_CITATION | reference |
| Deut 11:25 | AS_WHEN | blessing_and_curse | RUN_CITATION | reference |
| Exod 23:15 | AS_WHEN | calendar | CALL | reference |
| Lev 10:15 | AS_WHEN | chatat | CALL | reference |
| Lev 10:18 | AS_WHEN | chatat | CALL | reference |
| Lev 4:10 | AS_WHEN | chatat | CALL | reference |
| Lev 4:20 | AS_WHEN | chatat | INTERNAL | reference |
| Lev 4:21 | AS_WHEN | chatat | INTERNAL | reference |
| Lev 4:26 | LIKE_OFFERING | chatat | CALL | reference |
| Lev 4:31 | AS_WHEN | chatat | CALL | reference |
| Lev 4:35 | AS_WHEN | chatat | CALL | reference |
| Num 20:27 | AS_WHEN | chukat | INTERNAL | reference |
| Num 20:9 | AS_WHEN | chukat | INTERNAL | reference |
| Num 21:34 | AS_WHEN | chukat | INTERNAL | reference |
| Deut 18:2 | AS_WHEN | courts_prophet | RUN_CITATION | reference |
| Deut 5:12 | AS_WHEN | covenant_at_horeb | RUN_CITATION | reference |
| Deut 5:16 | AS_WHEN | covenant_at_horeb | RUN_CITATION | reference |
| Deut 5:32 | AS_WHEN | covenant_at_horeb | RUN_CITATION | reference |
| Deut 29:12 | AS_WHEN | covenant_return_charge | RUN_CITATION | reference |
| Deut 30:9 | AS_WHEN | covenant_return_charge | False | none |
| Deut 31:3 | AS_WHEN | covenant_return_charge | RUN_CITATION | reference |
| Deut 31:4 | AS_WHEN | covenant_return_charge | RUN_CITATION | reference |
| Exod 32:19 | AS_WHEN | erection | False | none |
| Exod 33:11 | AS_WHEN | erection | False | none |
| Exod 34:4 | AS_WHEN | erection | RUN_CITATION | reference |
| Exod 40:15 | AS_WHEN | erection | INTERNAL | reference |
| Exod 40:19 | AS_WHEN | erection | CALL | reference |
| Exod 40:21 | AS_WHEN | erection | CALL | reference |
| Exod 40:23 | AS_WHEN | erection | CALL | reference |
| Exod 40:25 | AS_WHEN | erection | CALL | reference |
| Exod 40:27 | AS_WHEN | erection | CALL | reference |
| Exod 40:29 | AS_WHEN | erection | CALL | reference |
| Exod 40:32 | AS_WHEN | erection | CALL | reference |
| Exod 10:10 | AS_WHEN | exodus_story | INTERNAL | reference |
| Exod 12:32 | AS_WHEN | exodus_story | INTERNAL | reference |
| Exod 12:50 | AS_WHEN | exodus_story | RUN_CITATION | reference |
| Exod 16:24 | AS_WHEN | exodus_story | INTERNAL | reference |
| Exod 16:34 | AS_WHEN | exodus_story | INTERNAL | reference |
| Exod 17:10 | AS_WHEN | exodus_story | INTERNAL | reference |
| Exod 17:11 | AS_WHEN | exodus_story | INTERNAL | reference |
| Exod 1:17 | AS_WHEN | exodus_story | INTERNAL | reference |
| Exod 2:14 | AS_WHEN | exodus_story | INTERNAL | reference |
| Exod 5:13 | AS_WHEN | exodus_story | INTERNAL | reference |
| Exod 7:10 | AS_WHEN | exodus_story | INTERNAL | reference |
| Exod 7:13 | AS_WHEN | exodus_story | INTERNAL | reference |
| Exod 7:20 | AS_WHEN | exodus_story | INTERNAL | reference |
| Exod 7:22 | AS_WHEN | exodus_story | INTERNAL | reference |
| Exod 7:6 | AS_WHEN | exodus_story | INTERNAL | reference |
| Exod 8:11 | AS_WHEN | exodus_story | INTERNAL | reference |
| Exod 8:15 | AS_WHEN | exodus_story | INTERNAL | reference |
| Exod 8:23 | AS_WHEN | exodus_story | INTERNAL | reference |
| Exod 9:12 | AS_WHEN | exodus_story | INTERNAL | reference |
| Exod 9:35 | AS_WHEN | exodus_story | INTERNAL | reference |
| Gen 24:22 | AS_WHEN | family | False | none |
| Gen 24:51 | AS_WHEN | family | RUN_CITATION | reference |
| Gen 24:52 | AS_WHEN | family | False | none |
| Gen 32:32 | AS_WHEN | family | False | none |
| Deut 16:10 | AS_WHEN | festivals_judges | PARAMETER | reference |
| Deut 26:15 | AS_WHEN | firstfruits_ebal_curses | RUN_CITATION | reference |
| Deut 26:18 | AS_WHEN | firstfruits_ebal_curses | RUN_CITATION | reference |
| Deut 26:19 | AS_WHEN | firstfruits_ebal_curses | RUN_CITATION | reference |
| Deut 27:3 | AS_WHEN | firstfruits_ebal_curses | RUN_CITATION | reference |
| Deut 28:29 | AS_WHEN | firstfruits_ebal_curses | False | none |
| Deut 28:49 | AS_WHEN | firstfruits_ebal_curses | False | none |
| Deut 28:63 | AS_WHEN | firstfruits_ebal_curses | False | none |
| Deut 28:9 | AS_WHEN | firstfruits_ebal_curses | RUN_CITATION | reference |
| Num 32:25 | AS_WHEN | gad_reuben | INTERNAL | reference |
| Num 32:27 | AS_WHEN | gad_reuben | INTERNAL | reference |
| Deut 8:5 | AS_WHEN | good_land | RUN_CITATION | reference |
| Deut 6:16 | AS_WHEN | hear_o_israel | RUN_CITATION | reference |
| Deut 6:19 | AS_WHEN | hear_o_israel | RUN_CITATION | reference |
| Deut 6:25 | AS_WHEN | hear_o_israel | RUN_CITATION | reference |
| Deut 6:3 | AS_WHEN | hear_o_israel | RUN_CITATION | reference |
| Exod 29:41 | LIKE_OFFERING | incense_shekel | INTERNAL | reference |
| Gen 32:3 | AS_WHEN | joseph | INTERNAL | reference |
| Gen 32:32 | AS_WHEN | joseph | INTERNAL | reference |
| Gen 34:12 | AS_WHEN | joseph | INTERNAL | reference |
| Gen 34:22 | AS_WHEN | joseph | INTERNAL | reference |
| Gen 37:23 | AS_WHEN | joseph | INTERNAL | reference |
| Gen 40:13 | AS_PRESCRIBED | joseph | INTERNAL | reference |
| Gen 40:14 | AS_WHEN | joseph | INTERNAL | reference |
| Gen 40:22 | AS_WHEN | joseph | INTERNAL | reference |
| Gen 41:13 | AS_WHEN | joseph | INTERNAL | reference |
| Gen 41:21 | AS_WHEN | joseph | INTERNAL | reference |
| Gen 41:54 | AS_WHEN | joseph | INTERNAL | reference |
| Gen 43:14 | AS_WHEN | joseph | INTERNAL | reference |
| Gen 43:17 | AS_WHEN | joseph | INTERNAL | reference |
| Gen 43:2 | AS_WHEN | joseph | INTERNAL | reference |
| Gen 44:1 | AS_WHEN | joseph | INTERNAL | reference |
| Gen 47:11 | AS_WHEN | joseph | INTERNAL | reference |
| Gen 50:12 | AS_WHEN | joseph | INTERNAL | reference |
| Gen 50:6 | AS_WHEN | joseph | INTERNAL | reference |
| Num 33:56 | AS_WHEN | journeys | INTERNAL | reference |
| Num 17:12 | AS_WHEN | korach | INTERNAL | reference |
| Num 17:26 | AS_WHEN | korach | INTERNAL | reference |
| Num 17:5 | AS_WHEN | korach | INTERNAL | reference |
| Lev 24:19 | AS_WHEN | lev24 | INTERNAL | reference |
| Lev 24:20 | AS_WHEN | lev24 | INTERNAL | reference |
| Lev 24:23 | AS_WHEN | lev24 | RUN_CITATION | reference |
| Gen 18:33 | AS_WHEN | mamre | INTERNAL | reference |
| Gen 18:5 | AS_WHEN | mamre | INTERNAL | reference |
| Gen 20:13 | AS_WHEN | mamre | INTERNAL | reference |
| Gen 26:29 | AS_WHEN | mamre | INTERNAL | reference |
| Gen 27:14 | AS_WHEN | mamre | INTERNAL | reference |
| Gen 27:19 | AS_WHEN | mamre | INTERNAL | reference |
| Gen 27:30 | AS_WHEN | mamre | INTERNAL | reference |
| Gen 27:4 | AS_WHEN | mamre | INTERNAL | reference |
| Gen 27:40 | AS_WHEN | mamre | INTERNAL | reference |
| Gen 27:9 | AS_WHEN | mamre | INTERNAL | reference |
| Gen 29:10 | AS_WHEN | mamre | INTERNAL | reference |
| Gen 30:25 | AS_WHEN | mamre | INTERNAL | reference |
| Num 15:36 | AS_WHEN | mekoshesh | RUN_CITATION | reference |
| Lev 14:13 | LIKE_OFFERING | metzora | CALL | reference |
| Num 31:31 | AS_WHEN | midian | RUN_CITATION | reference |
| Num 31:41 | AS_WHEN | midian | RUN_CITATION | reference |
| Num 31:47 | AS_WHEN | midian | RUN_CITATION | reference |
| Num 31:7 | AS_WHEN | midian | RUN_CITATION | reference |
| Exod 21:22 | AS_WHEN | mishpatim | PARAMETER | reference |
| Exod 21:31 | AS_PRESCRIBED | mishpatim | INTERNAL | reference |
| Exod 21:9 | AS_PRESCRIBED | mishpatim | INTERNAL | reference |
| Exod 21:22 | AS_WHEN | mishpatim_2 | PARAMETER | reference |
| Exod 21:9 | AS_PRESCRIBED | mishpatim_3 | INTERNAL | reference |
| Deut 34:9 | AS_WHEN | moses_death | RUN_CITATION | reference |
| Num 28:8 | LIKE_OFFERING | musafim | INTERNAL | reference |
| Num 29:18 | AS_PRESCRIBED | musafim | INTERNAL | reference |
| Num 29:21 | AS_PRESCRIBED | musafim | INTERNAL | reference |
| Num 29:24 | AS_PRESCRIBED | musafim | INTERNAL | reference |
| Num 29:27 | AS_PRESCRIBED | musafim | INTERNAL | reference |
| Num 29:30 | AS_PRESCRIBED | musafim | INTERNAL | reference |
| Num 29:33 | AS_PRESCRIBED | musafim | INTERNAL | reference |
| Num 29:37 | AS_PRESCRIBED | musafim | INTERNAL | reference |
| Num 29:6 | AS_PRESCRIBED | musafim | INTERNAL | reference |
| Num 5:4 | AS_WHEN | naso | RUN_CITATION | reference |
| Deut 9:3 | AS_WHEN | not_righteousness | RUN_CITATION | reference |
| Deut 4:33 | AS_WHEN | obey_horeb | RUN_CITATION | reference |
| Deut 4:5 | AS_WHEN | obey_horeb | RUN_CITATION | reference |
| Deut 1:11 | AS_WHEN | opening_speech | False | none |
| Deut 1:19 | AS_WHEN | opening_speech | RUN_CITATION | reference |
| Deut 1:21 | AS_WHEN | opening_speech | False | none |
| Deut 1:31 | AS_WHEN | opening_speech | False | none |
| Deut 1:44 | AS_WHEN | opening_speech | False | none |
| Deut 2:1 | AS_WHEN | opening_speech | RUN_CITATION | reference |
| Deut 2:12 | AS_WHEN | opening_speech | RUN_CITATION | reference |
| Deut 2:14 | AS_WHEN | opening_speech | RUN_CITATION | reference |
| Deut 2:16 | AS_WHEN | opening_speech | False | none |
| Deut 2:22 | AS_WHEN | opening_speech | INTERNAL | reference |
| Deut 2:29 | AS_WHEN | opening_speech | CALL | reference |
| Deut 3:2 | AS_WHEN | opening_speech | RUN_CITATION | reference |
| Deut 3:6 | AS_WHEN | opening_speech | INTERNAL | reference |
| Num 27:13 | AS_WHEN | opening_speech | RUN_CITATION | reference |
| Num 27:14 | AS_WHEN | opening_speech | CALL | reference |
| Num 27:22 | AS_WHEN | opening_speech | INTERNAL | reference |
| Num 27:23 | AS_WHEN | opening_speech | INTERNAL | reference |
| Deut 22:26 | AS_WHEN | persons_poor_court | False | none |
| Deut 23:24 | AS_WHEN | persons_poor_court | False | none |
| Deut 24:8 | AS_WHEN | persons_poor_court | RUN_CITATION | reference |
| Exod 12:25 | AS_WHEN | pesach | False | none |
| Exod 12:28 | AS_WHEN | pesach | RUN_CITATION | reference |
| Exod 12:32 | AS_WHEN | pesach | False | none |
| Exod 12:49 | ONE_LAW | pesach | INTERNAL | reference |
| Exod 12:50 | AS_WHEN | pesach | RUN_CITATION | reference |
| Exod 13:11 | AS_WHEN | pesach | False | none |
| Deut 12:20 | AS_WHEN | place_name | RUN_CITATION | reference |
| Deut 12:21 | AS_WHEN | place_name | RUN_CITATION | reference |
| Deut 12:22 | AS_WHEN | place_name | RUN_CITATION | reference |
| Gen 17:23 | AS_WHEN | pre_sinai | RUN_CITATION | reference |
| Gen 12:11 | AS_WHEN | primeval | INTERNAL | reference |
| Gen 12:4 | AS_WHEN | primeval | INTERNAL | reference |
| Gen 7:16 | AS_WHEN | primeval | INTERNAL | reference |
| Gen 7:9 | AS_WHEN | primeval | INTERNAL | reference |
| Gen 8:21 | AS_WHEN | primeval | INTERNAL | reference |
| Deut 19:19 | AS_WHEN | refuge_war_family | PARAMETER | reference |
| Deut 19:8 | AS_WHEN | refuge_war_family | RUN_CITATION | reference |
| Deut 20:17 | AS_WHEN | refuge_war_family | RUN_CITATION | reference |
| Deut 15:6 | AS_WHEN | release_firstborn | RUN_CITATION | reference |
| Lev 18:28 | AS_WHEN | sanctions | False | none |
| Exod 26:30 | AS_PRESCRIBED | sanctuary_build | INTERNAL | reference |
| Exod 27:8 | AS_WHEN | sanctuary_build | INTERNAL | reference |
| Num 26:4 | AS_WHEN | second_census | RUN_CITATION | reference |
| Deut 10:5 | AS_WHEN | second_tablets | RUN_CITATION | reference |
| Deut 10:9 | AS_WHEN | second_tablets | RUN_CITATION | reference |
| Deut 13:18 | AS_WHEN | seducers | RUN_CITATION | reference |
| Num 14:17 | AS_WHEN | shelach | RUN_CITATION | reference |
| Num 14:28 | AS_WHEN | shelach | INTERNAL | reference |
| Num 15:14 | AS_WHEN | shelach | INTERNAL | reference |
| Num 15:16 | ONE_LAW | shelach | INTERNAL | reference |
| Num 15:24 | AS_PRESCRIBED | shelach | INTERNAL | reference |
| Num 15:29 | ONE_LAW | shelach | INTERNAL | reference |
| Lev 9:10 | AS_WHEN | shemini_day | RUN_CITATION | reference |
| Lev 9:16 | AS_PRESCRIBED | shemini_day | CALL | reference |
| Lev 9:21 | AS_WHEN | shemini_day | CALL | reference |
| Lev 9:7 | AS_WHEN | shemini_day | RUN_CITATION | reference |
| Deut 32:50 | AS_WHEN | song_charge_nebo | RUN_CITATION | reference |
| Lev 27:14 | AS_WHEN | temurah | INTERNAL | reference |
| Lev 26:21 | LIKE_OFFERING | tochacha | False | none |
| Lev 6:10 | LIKE_OFFERING | tzav | INTERNAL | reference |
| Lev 7:7 | LIKE_OFFERING | tzav | INTERNAL | reference |
| Lev 7:7 | ONE_LAW | tzav | INTERNAL | reference |
| Lev 8:13 | AS_WHEN | tzav | RUN_CITATION | reference |
| Lev 8:17 | AS_WHEN | tzav | RUN_CITATION | reference |
| Lev 8:21 | AS_WHEN | tzav | RUN_CITATION | reference |
| Lev 8:29 | AS_WHEN | tzav | RUN_CITATION | reference |
| Lev 8:31 | AS_WHEN | tzav | RUN_CITATION | reference |
| Lev 8:34 | AS_WHEN | tzav | INTERNAL | reference |
| Lev 8:4 | AS_WHEN | tzav | RUN_CITATION | reference |
| Lev 8:9 | AS_WHEN | tzav | RUN_CITATION | reference |
| Lev 5:10 | AS_PRESCRIBED | vayikra5 | CALL | reference |
| Lev 5:13 | LIKE_OFFERING | vayikra5 | CALL | reference |
| Exod 39:1 | AS_WHEN | vestments | RUN_CITATION | reference |
| Exod 39:21 | AS_WHEN | vestments | RUN_CITATION | reference |
| Exod 39:26 | AS_WHEN | vestments | RUN_CITATION | reference |
| Exod 39:29 | AS_WHEN | vestments | RUN_CITATION | reference |
| Exod 39:31 | AS_WHEN | vestments | RUN_CITATION | reference |
| Exod 39:43 | AS_WHEN | vestments | RUN_CITATION | reference |
| Exod 39:5 | AS_WHEN | vestments | RUN_CITATION | reference |
| Exod 39:7 | AS_WHEN | vestments | RUN_CITATION | reference |
| Lev 16:15 | AS_WHEN | yoma | INTERNAL | reference |
| Lev 16:34 | AS_WHEN | yoma | RUN_CITATION | reference |
| Num 27:11 | AS_WHEN | zelophehad | INTERNAL | reference |
| Num 36:10 | AS_WHEN | zelophehad | RUN_CITATION | reference |

## 9. The calendar parameters — the clock's constants

*Channel*: ink (the text's own words), received (the tradition's transmitted constant), rounding, modeled, derived. *Worlds exercising it*: how many running worlds touch the row.

| parameter | channel | value | teacher | worlds exercising it |
|---|---|---|---|---|
| isaacs_death_after_the_sale | derived | twelve_years | the ink's arithmetic | 1 |
| joseph_seventeen_at_the_sale | derived | jacob_one_hundred_and_eight | the ink's arithmetic (Berakhot 55b:2, Megillah 17a:3 compute the same) | 1 |
| prison_two_years | derived | before_the_standing | the ink's arithmetic; Babylonian Talmud Nazir 5a:5 | 1 |
| cycle_years | ink | 49 |  | 1 |
| day_boundary | ink | evening | Chullin 83a:15 | 1 |
| festival_dates | ink | {"passover": {"month": 1, "day": 14}, "passover_1": {"month": 1, "day": 15}, "passover_7"… |  | 2 |
| jubilee_horn_day | ink | {"month": 7, "day": 10} |  | 1 |
| jubilee_year | ink | 50 |  | 1 |
| labans_pursuit | ink | seven_days_distance | the ink; Bereshit Rabbah 74:6 the other arm | 1 |
| life_year_reading | ink | completed |  | 1 |
| month_one | ink | 1 |  | 1 |
| sabbatical_years | ink | 7 |  | 1 |
| wage_changes_count | ink | 10 | the ink; Bereshit Rabbah 74:3, 74:11 the other arm | 1 |
| window_count_from | ink | mountaintops | the ink's own sequence (8:5 -> 8:6) | 1 |
| equinox_offset_days | modeled | 0 |  | 1 |
| abel_days_bound | received | 50 | Bereshit Rabbah 22:4 | 1 |
| ark_day | received | {"month": 3, "day": 6} | Sotah 12b:17 | 1 |
| between_the_evenings_from | received | {"hour": 6.5} | Pesachim 58a:3; Pesachim 58a:5 | 0 |
| binding_placement | received | before_sarahs_death | Bereshit Rabbah 58:5 | 1 |
| blessing_placement | received | jacob_sixty_three | Bereshit Rabbah 68:5; Babylonian Talmud Megillah 17a:5 | 1 |
| count_start_offset_years | received | 0 | Arakhin 12b:5, 13a:7-8 | 1 |
| covenant_pieces_year | received | 85 | Bereshit Rabbah 46:2; Mekhilta Bo on Exod 12:40 row 1 | 1 |
| embalming_and_weeping | received | forty_and_seventy | the ink's numbers | 2 |
| exodus_weekday | received | 5 | Shabbat 87b:2 | 1 |
| fiftieth_in_cycle | received | not_counted | Rosh Hashanah 9a:1; Arakhin 12b:4 | 0 |
| flood_months | received | alternate_30_29 | Bereshit Rabbah 33:7 | 0 |
| gen6_3_reading | received | reprieve | Bereshit Rabbah 30:7 | 2 |
| gerizim_ebal_place | received | {"r_yehuda": "Shechem — the terebinths of Moreh by the verbal analogy with Genesis 12:6 (… | Sotah 33b:4-10 | 1 |
| hidden_years | received | 14 | Babylonian Talmud Megillah 17a:5-6 | 1 |
| intercalated_month | received | {"position": "after_month_12", "length": 30} | Sanhedrin 12b:8 | 1 |
| intercalation_grounds | received | ["spring_grain", "tree_fruit", "season"] | Sanhedrin 11b:5 | 1 |
| intercalation_threshold_days | received | 16 | Sanhedrin 13a:4 | 1 |
| isaac_birth_date | received | {"month": 1, "day": 15} | Rosh Hashanah 11a:13 | 1 |
| iyar_length | received | 29 | Shabbat 87b:3 | 1 |
| jethro_timing | received | before | Zevachim 116a:20 | 1 |
| jubilee_sanctified_from | received | {"month": 7, "day": 1} | Rosh Hashanah 8b:12 | 1 |
| mamre_visit_date | received | passover_of_the_year_before | Bereshit Rabbah 48:12 | 2 |
| month_length | received | {"days": 29, "hours": 12, "parts": 793} | Rosh Hashanah 25a:10 | 1 |
| moses_birth_date | received | {"month": 12, "day": 7} | Kiddushin 38a:7 | 1 |
| new_years | received | {"kings_and_festivals": 1, "animal_tithe": 6, "years_sabbaticals_jubilees_planting": 7, "… | Mishnah Rosh Hashanah 1:1 | 1 |
| night_start | received | the_stars | Berakhot 2a:1 | 0 |
| omer_day | received | {"month": 1, "day": 16} | Sifra Emor Chapter 12; Menachot 65a-66a | 1 |
| patriarch_birth_month | received | 7 | Rosh Hashanah 11a:7 | 1 |
| rachel_remembered_date | received | rosh_hashanah | Babylonian Talmud Rosh Hashanah 11a:16 | 0 |
| rain_dates | received | {"mention_from": "the last festival day of Sukkot — the eighth day of assembly (R. Yehosh… | Ta'anit 2a:1-3, 2a:11, 6a:3-7, 10a:11-16; Berakhot 33a:11, 33a:29 | 1 |
| regnal_rounding | received | one_day_in_a_year_counts_as_a_year | Rosh Hashanah 2b:1 | 0 |
| road_years | received | sukkot_eighteen_months_bethel_six | Babylonian Talmud Megillah 17a:7 | 1 |
| sea_split_date | received | {"month": 1, "day": 21} | Sotah 12b:15 | 1 |
| second_tablets_given | received | {"month": 7, "day": 10} | Taanit 30b:8; Bava Batra 121a:6 | 2 |
| sinai_days | received | {"second_ascent": 2, "boundary": 3, "separation": 4, "giving": 7} | Shabbat 86b:5; Shabbat 87a:1-3 | 1 |
| solar_year_days | received | 365.25 | Eruvin 56a:10 | 1 |
| stew_day | received | abrahams_death_day | Babylonian Talmud Bava Batra 16b:11 | 1 |
| tammuz_length | received | 29 | Taanit 29a:6 | 1 |
| temple_day_boundary | received | morning | Chullin 83a:16 | 0 |
| the_birds_signs | received | {"the_four_signs": "an extra toe, a crop, a gizzard that peels by hand, and it is not a c… | Chullin 61a-63b | 1 |
| the_carcass_table | received | {"r_meir": "BOTH TO BOTH (Pesachim 21b:7): the carcass may be given to the resident alien… | Pesachim 21b:7-9 | 1 |
| the_confessions_hour | received | {"the_hour": "AT MINCHAH ON THE LAST FESTIVAL DAY — the key passover_7 (the removal's own… | Mishnah Maaser Sheni 5:10 | 1 |
| the_death_date_of_moses | received | {"the_year": "THE FORTIETH YEAR OF THE EXODUS ERA — THE INK'S: 'Moses was eighty years ol… | Tosefta Sotah 11:3 | 1 |
| the_execution_timing | received | {"r_akiva": "KEPT TO THE FESTIVAL — the inciter is held in custody until the pilgrimage f… | Mishnah Sanhedrin 11:4 | 1 |
| the_first_fruits_window | received | {"recites": "FROM SHAVUOT TO THE FEAST — the key atzeret (the fiftieth day from the omer)… | Mishnah Bikkurim 1:6, 1:10 | 1 |
| the_firstlings_year | received | {"its_own_year": "THE FIRSTLING'S OWN YEAR FROM ITS BIRTH — 'a year in a year' (Bekhorot … | Bekhorot 27b:3-28a:11 | 1 |
| the_hakhel_time | received | {"the_night": "AT THE CONCLUSION OF THE FIRST FESTIVAL DAY OF THE FEAST — the key sukkot_… | Mishnah Sotah 7:8 | 1 |
| the_inquiries | received | {"the_seven": "the seven-year cycle, the year, the month, the day of the month, the weekd… | Sanhedrin 40a-41a | 1 |
| the_moneys_form | received | {"r_yishmael": "THE BLANK — R. Yishmael (Bava Metzia 47b:5): 'and bind up the money in yo… | Bava Metzia 47b:5; Mishnah Eduyot 3:2 | 1 |
| the_prophets_death | received | {"stoning": "the Sifrei's majority and the Rabbis at Sanhedrin 89b:15-19 — by the analogy… | Sanhedrin 89b:15-21 | 1 |
| the_release_date | received | {"the_end": "THE YEAR'S END, NOT ITS BEGINNING — the Sifrei 111:1: 'end' is said here and… | the Sifrei 111:1-11; Rosh Hashanah 8b-9a | 2 |
| the_removal_date | received | {"the_eve": "THE EVE OF THE LAST FESTIVAL DAY OF PASSOVER of the fourth and the seventh y… | Mishnah Maaser Sheni 5:6; Rosh Hashanah 12b:1-5 | 2 |
| the_rite_of_slaughter | received | {"the_signs": "the gullet and the windpipe — the majority of ONE sign for a bird and of T… | Chullin 28a:5 | 1 |
| the_seventy | received | seventy_stated | Babylonian Talmud Bava Batra 123b:1; Bereshit Rabbah 94:9 | 2 |
| the_signs_status | received | {"r_yosei_hagelili": "THE DOMINION — the Torah gave the false prophet dominion in idolatr… | Sanhedrin 90a:10-11 | 1 |
| the_tithes_new_year | received | {"tishri_1": "THE FIRST OF TISHRI for the tithes — Mishnah Rosh Hashanah 1:1's four new y… | Rosh Hashanah 12a-13a | 1 |
| the_wilderness_flesh | received | {"r_yishmael": "the flesh of desire FORBIDDEN in the wilderness — eaten only as an offeri… | Chullin 16b:14-17a:4 | 1 |
| twilight_doubt | received | doubt_of_both_days | Shabbat 34b:2 | 0 |
| vow_annulment_window | received | to_nightfall | Nedarim 76b:4-8; Sifrei Bamidbar 156:1; Mishnah Nedarim 10:8 | 1 |
| month_rounding | rounding | alternate_30_29 | Rosh Hashanah 25a:10 (the constant); the rounding is the day grain's, labeled | 1 |

## 10. The type nouns across the books — the law's technical words, counted by dictionary number in the text store

| Hebrew (transliteration, English) | dictionary no. | Genesis | Exodus | Leviticus | Numbers | Deuteronomy | books spanned | Torah tokens | whole-Bible tokens |
|---|---|---|---|---|---|---|---|---|---|
| עֶבֶד (eved, a slave, a servant) | 5650 | 88 | 43 | 9 | 11 | 29 | 5 | 180 | 800 |
| מוֹעֵד (moed, the appointed time; the tent of meeting) | 4150 | 4 | 38 | 49 | 65 | 4 | 5 | 160 | 223 |
| עֹלָה (olah, the burnt offering) | 5930 a | 7 | 17 | 62 | 56 | 6 | 5 | 148 | 287 |
| חַטָּאת (chatat, the sin offering; also sin, the deed) | 2403 b | 4 | 8 | 82 | 43 | 4 | 5 | 141 | 292 |
| תַּחַת (tachat, under; in place of (the talion's word)) | 8478 | 31 | 52 | 12 | 15 | 27 | 5 | 137 | 505 |
| זֶבַח (zevach, a sacrifice) | 2077 | 2 | 9 | 35 | 20 | 6 | 5 | 72 | 162 |
| בְּכוֹר (bekhor, the firstborn (a son; a firstling animal)) | 1060 | 15 | 20 | 1 | 25 | 8 | 5 | 69 | 118 |
| טָהוֹר (tahor, clean, pure) | 2889 | 6 | 28 | 21 | 8 | 6 | 5 | 69 | 93 |
| מַצָּה (matzah, unleavened bread) | 4682 | 1 | 16 | 12 | 7 | 3 | 5 | 39 | 53 |
| קֹדֶשׁ (kodesh, holiness, a holy thing) | 6944 | 0 | 70 | 92 | 55 | 4 | 4 | 221 | 466 |
| מִנְחָה (minchah, the meal offering; also a gift (Genesis)) | 4503 | 12 | 3 | 36 | 62 | 0 | 4 | 113 | 211 |
| מֶלֶךְ (melekh, a king (Israel's; a foreign one)) | 4428 | 41 | 14 | 0 | 20 | 26 | 4 | 101 | 2522 |
| נַחֲלָה (nachalah, an inheritance (the estate; the land)) | 5159 | 2 | 1 | 0 | 46 | 25 | 4 | 74 | 222 |
| שְׁלָמִים (shelamim, the peace offerings) | 8002 | 0 | 4 | 30 | 19 | 1 | 4 | 54 | 87 |
| שַׁבָּת (shabbat, the sabbath; also a week; also the seventh year) | 7676 | 0 | 15 | 25 | 4 | 3 | 4 | 47 | 111 |
| תְּרוּמָה (terumah, the heave offering, the contribution) | 8641 | 0 | 17 | 6 | 18 | 3 | 4 | 44 | 76 |
| אֲחֻזָּה (achuzzah, a holding (of land)) | 272 | 9 | 0 | 20 | 9 | 1 | 4 | 39 | 66 |
| נֶדֶר (neder, a vow) | 5088 | 2 | 0 | 6 | 20 | 6 | 4 | 34 | 60 |
| פֶּסַח (pesach, the Passover) | 6453 | 0 | 6 | 1 | 11 | 4 | 4 | 22 | 49 |
| מַעֲשֵׂר (maaser, the tithe (of produce; of animals)) | 4643 | 1 | 0 | 3 | 6 | 7 | 4 | 17 | 32 |
| נְדָבָה (nedavah, the freewill offering) | 5071 | 0 | 2 | 5 | 2 | 4 | 4 | 13 | 26 |
| נָזִיר (nazir, the nazirite) | 5139 | 1 | 0 | 2 | 6 | 1 | 4 | 10 | 16 |
| טָמֵא (tame, unclean) | 2931 | 0 | 0 | 47 | 11 | 8 | 3 | 66 | 88 |
| אָשָׁם (asham, the guilt offering; also guilt) | 817 | 1 | 0 | 27 | 5 | 0 | 3 | 33 | 46 |
| יוֹבֵל (yovel, the jubilee; also the ram's horn) | 3104 | 0 | 1 | 20 | 1 | 0 | 3 | 22 | 27 |
| עִבְרִי (ivri, a Hebrew (the people; the Hebrew slave)) | 5680 | 6 | 14 | 0 | 0 | 2 | 3 | 22 | 34 |
| בִּכּוּרִים (bikkurim, the first fruits; also the first-ripe) | 1061 | 0 | 4 | 4 | 3 | 0 | 3 | 11 | 18 |
| חֵרֶם (cherem, a devoted thing, the ban) | 2764 a | 0 | 0 | 4 | 1 | 3 | 3 | 8 | 29 |
| קָרְבָּן (korban, an offering) | 7133 a | 0 | 0 | 40 | 38 | 0 | 2 | 78 | 80 |
| צָרַעַת (tzaraat, the leprous mark) | 6883 | 0 | 0 | 29 | 0 | 1 | 2 | 30 | 35 |
| נִדָּה (niddah, the menstruant; the water of separation) | 5079 | 0 | 0 | 13 | 6 | 0 | 2 | 19 | 29 |
| תּוֹדָה (todah, the thanksgiving offering) | 8426 | 0 | 0 | 5 | 0 | 0 | 1 | 5 | 32 |

## 11. The text store — the Torah by book

*Verse-initial "when"*: the word כִּי ("when") as a verse's first word, the law's case opener. *"if" tokens*: the word אִם ("if"), the branch opener. *Marks*: the accent and punctuation marks that carry the phrase tree.

| book | verses | words | verse-initial "when" | "if" tokens | marks |
|---|---|---|---|---|---|
| Genesis | 1533 | 20612 | 20 | 67 | 4670 |
| Exodus | 1213 | 16713 | 37 | 57 | 3892 |
| Leviticus | 859 | 11950 | 35 | 88 | 2892 |
| Numbers | 1289 | 16413 | 25 | 61 | 3811 |
| Deuteronomy | 959 | 14294 | 114 | 27 | 3119 |
| whole Hebrew Bible | 23213 | 305507 | 1034 | 951 | 71217 |

## 12. The main tape — the sequential run by record kind

| record kind | count | what it is |
|---|---|---|
| run.skip | 41228 | a law looked at an event and had nothing to write (not in force, or not its case) |
| run.write | 2074 | a ledger write — a law wrote an effect on an entity |
| run.event | 1450 | an event submitted from a verse |
| run.marker | 173 | a dated marker — the text's own date or day count |
| run.row | 148 | a population-table row (a census count or a named person) |
| run.close | 127 | a ledger entry closed (a debt paid, a promise fulfilled) |
| run.timer_set | 102 | a timer set (a due day written) |
| run.timer_fire | 94 | a timer fired on its due day |
| run.retro_write | 12 | a write placed at an earlier day (a retelling's act written once at its own day) |

---
*Computed 2026-10-14 by `counts_census.py`; the registers and the one database as they stood that day.*

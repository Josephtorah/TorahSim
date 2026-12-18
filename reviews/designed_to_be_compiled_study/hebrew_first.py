#!/usr/bin/env python3
"""hebrew_first.py — print a verse HEBREW FIRST, every word with its English gloss in parentheses, the English edition only after.
The owner's rule (2026-10-07): "always hebrew and translate to english." Used by the Part 2 censuses for every hand-sorted verse.
Glosses: Strong's (Data/strongs_hebrew_dictionary.json), the first clause of the definition; prefixes and attached pronouns rendered."""
import sqlite3, re, json
_c=sqlite3.connect('file:Data/tanakh.sqlite?mode=ro', uri=True)
_S=json.load(open('Data/strongs_hebrew_dictionary.json',encoding='utf-8'))
PRE={'c':'and','b':'in','l':'to','k':'as','m':'from','d':'the','s':'that','i':'?'}
SUF={'Sp1cs':'my/me','Sp2ms':'your/you','Sp2fs':'your/you','Sp3ms':'his/him','Sp3fs':'her','Sp1cp':'our/us','Sp2mp':'your/you(pl)','Sp2fp':'your/you(pl)','Sp3mp':'their/them','Sp3fp':'their/them','Sd':'(directional)','Sh':'(paragogic)','Sn':'(energic)'}
ENG={'Gen':'genesis','Exod':'exodus','Lev':'leviticus','Num':'numbers','Deut':'deuteronomy'}; _j={}
def _base(l): return re.sub(r'\s*[a-z]$','',l.split('/')[-1]).strip()
OVER={'3588':'for/when','853':'[object]','3605':'all','834':'which','5921':'on','413':'to','3808':'not','1961':'be','559':'say','6213':'do/make','3068':'the LORD','430':'God','776':'land','1121':'son','376':'man','802':'woman','3117':'day','8034':'name','7121':'call','1696':'speak','4872':'Moses','3478':'Israel','5750':'again','3651':'so','6440':'face','935':'come','3318':'go out','5414':'give','1004':'house','4725':'place','2088':'this','1931':'he/it','1992':'they','251':'brother','1':'father','517':'mother','8141':'year','2320':'month','6256':'time','6680':'command','7200':'see','8085':'hear','3947':'take','5375':'lift','4480':'from','5704':'until','3541':'thus','408':'not','518':'if','1571':'also','3651':'so','589':'I','595':'I','859':'you','1992':'they','428':'these','3372':'fear','3045':'know','1419':'great','7227':'many','259':'one','8147':'two','7651':'seven','3027':'hand','5869':'eye','6963':'voice','1697':'word','4687':'commandment','8451':'law','5612':'book','3789':'write'}
def gloss_word(he, lem, mo):
    parts=lem.split('/'); pre=[PRE.get(p,p) for p in parts[:-1]]; n=_base(lem)
    if n in OVER: d=OVER[n]
    else:
        e=_S.get('H'+n,{}); raw=(e.get('strongs_def') or e.get('kjv_def') or '?')
        clauses=[x.strip() for x in re.split(r'[;,(]', raw) if x.strip() and x.strip().lower() not in ('properly','the same as','a primitive root','from','i.e.')]
        d=(clauses[0] if clauses else '?')[:14]
    suf=[SUF[s] for s in mo.split('/')[1:] if s in SUF]
    g=' '.join(pre+[d]+suf)
    return '%s("%s")' % (re.sub(r'[֑-ֽֿ֯׀׃-ׇ]','',he), g)
def verse_hebrew(b,ch,v):
    ws=_c.execute("select w.he,w.lemma,w.morph from words w join verses v on w.verse_id=v.id where v.book=? and v.chapter=? and v.verse=? order by w.idx",(b,ch,v)).fetchall()
    return ' '.join(gloss_word(h,l or '',m or '') for h,l,m in ws)
def verse_english(b,ch,v):
    if b not in ENG: return '(no English edition of this book on the shelf)'
    if b not in _j: dd=json.load(open('Data/tanakh_%s_jps1917_en.json'%ENG[b],encoding='utf-8')); _j[b]=dd['text'] if isinstance(dd,dict) else dd
    if b=='Exod' and ch==20 and v>=18: v=v-3
    try: return re.sub(r'<[^>]+>','',_j[b][ch-1][v-1]).replace('’',"'").replace('—',' - ')
    except IndexError: return '(no English line)'
def show(b,ch,v, label='', width=None):
    out='%s %d:%d %s\n   HE: %s\n   EN: %s' % (b,ch,v,label, verse_hebrew(b,ch,v), verse_english(b,ch,v))
    return out

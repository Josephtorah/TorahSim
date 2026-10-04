#!/usr/bin/env python3
"""build_epub.py — THE LEVITICUS TUTORIAL REPORT as an EPUB (2026-10-01, the owner: "create a epub of the report, make sure it has the proper
formatting to allow for pauses in the right spot"). No pandoc or calibre on the machine, so this is a self-contained builder for the report's own
markdown subset (#/##/### headings, paragraphs, **bold**, `code`, - bullets, --- rules). THE PAUSES, for read-aloud engines: every heading ends in
a full stop and its title dash becomes a colon; every paragraph and list item ends in terminal punctuation; each chapter is its own XHTML file so a
reader breaks between chapters; the status line's middle dots become full stops. EPUB 3 package with a nav document plus a legacy toc.ncx.
RUN FROM THE REPO ROOT: python3 reviews/leviticus_compiled_tutorial/build_epub.py"""
import os, re, zipfile, html, uuid, datetime, xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'REPORT_leviticus_compiled_tutorial_2026-10-01.md')
OUT = os.path.join(HERE, 'REPORT_leviticus_compiled_tutorial_2026-10-01.epub')
TITLE = 'Leviticus as Compiled Code: a Tutorial Report'; AUTHOR = 'TorahSim'; LANG = 'en'; DATE = '2026-10-01'
TERMINAL = ('.', '!', '?', ':', '"', ')', '”')

def inline(text):
    """escape, then **bold** and `code` to tags."""
    t = html.escape(text, quote=False)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    return t

def end_stop(text):
    """a paragraph or item ends in terminal punctuation — the read-aloud pause."""
    s = text.rstrip()
    return s if s.endswith(TERMINAL) else s + '.'

def heading_text(text):
    """a heading reads as a sentence: the title dash a colon, a full stop at the end."""
    s = text.strip().rstrip('.:;')
    s = s.replace(' — ', ': ')
    return s + '.'

def parse(md):
    """the markdown subset -> a list of blocks: ('h', level, text) | ('p', text) | ('ul', [items]) | ('hr',)"""
    blocks, para, items = [], [], []
    def flush():
        nonlocal para, items
        if para: blocks.append(('p', ' '.join(para))); para = []
        if items: blocks.append(('ul', items)); items = []
    for raw in md.split('\n'):
        line = raw.rstrip()
        if not line.strip(): flush(); continue
        m = re.match(r'^(#{1,3}) (.*)$', line)
        if m: flush(); blocks.append(('h', len(m.group(1)), m.group(2))); continue
        if line.strip() == '---': flush(); blocks.append(('hr',)); continue
        if line.startswith('- '): 
            if para: blocks.append(('p', ' '.join(para))); para = []
            items.append(line[2:].strip()); continue
        if items and line.startswith('  '): items[-1] += ' ' + line.strip(); continue
        if items: flush()
        para.append(line.strip())
    flush(); return blocks

def render(blocks):
    out = []
    for b in blocks:
        if b[0] == 'h': out.append('<h%d>%s</h%d>' % (b[1], inline(heading_text(b[2])), b[1]))
        elif b[0] == 'p':
            text = b[1].replace(' · ', '. ')      # the status line's middle dots
            out.append('<p>%s</p>' % inline(end_stop(text)))
        elif b[0] == 'ul': out.append('<ul>\n' + '\n'.join('<li>%s</li>' % inline(end_stop(i)) for i in b[1]) + '\n</ul>')
        elif b[0] == 'hr': out.append('<hr/>')
    return '\n'.join(out)

def split_chapters(blocks):
    """one file per ### chapter and per ## part; the title and Parts 1-2 together as the front."""
    chapters, cur, cur_title = [], [], None
    for b in blocks:
        if b[0] == 'h' and (b[1] == 3 or (b[1] == 2 and b[2].startswith('Part 4'))):
            if cur: chapters.append((cur_title, cur))
            cur, cur_title = [b], b[2]
        else:
            if cur_title is None and b[0] == 'h' and b[1] == 1: cur_title = b[2]
            cur.append(b)
    if cur: chapters.append((cur_title, cur))
    return chapters

XHTML = '''<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="en" lang="en">
<head><meta charset="utf-8"/><title>%s</title><link rel="stylesheet" type="text/css" href="../style.css"/></head>
<body epub:type="bodymatter"><section epub:type="chapter">
%s
</section></body></html>
'''
CSS = '''body { font-family: Georgia, serif; line-height: 1.5; margin: 1em; }
h1 { font-size: 1.6em; margin: 1.2em 0 0.6em; } h2 { font-size: 1.3em; margin: 1.4em 0 0.5em; } h3 { font-size: 1.1em; margin: 1.3em 0 0.4em; }
p { margin: 0 0 0.9em; } ul { margin: 0 0 0.9em 1.2em; } li { margin-bottom: 0.4em; }
code { font-family: Menlo, monospace; font-size: 0.92em; } hr { border: 0; border-top: 1px solid #999; margin: 1.5em 0; }
'''
def main():
    md = open(SRC, encoding='utf-8').read()
    chapters = split_chapters(parse(md))
    files = []
    for i, (title, blocks) in enumerate(chapters):
        name = 'text/ch%02d.xhtml' % i; body = render(blocks)
        doc = XHTML % (html.escape(heading_text(title).rstrip('.')), body)
        ET.fromstring(doc.encode('utf-8'))      # well-formed or it does not ship
        files.append((name, heading_text(title).rstrip('.'), doc))
    uid = 'urn:uuid:' + str(uuid.uuid5(uuid.NAMESPACE_URL, 'torahsim/leviticus_compiled_tutorial/2026-10-01'))
    manifest = '\n'.join('<item id="c%02d" href="%s" media-type="application/xhtml+xml"/>' % (i, n) for i, (n, t, d) in enumerate(files))
    spine = '\n'.join('<itemref idref="c%02d"/>' % i for i in range(len(files)))
    opf = '''<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="en">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="uid">%s</dc:identifier><dc:title>%s</dc:title><dc:creator>%s</dc:creator><dc:language>%s</dc:language><dc:date>%s</dc:date>
<meta property="dcterms:modified">%s</meta>
</metadata>
<manifest>
<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>
<item id="css" href="style.css" media-type="text/css"/>
%s
</manifest>
<spine toc="ncx">
%s
</spine>
</package>
''' % (uid, html.escape(TITLE), AUTHOR, LANG, DATE, datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), manifest, spine)
    nav = '''<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="en" lang="en">
<head><meta charset="utf-8"/><title>Contents</title><link rel="stylesheet" type="text/css" href="style.css"/></head>
<body><nav epub:type="toc" id="toc"><h1>Contents.</h1><ol>
%s
</ol></nav></body></html>
''' % '\n'.join('<li><a href="%s">%s</a></li>' % (n, html.escape(t)) for n, t, d in files)
    ncx = '''<?xml version="1.0" encoding="utf-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
<head><meta name="dtb:uid" content="%s"/><meta name="dtb:depth" content="1"/><meta name="dtb:totalPageCount" content="0"/><meta name="dtb:maxPageNumber" content="0"/></head>
<docTitle><text>%s</text></docTitle>
<navMap>
%s
</navMap></ncx>
''' % (uid, html.escape(TITLE), '\n'.join('<navPoint id="np%02d" playOrder="%d"><navLabel><text>%s</text></navLabel><content src="%s"/></navPoint>' % (i, i + 1, html.escape(t), n) for i, (n, t, d) in enumerate(files)))
    for doc in (opf, nav, ncx): ET.fromstring(doc.encode('utf-8'))
    container = '''<?xml version="1.0" encoding="utf-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>
'''
    with zipfile.ZipFile(OUT, 'w') as z:
        z.writestr(zipfile.ZipInfo('mimetype'), 'application/epub+zip', compress_type=zipfile.ZIP_STORED)   # first, uncompressed, as the spec demands
        z.writestr('META-INF/container.xml', container, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr('OEBPS/content.opf', opf, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr('OEBPS/nav.xhtml', nav, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr('OEBPS/toc.ncx', ncx, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr('OEBPS/style.css', CSS, compress_type=zipfile.ZIP_DEFLATED)
        for n, t, d in files: z.writestr('OEBPS/' + n, d, compress_type=zipfile.ZIP_DEFLATED)
    print('EPUB written: %s — %d chapter files, %d bytes' % (OUT, len(files), os.path.getsize(OUT)))
    for n, t, d in files: print('  %s  %s' % (n, t))
if __name__ == '__main__': main()

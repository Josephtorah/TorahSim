#!/usr/bin/env python3
"""build_detailed_epub.py — the detailed synthesis as an AUDIO EDITION in EPUB with one file per chapter (2026-10-04, the owner: "create a detailed
version of this synthesis. create a md file and a epub. add chapters for easy navigation in elevenreader"). The written file is READ ONLY. The spoken
edition drops chapter 9 (the file list), strips backticks and bare dates; each level-one heading becomes its own chapter file so a reader can jump
between them. RUN FROM THE REPO ROOT: python3 reviews/designed_to_be_compiled_study/build_detailed_epub.py"""
import os, re, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(HERE, 'DETAILED_SYNTHESIS_designed_to_be_compiled_2026-10-04.md')
SPOKEN = os.path.join(HERE, 'DETAILED_SYNTHESIS_designed_to_be_compiled_2026-10-04_spoken.md')
OUT = os.path.join(HERE, 'DETAILED_SYNTHESIS_designed_to_be_compiled_2026-10-04_audio.epub')
def spoken(t):
    t = t.split('\n# Chapter 9. Where to look')[0].rstrip() + '\n'
    t = t.replace('Chapter nine, in the written edition only, says where the files are.', 'The written edition has a ninth chapter listing the files; this audio edition ends with chapter eight.')
    t = re.sub(r'\(20\d\d-\d\d-\d\d\)', '', t); t = re.sub(r'`[^`]+`', '', t); t = re.sub(r'  +', ' ', t)
    t = re.sub(r'^# (Chapter \d+\.)', r'### \1', t, flags=re.M)   # the tutorial's builder makes one file per level-three heading: each chapter its own file for the reader's navigation
    return t
def main():
    open(SPOKEN, 'w', encoding='utf-8').write(spoken(open(SRC, encoding='utf-8').read()))
    spec = importlib.util.spec_from_file_location('build_epub', os.path.join(ROOT, 'reviews', 'leviticus_compiled_tutorial', 'build_epub.py'))
    be = importlib.util.module_from_spec(spec); spec.loader.exec_module(be)
    be.SRC = SPOKEN; be.OUT = OUT; be.TITLE = 'Was the Torah Written to Be Compiled? The Study in Full'; be.DATE = '2026-10-04'
    be.main(); print('built', os.path.relpath(OUT, ROOT))
if __name__ == '__main__': main()

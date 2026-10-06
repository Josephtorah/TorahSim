#!/usr/bin/env python3
"""build_synthesis_epub.py — the plain-words synthesis as an AUDIO EDITION in EPUB (2026-10-04, the owner: "make an epub of this file. take out any
references that do not translate to spoken word easily"). The written synthesis is READ ONLY. The spoken edition is derived by rule: the dates in
parentheses are spoken or dropped; file names, paths and the "Where to look" section are removed; backticks are stripped; everything else is the
written text. The EPUB itself is built by the tutorial's builder (reviews/leviticus_compiled_tutorial/build_epub.py), which gives every heading
and paragraph its pause and each section its own file. RUN FROM THE REPO ROOT: python3 reviews/designed_to_be_compiled_study/build_synthesis_epub.py"""
import os, re, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(HERE, 'SYNTHESIS_designed_to_be_compiled_2026-10-04.md')
SPOKEN = os.path.join(HERE, 'SYNTHESIS_designed_to_be_compiled_2026-10-04_spoken.md')
OUT = os.path.join(HERE, 'SYNTHESIS_designed_to_be_compiled_2026-10-04_audio.epub')
def spoken(text):
    t = text
    t = t.replace('# Was the Torah written to be compiled? — the study in plain words (2026-10-04)', '# Was the Torah written to be compiled? The study in plain words')
    t = t.replace("**The theory, in the owner's words (2026-10-02):**", "**The theory, in the owner's words, spoken on the second of October:**")
    t = t.split('\n## Where to look')[0].rstrip() + '\n'          # the file list does not speak
    t = re.sub(r'\(20\d\d-\d\d-\d\d\)', '', t)                      # a bare date in parentheses
    t = re.sub(r'`[^`]+`', '', t)                                    # any file name left
    t = t.replace('(The sixth habit on the plan\'s list, uses citing their definition by a formula, was measured inside the first two sittings: the 231 pointers of sitting 1 and the stamps of sitting 2.)',
                  'The sixth habit on the list, uses citing their definition by a formula, was measured inside the first two sittings: the 231 pointers of sitting 1 and the stamps of sitting 2.')
    t = t.replace('70 percent', 'seventy percent').replace('30 percent', 'thirty percent')
    t = re.sub(r'  +', ' ', t)
    return t
def main():
    open(SPOKEN, 'w', encoding='utf-8').write(spoken(open(SRC, encoding='utf-8').read()))
    spec = importlib.util.spec_from_file_location('build_epub', os.path.join(ROOT, 'reviews', 'leviticus_compiled_tutorial', 'build_epub.py'))
    be = importlib.util.module_from_spec(spec); spec.loader.exec_module(be)
    be.SRC = SPOKEN; be.OUT = OUT; be.TITLE = 'Was the Torah Written to Be Compiled? The Study in Plain Words'; be.DATE = '2026-10-04'
    be.main(); print('built', os.path.relpath(OUT, ROOT))
if __name__ == '__main__': main()

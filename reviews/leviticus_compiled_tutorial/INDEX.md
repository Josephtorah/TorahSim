# reviews/leviticus_compiled_tutorial — INDEX

**Topic:** a tutorial report, for a general reader, on how each chapter of Leviticus is compiled into the TorahSim world (the tape, the daemons, the ledgers, the links, the gates). Requested by the owner 2026-10-01 ("give me a tutorial full report ... pick one book that is mostly law").

| File | What |
|---|---|
| `REPORT_leviticus_compiled_tutorial_2026-10-01.md` | The report: Part 1 the machine in plain pictures, Part 2 how to read a chapter section, Part 3 the 27 chapters |
| `REPORT_leviticus_compiled_tutorial_2026-10-01.epub` | The same report as an EPUB for reading or listening: one file per chapter, every heading a sentence, every paragraph and list item closed with punctuation so read-aloud engines pause in the right places |
| `build_epub.py` | The builder (no pandoc or calibre on the machine): the report's markdown subset to XHTML, the pause shaping, the EPUB 3 package with a nav document and a legacy toc.ncx |
| `scratch_lev_scan_2026-10-01/` | The read-only scanner `lev_scan.py` and its twenty runner digests (one text file per Leviticus runner: docstring head, coded links, functions, daemon, edges, kinds, effects) — the report's source material, copied in from the scratchpad on 2026-10-04 before a reboot so nothing was lost |

**Method:** every chapter's runner scanned by a read-only script (its docstring, its coded links, its cells, its daemon from `World/step9/daemon_dispositions.yaml`, its edges and pointers from `dependency_dispositions.yaml`, its kinds and effects from the two vocabularies) before its section was written. No agents; main thread.

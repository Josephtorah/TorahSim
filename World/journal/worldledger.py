#!/usr/bin/env python3
"""worldledger.py — the world journal's envelope, hash chain, and index.

The ONLY stable contract (owner design 2026-08-24, THE_WORLD.md):
one event per JSONL line, envelope {s, op, layer, kind, subj, data, prov,
chain}. Append-only; corrections are new events. No timestamps inside
segments (byte-grade determinism — peer-review delta 2). The chain field
makes in-place mutation DETECTABLE (peer delta b): each event's chain =
sha256(prev_chain + canonical_json(event_sans_chain))[:16].

SQLite is the INDEX, never the pen-holder: rebuilt from segments, never
written directly (single-writer rule).
"""
import hashlib
import json
import sqlite3


def canon(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"))


class Segment:
    """One append-only journal segment (one layer, one build)."""

    def __init__(self, layer, source, start_chain=None, header=None):
        self.layer = layer
        self.source = source           # generator id, e.g. "build_world/0"
        self.events = []
        self._chain = start_chain or "genesis"   # chain seed for the first event — THE LOOP step 4 (2026-09-09): an APPENDED segment
        self.start_chain = start_chain           # continues from the base's chain at the fork (D9); the default keeps every base segment byte-identical
        self.header = dict(header or {})         # extra header fields (the base's name, the fork line) — absent on a base segment

    def append(self, kind, subj, data, prov, op=None):
        ev = {"s": len(self.events) + 1, "op": op, "layer": self.layer,
              "kind": kind, "subj": subj, "data": data, "prov": prov}
        self._chain = hashlib.sha256(
            (self._chain + canon(ev)).encode("utf-8")).hexdigest()[:16]
        ev["chain"] = self._chain
        self.events.append(ev)
        return ev

    def write(self, path):
        with open(path, "w", encoding="utf-8") as f:
            head = {"segment": self.layer, "source": self.source,
                    "events": len(self.events), "chain_head": self._chain}
            if self.start_chain:                       # THE LOOP step 4 (2026-09-09): an appended segment names its start and its fork
                head["start_chain"] = self.start_chain
            head.update(self.header)                       # THE LOOP step 7 (c) THE PORT (2026-09-14): a whole-world segment forked by an input names its base, its fork and its queue
            f.write(canon(head) + "\n")
            for ev in self.events:
                f.write(canon(ev) + "\n")

    @staticmethod
    def verify(path):
        """Recompute the chain; True iff no line was mutated in place."""
        with open(path, encoding="utf-8") as f:
            head = json.loads(f.readline())
            chain = head.get("start_chain") or "genesis"     # THE LOOP step 4: an appended segment verifies from its start chain
            for line in f:
                ev = json.loads(line)
                claimed = ev.pop("chain")
                chain = hashlib.sha256(
                    (chain + canon(ev)).encode("utf-8")).hexdigest()[:16]
                if chain != claimed:
                    return False
        return chain == head["chain_head"]


def row_of(ev, source):
    """the index's row for one envelope event — ONE home for the row's shape (THE LOOP step 7 (a) WRITE AS YOU GO, 2026-09-14:
    the live sink writes the same row the rebuild makes, and the rebuild must reproduce it)"""
    return (ev["s"], ev["op"], ev["layer"], ev["kind"], ev["subj"], canon(ev["data"]),
            ev["prov"].get("unit"), ev["prov"].get("ref"), ev["chain"], source)


def index_sqlite(db_path, segment_paths):
    """Rebuild the index from segments (drop-and-rebuild, corpus pattern)."""
    db = sqlite3.connect(db_path)
    c = db.cursor()
    # THE LOOP step 2's remainder (2026-09-09; World/step9/THE_LOOP.md): the events table carries each row's SOURCE — the segment
    # header's own field, read where the header line was discarded — so the four run worlds' rows are told apart and the
    # appended segments of step 4 (D9) have their name; the four run views (World/journal/run_views.sql) are created over it
    # THE (source, kind) INDEX (2026-10-09; the gates chain's third pass under the `standing` installation setting, the sweep red:
    # five Deuteronomy runners past run_cold_all's 2400 s bound). THE READING: under `standing` every call of a law not yet in force
    # is a SKIP line of the journal (41,563 on one run of the tape — 168,290 run.skip rows, 80% of this table); the runners' helper
    # count_scan asks the busiest source of run_ledger, whose LEFT JOIN of the close rows walked idx_source — every row of the
    # source, the skip rows with them — 44.6 s a call against 11.2 s without the skip rows (the A/B on a scratch copy), called 27 to
    # 44 times per runner. With this index the join reaches the close rows alone: 0.4 s with the skip rows present. The rows are
    # untouched (the journal gate's audit and the unmoved check compare rows, never indexes).
    c.executescript("""
    DROP TABLE IF EXISTS events;
    CREATE TABLE events(seq INT, op INT, layer TEXT, kind TEXT, subj TEXT,
                        data TEXT, unit TEXT, ref TEXT, chain TEXT, source TEXT);
    CREATE INDEX idx_kind ON events(kind);
    CREATE INDEX idx_subj ON events(subj);
    CREATE INDEX idx_op ON events(op);
    CREATE INDEX idx_source ON events(source);
    CREATE INDEX idx_source_kind ON events(source, kind);
    """)
    n = 0
    for path in segment_paths:
        with open(path, encoding="utf-8") as f:
            header = json.loads(f.readline())
            source = header.get("source")
            for line in f:
                ev = json.loads(line)
                c.execute("INSERT INTO events VALUES (?,?,?,?,?,?,?,?,?,?)", row_of(ev, source))
                n += 1
    db.commit()
    db.close()
    return n

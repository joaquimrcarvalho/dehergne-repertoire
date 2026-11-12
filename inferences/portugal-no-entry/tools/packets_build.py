#!/usr/bin/env python3
"""Build/refresh ``tools/packets.json`` entries from the Timelink database.

The research pipeline (``packet.py``, ``assemble.py``, ``index_note.py``) reads
``tools/packets.json``. The original file was produced outside the repository for
the 110 first-batch people; this tool regenerates entries for any person from the
database, so the same pipeline can process the new cases of the
``Portugal no entry - sem lugar na BD`` working list.

    python3 tools/packets_build.py deh-agostinho-da-silva deh-gregorio-seco …
    python3 tools/packets_build.py --all            # every person in the DB
    python3 tools/packets_build.py --all --dry-run  # only report

Existing entries are kept and only the requested ids are (re)written. The
database is opened read-only; default is the newest ``*.sqlite`` in
``<repo>/database/sqlite/`` (override with ``--db`` or ``$DEHERGNE_DB``).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]          # portugal-no-entry/
TOOLS = HERE / "tools"
PACKETS = TOOLS / "packets.json"
VAULT = Path(os.environ.get("OBSIDIAN_VAULT", "~/jrc-notes")).expanduser()
NOTES = VAULT / "04 Biographies" / "dehergne"


def default_db() -> Path:
    env = os.environ.get("DEHERGNE_DB")
    if env:
        return Path(env).expanduser()
    repo = HERE.parents[1]                            # repository root
    cands = sorted((repo / "database" / "sqlite").glob("*.sqlite"),
                   key=lambda p: p.stat().st_mtime, reverse=True)
    if not cands:
        raise SystemExit(f"BD não encontrada em {repo / 'database' / 'sqlite'} (usa --db)")
    return cands[0]


def connect(db: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    return conn


def attributes(conn: sqlite3.Connection, pid: str) -> list[dict]:
    return [
        {"t": r["the_type"], "v": r["the_value"], "d": r["the_date"], "obs": r["obs"]}
        for r in conn.execute(
            "select the_type, the_value, the_date, obs from attributes where entity=?",
            (pid,),
        )
    ]


def build_packet(conn: sqlite3.Connection, pid: str) -> dict:
    person = conn.execute("select id, name, sex from persons where id=?", (pid,)).fetchone()
    ent = conn.execute(
        "select id, inside, the_source, the_level, the_line, groupname from entities where id=?",
        (pid,),
    ).fetchone()
    if person is None or ent is None:
        raise SystemExit(f"{pid}: não é uma person na base")
    attrs = attributes(conn, pid)
    dehergne = [a for a in attrs if a["t"] == "dehergne"]
    entries = [a for a in attrs if a["t"] == "jesuita-entrada"]
    embarque = [a for a in attrs if a["t"] == "embarque"]

    def first_attr(t: str) -> dict | None:
        return next((a for a in attrs if a["t"] == t), None)

    emb = first_attr("embarque")
    emb_txt = " — ".join(x for x in (emb["v"], emb["d"]) if x) if emb else "—"
    return {
        "pid": pid,
        "name": person["name"],
        "sex": person["sex"],
        "source": ent["the_source"],
        "inside": ent["inside"],
        "line": ent["the_line"],
        "groupname": ent["groupname"],
        "current_jesuita_entrada": [
            {"t": "jesuita-entrada", "v": a["v"], "d": a["d"], "obs": a["obs"] or ""}
            for a in entries
        ],
        "dehergne_no": (dehergne[0]["v"] if dehergne else ""),
        "dehergne_text": (dehergne[0]["obs"] if dehergne else ""),
        "timeline": attrs,
        "obsidian_rows": [
            {
                "suggestion": "",
                "embarque": emb_txt,
                "je_table": "",
                "je_date": "",
                "nasc": "",
                "nasc_date": "",
            }
        ],
        "vault_note": str(NOTES / f"{pid}.md"),
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ids", nargs="*", help="person ids (deh-…)")
    ap.add_argument("--all", action="store_true", help="all persons in the database")
    ap.add_argument("--db", type=Path, default=None)
    ap.add_argument("--packets", type=Path, default=PACKETS)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)

    db = (args.db or default_db()).expanduser()
    conn = connect(db)
    try:
        if args.all:
            ids = [r["id"] for r in conn.execute("select id from persons order by id")]
        elif args.ids:
            ids = args.ids
        else:
            print(__doc__)
            return 1
        packets = json.loads(args.packets.read_text(encoding="utf-8")) if args.packets.exists() else {}
        new, missing = [], []
        for pid in ids:
            try:
                packets[pid] = build_packet(conn, pid)
                new.append(pid)
            except SystemExit:
                missing.append(pid)
    finally:
        conn.close()

    if missing:
        print("não são persons na base:", ", ".join(missing), file=sys.stderr)
    if args.dry_run:
        print(f"db: {db}\nseriam escritos: {len(new)} packets; total ficaria {len(packets)}")
        return 0
    args.packets.write_text(json.dumps(packets, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{args.packets}: {len(new)} packets escritos; total {len(packets)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

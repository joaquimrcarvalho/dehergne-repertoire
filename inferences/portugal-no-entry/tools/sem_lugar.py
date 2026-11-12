#!/usr/bin/env python3
"""Regenerate the «Portugal no entry - sem lugar na BD» working note.

Queries the Timelink database for the Portuguese Jesuits whose
``jesuita-entrada`` has the value ``?`` or is missing, and writes the reading
note used as the project working list (the note is broader than the old review
table ``0 Portugal no entry``: it includes every Portuguese Jesuit with an
unknown entry place, not only the China missionaries with a ship record).

For people already in the old review table ``0 Portugal no entry`` the row is
marked ``✓`` and the ``name`` cell of that table is copied over — keeping the
link to the analysis note in ``portugal_noentry/``, the proposed place with its
confidence flag and the ``see also: 📝`` link to the research note.

For the new cases (not in the old table) a case is shown as researched once a
``results/<id>.json`` exists: the ``nome`` cell then becomes
``[[.../portugal_noentry/<id>|<Name>]] <lugar> <flag>`` (flag from
``confianca``: alta 🟢, média/baixa 🟡, nenhuma/não determinado 🔴), so the
analysis note is reachable from the table.

    python3 tools/sem_lugar.py                  # regenerate the vault note
    python3 tools/sem_lugar.py --check          # diff against the existing note
    python3 tools/sem_lugar.py --out /tmp/x.md  # write elsewhere
    python3 tools/sem_lugar.py --db <db.sqlite> --vault <vault-dir>

Database: ``$DEHERGNE_DB`` if set, otherwise the newest ``*.sqlite`` in
``<repo>/database/sqlite/`` (the repo root is three levels above this script).
The database is opened read-only.
"""

from __future__ import annotations

import argparse
import datetime
import difflib
import json
import os
import re
import sqlite3
import sys
from pathlib import Path

REF_RE = re.compile(r"-ref\d+$")

VAULT = Path(os.environ.get("OBSIDIAN_VAULT", "~/jrc-notes")).expanduser()
NOTES_DIR = VAULT / "04 Biographies" / "dehergne"
ENTRY_DIR = NOTES_DIR / "portugal_noentry"
OLD_TABLE = ENTRY_DIR / "0 Portugal no entry.md"
OUT_NOTE = ENTRY_DIR / "Portugal no entry - sem lugar na BD.md"

ATTRIBUTE = "attributes"


# ---------------------------------------------------------------------------
# database
# ---------------------------------------------------------------------------
def default_db() -> Path:
    env = os.environ.get("DEHERGNE_DB")
    if env:
        return Path(env).expanduser()
    repo = Path(__file__).resolve().parents[3]
    candidates = sorted(
        (repo / "database" / "sqlite").glob("*.sqlite"),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    if not candidates:
        raise SystemExit(
            "BD não encontrada: passa --db ou define DEHERGNE_DB "
            f"(procurei em {repo / 'database' / 'sqlite'})"
        )
    return candidates[0]


def connect(db: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    return conn


def person_name(conn: sqlite3.Connection, pid: str) -> str:
    row = conn.execute("select name from persons where id=?", (pid,)).fetchone()
    if row and row["name"]:
        return row["name"]
    row = conn.execute(
        "select the_value from attributes where entity=? and the_type='nome' "
        "order by the_value limit 1",
        (pid,),
    ).fetchone()
    return row["the_value"] if row else pid


def entry_attributes(conn: sqlite3.Connection, pid: str) -> list[tuple[str, str]]:
    return [
        (str(r["the_value"] or "").strip(), str(r["the_date"] or ""))
        for r in conn.execute(
            "select the_value, the_date from attributes "
            "where entity=? and the_type='jesuita-entrada' order by the_date",
            (pid,),
        )
    ]


def collect(conn: sqlite3.Connection) -> dict:
    """Return {'with_question': [(pid,name,date)], 'without_entry': [(pid,name)],
    'no_status_count': int}."""
    portuguese = {
        r["entity"]
        for r in conn.execute(
            "select entity from attributes where the_type='nacionalidade' "
            "and the_value='Portugal'"
        )
    }
    with_status = {
        r["entity"]
        for r in conn.execute(
            "select entity from attributes where the_type='jesuita-estatuto'"
        )
    }
    candidates = sorted(pid for pid in portuguese if not REF_RE.search(pid))
    # the 42 Portuguese without jesuita-estatuto (parents, laymen) are excluded
    # from the working list but counted in the note header; the count includes
    # the -refN entities, matching the note's wording
    no_status = sum(1 for pid in portuguese if pid not in with_status)

    with_question: list[tuple[str, str, str]] = []
    without_entry: list[tuple[str, str]] = []
    for pid in candidates:
        if pid not in with_status:
            continue
        name = person_name(conn, pid)
        entries = entry_attributes(conn, pid)
        if not entries:
            without_entry.append((pid, name))
            continue
        for value, date in entries:
            if value == "?":
                with_question.append((pid, name, date))

    with_question.sort(key=lambda r: (r[1], r[2]))
    without_entry.sort(key=lambda r: r[1])
    return {
        "with_question": with_question,
        "without_entry": without_entry,
        "no_status_count": no_status,
    }


# ---------------------------------------------------------------------------
# markdown table helpers
# ---------------------------------------------------------------------------
def split_row(line: str) -> list[str]:
    cells, cur, i = [], [], 0
    while i < len(line):
        ch = line[i]
        if ch == "\\" and i + 1 < len(line) and line[i + 1] == "|":
            cur.append("\\|")
            i += 2
            continue
        if ch == "|":
            cells.append("".join(cur))
            cur = []
            i += 1
            continue
        cur.append(ch)
        i += 1
    cells.append("".join(cur))
    return [c.strip() for c in cells]


def render_table(header: list[str], rows: list[list[str]]) -> list[str]:
    ncols = len(header)
    widths = [max(len(r[i]) for r in [header] + rows) for i in range(ncols)]
    widths = [max(w, 4) for w in widths]

    def fmt(cells: list[str]) -> str:
        return "| " + " | ".join(cells[i].ljust(widths[i]) for i in range(ncols)) + " |"

    out = [fmt(header), "| " + " | ".join("-" * widths[i] for i in range(ncols)) + " |"]
    out += [fmt(r) for r in rows]
    return out


CONF_FLAG = {"alta": "🟢", "média": "🟡", "media": "🟡", "baixa": "🟡", "nenhuma": "🔴"}


def load_results(path: Path) -> dict[str, dict]:
    """Load the per-person research results: id -> {'lugar', 'confianca', ...}."""
    out: dict[str, dict] = {}
    if not path.exists():
        return out
    for f in sorted(path.glob("*.json")):
        try:
            obj = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        pid = obj.get("id") or f.stem
        out[pid] = obj
    return out


def result_cell(pid: str, name: str, res: dict, notes_exist: set[str]) -> str:
    """Name cell for a researched case: link to the analysis note + place + flag.

    The link is only emitted when the analysis note already exists in the vault
    (assemble.py + vault_copy.py); a negative result keeps the link too, so the
    evidence gathered is reachable.
    """
    lugar = str(res.get("lugar") or "").strip()
    conf = str(res.get("confianca") or "nenhuma").strip().lower()
    flag = CONF_FLAG.get(conf, "🔴")
    shown = (
        f"[[04 Biographies/dehergne/portugal_noentry/{pid}\\|{name}]]"
        if pid in notes_exist
        else name
    )
    if not lugar or lugar.lower().startswith("não determinado") or conf == "nenhuma":
        return f"{shown} {lugar or 'não determinado'} 🔴"
    return f"{shown} {lugar} {flag}"


def load_old_table(path: Path) -> dict[str, list[dict]]:
    """Parse the review table: id -> [{'name': name cell, 'edate': entry date}]."""
    if not path.exists():
        raise SystemExit(f"tabela antiga não encontrada: {path}")
    byid: dict[str, list[dict]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip().startswith("|") or "\\|" not in line:
            continue
        cells = split_row(line)
        if len(cells) < 3:
            continue
        m = re.search(r"([a-z0-9-]+)\]\]", cells[1])
        if not m:
            continue
        byid.setdefault(m.group(1), []).append(
            {"name": cells[2], "edate": cells[5] if len(cells) > 5 else ""}
        )
    return byid


# ---------------------------------------------------------------------------
# note rendering
# ---------------------------------------------------------------------------
def id_cell(pid: str, notes_found: dict[str, str]) -> str:
    """Link to the hand/comment note when one exists, else to the generated page."""
    hand = notes_found.get(pid)
    target = hand if hand else pid
    return f"[[04 Biographies/dehergne/{target}\\|{pid}]]"


def build_note(data: dict, old: dict[str, list[dict]], notes_found: dict[str, str],
               results: dict[str, dict], notes_exist: set[str]) -> str:
    with_q = data["with_question"]
    without = data["without_entry"]
    total = len(with_q) + len(without)

    rows1: list[list[str]] = []
    rows2: list[list[str]] = []
    reviewed: set[str] = set()

    for pid, name, date in with_q:
        cell = id_cell(pid, notes_found)
        candidates = old.get(pid)
        if candidates:
            reviewed.add(pid)
            pick = candidates[0]
            if len(candidates) > 1:
                exact = [c for c in candidates if c["edate"][:4] == date[:4]]
                if exact:
                    pick = exact[0]
            rows1.append(["✓", cell, pick["name"], date])
        elif pid in results:
            rows1.append(["", cell, result_cell(pid, name, results[pid], notes_exist), date])
        else:
            rows1.append(["", cell, name, date])

    for pid, name in without:
        cell = id_cell(pid, notes_found)
        candidates = old.get(pid)
        if candidates:
            reviewed.add(pid)
            rows2.append(["✓", cell, candidates[0]["name"]])
        elif pid in results:
            rows2.append(["", cell, result_cell(pid, name, results[pid], notes_exist)])
        else:
            rows2.append(["", cell, name])

    today = datetime.date.today().isoformat()
    head = [
        "# Missionários portugueses sem local de entrada na base de dados",
        "",
        (
            f"Consulta à base de dados ({today}): `persons` com `nacionalidade` = Portugal "
            "**e** `jesuita-estatuto` (jesuítas), sem local de entrada — (a) "
            "`jesuita-entrada` com valor `?` ou (b) **sem** atributo `jesuita-entrada`. "
            "Excluídas as entidades de referência (`-refN`) e os "
            f"{data['no_status_count']} portugueses sem `jesuita-estatuto` (parentes e leigos). "
            "O id liga à biografia em `04 Biographies/dehergne/`; **Revistos** = já está na "
            "tabela [[0 Portugal no entry]] (âmbito do projecto). Nas linhas **✓**, a coluna "
            "**nome** reproduz a célula `name` da tabela antiga — liga à nota de análise em "
            "`portugal_noentry/`, ao lugar proposto com a bandeira de confiança e à nota de "
            "pesquisa 📝."
        ),
        "",
        (
            f"**Total: {total}** — {len(with_q)} com valor `?` e {len(without)} sem o atributo; "
            f"**{len(reviewed)}** já revistos no projecto."
        ),
        "",
        "## Com valor `?`",
        "",
    ]
    body1 = render_table(["Revistos", "id", "nome", "data"], rows1)
    body2 = render_table(["Revistos", "id", "nome"], rows2)
    return "\n".join(head + body1 + ["", "## Sem atributo `jesuita-entrada`", ""] + body2) + "\n"


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--db", type=Path, default=None, help="Timelink SQLite database (default: auto)")
    parser.add_argument("--vault", type=Path, default=VAULT, help=f"Obsidian vault (default: {VAULT})")
    parser.add_argument("--old-table", type=Path, default=None, help="old review table (0 Portugal no entry.md)")
    parser.add_argument("--out", type=Path, default=None, help="output note (default: the vault note)")
    parser.add_argument("--results", type=Path, default=None,
                        help="pasta results/ com os JSON de investigação (default: <repo>/inferences/portugal-no-entry/results)")
    parser.add_argument("--check", action="store_true", help="diff against the existing note instead of writing")
    args = parser.parse_args(argv)

    vault = args.vault.expanduser()
    notes_dir = vault / "04 Biographies" / "dehergne"
    entry_dir = notes_dir / "portugal_noentry"
    old_path = args.old_table or (entry_dir / "0 Portugal no entry.md")
    out_path = args.out or (entry_dir / "Portugal no entry - sem lugar na BD.md")

    db = (args.db or default_db()).expanduser()
    conn = connect(db)
    try:
        data = collect(conn)
    finally:
        conn.close()

    # which people already have a comment/hand note in the biographies folder?
    notes_found = {}
    for pid, name, _date in data["with_question"]:
        if (notes_dir / f"{name}.md").exists():
            notes_found[pid] = name
    for pid, name in data["without_entry"]:
        if (notes_dir / f"{name}.md").exists():
            notes_found[pid] = name

    old = load_old_table(Path(old_path).expanduser())
    results_dir = Path(args.results).expanduser() if args.results else (
        Path(__file__).resolve().parents[1] / "results")
    results = load_results(results_dir)
    notes_exist = {f.stem for f in entry_dir.glob("*.md")} if entry_dir.exists() else set()
    note = build_note(data, old, notes_found, results, notes_exist)

    if args.check:
        current = Path(out_path).expanduser().read_text(encoding="utf-8") if Path(out_path).exists() else ""
        diff = list(
            difflib.unified_diff(
                current.splitlines(), note.splitlines(), fromfile=str(out_path), tofile="<generated>", lineterm=""
            )
        )
        if diff:
            print("\n".join(diff))
            return 1
        print(f"sem alterações: {out_path}")
        return 0

    out_path = Path(out_path).expanduser()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(note, encoding="utf-8")
    print(f"{out_path}: {len(data['with_question'])} com `?`, {len(data['without_entry'])} sem atributo, "
          f"{sum(1 for l in note.splitlines() if l.lstrip().startswith('| ✓'))} linhas ✓")
    return 0


if __name__ == "__main__":
    sys.exit(main())

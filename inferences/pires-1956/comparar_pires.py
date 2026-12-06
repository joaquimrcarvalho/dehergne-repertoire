"""Compara o «Catálogo» de Pires (1956), doc 340, com a lista Portugal-China (131).

Lê a transcrição do doc 340 na biblioteca do arquivo, a base do projecto (timelink) e a
lista dos 131 (extraída da nota `../portugal-china/portugal-china.md`), procura
correspondências por nome + naturalidade + período e imprime as quatro tabelas da nota
`comparacao.md`.

Uso (do directório do projecto):

    ~/venvs/timelink/bin/python inferences/pires-1956/comparar_pires.py
"""
from __future__ import annotations

import difflib
import glob
import sys
import json
import os
import re
import unicodedata

ROOT = "/Users/jrc/develop/dehergne-repertoire-mbook-air"
NOTE_PT = os.path.join(ROOT, "inferences", "portugal-china", "portugal-china.md")
PIRES_GLOB = (
    "/Users/jrc/jesuit-archive/library/collections/reference-works/"
    "pires-1956-catalogo-padres-jesuitas-portugueses/*/transcription-pires-1956-catalogo-tabela@*/page-*.md"
)
PT_HOUSES = {"Coimbra", "Lisboa", "Lisboa, Arroios", "Évora", "Portugal"}

# Correspondências decididas à mão (o automático não as apanha, ou apanha mal).
OVERRIDES = {
    19: "deh-joao-da-rocha",
    53: "deh-matias-da-maia",
    58: "deh-manuel-a-costa",
    108: "deh-domingos-magalhaes",
    167: "deh-manuel-de-carvalho-i",          # naturalidade divergente, resto bate
    20: "deh-manuel-dias-o-velho",
    26: "deh-manuel-dias-o-novo",
    39: "deh-joao-rodrigues-girao",
    54: "deh-goncalo-de-oliveira",    # Pires: «Manuel Gonçalves de Oliveira», Nanquim 1657
    64: "deh-diogo-lopes",
    67: "deh-manuel-de-pereira-ii",
    70: "deh-tome-pereira",           # Pires: «Tomás da Costa Pereira»
    71: "deh-simao-rodrigues",
    73: "deh-antonio-simoes-i",
    75: "deh-manuel-rodrigues-ii",
    85: "deh-pedro-da-costa-ii",
    99: "deh-joao-pereira-ii",
    103: "deh-antonio-da-costa-iii",
    107: "deh-antao-dantas",
    110: "deh-jose-de-almeida-ii",
    126: "deh-manuel-pinto-iii",
    132: "deh-martim-correa",
    141: "deh-antonio-gomes",
    156: "deh-francisco-da-silva-iii",
    158: "deh-antonio-saverio-falcao",
    164: "deh-ignacio-xavier-de-aguado",
    169: "deh-manuel-gomes-formao",
    173: "deh-antonio-simoes-ii",
    84: "deh-crescente",            # Dehergne 223a: Pfister's «Crescente» em 1692 é erro
    165: "deh-juan-de-avendano",    # Avendaño: Pires «1785» deve ser 1735
}
# Entradas sem correspondência (com o motivo, usado na tabela C).
NO_MATCH = {
    8: "homónimo do séc. XVI (E. 1567), não o João Cabral de 1615",
    11: "só aparece como `referido` no Répertoire",
    30: "não encontrado no Répertoire", 38: "não encontrado no Répertoire",
    41: "não distinguido dos dois Pedro Marques", 46: "não encontrado no Répertoire",
    86: "não distinguido", 137: "não encontrado no Répertoire",
    62: "não encontrado no Répertoire",
    86: "não distinguido", 88: "não encontrado no Répertoire",
    127: "não encontrado no Répertoire", 137: "não encontrado no Répertoire",
    142: "não encontrado no Répertoire",
    174: "nome ilegível no catálogo",
}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", str(s))
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub(r"\b(p|d|ir|irmao|bispo|martir|esc|padre|dom|senior|junior)\b", " ", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def toks(s: str) -> list[str]:
    return [t for t in norm(s).split() if len(t) > 3]


def sim(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, a, b).ratio()


def any_match(a: str, b: str, thr: float = 0.8) -> bool:
    return any(sim(x, y) >= thr for x in toks(a) for y in toks(b))


def read_pires() -> dict[int, dict]:
    rows: dict[int, dict] = {}
    for f in sorted(glob.glob(PIRES_GLOB)):
        for line in open(f, encoding="utf-8").read().splitlines():
            m = re.match(r"^(\d{1,3})\.?\s*\|\s*(.*)$", line.strip())
            if not m:
                continue
            cells = [c.strip() for c in m.group(2).split("|")]
            rows[int(m.group(1))] = {
                "num": int(m.group(1)), "raw": cells[0],
                "name": re.sub(r"\s*\((Bispo|mártir|Esc\.|¹)\)", "",
                               re.sub(r"^(P\.|D\.|Irmão|,,)\s*", "", cells[0])).strip(),
                "birth": cells[1] if len(cells) > 1 else "",
                "years": cells[2] if len(cells) > 2 else "",
                "death": cells[3] if len(cells) > 3 else "",
                "burial": cells[4] if len(cells) > 4 else "",
            }
    return rows


def read_persons() -> list[dict]:
    from timelink.api.database import TimelinkDatabase
    from timelink.api.models import Person
    from sqlalchemy import select

    db = TimelinkDatabase(db_name="dehergne_repertoire_mbook_air", db_type="sqlite",
                          db_path=os.path.join(ROOT, "database", "sqlite"))
    out = []
    with db.session() as s:
        for p in s.execute(select(Person)).scalars().all():
            A: dict[str, list] = {}
            for a in p.attributes:
                A.setdefault(a.the_type, []).append((a.the_value, a.the_date))
            out.append({
                "id": p.id, "name": p.name,
                "nat": (A.get("nacionalidade") or [("", "")])[0][0],
                "entrada": (A.get("jesuita-entrada") or [("", "")])[0][0],
                "nasc": (A.get("nascimento") or [("", "")])[0][0],
                "nasc_date": (A.get("nascimento") or [("", "")])[0][1],
                "morte": (A.get("morte") or [("", "")])[0][0],
                "morte_date": (A.get("morte") or [("", "")])[0][1],
            })
    return out


def read_groups() -> dict[str, dict]:
    """id -> {group: principal|A|B.1|B.2, sec: n.º da biografia (principal)}"""
    note = open(NOTE_PT, encoding="utf-8").read()
    out: dict[str, dict] = {}
    for m in re.finditer(r"^### (\d+) · .*?\n\*\*`(deh-[a-z0-9\-]+)`\*\*", note, re.M):
        out[m.group(2)] = {"group": "principal", "sec": int(m.group(1))}
    for sec in ("B.1", "B.2"):
        part = re.search(rf"### {sec} —.*?(?=^### B\.|^## |\Z)", note, re.S | re.M)
        if not part:
            continue
        for m in re.finditer(r"^### (.+?)\n\*\*`(deh-[a-z0-9\-]+)`\*\*", part.group(0), re.M):
            out[m.group(2)] = {"group": sec, "sec": None}
    part = re.search(r"## Apêndice A.*?(?=^## |\Z)", note, re.S | re.M)
    if part:
        for m in re.finditer(r"^\| .*?\(`(deh-[a-z0-9\-]+)`\)", part.group(0), re.M):
            out[m.group(1)] = {"group": "A", "sec": None}
    return out


def main() -> None:
    pires = read_pires()
    persons = [p for p in read_persons() if not re.search(r"-ref\d+$", p["id"])]
    my = read_groups()
    by_id = {p["id"]: p for p in persons}
    for p in persons:
        p["t"] = norm(p["name"]).split()

    for n, e in pires.items():
        if n in NO_MATCH or n >= 175:
            e["db"] = None
            continue
        if n in OVERRIDES:
            e["db"] = OVERRIDES[n]
            continue
        t = norm(e["name"]).split()
        cands = []
        for p in persons:
            q = p["t"]
            if not q or not t:
                continue
            sur = max([sim(x, t[-1]) for x in q] or [0])
            if sur < 0.78:
                continue
            given = len(set(q[:-1]) & set(t[:-1]))
            gsim = max([sim(a, b) for a in t[:-1] for b in q[:-1]] or [0])
            if given == 0 and gsim < 0.8:
                continue
            cands.append((sur + 0.5 * given + 0.3 * gsim, p))
        cands.sort(key=lambda x: -x[0])
        e["db"] = cands[0][1]["id"] if cands else None

    for e in pires.values():
        pid = e.get("db")
        p = by_id.get(pid, {}) if pid else {}
        e["in131"] = bool(pid and pid in my)
        e["group"] = (my.get(pid) or {}).get("group")
        e["sec"] = (my.get(pid) or {}).get("sec")
        e["pname"] = p.get("name", "")
        e["entry"] = p.get("entrada", "")
        e["birth_match"] = bool(toks(e["birth"])) and any_match(e["birth"], p.get("nasc", ""))
        e["conf"] = "●" if e["birth_match"] else "○"

    ident = [e for e in pires.values() if e["db"]]
    in131 = [e for e in ident if e["in131"]]
    out = [e for e in ident if not e["in131"]]
    unid = [e for e in pires.values() if not e["db"]]

    if "--json" in sys.argv:
        json.dump([{k: e.get(k) for k in ("num", "name", "birth", "years", "death", "burial", "db", "in131", "sec")}
                   for e in sorted(pires.values(), key=lambda x: x["num"])],
                  open(os.path.join(ROOT, "inferences", "pires-1956", "pires-map.json"), "w"),
                  ensure_ascii=False, indent=1)

    print(f"Pires: {len(pires)} | identificados: {len(ident)} | na nota: {len(in131)} "
          f"({len({e['db'] for e in in131})} pessoas) | fora: {len(out)} | sem correspondência: {len(unid)}")

    print(f"\n## Correspondências com a nota ({len(in131)})\n")
    for e in sorted(in131, key=lambda x: x["num"]):
        where = f'§ {e["sec"]}' if e["group"] == "principal" else e["group"]
        print(f'| {e["num"]} | {e["name"]} | {e["conf"]} | {where} |')

    print("\n## Em Pires e no Répertoire, fora da nota\n")
    for e in out:
        ent = e["entry"] or "?"
        if e["entry"] in PT_HOUSES or str(e["entry"]).startswith(("Coimbra", "Lisboa", "Évora")):
            why = "entrado em Portugal, sem presença continental"
        elif ent in ("", "?"):
            why = "casa de entrada desconhecida"
        else:
            why = f"entrada fora de Portugal ({ent})"
        print(f'| {e["num"]} | {e["name"]} | {e["pname"]} (`{e["db"]}`) | {ent} | {why} |')

    print("\n## Em Pires sem correspondência\n")
    for e in unid:
        motive = ("posterior a 1800 (séc. XIX-XX)" if e["num"] >= 175
                  else NO_MATCH.get(e["num"], "não encontrado no Répertoire"))
        print(f'| {e["num"]} | {e["name"]} | {e["birth"] or "—"} | {e["years"] or "—"} '
              f'| {e["death"] or "—"} | {motive} |')

    print("\n## Na nota e ausentes de Pires\n")
    seen = {e["db"] for e in in131}
    for pid, sec in sorted(my.items(), key=lambda kv: kv[1]):
        if pid in seen:
            continue
        p = by_id.get(pid, {})
        print(f'| § {sec} | {p.get("name","")} | {p.get("nat","")} | {p.get("entrada","")} |')


if __name__ == "__main__":
    main()

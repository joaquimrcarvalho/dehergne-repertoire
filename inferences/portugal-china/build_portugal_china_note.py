"""Entrados na Companhia em Portugal com presença documentada na China — dados da nota
"Portugal-China".

Lê a base do projecto, os `.cli` e as páginas do doc 65 e imprime a lista (131 pessoas),
o apêndice A (só Macau) e o apêndice B (sem China).

Lê a base do projecto (timelink), os `.cli` de `sources/` (estado actual, incluindo
edições ainda não importadas) e as páginas editadas do *Répertoire* de Dehergne na
biblioteca do arquivo, e imprime:

  * a lista cronológica (63 pessoas) com notícia, página e ligação pha view;
  * a tabela do apêndice A (só Macau);
  * a tabela do apêndice B (sem presença na China).

As biografias da nota `coimbra-china.md` foram redigidas a partir das notícias
(atributo `dehergne/obs` de cada pessoa) e não são geradas por este script.

Uso (do directório do projecto):

    ~/venvs/timelink/bin/python inferences/coimbra-china/build_coimbra_china.py

Requisitos: `timelink` (para ler a base) e o directório da biblioteca do pha com as
páginas editadas do doc 65 (variável PAGES_DIR, com valor por omissão).
"""
from __future__ import annotations

import glob
import json
import os
import re
import unicodedata

import pandas as pd

ROOT = "/Users/jrc/develop/dehergne-repertoire-mbook-air"
SOURCES = os.path.join(ROOT, "sources")
DB_DIR = os.path.join(ROOT, "database", "sqlite")
DB_NAME = "dehergne_repertoire_mbook_air"
WIKIDATA_CACHE = os.path.join(
    ROOT, "inferences", "wikidata-references", "locations_wikidata_info.xlsx"
)
PAGES_DIR = (
    "/Users/jrc/jesuit-archive/library/collections/reference-works/"
    "Joseph Dehergne - 1973 - Répertoire des Jésuites de Chine, de 1542 à 1800_2026-09-16/"
    "edited-french-ocr@deepseek-v4-flash"
)
VIEWER = "http://127.0.0.1:8765"
SLUG = (
    "reference-works-joseph-dehergne-1973-repertoire-des-jesuites-de-chine-"
    "de-1542-a-1800"
)

CHINA = {"People's Republic of China", "Qing dynasty", "Ming dynasty",
         "Republic of China", "Yuan dynasty"}
MACAU = re.compile(r"^(macau|macao)", re.I)
TIBET = re.compile(r"(tibet|tsaparang|chaparang)", re.I)
CN = re.compile(
    r"(china|chine|cant[ãa]o|canton|macau|macao|pequim|p[ée]kin|peking|nankin|nanquim|"
    r"chekiang|kiang|shanghai|yangchow|hainan|fukien|fou-kien|tch[öo]-kiang|kan-tcheou|"
    r"quemoy|shangchuan|sancian|lampacao|lampacau)", re.I)
PRESENCE = {"estadia", "chegada", "partida", "morte", "residencia", "trajeto"}

# Decisões editoriais: casos em que o único atributo «continental» engana.
#   Manuel de Sá — só `partida/Pequim/1694`; a notícia diz que foi impedido de ir a
#   Pequim («empêché d'aller à Pékin, il retourne à Goa»). Fica só com Macau.
EDITORIAL_NO_MAINLAND = {"deh-manuel-de-sa"}

# Casas de Portugal: Coimbra, Lisboa (com Arroios), Évora e «Portugal» sem casa indicada.
PT_ENTRY = {"Coimbra", "Lisboa", "Lisboa, Arroios", "Évora", "Portugal"}


def is_portugal_entry(attr) -> bool:
    """True se o atributo `jesuita-entrada` for uma casa de Portugal."""
    v = (attr.the_value or "").strip()
    if v in PT_ENTRY:
        return True
    return v.startswith("Coimbra") or v.startswith("Lisboa") or v.startswith("Évora")

# Notícias cujo cabeçalho o extractor automático não apanha (número em falta, gralha
# de impressão na página, ou cabeçalho partido). Página da notícia no doc 65.
MANUAL_PAGES = {
    "deh-mateus-de-couros": 105,      # cabeçalho "Couros (Coros), Mateus de"
    "deh-manuel-pinto-iii": 244,      # número 647 na linha seguinte
    "deh-feliciano-da-silva": 287,    # impresso 712 (gralha por 772)
    "deh-francisco-da-silva-i": 287,  # impresso 713 (gralha por 773)
    "deh-antonio-rodrigues-ii": 263,  # notícia 699a, linha sem número
    "deh-joao-rodrigues-de-sainan": 264,  # notícia 704a
    "deh-luis-de-carvalho-i": 84,
    "deh-francisco-roiz": 264,        # notícia 702, número isolado
    "deh-francisco-vieira": 329,
    "deh-manuel-ribeiro-senior": 255,
    "deh-manuel-de-carvalho-i": 84,
    "deh-manoel-soares": 294,       # impresso 197 (gralha por 797)
    "deh-diogo-lopes": 193,          # notícia 486a (sufixo de letra)
    "deh-francisco-da-silveira": 289,  # notícia 779a; impresso «T19a» (gralha por 719a)
    "deh-joao-cortes": 100,          # cabeçalho «Cortes Joäo … 201» (sem vírgula)
    "deh-francisco-da-silva-iii": 287,  # notícia 775; impresso 715
}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


# --------------------------------------------------------------------------- #
# 1. Pessoas com jesuita-entrada = Coimbra (base do projecto)
# --------------------------------------------------------------------------- #
def coimbra_people() -> dict[str, dict]:
    from timelink.api.database import TimelinkDatabase
    from timelink.api.models import Person
    from sqlalchemy import select

    db = TimelinkDatabase(db_name=DB_NAME, db_type="sqlite", db_path=DB_DIR)
    out: dict[str, dict] = {}
    with db.session() as session:
        for p in session.execute(select(Person)).scalars().all():
            attrs = list(p.attributes)
            ent = [a for a in attrs if a.the_type == "jesuita-entrada"]
            if not ent or not any(is_portugal_entry(a) for a in ent):
                continue
            out[p.id] = {
                "id": p.id, "name": p.name,
                "entrada": next((a.the_date for a in attrs
                                 if a.the_type == "jesuita-entrada"
                                 and is_portugal_entry(a)), ""),
                "casa": next((a.the_value for a in attrs
                              if a.the_type == "jesuita-entrada"
                              and is_portugal_entry(a)), ""),
                "dehergne": next((str(a.the_value).strip() for a in attrs
                                  if a.the_type == "dehergne"), ""),
            }
    return out


# --------------------------------------------------------------------------- #
# 2. Atributos actuais dos `.cli` (o diff pode estar à frente da base)
# --------------------------------------------------------------------------- #
def parse_cli(people: set[str]) -> dict[str, list[dict]]:
    blocks: dict[str, list[dict]] = {}
    for path in sorted(glob.glob(os.path.join(SOURCES, "dehergne-*.cli"))):
        lines = open(path, encoding="utf-8").read().splitlines()
        cur, indent, buf, skip = None, 0, [], None
        for ln in lines:
            m = re.match(r"^(\s*)n\$[^/]+/id=(deh-[a-z0-9\-]+)", ln)
            if m:
                if cur:
                    blocks[cur] = buf
                cur = m.group(2) if m.group(2) in people else None
                indent, buf, skip = len(m.group(1)), [ln], None
                continue
            if cur is None:
                continue
            s, li = ln.strip(), len(ln) - len(ln.lstrip())
            if s and li <= indent:
                blocks[cur], cur, buf, skip = buf, None, [], None
                continue
            msub = re.match(r"^(\s*)(?:referido|n)\$", ln)
            if msub:                      # sub-bloco: não é da pessoa
                skip = len(msub.group(1))
                continue
            if skip is not None:
                if s and li <= skip:
                    skip = None
                else:
                    continue
            buf.append(ln)
        if cur:
            blocks[cur] = buf

    def parse_attr(line: str) -> dict | None:
        s = line.strip()
        m = re.match(r"ls\$([A-Za-z0-9\-_]+)/(.*)$", s, re.S)
        if not m:
            return None
        typ, rest = m.group(1), m.group(2)
        obs = None
        if "/obs=" in rest:
            rest, obs = rest.split("/obs=", 1)
        date = None
        m2 = re.search(r"/(\d{4,8})(?:%[0-9]+)?(?:#([^/]*))?$", rest)
        if m2:
            date, rest = m2.group(1), rest[:m2.start()]
        comment = None
        if "#" in rest:
            rest, comment = rest.split("#", 1)
        return {"type": typ, "value": rest.split("%", 1)[0].strip(), "date": date,
                "comment": (comment or "").strip(), "obs": (obs or "").strip()}

    attrs: dict[str, list[dict]] = {}
    for pid, buf in blocks.items():
        joined, i = [], 0
        while i < len(buf):
            ln = buf[i]
            if '"""' in ln:
                acc, i = ln, i + 1
                while i < len(buf) and '"""' not in acc[acc.index('"""') + 3:]:
                    acc += "\n" + buf[i]
                    i += 1
                joined.append(acc)
            else:
                joined.append(ln)
                i += 1
        attrs[pid] = [a for a in map(parse_attr, joined) if a]
    return attrs


# --------------------------------------------------------------------------- #
# 3. Presença na China a partir dos atributos de lugar
# --------------------------------------------------------------------------- #
def classify(attrs: dict[str, list[dict]]) -> dict[str, dict]:
    wd = pd.read_excel(WIKIDATA_CACHE, dtype=str)
    wd = wd.drop_duplicates("wikidata_id").set_index("wikidata_id")
    out = {}
    for pid, aa in attrs.items():
        china, tibet = [], []
        for a in aa:
            if a["type"] not in PRESENCE:
                continue
            v = (a["value"] or "").strip()
            if not v or v.startswith("["):
                continue
            q = re.search(r"@wikidata:(Q\d+)", a["comment"] or "")
            country = None
            if q and q.group(1) in wd.index:
                country = wd.loc[q.group(1), "country_label"]
            is_cn = (country in CHINA) if isinstance(country, str) else bool(CN.search(v))
            if TIBET.search(v):
                tibet.append(v)
            elif is_cn:
                china.append(v)
        mainland = [v for v in china if not MACAU.match(v)]
        out[pid] = {"n_china": len(china), "n_mainland": len(mainland),
                    "macau_only": bool(china) and not mainland,
                    "china_places": sorted(set(china)),
                    "mainland_places": sorted(set(mainland)),
                    "tibet": sorted(set(tibet))}
    return out


# --------------------------------------------------------------------------- #
# 4. Notícia -> página do doc 65
# --------------------------------------------------------------------------- #
def notice_pages() -> dict[str, int]:
    pages = {}
    if not os.path.isdir(PAGES_DIR):
        return pages
    for f in sorted(os.listdir(PAGES_DIR)):
        m = re.match(r"page-(\d+)\.md$", f)
        if m:
            pages[int(m.group(1))] = open(os.path.join(PAGES_DIR, f), encoding="utf-8").read()
    year = re.compile(r"\b1[5-8]\d\d\b")
    heads = []
    for p in sorted(pages):
        body = pages[p].split("\n---", 1)[-1]
        for line in body.splitlines():
            line = line.strip()
            m = re.match(r"^(?P<rest>[^\n]{3,150}?)\s*(?:P\.\s*)?(?P<num>\d{1,3})(?:[a-z])?\s*$", line)
            if not m:
                continue
            rest, n = m.group("rest").strip(), int(m.group("num"))
            if not (1 <= n <= 1000) or not rest or not rest[0].isupper():
                continue
            if "," not in rest[:45] or year.search(rest):
                continue
            head = rest.split(",")[0].strip()
            if re.search(r"\d", head) or len(head) > 30:
                continue
            heads.append((n, p, head))
    return heads


def main() -> None:
    people = coimbra_people()
    attrs = parse_cli(set(people))
    cls = classify(attrs)
    heads = notice_pages()

    mainland, macau, rest = [], [], []
    for pid, p in people.items():
        if re.search(r"-ref\d+$", pid) or pid not in attrs:
            continue
        c = cls.get(pid, {})
        p.update(c)
        # data de entrada: preferir a entrada em Coimbra registada nos `.cli`
        for a in attrs.get(pid, []):
            if a["type"] == "jesuita-entrada" and a["value"].startswith("Coimbra") and a["date"]:
                p["entrada"] = a["date"]
                break
        if pid in EDITORIAL_NO_MAINLAND:
            p["n_mainland"] = 0
            p["macau_only"] = True
        if c.get("n_mainland", 0) > 0 and pid not in EDITORIAL_NO_MAINLAND:
            mainland.append(p)
        elif c.get("n_china", 0) > 0:
            macau.append(p)
        else:
            rest.append(p)

    for lst in (mainland, macau, rest):
        lst.sort(key=lambda p: p.get("entrada") or "9999")

    def page_for(p):
        if p["id"] in MANUAL_PAGES:
            return MANUAL_PAGES[p["id"]]
        try:
            n = int(p.get("dehergne") or "")
        except ValueError:
            return None
        surname = norm(p["name"].split()[0])
        cands = [(pg, h) for (num, pg, h) in heads if num == n]
        for pg, h in cands:
            if norm(h).startswith(surname):
                return pg
        return cands[0][0] if cands else None

    def link(p):
        pg = page_for(p)
        return f"[doc 65, p. {pg}]({VIEWER}/doc/{SLUG}/p{pg})" if pg else "—"

    total = len(mainland) + len(macau) + len(rest)
    print(f"Entrados em Portugal: {total} pessoas "
          f"({len(mainland)} China continental · {len(macau)} só Macau · {len(rest)} sem China)"
          f" — {len(people) - total} registo(s) `referido` excluído(s)\n")
    print("## Lista (China continental), por data de entrada\n")
    import collections
    print("Casas:", dict(collections.Counter(p.get("casa", "") for p in mainland)), "\n")
    for i, p in enumerate(mainland, 1):
        p["n"] = i
        print(f"{i:2d}. {p['entrada'] or '?':>8}  {p.get('casa',''):<18} {p['name']:<32} "
              f"n.º {str(p.get('dehergne') or '?'):>4}  "
              f"{', '.join(p['mainland_places'][:3])}  {link(p)}")

    print("\n## Ordem de embarque (ou de chegada, quando falta o embarque)\n")
    def emb_key(p):
        A = attrs.get(p["id"], [])
        emb = next((a for a in A if a["type"] == "embarque" and a["date"] and a["date"] != "0"), None)
        if emb:
            ship = (emb["value"] or "").strip()
            return emb["date"], ("embarque " + ship if ship and ship != "?" else "embarque (navio ?)"), p
        arr = [a for a in A if a["type"] in ("chegada", "estadia") and a["date"]
               and a["date"] != "0" and CN.search(a["value"] or "") and
               not a["value"].startswith("[")]
        if arr:
            return min(a["date"] for a in arr), "chegada (sem embarque)", p
        return "99999999", "sem data", p
    for key, label, p in sorted((emb_key(p) for p in mainland), key=lambda t: (t[0], t[2]["name"])):
        date = "" if key == "99999999" else key
        print(f"- {date:>8}  {label:<26} {p['name']:<32} § {p.get('n','')}")
    print("\n## Apêndice A — só Macau\n")
    for p in macau:
        print(f"- {p['entrada'] or '?':>8}  {p['name']:<32} "
              f"{', '.join(p['china_places'][:2])}  {link(p)}")

    print("\n## Apêndice B — sem presença na China\n")
    for p in rest:
        print(f"- {p['entrada'] or '?':>8}  {p['name']:<32} {link(p)}")

    print("\nVerificação: as páginas devem conter a notícia; abra 2 ou 3 ligações "
          "e confirme o cabeçalho.")


if __name__ == "__main__":
    main()

"""Ligações para os catálogos ARSI Lusitania.

1. Os que estão no pha (colecção jesuit-catalogues, docs 28, 31, 36, 231, 253-255, 307).
2. Os que estão no SSD ARSI: cada catálogo tem um HTML com as imagens embebidas em
   /Volumes/ARSI/ARSI Lusitania/v2-2025-01-19/indexes/catalogos/<nota>.html
"""
from __future__ import annotations
import json, os, re, sqlite3

ARSI = "/Volumes/ARSI/ARSI Lusitania/v2-2025-01-19"
CATDIR = os.path.join(ARSI, "indexes", "catalogos")
VIEWER = "http://127.0.0.1:8765"
DB = "file:/Users/jrc/jesuit-archive/archive.db?mode=ro"

def norm_vol(s: str) -> str:
    return re.sub(r"[^0-9IVXAB]", "", (s or "").upper().replace(" ", ""))

def num(s):
    m = re.match(r"(\d+)", str(s or ""))
    return int(m.group(1)) if m else None

with open("/tmp/lus_cats.json") as f:
    _cats = json.load(f)
CATS = []
for c in _cats:
    if not c.get("start") or not c.get("end"):
        continue
    for f in c["folders"]:
        m = re.search(r"LUS\.\s*([0-9]+)\s*([IVX]+)?\s*([ABab])?", f)
        if m:
            vol = norm_vol((m.group(1) or "") + (m.group(2) or "") + (m.group(3) or ""))
            CATS.append({"vol": vol, "start": c["start"], "end": c["end"],
                         "note": c["note"], "year": c.get("year")})

_con = sqlite3.connect(DB, uri=True)
PHA = {}
for doc_id, fname in _con.execute(
        "select id, filename from documents where dir_path like '%jesuit-catalogues%' and filename like '%LUS%'"):
    m = re.search(r"LUS-?([0-9]+)([IVX]+)?-(\d+)", fname)
    if m:
        vol = norm_vol((m.group(1) or "") + (m.group(2) or ""))
        PHA.setdefault((vol, int(m.group(3))), doc_id)

def find_cat(vol: str, folio: int):
    v = norm_vol(vol)
    hits = [c for c in CATS if c["vol"] == v and c["start"] <= folio <= c["end"]]
    if not hits:
        return None
    # preferir o volume exato (46 antes de 46A), depois o intervalo mais estreito
    hits.sort(key=lambda c: (c["vol"] != v, c["end"] - c["start"]))
    return hits[0]

def link_for(vol: str, folio: int):
    c = find_cat(vol, folio)
    if not c:
        doc = PHA.get((norm_vol(vol), folio))
        if doc:
            return f"{VIEWER}/doc/{_slug(doc)}/p1", "pha"
        return None, "sem catálogo indexado"
    doc = PHA.get((c["vol"], c["start"]))
    if doc:
        return f"{VIEWER}/doc/{_slug(doc)}/p1", "pha"
    html = os.path.join(CATDIR, c["note"] + ".html")
    if os.path.exists(html):
        return "file://" + html.replace(" ", "%20"), "arsi"
    return None, "catálogo sem HTML"

def _slug(doc_id: int) -> str:
    import unicodedata
    row = _con.execute("select filename, dir_path from documents where id=?", (doc_id,)).fetchone()
    coll = row[1].split("collections/", 1)[-1]
    s = unicodedata.normalize("NFKD", coll.replace("/", "-") + "-" + row[0].replace(".pdf", ""))
    s = "".join(ch for ch in s if not unicodedata.combining(ch)).lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

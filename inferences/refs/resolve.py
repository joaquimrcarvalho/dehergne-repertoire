"""Resolve cotes de Dehergne em ligações para o visualizador pha.

Mapas:
  * W  — número de entrada na *Liste der Jesuiten-Indienfahrer* (doc 66) -> página
         (mapa construído a partir das páginas transcritas; ver maps.json)
  * Pf. — página dos *Notices* de Pfister: t1 (doc 47, deslocamento +39, pp. 1-579),
         t2 (doc 50, deslocamento -534, pp. 580-1195)
  * DI — *Documenta Indica*: volume romano -> documento + deslocamento impresso->pdf
  * FR — Franco, *Imagem da virtude* (Coimbra 1719, vols. I e II)
Os documentos Lus./JS/Goa/HS/SF/JA estão no SSD ARSI; não têm cópia no pha.
"""
from __future__ import annotations
import json, os, re, sqlite3, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REF = os.path.join(ROOT, "inferences", "refs")
VIEWER = "http://127.0.0.1:8765"
DB = "file:/Users/jrc/jesuit-archive/archive.db?mode=ro"

with open(os.path.join(REF, "maps.json")) as f:
    _maps = json.load(f)
WMAP = {int(k): v for k, v in _maps["w"].items()}

DI = {"I": (19, 140), "II": (68, 64), "III": (69, 86), "IV": (70, 69), "V": (71, 84),
      "VI": (77, 74), "VII": (78, 80), "VIII": (79, 97), "IX": (80, 70), "X": (81, 70),
      "XI": (82, 86), "XII": (83, 69), "XIII": (84, 49), "XIV": (89, 93), "XV": (90, 81),
      "XVI": (91, 104)}
PF = {"t1": (47, 39, 1, 579), "t2": (50, -534, 580, 1195)}
FR = {"coimbra-1719-v1": (54, 20), "coimbra-1719-v2": (55, 18)}

_con = sqlite3.connect(DB, uri=True)

def _slugify(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub(r"\[\.\.\.\]", "", s)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def slug(doc_id: int) -> str:
    row = _con.execute("select filename, dir_path from documents where id=?", (doc_id,)).fetchone()
    coll = row[1].split("collections/", 1)[-1]
    return _slugify(coll.replace("/", "-") + "-" + row[0].replace(".pdf", ""))

def url(doc_id: int, page: int) -> str:
    return f"{VIEWER}/doc/{slug(doc_id)}/p{page}"

def w_page(n: int):
    return WMAP.get(n)

def pf_page(n: int):
    for _, (doc, off, lo, hi) in PF.items():
        if lo <= n <= hi:
            p = n + off
            return doc, p if 1 <= p <= 2000 else None
    return None, None

def di_page(vol: str, page: int):
    if vol not in DI:
        return None, None
    doc, off = DI[vol]
    return doc, page + off

def fr_page(label: str, page: int):
    if label not in FR:
        return None, None
    doc, off = FR[label]
    return doc, page + off

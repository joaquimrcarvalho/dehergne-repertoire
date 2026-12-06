# `jesuit-entry.ipynb` — what is missing for the recruitment tables

## Short answer

The notebook already extracts the **raw ingredients** (entry place, nationality,
birth, embarkation, dates) and has a decade count and a Coimbra-only drill-down.
It does **not** contain the analytical layer needed for the three recruitment
tables:

1. a deduplicated **person-level** table (one row per `n$` entry);
2. a **China-presence** classification (who was actually in China, who was only
   in Macau, who only departed for China);
3. **historical periods** instead of fixed decades;
4. **nationality × period** crosstabs;
5. the three Portuguese novitiates side by side (**Coimbra, Lisboa/Santo Antão,
   Évora**) plus Goa/Macau/unknown;
6. any denominator for **novitiate size** (not in the database).

## Where the gap is

| Need | Existing cell | What it does | Gap |
|---|---|---|---|
| Population | 8 | `entities_with_attribute(...)` filtered to `groupname='n'` | can duplicate a person when there are several `embarque`/`nascimento` attributes; no `attr_id`/dedup |
| Entry totals | 4 | `attribute_values('jesuita-entrada')` | counts **attributes**, not persons; includes `referido$` |
| Nationality × entry | 8, 18–22 | lists nationality; counts by decade from 1540 | no crosstab; no historical periods; missing dates not handled |
| China vs non-China | — | — | no use of `estadia/chegada/morte/partida` + Wikidata country |
| Portuguese novitiates | 31–41 | `place_of_entry = "Coimbra"` | one place at a time; no Lisboa/Santo Antão, Évora, Goa/Macau, unknown; no comparison |
| Novitiate size | — | — | no data in the database |

Two existing scripts already implement the China classification and can be
reused instead of rewriting it:

* `inferences/portugal-china/build_portugal_china.py` (all Portuguese, with
  `in_china`, `in_mainland`, `macau_only`, `reasons`);
* `inferences/coimbra-china/build_coimbra_china.py` (the same logic for Coimbra).

The logic is duplicated in both. It has now been **refactored into
`dehergne_util.py`** (`load_dehergne_attributes`,
`build_dehergne_person_table`, `nationality_period_crosstab`,
`novitiate_period_crosstab`, `novitiate_size_summary`); the notebook and both
scripts can import it from there.

## Proposed notebook modification

Insert a new section after cell 22 (`Make a graph ignoring period < 1540`), before
`Place of entry "unkown" with country and place of birth`. One markdown cell
plus five code cells:

### Cell A (markdown)

```markdown
## 3. Recruitment: nationality, periods and novitiates

Population: all main entries (`n$`, `groupname='n'`), one row per person.
Periods: 1552–1610 · 1611–1644 · 1645–1687 · 1688–1724 · 1725–1800.
"Vocation" = dated by entry into the Society; "missionary in China" = dated by
first confirmed presence in China. Macau is shown separately from mainland China.
```

### Cell B — person-level base (one row per person)

```python
# One row per main entry, no cartesian product.
# The helpers now live in notebooks/dehergne_util.py:
from dehergne_util import load_dehergne_attributes, build_dehergne_person_table

attrs = load_dehergne_attributes(tlnb.db)   # goes through the Timelink ORM
persons = build_dehergne_person_table(attrs)
persons[["id", "name", "nacionalidade", "entrada_local", "entrada_ano",
         "in_china", "in_china_broad", "partida_only", "in_mainland",
         "macau_only", "per_voc", "per_china"]].head()
```

### Cell C — China presence check (sanity)

```python
persons.groupby(["in_china", "in_mainland", "macau_only"]).size()
persons.loc[persons.partida_only,
            ["id", "name", "nacionalidade", "primeira_china_ano_broad"]]
```

This is the cell that makes the "in fact in China" distinction visible. It
excludes `partida` (destination of a journey, not proof of arrival); those cases
go to `partida_only`.

### Cell D — Table 1: nationality × period

```python
from dehergne_util import nationality_period_crosstab

t1_vocations = nationality_period_crosstab(persons, "per_voc")   # all records
t1_china     = nationality_period_crosstab(persons[persons.in_china], "per_china")
t1_mainland  = nationality_period_crosstab(persons[persons.in_mainland], "per_china")
t1_partida   = nationality_period_crosstab(persons[persons.partida_only], "per_china_broad")
t1_vocations
```

### Cell E — Table 2: Portuguese novitiates by period

```python
from dehergne_util import novitiate_period_crosstab

pt = persons[persons.nacionalidade == "Portugal"].copy()
novitiate_period_crosstab(pt)                       # all Portuguese
novitiate_period_crosstab(pt[pt.in_china])          # Portuguese in China
```

### Cell F — Table 3: novitiate output vs. size, and export

```python
from dehergne_util import novitiate_size_summary
t3 = novitiate_size_summary(persons)
t3   # dimensao_noviciado_externa / missionarios_por_100_novicos are to be filled
     # from external catalogues; they are not in Dehergne.

with pd.ExcelWriter("../inferences/recruitment/recruitment_tables.xlsx") as w:
    t1_vocations.to_excel(w, sheet_name="T1A_vocations_all")
    t1_china.to_excel(w, sheet_name="T1B_china")
    t1_mainland.to_excel(w, sheet_name="T1C_mainland")
    t1_partida.to_excel(w, sheet_name="T1B2_partida_only")
    novitiate_period_crosstab(pt).to_excel(w, sheet_name="T2A_PT_all")
    novitiate_period_crosstab(pt[pt.in_china]).to_excel(w, sheet_name="T2B_PT_china")
    t3.to_excel(w, sheet_name="T3_novitiate_size")
    persons.to_excel(w, sheet_name="person_level", index=False)
```

## Fixes to existing cells (independent of the new section)

1. **Cell 4**: `attribute_values` counts attribute occurrences. For totals, use
   `persons.groupby("entrada_local").size()` or `attribute_values` then divide by
   the number of dates per value; state whether `referido$` is included.
2. **Cell 8**: `entities_with_attribute` can return several rows per person
   (multiple `embarque`, `nascimento`, double `jesuita-entrada`). Deduplicate on
   `id` + `attr_id`, or use the person-level table above.
3. **Cell 18**: `astype(int)` fails on missing dates and turns `0` into a
   pseudo-period. Replace with:
   ```python
   ano = persons["entrada_ano"]
   periodo = ano.map(lambda y: "Sem data" if pd.isna(y) else ...)
   ```
4. **Cell 24**: it overwrites `jesuita_entrada_full` with the `?` subset. Rename
   it (`jesuita_entrada_unknown`) so cell 59 does not silently use the wrong
   population.
5. **Cell 16**: `nacionalidade == "Portugal"` misses values with variants or
   multiple nationalities; normalise first (`str.strip`, split on `|`).
6. **Cell 31**: `place_of_entry` is global state used by later cells; after the
   new section, reset it or use explicit variables.

## The one thing the notebook cannot compute

Table 3 needs the **size of the novitiate** (number of novices), which is not an
attribute in this database. `entradas_registadas` (111 Coimbra, 80 Lisboa, 41
Évora) is the number of China-related people Dehergne records — a lower bound,
not the college size. Add a small external table with one row per novitiate and
period:

| noviciate | period | novices (n) | source |
|---|---|---|---|
| Coimbra | 1552–1610 | … | catalogue / visitation |
| Santo Antão | 1552–1610 | … | catalogue / visitation |
| Évora | 1552–1610 | … | catalogue / visitation |

Examples found in the literature (to be checked and completed, not used as a
series): 62 novices at Coimbra in 1563; 41 admissions at Coimbra and Évora in
1567; 71 novices in all Portuguese novitiates in 1574; 39 in 1578
([Monumenta Historica](https://repositorio.ulisboa.pt/bitstream/10451/28643/1/vol_II_monumenta_historica_simples_1_8_2017.pdf)).

# HANDOVER: Markdown generation + co-presence port to `dehergne-repertoire-mbook-air`

> **⚠️ MIGRATED — do not continue work in the source directory.**
> This work has been migrated to `/Users/jrc/develop/dehergne-repertoire-mbook-air`.
> Any session finding this file in `/Users/jrc/mhk-home/sources/dehergne/` should
> NOT continue development here — the source directory was wiped and restored
> from Time Machine and is superseded. Port the files listed below to the target
> directory and continue all work there.

**From session:** sess_a24850bc (worked in `/Users/jrc/mhk-home/sources/dehergne`)
**To session:** working in `/Users/jrc/develop/dehergne-repertoire-mbook-air`
**Date of analysis:** 2026-11-12

## Context

This session rebuilt the markdown-export pipeline for Timelink databases:
YAML frontmatter (Obsidian properties), bilingual PT/EN biographical notes,
structured timeline tables, relations tables, notes section, value__type
index pages, type-summary pages, wikidata/QID aggregation pages with
co-presence tables and Mermaid Gantt charts, and two network exports
(person-person and bipartite person-place).

The work was done in `/Users/jrc/mhk-home/sources/dehergne` (NOT a git repo,
restored from Time Machine). The target directory
`/Users/jrc/develop/dehergne-repertoire-mbook-air` has an EARLIER snapshot:
the three Python engines are already synced, but the template layer,
`dehergne_util.py`, and the notebook are OUTDATED and two new templates are
MISSING.

Full status docs: see `STATUS.md` in this directory and in
`../copresence-analysis-status/`.

## What is already synced (verified identical — do NOT copy)

- `notebooks/biographical_note.py`
- `notebooks/copresence.py`
- `notebooks/temporal_semantics.py`
- `notebooks/biographical_note_spec.md`
- `notebooks/temporal_semantics_spec.md`

## What must be ported (7 files to copy from source to target)

All source paths relative to `/Users/jrc/mhk-home/sources/dehergne/`,
target paths relative to `/Users/jrc/develop/dehergne-repertoire-mbook-air/`.

### 1. `notebooks/dehergne_util.py` → `notebooks/dehergne_util.py`
**698 diff lines.** The target version is missing:
- `effective_id(model)` — COALESCE(real_entity_id, occurrence_id) for
  partially-linked databases
- `normalize_persons(persons)` — dedup by effective_id
- `generate_wikidata_notes(persons, output_dir, ...)` — per-QID aggregation
  pages with romanization unification, co-presence section, Mermaid Gantt
- `generate_index_notes` / `generate_type_summaries` / `collect_index_entries`
  / `render_index_note` / `render_type_summary` — value__type and type-summary
  index pages
- `fetch_wikidata_labels` / `_load_wd_cache` / `_save_wd_cache` — cached
  Wikidata API label lookup
- `_value_comment(bioitem)` / `_note_for_bioitem(bioitem)` — surfaces obs +
  `original:` wording + value-comments + date-comments (all four channels)
- `_clean_obs` — strips Kleio triple-quotes and indentation
- `EXCLUDE_ATTRIBUTE_VALUE_INDEX`, `SUMMARY_ATTRIBUTE_TYPES` configs
- `NOTE_TYPES = {"dehergne", "nota", "bibliografia"}`

### 2. `notebooks/people-search-display.ipynb` → `notebooks/people-search-display.ipynb`
**216 diff lines.** Cell 8 changes:
- Imports: `biographical_note`, `copresence` modules
- Registers Jinja globals: `generate_biographical_note`, `type_link`
- Expands persons with `expand_with_identifications(persons, session)`
  before the render loop
- After entity pages: calls `generate_index_notes`, `generate_type_summaries`,
  `generate_wikidata_notes(persons, index_dir + "wikidata/")`, and
  `export_copresence_network(persons, f"{output_dir}copresence.graphml")`
- `generate_index = True` flag

### 3. `templates/markdown/base/entity_frontmatter.j2` → same path
**NEW FILE — does not exist in target.**
YAML frontmatter for Obsidian properties. None-safe (omits null fields —
critical for REntity which has no groupname/source/inside/order/level/line).
Emits `real_person_ids` for Person, `occurrences` for REntity.

### 4. `templates/markdown/base/entity_bio_note.j2` → same path
**NEW FILE — does not exist in target.**
Bilingual PT/EN biographical note. Calls `generate_biographical_note(model, db, languages)`.
Included after the header, before Links.

### 5. `templates/markdown/base/entity_timeline_narrative.j2` → same path
Target has the OLD version (nested bullets). New version:
- Table format: `| Date | Type | Value | Note | Occ |` (Occ only for REntity)
- Type column: `type_link(it.type)` → links to type-summary page
- Value column: `value_link(it.type, it.value)` → links to value__type page
- Wikidata: local wikilink `→ [[Q171943]]` (not online URL)
- Note column: obs/original/date-comment via `_note_for_bioitem`
- Occ column: `[n](source_entity_id)` linking to contributing occurrence
- After timeline: `### Relations` (dated table, direction-aware) then
  `### Notes` (in that order)
- `bio` is computed ONCE in entity_default_narrative.j2 and shared

### 6. `templates/markdown/base/entity_default_narrative.j2` → same path
Target has the OLD version. New version:
- Computes `bio = build_biography(model, follow_identification, db)` once,
  shared with links + timeline templates
- Includes `entity_bio_note.j2` after header, before Links
- No "Entity details" footer table (moved to frontmatter)

### 7. `templates/markdown/base/entity_links_narrative.j2` → same path
Target has the OLD version. New version:
- Adds `#` column (occurrence number) when `bio.is_real_entity` — numbers
  match the Occ column in the Timeline
- Wikilinks for Link ID and Entity columns

## Cleanup in target (3 files to DELETE)

These are dead templates removed in the source (functionality moved inline):
- `templates/markdown/base/bio_item_attribute.j2`
- `templates/markdown/base/bio_item_relation.j2`
- `templates/markdown/base/entity_bioitem_narrative.j2`

## Also port (status/documentation, optional but recommended)

- `inferences/markdown-generation-status/` (directory with STATUS.md +
  biographical_note_spec.md)
- `inferences/copresence-analysis-status/` (directory with STATUS.md +
  temporal_semantics.py + temporal_semantics_spec.md + copresence.py)
- `inferences/wikidata-references/wd_labels_cache.json` — cached Wikidata
  API labels (~90 QIDs; avoids re-fetching)

## Design decisions embedded in the code (so the porting session doesn't
## accidentally regress them)

1. **Point events** (`jesuita-votos-local`, `jesuita-ordenacao-padre`) mean
   "present on this date" — they do NOT start or end stay intervals. If
   within an existing segment at the same place: absorbed. If standalone:
   same-day `[date, date]` interval.
2. **Terminating events** (`embarque`, `partida`) close the current stay
   interval even without a recorded arrival elsewhere.
3. **Open intervals** (persons with no morte date, 58.5% of DB) are capped
   at start + 15 years and excluded from co-presence by default.
4. **Wikidata pairing**: base attributes pair with their `@wikidata`
   companion by POSITION within a normalized year (i-th base ↔ i-th
   companion). A plain (type, year) index is unsafe when two places share a
   year (Macau/Japão both in 1598 bug).
5. **`entity` field on bioitems**: for REntity records, each bioitem's
   `entity` attribute is the SOURCE OCCURRENCE id — used for the Occ column
   and to trace aggregated attributes back to their occurrence.
6. **REntity relation direction**: check `b.origin` against the set of
   occurrence ids (not `model.id`) — relations on REntities are contributed
   by occurrences, so origin is the occurrence id, not the rentity id.
7. **Partially-linked databases**: use `effective_id` =
   COALESCE(real_entity_id, occurrence_id) as the grouping key everywhere.
   The `linked_entities` DB view does not exist yet (timelink-py issue #90).
8. **Index dedup**: value__type pages dedupe by `(date, real_entity)` —
   when the same event appears in both a Person and its REntity, keep only
   the Person row.
9. **Gantt chart**: show ALL intervals (no cap) — capping by overlap count
   or by date drops significant short-stay persons.
10. **Network edge weight**: `max(1, years)` — sub-year overlaps still get
    weight 1 (Gephi rejects weight=0).
11. **Place names in bio notes**: `[transcription](QID)` — the name itself
    links to the local QID page; modern name in parens only when it differs.
12. **Frontmatter None-safety**: omit fields that are None (REntity has no
    groupname/source/inside/order/level/line — emitting them as the string
    "None" breaks Obsidian's property parser).
13. **`description` excluded from `get_element_names()` loop** in
    frontmatter (REntity exposes it as an element → duplicate YAML key).

## Verification after porting

```bash
# 1. All imports work
cd notebooks && ../.venv/bin/python -c "
from dehergne_util import build_biography, effective_id, generate_wikidata_notes
from biographical_note import generate_biographical_note
from copresence import detect_copresence, export_copresence_network
from temporal_semantics import TemporalRole
print('OK')"

# 2. Generate one page and check:
#    - starts with --- (frontmatter)
#    - has ### Biographical note (PT + EN sections)
#    - has ### Timeline with | Date | Type | Value | Note | table
#    - has ### Relations before ### Notes
#    - wikidata links are [[Qxxxx]] not URLs

# 3. Generate wikidata pages and check Q45412 has:
#    - Transcribed variants list
#    - single chronological table with Variant column
#    - ### Co-presence section
#    - ```mermaid gantt chart
```

## Sample of expected bio-note output (deh-antonio-de-almeida)

```markdown
### Biographical note

## Português

**António de Almeida** (nome chinês: Mei Ngan-tong Li-Sieou), jesuíta de Portugal, Padre.

Nasceu em 1557 em [Trancoso, diocese de Viseu](Q686868) (Trancoso). Entrou na
Companhia de Jesus em [Coimbra](Q45412) em 1576-01-04. Embarcou para o Oriente
no navio *Relíquias* (1584-04-10). Foi ordenado padre em [Goa](Q1171) em
1585-03-25. Residiu em [Macau](Q14773) (1585-07-31), [Cantão](Q16572)
(Guangzhou) (1585-10-08)... Faleceu em 1591-10-17 em [Shiuchow](Q1346617).
```

## Questions / contact

The source session's Obsidian tracking notes:
- `jrc-notes/01 Notes/markdown-generation.md`
- `jrc-notes/01 Notes/co-residence networks and charts.md`

GitHub issues that affect this work:
- timelink-py #92 — complex dates (sorting of `>1580`/`<1623`/ranges)
- timelink-py #93 — API documentation coverage
- timelink-py #90 — `linked_entities` view (would replace `effective_id()`)

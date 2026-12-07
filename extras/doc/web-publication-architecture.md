# A Markdown-based public edition of the Dehergne Repertoire

**Status:** architecture proposal for discussion — not yet a plan or an implementation
**Date:** 2026-11-30
**Scope:** turn the Timelink database into a browsable, citable, community-editable
publication on the web, built automatically from a tagged commit.

---

## Contents

1. [Recommendation in one page](#1-recommendation-in-one-page)
2. [What already exists, and what is missing](#2-what-already-exists-and-what-is-missing)
3. [Design principles](#3-design-principles)
4. [Architecture at a glance](#4-architecture-at-a-glance)
5. [Repository layout](#5-repository-layout)
6. [The public data snapshot](#6-the-public-data-snapshot)
7. [Page types and URLs](#7-page-types-and-urls)
8. [Translation architecture](#8-translation-architecture)
9. [Maps](#9-maps)
10. [The site layer: MkDocs Material](#10-the-site-layer-mkdocs-material)
11. [CI/CD: tag → build → deploy](#11-cicd-tag--build--deploy)
12. [Community contributions](#12-community-contributions)
13. [Scholarly rigour and provenance](#13-scholarly-rigour-and-provenance)
14. [Phased roadmap](#14-phased-roadmap)
15. [Decisions needed before the plan](#15-decisions-needed-before-the-plan)
16. [Risks and mitigations](#16-risks-and-mitigations)
17. [Appendix: illustrative snippets](#17-appendix-illustrative-snippets)
18. [Summary](#18-summary)

---

## 1. Recommendation in one page

Use **GitHub Pages with MkDocs Material**, not GitHub Wiki.

Publish a **static scholarly edition** generated from a **versioned public data
snapshot** committed to this repository. The Timelink database remains the
editorial source of truth; the public site is a read-only, reproducible edition
of it. GitHub Actions runs on a tag such as `site-v2026.11.30`, validates the
snapshot, renders Markdown pages, builds the site, and deploys it to Pages.

The main design decisions I recommend are:

| Decision | Recommendation | Why |
|---|---|---|
| Hosting | GitHub Pages (Actions deployment) | Full control of theme, search, maps, URLs, redirects and versioning; no server to maintain |
| Wiki? | No, not for the database | Wiki is a separate git repository, not built by Actions, limited navigation/search, no custom JS/maps, no PR review |
| Site generator | MkDocs Material | Python-native, Markdown, excellent search, tags, responsive theme, easy CI, large digital-humanities user base |
| Content source | Structured data snapshot + translation tables + Jinja templates | 2,000+ pages stay reproducible; no 2,000 generated files in git; translations and data are reviewable independently |
| Data in CI | Committed `data/public/*.jsonl` snapshot | CI needs no Timelink DB, Kleio server, Docker, or Wikidata network access |
| Markdown | Generated at build time | Markdown is the publishing format, not the database; the canonical source stays structured |
| Language | English primary; Portuguese/French originals always visible; optional PT narrative toggle | Serves the international audience without erasing the source |
| Translation | Controlled vocabulary for labels/values; human-reviewed translation memory for comments; machine translation only as a labelled draft | Historical text should not be silently machine-translated |
| Comments | GitHub Issues (structured corrections) + giscus/GitHub Discussions (page discussion) | Static site, authenticated, moderated, no server |
| Maps | Leaflet/MapLibre + shared GeoJSON, with static SVG fallback | Avoids the current 4.7 MB Plotly HTML per map; fast, accessible, printable |

The rest of this document explains the architecture behind those choices.

---

## 2. What already exists, and what is missing

This is not a green-field project. Most of the intellectual work is already in
the notebooks; the proposal is mainly about extracting it into a deterministic
publishing pipeline. Throughout, **QID** means a Wikidata item identifier such
as `Q16572`.

| Need | Existing asset | Reuse |
|---|---|---|
| Structured biography | `build_biography()` in [`dehergne_util.py`](../../notebooks/dehergne_util.py) | Core data extraction; keep and harden |
| English/Portuguese prose | [`biographical_note.py`](../../notebooks/biographical_note.py) | Base for the person-page narrative |
| Location/QID aggregation | `collect_wikidata_entries()`, `render_wikidata_note()` | Base for place pages and chronological lists |
| Date semantics, stay intervals, co-presence | [`temporal_semantics.py`](../../notebooks/temporal_semantics.py), [`copresence.py`](../../notebooks/copresence.py) | Chronology and optional co-presence sections |
| Place extraction and date inference | [`location-analysis-new.ipynb`](../../notebooks/location-analysis-new.ipynb) | Place-bearing attributes and inferred dates |
| 1644 and 1701 residence lists | [`residences.ipynb`](../../notebooks/residences.ipynb), [`dehergne-locations-1644.cli`](../../sources/dehergne-locations-1644.cli), [`dehergne-locations-1701.cli`](../../sources/dehergne-locations-1701.cli) | Hierarchy, status, order and maps |
| Wikidata labels/coordinates | `inferences/wikidata-references/locations_wikidata_info.xlsx`, [`wikidata-linked-data.ipynb`](../../notebooks/wikidata-linked-data.ipynb) | Replace with a frozen JSON cache in the snapshot |
| Markdown templates | [`templates/markdown/base/`](../../templates/markdown/base/) | Starting point, but new web templates are needed |
| Obsidian markdown export | [`people-search-display.ipynb`](../../notebooks/people-search-display.ipynb) | Shows the current output shape and its limits |
| Community seed | [`.github/ISSUE_TEMPLATE/`](../../.github/ISSUE_TEMPLATE/) | Extend into structured issue forms |

The current database gives a sense of the scale (counts from this checkout,
November 2026; they will change):

| Measure | Current value |
|---|---:|
| Person records | 2,132 |
| Attributes | 27,088 |
| `estadia` (stay) records | 3,645 |
| People with at least one Wikidata-linked place | ~1,420 |
| People with a Wikidata-linked stay | 1,061 |
| `dehergne` entry attributes | 1,426 (1,406 distinct texts) |
| Distinct place strings in place-bearing attributes | 1,595 |
| Distinct place QIDs in place-bearing attributes | 969 |
| Distinct stay QIDs | 387 |
| Geoentities (1644, 1701, other) | 359 total; 215 in 1644, 142 in 1701 |
| Distinct inline `#` comments after removing QID refs | 1,245 (~69k characters) |
| Distinct `obs` notes outside the Dehergne entry | 368 (~61k characters) |
| Dehergne entry text | ~878k characters |
| Distinct `jesuita-cargo` values | 236 |
| Distinct `jesuita-tarefa` values | 251 |

The translation workload is therefore **real but bounded**: roughly 1,600
distinct comment strings (~108k characters) outside the Dehergne entries, plus
about 500 free-text office/task values, plus the place-name and controlled-value
vocabularies. The Dehergne entries themselves are preserved, not translated in
v1.

What is missing today:

- no deterministic command-line pipeline; notebooks are interactive and write to
  a personal Obsidian directory;
- no public, reviewable data snapshot; the SQLite database is derived and
  deliberately not committed;
- no translation layer: Portuguese/French values, labels and comments are
  rendered as-is;
- no web site, navigation, search, maps or deployment workflow;
- the QID pages are useful but raw: untranslated types, no English place names,
  no structured filters, no residence status;
- the 1644/1701 “people in residences” association is a QID-based heuristic: it
  lists everyone linked to the place, and the list year is not a census date;
- the maps are self-contained Plotly files of ~4.7 MB each, unsuitable as
  per-page web assets.

---

## 3. Design principles

1. **The database is the source; the site is an edition.** The `.cli` sources,
   the Timelink database, the identification exports and the translation tables
   are authoritative. The site is a generated, read-only view with stable URLs.
2. **Stable identifiers and URLs.** Person pages use the Timelink id
   (`/people/deh-antonio-de-almeida/`); place pages use the Wikidata QID
   (`/places/Q16572/`); residence pages use the residence id
   (`/residences/1644/deh-r1644-chekiang/`). Titles can change; URLs should not.
3. **English primary, source always visible.** Attribute labels, comments,
   values and place names are shown in English, with the original Portuguese,
   French or Chinese wording available immediately (parenthetical, tooltip or
   collapsible block). Nothing is silently replaced.
4. **No silent machine translation.** Machine translation may draft a string,
   but the rendered page says whether a translation is reviewed, draft or
   machine-generated. The original is always one click away.
5. **Provenance on every statement.** A timeline row must make clear whether it
   comes from Dehergne, from a complementary source (e.g. the *Cartas ânuas*),
   from an inference, or from a Wikidata identification. A QID link is an
   identification, not a historical source.
6. **Do not overclaim.** A person “linked to Q16572” is not necessarily a
   resident there merely because the place appears in a residence list. The link
   may come from any date. Label the evidence — a documented stay, a named
   occupant, or a co-presence estimate — rather than inferring residence from
   the list year.
7. **Progressive enhancement.** Core content — biography, timeline, place list —
   works without JavaScript. Maps, filters and comments enhance it.
8. **Reproducible builds.** CI must not need the editorial database, a Kleio
   server, Docker, or network access to Wikidata. Everything it needs is in the
   tagged commit.
9. **Markdown out, structured in.** The published pages are Markdown; the input
   is JSON/JSONL plus YAML vocabularies and Jinja templates. This keeps 2,000+
   pages consistent and avoids a repository full of generated files.
10. **Small, tested publishing package.** Notebooks remain the laboratory; the
    stable pipeline lives in a small Python package with tests and a CLI.

---

## 4. Architecture at a glance

```mermaid
flowchart TD
    A["sources/*.cli<br/>structures, inferences, identifications"] --> B["Timelink database<br/>(editor/server, not in git)"]
    B --> C["snapshot exporter<br/>normalise, resolve QIDs, attach translations"]
    V["web/vocab/<br/>attribute labels, values, places"] --> C
    T["web/translations/<br/>comments, free-text values"] --> C
    C --> D["data/public/<br/>people.jsonl, places.jsonl, residences-*.jsonl, manifest.json<br/>(committed, versioned)"]
    D --> E["renderer<br/>Jinja2 → Markdown"]
    W["web/templates/"] --> E
    E --> F["build/docs/<br/>Markdown + GeoJSON + search assets"]
    F --> G["MkDocs Material<br/>build/site"]
    G --> H["GitHub Actions on tag site-v*<br/>validate → render → build → deploy"]
    H --> I["GitHub Pages"]
    I --> J["Readers: browser only"]
    I --> K["Community: issue forms, Discussions/giscus, translation PRs"]
```

There are six layers:

1. **Editorial layer** (existing): `.cli` transcriptions, structure files,
   inference rules, identification exports, the Timelink database.
2. **Snapshot layer** (new): a deterministic exporter that reads the database
   and writes a public, language-aware data snapshot.
3. **Render layer** (new): Jinja2 templates that turn snapshot records into
   Markdown pages, indexes and map data.
4. **Site layer** (new): MkDocs Material configuration, theme overrides, search,
   maps and static assets.
5. **Delivery layer** (new): GitHub Actions, Pages deployment, release archives,
   citation/DOI.
6. **Community layer** (new): issue forms, discussions, giscus comments,
   translation contribution workflow, moderation and credits.

The key boundary is between layers 1–2 and 3–5. **CI never sees the database.**
The snapshot is the contract.

---

## 5. Repository layout

Keep the existing project structure and add a `web/` directory and a
`data/public/` snapshot. Suggested layout:

```text
dehergne-repertoire/
├── sources/                         # existing .cli transcriptions
├── structures/                      # existing
├── inferences/                      # existing; add a frozen JSON label cache
├── identifications/                 # existing
├── notebooks/                       # existing laboratory; shared modules stay here
├── data/
│   └── public/                      # NEW: committed publication snapshot
│       ├── manifest.json
│       ├── people.jsonl
│       ├── places.jsonl
│       ├── relations.jsonl
│       ├── residences-1644.jsonl
│       ├── residences-1701.jsonl
│       └── redirects.json
├── web/                             # NEW: publishing pipeline
│   ├── pyproject.toml
│   ├── dehergne_web/
│   │   ├── cli.py                   # snapshot | render | maps | validate | check-links
│   │   ├── snapshot.py              # DB → data/public
│   │   ├── normalize.py             # dates, QIDs, names, ids
│   │   ├── translations.py          # translation-memory lookup + status
│   │   ├── render/
│   │   │   ├── person.py
│   │   │   ├── place.py
│   │   │   ├── residence.py
│   │   │   ├── indexes.py
│   │   │   └── maps.py
│   │   ├── validate.py              # JSON Schema + referential checks
│   │   └── checks.py                # translation coverage, link checks
│   ├── templates/
│   │   ├── person.md.j2
│   │   ├── place.md.j2
│   │   ├── residence.md.j2
│   │   ├── residence-year.md.j2
│   │   ├── person-index.md.j2
│   │   ├── place-index.md.j2
│   │   └── partials/
│   ├── vocab/
│   │   ├── attributes.yaml          # PT → EN labels + temporal role + context
│   │   ├── values.yaml              # nationality, status, vows, order, ...
│   │   ├── places.yaml              # QID → historical/English/modern names
│   │   ├── roles.yaml               # relation labels
│   │   └── glossary.yaml            # Jesuit terms, abbreviations
│   ├── translations/
│   │   ├── comments.en.yaml         # reviewed translation memory
│   │   ├── values.en.yaml           # cargo/tarefa/free-text values
│   │   └── _extracted.yaml          # generated inventory, not hand-edited
│   ├── mkdocs.yml
│   ├── docs/                        # hand-written pages/assets, copied into build/docs
│   ├── overrides/                   # MkDocs theme overrides
│   ├── requirements.txt
│   └── tests/
├── .github/
│   ├── workflows/
│   │   ├── site.yml                 # tag → build → deploy
│   │   ├── site-preview.yml         # PR → build artifact
│   │   └── validate.yml             # schema/translation/link checks
│   └── ISSUE_TEMPLATE/              # existing + new forms
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── CITATION.cff
└── CHANGELOG.md
```

`build/` and `site/` are generated and gitignored. The only new committed
artifacts are the structured snapshot (generated) and the
translation/vocabulary tables (hand-maintained).

---

## 6. The public data snapshot

### 6.1 Why a snapshot

The SQLite database is ~50 MB, is derived data, and is deliberately not
committed. GitHub-hosted CI cannot reach the editorial machine, and rebuilding
the database in CI would require the Kleio server, Docker, network access and a
long, fragile job.

A committed JSONL snapshot gives:

- **reproducibility**: a tag points to exactly the data that was published;
- **reviewability**: data changes appear as ordinary diffs, not opaque binary
  files;
- **speed**: CI renders in seconds/minutes, with no Kleio or Wikidata calls;
- **separation of concerns**: data curation (editorial) and page rendering
  (publishing) can evolve independently.

The snapshot is a **publication artifact**, not a replacement for the database.
It is generated by `dehergne-web snapshot` on the editor/server side and
committed immediately before tagging.

### 6.2 What goes in it

One record per canonical person, one per place QID, one per residence. A
suggested shape:

```json
{
  "id": "deh-antonio-de-almeida",
  "canonical_id": "deh-antonio-de-almeida",
  "name": "António de Almeida",
  "aliases": ["António de Almeyda"],
  "chinese_name": "Mei Ngan-tong Li-Sieou",
  "nationality": {"raw": "Portugal", "en": "Portugal"},
  "status": {"raw": "Padre", "en": "priest (Father)"},
  "dehergne_no": "19",
  "source": {"file": "dehergne-a.cli", "line": 123, "act": "dehergne-notices-a"},
  "events": [
    {
      "type": "nascimento",
      "type_en": "Birth",
      "date": "1557",
      "date_display": "1557",
      "place": {
        "qid": "Q686868",
        "raw": "Trancoso, diocese de Viseu",
        "en": "Trancoso",
        "modern": "Trancoso"
      },
      "note": {
        "obs": "",
        "source_form": "Trancoso, diocese de Viseu",
        "comment_raw": "actualmente é Viseu?",
        "comment_en": "currently Viseu?",
        "status": "reviewed"
      },
      "provenance": "dehergne"
    }
  ],
  "relations": [],
  "dehergne_entry": {
    "raw": "Almeida (Almeyda), Antonio de (port.) P. 19 ...",
    "source": {"file": "dehergne-a.cli", "line": 123}
  },
  "identifications": [],
  "occurrences": []
}
```

Important details:

- **Do not merge the three note channels.** The current `build_biography()`
  combines `obs`, the verbatim source form (`extra_info.the_value.original`)
  and the inline `#` comment (`extra_info.the_value.comment`) into one `obs`
  string. They have different meanings and different translation rules. The
  snapshot should keep them separate:
  - `obs`: transcriber’s observation (translatable note);
  - `source_form`: the original wording when the transcriber normalised the
    value (preserve, do not translate);
  - `comment`: the inline `#` comment (translate as a note; citations are
    preserved).
- **Keep raw and translated forms side by side.** Never overwrite the source.
- **Resolve QIDs once.** Attach `qid`, English label, modern label, Chinese
  label, coordinates and a link-confidence value. The renderer should not call
  Wikidata.
- **Normalise dates once.** Emit both the raw Timelink string and a structured
  `{start, end, precision, display, uncertain}` object. Preserve the raw string
  for scholarly display.
- **Record translation status per string.** `reviewed`, `draft`, `machine`,
  `source_is_english`, `citation`, `missing`.
- **Include provenance.** Source file/line, act, Dehergne number/page where
  available, identification/occurrence ids.

The place record:

```json
{
  "qid": "Q16572",
  "labels": {"en": "Guangzhou", "pt": "Cantão", "zh": "广州"},
  "historical_names": ["Cantão"],
  "english_name": "Canton",
  "modern_name": "Guangzhou",
  "kind": "city",
  "country": "China",
  "coordinates": {"lat": 23.1291, "lon": 113.2644, "source": "wikidata"},
  "counts": {"stays": 228, "births": 0, "deaths": 1, "arrivals": 4},
  "first_year": 1585,
  "last_year": 1800,
  "link_status": "verified"
}
```

The residence record:

```json
{
  "id": "deh-r1644-chekiang",
  "year": 1644,
  "name": "Chekiang",
  "name_en": "Zhejiang",
  "level": "province",
  "parent": null,
  "qid": "Q16967",
  "status": [{"year": 1644, "active": true, "order": "Jesuit"}],
  "comment": "",
  "source": {"file": "dehergne-locations-1644.cli", "line": 102, "page": 396}
}
```

### 6.3 Snapshot rules

- One record per canonical entity. Use the real entity (`REntity`) when record
  linkage exists, otherwise the person occurrence. Keep occurrence ids so the
  page can show source occurrences and avoid duplicate events.
- Sort records by id; sort events by normalised date, then source order; sort
  keys in JSON to make diffs stable.
- Exclude internal `@wikidata` companion rows from the event list; they become
  the `place.qid` of their base event. Exclude `-x` duplicates from headline
  counts but keep them as variant events.
- Filter place QIDs to place-bearing attribute types. Do **not** create place
  pages for nationality, name, cargo or other non-place QIDs.
- Include all place-bearing types used by the site: `nascimento`, `baptizado`,
  `morte`, `jesuita-entrada`, `jesuita-ordenacao-padre`,
  `jesuita-votos-local`, `chegada`, `partida`, `estadia`, `estadia-x`,
  `residencia`, `trajeto`. Treat `embarque` as a ship/voyage field, not as a
  place page.
- Keep a `manifest.json` with `schema_version`, edition, generated_at, source
  commit, counts, checksums and the Wikidata cache date.
- Target size: roughly 10–20 MB for the JSONL snapshot. If it grows beyond a
  comfortable git diff, keep only the current snapshot in git and archive older
  editions as GitHub Release assets.

### 6.4 Validation

A `dehergne-web validate` command should check:

- JSON Schema conformance for every record;
- every `qid` has a label and (if available) coordinates;
- every base event with a QID companion has a matching QID, and no orphan
  companions remain;
- every person id is unique and every relation endpoint exists;
- every residence has a valid parent and a year;
- every link target is known (people, places, residences);
- date objects are sortable and preserve the raw string;
- translation keys referenced by records exist or are explicitly marked
  missing.

CI runs this before rendering. A failure is a build failure, not a warning.

---

## 7. Page types and URLs

### 7.1 Person page — `/people/<id>/`

The “structured biography” is a record card plus a timeline, not only prose.

**Content order**

1. **Title and identity**: canonical name, aliases, Chinese/Japanese name,
   nationality, status, birth/death summary.
2. **Record card**: a compact key-value grid — Dehergne number, nationality,
   status, entry into the Society, birth, death, main offices, identifications.
   Each label is English; the original attribute name appears in small text or
   a tooltip.
3. **English biographical note**: generated from the structured timeline by
   `biographical_note.py` (extended with translated values). A “Português”
   toggle can show the existing PT version; the original languages remain
   visible.
4. **Structured timeline**: one row per event:
   `Date | Event | Place | Note | Source`.
   - Date: human-readable, with uncertainty/range; raw Timelink string in a
     tooltip.
   - Event: English label, e.g. *Entry into the Society of Jesus*, *Residence*,
     *Departure*.
   - Place: English display name linked to `/places/<QID>/`, original value in
     parentheses or a tooltip.
   - Note: reviewed English translation of `obs`/`#` comment; original in a
     collapsible `<details>`; citations kept verbatim.
   - Source: `Dehergne`, `Cartas ânuas`, `inferred`, `Wikidata identification`.
5. **Relations**: family, professional, institutional, with English role labels
   and links to the other person pages.
6. **Dehergne entry**: the complete original text, verbatim, in a collapsible
   block, with `<pre>`/`white-space: pre-wrap`, `lang="fr"`, the entry number
   and a link to the source file/line and the archive.org edition. Additional
   `dehergne` notes (`-ref1`, etc.) are separate blocks. This satisfies the
   “preserve the original entry” requirement without making it the primary
   reading text.
7. **Data and sources**: Timelink id, source file/line, QIDs, occurrence ids,
   identification cluster, snapshot version.
8. **Cite / discuss / report**: stable anchor links, “Cite this page”, “Report
   an error” (prefilled issue), giscus discussion.

**Stable anchors**: each event row gets `id="event-<n>"`; each Dehergne block
gets `id="dehergne"`. Issue reports and citations can point to
`/people/deh-.../#event-12`.

### 7.2 Place page — `/places/<QID>/`

One page per Wikidata place QID, regardless of the many historical spellings.

**Content order**

1. **Names**: English historical name (e.g. *Canton*), original/Portuguese form
   (*Cantão*), modern Wikidata label (*Guangzhou*), Chinese label where
   available, aliases. QID and external Wikidata/Wikipedia links.
2. **Identity**: kind (city, province, country, mission region), country,
   coordinates, link confidence, first/last attestation.
3. **Map**: a small Leaflet map with the place marker, linked to the full map.
4. **Summary**: number of people, number of events, event-type breakdown, date
   range.
5. **Chronological people list**: the core requirement. Sort by start date;
   undated last. Columns:
   `Date | Person | Event | Role/Note | Source`.
   - “Stayed”, “Born here”, “Died here”, “Arrived”, “Departed”, “Entered the
     Society here”, “Professed here”, etc. — use place-context labels, not the
     generic attribute names.
   - Each person links to their page; each row links to the person-page event
     anchor.
   - For ranges (e.g. `1586-01-23` to `1588-08`), show “1586–1588” and the
     precision/uncertainty.
   - Group by half-century or decade for very large places; add a client-side
     event-type filter. The table remains readable without JS.
6. **Sections**: “People who stayed here”, “Born here”, “Died here”,
   “Arrivals and departures”, “Other mentions”. Broad regions (China, Japan,
   Europe) are labelled “mentions”, not “residents”.
7. **Jesuit residence**: if the QID appears in the 1644 or 1701 lists, show the
   residence status, order (Jesuit, Dominican, Franciscan, MEP, …),
   occupied/unoccupied, hierarchy and a link to the list page. Treat the list
   year as the snapshot reference, not as a person-level date: the lists
   aggregate information from different periods. List people recorded at the
   place at any date, with their dates, rather than filtering them to the list
   year. If the printed list names occupants and those names are transcribed,
   show them as an additional, clearly sourced layer.
8. **Co-presence (optional)**: “People attested at this place at overlapping
   times”, clearly labelled as estimated from stay intervals. This reuses
   `copresence.py`.
9. **Data quality**: missing QID/coordinates, suspect QID links, unreviewed
   translations, and a “help identify this place” link.
10. **Discuss / report**.

### 7.3 Residence pages — `/residences/1644/` and `/residences/1701/`

These are special pages, not just filtered place pages.

**Overview page for each list (1644 and 1701)**

- A short English introduction explaining what the list is, the source page
  (`@dehergne:396` for 1644; p. 357 for 1701), and the legend (`R`, `R'`,
  orders, occupied/unoccupied).
- A hierarchical table by province → *fou* → *tcheou-hien*, preserving the
  order of the original list. Columns:
  `Residence | Type | Status in <list year> | Order | QID | Coordinates | People recorded here (any date) | Comment`.
- A map with markers coloured by status/order and hierarchy lines from province
  to *fou*, mirroring the printed maps.
- A download link for CSV/JSON.
- A clear note on what the list is: a snapshot/aggregate of residences, not a
  census of individuals. The list year is a reference point; the dates of the
  people come from their biographies and may fall before or after it. The
  `People` column therefore lists people recorded at that location at any date,
  with their dates and event types, and does not claim they were resident in the
  list year. Use the residence’s own QID: do not roll people up from child
  places into a parent residence; a person linked to a province QID is shown at
  the province level.
- If the printed list names the missionaries occupying a residence and those
  names are transcribed, show them as an additional **named in the list** layer,
  with a source citation. This is an enhancement, not a prerequisite for the
  page.
- A link to the comparison page.

**Per-residence detail** — `/residences/<year>/<id>/` (optional but cheap to
generate)

- The residence record, hierarchy, status history, order history, comments
  (translated), source line, QID, map.
- “People recorded at this place (any date)” — from person attributes, with
  dates, event types and source links. The list year is not used as a filter;
  the page does not claim that a person recorded here was resident in the list
  year.
- “Named in the printed list” — if/when the names of occupants are transcribed,
  shown separately with a source citation.
- Link to the place page.

**Comparison page** — `/residences/compare/`

- Residences present in 1644 and 1701, new/lost, changes of order/status.
- A two-colour map and a table.
- This is a natural scholarly view and a good use of the data.

### 7.4 Index and utility pages

| URL | Purpose |
|---|---|
| `/` | Home: scope, search box, counts, featured person/place, latest edition |
| `/people/` | A–Z index, counts, filters by nationality/status/century |
| `/people/<letter>/` | A–Z sub-pages (optional; `/people/` may be enough) |
| `/places/` | Place index, grouped by country/region; map |
| `/places/unidentified/` | Place strings without a QID, with counts and contribution links |
| `/residences/` | Overview of 1644 and 1701 |
| `/maps/` | Map gallery: all places, 1644, 1701, comparison |
| `/data/` | Downloads (CSV/JSON/JSONL), data dictionary, licence, citation |
| `/data/attributes/` | PT → EN attribute dictionary with descriptions and counts |
| `/about/` | Project, sources, method, translation policy, credits |
| `/contribute/` | How to report, translate, identify places, discuss |
| `/search/` | Search page (Material search, optionally faceted) |
| `/changelog/` | Editions, snapshot versions, notable data changes |

### 7.5 Page format

Every generated page is Markdown with YAML front matter:

```markdown
---
title: "António de Almeida"
description: "Jesuit from Portugal (1557–1591); Dehergne no. 19"
tags: [person, Portugal, 16th-century, Macau]
entity_id: deh-antonio-de-almeida
snapshot: "2026.11.30"
---

# António de Almeida
...
```

Front matter drives the page title, meta description, tags and search facets.
The Markdown body uses standard links (not Obsidian `[[wikilinks]]`) so the
output is portable to any Markdown viewer or static-site generator.

---

## 8. Translation architecture

Translation is the largest scholarly-content task. Treat it as a first-class
dataset, not as a rendering afterthought.

An alternative — translating the `.cli` sources themselves into English — is
explored in
[english-source-edition-options.md](english-source-edition-options.md). The
recommendation there is to keep the canonical source in its original language
and translate at the publication layer (C1, or an English snapshot C2), unless
a generated English source edition (B) is explicitly required.

### 8.1 Four translation domains

| Domain | Source | Size | Method |
|---|---|---|---|
| Attribute names and labels | `web/vocab/attributes.yaml` | ~80 types | Hand-written controlled vocabulary |
| Controlled values | `web/vocab/values.yaml` | ~30 nationalities, 16 statuses, 14 vow codes, 62 professions, 70 titles, 7 degrees, 9 orders | Hand-written; codes mapped |
| Free-text values | `web/translations/values.en.yaml` | ~236 cargo + 251 tarefa values, plus other free text | Machine-assisted draft + human review |
| Comments | `web/translations/comments.en.yaml` | ~1,600 distinct strings (~108k chars) | Machine-assisted draft + human review |
| Place names | `web/vocab/places.yaml` | 969 QIDs; 1,595 strings | Wikidata labels + curated historical English names |
| Dehergne entries | `sources/*.cli` | 1,406 texts, ~878k chars | **Preserve, do not translate in v1** |

### 8.2 Attribute names

A YAML table is the single source of truth for labels, descriptions, temporal
role and place-bearing status. Example:

```yaml
attributes:
  nascimento:
    pt: Nascimento
    en: Birth
    en_event: Born
    en_place: Born here
    temporal_role: INTERVAL_START
    place_bearing: true
    description: "Date and place of birth, as given by Dehergne or a complementary source."
  estadia:
    pt: Estadia
    en: Residence
    en_event: Resided
    en_place: Stay
    temporal_role: INTERVAL
    place_bearing: true
    description: "A stay or residence at a place. The date is often the start of the stay."
  jesuita-entrada:
    pt: Entrada na Companhia
    en: Entry into the Society of Jesus
    en_event: Entered the Society of Jesus
    en_place: Entered the Society here
    temporal_role: INTERVAL_START
    place_bearing: true
  partida:
    pt: Partida
    en: Departure
    en_event: Departed
    en_place: Departed for
    temporal_role: INTERVAL_END
    place_bearing: true
  chegada:
    pt: Chegada
    en: Arrival
    en_event: Arrived
    en_place: Arrived from
    temporal_role: INTERVAL_START
    place_bearing: true
  morte:
    pt: Morte
    en: Death
    en_event: Died
    en_place: Died here
    temporal_role: INTERVAL_END
    place_bearing: true
  jesuita-cargo:
    pt: Cargo
    en: Office
    en_event: Office
    temporal_role: INTERVAL
    place_bearing: false
    description: "An office held (visitor, provincial, rector, procurator, ...)."
  jesuita-tarefa:
    pt: Tarefa
    en: Task / mission
    en_event: Task
    temporal_role: INTERVAL
    place_bearing: false
  dehergne:
    pt: Notícia de Dehergne
    en: Dehergne entry
    temporal_role: REFERENCE
    place_bearing: false
  wicky:
    pt: Número de Wicki
    en: Wicki number
    temporal_role: REFERENCE
  wicky-viagem:
    pt: Viagem de Wicki
    en: Wicki voyage
    temporal_role: REFERENCE
```

Rules:

- `@wikidata` is **not** an attribute name to translate. It is an identifier
  companion. The renderer attaches it to the base event and displays the place
  link; it never shows `estadia@wikidata` as a separate row.
- `-x` is a variant marker (“alternative date/place”), not a separate concept.
  Display it as “(variant)” or “(alt.)”.
- Unknown types (e.g. `ec`, `estatuto`, `residencia-missão`, `todo`, `note`)
  must appear in the dictionary with a “not yet defined” status. Do not invent a
  translation; show the raw key and a contribution link.
- The data dictionary page is generated from this YAML plus counts from the
  snapshot, so it is always complete and auditable.

### 8.3 Controlled values

Nationality, status, vows, order, profession, title and degree are small
closed lists. Translate them as codes, not as free text:

```yaml
values:
  nacionalidade:
    Portugal: {en: Portugal}
    França: {en: France}
    China: {en: China}
    Itália: {en: Italy}
    Espanha: {en: Spain}
    Alemanha: {en: Germany}
    Bélgica: {en: Belgium}
    Áustria: {en: Austria}
    Flandres: {en: Flanders}
    Boémia: {en: Bohemia}
    # ...
  jesuita-estatuto:
    Padre: {en: priest (Father)}
    Frade Coadjutor: {en: lay brother}
    Escolástico: {en: scholastic}
    # ...
  jesuita-votos:
    "4V": {en: four vows (professed)}
    "3V": {en: three vows (simple)}
    "Coadjutor Temporal": {en: temporal coadjutor}
    # ...
```

The identity line uses the translated values: “Jesuit from France, priest
(Father)” rather than “Jesuit from França, Padre”.

### 8.4 Free-text values

`jesuita-cargo` and `jesuita-tarefa` contain Portuguese phrases such as
“Visitador do Japão e da China” or “Funda a missão do Shensi”. These are content,
not labels. Use the same translation-memory format as comments, keyed by
`(type, normalised_value)`:

```yaml
values:
  jesuita-cargo:
    "Visitador do Japão e da China":
      en: "Visitor of Japan and China"
      status: reviewed
      reviewer: "JRC"
  jesuita-tarefa:
    "Funda a missão do Shensi":
      en: "Founds the Shaanxi mission"
      status: reviewed
```

When no reviewed translation exists, show the Portuguese value with an
“untranslated” badge; do not silently pass Portuguese into an English sentence.

### 8.5 Comments and `#` texts

This is the subtle part. A single event can carry three different kinds of text:

1. `obs` — the transcriber’s note (e.g. “doente”, “não padre”, a citation).
2. `source_form` (`extra_info.the_value.original`) — the verbatim source wording
   when the transcriber normalised the value (e.g. value “Trier”, source
   “Trèves”). This is source evidence, not a comment; preserve it, do not
   translate it as prose.
3. `comment` (`extra_info.the_value.comment`) — the inline `#` comment, often a
   place qualifier (“actualmente é Croácia”, “hoje no Paquistão”), an editorial
   note, or a citation with `@wikidata` refs.

The current `build_biography()` merges 1–3 into one string. The snapshot
exporter should keep them separate, and the renderer should apply different
rules:

| Kind | Render as | Translate? |
|---|---|---|
| Date qualifier (“até”, “depois de”, “fim de”) | Inline next to the date, e.g. “until 1591” | Yes, context-aware |
| Place qualifier (“hoje no Paquistão”, “actualmente é Croácia”) | Parenthetical after the place, e.g. “Lahore (today in Pakistan)” | Yes |
| Editorial note (“doente”, “não padre”) | Note column / sentence suffix | Yes |
| Citation (“Lus. 43 II, 509v”, “Pf. 42”, “Streit IV, 1979”) | Monospace citation, linked to the abbreviations glossary | No |
| `@wikidata:Q...` | The place link / QID badge | No |
| `?` | “unknown” | Yes (as a label) |
| Source form (“Trèves”, “Pégou”) | “source: …” in a collapsible line | No (preserve) |

Translation memory record:

```yaml
comments:
  - key: "obs:3f9c2a1b"
    source: "não padre"
    source_lang: pt
    context: "embarque; status at embarkation"
    en: "not yet a priest"
    status: reviewed
    reviewer: "JRC"
    reviewed_at: "2026-11-30"
    source_hash: "sha1:..."
```

Rules:

- **Key by source text + context.** Identical strings can mean different things;
  include the attribute type and a short context. A shared entry is allowed when
  the meaning is identical.
- **Detect staleness.** Store a hash of the source string; if the transcription
  changes, the translation becomes `stale` and is not shown as reviewed.
- **Preserve citations.** Do not translate bibliographic abbreviations; link
  them to the abbreviations page generated from
  [`dehergne-0-abrev.cli`](../../sources/dehergne-0-abrev.cli).
- **Show the original.** Every translated comment has a `<details>` or tooltip
  with the source text and `lang="pt"`/`lang="fr"`.
- **Status is visible.** A page footer or a small badge says “translation
  reviewed”, “draft translation” or “machine translation — unreviewed”.
- **Do not translate the Dehergne entry.** It is the primary source text. The
  structured biography and the translated comments provide the English reading
  path; the entry stays verbatim. A future project can add a separate English
  translation of the entries as a scholarly edition, with its own review.

The volume is manageable: ~1,600 distinct non-Dehergne strings, ~108k
characters, mostly short. A machine translation pass can produce a first draft;
a human reviewer (or a small team) can review it in batches. The TM makes
repeated strings free. Separately, the snapshot contains about 2,070 distinct
`source_form` strings (the verbatim source wording); these are preserved as
source evidence and are not part of the translation workload.

### 8.6 Place names

Place names need three layers, not one translation:

- **Historical name** — what Dehergne wrote (`Cantão`, `Pequim`, `Nanquim`,
  `«Ciquione»`).
- **English name** — the conventional English exonym or the curated display
  name (`Canton`, `Beijing`, `Nanjing`, `Shaoxing`).
- **Modern name** — the Wikidata English label (`Guangzhou`, `Beijing`,
  `Nanjing`, `Shaoxing`), plus the Chinese label where available.

Use the QID as the identity key:

```yaml
places:
  Q16572:
    historical: ["Cantão"]
    en: Canton
    modern: Guangzhou
    zh: 广州
    kind: city
    country: China
    status: verified
  Q956:
    historical: ["Pequim"]
    en: Beijing
    modern: Beijing
    zh: 北京
    kind: capital
    country: China
    status: verified
  Q16666:
    historical: ["Nanquim"]
    en: Nanjing
    modern: Nanjing
    zh: 南京
    kind: city
    country: China
    status: verified
  Q597:
    historical: ["Lisboa"]
    en: Lisbon
    modern: Lisbon
    kind: city
    country: Portugal
    status: verified
```

Rendering rules:

- Default: `English name (historical name)` linked to the QID page; if the
  modern label differs, add “today …” or show it on the place page.
- If no curated English name: use the Wikidata English label; if that differs
  from the historical value, show `label (historical value)`.
- If no QID: use the translation memory for the string; if no translation, show
  the original and an “unlinked place” badge linking to
  `/places/unidentified/`.
- For compound values (`Macau (colégio)`, `Trancoso, diocese de Viseu`), do not
  discard the qualifier. Show `Macau College (Macau (colégio))` only if a
  curated display exists; otherwise show `Macau — Macau (colégio)` and keep the
  original in a note. The qualifier is data, not noise.
- For regions/countries (`China`, `Japão`, `Europa`, `Índia`), label the page as
  a region and avoid “residents” language.

Portuguese → English examples that the table should cover early:
`Cantão → Canton`, `Pequim → Beijing`, `Nanquim → Nanjing`,
`Macau → Macau`, `Goa → Goa`, `Lisboa → Lisbon`, `Roma → Rome`,
`Tonquim → Tonkin`, `Cochinchina → Cochinchina`, `Sião → Siam`,
`Malaca → Malacca`, `Cambodja → Cambodia`, `Filipinas → Philippines`,
`Japão → Japan`, `Índia → India`, `França → France`, `Alemanha → Germany`,
`Bélgica → Belgium`, `Áustria → Austria`, `Flandres → Flanders`,
`Boémia → Bohemia`, `Polónia → Poland`, `Holanda → Holland/Netherlands`,
`Inglaterra → England`, `Suíça → Switzerland`, `Coreia → Korea`,
`Tirol → Tyrol`, `Alsácia → Alsace`, `Sabóia → Savoy`,
`Dalmácia → Dalmatia`, `Lituânia → Lithuania`, `Malásia → Malaysia`,
`México → Mexico`, `Rússia → Russia`, `Tartária → Tartary`,
`Pérsia → Persia`, `Moscovo → Moscow`.

### 8.7 Translation workflow

1. **Extract** — `dehergne-web translations extract` scans the snapshot and
   writes `web/translations/_extracted.yaml` with every source string, type,
   context, count and a stable key. This file is generated; do not hand-edit it.
2. **Draft** — machine translation (or a translator) fills a draft file; every
   entry starts as `status: machine` or `draft`.
3. **Review** — a reviewer edits the entry to `status: reviewed`, adds
   `reviewer` and `reviewed_at`, and checks the glossary/style guide.
4. **Commit** — the translation file is committed with the snapshot.
5. **Validate** — `dehergne-web translations check` reports missing, stale and
   unreviewed strings; CI publishes coverage.
6. **Render** — reviewed translations are primary; drafts are shown with a
   badge; missing strings fall back to the source with an “untranslated” badge.

Community route: a translator can open an issue with the source string, page
URL and proposed English; a maintainer merges it into the YAML. A tech-savvy
translator can open a PR directly against the YAML. Both routes are reviewed.

### 8.8 Quality controls

- **Glossary** of Jesuit terms and abbreviations (`Visitador`, `Vice-provincial`,
  `Procurador`, `Coadjutor espiritual`, `Lus.`, `JS`, `Pf.`, `Streit`, …).
- **Style guide**: English sentence case for labels; “the Society of Jesus” on
  first mention, “the Society” afterwards; Chinese names in pinyin/modern
  form with the historical romanisation in parentheses; dates as `31 July 1585`.
- **Do-not-translate list**: personal names, Chinese names, bibliographic
  abbreviations, archival shelfmarks, Latin titles.
- **Reviewer sign-off** and `reviewed_at`; a translation is not “reviewed” just
  because it exists.
- **Language tags** (`lang="pt"`, `lang="fr"`, `lang="zh"`) on all source text.
- **Coverage dashboard** at `/contribute/translations/` and in CI output.

---

## 9. Maps

Maps should be generated from the same snapshot, not from ad-hoc notebook
output.

### 9.1 Data

- `places.geojson`: one feature per QID with coordinates, names, counts, first
  and last year, kind, country, URL.
- `residences-1644.geojson` and `residences-1701.geojson`: one feature per
  residence with year, status, order, parent, QID, coordinates, URL.
- `person-<id>.geojson` (optional, lazy): the ordered itinerary for one person.
- A `missing-coordinates.json` list for the data-quality page.

Coordinates come from Wikidata P625 where available; otherwise from coordinate
comments in the source (`extract_coordinates` in `dehergne_util.py`). Never
invent a coordinate; if missing, omit the marker and list it for community
georeferencing.

### 9.2 Map types

| Map | Content | Interaction |
|---|---|---|
| All places | QID markers, size by number of people/events, colour by kind/country | Filter by century/country; click to place page |
| 1644 residences | Province/*fou* hierarchy, markers by status/order | Filter by order/status; click to residence/place |
| 1701 residences | Occupied/unoccupied, order, hierarchy | Same |
| 1644 vs 1701 | Continuity/change | Toggle layers |
| Place mini-map | One marker, linked to full map | Static or small Leaflet |
| Person itinerary | Ordered stays and movements | Optional, lazy-loaded |

### 9.3 Implementation

- Use **Leaflet** with marker clustering, or **MapLibre GL JS** if vector tiles
  and smoother animation are needed. Leaflet is smaller and simpler for this
  scale.
- Use one shared JS bundle and one GeoJSON per map, not a 4.7 MB Plotly HTML
  per page.
- Basemap: a light CARTO/OSM basemap with proper attribution, or a bundled
  low-resolution Natural Earth layer for an archival/offline fallback. The map
  must remain usable if the tile provider is unavailable; draw the markers and
  a simple outline.
- Generate a **static SVG/PNG** for each overview map and embed it as the
  no-JS/print fallback, with a link to the interactive version.
- Label historical names and modern names; add a toggle where useful.
- For 1644/1701, replicate the printed map’s logic: province labels, *fou*
  markers, lines from province to *fou*, residence symbols, order abbreviations,
  legend. The historical map is the model, not a modern political map.
- Accessibility: keyboard controls, text alternatives, a data table next to
  every map, and no colour-only encoding.

### 9.4 Optional later

- CHGIS historical boundaries (from `chgis-tgaz.ipynb`) as an overlay.
- A time slider by decade.
- Voyage maps from `embarque` + `wicky-viagem` (Lisbon → Goa → Macau).
- Network graphs of people/places (Cytoscape.js) from the co-presence data.

These are valuable but not required for the first public edition.

---

## 10. The site layer: MkDocs Material

### 10.1 Why MkDocs Material

- Python, same ecosystem as Timelink; no Node/Ruby toolchain.
- Markdown + YAML front matter; generated pages are ordinary Markdown.
- Built-in full-text search, tags, navigation, dark mode, mobile layout.
- Good support for Mermaid diagrams (useful for itineraries/relations).
- Easy GitHub Actions deployment.
- Large digital-humanities/scholarly user base; easy to hand over.
- Theme overrides let us add translation badges, map components, citation
  buttons and giscus without forking the theme.

Alternatives considered:

| Option | Verdict |
|---|---|
| GitHub Wiki | No: separate repo, no Actions build, limited search/navigation, no maps/JS, no PR review |
| Jekyll (Pages native) | Possible, but Ruby and limited plugins; custom search/maps harder |
| Hugo | Fast, but Go templates and a separate toolchain; no advantage here |
| Quartz | Excellent wikilinks/backlinks/graph, but JS-first and less control over scholarly tables/maps; could be a later “digital garden” companion |
| Astro Starlight | Modern, but extra JS toolchain and complexity for little gain |

### 10.2 Navigation

Do not put 2,000 person pages in the left navigation. Use:

- top-level sections: People, Places, Residences, Maps, Data, About,
  Contribute;
- section index pages (`/people/`, `/places/`, `/residences/`) generated with
  A–Z, country/region and year groupings;
- search as the primary entry point for a known person/place;
- breadcrumbs on detail pages;
- “related” links: person → places, place → people, residence → place/person.

The renderer creates `build/docs/`, copies the hand-written pages and assets
from `web/docs/` into it, then writes the generated pages alongside them.
`web/overrides/` is used through `theme.custom_dir` and is not copied.

`mkdocs.yml` sketch:

```yaml
site_name: Dehergne Repertoire
site_description: A prosopography of the Jesuit mission in China, 1552–1800
site_url: https://example.org/dehergne/
docs_dir: ../build/docs
site_dir: ../build/site
theme:
  name: material
  custom_dir: overrides
  language: en
  features:
    - navigation.instant
    - navigation.tracking
    - navigation.sections
    - navigation.indexes
    - navigation.top
    - search.suggest
    - search.highlight
    - content.code.copy
  palette:
    - scheme: default
      toggle: {icon: material/brightness-7, name: Switch to dark mode}
    - scheme: slate
      toggle: {icon: material/brightness-4, name: Switch to light mode}
plugins:
  - search
  - tags
  # mkdocs-redirects (add it to web/requirements.txt)
  - redirects:
      redirect_maps: {}
markdown_extensions:
  - admonition
  - attr_list
  - def_list
  - footnotes
  - tables
  - toc:
      permalink: true
  - pymdownx.details
  - pymdownx.superfences:
      custom_fences:
        - name: mermaid
          class: mermaid
          format: !!python/name:pymdownx.superfences.fence_code_format
  - pymdownx.tabbed
  - pymdownx.tasklist
extra_css:
  - assets/css/site.css
extra_javascript:
  - assets/js/maps.js
  - assets/js/contribute.js
```

The actual `site_url` and `docs_dir` are set by the build command/environment.
Use `use_directory_urls: true` for clean URLs.

### 10.3 Search

- Material’s full-text search covers person/place pages and the Dehergne text.
  Include aliases and Chinese names in the page body so they are indexed.
- Add a lightweight `search-index.json` with one record per person/place for a
  faceted search page (name, aliases, nationality, status, birth/death years,
  main places). This can be a phase-2 enhancement; Material search is enough for
  v1.
- Search result snippets should show the page type and a short identifying
  line, not a random paragraph.

### 10.4 Theme and components

- A `translation-badge` component: “reviewed”, “draft”, “machine”, “source”.
- A `<details>` pattern for original text and long Dehergne entries.
- A `map` component that reads a GeoJSON URL and initialises Leaflet lazily.
- A `cite` button that copies a formatted citation with the page URL, edition
  and access date.
- A `contribute` block at the bottom of detail pages:
  “Report an error” (prefilled issue), “Discuss this page” (giscus), “View
  source line”.
- Print stylesheet: hide navigation/comments, show URLs, avoid breaking tables.

### 10.5 SEO, linked data and citation

- Per-page `<title>` and meta description from front matter.
- `sitemap.xml` and `robots.txt`.
- JSON-LD:
  - person: `schema.org/Person` with `name`, `alternateName`, `birthDate`,
    `birthPlace`, `deathDate`, `deathPlace`, `sameAs` (Wikidata), `description`;
  - place: `schema.org/Place` with `name`, `alternateName`, `geo`,
    `sameAs`;
  - page: `schema.org/WebPage`/`Article` with `isPartOf`, `dateModified`,
    `license`.
- Open Graph/Twitter cards; social card images optional.
- “Cite this page” with a stable URL and edition.
- A `/changelog/` page and `CITATION.cff`.
- Optional Zenodo DOI per edition; archive the built site as a ZIP in the
  GitHub Release.

### 10.6 Accessibility

- Semantic headings, table captions, scope attributes.
- `lang` attributes on all non-English text.
- Colour contrast; no colour-only map encoding.
- Keyboard-accessible maps and filters.
- Static fallback for maps and comments.
- Descriptive link text, not “click here”.
- Print/PDF-friendly person and place pages.

---

## 11. CI/CD: tag → build → deploy

### 11.1 Tag and release model

- Edition tag: `site-vYYYY.MM.DD` (e.g. `site-v2026.11.30`), or a semantic
  version if preferred.
- The tag must point to a commit that contains the matching `data/public`
  snapshot and translation files.
- `manifest.json` records `edition`, `generated_at`, `source_commit` and
  `schema_version`; CI fails if the tag and manifest disagree.
- Optional: create a GitHub Release with the built site ZIP, snapshot and
  checksums; connect Zenodo for a DOI.

Release checklist:

1. Update sources/translations; run the Timelink import/validation as usual.
2. Run `dehergne-web snapshot` against the editorial database.
3. Run `dehergne-web validate` and `dehergne-web translations check`.
4. Run `dehergne-web render` and `mkdocs build --strict` locally.
5. Commit the snapshot + translation/vocabulary changes.
6. Tag `site-v...` and push the tag.
7. CI builds and deploys; check the deployed URL and the changelog.
8. Optionally create the release/Zenodo DOI.

### 11.2 Build workflow

```yaml
name: Publish site
on:
  push:
    tags: ["site-v*"]
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: pages
  cancel-in-progress: false

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip
      - name: Install publishing package
        run: |
          pip install -r web/requirements.txt
          pip install -e web/
      - name: Validate snapshot
        run: python -m dehergne_web validate --snapshot data/public
      - name: Check translations
        run: python -m dehergne_web translations check --snapshot data/public
      - name: Render Markdown
        run: python -m dehergne_web render --snapshot data/public --out build/docs
      - name: Generate maps and data assets
        run: python -m dehergne_web maps --snapshot data/public --out build/docs/assets
      - name: Build site
        run: mkdocs build --strict --config-file web/mkdocs.yml --site-dir build/site
      - name: Check internal links
        run: python -m dehergne_web check-links build/site
      - uses: actions/configure-pages@v5
      - uses: actions/upload-pages-artifact@v3
        with:
          path: build/site

  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deploy.outputs.page_url }}
    steps:
      - id: deploy
        uses: actions/deploy-pages@v4
```

Notes:

- `configure-pages` can supply the correct base URL; alternatively set
  `site_url` in `mkdocs.yml` and use relative links.
- Pin the MkDocs Material and Python dependencies (`requirements.txt` with
  hashes or a lock file) for reproducibility.
- Cache `~/.cache/pip` and the MkDocs build cache if useful; the build should
  still be fast from scratch.
- Do not fetch Wikidata at build time. The snapshot contains labels and
  coordinates.
- Use `mkdocs build --strict`; a broken internal link or missing page fails the
  build.

### 11.3 Preview workflow

On pull requests, run the same render/build and upload `build/site` as a
downloadable artifact. Optionally comment the artifact link on the PR. Do not
deploy previews to the production Pages environment.

### 11.4 Data refresh

The snapshot is generated on the editorial side. To keep the public site fresh:

- a maintainer runs the snapshot + tag workflow when sources/translations
  change;
- optionally, a scheduled job on a self-hosted runner with access to the
  editorial database regenerates the snapshot and opens a PR (never commits
  directly to `main`);
- a scheduled job can refresh the Wikidata label cache and open a PR with
  changes for review.

GitHub-hosted CI should not attempt to rebuild the Timelink database. If that is
ever required, use a self-hosted runner or a service-container job with the
Kleio server, and treat it as a separate, slower “data build” workflow.

### 11.5 Why not build the database in CI?

| Option | CI complexity | Reproducibility | Reviewability | Recommendation |
|---|---|---|---|---|
| Snapshot in git | Low | High | High (line diffs) | **Recommended** |
| Build DB in CI | High (Docker/Kleio/network) | Medium | Low (binary DB) | Not for v1 |
| Commit generated Markdown | Low | Medium | Medium (2,000 files) | Not recommended |
| Snapshot as release asset | Medium | High | Medium | Later, if git size matters |

---

## 12. Community contributions

A static site has no server-side comments or accounts. Use GitHub’s existing
social layer, with clear routes for different kinds of contribution.

### 12.1 Structured issue forms

Add YAML issue forms under `.github/ISSUE_TEMPLATE/`:

- **Person correction / addition** — person id, page URL, field, current value,
  proposed value, source/citation, confidence.
- **Place identification** — historical name, source file/line, person/event,
  candidate QID/coordinates, evidence. The existing
  [`localidade-não-identificada`](../../.github/ISSUE_TEMPLATE/localidade-não-identificada---unknown-location.md)
  template is the seed; make it bilingual and add fields.
- **Translation suggestion** — source string, current translation, proposed
  English, page URL, context, reviewer notes.
- **Bug / broken link / map problem** — page URL, what is wrong, screenshot.
- **Data reuse / research question** — a general contact form.

Issue forms produce structured, labelable, searchable reports. Link them from
every page with prefilled `title`/`body` where possible; at minimum, include the
page URL and entity id in the link.

### 12.2 Page discussion with giscus

Use [giscus](https://giscus.app/) to map each page to a GitHub Discussion:

- `data-mapping="pathname"`, `data-strict="0"`;
- category “Comments”;
- lazy-load below the content;
- theme `preferred_color_scheme`;
- reactions enabled;
- a short privacy notice: comments are public, hosted by GitHub, and require a
  GitHub account.

Giscus keeps the site static and puts discussion where readers expect it. It
also gives maintainers GitHub’s moderation tools. If a GitHub account is a
barrier for the audience, offer a mailto contact and a “Discuss on the GitHub
Discussions” link instead; a hosted comment service would reintroduce server
maintenance and is not recommended for v1.

### 12.3 Translation contributions

Two routes:

- **Low barrier**: the translation issue form; a maintainer applies the change.
- **Direct**: a PR against `web/translations/*.yaml` or `web/vocab/places.yaml`.
  CI validates YAML and reports coverage; a reviewer approves.

Add a `TRANSLATORS.md`/contributors page, credit reviewers in the translation
memory, and show “translation reviewed by …” on the site where appropriate.
Contributions are accepted under the repository’s CC BY-NC-SA 4.0 licence;
state this in `CONTRIBUTING.md`.

### 12.4 What community members should not edit

Do not invite edits to generated Markdown or the SQLite database. The canonical
edits are:

- `.cli` transcriptions (maintainers, with Kleio validation);
- `web/vocab/*.yaml` (labels, places, values);
- `web/translations/*.yaml` (comments, free-text values);
- `data/public/*.jsonl` only through the snapshot command, never by hand.

Each detail page should link to the relevant source file/line and explain that
transcription changes go through the Kleio validation pipeline. This protects
the scholarly record and avoids forks of generated content.

### 12.5 Moderation and governance

- `CODE_OF_CONDUCT.md`;
- issue labels: `person-correction`, `place-identification`, `translation`,
  `data-quality`, `site`, `good-first-issue`;
- a small review group for translations and place identifications;
- a public moderation policy for giscus/Discussions;
- a `CONTRIBUTORS.md` and a “how this page was made” note.

---

## 13. Scholarly rigour and provenance

The site should be more explicit than the current notebooks about what is known,
what is inferred and what is identified.

- **Provenance labels** on timeline rows: `Dehergne`, `Cartas ânuas`,
  `inferred`, `Wikidata identification`, `editorial note`.
- **Date precision**: show “1585”, “31 July 1585”, “between 23 January 1586 and
  August 1588”, “after 1591”, “before 1623”, “date unknown”. Keep the raw
  Timelink string in a tooltip; never silently turn an uncertain date into a
  precise one.
- **Place identification confidence**: `verified`, `provisional`, `suspect`,
  `unlinked`. Surface suspect QID links (e.g. a value that does not match the
  QID’s label/coordinates) on the place page and the data-quality dashboard.
- **Residence membership**: the 1644 and 1701 lists are snapshots/aggregates of
  residences, not censuses dated to a single year. List people recorded at the
  location at any date, with their own dates and event types; do not filter them
  to the list year. If the printed list names occupants, show that as a separate
  “named in the list” layer. Co-presence remains a separate estimate.
- **Co-presence**: label as an estimate derived from stay intervals; link to
  the method note.
- **Source citations**: keep bibliographic abbreviations verbatim and link them
  to the abbreviations glossary; do not “translate” shelfmarks.
- **Original text**: the Dehergne entry is always available verbatim; the
  English biography is a generated interpretation, not a replacement.
- **Page-level citation**: stable URL, edition, access date, and a “Cite this
  page” button.
- **Data quality dashboard**: counts of missing QIDs, missing coordinates,
  suspect links, untranslated strings, residences without a QID; each row links
  to the relevant page and a contribution form. This turns data cleanup into a
  community task.

### Licensing and rights

The repository is CC BY-NC-SA 4.0; the site must display the licence,
attribution and a link to the source repository. The Dehergne text is a
transcription of a 1973 publication; before public launch, confirm that the
project is content to publish the full entries online under that licence, and
add a takedown/contact route. Wikidata content is CC0; map tiles and CHGIS (if
used) have their own attribution requirements. This is a rights review, not a
technical blocker.

---

## 14. Phased roadmap

### Phase 0 — decisions and prototype (small)

- Confirm Pages vs Wiki, MkDocs Material, snapshot-in-git, English-primary.
- Build 10 representative pages: a simple person, a complex person (many
  stays), a QID place (Macau), a small place, the 1644 overview, the 1701
  overview, a residence detail, the attribute dictionary, a map, the home page.
- Translate a pilot batch: all attribute labels, 30 comments, 10 place names.
- Fix the snapshot schema and the translation-memory format before scaling.

**Exit criterion:** a reviewer can read the 10 pages and agree on the structure,
tone and translation policy.

### Phase 1 — minimum public edition (medium)

- `dehergne_web` package and CLI (`snapshot`, `validate`, `render`, `maps`,
  `check-links`).
- Public snapshot schema + JSONL exporter from the Timelink DB.
- Person pages, place/QID pages, 1644/1701 overview pages, per-residence detail
  pages.
- People/places/residences indexes, attribute dictionary, about/contribute
  pages.
- English labels for all attribute types and controlled values.
- Place authority for the QIDs used by stays, births, deaths, entries,
  departures and arrivals; English names for the top ~200 places.
- Reviewed translations for the ~1,600 comments and ~500 free-text values,
  staged by page priority (machine-drafted, human-reviewed; coverage can grow
  after launch).
- Search, static maps, overview map, 1644/1701 maps.
- GitHub Actions build/deploy on tag; PR preview artifact; issue forms; giscus.
- Basic provenance, date formatting, data-quality page.

**Exit criterion:** the site is publicly browsable and citable; a reader can go
from a person to a place to the residence lists and back; a contributor can
report a correction or a translation.

### Phase 2 — scholarly depth (medium/large)

- Complete place authority for all 969 QIDs and all 1,595 place strings; resolve
  or flag the unlinked ones.
- Complete translation review; translation coverage dashboard; glossary and
  style guide.
- 1644/1701 comparison page; residence status histories; more map polish;
  static fallbacks.
- Person itinerary maps and optional co-presence views.
- Versioned editions, GitHub Release archives, Zenodo DOI, `CITATION.cff`.
- Faceted search (nationality, status, century, place).
- Expanded data exports (CSV, JSON, Data Package) and JSON-LD.
- Data-quality dashboard with contribution links.

### Phase 3 — community and research layers (ongoing)

- Translation contribution UI/workflow improvements; translator credits.
- Hypothesis annotations or a richer comments workflow, if needed.
- Network graphs (people/places/co-presence), voyage maps, CHGIS overlays.
- Portuguese edition or full bilingual site.
- Scheduled Wikidata refresh PRs; automated data-quality reports.
- API-like static endpoints and dataset versioning for reuse.

---

## 15. Decisions needed before the plan

Recommended defaults are in bold.

1. **Hosting:** **GitHub Pages + MkDocs Material** vs GitHub Wiki vs another
   host. (Recommendation: Pages.)
2. **Data delivery:** **snapshot in git** vs release asset vs build the DB in
   CI. (Recommendation: snapshot in git for v1.)
3. **Language:** **English primary with originals visible** vs full bilingual
   site now. (Recommendation: English primary; PT narrative toggle; PT edition
   later.)
4. **Translation policy:** **human-reviewed TM, machine drafts labelled** vs
   automatic translation everywhere. (Recommendation: human-reviewed.)
5. **Comments:** **giscus + issue forms** vs issues only vs no comments.
   (Recommendation: giscus + forms.)
6. **Place scope:** **QID pages only + an “unidentified places” page** vs
   provisional pages for unlinked strings. (Recommendation: QID pages first;
   provisional pages only for high-frequency unlinked places.)
7. **Residence people:** both lists are snapshots/aggregates of residences, not
   censuses. Option A: list only people whose dates overlap the list year.
   Option B: list everyone recorded at the location at any date, with dates and
   event types, and show the list’s status/order separately. (Recommendation:
   B — the list year is a reference point, not a person-level filter. If the
   printed names of occupants are transcribed, add them as a separate “named in
   the list” layer; this is an enhancement, not a prerequisite.)
8. **Domain:** project Pages URL vs **custom domain before launch**.
   (Recommendation: decide early; a custom domain makes URL changes and
   migrations easier.)
9. **Rights:** confirm that the full Dehergne entries can be published under
   CC BY-NC-SA 4.0, or restrict the public site to structured data + short
   quotations. (Recommendation: review before launch.)
10. **Versioning:** current edition only vs **current + archived editions/DOI**.
    (Recommendation: current site + release ZIP/DOI; `mike` later if needed.)

---

## 16. Risks and mitigations

| Risk | Mitigation |
|---|---|
| QID links are wrong or ambiguous | `link_status` field; data-quality dashboard; page-level “report” link; review before publishing |
| Residence membership is inferred, not documented | Separate “named”, “overlapping stay”, “QID-linked”, “co-presence estimate”; explicit caveats |
| Machine translation misrepresents historical text | Human-reviewed TM; status badges; original always visible; no translation of the Dehergne entry |
| 2,000+ pages become unmaintainable | Data-driven renderer, templates, tests, indexes, search; no hand-edited generated pages |
| Snapshot grows too large for git | Current snapshot only; archive editions as release assets; monitor size |
| CI is fragile or slow | No DB/Kleio/network in CI; cached labels; `mkdocs build --strict`; pinned deps |
| GitHub Pages/Actions lock-in | Static site is portable; download ZIP; custom domain; data exports |
| Link rot / Wikidata drift | Freeze labels/coordinates; periodic refresh PR; archive.org links; internal link checker |
| Licensing/rights | Rights review; attribution; CC BY-NC-SA; takedown contact |
| Community spam/abuse | GitHub authentication; moderation; code of conduct; review before merge |
| Accessibility of maps/comments | Static fallback, semantic HTML, keyboard support, `lang` attributes |
| Translation effort is underestimated | Start with labels/places; machine-draft + review; coverage dashboard; phase the comments |

---

## 17. Appendix: illustrative snippets

### A. Translation-memory entry

```yaml
comments:
  - key: "comment:8f3a1c2d"
    source: "actualmente é Croácia"
    source_lang: pt
    context: "nacionalidade: Dalmácia"
    en: "currently Croatia"
    status: reviewed
    reviewer: "JRC"
    reviewed_at: "2026-11-30"
    source_hash: "sha1:..."
```

### B. Place authority entry

```yaml
places:
  Q16572:
    historical: ["Cantão"]
    en: Canton
    modern: Guangzhou
    zh: 广州
    kind: city
    country: China
    coordinates: {lat: 23.1291, lon: 113.2644}
    status: verified
    note: "Dehergne uses Cantão for the city; Guangdong province has a different QID."
```

### C. Person page skeleton

```markdown
---
title: "António de Almeida"
description: "Jesuit from Portugal (1557–1591); Dehergne no. 19"
tags: [person, Portugal, 16th-century]
entity_id: deh-antonio-de-almeida
snapshot: "2026.11.30"
---

# António de Almeida

**Jesuit from Portugal, priest (Father).** Chinese name: Mei Ngan-tong Li-Sieou.

| Field | Value |
|---|---|
| Dehergne no. | 19 |
| Born | 1557, Trancoso (diocese of Viseu) |
| Entered the Society | 4 January 1576, Coimbra |
| Died | 17 October 1591, Shiuchow (Qujiang) |

## Life

[Generated English narrative]

## Timeline

| Date | Event | Place | Note | Source |
|---|---|---|---|---|
| 1557 | Birth | [Trancoso](../../places/Q686868/) | | Dehergne |
| 4 Jan 1576 | Entry into the Society | [Coimbra](../../places/Q45412/) | student of philosophy | Dehergne |
| 10 Apr 1584 | Embarkation | *Relíquias* | not yet a priest | Dehergne |
| 31 Jul 1585 | Residence | [Macau](../../places/Q14773/) | | Dehergne |
| 8 Oct 1585 | Residence | [Canton](../../places/Q16572/) | | Dehergne |
| 23 Jan 1586 | Residence | [Shaoxing](../../places/Q42666/) | | Dehergne |
| 17 Oct 1591 | Death | [Shiuchow (Qujiang)](../../places/Q1346617/) | or December 1591 | Dehergne |

## Relations

[Family/professional relations]

## Dehergne entry

<details>
<summary>Original French text (Dehergne no. 19)</summary>

<pre lang="fr">
Almeida (Almeyda), Antonio de (port.) P. 19 ...
</pre>

</details>

## Data and sources

- Timelink id: `deh-antonio-de-almeida`
- Source: `dehergne-a.cli`, line 123
- Wikidata: [Q686868](https://www.wikidata.org/wiki/Q686868) (birthplace), ...
- Snapshot: 2026.11.30

---

[Report an error](...) · [Discuss this page](...) · [Cite this page](...)
```

### D. Place page skeleton

```markdown
---
title: "Canton (Cantão)"
description: "Jesuit place page for Canton/Guangzhou (Q16572)"
qid: Q16572
tags: [place, China, city]
---

# Canton (Cantão)

**Guangzhou** · city · Guangdong, China · [Q16572](https://www.wikidata.org/wiki/Q16572)

[Map]

## People at this place

| Date | Person | Event | Note | Source |
|---|---|---|---|---|
| 1585 | [António de Almeida](../../people/deh-antonio-de-almeida/) | Resided | | Dehergne |
| 1585 | ... | ... | ... | ... |

### Born here
...
### Died here
...
### Jesuit residence
...
```

### E. Residence overview skeleton

```markdown
# Jesuit residences in 1644

Source: Dehergne 1973, p. 353 and map; transcription
`dehergne-locations-1644.cli`.

[Introduction and legend translation]

[Map]

| Province | Residence | Type | Status | Order | QID | People recorded here (any date) | Comment |
|---|---|---|---|---|---|---|---|
| Chekiang | Hangchou | capital of province | R | Jesuit | Q... | ... | ... |
| ... | ... | ... | ... | ... | ... | ... | ... |
```

---

## 18. Summary

The shortest path to a credible public edition is:

1. Freeze the **data snapshot** (people, places, residences, translations) in
   git.
2. Generate **Markdown** from that snapshot with a small, tested Python package.
3. Build with **MkDocs Material** and deploy to **GitHub Pages** on a
   `site-v*` tag.
4. Make **English labels, comments and place names** first-class translated
   data, with the originals always visible and the Dehergne entry preserved.
5. Generate **place pages, chronological people lists and 1644/1701 residence
   pages** from the same snapshot.
6. Add **maps** as shared GeoJSON + Leaflet, with static fallbacks.
7. Add **issue forms, giscus comments and translation PRs** for community
   contributions.

This keeps the scholarly record in Timelink, the publication reproducible, the
site cheap to host, and the community work reviewable.

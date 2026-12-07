# English source edition: options and consequences

**Status:** exploration for discussion; not a decision or an implementation
**Date:** 2026-12-07
**Question:** should we translate the `.cli` source files themselves into
English — attribute names, attribute values and comments — and build the GitHub
Pages site from that English data, leaving only the Dehergne notice in French
and quoted source excerpts in their original language?

**Short answer:** it is technically possible, and attribute values can preserve
their originals through Kleio’s `%original` syntax, but making English the
canonical `.cli` is not recommended. The safer equivalent is a generated
English publication snapshot or edition (C2 or B below) that keeps the original
`.cli` canonical.

---

## 1. First, distinguish the main architectures

“Translate the source files” can mean three quite different architectures.

| Option | What is translated | What remains canonical |
|---|---|---|
| **A. In-place English source** | The existing `sources/*.cli` are rewritten in English: attribute names, values and comments | The English `.cli` becomes the only source |
| **B. Generated English edition** | A separate `sources-en/` (or English data edition) is generated from the canonical `.cli` | The original `.cli` remains canonical; the English edition is derived and regenerated |
| **C. Publication-layer English** | The `.cli` stays in Portuguese/French; an English snapshot or render layer is produced for the site | The original `.cli` remains canonical; the site is an English edition |

Within C there are two variants:

- **C1 — render-time English:** the renderer resolves translations while
  building each page (the current architecture proposal).
- **C2 — snapshot-time English:** a normalized English snapshot is generated
  first, with the original values/comments preserved alongside the English; the
  renderer reads English directly.

C2 is the closest safe equivalent of “translate first, then generate the site”:
the translation is done once into an English publication snapshot, not into the
scholarly `.cli` files.

The request’s wording suggests **A**, but the practical choice is between A, B,
C1 and C2. They have very different consequences for scholarly integrity,
maintenance and the site pipeline.

There is also a **D: bilingual source** variant — keep the original value in
`%original` and add English alongside it in the same `.cli`. This is really a
variant of A/B with a preservation mechanism, and it inherits most of their
costs.

---

## 2. What is technically easy

### 2.1 Attribute values already have an “original” slot

Kleio supports the syntax:

```kleio
ls$nascimento/Lisbon%Lisboa/15570000
ls$estadia/Canton%Cantão#@wikidata:Q16572/15851008
ls$jesuita-estatuto/priest%Padre
```

The part after `%` is stored in `extra_info.the_value.original` and is already
used throughout the database (e.g. `Elvas%elvensis`,
`Negapattinam%Negapatami (Négapatam)`). So if values are translated, the
original Portuguese/French wording need not be lost; it can be preserved per
value and shown as “source form” on the site.

This is the strongest technical argument in favour of an English source
edition.

### 2.2 Attribute names are just strings in the database

`ls$nascimento`, `ls$estadia`, `ls$jesuita-entrada` are attribute types stored
as strings. Renaming them is mechanically possible; the database is rebuilt
from the sources, and the generic `nattributes` view does not need a schema
change.

But “mechanically possible” is not “cheap”: every notebook, inference rule,
template, query, documentation page and site generator that names an attribute
type must change. The current `wicky` → `wicki` fix is a small preview of this:
it touches 26 source files and a handful of notebooks. Renaming all attribute
types would touch essentially every analysis and every page of the future site.

### 2.3 The Dehergne notice can stay French

`ls$dehergne/N/obs="""..."""` is already a French source text. It can remain
verbatim, with `lang="fr"` on the site. The attribute type `dehergne` is a
proper name/reference and does not need translation.

---

## 3. What is technically hard

### 3.1 Comments and observations have no “original” slot

There is no equivalent of `%original` for `obs` or for the inline `#` comment.
If comments are translated in place:

- the original editorial comment is lost unless it is stored somewhere else;
- there is no standard place to keep the original alongside the English;
- the translation cannot be marked `reviewed`/`draft`/`machine` in the source
  syntax;
- re-translating after a source correction means editing the `.cli` again.

The existing `obs` field is also used for two different things: editorial notes
and citations/quotations. A source-level translation must decide, for every
comment, whether it is:

- an editorial note to translate;
- a bibliographic citation to preserve;
- a quoted source excerpt to preserve;
- a date/place qualifier to translate in context.

There is no built-in marker for this distinction. Translating comments in place
would require a new convention (e.g. an `obs` English text plus a separate
`quote`/`original` field), and a migration of every affected comment.

### 3.2 The comments mix languages and quotation

The source contains Portuguese editorial notes, French Dehergne text, Latin and
Chinese citations, and quoted Portuguese/French excerpts. The current counts
are roughly:

- 1,245 distinct inline `#` comments after removing `@wikidata` references;
- 368 distinct `obs` notes outside the Dehergne entry;
- ~1,600 distinct non-Dehergne comment strings (~108k characters);
- 1,406 Dehergne notices (~878k characters) to preserve;
- ~2,070 distinct `source_form` strings already preserved via `%original`.

A blanket “translate the comments” pass would translate quoted excerpts unless
the quote boundaries are known. The user explicitly wants quoted excerpts left
in the original; that requires a structured comment model, not a simple
translation of `obs`.

### 3.3 Attribute names are schema, not prose

Renaming `nascimento` → `birth`, `estadia` → `residence`,
`jesuita-entrada` → `jesuit-entry`, etc. is a schema migration:

- notebooks and shared modules (`dehergne_util.py`, `biographical_note.py`,
  `temporal_semantics.py`, `copresence.py`, all analysis notebooks);
- inference rules and derived tables;
- the site’s attribute dictionary, templates and search facets;
- documentation and the transcription conventions;
- any external consumer of the database or CSV exports.

It also changes the meaning of the source: a future editor can no longer compare
the `.cli` directly with the printed Dehergne without a mapping.

### 3.4 Translation review becomes harder, not easier

At the render/snapshot layer, a translation memory can store `source`,
`source_lang`, `status`, `reviewer`, `reviewed_at` and `source_hash`. A source
`.cli` has no natural place for that metadata. If translations live only in the
`.cli`, the review status is invisible; a reviewer cannot easily see which
English strings are machine-drafted, reviewed or stale.

### 3.5 Two sources, or one irreversible source

If the English `.cli` replaces the original:

- the original wording survives only in git history and (for values) in
  `%original`; comments/quotes may not survive at all;
- future Portuguese corrections must be translated into English before they can
  enter the source;
- the editor workflow and the public replica now operate in English;
- a Portuguese or bilingual edition later requires reverse translation.

If a separate English edition is generated:

- the original remains canonical, but you have two sources to keep in sync;
- every change to the original must trigger regeneration and revalidation of
  the English edition;
- the site build must know which edition it is using;
- the English edition becomes a second Kleio project/database, with its own
  validation and versioning.

### 3.6 Copyright and scholarly authorship

The `.cli` files are scholarly transcriptions, each copyright of its
transcriber. Translating them wholesale creates a derivative edition, not a
correction. The project needs to confirm that the licence and the transcribers
permit this, and must preserve attribution. The Dehergne notice and quoted
excerpts have their own rights considerations.

### 3.7 It conflicts with ongoing transcription

The repository already has several active worktrees and uncommitted source
edits. A wholesale translation of every `.cli` would create enormous conflicts
with ongoing transcription, identification and date work. It would require a
long source freeze, or a merge strategy that is much more complex than the
`wicky` fix.

---

## 4. What the site would gain

If the database is already English:

- the site renderer does not need a runtime translation-memory lookup for
  comments, values or attribute labels;
- search is English-first;
- the person/place pages can use English values directly;
- the Dehergne notice and quoted excerpts are the only foreign-language blocks,
  and can be rendered with `lang="fr"`/`lang="pt"`.

This is a real simplification, but it is a simplification of the **renderer**,
not of the **translation work**. The same ~1,600 comments, ~500 free-text
values, ~1,595 place strings and all attribute labels still have to be
translated and reviewed. The question is where that work lives and whether the
original survives.

The site still needs:

- original values for the “source form” display (available via `%original` for
  values, but not for comments);
- quoted excerpts in the original language;
- translation status/provenance;
- a way to update translations when the source changes.

A source-level English edition does not remove those needs; it moves them into
the `.cli`, where they are harder to represent.

---

## 5. Comparison

| Criterion | A. In-place English source | B. Generated English edition | C. Publication-layer English |
|---|---|---|---|
| Preserves original transcription | Poorly; only `%original` and git | Yes | Yes |
| Site renderer complexity | Lowest | Low | Medium (C1) / Low (C2) |
| Translation review/provenance | Hard (no native metadata) | Medium (manifest/TM) | Good (TM) |
| Maintenance after source changes | High; retranslate in place | Medium; regenerate edition | Medium; regenerate snapshot |
| Conflicts with ongoing transcription | Very high | High (two trees) | Low |
| Bilingual/Portuguese edition later | Very hard | Medium | Easy |
| Attribute-name migration cost | Very high | High | None (map at render) |
| Comment/quote preservation | Hard | Medium (with conventions) | Good (structured TM) |
| Scholarly defensibility | Weakest | Good if generated and reviewed | Strongest |
| Recommendation | **Not recommended** | **Viable if source-level English is required** | **Recommended for v1** |

“Lowest site complexity” is not worth losing the source. The renderer is the
easy part; the translation and its provenance are the hard part.

---

## 6. Recommendation

### 6.1 Do not overwrite the canonical `.cli` in place

The `.cli` files are the scholarly transcription. Translating them in place
would:

- conflate transcription and translation;
- lose source wording and quotation boundaries;
- create a schema migration across every notebook and inference rule;
- make future corrections and a Portuguese/bilingual edition much harder;
- create a large, long-lived conflict with ongoing source work.

### 6.2 Recommended: English at the publication layer (C)

Keep the original `.cli` as canonical. Produce an English snapshot/edition for
the site, with:

- English labels for attribute types (a mapping table, not a source rename);
- English values, with the original in `%original`/`source_form`;
- English comments, with the original and quotations preserved in a translation
  memory and displayed as “source”;
- the Dehergne notice verbatim in French;
- quoted excerpts verbatim, with `lang` attributes.

This is the architecture already proposed in
[web-publication-architecture.md](web-publication-architecture.md). It meets the
goal “the site is English” without making English the only source.

If the renderer’s translation lookups are the concern, use **C2**: generate a
normalized English snapshot once, with the original values/comments preserved
alongside the English, and let the renderer read English directly. This gives
the “translate first, then generate” workflow without mutating the `.cli`
source or losing the original. It is the recommended compromise between this
exploration and the existing proposal.

### 6.3 If source-level English is a hard requirement: generate an English edition (B)

If the project wants English `.cli` files so that Timelink notebooks and the
database itself operate in English, create a **separate generated edition**:

- `sources-en/` (or an English project) generated from `sources/` plus the
  translation memory;
- English attribute names and values; original values via `%original`;
- English editorial comments, with original quotes kept in a dedicated quote
  field or a sidecar;
- Dehergne notices left French;
- a manifest mapping every translated string to its source, status and
  reviewer;
- a separate English database for validation; the site builds from it;
- the original `sources/` remains canonical and continues to receive
  corrections.

This is more work than C, but it preserves the original and gives a clean
English source for the site. It should be generated, not hand-maintained; if it
is hand-maintained, it becomes A with extra steps.

### 6.4 If A is chosen anyway

Treat it as a **new edition**, not a correction:

- archive/tag the current source-language edition first;
- do it in a separate worktree/branch after the `wicky` fix and after the
  active source work is integrated;
- define a comment/quote convention before touching any file;
- keep original values in `%original`;
- preserve original comments/quotes in a sidecar or a dedicated field;
- update all code, inference rules and docs in the same controlled migration;
- validate every file with Kleio and rebuild the database;
- accept that the original source is now an archive, not the working source.

Do not do A as a “quick translation” before the site; it is the largest and
least reversible option.

---

## 7. Suggested next step: a one-letter pilot

Before choosing B or A, run a pilot on one letter, for example
`sources/dehergne-a.cli` (use a scratch database; a mixed schema is acceptable
for a pilot):

1. Translate attribute names, values and comments for that letter, using
   `%original` for values and a proposed comment/quote convention.
2. Keep the Dehergne notices French and all quoted excerpts in the original.
3. Validate with Kleio, import into a scratch database, and generate one person
   page and one place page.
4. Measure:
   - review time per entry;
   - diff size and conflict risk;
   - how many comments are editorial vs quotation vs citation;
   - whether the original remains intelligible and searchable.
5. Compare the result with the same pages generated by the snapshot/render
   approach (C1) and by an English snapshot (C2).

This pilot will show whether source-level English is worth the cost. It is much
cheaper than discovering it after translating all 26 files.

---

## 8. Questions that determine the choice

1. **Attribute names:** do you want to rename the internal types (`nascimento`
   → `birth`) or only display English labels while keeping the Portuguese
   keys?
2. **Original values:** must every original place/nationality/status value
   remain visible, or is `%original` in the data enough?
3. **Comments:** which comments are editorial (translate) and which are
   quotations/citations (preserve)? Do we need a structured comment field, or
   can a translation memory handle it outside the `.cli`?
4. **Editor workflow:** after the change, will transcription continue in
   Portuguese/French, or will the project work in English? If transcription
   continues in Portuguese, A is a poor fit.
5. **Bilingual future:** is a Portuguese or bilingual edition likely? If yes, C
   or B is much safer.
6. **Review capacity:** who reviews the English translations, and how will
   `reviewed`/`draft` status be recorded?
7. **Source of truth:** is the English edition the new canonical source, or a
   derived publication edition?
8. **Rights:** do the transcribers and the Dehergne rights holder permit a
   translated source edition?

My recommendation is to keep the canonical `.cli` in its source language, use
C2 (an English publication snapshot) for the first public site, and only build
B if the project genuinely needs English `.cli` files for Timelink itself. A
should be treated as a new edition, not as the next step before the site.

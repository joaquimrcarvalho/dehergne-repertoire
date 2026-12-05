---
title: portugal-no-entry-kimi-review-2026-11-17
created: 2026-11-17
review_of: "[[Índice - Portugal no entry]]"
status: analysis-only
tags: [dehergne, jesuita-entrada, portugal, review]
---

# Portugal no entry — Kimi review, 2026-11-17

> [!info] Scope and method
> Read-only analysis of the repository and this inference project. No files, sources, database records, or vault copies were changed during the analysis. The review covered the result JSON files, packets, generated notes, current SQLite working list, researcher decisions, vault copies, documentation, evidence commands, and git state.

## Overall assessment

The wider repository is a Timelink/Kleio scholarly database built from Dehergne’s *Répertoire des Jésuites de Chine*. The Kleio `.cli` transcriptions are the canonical scholarly sources; SQLite, notebooks, inference notes, and Obsidian copies are derived outputs. See [[README|Project README]] and [[AGENTS|Repository rules]].

The work in this folder is **substantial and methodologically strong**, especially in its use of primary manuscripts, explicit confidence levels, treatment of homonyms, and preservation of negative evidence. It is a research dossier, not merely a list of proposed answers.

It currently needs **consolidation before further expansion**. The main issues are inconsistent status representations, stale research notes and database snapshots, an overly restrictive working-list filter, contradictory documentation, incomplete review/source integration, and broken evidence commands.

## Project and data flow

The intended pipeline is:

1. Kleio `.cli` sources are translated and imported into the derived SQLite database.
2. [[tools/packets_build.py|packets_build.py]] creates or refreshes person snapshots in [[tools/packets.json|packets.json]].
3. Research is recorded in `results/<id>.json`.
4. [[tools/assemble.py|assemble.py]] generates the per-person dossiers, and [[tools/index_note.py|index_note.py]] generates [[Índice - Portugal no entry]].
5. [[tools/vault_copy.py|vault_copy.py]] creates the Obsidian reading copies.
6. [[tools/sem_lugar.py|sem_lugar.py]] regenerates [[Portugal no entry - sem lugar na BD]], the database-driven working list, while preserving researcher decisions.
7. Approved conclusions can be transferred to the Kleio sources, but only through researcher review and Kleio validation.

The detailed research method is in [[tools/RECIPE.md|RECIPE]], and the session history is in [[HANDOVER]].

## Verified current state

| Aspect | Verified state |
|---|---|
| Research dossiers | **194 valid JSON results**, 194 packets, and 194 generated notes |
| Reported confidence | 59 high · 41 medium · 10 low · 84 undetermined |
| Actual semantic outcome | **109 people with a proposed place; 85 without one** |
| Current database working list | 104 entry rows representing 101 people; all have dossiers |
| Proposed places still listed as unknown in the database | **17 cases**: 12 high-confidence and 5 medium/low-confidence |
| Obsidian vault | All 194 notes exist; place/date/confidence front matter matches the repository |
| Git branch | `portugal-no-entry-review`, **6 commits ahead** of its remote |
| Uncommitted expansion | Last commit covered 145 people; working tree has **49 additional people**, plus revisions |

The difference between the reported 110 confident results and the actual 109 proposed places is [[deh-joao-nunes]]: its result has `lugar: null` but `confianca: média` ([[results/deh-joao-nunes.json|JSON]]). These are dossier-level totals; people with multiple entry attributes require row-level review.

## Strengths of the research

- **Clear evidentiary method.** [[tools/RECIPE.md#3. Regras de decisão|RECIPE §3]] distinguishes direct proof, institutional inference, later residence, and negative evidence.
- **Good use of primary sources.** ARSI manuscripts, BNP Pombalina 231, Wicki, Franco, Pfister, and *Documenta Indica* are combined rather than relying solely on Dehergne.
- **Careful homonym analysis.** [[deh-joao-nunes]] is resolved into two distinct people while the entry place remains honestly undetermined. [[deh-antonio-lopes-senior]] similarly removes a fictitious third homonym.
- **Negative results are documented.** Unsuccessful searches generally record the catalogues and folios examined, which is valuable scholarly evidence.
- **Previous conclusions are revisited.** Several earlier attributions and Dehergne readings are corrected rather than preserved for consistency.
- **Generated artifacts are structurally complete.** Every result has a packet, repository note, and vault copy; all JSON parses successfully.

## Main findings

### 1. The index is semantically inconsistent

[[tools/index_note.py|index_note.py]] recognizes only the exact string `— não determinado —` as undetermined, while newer results use `não determinado`.

Consequences in [[Índice - Portugal no entry]]:

- “Casos não determinados” lists **16 people**, although the summary reports **84**.
- “Lugares propostos” totals only **178**, not 194.
- “não determinado” is shown as if it were a place for 69 people.
- [[deh-joao-nunes]] brings the semantic total of undetermined people to **85**.

A single normalization rule should govern both old and new representations before further index regeneration.

### 2. The working list does not cover the full claimed population

[[tools/sem_lugar.py|sem_lugar.py]] excludes everyone without `jesuita-estatuto`. That excludes 42 Portuguese records as presumed relatives or laypeople, but some are Dehergne missionaries or missionary candidates.

At least these additional cases are omitted and have no dossier in this project:

- `deh-joao-da-fonseca-i` — entry `?`, 1589
- `deh-manuel-de-carvalho-ii` — entry `?`, 1747-01-02
- `deh-mateus-de-figueiredo` — entry `?`, 1744-04-04
- `deh-bento-de-abreu` — no entry attribute
- `deh-francisco-da-silveira` — no entry attribute

[[deh-joao-da-fonseca-ii]] already has a research dossier but has disappeared from the working list for the same reason.

Therefore, **all 101 people selected by the current filter have dossiers**, but that is not equivalent to covering every Portuguese Jesuit with an unknown entry place.

There is also a granularity mismatch: results are per person, while unknown entries are per attribute. [[deh-luis-pinheiro]] has unknown entries dated 1637 and 1645, but the dossier addresses 1637. [[deh-bento-de-gois]] and [[deh-inacio-lobo]] also have multiple unknown rows. [[deh-joao-baptista]] has one known and one unknown entry attribute.

### 3. Some supposed sources of truth are stale

[[HANDOVER]] sometimes contains newer research than the JSON files:

- [[deh-luis-duarte]] still says the BNP images must be downloaded, although the handover records that section L was read completely ([[results/deh-luis-duarte.json|JSON]]).
- [[deh-manuel-de-silva]] likewise omits the later reading, the cancelled entry, and the April/August date conflict ([[results/deh-manuel-de-silva.json|JSON]]).
- [[deh-manuel-gomes-formao]] has an updated conclusion, but its analysis section still describes the manuscript as unread ([[results/deh-manuel-gomes-formao.json|JSON]]).

In addition, **85 of the 194 packets** contain entry values different from the current database. Since [[tools/assemble.py|assemble.py]] labels this “Base Timelink (actual)”, generated notes present historical snapshots as current data. The snapshot model in [[tools/packets.json|packets.json]] is useful, but it needs an extraction date or clearer labelling.

### 4. The Arroios interpretation needs consolidation

The research eventually established that BNP Pombalina 231 **does include Arroios in at least two entries**, so absence is significant but not conclusive. See [[HANDOVER]] and the counter-evidence in [[deh-joao-da-fonseca-ii]].

Nevertheless:

- [[tools/index_note.py|index_note.py]] still says the register excludes Arroios novices.
- [[results/NOTA-imagens-registo-BNP.md|Nota sobre as imagens BNP]] repeats that exclusion.
- **13 result JSON files** contain both the older exclusion claim and the later qualification.

[[tools/RECIPE.md|RECIPE]] also says the BNP register is ordered by entry date, whereas [[results/_SUMARIO-bnp231-entradas-1711-1758.md|the BNP summary]] and [[results/_SUMATORIO-registo-pombalina231-verificacoes.md|the verification summary]] correctly establish that it is ordered by **first name, then date within each letter**.

These are substantive methodological contradictions, not merely editorial differences.

### 5. Research results and canonical project data are at different stages

Of the 109 dossiers with proposed places:

- 92 no longer appear in the database’s unknown-entry working list.
- **17 still do**, including 12 high-confidence cases.

The 17 remaining proposals are:

**High confidence**

- [[deh-antonio-pais]]
- [[deh-diego-goncales]]
- [[deh-fernando-pereira]]
- [[deh-francisco-da-silva-i]]
- [[deh-goncalo-martins]]
- [[deh-joao-mauro]]
- [[deh-jose-de-sousa]]
- [[deh-jose-rosado]]
- [[deh-luis-de-carvalho-i]]
- [[deh-luis-pinheiro]]
- [[deh-manuel-da-motta]]
- [[deh-simao-rodrigues-de-azevedo]]

**Medium confidence**

- [[deh-domingos-pereira]]
- [[deh-francisco-roiz]]
- [[deh-pedro-de-figueiredo-ii]]

**Low confidence**

- [[deh-francisco-rodrigues]]
- [[deh-joao-baptista]]

These should not be applied mechanically. Some require related cleanup first:

- [[deh-joao-mauro]] duplicates `deh-joao-mourao`.
- [[deh-inacio-francisco]] has a birth date later than the recorded entry date.
- [[deh-luis-pinheiro]] and [[deh-joao-baptista]] have multiple entry attributes that need row-level decisions.
- Some proposals correct Dehergne’s date as well as supplying the place.

Explicit review is partial: 16 JSON files contain a `revisao` object, and [[Portugal no entry - sem lugar na BD]] has four `√` decisions. Any `.cli` updates still require the Kleio translation/import validation specified in [[AGENTS|the repository rules]].

### 6. Many evidence commands are not currently usable

The audit found **49 missing `open` paths across 25 results**:

- 33 point to the obsolete `/Users/jrc/mhk-home/sources/dehergne` tree.
- 11 contain literal ellipses such as `…/LUS. 46/061.jpg`.
- 5 are other invalid ARSI paths.

Examples include [[deh-felix-da-rocha]], [[deh-antonio-dias]], [[deh-joao-simoes]], and [[deh-inacio-da-costa]].

There are also **43 problematic `pha page` references across 22 results**:

- 42 use page ranges such as `pha page 208 1-46`, although the command expects one page; see [[deh-joao-da-fonseca-ii]].
- [[deh-antonio-freire]] uses Wicki entry number 1597 as a page number, exceeding the document’s 207 pages.

Finally, **83 dossiers still contain placeholder biographies**. They are effective evidence notes, but not yet finished biographical articles.

### 7. Git state requires careful consolidation

The branch contains 49 new dossier/note pairs and 104 changed paths under this folder, alongside unrelated notebook and source changes elsewhere. The six committed branch commits take the project to 145 people; the working tree takes it to 194.

Scoped staging is essential. [[HANDOVER]] explicitly says not to open a PR until the researcher requests it.

## Recommended order of work

1. **Consolidate the dossiers.** Synchronize [[deh-luis-duarte]], [[deh-manuel-de-silva]], and [[deh-manuel-gomes-formao]] with [[HANDOVER]]; normalize undetermined values; correct the Arroios and BNP-order documentation.
2. **Clarify scope and review units.** Audit people excluded for lacking `jesuita-estatuto`, and review multi-entry people by `(person, entry date)`, not only by person.
3. **Review and integrate resolved cases.** Prioritize the 12 high-confidence cases still marked unknown, handling duplicates and date corrections before Kleio validation.
4. **Repair evidence access.** Update obsolete paths, expand ranges into valid page references, and decide whether [[tools/packets.json|packets.json]] contains dated snapshots or current database views.
5. **Continue external research.** The genuine historical blockers are especially ARSI **Lus. 48/49**, early Lusitania volumes, and Goa/China catalogues—particularly for the Arroios hypotheses.
6. **Consolidate git history only after review.** Keep inference work separate from unrelated notebook, source, and Kleio-byproduct changes; do not open a PR without the researcher’s instruction.

## Related notes and working files

- [[Índice - Portugal no entry]]
- [[HANDOVER]]
- [[Portugal no entry - sem lugar na BD]]
- [[0 Portugal no entry]]
- [[tools/RECIPE.md|Research recipe]]
- [[tools/sem_lugar.py|Working-list generator]]
- [[tools/index_note.py|Index generator]]
- [[tools/assemble.py|Dossier generator]]
- [[tools/vault_copy.py|Vault-copy pipeline]]
- [[tools/packets_build.py|Packet builder]]
- [[tools/packets.json|Packet snapshots]]
- [[results/NOTA-imagens-registo-BNP.md|BNP image note]]
- [[results/_SUMARIO-bnp231-entradas-1711-1758.md|BNP 231 summary]]
- [[results/_SUMATORIO-registo-pombalina231-verificacoes.md|BNP 231 verification summary]]

# Fix plan: `wicky` → `wicki`

**Status:** plan for discussion; not executed
**Date:** 2026-12-06
**Scope:** correct the attribute-type spelling `wicky` → `wicki`, correct the
proper name `Wicky` → `Wicki` in comments and documentation, rebuild the
derived database, update every consumer, and merge the change safely from a
separate worktree.

---

## 1. The mistake and why it must be fixed first

The information collected from Josef Wicki's *Liste der Jesuiten-Indienfahrer
1541–1758* was entered as:

```kleio
ls$wicky/254/15840410
ls$wicky-viagem/29/15840410
```

It should be:

```kleio
ls$wicki/254/15840410
ls$wicki-viagem/29/15840410
```

The same error appears in prose comments (`segundo Wicky`, `corrigido a partir
de Wicky`) and in one bibliography key (`wicky-1967-421`). Notebooks and shared
modules query the old attribute names, so changing only the `.cli` files would
break the analysis pipeline.

This must be fixed before the public site pipeline is built, because the site
snapshot, place pages and biography pages will otherwise inherit the wrong
attribute names and the wrong spelling in every generated page.

---

## 2. Inventory (current checkout, 2026-12-06)

### 2.1 Sources

| Item | Count | Location |
|---|---:|---|
| `ls$wicky/` | 554 | 26 `sources/dehergne-*.cli` files |
| `ls$wicky-viagem/` | 582 | 26 `sources/dehergne-*.cli` files |
| `Wicky` (proper name) | 148 | comments/`obs` in the same letter files |
| `Wicki` already correct | 38 | comments/`obs`; do not touch |
| Bibliography key `atr$bibliografia/wicky-1967-421` | 1 | `sources/dehergne-c.cli` |

The 26 source files are the letter files `dehergne-a.cli` … `dehergne-z.cli`.
`dehergne-0-abrev.cli` already uses `Wicki` correctly and needs no change.

### 2.2 Database

The current SQLite database (derived, not committed) contains:

| Attribute type | Rows |
|---|---:|
| `wicky` | 554 |
| `wicky-viagem` | 582 |
| `wicki` | 0 |
| `wicki-viagem` | 0 |

There are 15 `obs` values containing `Wicky` and 25 containing `Wicki`. The
inline `#` comments are stored in `entities.extra_info`, not only in
`attributes.obs`, so the post-fix check must cover both places.

The exact match between the source counts (554 / 582) and the database counts
is the main acceptance criterion: after the fix, the same numbers must appear
under `wicki` / `wicki-viagem`, and the old types must be zero. Record these
counts again on the actual fix base if it contains later source commits; the
expected post-fix numbers are the pre-fix numbers, not necessarily 554/582.

### 2.3 Code and documentation

| File | Occurrences / action |
|---|---|
| `notebooks/dehergne_util.py` | comments + `EXCLUDE_ATTRIBUTE_VALUE_INDEX` |
| `notebooks/biographical_note.py` | `REFERENCE_TYPES = {"wicky", "wicky-viagem"}` |
| `notebooks/wicki-viagens.ipynb` | 22 references; contains an explicit TODO: “fix the attribute in db and then here wicki not wicky” |
| `notebooks/nacionality_analysis.ipynb` | 10 references (`more_attributes=['wicky']`, `wicky.date` columns) |
| `notebooks/jesuit-networks.ipynb` | 5 references (`wicky-viagem`) |
| `notebooks/dehergne_analysis.ipynb` | 1 reference |
| `notebooks/jesuit-entry.ipynb` | 2 references |
| `notebooks/sandbox.ipynb` | 1 reference |
| `notebooks/temporal_semantics_spec.md` | 6 references |
| `README.md` | 1 `Wicky` |
| `extras/doc/Dehergne_transcription_format.md` | 20 `wicky` + 9 `Wicky`; canonical transcription conventions |
| `extras/doc/web-publication-architecture.md` | 3 `wicky`; must show the corrected names |

`notebooks/wicki-viagens.ipynb` already notes the problem in a code comment.
That TODO should be removed as part of this fix, not just replaced
mechanically.

### 2.4 Generated and tracked artifacts

These currently contain `wicky` but must **not** be hand-edited:

- `sources/*.xml` (29 tracked Kleio XML files), `sources/*.err`,
  `sources/*.rpt`, `sources/*.files.json`;
- `notebooks/wicki-viagens.dot`, `notebooks/viagens.dot`;
- `inferences/*.txt`, `inferences/markdown/**`, `inferences/portugal-no-entry/tools/packets.json`,
  `inferences/portugal-no-entry/results/**`, `inferences/portugal-china/**`,
  `inferences/coimbra-china/**`, and other derived outputs.

They are produced by Kleio, notebooks or the `inferences/portugal-no-entry/tools`
pipeline (`packets_build.py`, `assemble.py`, `index_note.py`, etc.). Regenerate
them after the database is fixed; do not patch them by hand.

The repository currently tracks some generated artifacts (`.xml`, `.err`,
`.rpt`, `.files.json`, `.dot`) even though they are derived. This fix should not
silently change that policy. Treat them as generated: either regenerate them in
a separate housekeeping commit or leave them out of the terminology commit and
plan to untrack them later. The public site will use the database/snapshot, not
these files.

---

## 3. Preflight: the worktree/branch situation

This is the part that needs care. As of 2026-12-07 there are four worktrees:

| Worktree | Branch | State |
|---|---|---|
| `/Users/jrc/develop/dehergne-repertoire` | `main` | clean |
| `/Users/jrc/develop/dehergne-repertoire-anchor-policy` | `iloc-anchor-policy` | dirty: `sources/dehergne-a.cli`, `sources/dehergne-locations-1644.cli`, `sources/dehergne-locations-1701.cli` |
| `/Users/jrc/develop/dehergne-repertoire-mbook-air` | `entry-statistics` | dirty: `sources/dehergne-r.cli` (plus generated `.err`/`.rpt`/`.xml`); many notebooks/inferences |
| `/Users/jrc/develop/dehergne-repertoire-missing-dates` | `missing-dates` | dirty: `sources/dehergne-b.cli` |

The `entry-statistics`, `iloc-anchor-policy` and `missing-dates` diffs touch
lines with `ls$wicky` / `ls$wicky-viagem` / `segundo Wicky`. A rename started
from `main` will therefore collide with those uncommitted edits if they are not
resolved first. `entry-statistics` is ahead of `main`; `iloc-anchor-policy` is
based on an older commit, and `missing-dates` has diverged from `main`.

**Preconditions before creating the fix worktree:**

1. Announce a short freeze on `sources/*.cli` edits in all worktrees.
2. Commit or stash the dirty source edits in `entry-statistics`,
   `iloc-anchor-policy` and `missing-dates`, recording the commit hashes. Do not
   lose this work.
3. Decide the integration base:
   - **Recommended:** `main` after the in-flight source work has been
     integrated or rebased onto it.
   - **Alternative:** base the fix on `entry-statistics` (the most advanced
     branch) and merge it into `main` afterwards. Do not base it on a dirty
     working tree.
4. Commit/stash the dirty notebook/inference changes in `entry-statistics` if
   they overlap the notebooks this fix will edit. The fix branch must start from
   a committed state, not from the dirty worktree.

Suggested worktree creation:

```bash
cd /Users/jrc/develop/dehergne-repertoire   # clean main worktree
git fetch origin
git worktree add -b fix/wicky-to-wicki \
    ../dehergne-repertoire-wicky-fix origin/main
cd ../dehergne-repertoire-wicky-fix
```

If the chosen base is `entry-statistics`, replace `origin/main` with the
committed `entry-statistics` ref. Record the base commit:

```bash
git rev-parse HEAD > /tmp/wicky-fix-base.txt
```

Do not run the rename in the dirty `mbook-air` worktree. If the chosen base is
`entry-statistics`, commit `sources/dehergne-r.cli` on that branch first and use
the committed ref, not the working tree.

### Database setup for the fix worktree

The SQLite database and `.kleio.json` are gitignored and do not exist in a fresh
worktree. Two options:

- **Recommended:** let the fix worktree create a fresh database and run a full
  translate/import. This guarantees no stale `wicky` rows and is the cleanest
  validation.
- **Fallback:** copy the current database and `.kleio.json` from the editorial
  worktree, then delete old `wicky` types explicitly if any remain.

Back up the current database before any reimport:

```bash
cp /Users/jrc/develop/dehergne-repertoire-mbook-air/database/sqlite/dehergne_repertoire_mbook_air.sqlite \
   /tmp/dehergne-before-wicki.sqlite
```

---

## 3.1 Guardrails

- Do not rewrite git history. Old commits and release tags may keep `wicky`;
  correct the current tree and document the change.
- Do not hand-edit generated artifacts (`.xml`, `.err`, `.rpt`, `.files.json`,
  `.dot`, `.html`, `inferences/**` outputs). Regenerate or exclude them.
- Do not commit the SQLite database; it is derived and gitignored.
- Do not start with a repository-wide lowercase `wicky` → `wicki` replacement.
  Handle the four categories separately: attribute names, prose proper name,
  bibliography key, and code identifiers. Otherwise the diff mixes mechanical
  and scholarly changes and becomes hard to review.
- Keep a database backup and the pre-fix commit hash until the merge is
  validated.

---

## 4. Change workstreams

### A. Source attribute names (mechanical, 26 files)

Replace, in this order (longer token first):

```text
ls$wicky-viagem/   →   ls$wicki-viagem/
ls$wicky/          →   ls$wicki/
```

Use a small script that reports counts per file; do not use a blind global
`sed` over the whole repository. The exact replacement is safe because these
are Kleio attribute-type names, not prose.

Expected result:

- 554 `ls$wicki/`
- 582 `ls$wicki-viagem/`
- zero `ls$wicky/` and zero `ls$wicky-viagem/`

### B. Source prose and bibliography key (reviewed, 26 files)

In the same source files:

- `Wicky` → `Wicki` (case-sensitive; 148 occurrences). This covers
  `segundo Wicky`, `corrigido a partir de Wicky`, `Wicky diz que…`, etc.
- `atr$bibliografia/wicky-1967-421` → `atr$bibliografia/wicki-1967-421`
  (one definition in `sources/dehergne-c.cli`; no other references were found,
  but re-check before renaming).
- Leave the already-correct `Wicki` occurrences untouched.

Review the diff line by line. These are scholarly transcriptions: the change is
a proper-name correction requested by the researcher, not a mechanical rewrite
of historical content. Confirm that no quoted historical text intentionally
preserves “Wicky” as a period spelling; if one does, keep it and add a note.

Run a residual check:

```bash
# from the fix worktree
grep -RIn --include='*.cli' 'ls\$wicky' sources || true
grep -RIn --include='*.cli' '\bWicky\b' sources || true
```

Both must be empty.

### C. Database rebuild and validation

Follow the project rule: validate with the Kleio server before committing the
source changes.

```python
from timelink.notebooks import TimelinkNotebook

tlnb = TimelinkNotebook()          # fresh DB in the fix worktree
tlnb.kleio_server.translation_clean("", recurse="yes")
tlnb.update_from_sources()

status = tlnb.get_import_status()
errors = status.query("import_errors > 0 or errors > 0")
if len(errors) > 0:
    print(errors)

rpt = tlnb.get_translation_report(status, 0)
print(rpt)
```

Then verify:

```sql
SELECT the_type, count(*) FROM attributes
WHERE the_type LIKE 'wick%' GROUP BY the_type;
-- expected: wicki 554, wicki-viagem 582; no wicky/wicky-viagem

SELECT count(*) FROM attributes WHERE obs LIKE '%Wicky%';       -- 0
SELECT count(*) FROM entities  WHERE extra_info LIKE '%Wicky%'; -- 0
```

Also check a representative person:

```python
from timelink.api.models import Person
with tlnb.db.session() as session:
    p = session.get(Person, "deh-antonio-de-almeida")
    print(p.to_kleio())
```

Expect `ls$wicki/254` and `ls$wicki-viagem/29`, and no `ls$wicky`.

If old `wicky` rows remain after the import, do not patch the `.cli` again:
either rerun a full clean/import or, because the database is derived, rebuild it
from scratch. Document which path was used.

### D. Code, notebooks and shared modules

Update the query strings, column names, constants and comments:

- `notebooks/dehergne_util.py`: comments and
  `EXCLUDE_ATTRIBUTE_VALUE_INDEX = {..., "wicki"}`.
- `notebooks/biographical_note.py`: `REFERENCE_TYPES = {"wicki",
  "wicki-viagem"}`.
- `notebooks/wicki-viagens.ipynb`: `the_type='wicki-viagem'`, all
  `wicki-viagem.date` column references, groupby keys and plot labels. Remove
  the resolved TODO comment.
- `notebooks/nacionality_analysis.ipynb`: `more_attributes=['wicki']` and all
  `wicki.date` columns.
- `notebooks/jesuit-networks.ipynb`: `attribute='wicki-viagem'`, node colors.
- `notebooks/dehergne_analysis.ipynb`, `notebooks/jesuit-entry.ipynb`,
  `notebooks/sandbox.ipynb`: query strings/attribute lists.
- `notebooks/temporal_semantics_spec.md`: examples and vocabulary.

Do not reserialize whole notebooks with `json.dump`; edit the source strings or
use targeted replacements so the diff stays reviewable. Notebook outputs are
stripped by `nbstripout` on commit.

Smoke-test the affected notebooks or the relevant cells against the rebuilt
database. At minimum:

- `wicki-viagens.ipynb`: the `the_type='wicki-viagem'` cell returns the expected
  traveller rows and columns.
- `nacionality_analysis.ipynb`: `wicki.date` columns exist and populate.
- `jesuit-networks.ipynb`: the network query uses `wicki-viagem`.
- `biographical_note.py`: a sample person’s note contains no `wicky` and the
  reference types are recognised.

### E. Documentation

Update:

- `README.md` (`Wicky` → `Wicki`);
- `extras/doc/Dehergne_transcription_format.md` — this is the canonical
  transcription convention; every example must use `ls$wicki/` and
  `ls$wicki-viagem/`, and the prose must say Wicki;
- `extras/doc/Dehergne_transcription_format.pdf` — regenerate from the corrected
  Markdown if the PDF is tracked; do not hand-edit the PDF;
- `extras/doc/wicky-exemplo.png` — rename to `wicki-exemplo.png` and update the
  image link in the transcription format (optional but keeps the asset
  consistent);
- `notebooks/temporal_semantics_spec.md`;
- `extras/doc/web-publication-architecture.md` — the future site must not
  encode the old names in its examples;
- a new `CHANGELOG.md` (or a short migration note) recording the rename and the
  required database rebuild.

Check `AGENTS.md` and other docs for any remaining `wicky`; the current
`AGENTS.md` already says `Wicki`.

### F. Generated outputs

Regenerate, do not hand-edit:

- Kleio XML/err/rpt/files.json: produced by the full translate/import. Decide
  whether the project tracks them. If not, discard/untrack them in a separate
  housekeeping change.
- Clean ignored Kleio byproducts (`.old`, `.ids`, `.org`, `.rpt`,
  `.files.json`, `strs/`, `sources/*-auto-structure.*`) before a full
  retranslation; they are not source and must not be committed.
- `notebooks/*.dot`: rerun the graph export, or leave the generated file out of
  the commit.
- `inferences/*.txt`, `inferences/markdown/**`,
  `inferences/portugal-no-entry/tools/packets.json`,
  `inferences/portugal-no-entry/results/**`,
  `inferences/portugal-china/**`, `inferences/coimbra-china/**`: regenerate with
  their owning scripts after the database rebuild. Relevant starting points:
  `inferences/portugal-no-entry/tools/RECIPE.md`,
  `packets_build.py`, `assemble.py`, `index_note.py`, and
  `inferences/portugal-china/build_portugal_china_note.py`.
- If a generated output cannot be regenerated in this fix, mark it as stale in
  the plan/CHANGELOG and exclude it from the terminology check. Do not let stale
  `wicky` in a generated file block the source merge.

### G. Regression check

Add a small script, e.g. `extras/scripts/check_terminology.py`, that fails if:

- `sources/*.cli` contains `ls$wicky`, `ls$wicky-viagem`, or `\bWicky\b`;
- `notebooks/*.py`, `notebooks/*.ipynb`, `README.md` or curated `extras/doc/*.md`
  contains `wicky` or `Wicky`;
- `sources/dehergne-c.cli` contains `bibliografia/wicky-1967-421`.

Allowlist only:

- this plan/CHANGELOG (it must mention the old spelling as history);
- generated files if the project has not regenerated them yet (or exclude by
  suffix/path).

Wire it into the future site CI as a cheap check. Until then, run it manually
before the merge.

---

## 5. Commit sequence

Keep the semantic changes separate from generated noise:

1. `sources: rename wicky attributes to wicki` — 26 `.cli` files; attribute
   names, prose `Wicky` → `Wicki`, bibliography key. This is the atomic source
   change and must be validated with Kleio before committing.
2. `notebooks: update wicky references to wicki` — shared modules and affected
   notebooks; smoke-tested against the rebuilt DB.
3. `docs: correct Wicky to Wicki and document the rename` — README,
   transcription convention, temporal spec, site proposal, CHANGELOG.
4. `tools: add terminology regression check` — optional but recommended.
5. Generated artifacts: **separate** commit only if the project decides to keep
   them tracked; otherwise discard/untrack separately.

Do not mix the source rename with unrelated transcription edits or with the
site architecture document’s content. The current `mbook-air` worktree has
unrelated dirty files; leave them alone.

---

## 6. Merge and post-merge validation

1. Rebase the fix branch on the chosen base if it moved.
2. Run the full source validation again on the rebased branch:
   - Kleio translate/import with no errors;
   - counts 554/582 under `wicki`/`wicki-viagem`;
   - zero `wicky`/`Wicky` in source and DB;
   - sample `to_kleio()`.
3. Merge with a merge commit (`git merge --no-ff fix/wicky-to-wicki`) so the
   rename is visible as a unit.
4. **Re-run the validation on the merge commit**, not only on the branch.
   Conflicts can reintroduce old spellings.
5. Rebase/merge the active branches:
   - `entry-statistics` onto the new `main` (resolve notebook conflicts);
   - `missing-dates` after committing/stashing `dehergne-b.cli`;
   - `iloc-anchor-policy` after committing/stashing its three source files and
     rebasing onto current `main`.
6. Delete the fix worktree:
   ```bash
   git worktree remove ../dehergne-repertoire-wicky-fix
   ```
   Keep the branch until the merge is confirmed, then delete it if desired.

### Rollback

- Keep the base commit hash (`/tmp/wicky-fix-base.txt`) and a database backup
  (`/tmp/dehergne-before-wicki.sqlite`).
- The database is derived; rollback is a rebuild, not a data loss.
- If the merge is bad, revert the merge commit or reset the branch; do not
  rewrite published history.

---

## 7. Acceptance criteria

The fix is complete only when all of these hold:

- [ ] `sources/*.cli` has no `ls$wicky`, no `ls$wicky-viagem`, no `\bWicky\b`,
      and no `bibliografia/wicky-1967-421`.
- [ ] Source counts equal the pre-fix baseline (currently 554 `ls$wicky/` and
      582 `ls$wicky-viagem/`), now under `wicki`/`wicki-viagem`.
- [ ] Kleio translation/import reports no errors for every changed file.
- [ ] Database counts match the pre-fix source baseline (currently 554 `wicky`
      and 582 `wicky-viagem`), now under `wicki`/`wicki-viagem`; zero old
      types.
- [ ] No `Wicky` in `attributes.obs` or `entities.extra_info`.
- [ ] A sample person’s `to_kleio()` shows `ls$wicki` / `ls$wicki-viagem`.
- [ ] Affected notebooks/shared modules run against the rebuilt DB; no
      `wicky` column or query remains.
- [ ] Curated docs use `wicki`/`Wicki`; the transcription convention is correct.
- [ ] The terminology regression check passes (or only allowlisted historical
      mentions remain).
- [ ] The merge commit passes the same checks.
- [ ] A CHANGELOG/migration note tells collaborators to rebuild their database
      and update local notebooks/branches.

---

## 8. Open decisions

1. **Base branch:** `main` after integrating in-flight work (recommended), or
   `entry-statistics` as the most advanced branch.
2. **Generated artifacts:** regenerate and keep tracked, or untrack as
   generated. Do not hand-edit either way.
3. **Bibliography key:** rename `wicky-1967-421` to `wicki-1967-421` (recommended;
   only one definition, no references found).
4. **Compatibility:** no `wicky` alias in the database or notebooks; a clean
   break is simpler and prevents the error from spreading. External consumers
   get a migration note.

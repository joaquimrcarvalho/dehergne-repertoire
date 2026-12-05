---
name: kleio-obs-format
description: Re-lay out the `obs` text of Dehergne biographical entries in the Kleio sources (`sources/dehergne-*.cli`). Use when asked to "format obs text", to enclose an entry's observation in triple quotes, to split an observation into one line per event (N./E./Emb./M./...), or to tidy up an `ls$dehergne/NNN/obs=` line that was pasted as one long line. Whitespace-only changes; every non-whitespace character is preserved.
---

# Formatting Dehergne `obs` text

## When to use

The researcher selects a line such as

```
ls$dehergne/646/obs=Pinto, Manuel (port.) (II) fr. 646 N. Porto, 1637 -E. 14 mars 1652 (Lus. 46, 322). Emb. pour le Japon en 1691 (W 1307). M. « in itinere ad Jap. vel Sinas, 1692 » (HS 49, 66v).
```

and wants it turned into

```
ls$dehergne/646/obs="""
   Pinto, Manuel (port.) (II) fr. 646
   N. Porto, 1637 -
   E. 14 mars 1652 (Lus. 46, 322).
   Emb. pour le Japon en 1691 (W 1307).
   M. « in itinere ad Jap. vel Sinas, 1692 » (HS 49, 66v)."""
```

Run the script; do not re-type the text by hand.

## Command

```bash
# preview the change for one entry (writes nothing)
python3 .agents/skills/kleio-obs-format/scripts/format_obs.py --diff --entry 646 sources/dehergne-p.cli

# apply it
python3 .agents/skills/kleio-obs-format/scripts/format_obs.py --entry 646 sources/dehergne-p.cli
```

`--entry` is the Dehergne number (`646`), not the person id. It also matches
`646-ref1`, `646-ref2`, … Use it whenever the researcher points at one entry,
so unrelated entries in the same file are left alone. Omit it to format every
`ls$dehergne/.../obs=` in the given files.

### Options

| option | meaning |
|---|---|
| `--diff` | print a unified diff, write nothing |
| `--check` | report files needing formatting, exit 1 if any (CI style) |
| `--entry N` | only the obs of Dehergne number `N` (and its `-refK`) |
| `--width N` | wrap width for long items (default 100; `0` = never wrap) |
| `--indent N` | indent for the text lines (default: obs line indent + 3) |
| `--no-blank-line` | do not insert a blank line before the header's `N.` line |

Use `--width 0` when the researcher has hand-wrapped the text and wants to
keep their own line breaks inside each item.

## What the script does

* Wraps the text in `"""` … `"""` (required by
  `extras/doc/Dehergne_transcription_format.md` when the text contains
  `$ / = # % ; .`); existing quotes are reused, never doubled.
* Splits the text into one line per item: the header (name + `P. NNN`), then
  each event starting with `N.`, `E.`, `Emb.`, `Arr.`, `V.`, `M.`, `Pf.`, …,
  and each reference starting with a siglum (`JS`, `Lus.`, `HS`, `W`, …).
* Handles single-line obs (the common case) by splitting at `". "` and at the
  compact `-E.` notation, and multi-line obs by splitting at line breaks.
* Only whitespace changes: every non-whitespace character is preserved, and
  running it twice gives the same result.

## Before committing

1. Check the diff: `git diff sources/` — only whitespace and quotes should move.
2. Validate the translation with the Kleio server (`tlnb.update_from_sources()`,
   see `AGENTS.md`); `sources/*.err` should report 0 errors.
3. Never hand-edit the script's output to fix content; content changes go
   through the researcher (see the Rules in `AGENTS.md`).

## Tests

```bash
python3 -m pytest .agents/skills/kleio-obs-format/scripts/test_format_obs.py -q
```

The suite covers the formatting rules and asserts, for every
`sources/dehergne-[a-z].cli`, that formatting preserves all non-whitespace
characters and is idempotent.

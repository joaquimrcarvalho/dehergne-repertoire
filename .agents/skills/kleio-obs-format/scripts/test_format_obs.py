"""Tests for format_obs.py.

Run with:  python -m pytest .agents/skills/kleio-obs-format/scripts/test_format_obs.py
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

import format_obs

SOURCES = Path(__file__).resolve().parents[4] / "sources"

ENTRY = """\
            ls$dehergne/646/obs=Pinto, Manuel (port.) (II) fr. 646 N. Porto, 1637 -E. 14 mars 1652 (Lus. 46, 322). Emb. pour le Japon en 1691 (W 1307). M. « in itinere ad Jap. vel Sinas, 1692 » (HS 49, 66v).
"""


def format_text(text: str, width: int = 0, blank_line: bool = False) -> list[str]:
    tmp = Path(__file__).parent / "_tmp_entry.cli"
    tmp.write_text(text, encoding="utf-8")
    try:
        _, result = format_obs.format_file(tmp, None, None, width, blank_line)
    finally:
        tmp.unlink()
    return result


def strip_ws(text: str) -> str:
    return re.sub(r"\s+", "", text).replace('"""', "")


def test_wraps_in_triple_quotes_and_splits_events():
    result = format_text(ENTRY)
    assert result[0].endswith('obs="""')
    body = "\n".join(result[1:])
    assert body.startswith('               Pinto, Manuel (port.) (II) fr. 646')
    assert "\n               N. Porto, 1637 -E. 14 mars 1652 (Lus. 46, 322)." in body
    assert "\n               Emb. pour le Japon en 1691 (W 1307)." in body
    assert body.rstrip().endswith('(HS 49, 66v)."""')


def test_preserves_every_non_whitespace_character():
    result = format_text(ENTRY)
    assert strip_ws("\n".join(result)) == strip_ws(ENTRY)


def test_already_formatted_entry_is_unchanged():
    once = format_text(ENTRY)
    twice = format_text("\n".join(once))
    assert once == twice


def test_existing_quotes_are_not_doubled():
    already = '            ls$dehergne/72/obs="""Barbosa, Francisco (port.) P. 72 N. Scalabis, 1671 -E. 21 janv. 1686."""'
    result = format_text(already + "\n")
    assert '""""' not in "\n".join(result)
    assert strip_ws("\n".join(result)) == strip_ws(already)


def test_unterminated_block_does_not_swallow_following_lines():
    text = '            ls$dehergne/1/obs=Some text\n\n         n$Next/id=deh-next\n'
    result = format_text(text)
    assert result[-2] == "         n$Next/id=deh-next"


def test_entry_filter_only_touches_requested_entry():
    text = (
        '            ls$dehergne/1/obs=First entry text.\n'
        '            ls$dehergne/2/obs=Second entry text.\n'
    )
    tmp = Path(__file__).parent / "_tmp_entry.cli"
    tmp.write_text(text, encoding="utf-8")
    try:
        _, result = format_obs.format_file(tmp, "2", None, 0, False)
    finally:
        tmp.unlink()
    assert result[0] == "            ls$dehergne/1/obs=First entry text."
    assert result[1].endswith('obs="""')


@pytest.mark.parametrize("path", sorted(SOURCES.glob("dehergne-[a-z].cli")), ids=lambda p: p.name)
def test_real_sources_are_content_preserving_and_idempotent(path):
    original, once = format_obs.format_file(path, None, None, 0, False)
    assert strip_ws("\n".join(once)) == strip_ws("\n".join(original))
    _, twice = format_obs.format_file(path, None, None, 0, False)
    assert once == twice

"""
Read-only detector for undated place-related attributes in a Kleio .cli file.

For each person/referido record, finds ls$ lines of types in SCOPE with no date
element, and computes a relative-date bound from positional neighbors.

Bound formatting: YYYY-MM-DD / YYYY-MM / YYYY (drop unknown parts, no '00').

A line is considered DATED if any /-segment (or an embedded /DATE inside a
value's #comment, legacy style) parses as:
  - a single date (YYYY[-MM[-DD]] or YYYYMMDD etc.), optionally prefixed > / <
  - an interval bound >A:<B (TEP extended date, timelink-kleio issue #1)
  - a range A:B (e.g. 1755:1758)
  - a data=DATE directive
A 5- or 7-digit digit-run like 1561200 is neither -> flagged as MALFORMED.

Usage:
    python3 infer_dates.py /path/to/dehergne-X.cli
"""
import re, sys
from pathlib import Path

SCOPE = {"estadia", "chegada", "partida", "embarque"}
# types conventionally recorded out of chronological order: not usable as
# positional neighbors (vows/ordination near the end, birth first, death last,
# dehergne full text at the very end)
OUTLIERS = {"jesuita-votos", "jesuita-votos-local", "jesuita-ordenacao-padre",
            "jesuita-ordenacao", "nascimento", "morte", "dehergne"}

LS_RE = re.compile(r'^(\s*)ls\$([a-z][a-z0-9-]*)/(.*)$')
REC_START_RE = re.compile(r'^\s*(n|referido)\$')


def _parse_single(t):
    t = t.strip()
    m = re.match(r'^(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?$', t)
    if m:
        y = int(m.group(1)); mo = int(m.group(2)) if m.group(2) else 0
        d = int(m.group(3)) if m.group(3) else 0
        return (y, mo, d)
    m = re.match(r'^(\d{4})(\d{2})(\d{2})$', t)
    if m:
        return (int(m.group(1)), int(m.group(2)), int(m.group(3)))
    m = re.match(r'^(\d{4})(\d{2})$', t)
    if m:
        return (int(m.group(1)), int(m.group(2)), 0)
    m = re.match(r'^(\d{4})$', t)
    if m:
        return (int(m.group(1)), 0, 0)
    return None


def parse_date_token(s):
    """Return (y,m,d) tuple, 'RANGE', 'INTERVAL', 'MALFORMED', or None."""
    t = s.strip()
    t = t.split('#', 1)[0].strip()
    t = t.split('%', 1)[0].strip()
    if not t:
        return None
    if t.startswith('>') and ':' in t:
        a, b = t[1:].split(':', 1)
        a = a.strip().lstrip('>')
        b = b.strip().lstrip('<')
        if _parse_single(a) and _parse_single(b):
            return 'INTERVAL'
        return None
    if ':' in t and not t.startswith(('>', '<')):
        a, b = t.split(':', 1)
        if _parse_single(a.strip()) and _parse_single(b.strip()):
            return 'RANGE'
        return None
    t2 = t.lstrip('<>')
    if re.fullmatch(r'\d{5}|\d{7}', t2):
        return 'MALFORMED'
    pd = _parse_single(t2)
    if pd:
        return pd
    return None


def is_directive(s):
    return s.strip().startswith('data=')


def value_segment_has_date(vseg):
    if '#' not in vseg:
        return False
    after = vseg.split('#', 1)[1]
    for piece in after.split('/'):
        if parse_date_token(piece) is not None:
            return True
    return False


def has_date(rest):
    segs = rest.split('/')
    if len(segs) > 1:
        for seg in segs[1:]:
            if is_directive(seg):
                return True
            if parse_date_token(seg) is not None:
                return True
    if value_segment_has_date(segs[0]):
        return True
    return False


def extract_date(rest):
    segs = rest.split('/')
    if len(segs) > 1:
        for seg in segs[1:]:
            if is_directive(seg):
                t = seg.strip()[5:].split('#', 1)[0].split('%', 1)[0].strip()
                pd = _parse_single(t)
                if pd:
                    return pd
            pd = parse_date_token(seg)
            if pd is not None and not isinstance(pd, str):
                return pd
            elif pd == 'MALFORMED':
                return 'MALFORMED'
    if '#' in segs[0]:
        after = segs[0].split('#', 1)[1]
        for piece in after.split('/'):
            pd = parse_date_token(piece)
            if pd is not None and not isinstance(pd, str):
                return pd
            elif pd == 'MALFORMED':
                return 'MALFORMED'
    return None


def fmt_date(y, m, d):
    if m == 0 and d == 0:
        return f"{y}"
    if d == 0:
        return f"{y}-{m:02d}"
    return f"{y}-{m:02d}-{d:02d}"


def parse_file(path):
    lines = Path(path).read_text().splitlines()
    records = []
    cur_start = None; cur_header = None
    for i, ln in enumerate(lines):
        if REC_START_RE.match(ln):
            if cur_start is not None:
                records.append((cur_start, i, cur_header))
            cur_start = i; cur_header = ln.strip()
    if cur_start is not None:
        records.append((cur_start, len(lines), cur_header))

    candidates = []
    for (s, e, header) in records:
        ls_rows = []
        events = []
        malformed = []
        for j in range(s + 1, e):
            ln = lines[j]
            m = LS_RE.match(ln)
            if not m:
                continue
            typ, rest = m.group(2), m.group(3)
            ls_rows.append((j, typ, rest, ln))
            if has_date(rest):
                pd = extract_date(rest)
                if pd == 'MALFORMED':
                    malformed.append(j)
                elif isinstance(pd, tuple):
                    events.append((j, typ, pd))
        for (j, typ, rest, ln) in ls_rows:
            if typ not in SCOPE:
                continue
            if has_date(rest):
                continue
            lower = None; upper = None
            for (ej, etyp, ed) in events:
                if etyp in OUTLIERS:
                    continue
                if ej < j:
                    if lower is None or ed > lower[0] or (ed == lower[0] and ej > lower[1]):
                        lower = (ed, ej)
                elif ej > j:
                    if upper is None or ed < upper[0] or (ed == upper[0] and ej < upper[1]):
                        upper = (ed, ej)
            flagged = False
            if lower and upper and upper[0] < lower[0]:
                upper = None; flagged = True
            bound = None
            if lower and upper:
                lo = fmt_date(*lower[0]); up = fmt_date(*upper[0])
                bound = f">{lo}:<{up}" if lo != up else f">{lo}"
            elif lower:
                bound = f">{fmt_date(*lower[0])}"
            elif upper:
                bound = f"<{fmt_date(*upper[0])}"
            else:
                continue
            candidates.append({
                "header": header, "line_no": j + 1, "type": typ,
                "rest": rest, "line": ln,
                "lower": lower, "upper": upper, "bound": bound,
                "flagged": flagged,
                "record_start": s + 1, "record_end": e,
                "malformed_in_record": malformed,
            })
    return lines, candidates


if __name__ == "__main__":
    path = sys.argv[1]
    lines, cands = parse_file(path)
    print(f"# {path}: {len(cands)} candidate(s)")
    for c in cands:
        print(f"\n=== {c['header']}  (line {c['line_no']}) ===")
        for k in range(c['record_start'] - 1, c['record_end']):
            mark = " >>>" if k + 1 == c['line_no'] else "    "
            extra = ""
            if k + 1 == c['line_no']:
                lo = f" [lower: L{c['lower'][1]+1}={fmt_date(*c['lower'][0])}]" if c['lower'] else ""
                up = f" [upper: L{c['upper'][1]+1}={fmt_date(*c['upper'][0])}]" if c['upper'] else ""
                fl = "  ** BACKWARD-DROPPED" if c['flagged'] else ""
                extra = lo + up + fl
            print(f"{mark}{k+1:5d}: {lines[k]}{extra}")
        if c['malformed_in_record']:
            print("  ** MALFORMED DATE near: " + ",".join(str(x+1) for x in c['malformed_in_record']))
        print(f"BOUND: {c['bound']}")

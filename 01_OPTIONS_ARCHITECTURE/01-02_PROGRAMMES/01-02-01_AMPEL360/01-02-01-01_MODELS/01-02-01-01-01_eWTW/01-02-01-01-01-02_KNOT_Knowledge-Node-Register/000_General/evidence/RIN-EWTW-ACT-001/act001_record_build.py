#!/usr/bin/env python3
"""Build and check the research record of KNOT-EWTW-ACT-001.

    python3 -I act001_record_build.py SOURCE REPORT_A ASSESSMENT
    python3 -I act001_record_build.py SOURCE REPORT_A ASSESSMENT --write RECORD
    python3 -I act001_record_build.py SOURCE REPORT_A ASSESSMENT --check RECORD
    python3 -I act001_record_build.py SOURCE REPORT_A ASSESSMENT --trace

SOURCE is the hand-written text of the record with one trace line before each
row: where the statement comes from in report A 0.2.1 (fig:n, flag:X, ans:n,
find:n, tab:D1..D8, J1..J12, srcA:Sn, sec:...) and in the assessment 0.3.1
(B, C, D, X and X′ rows, cor:n, abs:n, K0..K7, srcR:n, sec:...). REPORT_A and
ASSESSMENT are the two documents the record is drawn from.

Without an option the script prints the plan: the counts, the checks and what
it would write. Nothing is written without --write. The checks:

  1. every figure, flag, derived table, criterion and finding of absence of
     report A, and every statement of B, C, D, X and X′, every correction and
     every finding of absence of the assessment, is carried by a row or set
     aside by a line that says why;
  2. every number in a row is a number of the places its trace line names, or
     is listed on that line as extra, with its reason;
  3. every number in the prose is a number of some row, or is listed as extra;
  4. every cross-reference resolves, every key is used once, no cell holds a
     pipe, and the text holds no web link.

Standard library only. Version 0.1.0, 2026-11-28. Adapted from ecs001_record_build.py 0.1.0.
"""
import re
import sys
from decimal import Decimal, InvalidOperation

VERSION = "0.1.0"

NUMBER = re.compile(r"(?<![A-Za-z0-9′])(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?")  # no match inside a token such as A380
PLACE = re.compile(r"\{(s|r|c|w|W):([a-z0-9_.+-]+)\}")
SMALL = ("zero one two three four five six seven eight nine ten eleven twelve thirteen "
         "fourteen fifteen sixteen seventeen eighteen nineteen").split()
TENS = "twenty thirty forty fifty sixty seventy eighty ninety".split()

STATUS = [
    ("rule", "A rule or a means of compliance in force in Europe"),
    ("rule-us", "A rule in force in the United States"),
    ("rule-proposed", "A rule proposed, not final"),
    ("directive", "A directive of an authority, on aircraft in service"),
    ("tcd", "Type-certificate data"),
    ("service", "Published by a maker, an authority, an investigator or the press, of aircraft in service"),
    ("event", "Events in service, by investigators"),
    ("published", "Published by an authority, a research body or the press: handbook values, practice and views"),
    ("measured", "Measured or demonstrated in test, in a tunnel or in flight"),
    ("specification", "A specification for procurement"),
    ("estimated", "Estimated: a study, a model, a thesis or a design on paper"),
    ("projected", "Projected: a patent or the claim of a developer"),
    ("register", "Already in the register, cited as filed"),
    ("derived", "Derived by the reviewer from a rule or from figures of this record (P3)"),
]


class Refused(Exception):
    pass


def words(n):
    if n < 20:
        return SMALL[n]
    if n < 100:
        return TENS[n // 10 - 2] + ("" if n % 10 == 0 else "-" + SMALL[n % 10])
    if n < 200:
        return "one hundred" + ("" if n == 100 else " and " + words(n - 100))
    raise Refused(f"no words for {n}")


def numbers(text):
    found = set()
    for token in NUMBER.findall(text):
        try:
            found.add(Decimal(token.replace(",", "")).normalize())
        except InvalidOperation:
            raise Refused(f"cannot read the number {token!r}")
    return found


IDENTIFIERS = (
    re.compile(r"`[^`]*`"),                         # addresses, identifiers of the register
    re.compile(r"\b\d{4}-\d{2}-\d{2}\b"),            # ISO dates
    re.compile(r"\b\d+\.\d+\.\d+\b"),               # versions and numbered paragraphs
    re.compile(r"pull requests? \d+(?: and \d+)?"),  # pull requests
    re.compile(r"\]\([^)]*\)"),                      # the target of a link to another record
)


def said(text):
    """The numbers a text of the record states, identifiers left out."""
    for pattern in IDENTIFIERS:
        text = pattern.sub(" ", text)
    return numbers(PLACE.sub(" ", text))


def spans(numbers_list):
    """1, 2, 3, 5 -> '1 to 3, 5'."""
    out, run = [], []
    for n in sorted(set(numbers_list)):
        if run and n == run[-1] + 1:
            run.append(n)
            continue
        if run:
            out.append(run)
        run = [n]
    if run:
        out.append(run)
    parts = []
    for run in out:
        if len(run) == 1:
            parts.append(str(run[0]))
        elif len(run) == 2:
            parts.extend([str(run[0]), str(run[1])])
        else:
            parts.append(f"{run[0]} to {run[-1]}")
    return ", ".join(parts)


# --------------------------------------------------------------------------
# The two documents the record is drawn from
# --------------------------------------------------------------------------

def between(text, start, end):
    a = text.index(start)
    b = text.index(end, a + len(start))
    return text[a:b]


def places_of_report_a(text):
    places = {}
    figures = between(text, "\n## 3. Figures", "\n## 4. Derived figures")
    for number, row in re.findall(r"^\| (\d+) \| (.*) \|$", figures, flags=re.M):
        places[f"fig:{number}"] = row
    places["sec:A3.T1"] = between(figures, "**Table T1.", "\n### Question 2")
    flags = between(text, "\n## 2. Flags", "\n## 3. Figures")
    for letter, row in re.findall(r"^\| ([A-J]) \| (.*) \|$", flags, flags=re.M):
        places[f"flag:{letter}"] = row
    answers = between(text, "\n## 1. Answers", "\n## 2. Flags")
    for number, row in re.findall(r"^\*\*Question (\d) — (.*)$", answers, flags=re.M):
        places[f"ans:{number}"] = row
    derived = between(text, "<!-- derived:begin -->", "<!-- derived:end -->")
    for block in re.split(r"\n(?=\*\*D\d+\. )", derived)[1:]:
        places["tab:" + re.match(r"\*\*(D\d+)\. ", block).group(1)] = block
    criteria = between(text, "\n### 5.1 ", "\n### 5.2 ")
    for key, row in re.findall(r"^\| (J\d+) \| (.*) \|$", criteria, flags=re.M):
        places[key] = row
    places["sec:A5.1"] = criteria
    places["sec:A5.2"] = between(text, "\n### 5.2 ", "\n### 5.3 ")
    places["sec:A5.3"] = between(text, "\n### 5.3 ", "\n## 6. ")
    places["sec:A6"] = between(text, "\n## 6. ", "\n## 7. ")
    absent = between(text, "\n## 7. Looked for", "\n## 8. ")
    for number, row in enumerate(re.findall(r"^- (.*)$", absent, flags=re.M), 1):
        places[f"find:{number}"] = row
    places["sec:A8"] = between(text, "\n## 8. ", "\n## 9. ")
    places["sec:A9"] = between(text, "\n## 9. ", "\n## 10. ")
    sources = between(text, "\n## 10. Sources", "\n## 11. ")
    for number, row in re.findall(r"^- S(\d+)\. (.*)$", sources, flags=re.M):
        places[f"srcA:S{number}"] = row
    places["sec:A11"] = between(text, "\n## 11. ", "\n## Revision history")
    places["sec:Ahead"] = between(text, "# Research report", "\n## How to read it")
    return places


def places_of_assessment(text):
    places = {}
    for key, row in re.findall(r"^\| ([BCDX]′?\d+) \| (.*) \|$", text, flags=re.M):
        if key in places:
            raise Refused(f"the assessment has two rows {key}")
        places[key] = row
    corrections = between(text, "\n### 3.4 ", "\n### 3.5 ")
    for number, row in re.findall(r"^(\d+)\. (.*)$", corrections, flags=re.M):
        places[f"cor:{number}"] = row
    absent = between(text, "\n### 3.6 ", "\n### 3.7 ")
    for number, row in enumerate(re.findall(r"^- (.*)$", absent, flags=re.M), 1):
        places[f"abs:{number}"] = row
    checks = between(text, "<!-- recomputed:begin -->", "<!-- recomputed:end -->")
    for block in re.split(r"\n(?=\*\*K\d+\. )", checks)[1:]:
        places[re.match(r"\*\*(K\d+)\. ", block).group(1)] = block
    sources = between(text, "\n## 8. Sources read", "\n## 9. ")
    for number, row in enumerate(re.findall(r"^- (.*)$", sources, flags=re.M), 1):
        places[f"srcR:{number}"] = row
    for label, start, end in (
        ("sec:R1", "\n## 1. In brief", "\n## 2. "),
        ("sec:R2", "\n## 2. ", "\n## 3. "),
        ("sec:R3.5", "\n### 3.5 ", "\n### 3.6 "),
        ("sec:R3.7", "\n### 3.7 ", "\n### 3.8 "),
        ("sec:R3.8", "\n### 3.8 ", "\n### 3.9 "),
        ("sec:R3.9", "\n### 3.9 ", "\n### 3.10 "),
        ("sec:R3.11", "\n### 3.11 ", "\n### 3.12 "),
        ("sec:R3.12", "\n### 3.12 ", "\n## 4. "),
        ("sec:R5", "\n## 5. What follows", "\n## 6. "),
        ("sec:R6", "\n## 6. Plan", "\n## 7. "),
        ("sec:R7", "\n## 7. Open", "\n## 8. "),
        ("sec:R9", "\n## 9. ", "\n## Revision history"),
        ("sec:Rhead", "# Research assessment", "\n## 1. In brief"),
    ):
        places[label] = between(text, start, end)
    return places


# --------------------------------------------------------------------------
# The source of the record
# --------------------------------------------------------------------------

class Row:
    def __init__(self, line_number, fields):
        self.line = line_number
        self.kind = fields.pop("kind", "accepted")
        self.key = fields.pop("key")
        self.origins = [o for o in fields.pop("from", "").split(",") if o]
        self.extra = fields.pop("extra", "")
        self.status = fields.pop("status", "")
        if fields:
            raise Refused(f"line {line_number}: unknown fields {sorted(fields)}")
        self.cells = {}
        self.number = None


def parse(source):
    """Blocks of the source, in order: ('text', lines), ('row', Row) or a directive."""
    blocks, row, skips, prose_extra, pending = [], None, [], [], None
    for index, line in enumerate(source.splitlines(), 1):
        if line.startswith("@skip "):
            match = re.match(r"@skip ([^ ]+) — (.+)$", line)
            if not match:
                raise Refused(f"line {index}: a skip line is '@skip PLACES — reason'")
            skips.append((match.group(1).split(","), match.group(2)))
            row = None
        elif line.startswith("@extra "):
            prose_extra.append(line[len("@extra "):])
            row = None
        elif line.startswith("@from "):
            pending = [o for o in line[len("@from "):].strip().split(",") if o]
            row = None
        elif line.startswith("@table "):
            blocks.append(("table", line[len("@table "):].strip()))
            row = None
        elif line.startswith("@ "):
            fields = {}
            for part in line[2:].split(" | "):
                name, _, value = part.partition("=")
                fields[name.strip()] = value.strip()
            row = Row(index, fields)
            blocks.append(("row", row))
        elif row is not None and re.match(r"^[A-Z]: ", line):
            if line[0] in row.cells:
                raise Refused(f"line {index}: cell {line[0]} twice in row {row.key}")
            if "|" in line:
                raise Refused(f"line {index}: a pipe in a cell of row {row.key}")
            row.cells[line[0]] = line[3:].strip()
        elif row is not None and not line.strip():
            row = None
        elif row is not None:
            raise Refused(f"line {index}: text inside row {row.key}")
        else:
            blocks.append(("text", line, pending, index))
            if line.strip():
                pending = None
    return blocks, skips, prose_extra


def extras(spec, where):
    """'3.9:conversion; 12:count' -> numbers, each with a reason."""
    allowed = set()
    for item in filter(None, (part.strip() for part in spec.split(";"))):
        value, _, reason = item.partition(":")
        if not reason.strip():
            raise Refused(f"{where}: the extra number {value!r} has no reason")
        allowed |= numbers(value)
    return allowed


def build(source, report_a, assessment):
    places = places_of_report_a(report_a)
    for key, value in places_of_assessment(assessment).items():
        if key in places:
            raise Refused(f"the place {key} is in both documents")
        places[key] = value
    blocks, skips, prose_extra = parse(source)

    rows = [b[1] for b in blocks if b[0] == "row"]
    keys = {}
    for row in rows:
        if row.key in keys:
            raise Refused(f"line {row.line}: the key {row.key} is used twice")
        keys[row.key] = row
    numbered = [r for r in rows if r.kind in ("accepted", "reported", "absence")]
    for count, row in enumerate(numbered, 1):
        row.number = count
    counts = {kind: sum(1 for r in rows if r.kind == kind)
              for kind in ("accepted", "reported", "absence", "refused")}
    counts["two"] = sum(1 for r in rows if r.kind == "accepted" and r.cells.get("R", "").startswith("Two readers"))
    counts["one"] = counts["accepted"] - counts["two"]
    counts["statements"] = len(numbered)
    counts["first-reported"] = min((r.number for r in rows if r.kind == "reported"), default=0)
    counts["last-reported"] = max((r.number for r in rows if r.kind == "reported"), default=0)
    counts["first-absence"] = min((r.number for r in rows if r.kind == "absence"), default=0)
    counts["last-absence"] = max((r.number for r in rows if r.kind == "absence"), default=0)

    failures = []

    def resolve(text, where):
        def swap(match):
            kind, name = match.groups()
            if kind == "s":
                if name not in keys or keys[name].number is None:
                    failures.append(f"{where}: no numbered row {name!r}")
                    return "?"
                return str(keys[name].number)
            if kind == "r":
                first, _, last = name.partition("+")
                if first not in keys or last not in keys:
                    failures.append(f"{where}: no row for the range {name!r}")
                    return "?"
                return f"{keys[first].number} to {keys[last].number}"
            if name not in counts:
                failures.append(f"{where}: no count {name!r}")
                return "?"
            if kind == "c":
                return str(counts[name])
            word = words(counts[name])
            return word.capitalize() if kind == "W" else word
        return PLACE.sub(swap, text)

    def origin_numbers(origins, where):
        allowed = set()
        for origin in origins:
            if origin not in places:
                failures.append(f"{where}: no place {origin!r} in report A or in the assessment")
                continue
            allowed |= numbers(places[origin])
        return allowed

    # Rows: numbers against the places named
    record_numbers = set()
    for row in rows:
        where = f"row {row.key} (line {row.line})"
        need = {"accepted": "SCR", "reported": "SCR", "absence": "SR", "refused": "SCR"}[row.kind]
        for cell in need:
            if not row.cells.get(cell):
                failures.append(f"{where}: cell {cell} is missing")
        if set(row.cells) - set(need):
            failures.append(f"{where}: cells {sorted(set(row.cells) - set(need))} do not belong to a row of kind {row.kind}")
        if row.kind == "accepted" and not row.status:
            failures.append(f"{where}: no status")
        allowed = origin_numbers(row.origins, where) | extras(row.extra, where)
        text = " ".join(row.cells.get(c, "") for c in need)
        strangers = said(text) - allowed
        if strangers:
            failures.append(f"{where}: numbers not in {','.join(row.origins) or 'any place'}: "
                            + ", ".join(format(n, "f") for n in sorted(strangers)))
        record_numbers |= said(text)
        if "http://" in text or "https://" in text or "www." in text:
            failures.append(f"{where}: a web link")

    # Prose: numbers against the rows, or against the places a line names
    allowed_prose = record_numbers | extras("; ".join(prose_extra), "an @extra line")
    for block in blocks:
        if block[0] != "text":
            continue
        _, line, origins, index = block
        if "http://" in line or "https://" in line or "www." in line:
            failures.append(f"line {index}: a web link")
        allowed = allowed_prose | (origin_numbers(origins, f"line {index}") if origins else set())
        strangers = said(line) - allowed
        if strangers:
            failures.append(f"line {index}: numbers that no row holds: "
                            + ", ".join(format(n, "f") for n in sorted(strangers)) + f" — {line[:90]!r}")

    # Coverage
    carried = set()
    for row in rows:
        carried |= set(row.origins)
    for block in blocks:
        if block[0] == "text" and block[2]:
            carried |= set(block[2])
    set_aside = {}
    for origins, reason in skips:
        for origin in origins:
            if origin not in places:
                failures.append(f"a skip line names {origin!r}, which is no place")
            set_aside[origin] = reason
    wanted = ([f"fig:{n}" for n in range(1, 73)] + [f"flag:{c}" for c in "ABCDEFGHIJ"]
              + [f"tab:D{n}" for n in range(1, 9)] + [f"J{n}" for n in range(1, 13)]
              + [f"find:{n}" for n in range(1, 11)]
              + [f"B{n}" for n in range(1, 26)] + [f"C{n}" for n in range(1, 24)]
              + [f"D{n}" for n in range(1, 46)] + [f"X{n}" for n in range(1, 35)]
              + [f"X′{n}" for n in range(1, 7)]
              + [f"cor:{n}" for n in range(1, 21)] + [f"abs:{n}" for n in range(1, 7)])
    for origin in wanted:
        if origin not in places:
            failures.append(f"{origin} is not in the documents read")
        elif origin not in carried and origin not in set_aside:
            failures.append(f"{origin} is neither carried by a row nor set aside")
        elif origin in carried and origin in set_aside:
            failures.append(f"{origin} is both carried and set aside")
    for number in range(1, 7):
        holders = [r for r in rows if r.kind == "absence" and f"abs:{number}" in r.origins]
        if len(holders) != 1:
            failures.append(f"abs:{number} is held by {len(holders)} rows of absence")

    # The text
    status_rows = {key: [] for key, _ in STATUS}
    for row in rows:
        if row.kind != "accepted":
            continue
        for part in filter(None, (p.strip() for p in row.status.split(";"))):
            name, _, qualifier = part.partition(":")
            if name not in status_rows:
                failures.append(f"row {row.key}: unknown status {name!r}")
                continue
            status_rows[name].append((row.number, qualifier.strip()))

    out = []
    for block in blocks:
        if block[0] == "text":
            out.append(resolve(block[1], f"line {block[3]}"))
        elif block[0] == "table" and block[1] == "status":
            out.append("| Status | Statements |")
            out.append("|---|---|")
            for name, title in STATUS:
                entries = status_rows[name]
                if not entries:
                    continue
                plain = spans([n for n, q in entries if not q])
                qualified = [f"{n} for {q}" for n, q in sorted(entries) if q]
                out.append(f"| {title} | {'; '.join(filter(None, [plain] + qualified))} |")
        elif block[0] == "table":
            failures.append(f"unknown table {block[1]!r}")
        else:
            row = block[1]
            where = f"row {row.key}"
            cells = {k: resolve(v, where) for k, v in row.cells.items()}
            if row.kind in ("accepted", "reported"):
                out.append(f"| {row.number} | {cells.get('S', '')} | {cells.get('C', '')} | {cells.get('R', '')} |")
            elif row.kind == "absence":
                out.append(f"| {row.number} | {cells.get('S', '')} | {cells.get('R', '')} |")
            else:
                out.append(f"| {cells.get('S', '')} | {cells.get('C', '')} | {cells.get('R', '')} |")
    spaced = []
    for line in out:
        if spaced and spaced[-1].startswith("|") and line.strip() and not line.startswith("|"):
            spaced.append("")
        spaced.append(line)
    text = "\n".join(spaced).rstrip("\n") + "\n"
    text = re.sub(r"\n{3,}", "\n\n", text)
    if PLACE.search(text) or "{" in text or "}" in text:
        failures.append("a brace is left in the text")
    if re.search(r"https?://|www\.", text):
        failures.append("the text holds a web link")
    return text, rows, counts, skips, failures


def trace(rows, skips):
    lines = []
    for row in rows:
        label = str(row.number) if row.number else "not accepted"
        lines.append(f"{label:>12}  {row.kind:9} {row.key:32} {', '.join(row.origins)}")
    lines.append("")
    for origins, reason in skips:
        lines.append(f"   set aside  {', '.join(origins)} — {reason}")
    return "\n".join(lines)


def main(argv):
    options = [a for a in argv if a.startswith("--")]
    plain = [a for a in argv if not a.startswith("--")]
    target = None
    for option in ("--write", "--check"):
        if option in argv:
            position = argv.index(option)
            if position + 1 >= len(argv):
                print(__doc__)
                return 2
            target = argv[position + 1]
            plain.remove(target)
    if len(plain) != 3 or set(options) - {"--write", "--check", "--trace"}:
        print(__doc__)
        return 2
    texts = []
    for path in plain:
        with open(path, encoding="utf-8") as handle:
            texts.append(handle.read())
    try:
        text, rows, counts, skips, failures = build(*texts)
    except Refused as refusal:
        print(f"REFUSED: {refusal}")
        return 1
    if "--trace" in options:
        print(trace(rows, skips))
    print(f"act001_record_build {VERSION}: {counts['accepted']} statements accepted "
          f"({counts['two']} with two readers), {counts['reported']} as reported, "
          f"{counts['absence']} findings of absence, {counts['refused']} rows not accepted; "
          f"{len(text.splitlines())} lines, {len(text.encode('utf-8'))} bytes")
    if failures:
        print(f"CHECKS: {len(failures)} failures")
        for failure in failures:
            print(f"  - {failure}")
        return 1
    print("CHECKS: every place is carried or set aside; every number is traced; "
          "no web link; every reference resolves")
    if "--write" in options:
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        print(f"WRITTEN: {target}")
    elif "--check" in options:
        with open(target, encoding="utf-8") as handle:
            if handle.read() != text:
                print(f"DIFFERS: {target} is not what the source gives")
                return 1
        print(f"SAME: {target} is what the source gives")
    else:
        print("PLAN: nothing written. --write RECORD writes the record.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

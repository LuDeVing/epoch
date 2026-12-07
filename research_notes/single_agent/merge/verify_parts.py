"""Check merge output files against the packets.

For every markdown file given (default: every file in parts/), it checks:

  1. every cited claim id exists among the kept (established or refuted) claims;
  2. whether cited ids come from the file's own packet (a warning if not);
  3. the four required headings and table (c) are present and well formed;
  4. every number written on a line that cites claim ids appears in the text of
     at least one claim cited on that line (catches invented or altered numbers);
  5. coverage: how many of the packet's claims are cited.

Run from the repo root (AGI/):

    python research_notes/single_agent/merge/verify_parts.py            # all parts
    python research_notes/single_agent/merge/verify_parts.py G1 S3      # some parts
    python research_notes/single_agent/merge/verify_parts.py --doc research_notes/single_agent/MASTER_SYNTHESIS.md

Writes `verify_report.md` next to this script and prints a summary.
The number check is a filter for a human to read, not a proof: it flags a
number when no cited claim on the same line contains it.
"""

from __future__ import annotations

import glob
import json
import os
import re
import sys

OUT = os.path.join("research_notes", "single_agent", "merge")
PACKETS = os.path.join(OUT, "packets")
PARTS = os.path.join(OUT, "parts")

ID_RE = re.compile(r"\b[A-F]\d{2}\.\d{2}-K\d+[a-z]?\b")
# A number: digits with optional thousands commas and decimals.
NUM_RE = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?")
ACTIONS = {"ADD", "CHANGE", "REMOVE", "NOT-TO-ADD", "TEST-FIRST"}
STRENGTHS = {"A", "B", "C"}
HEADINGS = ["## (a)", "## (b)", "## (c)", "## (d)"]


def load_claims() -> tuple[dict, dict]:
    claims: dict[str, dict] = {}
    by_group: dict[str, set] = {}
    for path in glob.glob(os.path.join(PACKETS, "*.jsonl")):
        chunk = os.path.splitext(os.path.basename(path))[0]
        for line in open(path, encoding="utf-8"):
            d = json.loads(line)
            d["chunk"] = chunk
            claims[d["id"]] = d
            by_group.setdefault(d["group"], set()).add(d["id"])
            by_group.setdefault(chunk, set()).add(d["id"])
    return claims, by_group


def norm_num(s: str) -> str:
    s = s.replace(",", "").rstrip(".")
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.lstrip("0") or "0"


def numbers_in(text: str) -> set[str]:
    return {norm_num(m.group(0)) for m in NUM_RE.finditer(text)}


def strip_noise(line: str) -> str:
    """Remove things that hold digits but are not evidence numbers."""
    line = ID_RE.sub(" ", line)
    line = re.sub(r"\bSC\d+\b", " ", line)                      # candidate rows
    line = re.sub(r"\b[GSO]\d{1,2}\b", " ", line)               # schema elements
    line = re.sub(r"\b[A-F]\d{2}(?:\.\d{2})?\b", " ", line)     # field codes
    line = re.sub(r"\b[\w]+-C\d+\b", " ", line)                 # change row ids
    line = re.sub(r"\b[A-Z]\d{1,2}\.", " ", line)               # finding labels A1.
    line = re.sub(r"\bsection \d+[a-z]?\b", " ", line, flags=re.I)
    line = re.sub(r"\b(?:19|20)\d{2}\b", " ", line)             # years
    return line


def check_file(path: str, claims: dict, by_group: dict) -> dict:
    name = os.path.splitext(os.path.basename(path))[0]
    text = open(path, encoding="utf-8").read()
    lines = text.splitlines()
    cited = ID_RE.findall(text)
    cited_set = set(cited)
    unknown = sorted(i for i in cited_set if i not in claims)
    own = by_group.get(name, set())
    foreign = sorted(i for i in cited_set if i in claims and own and i not in own)

    missing_headings = [h for h in HEADINGS if h not in text]

    # ---- table (c) -------------------------------------------------------
    rows, bad_rows = [], []
    in_c = False
    for ln in lines:
        if ln.startswith("## "):
            in_c = ln.startswith("## (c)")
            continue
        if not in_c or not ln.strip().startswith("|"):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) < 2 or set(cells[0]) <= set("-: ") or cells[0] == "#":
            continue
        row = {"id": cells[0], "cells": cells, "line": ln}
        problems = []
        if len(cells) != 10:
            problems.append(f"{len(cells)} cells, expected 10")
        action = cells[1].strip("`* ") if len(cells) > 1 else ""
        if action not in ACTIONS:
            problems.append(f"action '{action}'")
        strength = cells[5].strip("`* ") if len(cells) > 5 else ""
        if len(cells) == 10 and strength not in STRENGTHS:
            problems.append(f"strength '{strength}'")
        if not ID_RE.search(ln):
            problems.append("no claim id")
        row["action"], row["strength"] = action, strength
        rows.append(row)
        if problems:
            bad_rows.append((cells[0], "; ".join(problems)))

    # ---- number check ----------------------------------------------------
    flagged = []
    checked = 0
    for n, ln in enumerate(lines, 1):
        ids = [i for i in ID_RE.findall(ln) if i in claims]
        if not ids:
            continue
        source = " ".join(claims[i]["claim"] + " " + str(claims[i].get("agent_test") or "") for i in ids)
        have = numbers_in(source)
        for num in sorted(numbers_in(strip_noise(ln))):
            try:
                val = float(num)
            except ValueError:
                continue
            if val <= 12 and float(val).is_integer():
                continue  # small counts: "2 sources", "3 to 5 attempts"
            checked += 1
            if num not in have:
                flagged.append((n, num, ln.strip()[:200]))

    return {
        "name": name,
        "path": path,
        "words": len(text.split()),
        "cited": len(cited_set),
        "packet": len(own),
        "covered": len(cited_set & own) if own else None,
        "unknown": unknown,
        "foreign": foreign,
        "missing_headings": missing_headings,
        "rows": rows,
        "bad_rows": bad_rows,
        "numbers_checked": checked,
        "flagged": flagged,
    }


def main() -> None:
    args = sys.argv[1:]
    claims, by_group = load_claims()
    if "--doc" in args:
        paths = [a for a in args if a != "--doc"]
        doc_mode = True
    else:
        doc_mode = False
        if args:
            paths = [os.path.join(PARTS, a + ".md") for a in args]
        else:
            paths = sorted(glob.glob(os.path.join(PARTS, "*.md")))
    results = [check_file(p, claims, by_group) for p in paths if os.path.exists(p)]
    missing = [p for p in paths if not os.path.exists(p)]

    out = ["# Verification report", "", f"Kept claims loaded: {len(claims)}.", ""]
    out += [
        "| File | Words | Ids cited | Packet | Packet cited | Unknown ids | Ids from other packets | Change rows | Bad rows | Numbers checked | Numbers flagged |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in results:
        cov = "-" if r["covered"] is None else f"{r['covered']} ({100 * r['covered'] // max(1, r['packet'])}%)"
        out.append(
            f"| {r['name']} | {r['words']} | {r['cited']} | {r['packet'] or '-'} | {cov} | {len(r['unknown'])} | "
            f"{len(r['foreign'])} | {len(r['rows'])} | {len(r['bad_rows'])} | {r['numbers_checked']} | {len(r['flagged'])} |"
        )
    for r in results:
        if not (r["unknown"] or r["bad_rows"] or r["flagged"] or (r["missing_headings"] and not doc_mode) or r["foreign"]):
            continue
        out += ["", f"## {r['name']}", ""]
        if r["missing_headings"] and not doc_mode:
            out.append(f"- Missing headings: {', '.join(r['missing_headings'])}")
        if r["unknown"]:
            out.append(f"- **Unknown ids (not an established or refuted claim):** {', '.join(r['unknown'])}")
        if r["foreign"]:
            out.append(f"- Ids from other packets ({len(r['foreign'])}): {', '.join(r['foreign'][:40])}")
        for rid, why in r["bad_rows"]:
            out.append(f"- Bad change row {rid}: {why}")
        for n, num, ln in r["flagged"]:
            out.append(f"- Line {n}: number `{num}` not found in the cited claims. `{ln}`")
    if missing:
        out += ["", "## Missing files", ""] + [f"- {p}" for p in missing]

    report = os.path.join(OUT, "verify_report_doc.md" if doc_mode else "verify_report.md")
    with open(report, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(out) + "\n")

    for r in results:
        print(
            f"{r['name']:16s} words={r['words']:5d} ids={r['cited']:4d} packet={r['packet']:4d} "
            f"unknown={len(r['unknown']):2d} foreign={len(r['foreign']):3d} rows={len(r['rows']):2d} "
            f"badrows={len(r['bad_rows']):2d} nums={r['numbers_checked']:4d} flagged={len(r['flagged']):3d}"
        )
    for p in missing:
        print("MISSING", p)
    print("report:", report)


if __name__ == "__main__":
    main()

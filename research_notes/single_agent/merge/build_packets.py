"""Build merge packets from the thinking-sciences claims.

Collects every claim whose status starts with "established" or "refuted",
groups it by the FIRST schema part named in its `schema_part` field, and
writes one packet per group (large groups are split into chunks).

Run from the repo root (AGI/):

    python research_notes/single_agent/merge/build_packets.py

Outputs (all under research_notes/single_agent/merge/):
    packets/<part>.jsonl            one file per group, or
    packets/<part>_NN.jsonl         chunks when a group is larger than CHUNK_MAX
    counts.md                       counts per group, per status, per field
    packets/_index.json             machine-readable index (group -> files, ids)

Normalisation of `schema_part` (first part wins):
    S0..S9            -> that state
    G1..G12           -> that guardrail
    O1..O8            -> that operator (SCHEMA.md v0.2 has O1-O8)
    memory...         -> memory
    none...           -> none
    section 5         -> memory        section 6 / logging -> logging
    G#, G, G-xxx, O#, O, O-xxx, S#, G13+, O9+, anything else -> the "general" family

The "general" family turned out to hold about 1,400 claims, because many tags are
free text such as "G (calibration)" or "O-verify". It is therefore split by kind
into general_G, general_O, general_S and general_other (see general_kind), and its
claims are sorted by a rough topic so that like claims share a chunk.
"""

from __future__ import annotations

import collections
import glob
import json
import os
import re
import sys

ROOT = os.path.join("research_notes", "thinking_sciences")
OUT = os.path.join("research_notes", "single_agent", "merge")
PACKETS = os.path.join(OUT, "packets")
CHUNK_MAX = 150

KEEP_PREFIXES = ("established", "refuted")

# Order in which groups are merged and listed.
GROUP_ORDER = (
    [f"G{i}" for i in range(1, 13)]
    + [f"S{i}" for i in range(0, 10)]
    + [f"O{i}" for i in range(1, 9)]
    + ["memory", "logging", "general_G", "general_O", "general_S", "general_other", "none"]
)
GENERAL_FAMILY = ("general_G", "general_O", "general_S", "general_other")

SPLIT_RE = re.compile(r"\s*(?:/|,|;|\+|&|\||->|\band\b|\bor\b)\s*", re.IGNORECASE)


def first_part(raw: str) -> str:
    """Return the first part of a multi-part schema tag, trimmed."""
    raw = (raw or "").strip()
    if not raw:
        return ""
    return SPLIT_RE.split(raw, maxsplit=1)[0].strip()


def normalise(raw: str) -> str:
    """Map a raw schema_part value to one group name."""
    part = first_part(raw)
    low = part.lower()
    if not low:
        return "none"
    if low.startswith("none") or low in {"n/a", "na", "-", "null"}:
        return "none"
    if low.startswith("mem"):
        return "memory"
    if low.startswith("section 5") or low.startswith("sec 5") or low.startswith("§5"):
        return "memory"
    if (
        low.startswith("section 6")
        or low.startswith("sec 6")
        or low.startswith("§6")
        or low.startswith("log")
    ):
        return "logging"
    m = re.match(r"^([SGO])\s*(\d{1,2})(?!\d)", part, re.IGNORECASE)
    if m:
        letter, num = m.group(1).upper(), int(m.group(2))
        if letter == "S" and 0 <= num <= 9:
            return f"S{num}"
        if letter == "G" and 1 <= num <= 12:
            return f"G{num}"
        if letter == "O" and 1 <= num <= 8:
            return f"O{num}"
        return general_kind(part)  # G13+, O9+, S10+: proposed new elements
    return general_kind(part)


def general_kind(part: str) -> str:
    """Split the "general" family by what kind of element the tag names.

    general_G      unnumbered or new guardrail   (G, G#, G-budget, "G (calibration)", G13)
    general_O      unnumbered or new operator    (O, O#, O-verify, "restart operator", O9)
    general_S      unnumbered or new state       (S, S#, "S (progress monitor)")
    logging        measurement, harness, evaluation and trace tags (SCHEMA section 6)
    general_other  everything else
    """
    low = part.lower().strip()
    if re.match(r"^g(?![a-z])", low) or "guardrail" in low or low.startswith("guard"):
        return "general_G"
    if re.match(r"^o(?![a-z])", low) or "operator" in low:
        return "general_O"
    if re.match(r"^s(?![a-z])", low) or low.startswith("state"):
        return "general_S"
    if re.search(r"measure|evaluat|harness|metric|benchmark|trace|scoring|protocol|baseline", low):
        return "logging"
    return "general_other"


TOPICS = [
    ("verify", r"verif|check|test|valid|falsif|proof|audit"),
    ("calibration", r"calibrat|confiden|probab|base.?rate|uncertain|sum.to.one|trust|self.report|hedg"),
    ("budget_stop", r"budget|stop|cost|token|effort|difficult|length|brief|time|compute|depth"),
    ("context_bias", r"anchor|context|hygiene|fram|bias|sycophan|prompt|leak|distract|fixat|prim"),
    ("sample_select", r"select|vote|aggregat|sampl|divers|rank|judge|ensemble|debate|independen"),
    ("revise_search", r"revis|repair|restart|search|backtrack|reflect|refin|impasse|stuck|explor"),
    ("represent_plan", r"represent|encod|formal|decompos|plan|subgoal|analog|abstract|hypoth|model"),
    ("memory_learn", r"memory|store|retriev|lesson|learn|librar|skill|record"),
]


def topic_of(raw: str) -> str:
    """Rough topic of a free-text tag, used only to keep like claims in one chunk."""
    low = raw.lower()
    for name, pattern in TOPICS:
        if re.search(pattern, low):
            return name
    return "zz_untagged"


def field_of(path: str) -> tuple[str, str, str]:
    """Return (field code, field folder, subfield folder) from a claims path."""
    parts = os.path.normpath(path).split(os.sep)
    i = parts.index("subfields")
    field_folder = parts[i - 1]
    sub_folder = parts[i + 1]
    return field_folder.split("_", 1)[0], field_folder, sub_folder


def load_claims() -> tuple[list[dict], collections.Counter, int]:
    files = sorted(glob.glob(os.path.join(ROOT, "*", "subfields", "*", "claims.jsonl")))
    kept: list[dict] = []
    status_all: collections.Counter = collections.Counter()
    total = 0
    for path in files:
        code, field_folder, sub_folder = field_of(path)
        with open(path, encoding="utf-8") as fh:
            for line_no, line in enumerate(fh, 1):
                line = line.strip()
                if not line:
                    continue
                try:
                    d = json.loads(line)
                except json.JSONDecodeError as exc:
                    print(f"BAD JSON {path}:{line_no}: {exc}", file=sys.stderr)
                    continue
                total += 1
                status = str(d.get("status", "")).strip()
                status_all[status] += 1
                if not status.lower().startswith(KEEP_PREFIXES):
                    continue
                raw = str(d.get("schema_part", "") or "")
                agent_test = d.get("agent_test")
                if agent_test is None:
                    agent_test = d.get("agent_tests", "")
                kept.append(
                    {
                        "id": d.get("id"),
                        "claim": d.get("claim"),
                        "status": status,
                        "independent_sources": d.get("independent_sources"),
                        "agent_test": agent_test,
                        "field": code,
                        "subfield": f"{field_folder}/subfields/{sub_folder}",
                        "schema_part_raw": raw,
                        "group": normalise(raw),
                        "topic": topic_of(raw),
                    }
                )
    return kept, status_all, total


def sort_key(c: dict):
    if c["group"] in GENERAL_FAMILY or c["group"] == "logging":
        return (c["topic"], c["field"], c["subfield"], str(c["id"]))
    return ("", c["field"], c["subfield"], str(c["id"]))


def main() -> None:
    claims, status_all, total = load_claims()

    seen: collections.Counter = collections.Counter(c["id"] for c in claims)
    dup_ids = sorted(i for i, n in seen.items() if n > 1)

    groups: dict[str, list[dict]] = collections.defaultdict(list)
    for c in claims:
        groups[c["group"]].append(c)

    os.makedirs(PACKETS, exist_ok=True)
    for old in glob.glob(os.path.join(PACKETS, "*.jsonl")):
        os.remove(old)

    ordered = [g for g in GROUP_ORDER if g in groups] + sorted(
        g for g in groups if g not in GROUP_ORDER
    )

    index: dict[str, dict] = {}
    for g in ordered:
        items = sorted(groups[g], key=sort_key)
        if len(items) <= CHUNK_MAX:
            chunks = [items]
        else:
            n_chunks = -(-len(items) // CHUNK_MAX)
            size = -(-len(items) // n_chunks)
            chunks = [items[i : i + size] for i in range(0, len(items), size)]
        files = []
        for n, chunk in enumerate(chunks, 1):
            name = f"{g}.jsonl" if len(chunks) == 1 else f"{g}_{n:02d}.jsonl"
            with open(os.path.join(PACKETS, name), "w", encoding="utf-8", newline="\n") as fh:
                for c in chunk:
                    fh.write(json.dumps(c, ensure_ascii=False) + "\n")
            chars = sum(len(json.dumps(c, ensure_ascii=False)) for c in chunk)
            files.append(
                {
                    "file": name,
                    "claims": len(chunk),
                    "approx_tokens": chars // 4,
                    "first_id": chunk[0]["id"],
                    "last_id": chunk[-1]["id"],
                }
            )
        index[g] = {
            "claims": len(items),
            "established": sum(1 for c in items if c["status"].lower().startswith("established")),
            "refuted": sum(1 for c in items if c["status"].lower().startswith("refuted")),
            "fields": len({c["field"] for c in items}),
            "files": files,
        }

    with open(os.path.join(PACKETS, "_index.json"), "w", encoding="utf-8") as fh:
        json.dump(index, fh, indent=1)

    # ---- counts.md -------------------------------------------------------
    kept_status = collections.Counter(c["status"] for c in claims)
    by_field = collections.Counter(c["field"] for c in claims)
    raw_general = collections.Counter(
        c["schema_part_raw"] for g in GENERAL_FAMILY + ("logging",) for c in groups.get(g, [])
    )
    topic_general = collections.Counter(
        (g, c["topic"]) for g in GENERAL_FAMILY + ("logging",) for c in groups.get(g, [])
    )
    multi = sum(1 for c in claims if first_part(c["schema_part_raw"]) != c["schema_part_raw"].strip())

    lines = [
        "# Packet counts",
        "",
        "Built by `build_packets.py`. Source: `research_notes/thinking_sciences/*/subfields/*/claims.jsonl`.",
        "",
        f"- Claims scanned: **{total}**",
        f"- Claims kept (status starts with established or refuted): **{len(claims)}**",
        f"- Distinct raw `schema_part` values among kept claims: {len({c['schema_part_raw'] for c in claims})}",
        f"- Kept claims with a multi-part tag (filed under the first part): {multi}",
        f"- Duplicate claim ids among kept claims: {len(dup_ids)}"
        + (f" ({', '.join(dup_ids[:20])}{' ...' if len(dup_ids) > 20 else ''})" if dup_ids else ""),
        f"- Chunk limit: {CHUNK_MAX} claims per file",
        "",
        "## Kept claims by status",
        "",
        "| Status | Claims |",
        "|---|---|",
    ]
    for s, n in kept_status.most_common():
        lines.append(f"| {s} | {n} |")

    lines += [
        "",
        "## Groups",
        "",
        "| Group | Claims | Established | Refuted | Fields | Files | Approx tokens |",
        "|---|---|---|---|---|---|---|",
    ]
    for g in ordered:
        e = index[g]
        toks = sum(f["approx_tokens"] for f in e["files"])
        names = ", ".join(f"`{f['file']}` ({f['claims']})" for f in e["files"])
        lines.append(
            f"| {g} | {e['claims']} | {e['established']} | {e['refuted']} | {e['fields']} | {names} | {toks:,} |"
        )
    lines.append(
        f"| **total** | **{len(claims)}** | | | | {sum(len(e['files']) for e in index.values())} files | "
        f"{sum(f['approx_tokens'] for e in index.values() for f in e['files']):,} |"
    )

    lines += [
        "",
        "## What went into the `general` family and `logging`",
        "",
        "Tags with no specific state, guardrail or operator number (G#, G, O, O#, S#, G-budget, proposed G13+ or O9+,",
        "free text). The family is split by kind so each packet is workable:",
        "`general_G` = unnumbered or new guardrail, `general_O` = unnumbered or new operator,",
        "`general_S` = unnumbered or new state, `general_other` = the rest; `logging` = measurement, harness and",
        "evaluation tags (SCHEMA section 6). Inside each, claims are sorted by a rough topic read from the tag text,",
        "so like claims share a chunk.",
        "",
        "| Group | Topic | Claims |",
        "|---|---|---|",
        *[f"| {g} | {t} | {n} |" for (g, t), n in sorted(topic_general.items())],
        "",
        "Most common raw values:",
        "",
        "| Raw schema_part | Claims |",
        "|---|---|",
    ]
    for raw, n in raw_general.most_common(40):
        lines.append(f"| `{raw}` | {n} |")
    if len(raw_general) > 40:
        lines.append(f"| ... {len(raw_general) - 40} more distinct values | {sum(n for _, n in raw_general.most_common()[40:])} |")

    lines += ["", "## Kept claims by field", "", "| Field | Claims |", "|---|---|"]
    for f, n in sorted(by_field.items()):
        lines.append(f"| {f} | {n} |")

    lines += [
        "",
        "## All statuses seen (all claims, kept or not)",
        "",
        "| Status | Claims | Kept |",
        "|---|---|---|",
    ]
    for s, n in status_all.most_common():
        kept = "yes" if s.lower().startswith(KEEP_PREFIXES) else "no"
        lines.append(f"| {s} | {n} | {kept} |")

    with open(os.path.join(OUT, "counts.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"scanned {total}, kept {len(claims)}, groups {len(index)}, "
          f"files {sum(len(e['files']) for e in index.values())}")
    for g in ordered:
        e = index[g]
        print(f"  {g:8s} {e['claims']:5d}  files={len(e['files'])}  "
              f"tokens~{sum(f['approx_tokens'] for f in e['files']):,}")
    if dup_ids:
        print("duplicate ids:", dup_ids[:20])


if __name__ == "__main__":
    main()

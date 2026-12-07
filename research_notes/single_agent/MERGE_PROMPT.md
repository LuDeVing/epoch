# Master merge: prompt for the final synthesis

Paste everything below the line into the agent. Paths are relative to the repo root (`AGI/`).

---

You are doing the final synthesis of a large research project. Its goal is ONE LLM agent that thinks as well as possible through a code-run scaffold (a state graph, guardrails, operators, memory), not through training. If you have skills for deep research, research synthesis, or writing reports, load and use them. Work in steps and write files as you go, so nothing is lost if you are cut off.

## What exists

- `research_notes/single_agent/SCHEMA.md` is the current schema:
  - 1 Who does what
  - 2 Guardrails G1-G12
  - 3 State graph S0-S9
  - 4 Operators O1-O7, and 4b "Not to add"
  - 5 Memory
  - 6 Logging
  - 7 Open slots
  - 8 How this file changes
  - 9 Changelog

  Read it fully first.
- `research_notes/single_agent/SCHEMA_CANDIDATES.md` lists earlier candidate changes.
- `research_notes/thinking_sciences/`:
  - It has 62 fields (A01-F03). Each field folder has `SUBFIELDS.md` (index), and some have an older `SYNTHESIS.md`.
  - There are 624 subfolders in `<field>/subfields/NN_slug/`. Each holds:
    - `claims.jsonl`, one JSON per line. Fields: `id` (like `A12.09-K01`), `claim`, `status` (established, single-source, contested, refuted, ...), `schema_part` (S0-S9, G1-G12, O1-O7, memory, none), `independent_sources`, `agent_test`.
    - `DEEP.md`, with 11 sections. Section 7 is "What our agent should take", section 8 is tests, section 9 is "What does not transfer". The last section, "Source audit", lists claims whose wording was corrected after sources were re-opened. The corrected wording is already in claims.jsonl.
    - `UNKNOWNS.md`, which lists test candidates.
  - `00_TEST_BACKLOG.md` holds all untested ideas (8,194).
- Scale:
  - 17,498 claims in all, 5,036 established. Established claims are about 1.2M tokens.
  - Do not try to read everything at once.

## Method

1. **Build packets with code, not by reading.** Write a Python script (`research_notes/single_agent/merge/build_packets.py`). It collects every claim with status starting "established" or "refuted", grouped by the first `schema_part`. Normalise variants: "G#", "G" and "O" go to a "general" group, and multi-part tags go to the first part. It writes one file per group to `research_notes/single_agent/merge/packets/<part>.jsonl`, with id, claim, status, independent_sources, agent_test and field. It also writes a `counts.md`. The large groups ("none" about 600, "memory" about 400) can be split into chunks of at most about 150 claims.
2. **Merge one part at a time.** For each group, read its packet and the current SCHEMA.md section for that part. Open DEEP.md section 7 only for subfields whose claims conflict or look schema-changing. Write `research_notes/single_agent/merge/parts/<part>.md` with:
   - (a) What the evidence says, as grouped findings with claim ids. Merge duplicates and keep the strongest numbers.
   - (b) Conflicts, with ids on both sides and which side has more independent sources.
   - (c) Proposed changes to that schema part: add, change, remove, or move to "Not to add". Each gives its claim ids and the equal-token test that must pass before it goes in.
   - (d) What stays as is.
3. **Handle the "none" group.** These claims were not tied to a schema part. Skim them for anything that should be a new part, a new guardrail, or a "do not do" entry. Write `parts/none.md`.
4. **Write the final doc.** Write `research_notes/single_agent/MASTER_SYNTHESIS.md`:
   - A one-page summary.
   - Then, per schema part, the decided changes, ranked by evidence strength.
   - A combined "Not to add" list.
   - The top 30 tests to run first, chosen from the parts' proposed tests and from `00_TEST_BACKLOG.md`.
   - A list of open conflicts.
5. **Do not edit SCHEMA.md yet.** Write the proposed new version as `research_notes/single_agent/SCHEMA_v2_PROPOSED.md` with a changelog entry. The owner will review it before tests.

## Rules

- **Basis:** use established claims only. Single-source and contested claims can appear only as "test first", never as decided changes.
- **Sources:** every statement in the output cites claim ids. Never invent a source, number or study. If something is not in the claims, say "not in the research".
- **Equal-token rule:** a scaffold step must beat best-of-N or plain sampling at equal tokens before it is added. The research repeatedly found that extra steps help only weaker models or only without matched compute. Where a claim does not say tokens were matched, mark it "not compute-matched".
- **Disagreements:** prefer the newer and larger studies, and studies with frontier models (2025-2026), when sources disagree. Say so explicitly.
- **Style:** plain short sentences, no jargon without a one-line meaning, tables where they help.
- **Progress:** after each part, append a line to `research_notes/single_agent/merge/PROGRESS.md` (part, claims read, changes proposed). If you are restarted, read PROGRESS.md and continue from the next part.

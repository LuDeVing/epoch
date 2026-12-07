# Instructions for merging one schema part

You are merging research claims into one part of a design document. Follow this file exactly. All paths are relative
to the repo root (`AGI/`).

## The project in four lines

- Goal: ONE LLM agent that thinks as well as possible through a code-run scaffold (a state graph, guardrails,
  operators, memory). No training. A program decides every transition; the model only fills slots.
- The current design is `research_notes/single_agent/SCHEMA.md` (version 0.2). It has guardrails G1-G12, states
  S0-S9, operators O1-O8, a "Not to add" list (section 4b), memory (section 5), logging (section 6).
- A large literature review produced 17,498 claims. The 5,054 that are established or refuted were sorted into
  packets, one per schema part.
- Your job: read ONE packet (or one chunk of a packet) and write ONE markdown file that says what this evidence
  means for that part of the schema.

## Inputs

1. **Your packet file(s)**, under `research_notes/single_agent/merge/packets/`. One JSON object per line:
   - `id`: claim id, like `A12.09-K01`. This is the only thing you may cite.
   - `claim`: the finding, with its numbers. Already corrected by a source audit. Trust this wording.
   - `status`: starts with `established` (two or more independent sources agree) or `refuted` (the idea stated in
     the claim was tested and found false; read the claim text to see what exactly was refuted).
   - `independent_sources`: how many independent sources back it.
   - `agent_test`: the test the researchers proposed for our agent.
   - `field`, `subfield`: where the claim comes from. `subfield` is a folder under
     `research_notes/thinking_sciences/`.
   - `schema_part_raw`: the original tag. It may name other parts too, or carry a free-text note.
   - **Read every line of the packet.** Lines are long. If a read is cut off, continue with offset and limit until
     you have read the last line. Count the claims you read; it must equal the number of lines.
2. **`research_notes/single_agent/SCHEMA.md`**. Read it fully first. Know exactly what your part says today.
3. **`DEEP.md` section 7, only when needed.** For a subfield whose claims conflict with each other or with the
   schema, or that look schema-changing, open
   `research_notes/thinking_sciences/<subfield>/DEEP.md` and read only section 7 ("What our agent should take";
   find it with a search for `^## 7`) and, if useful, section 9 ("What does not transfer"). Open at most 6 DEEP.md
   files. Do not read whole DEEP.md files.
4. **`research_notes/single_agent/SCHEMA_CANDIDATES.md`, by search only.** It lists earlier candidate changes
   (rows SC01, SC02, ...). Do not read it whole (it is large). For your top proposed changes, search it for one
   or two of your claim ids. If a row matches, give its SC number in your change row.

Do not read `claims.jsonl` files directly, other packets, or anything else. Do not search the web.

## Rules (these are strict)

1. **Basis.** Everything in your packet is established or refuted, so it may support a decided change. If you
   take anything from a DEEP.md "Test first" list, or anything marked single-source or contested, it may appear
   only with action `TEST-FIRST`, never as a decided change.
2. **Sources.** Every statement cites claim ids from your packet, in the exact form `A12.09-K01`. Never invent a
   source, a number, a study name, a model name or a year. Copy numbers exactly as the claim gives them. Do not
   round them differently, do not combine numbers from different claims into a new number, and do not compute
   new statistics. If something is not in the claims, write "not in the research".
3. **Equal-token rule.** A scaffold step must beat best-of-N or plain sampling at equal tokens before it is added
   to the agent. The research repeatedly found that extra steps help only weaker models, or only when compute was
   not matched. For every finding and every proposed change, say whether the claim states that tokens, compute or
   calls were matched. If it does not say so, write **not compute-matched**. Equal calls or equal steps are not
   equal tokens; say which one the claim reports.
4. **Disagreements.** When claims disagree, prefer the newer and larger studies, and studies on frontier or
   reasoning models (2025-2026), over older or smaller ones. Say explicitly that you applied this rule and which
   side it favoured. Also report which side has more independent sources. If the rule does not settle it, call
   the conflict open.
5. **One study, one source.** The same study often appears in several claims. When you merge duplicates, keep the
   strongest numbers, cite all the ids, and count the study once. Say "same result" where you see it.
6. **Evidence type.** Label each finding with what it rests on, using only these codes:
   `H` humans, `OL` older LLMs (2023-2024, or non-reasoning models), `FM` frontier or reasoning models
   (2025-2026), `SIM` simulation or closed toy setting, `TH` theory or system design fact with no experiment.
   Use only what the claim text says. If the claim does not name the model or year, write `LLM (era not stated)`.
7. **Schema rule to respect.** SCHEMA.md section 8 says a new element enters marked [S] or [D] with its
   equal-token test, and that guardrails change only on our own measured evidence. So every proposal you make is a
   proposal with a test attached, not a final edit. Do not edit SCHEMA.md.
8. **Style.** Plain short sentences. No jargon without a one-line meaning. Tables where they help. No filler, no
   praise, no restating these instructions.
9. **Honesty about the packet.** Many claims will have no bearing on your part, or will be about humans only.
   Say so. A short honest part file is better than a long padded one. Do not force a change out of weak
   evidence. "No change" is a valid result.

## Output file

Write exactly one file per part, at the path you were given (normally
`research_notes/single_agent/merge/parts/<part>.md`). Use exactly these headings and table columns, because code
reads them afterwards.

```markdown
# Part <part>: <short name>

Packet: `<file names>`. Claims read: <N> (<n established>, <n refuted>). Fields covered: <count>.
Current schema text for this part, in one or two sentences: <...>

## (a) What the evidence says

### A1. <finding as one plain sentence>
- Evidence: <the strongest numbers, copied exactly> (ids). <more> (ids).
- Type: <H / OL / FM / SIM / TH>. Compute: <matched: tokens|calls|steps> or not compute-matched.
- Bearing on the schema: <supports current text / goes beyond it / goes against it>.

### A2. ...
(6 to 14 findings. Merge duplicates. Order by strength of evidence, strongest first.)

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|

(Write "No conflicts found in this packet." if there are none. "Resolved as" is a short verdict or the word "open".)

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|

## (d) What stays as is

- <element or sentence of the current schema that the evidence confirms> (ids).

## Notes

- Claims in packet: <N>. Claims cited in this file: <M>.
- Subfield DEEP.md files opened: <list, or none>.
- <any caveat the owner must know: thin evidence, one lab, human-only, numbers that look fragile>
```

### Columns of table (c)

- **#**: `<part>-C1`, `<part>-C2`, ... (for a chunk file use the chunk name, like `memory_02-C1`).
- **Action**: one of `ADD` (new text or new element), `CHANGE` (reword or re-mark existing text), `REMOVE`,
  `NOT-TO-ADD` (goes to the section 4b list), `TEST-FIRST` (rests on something not established).
- **Target**: the schema element it touches, like `G4`, `S3 open mode`, `section 5 lessons`, `4b`, or
  `new guardrail`, `new operator`, `new state`.
- **Proposed wording**: one or two plain sentences, written as they would appear in the schema.
- **Claim ids**: the ids that back it, separated by commas.
- **Strength**: `A`, `B` or `C`, by this rule and no other:
  - `A`: three or more established claims from two or more fields, including at least one LLM result with
    matched compute (tokens, calls or steps).
  - `B`: two or more established claims with LLM evidence, but not compute-matched or only older models.
  - `C`: human-only or theory-only evidence, or a single established claim.
- **Evidence type**: the codes from rule 6.
- **Compute**: `matched (tokens)`, `matched (calls)`, `matched (steps)` or `not compute-matched`.
- **Equal-token test that must pass**: one or two sentences. Name the arms, say that tokens are equal, name the
  baseline (plain sampling or best-of-N), and say what result keeps the change. Reuse the claim's `agent_test`
  where it fits.
- **SC row**: the matching `SCHEMA_CANDIDATES.md` row number, or `-`.

Inside table cells do not use the `|` character and do not break lines.

### Length

- A part with more than 80 claims: 1,600 to 2,600 words.
- A part with 30 to 80 claims: 900 to 1,600 words.
- A part with fewer than 30 claims: 400 to 900 words.

Fewer, well-backed proposals beat many thin ones. A typical part has 3 to 10 rows in table (c).

## Before you finish

1. Re-open your file and check five of your cited numbers against the packet text. Fix any mismatch.
2. Check that every id you cite is in your packet.
3. Do not write to any other file. Do not touch `PROGRESS.md`; the coordinator does that.

## Your final reply

Reply in under 120 words, in this form:

```
part: <part>
file: <path>
claims read: <N>
claims cited: <M>
changes proposed: <count> (ADD x, CHANGE x, REMOVE x, NOT-TO-ADD x, TEST-FIRST x)
conflicts: <count>
strongest change: <one sentence>
problems: <anything that went wrong, or none>
```

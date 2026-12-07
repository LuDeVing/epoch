# Five domains of study: what we don't know and should test
*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding
| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| F02.08-U1 | Does a code executor beat written CoT at equal tokens, and on which item types? | Item-type gate: arithmetic, table, counting items go to executor | O, S0 gate | K02; b06, d03; single-source on token match (Codex-era models) | 150 items: 50 large-number arithmetic, 50 table QA, 50 non-computational. Arms: CoT, executor, CoT plus vote. Metric: accuracy by type | Executor >= +5 points on a type with 95% CI above 0, no loss on others | High |
| F02.08-U2 | Which external signal makes revision beat one more sample? | Per-signal revise rule (interpreter, tests, retrieval) | G2, O | K05, K15; d01, d02 (not call-matched; contested) | Items with and without checkers. Arms: +1 SC sample, revise with signal, same-model revise. Metric: accuracy; right-to-wrong rate | Revise-with-signal beats +1 SC by >= 3 points on that signal type | High |
| F02.08-U3 | Does a verified solver/skill store help a text agent on held-out items? | Memory write rule: store only verified solver code | memory | K04; Voyager (Minecraft), Dynamic Cheatsheet (n=30, no CIs); contested | Streams of 30+ related items in 4 classes. Arms: no memory, instructions-only control, verified store, add-all store. Metric: held-out accuracy | Verified store beats instructions-only control by >= 5 points on >= 2 classes and add-all is worse than verified | High |
| F02.08-U4 | Do wrong stored traces spread to similar items? | Hard rule: no unverified item enters memory; delete on failed reuse | memory | K16; d09 (single-source, in-distribution only) | Store seeded with 20% wrong traces; test on changed variants. Metric: copy rate, accuracy | Wrong traces cut variant accuracy >= 5 points vs clean store | Med |
| F02.08-U5 | Does probe-before-commit beat equal-token sampling on search-like items? | Probe operator at impasse (3 scored partials, then commit) | O (probe), S search | K14, K18; d17 (single-source, many more calls, no embodied test) | Game-of-24-style and small planning items. Arms: CoT, 3 SC samples, probe-and-score. Metric: accuracy | Probe beats SC by >= 5 points on search items, no loss elsewhere | Med |
| F02.08-U6 | Does an external-rule tool gate beat always-call and never-call? | Rule-based tool-or-think gate on item features | O | K10, K17; d14-d16 (trained or open-weights gates only; contested) | Mixed items with controlled need and varied tool reliability. Arms: always, never, prompt gate, rule gate. Metric: accuracy and calls | Rule gate within 1 point of always-call with >= 30% fewer calls | Med |
| F02.08-U7 | Which scaffold resource matters most when removed? | Pruned scaffold; resource ranking | scaffold design | K19; d18 (single-source; 2-3 point gaps are noise) | 50-item fixed set; remove one of executor, checker, memory, trace, probe; 3 seeds | A part whose removal costs >= 3 points over 3 seeds is kept; parts costing < 1 point are dropped | High |
| F02.08-U8 | Can we skip the written trace on some item types without loss? | Trace gate by item type | S reasoning, G10, G11 | K01, K07; b04, b13 (2023-era models) | Corrupt or truncate traces; compare to no-trace arm at equal tokens by item type | No-trace arm within 1 point on knowledge items and saves tokens | Med |
| F02.08-U9 | Do older results hold on current reasoning models (self-revision, debate, CoT gain)? | Confirm or relax G2, G9, G11 | G | K05, K06; Huang, Wang, Sprague (GPT-3.5/4 era; older models only) | Re-run U2 and debate vs SC on current models | Results flip by >= 3 points on current models | Med |
| F02.08-U10 | Does draft-first-then-retrieve ordering help? | Draft-then-retrieve state order | S order | K08; Kosmyna brain-first (human-only, n=18, preprint) | Retrieval items. Arms: retrieve first, draft first then retrieve. Metric: accuracy, anchoring errors | Draft-first >= +3 points | Low |
| F02.08-U11 | Do coupling tags on stored notes (available, trusted, reliability measured) improve use of notes? | Check tag on every stored note; untagged notes treated as hints | memory | Clark and Chalmers, Heersmink (theory only) | Store with tagged vs untagged notes, some stale. Metric: accuracy on stale-note items | Tagged beats untagged by >= 3 points | Low |
| F02.08-U12 | Does a verify-against-raw-data step stop fluent wrong answers outside the AI frontier? | Raw-data check by code on table and data items | G | K12; Dell'Acqua N=758 (human users, GPT-4, 2023; human-only) | Data items where the fluent answer is wrong. Arms: plain, plus raw-data check by code. Metric: correctness | Check arm >= +5 points on those items, no loss inside | Med |

## Open questions we cannot test on our bench yet
- Sutton's taxonomy as a design checklist: no outcome measure for "covering a domain". Needs an agreed mapping of scaffold resources to domains, then ablations (U7).
- Embodied skill and Tetris-style real-time epistemic action: no LLM benchmark. Needs an interactive environment with cheap reversible probes.
- Honest active-memory vs RAG vs MemGPT comparison: needs a public long-context benchmark and our own run of all three.
- Human offloading harm (Bastani, Kosmyna): needs human participants. Only relevant if the product reaches users.
- Riedl and Weidmann synergy: primary paper not located.
- Sparrow per-study Camerer numbers: Nature page blocked; needs access.
- Trained or probe-based tool gating: needs open weights.

## Order to run
1. F02.08-U1 (executor vs written CoT, token-matched): biggest expected gain, cheap, decides the item-type gate.
2. F02.08-U2 (signal-gated revision vs one more sample): settles G2 per signal and prevents harm from blind revision.
3. F02.08-U7 (single-resource ablation): ranks every scaffold part so later tests spend tokens where they matter.

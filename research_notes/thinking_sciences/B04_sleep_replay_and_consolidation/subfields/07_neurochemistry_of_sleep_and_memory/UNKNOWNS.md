# Neurochemistry of sleep and memory: what we don't know and should test
*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding
| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| B04.07-U1 | Does an offline pre-computation pass beat the same tokens spent at test time? | Offline "consolidate" state between tasks, gated by reuse | S0 gate, new offline S-state | K11, K12; c01, d01, d02; single-source, synthetic splits | Plain vs offline-then-answer at equal total tokens; 3+ queries per shared context; accuracy and cost per query | Gain >= 3 points at equal total tokens over 5 queries and not worse on single-query items | High |
| B04.07-U2 | Where does the offline pass stop paying (budget crossover)? | A rule: use offline pass only below budget X | S0 gate | K12; d01 (SWE-Features only) | Sweep test budget low/med/high with and without offline pass | Crossover found and stable across 2 item sets; rule beats always-on | Med |
| B04.07-U3 | Does explicit overwrite of superseded facts fix proactive interference? | Code-kept state table with superseded marks | memory | K27; d10 (problem established; fix untested) | PI-LLM style stream, 3 to 400 updates; plain list vs state table; latest-value accuracy | +10 points at 100+ updates, no loss at <10 updates | High |
| B04.07-U4 | Does blocking new input during review help (low-ACh analog)? | Consolidate mode that rejects new input | S (offline state) | K01; a08 human-only, N=11; c18 spiking model | Review with new input interleaved vs blocked; recall of old facts and handling of new facts | Old-fact recall +3 points, no loss on new facts | Med |
| B04.07-U5 | Does a tag set at first read beat recency for review order? | Importance tag at first read; tag-ordered review | memory, S9 | K08, K26; d05, d04 contested, single groups; c06 | Recency vs tag-order vs random under a fixed review budget; LoCoMo-like items | Tag order beats recency by >= 2 points on 2 item sets | High |
| B04.07-U6 | Is revising importance after use better than a fixed tag? | Update tag on reuse (non-decreasing, gated) | memory | K26; d04 (+1.50 Rec@5, one group) | Fixed vs revised tag; repeated queries on a shared store | Revised beats fixed by >= 1 point in 8 of 10 folds | Low |
| B04.07-U7 | Does a forgetting gate (decay while working, frozen in review) help? | Decay flag by state | memory | K09, K13; b06 fly, b23 toy, d11 gain gone at depth 30 | Always-decay vs never-decay vs gated on update streams; current-fact accuracy | Gated beats both by >= 3 points | Med |
| B04.07-U8 | Do more review passes plateau, as more SWS did? | Cap on review passes | O (iterate) | K05, K14; c08 (trained model), a06 | N = 1, 2, 4 passes at equal tokens; accuracy by difficulty | N=4 not better than N=2 (then cap at 2); or clearly better (then allow) | Med |
| B04.07-U9 | Is write-time processing worth anything over raw storage plus good retrieval? | Drop or keep write-time summaries | memory | K25; d03 (3 to 8 points) vs d13 (F1 56.1 vs 53.3) | Raw chunks vs summary vs structured; same retriever; accuracy | Write step adds >= 3 points over raw at equal tokens, else drop | High |
| B04.07-U10 | Does a verbatim keep-list for dates and numbers in summaries help? | Prompt rule in memory summaries | memory | K16; c09 (+0.314, one group) | Summary with vs without keep-list; temporal and numeric questions | >= 5 points on temporal/numeric items, no loss elsewhere | High |
| B04.07-U11 | Does one summarising operator help fact items and hurt pattern items (zolpidem trade-off analog)? | Class-dependent choice of offline operator | O, S0 | K06; a07, b12 (nap, small N, human only) | One summary step across fact and pattern classes; per-class accuracy | Opposite-sign effects (> 3 points each) across classes | Med |
| B04.07-U12 | Does stress or distressing text before review degrade later recall? | Hygiene rule: neutralise distressing text before offline step | S1 input hygiene | K28; c10, c11, d09 (choices degrade; no recall test) | Neutral vs anxiety-laden context before review; later recall and choice | Drop >= 3 points (d >= 0.3) in stress arm | Low |
| B04.07-U13 | Does a two-phase "tag then gated commit" to long-term notes cut bad notes? | Commit only after a check passes | G3, memory | c16, c20 (effects small, 8% fewer trials) | Direct write vs tag-then-commit with check; later note accuracy | >= 5 points fewer wrong notes, no recall loss | Low |

## Open questions we cannot test on our bench yet
- Does cueing use a separate route from spontaneous replay (K02)? Needs a larger human drug study. Our bench can only test cue-triggered re-reading as an analogy.
- Pooled effects for tiagabine, physostigmine, D-cycloserine, pramipexole (K24). Needs an independent meta-analysis and a test of Born-lab publication bias.
- Does dopamine act as a tag or through sleep in humans (K08, d14)? Needs human sleep-controlled dopamine trials.
- Does SleepGate work at LLM scale (K13)? Needs a trained KV-cache gate on a real model; outside scaffold-only scope.
- Do gated plasticity networks help at LLM scale (K18)? Needs weight-level training.
- Cortisol timing and inverted U (K10): no text analog beyond U12; needs independent human replication.
- Glutamate dependence by memory type: no analog in a frozen model.

## Order to run
1. U3 (state table for superseded facts): cheapest, a well-established problem, clean pass/fail.
2. U1 (offline pass vs test-time at equal tokens): largest expected gain and the closest AI result; also supplies the data for U2.
3. U9 (write-time processing vs raw storage): decides whether U5, U6 and U10 are worth running at all.

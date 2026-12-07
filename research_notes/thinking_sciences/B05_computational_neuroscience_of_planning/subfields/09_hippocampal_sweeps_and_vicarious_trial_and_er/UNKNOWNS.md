# Hippocampal sweeps and vicarious trial and error: what we don't know and should test
*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding
| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| B05.09-U1 | Does a token-entropy or sequence-probability trigger pick lookahead steps better than self-disagreement? | Entropy trigger as the G1 signal for step-level lookahead | G1 signal | K19, K21 (d09, c10); single-source, one small model, error flag only | Arms: entropy trigger; self-disagreement trigger; verifier-failure trigger. Items: 60 multi-step tool or planning items. Metric: pass rate | entropy arm beats disagreement by 3 points or more, 95% interval above 0 | High |
| B05.09-U2 | Does cheap always-on alternative sampling beat pure on-demand lookahead? | One short alternate per step plus signal escalation | G1 (modifies) | K08 (a14, b16); biology only, no LLM test | Arms: signal only; always-on alternate plus signal; never. Items: 60 hard items with a check. Metric: pass rate | always-on arm wins by 3 points or more | High |
| B05.09-U3 | Does a surprise trigger (unexpected observation) beat step-index replanning? | Surprise-triggered S6 re-entry | S6 trigger | K12 (a29, b26); rats only, 7 rats | Arms: replan on surprise; replan every 4 steps; never. Items: 40 tasks with a mid-run rule or transition change. Metric: recovery after change; tokens | surprise arm recovers as well with 30% fewer tokens | High |
| B05.09-U4 | Does a per-class stage state (skip when stable, re-open on change) save tokens without losing accuracy? | Stability counter per class in S0 and S9 | S0 / S9 | K02, K22 (a03, d11); trained gates only | Arms: skip after 3 passes, re-open on failure; never skip; always lookahead. Items: repeated class streams with one rule shift. Metric: tokens; accuracy before and after shift | tokens down 30% or more, accuracy loss under 1 point, recovery within 2 items after the shift | High |
| B05.09-U5 | Does planning horizon scaled by goal distance beat fixed depth? | Distance-based depth rule | depth control (S3/S6) | K06 (b10, c25); one rat study; ITP trained | Arms: h scaled by goal distance; fixed h=1; fixed h=4. Items: 50 planning items with known distance. Metric: success | adaptive beats best fixed by 3 points or more | Med |
| B05.09-U6 | Does writing the goal first and planning backward beat forward-only? | Goal-first step in S3 (links O5) | O5 / S3 | K09 (a25); one rat study, no outside replication | Arms: backward then forward; forward only. Items: obfuscated planning and puzzles with a goal state. Metric: pass rate | wins by 3 points or more on obfuscated items | Med |
| B05.09-U7 | Does an early-both, later-one alternative schedule help? | Alternative count tied to class stage | S3 / S-state | K03 (d04, a02); rats, link to choice unproven | Arms: staged (2 then 1); always 2; always 1. Items: 50 items in repeated classes. Metric: pass rate; tokens | staged equals best fixed arm with 20% fewer tokens | Med |
| B05.09-U8 | Does a progress signal (steps without gain) add to a confidence-only gate? | Confidence plus progress gate | G1 / S6 | K23 (d12); RL motion planning only | Arms: confidence only; confidence plus progress; progress only. Items: 40 long-horizon tasks. Metric: pass rate | combined beats confidence-only by 3 points or more | Med |
| B05.09-U9 | Does a one-step predicted-outcome check before acting beat acting directly? | Predict-then-act check on risky actions | O / S4 | K20 (c05, d06); trained 7B-32B models | Arms: predict next state then act; act. Items: 50 tool tasks with irreversible steps. Metric: error rate; tokens | error down 15% relative with tokens up under 20% | Med |
| B05.09-U10 | Does tree search over imagined states beat best-of-N on current models? | Tree search at S6 for planning classes | O (search) | K16 (c04); LLaMA-33B, 2023, tokens not matched | Arms: MCTS over imagined states; best-of-N. Items: obfuscated Blocksworld 4 and 6 step. Metric: pass rate | search wins by 5 points or more | Med |
| B05.09-U11 | Does an early value check on each imagined branch help, and fade as a class repeats? | Early-class branch scoring | S4 | K04 (a06, a07); rat ventral striatum only | Arms: score each branch early; no scoring. Items: 40 multi-option items. Metric: pass rate | wins by 3 points or more early, gain shrinks later | Low |
| B05.09-U12 | Does a fixed planning interval or the gate win across two models, and can code set it? | Planning interval rule by class | G12 | K17, K24 (d14); optimum shifts with model | Arms: plan every 2, 4, 8 steps; always; never; signal-gated. Items: 5-10 step tasks, 2 models. Metric: pass rate; tokens | one rule beats always and never on both models | Low |

## Open questions we cannot test on our bench yet
- Whether a decodability probe can pass on any LLM. Sion 2026 failed. Unblock: an open-weight model with probe tooling.
- Whether the sweep decides the choice or only offers options (a rat question). Unblock: causal rodent studies.
- What the 2026 Nature Neuroscience goal-direction sweep paper reports (page blocked). Unblock: access to the full text.
- Whether VTE-like pausing predicts accuracy at scale in humans, and in LLM-assisted work. Unblock: a human study with response-time logs.
- Independent replication of goal-distance look-ahead and goal-first replay. Unblock: published work outside the Redish and Foster labs.
- Scores of 2025-2026 reasoning models on obfuscated planning. Unblock: run our own items on current models (partly covered by U10).

## Order to run
1. B05.09-U1 (trigger comparison): it picks the signal every other gate test uses, and the items already exist.
2. B05.09-U4 (stage state and skip): cheapest, token savings are directly measurable, and it supports G11 and G12.
3. B05.09-U3 (surprise trigger): the one VTE-specific rule not already covered by a guardrail, and it needs only a rule-shift item set.

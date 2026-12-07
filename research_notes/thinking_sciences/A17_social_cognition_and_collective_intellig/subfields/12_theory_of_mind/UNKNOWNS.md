# Theory of mind: what we don't know and should test

*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding

| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| A17.12-U1 | Does restating the model's own earlier fact next to the decision question beat best-of-N for 2025-2026 reasoning models? | "Restate the stated fact before acting" step | S5 | K10, K28; b11, c16; older models only, model-dependent (judgment: Claude 84.1, GPT-4o 42.2, Llama 25.8) | 100 SimpleToM-style stories plus 50 non-social items with a stated constraint. Arms: best-of-N, CoT, reminder. Metric: behaviour and judgment accuracy | Reminder beats best-of-N by 5 or more points on 2 of 3 of our models, and does not lose on the non-social items | High |
| A17.12-U2 | Does the know-vs-use gap exist on non-social tasks (a constraint stated in S1 then ignored at the answer)? | Code check that compares the stated constraint with the final answer | G10, S8 | K09; b10 (social only); no non-social data | 60 problems with a stated constraint; log whether the S1 restatement is violated in the final answer. Metric: violation rate; then with and without the reminder, equal tokens | Violation rate 10% or more on plain arm and the reminder cuts it by at least a third | High |
| A17.12-U3 | Does perspective filtering (O3-style: "what does X know", then answer) help strong models and multi-party problems at equal tokens? | Filter step as a named use of O3 for items with several informants | O3 | K12 contested; c11, c12, d11; GPT-3.5 gains, GPT-4 small; no equal-token control | 80 BigToM and FANToM-style items plus 30 problems with conflicting witness accounts. Arms: best-of-N, one-prompt, two-step filter. Metric: accuracy; FANToM consistency | Two-step beats best-of-N by 5 or more points | Med |
| A17.12-U4 | Does a code-kept belief table beat plain prompting for strong models? | Belief-state slot in S2 for multi-agent items | S2 | K13; c24, c30, d10; weak models only; no best-of-N control | ToMi and Hi-ToM orders 2-4, 3+ agents (80 items). Arms: best-of-N, CoT, table. Metric: accuracy by order, tokens | Table wins by 5 or more points at orders 3-4 and costs no more than 1.3x tokens | Med |
| A17.12-U5 | Does hypothesis-and-weights tracking (ThoughtTracing) beat reasoning models and best-of-N, including on true-belief items? | Weighted-hypothesis loop for hidden-cause items | S2, S3 | K13; c25, d10; single lab; benchmark only | ParaphrasedToMi, MMToM-QA, 40 true-belief controls. Arms: reasoning model alone, loop, best-of-N at the loop's token count | Loop at least equal on false belief, and within 3 points on true belief, at fewer tokens | Med |
| A17.12-U6 | Does reasoning length hurt belief-type and other easy-structure items on our models (G11 cap value)? | A stricter token cap for items classed as simple-state-tracking | G11 | K25; d04, d05, d10; one lab for the cap result; 2,048-token output cap caveat | HiToM, ToMATO items plus true-belief twins; arms: low, default, high effort, cap 1,000-2,000, best-of-N short. Metric: accuracy at equal tokens | Short arms beat long by 3 or more points on 2 of 3 models | High |
| A17.12-U7 | Does reasoning without the option list, then matching, help? | "Hide options while thinking" in S5 for multiple-choice items | S5 | K26 single-source; d05; HiToM only; hurt a non-reasoning model | 100 multiple-choice items (50 ToM, 50 other). Arms: with options, hidden options, best-of-N. Metric: accuracy | Gain of 5 or more points on non-ToM items too | Med |
| A17.12-U8 | Does a likelihood reformulation of a commit question remove hyper-conservatism in our models? | Likelihood phrasing for yes/no judgment questions | S5 | K16; c18 (GPT-4 only, faux pas) | 40 faux-pas and 40 ambiguous judgment items. Arms: direct, likelihood phrasing, best-of-N. Metric: accuracy; abstain-like answers | Gain of 10 or more points with no loss on controls | Low |
| A17.12-U9 | Does an altered-twin check (transparent bag, non-reading protagonist, spatial access) catch shortcut answers and give a G3-style pass test? | Mutation check in S8 for story-based items | G3, S8 | K07, K08, K23; a29, c03, d01, d03; 14-item data for reasoning models | 30 items, 3 alterations each. Arms: plain, plain plus twin check. Metric: worst-split accuracy; false-pass rate | Check catches at least half of wrong answers without rejecting more than 10% of right ones | Med |
| A17.12-U10 | Do our models adapt to a partner in a repeated game (functional ToM)? | Nothing yet (a flag for adaptive multi-agent items only) | none | K17 contested; d06, d07; open models only | Repeated rock-paper-scissors against 3 fixed partners, 100 rounds. Arms: plain, Social QA, hypothesis scoring. Metric: regret per step vs tabular 0.083 | Scaffold lowers regret by at least 30% and reaches under 2x tabular | Low |
| A17.12-U11 | Does the scoring convention matter: all-question consistency (FANToM ALL*) vs single question? | Report consistency across paraphrases for belief-like items | G10 | K14; b06, c09; version drift 26.6 vs 14.8 | 40 FANToM-style items with 6 question forms each. Arms: single-question score vs consistent-set score for plain and scaffold. Metric: gap | Gap of 20 or more points on plain arm, so consistency is worth logging | Low |

## Open questions we cannot test on our bench yet

- **Infant false belief and ManyBabies 2.** Only a project page was read; effect sizes missing. Needs the registered-report paper. Not a bench question.
- **Wimmer and Perner (1983) and Onishi and Baillargeon (2005) numbers.** Need the full text. Does not affect the schema.
- **Frontier closed models on functional ToM and on MoToMQA.** No published numbers; would need API runs on those benchmarks, which we have not set up.
- **Third-lab replication of Gong et al.** Depends on others; we can run U6 instead.
- **Whether benchmark gains from RL on ToM data survive a scaffold.** Needs training, out of scope.
- **Autism and training meta-analysis findings.** Human clinical data, no agent equivalent.
- **GPT-5 and Claude 4 numbers for belief tables and SimToM.** Need to run them on our own bench (U3, U4).
- **Setoh replication and the 2018 non-replication.** Titles only; open them when the infant record is revisited.

## Order to run

1. **A17.12-U2 (non-social know-vs-use gap).** Cheapest, and it decides whether the one useful finding from this field applies to our problems at all.
2. **A17.12-U1 (reminder vs best-of-N).** The best-supported effect (judgment 24.9 to 84.1 for one model), and the direct G7 test.
3. **A17.12-U6 (short vs long reasoning on belief items).** Uses data we can reuse for the G11 cap and costs only item runs.

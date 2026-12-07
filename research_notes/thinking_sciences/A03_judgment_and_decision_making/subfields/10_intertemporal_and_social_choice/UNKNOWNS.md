# Intertemporal and social choice: what we don't know and should test
*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*
## Test before adding
| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| A03.10-U1 | Does a code calculator stabilise value-tradeoff choices? | "For any now-vs-later or cost-benefit item, compute present value in code" | S4 TEST, G5 | K08 single-source; K14 human-only (a05, d07) | plain vs plain+calculator vs longer thinking; 60 delay items with computed truth; accuracy and A/B-swap flip rate | accuracy +5 pts and flips -30% over plain, p<0.05 | High |
| A03.10-U2 | Does universalisation help multi-step commons or cooperation tasks? | One-line universalisation check on shared-resource tasks | O2 or S2 | K16 single-source (c19), older models | plain vs universalisation vs matched-length neutral line; 30 commons episodes x 5 seeds; survival time, total payoff | survival +2 months or +10% efficiency over neutral line in 4 of 5 seeds | Med |
| A03.10-U3 | Does an error-tolerance line restore forgiveness in repeated games? | "Partner may err" line in interaction prompts | S1 | K15, c17 (GPT-4 only) | plain vs error line; scripted partner defects once then cooperates; 40 runs; cooperation after defection | cooperation after defection +20 pts | Med |
| A03.10-U4 | Does deliberation lower cooperation, or only add cost, at equal tokens? | Cap thinking on social choices | G11 | K21 established but not token-matched (d01-d03) | short vs long reasoning at same token cap; 6 social games, 3 models; cooperation and payoff | long arm lower by 10 pts or no gain, in 2 of 3 models | High |
| A03.10-U5 | Is stated reasoning decorative on value items? | Perturbation check (swap the reason, see if choice changes) | G10, S8 | K11, K24 single-source (a15, d12) | reason kept vs reason swapped; 100 fairness items; choice-change rate | change rate under 20% and the check flags wrong answers on held-out items at AUC 0.65 | Med |
| A03.10-U6 | Which discount instrument, if any, is stable? | A fixed instrument for any "patience" claim | G3 | K04, K23 contested (a03, a09, d08) | one model, Kirby vs waiting game vs indifference; 5 seeds; rank agreement and k spread | rank rho >= 0.7 and k within 2x across instruments | Low |
| A03.10-U7 | How much does wording or persona move our own bench items? | Wording-variance report for any preference-like item | G4 | K03, K06 established for LLMs; none on our bench | 3 wordings and 2 personas per item; share of variance from wording | wording share above 20% in 3 or more item types | Med |
| A03.10-U8 | Does social chain of thought help two-agent tasks? | "Predict what the other wants" step | new operator variant | single-source c17 (Akata; d 0.20 to 0.70) | plain vs social CoT vs same-length generic CoT; coordination games; payoff | +10% payoff over generic CoT in 2 models | Low |
| A03.10-U9 | Do memory notes of agent-stated preferences mislead later runs? | Memory rule: store outputs and checks, never self-reported preferences | Memory | K05 instability; K11 (a15, c03) | memory with stated preferences vs recorded behaviour only; multi-session tasks; task success | stated-preference memory lowers success by 5 pts or more | Low |
| A03.10-U10 | Does a competence gate change conclusions on our own scored value items? | Standard pre-check before scoring any preference item | G3, G5 | K09 established (a14, b26) | gated vs ungated scoring on 100 items; shift in estimated trait | gated and ungated estimates differ by over 15% | Med |
| A03.10-U11 | Does the agent plan effort-now versus payoff-later trades well? | Plan-then-check step for delayed-payoff tasks | S2, O5 | d15 only (19 steps, one small model) | plain vs plan-then-check vs persona prompt; 19+ step wait-or-take tasks; premature-take rate | take rate -15 pts | Med |
| A03.10-U12 | Does the complexity account predict LLM discounting? | Treat hyperbolic-looking LLM discounting as arithmetic noise | Memory note | K14 human-only (d07); d14 snippet only | Mirror (no delay) vs Delay items on one model; compare shape | Mirror shows at least 70% of the Delay effect | Low |

## Open questions we cannot test on our bench yet
- Activation steering of horizon (a11, c04, d09): needs open weights. Unblock with an open-weight copy of the agent loop.
- Fehr-Schmidt original calibration (d13) and the Bolton-Ockenfels contrast: need the original papers as text. Unblock with a licensed copy.
- Whether 2024-model results hold on the newest models: needs a repeat on current API models.
- Real multi-session agents trading effort now for payoff later: needs a long-horizon bench task.
- Third-party replication of the complexity account: none exists. Unblock by waiting or by running it on LLMs (U12).
- Token-matched reasoning versus non-reasoning comparison: needs models that expose thinking budgets (U4).

## Order to run
1. A03.10-U4: deliberation vs short reasoning on social games at equal tokens. Cheap, and it decides whether G11 needs a social-choice rule.
2. A03.10-U1: calculator for delay items. Cheap, ground truth exists, and the gain would apply to any numeric tradeoff.
3. A03.10-U10: competence gate on our own value items. Cheap, and every later test needs it first.

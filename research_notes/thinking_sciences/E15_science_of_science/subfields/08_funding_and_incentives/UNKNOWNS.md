# Funding and incentives: what we don't know and should test
*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding
| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| E15.08-U1 | Does a minimum branch budget before early kill help? | Rule: no kill before b_min tokens per branch | O, G12 | K01, a01-a03; single-source, human only | Strict first-fail kill vs b_min kill; hard ARC and brainteaser items, 100+ per arm; solve rate | Solve rate up >=3 points on hard items, no loss on easy | Med |
| E15.08-U2 | Is threshold-plus-random better than top-1 among near-tied candidates? | Random pick above a qualifying line | S/O select | K05, a05-a07; model only, lottery trial null (d11) | Top-1 by score vs random above threshold; items with several candidates passing a loose gate; held-out solve rate | Random arm not worse by >1 point AND judge rho < 0.5 | Low |
| E15.08-U3 | Does section-level self-check find more flaws than whole-draft check? | Decompose critiques by section | O verify | K16, b19; single-source (6 proposals) | Whole vs per-section check on drafts with planted flaws; flaw detection rate and final accuracy | Detection up >=10 points and accuracy up >=2 points | Med |
| E15.08-U4 | Does a different-family judge cut wrong passes at model gates? | Different-family judge wherever a model gate remains | G4, G5 | K21, d04; established direction, size on code only | Same-model vs different-family vs execution check; items with a model gate; wrong-pass count | Different-family cuts wrong passes >=30% | Med |
| E15.08-U5 | Does the agent's pre-execution score predict executed outcome? | Keep or drop pre-scores in selection | memory/logging, G8 | K10, K22, c15, d06; single-source | Log pre-score and executed result per plan, 200+ plans; Spearman rho | Keep pre-score only if rho >= 0.3; else drop it from selection | High |
| E15.08-U6 | Does hiding verifier detail cut reward hacking? | Pass/fail-only feedback to the agent | G (metrics outside agent control) | K24, d14; single-source, 2026 | Detailed vs pass/fail verifier output; tasks with scorer and code-checked hack detector; hack rate and true score | Hack rate down >=30%, true score not lower | High |
| E15.08-U7 | Does averaging several judge passes pay at equal tokens? | Multi-pass judge score | G4, G5 | c19 (r 0.281 single, 0.509 average of 15); single-source, 2024 ChatGPT | 1 judge pass on N plans vs 5 passes on N/5 plans; correlation to executed truth; solve rate | Solve rate up >=2 points, not just correlation | Low |
| E15.08-U8 | Do novelty words in a plan sway our own judge? | Strip style before any judging | G (judge style bias) | K20, K25, b18, d09; single-source, other models | Same plan content, wording swapped (novelty claim vs plain); score shift | Shift >0.5 points on a 10-point scale | Med |
| E15.08-U9 | Does a high-recall screen keep more correct candidates than a precise one? | Screen threshold set for recall | S | K15, c10, c24; contested | Recall-tuned vs precision-tuned screen then costly check; share of correct candidates kept; solve rate | Recall arm keeps >=10 points more and solves >=2 points more | Med |
| E15.08-U10 | Is our judge conservative on novel plans? | Rule that novel plans bypass the judge | G8 | K14, b15-b16, d06; contested (opposite signs) | Label plans novel vs routine by outside rater; compare judge accept rate and executed success | Judge accepts novel plans >=15 points less often at equal executed success | Low |
| E15.08-U11 | Does volume-vs-verified reward change false-claim rate in our loop? | Verified-only reward in any self-improvement loop | G | K06, a10, d14; model plus one agent study | Reward = claimed passes vs verified passes; false-claim rate | False claims >=2x higher under volume reward | Low |
| E15.08-U12 | Does a dedupe step and diversity prompt matter (saturation)? | Dedupe step before selection | O diversify | K11, a22; single-source, idea text only | Unique plans per 100 samples with and without diversity prompt; solve rate | Unique share up and solve rate up >=2 points | Med |

## Open questions we cannot test on our bench yet
- Whether lotteries raise novelty or cut workload in funding: needs real funder data with outcomes; no bench analogue.
- Whether LLM pre-screens change which novel proposals reach experts: needs a field test with a funder.
- Long-horizon failure tolerance (years): our items run minutes; would need multi-session projects.
- Fang slopes on ERC, NSF, NWO data: needs access to non-NIH grant data.
- Agent-side "flop rate" and "top 1%" metrics: need a definition and hundreds of tasks to see tails.
- Cross-family judge diversity beyond code: needs several model families on the bench.
- Effect sizes in Macharla Vasu and NovBench: numbers not read; open the PDFs.

## Order to run
1. E15.08-U5 (pre-score validity): costs only logging, and decides whether pre-scores stay in selection.
2. E15.08-U6 (hide verifier detail): the largest reported effect (evasion 40.5% vs 20.3%) and cheap to switch.
3. E15.08-U3 (section-level check): reuses existing drafts and tests the one intervention that beat single-pass review.

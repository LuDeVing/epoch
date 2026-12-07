# A17.12 Theory of mind: cross-check and critique

Scope: evidence_a (32 lines), evidence_b (28), evidence_c (33). evidence_d.jsonl did not exist. claims.jsonl has 22 claims (A17.12-K01 to K22). Next free claim id: K23.

## Numbers re-opened this session (10 sources)

| Source | Number | Result |
|---|---|---|
| Kosinski 2023/2024 (arXiv 2302.02083, PNAS text) | 5% [0,10], 20% [11,29], 75% [66,84], R=0.98, 40% to 20% (chi2=25) | Confirmed. Note: 20% is below the 3-year-old average in the paper's own figure; "6-year-old" is by comparison with the Wellman meta-analysis, not a direct test. |
| Wellman, Cross, Watson 2001 (PubMed abstract) | 178 studies, R=.74, R2=.55 | Confirmed. "591 conditions" not seen in the abstract (secondary source only). |
| Hofmann 2016 (PubMed abstract) | 32 papers, 45 studies, 1,529 children, mean 63 months, g=0.75 (0.60-0.89) | Confirmed. Abstract adds that effects were larger in active-control studies; b20/b21 should be read with that. |
| FANToM (arXiv 2310.15421) | Human 87.5, GPT-4 0613 + CoT 26.6 / 40.2 / 57.7, Oct 14.8 / 31.4 / 41.1, ChatGPT 3.7, Flan-T5 XL FT 53.7 | Confirmed. CORRECTION to b06: the three columns are All Question Types, Answerability All, Info Access All. The consistency metric ALL* is lower still (18.4 June, 6.8 Oct, Table 9). |
| SimpleToM (arXiv 2410.13648, ICLR 2026) | 95.6/97.8/97.9 mental state; 49.5/58.2/67.0 behaviour; 15.3/10.0/24.9 judgment; reminder 82.8/89.5/96.9 and 42.2/25.8/84.1 | Confirmed. CORRECTION to b11: "only helped for behaviour, not judgment" is too strong; Claude-3.5-Sonnet judgment rose 24.9 to 84.1 with the reminder. It did not for GPT-4o (42.2) or Llama (25.8). Generic CoT judgment 39.2/35.2/39.4 confirmed. |
| Street et al. 2024 (arXiv 2405.18870 v2) | Aggregate 50/61/77/59/82/90; orders; Cochran's Q | CORRECTIONS. Table 2: GPT-4 order 4 = 95, order 6 = 73, humans order 4 = 82, order 6 = 82. The text instead gives GPT-4 order 4 = 73.2, order 5 = 82.1, order 6 = 92.9 and "93% vs 82%". The paper is internally inconsistent, so "GPT-4 beats adults at order 6" is not reliable (b08 already flagged, a32 states it as fact). Cochran's Q for ToM is 327.7 in v2 (a32 said 232.6, probably the facts or an earlier version). Human order 5 98.2% and order 3 92.9% confirmed. |
| Shapira et al. 2023 (arXiv 2305.14763) | ToMi GPT-3.5 81% overall vs 46% false belief; SocialIQa GPT-4 79% total, 74.5% others; Kosinski rerun | Confirmed with a flaw: text says 81% and 74.5% but the figure captions say 0.70 and 0.61. The two versions disagree; we cannot tell which is right. Rerun of Kosinski code: two clear mispredictions and one borderline on the transfer task confirmed. |
| Wilf et al. SimToM (arXiv 2311.10227) | BigToM FB 70.5 vs 41.0 0-shot (+29.5) and 56.25 CoT (+14.25); ToMi FB 81.0 vs SC-CoT 33.5; oracle 96 | Confirmed (GPT-3.5-turbo). GPT-4 0-shot BigToM FB already 89.0, so gains are small there. |
| Zhou et al. FaR (arXiv 2310.03051) | GPT-4 50% to 71%, others +12 to +18, humans over 95% agreement | Confirmed. Also in the text: removing parts drops GPT-4 from 71% to 42%. |
| Strachan et al. 2024 (Nature Hum Behav, open HTML) | Hinting r=0.32 P=0.040; strange stories P=1.04e-5; faux pas r=0.55 P=5.42e-5 (GPT-4), r=0.72 (GPT-3.5), LLaMA2 r=0.44 P=0.002 | Confirmed. b25 was only from a search summary and is now opened. |

Not re-checkable here: Baron-Cohen 1985 (PubMed record has no abstract; a07 was opened earlier and agrees with b27 from memory, 4/20, 12/14, 23/27), Onishi and Baillargeon F values, Poulin-Dubois 2018 counts, Gandhi BigToM, Hi-ToM.

## Contradictions and weak spots

1. Duplicate lines: a08/b23 (Wellman), a28/b15/c05 (Sap), a29/b04/c06 (Shapira), a25/b01/c01 (Kosinski), a32/b08/c19 (Street), b06/c09 and b10/c15 are the same papers. Independent source counts in claims.jsonl count papers, not lines.
2. Street (above) and Shapira (text vs caption) have internal number conflicts.
3. Founding human data come mostly from a single paper per claim (Premack and Woodruff, Baron-Cohen, Hofmann). Wimmer and Perner 1983 (a06, b26) was never opened; only recalled.
4. Seen only in snippets or secondary summaries: b24 (Barone meta-analysis, beta 0.57, 1,469 infants, per-year decay), c26 (reasoning-model figures 0.549 to 0.691 from a search summary), c27 (Hi-ToM +40 points), c28 (no figure), c32/c33 (not read), a12 and a19 (abstract only, no counts).
5. "GPT-4 equals 6-year-old" (Kosinski) is a label drawn from a different task set. Ullman and Shapira show it breaks under small edits; the claim of "emergence" is contested, but the robustness failure is replicated across three papers. No paper tested whether recent models (2025-2026 reasoning models) still fail the perturbations; SimpleToM suggests the knowing-versus-using gap remains for GPT-4o-class models, and GPT-5 and o1 appear in c15 but the numbers were not read.
6. FANToM June versus October GPT-4 snapshots differ by 12 points on the same test, so model-version drift is as large as many effect sizes in the field.
7. Training studies (c27, c28) disagree on transfer; the first reports large gains, the second flat or negative out of distribution. Neither tests a scaffold.
8. Almost all LLM evidence is English text with a few multiple-choice items. Functional ToM (b12) is rarely measured.
9. Nothing found measures a ToM scaffold at equal tokens on a general reasoning task; all scaffold gains are on ToM benchmarks. The only G7-compatible evidence is thin.

## Relevance to our schema

Background only. The single actionable finding is the knowing-versus-using gap (K08, K09): restating a fact just before a decision helps, and generic CoT does not. This fits S5/S8 style reminders and G10, but must still pass G7.

## GAPS

1. Do the SimpleToM reminder gains (mental-state reminder before the decision) survive at equal tokens against plain best-of-N sampling for 2025-2026 reasoning models (GPT-5, o3, Claude 4.x, DeepSeek-R1)?
2. What are current-generation reasoning-model scores on the Ullman and Shapira perturbations (transparent bag, non-reading protagonist, transparent access, in-on)? Was the robustness failure fixed or only the unperturbed items?
3. Which version of the Street et al. MoToMQA numbers is correct (Table 2 or text), and does GPT-4 or any newer model actually beat adults at orders 5 and 6?
4. Is SimToM-style perspective filtering useful for strong models (GPT-4 gained little) and on non-ToM tasks such as multi-agent planning, argument analysis or negotiation, at equal tokens?
5. Do explicit belief-state tables (SymbolicToM, ThoughtTracing, Hypothetical Minds) beat plain prompting for 2025-2026 models, and is the gain larger than the extra tokens would buy through sampling?
6. What is the true state of the infant false-belief debate after ManyBabies 2 and any 2022-2026 large replications, and does it change how LLM ToM tasks should be calibrated against children?
7. How large is the literal-versus-functional ToM gap (Riemer et al.) on current models in adaptive repeated games, and do prompt scaffolds help?
8. Does the Gong et al. 2026 finding (longer reasoning hurts ToM; removing options helps) replicate, and what is the length at which accuracy falls, relative to our G11 caps?
9. Can ToM benchmark gains from RL or SFT (Lu et al., Sarangi and Salam) be reconciled, i.e. is transfer failure due to dataset statistics (hacking), and does a scaffold avoid it?
10. Wimmer and Perner 1983 and Onishi and Baillargeon 2005 original numbers, and the Barone 2019 meta-analysis, were not read; they should be opened to complete the founding record.

## Gap search results (evidence_d.jsonl, d01-d17; claims K23-K28 added, K03, K08, K11, K12, K13, K15, K17, K18, K20 updated)

Tools note: WebSearch budget was spent, arXiv and OpenAlex APIs were rate-limited, so sources were reached by direct arXiv PDF, PubMed, Crossref and project pages. Nothing here is from a search engine summary.

1. Reminder gains at equal tokens (2025-2026 reasoning models): STAYED OPEN (K28). No source tests it. Indirect: o3 does worse at higher effort (0.838 to 0.693, HiToM), o1 low effort often best, ThoughtTracing beats reasoning models with fewer tokens. These suggest reasoning length is not the active ingredient, but no matched-token best-of-N test exists.
2. Reasoning models on Ullman perturbations: PARTLY CLOSED (K23, K24). Claude with thinking, GPT-5-high, R1 and grok-3-mini pass almost all alterations (14-item test, tiny n), but all fail transparent access and on-versus-in. Non-reasoning open models still fall steeply (1,088 items). Failure is fixed for label swaps, not for spatial access.
3. Street et al. versions: PARTLY CLOSED (K27). Only v1 and v2 exist, differing in affiliations. Text and Table 7 agree (GPT-4 ToM 88.6% vs humans 90.4%; order 4/5/6 = 73.2/82.1/92.9); Table 2 disagrees. GPT-4 is not significantly different from humans at orders 2,3,4,6; humans better at order 5 (p=.0126). Correction to this file's earlier table: Cochran's Q 232.6 is the ToM test (a32 was right) and 327.7 is the factual test. No newer model tested on MoToMQA was found.
4. SimToM-style filtering for strong models: PARTLY CLOSED (K12 now contested). Decompose-ToM gives GPT-4o +28.1% over SimToM on Hi-ToM, equal to SimToM on FANToM. Non-ToM tasks (planning, negotiation, argument) and equal tokens: still open.
5. Belief-state tables vs plain prompting for newer models: PARTLY CLOSED (K13). ThoughtTracing (GPT-4o, Llama 3.3, Qwen 2.5, Gemini 1.5) beats o1, o3-mini, R1 with fewer tokens; true-belief items are a trap for over-reasoning. No matched best-of-N control; no GPT-5 or Claude 4 numbers.
6. Infant false belief after 2020: PARTLY CLOSED (K03). Barone 2019 meta-analysis read (56 conditions, 1,469 infants, beta=0.57 shrinking by -0.11 per year). ManyBabies 2: 521 toddlers, 45 labs, 703 adults; toddlers showed the reverse of adults in knowledge vs ignorance. Only the project page was readable, so effect sizes are unverified. Implication for LLM calibration: use 4-5-year explicit tasks only.
7. Literal vs functional ToM: PARTLY CLOSED (K17 now contested). Open models: 92-97% literal accuracy, functional regret 0.54-1.02 vs tabular 0.083; Oracle inputs still worse than tabular; prompt scaffolds help inconsistently; R1-Distill-Qwen-32B reached tabular level on fixed partners. Frontier closed models untested.
8. Gong et al. replication: PARTLY CLOSED (K25). Direction supported by Kim et al. (o1 effort not helping) and by Gong's own effort and cap sweeps. Optimal cap 1,000 to 2,000 tokens, varies by model and benchmark. Caveat: Gong used a 2,048-token output cap, which may inflate the length penalty. Not independently replicated by a third lab.
9. RL vs SFT transfer: MOSTLY CLOSED (K18 stays contested). Lu: RL 84.5% and SFT 86.5% on Hi-ToM with order generalisation inside one generator; Sarangi and Salam: OpenToM flat at 56.9-61.8%, inverted difficulty curves. Reconciled as same-generator vs cross-benchmark transfer. Whether a scaffold avoids it is untested but plausible (no training on benchmark).
10. Founding numbers: STAYED OPEN for Wimmer and Perner 1983 (record only; PubMed has no abstract, publisher 403) and Onishi and Baillargeon F values. CLOSED for Barone 2019 (abstract opened).

New lead for next pass: Setoh replication (Infant Behav Dev 2019) and Cognitive Development 2018 non-replication items (titles only, not read).

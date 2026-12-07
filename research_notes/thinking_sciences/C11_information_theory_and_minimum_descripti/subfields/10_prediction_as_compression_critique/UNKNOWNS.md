# Prediction as compression, critique: what we don't know and should test
*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding
| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| C11.10-U1 | Does rejecting copy-the-input programs and preferring shorter exact programs raise rule-induction accuracy? | Hard-coded-answer filter and shortest-exact tie-break | S4, S7 | K07, K08; single-source (one lab); older models | Plain vs scaffold with sandbox and literal filter; 100 sequences, lengths 16-128; exact-match rate | Gain at least 5 points, interval above 0, no loss on easy items | High |
| C11.10-U2 | Does a reasoning-effort monitor with fallback to a parser or code help when reasoning shortens on hard items? | Effort floor that triggers a tool at S6 | G11, S6 | K22; contested (Lawsen vs Shojaee); RELIC o3 70.4% | Plain vs plain plus monitor; grammar items in size bins; class-balanced accuracy by bin | Gain at least 5 points on large bins, no loss on small | High |
| C11.10-U3 | Does a program-search tool outside the model beat bare prompting on SuperARC-style sequences? | Program-search tool in rule induction | S3, O3 | K09, K10; contested; one group; best LLM 0.042 | Plain vs scaffold plus search tool; binary sequences by complexity; SuperARC score and print-input rate | Score at least 2x plain and above 0.10, not driven by memorised known sequences | High |
| C11.10-U4 | Does a repair loop showing real execution output close the program-writing gap for frontier models? | Execution repair loop (2 rounds) for program tasks | S5 | K23; single-source; only a 1.5B model tested | One-shot vs 2 repair rounds; 100 program items; exact-match rate | Gain at least 5 points on natural data at equal tokens | Med |
| C11.10-U5 | Does code execution beat chain of thought on length-generalising tasks (parity, modular arithmetic)? | Rule: route length-sensitive tasks to code | S3, S4 | K16; established for small models from scratch only | CoT vs code; lengths 10x the examples; accuracy by length | Code flat across length while CoT falls by 10 points or more | Med |
| C11.10-U6 | Is low-confidence example selection better than random for demos or lessons? | Low-confidence selection in lesson memory | memory, O1 | K13; single-source; no random baseline; gain shrinks with size | Low vs high vs random; 3 classification sets, 10 shots, 5 seeds; accuracy | Low beats random by at least 2 points on our model, interval above 0 | Low |
| C11.10-U7 | Does ordering or picking lessons by cumulative (prequential) loss beat arbitrary order? | Lesson ordering rule | memory | K04; theory plus small tests; not tested on LLM prompts at scale | Arbitrary vs cumulative-loss order; 50 problem classes; later-item accuracy | Gain at least 3 points | Low |
| C11.10-U8 | Does asking for a generating function or program instead of a long enumeration avoid output-limit failures? | Output-form rule: ask for a generator when the answer is long | S1, O6 | d20; contested; preliminary; AI co-written comment | Enumerate vs generator; Hanoi-style items of rising size; accuracy | Generator form above enumeration by 10 points at large size | Med |
| C11.10-U9 | Does intrinsic self-revision still lower accuracy for current reasoning models, and does a checker fix it? | Confirms G2 on current models; no new element | G2 | K11 established for 2022-2024 models; gap 7 | Self-revision vs checked revision; GSM8K-style and ARC items; net corrected minus broken | Self-revision net at or below 0 and checked revision above 0 (then update the G2 evidence) | Med |
| C11.10-U10 | Does bits per character on fresh text, controlling for size, help choose among candidate base models? | Model-selection step in the bench method | none (bench method) | K05, K20, K21; r 0.41-0.72 with size held; not tested on reasoning models | Rank our candidate models by fresh-text BPC; correlate with bench score after regressing out parameters | Partial r at least 0.5 with at least 8 models | Low |
| C11.10-U11 | Is the Huang cross-domain value (-0.68) real? | Nothing in the schema; fixes a citation | none | K06; single-source; figure unread | Render Fig 6 and read the label | Value read from the image | Low |

## Open questions we cannot test on our bench yet
- Independent replication of SuperARC and 2601.05280 with frontier models and a scaffold: needs the authors' public item generators and a fixed token budget; check whether code and data are released.
- Huang line on reasoning models: needs token-level log-probs from the models we use; most reasoning APIs do not expose them, so bits per character cannot be computed.
- Wan's claim that reasoning tokens act as execution steps toward program-length approximation: needs a program-length metric independent of fit; none exists for prompted models.
- Chomsky-hierarchy length generalisation for frontier models with chain of thought: needs held-out lengths far beyond those used in RELIC.
- Hard-coding persistence under a real repair loop: depends on U4.
- Independent check of Zenil's reference method (CTM/BDM): needs a non-Zenil implementation.

## Order to run
1. C11.10-U1: cheap (sandbox plus literal filter), directly tests the main failure mode (copy the input), and doubles as the missing replication of the Kolmogorov Test.
2. C11.10-U2: cheap monitor on existing runs; tests a contested claim about effort that would change G11 and S6.
3. C11.10-U3: tests whether outside program search, not more prediction, is what the critics say is missing; also covers the SuperARC replication (gap 1).

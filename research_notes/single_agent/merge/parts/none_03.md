# Part none_03: Untied claims (chunk 03)

Packet: `none_03.jsonl`. Claims read: 147 (144 established, 3 refuted). Fields covered: 15.
Current schema text for this part, in one or two sentences: Untied claims have no dedicated schema section. Skim for new parts, new guardrails, or section 4b entries; most confirm G2, G7, G10, G11, G12, S5, S7, memory, and 4b, or stay out as background.

## (a) What the evidence says

### A1. Prompt-only self-correction does not match trained revise; keep S5 checker-tied.
- Evidence: no prompt-only method matched trained self-correction; S2R MATH500 51.0 to 81.6 with 3.1k samples but long-CoT SFT reaches 80.2 so self-check structure adds only +1.4; Kamoi 2024 finds no fair prompted success in general tasks (C01.05-K30). Training can make intrinsic revise positive (SCoRe Gemini 1.5 Flash MATH500 try-2 41.4 to 64.4; right-to-wrong 15.8% to 1.4%; RISE +17.7 to +23.9 GSM8K 7B) but is unavailable to a scaffold-only agent (C01.05-K16). Outcome-only verifiable rewards raise R1-Zero AIME 2024 15.6% to 77.9%; transfer as checker-gated retry vs best-of-N, not free self-talk (C01.09-K01).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: supports G2, S5, and 4b unstructured self-reflection.

### A2. Written CoT is often unfaithful; decide from outputs and checks.
- Evidence: answers change under CoT corruption less than 10% of the time on ARC and OpenBookQA but over 60% on AQuA; faithfulness falls from 13B to 175B on 7 of 8 tasks; hints verbalised under 20% of the time often; bias features cut accuracy by up to 36% without being mentioned (B03.08-K23).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G10.

### A3. Extra samples buy coverage, not selection; cap K and spend on a verifier.
- Evidence: MATH Llama-3-8B coverage 82.9 to 98.44 percent from 100 to 10,000 samples while majority or reward-model selection gains under 1 point (40.50 to 41.41) (B03.08-K20). RLHF/RLVR trade diversity for reward; Minerva 32B about 9 percent behind base at k=128 (B03.08-K21). Yue 2025: RLVR beats base at small k but base reaches higher pass@k at large k (C01.03-K14). Spurious-reward gains fail outside Qwen; Qwen2.5-Math-7B completes 54.6% of MATH-500 from a 60% prefix vs Llama 3.8% (C01.09-K09).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: supports G11 and G12; goes beyond them with stop-when-selection-flattens.

### A4. Expected information gain beats self-evaluation for the next probe at matched tokens.
- Evidence: UoT at matched tokens (9.2k) 54.4 vs 40.9 for deeper Adapted-ToT on 20 Questions; uncertainty reward about +5.9 percent (B03.08-K24). Info-gain question choice beats prompting (BED-LLM Animals 88 vs 44 GPT-4o-mini vs Split 78); no LLM agent using full EFE beats plain info-gain (B03.02-K13). Measured EFE LLM tests are confounded (PUMA Qwen3-8B Lift 1.62 vs 1.07 with bundled world model) (B03.03-K19, B03.04-K22). Epistemic term is a design choice, not a theorem (B03.05-K03).
- Type: FM, OL, TH. Compute: matched (tokens) for UoT; not compute-matched for EFE papers.
- Bearing on the schema: strengthen S7/S6 probe choice with code info-gain; do not add an EFE operator.

### A5. Sleep-branded memory, TMR, and emotion tags do not warrant new parts.
- Evidence: sleep-inspired LLM memory papers are mostly single-group preprints; RSPM LoCoMo-10 +7.6 with a 19.5-point loss in one conversation; no independent replication on a real agent stream (B04.02-K18). No LLM TMR study found (B04.04-K20). Recent TMR often null; Hu 2020 g=0.29; founding odor cue g=0.69 N=18 (B04.04-K14, B04.04-K08). Slow-wave stimulation meta g=0.25 p=0.07; a g=0.68 meta was retracted (B04.01-K34). Emotional memory not preferentially kept by sleep (31 studies, 36 datasets) (B04.03-K09). Wagner-type sleep insight failed (N=77, F=0.047 p=.83) (B04.06-K06). Abstraction stage unstable across labs (B04.09-K09).
- Type: OL, FM, H. Compute: not compute-matched.
- Bearing on the schema: supports 4b incubation; NOT-TO-ADD sleep/TMR/emotion retention.

### A6. Habit-from-repetition failed to replicate; planning signatures are ambiguous.
- Evidence: Tricomi 2009 (N=32) 3-day habit claim failed in four-lab N=306, de Wit 2018, Gera 2023, and 2026 N=107 (B02.04-K03, refuted). 2026 devaluation: cue F(1,105)=261.33, no cue x training interaction; 71 outcome-sensitive vs 36 less-sensitive (B02.04-K04). Habit measures reliable within task (split-half .83 and .78) but do not correlate across tasks (B02.04-K06). Two-step signatures are not diagnostic of planning (B02.03-K03, B05.02-K07). No peer-reviewed LLM devaluation study found (B02.04-K24).
- Type: H, SIM. Compute: not compute-matched.
- Bearing on the schema: NOT-TO-ADD repetition-to-habit caching.

### A7. Case-memory gains need empty-scaffold and format-matched controls.
- Evidence: Memento CBR +3.7 to +6.7 F1 while planning without CBR gave +11.0 to +32.5; Dynamic Cheatsheet empty-memory already moved Claude 3.5 Sonnet AIME 2024 from 23.3 to 36.7 (C08.01-K03). Random labels cost only 0 to 5% (Min 2022); MATH500 problems-only matched or beat ground-truth solutions (C08.01-K16). CBR-RAG +1.94% where parametric knowledge is already high (C08.01-K22). Deployed CBR dollar claims lack controlled baselines (C08.03-K02).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: supports section 5 lessons-after-first-attempt; ADD empty-memory controls to section 6.

### A8. Temperature, entropy, and hash novelty are weak vs structured diversity.
- Evidence: entropy regularisation for RLVR: 0.01 explodes entropy; 0.005 stabilises without beating baselines (C07.10-K06). Shared Qwen2.5-Math-7B setup: methods differ about 2 points on Avg@64 (43.5 to 45.5) despite entropy 0.017 to 0.54; random-token control matches Clip-Cov (C07.10-K19). SimHash CoT novelty uninformative (C07.10-K11). Empowerment bonuses mixed (C07.05-K05). LLM bandit headlines often few seeds and near-zero baselines (C07.01-K21). Alignment lowers CREATIVITY INDEX by 30.1 percent (C04.04-K15).
- Type: FM, OL, SIM. Compute: not compute-matched.
- Bearing on the schema: supports S3 untried-direction history and G11; NOT-TO-ADD temperature/entropy exploration.

### A9. PC, FEP, and wake-sleep weight algorithms do not transfer to a frozen scaffold.
- Evidence: PC matches backprop only to about 5-7 layers; ResNet-18 CIFAR-10 92.83 BP vs 43.19 PC-CE (B03.01-K02). Gaussian PC transformer perplexity 590.08 vs BP 162.64 (B03.01-K04). PC about 100x backprop compute (B03.01-K05). FEP needs strong assumptions (B03.02-K02). Generative replay helps weight continual learning (split MNIST 90.79 vs 19.90) but we have no weights to forget (B04.10-K18). Search-trace training and trained value models are out of scope (Countdown 51.27% vs 25.73%; Game24 9.2 vs 64.8) (C05.01-K16, C05.06-K15).
- Type: OL, FM, SIM, TH. Compute: not compute-matched.
- Bearing on the schema: NOT-TO-ADD PC/FEP/wake-sleep loops; confirms no-training.

### A10. Human-likeness, prompted confidence, DAT, and letter-string are weak quality signals.
- Evidence: fine-tuned confidence beats prompted; zero-shot stays behind worst fine-tuned LLaMA-2 7B (C03.09-K05). Human-likeness is not a reasoning quality signal (C03.10-K24). Bias profiles unstable across GPT-3 to GPT-4 (C03.10-K03). DAT: GPT-4 beats human mean but top decile wins and outputs are repetitive (C04.03-K14). Letter-string collapses on counterfactual alphabets (humans .753 vs GPT-3 .488, GPT-4 .452) (C10.01-K18). Blending "awakening" prompts unsupported (C04.08-K18, refuted). IntPhys 2 about 50-56% vs humans about 96% (C03.08-K04).
- Type: OL, FM, H. Compute: not compute-matched.
- Bearing on the schema: supports 4b verbal confidence and G8; do not use DAT/letter-string for O7 success.

### A11. Thin background that does not force a schema change.
- Evidence: LLM lambda pooled 1.26 (CI 1.06-1.46; 28 estimates / 19 models), below human 1.96, model-family dependent (B02.01-K18, B02.11-K06, B02.11-K08; same lambda pool). Depression-pruning link not reproduced (B05.07-K02, refuted). vmPFC common currency, DDM bound recovery, interoception, DRM sleep gist, ACT-R compilation fits, SAT hardness peak ~4.27, prover-training numbers, SBFL formula choice (at most 2% EXAM), and K non-computability are background only (B02.01-K04, B02.07-K18, B03.09-K01, B04.01-K11, C02.07-K09, C06.02-K01, C06.04-K15, C09.08-K02, C11.02-K02). Abduction trails deduction in unmatched LLM pools (median 42.50 vs 79.96) (C09.02-K06).
- Type: H, TH, OL, FM. Compute: not compute-matched.
- Bearing on the schema: no forced change; do not hard-code human loss aversion.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | Habit from overtraining | Tricomi 2009 3-day devaluation insensitivity (inside B02.04-K03) | Four-lab N=306 and later nulls; ineffective-devaluation account (B02.04-K03, B02.04-K04) | Side B (4 sources on the refutation) | Prefer 2018-2026 preregistered replications | habit-from-repetition out |
| 2 | EFE / active inference for LLM agents | PUMA-style reported gains (Lift 1.62 vs 1.07) (B03.04-K22, B03.03-K19) | No EFE isolation from info-gain; UoT wins at matched tokens (B03.02-K13, B03.08-K24, B03.03-K19) | Side B (up to 5 sources on K19) | Prefer 2025-26 matched-token info-gain | info-gain only; no EFE operator |
| 3 | Sleep / TMR memory benefit | Founding odor TMR g=0.69 N=18 (B04.04-K08); some sleep-LLM preprint gains (B04.02-K18) | Recent TMR often null; stimulation weak/retracted; no independent LLM replication (B04.04-K14, B04.01-K34, B04.02-K18) | Side B (7 on fragile TMR; 5 on sleep-LLM weakness) | Prefer larger nulls and replication gap | keep 4b incubation; no sleep module |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| none_03-C1 | NOT-TO-ADD | 4b / S5 | Prompt-only intrinsic self-correction as a substitute for checker-gated S5. No fair prompted success in general tasks; trained revise needs weight updates. | C01.05-K30, C01.05-K16, C01.09-K01 | B | FM, OL | not compute-matched | Checker-gated S5 vs prompt-only revise vs best-of-N at equal tokens; stays out unless prompt-only beats both without raising right-to-wrong. | - |
| none_03-C2 | ADD | S7 / S6 probe choice | When hypotheses are enumerable, code chooses the next discriminating probe by expected information gain over that set, not by model self-evaluation. | B03.08-K24, B03.02-K13, B03.05-K03 | B | FM, OL, TH | matched (tokens) for UoT | Info-gain probe vs model-picked probe vs deeper search at equal tokens; keep if info-gain wins accuracy or questions-to-solve. | - |
| none_03-C3 | NOT-TO-ADD | 4b / new operator | Expected free energy or active-inference controllers as named operators. LLM-agent gains are confounded; EFE is not isolated from plain info-gain. | B03.03-K19, B03.04-K22, B03.02-K13 | B | FM, OL | not compute-matched | EFE-branded choice vs plain info-gain vs prompt baseline at equal tokens; stays out unless EFE wins after ablating the world-model bundle. | - |
| none_03-C4 | CHANGE | G11 / G12 | Cap parallel samples once selection stops improving; spend leftover budget on a check or harder items, not unbounded K. | B03.08-K20, B03.08-K21, C01.03-K14 | B | FM, OL | not compute-matched | Rising-K vote/verifier vs capped-K plus verifier at equal tokens; keep cap if within 1 point of uncapped K. | - |
| none_03-C5 | NOT-TO-ADD | 4b / memory | Sleep-phase, TMR-cue, or sleep-branded offline consolidation. Sleep-LLM papers lack independent replication; human TMR/stimulation effects are fragile. | B04.02-K18, B04.04-K20, B04.04-K14, B04.01-K34, B04.06-K06 | B | FM, OL, H | not compute-matched | Sleep-every-N-tasks vs equal-token online review vs none on a real stream; stays out unless sleep wins with independent seeds. | - |
| none_03-C6 | NOT-TO-ADD | 4b | Habit-from-repetition as a design premise. Large preregistered replications failed; habit measures disagree across paradigms. | B02.04-K03, B02.04-K04, B02.04-K06 | C | H | not compute-matched | No agent arm required; if a cached path is tested, run devaluation and slip-under-budget probes separately. | - |
| none_03-C7 | NOT-TO-ADD | 4b / memory | Emotion or salience tags as a lesson retention signal. Sleep does not preferentially keep emotional memory overall. | B04.03-K09 | C | H | not compute-matched | Salience-tagged vs outcome-linked vs recency at equal store size; stays out unless salience wins held-out accuracy. | - |
| none_03-C8 | ADD | section 6 / G7 eval | When scoring memory or case reuse, always run an empty-library scaffold arm and a format-matched irrelevant-case control; credit memory only for the difference. | C08.01-K03, C08.01-K16, C08.01-K22 | B | FM, OL | not compute-matched | Full CBR vs empty scaffold vs format-matched irrelevant cases at equal tokens; keep controls if they change credited memory gain. | - |
| none_03-C9 | NOT-TO-ADD | 4b / S3 | Temperature sweeps, plain entropy bonuses, or embedding-hash novelty as the main exploration mechanism. | C07.10-K06, C07.10-K19, C07.10-K11, C07.05-K05 | B | FM, OL, SIM | not compute-matched | Structured untried directions vs temperature/entropy at equal tokens; stays out unless the bonus wins unique-passing answers. | - |
| none_03-C10 | NOT-TO-ADD | 4b / O7 eval | DAT far-association or original letter-string batteries as O7 success measures. DAT is repetitive; letter-string collapses on counterfactual alphabets. | C04.03-K14, C10.01-K18 | B | FM, OL, H | not compute-matched | O7 with code-checked mapping vs DAT/letter-string proxy at equal tokens; stays out unless proxies rank the same winners. | - |
| none_03-C11 | NOT-TO-ADD | 4b | Conceptual-blending or awakening prompts as creativity operators. Fused vs non-fused did not differ significantly. | C04.08-K18 | C | OL | not compute-matched | Fused blend vs non-fused control with blind scoring at equal tokens; stays out unless fused wins. | - |
| none_03-C12 | NOT-TO-ADD | 4b | Predictive-coding training, FEP physics claims, or wake-sleep weight algorithms as scaffold elements. | B03.01-K02, B03.01-K04, B03.01-K05, B03.02-K02, B04.10-K18 | B | OL, SIM, TH | not compute-matched | Stays out unless a future equal-token refine-until-settled operator beats one-pass sampling on our suites. | - |

## (d) What stays as is

- G2 and S5 revise only from real failing output (C01.05-K30, C01.05-K16).
- 4b unstructured self-reflection and verbal-confidence stopping (C01.05-K30, C03.09-K05).
- G10 reasoning text is not evidence (B03.08-K23).
- G11 think briefly; G12 spend by difficulty (B03.08-K20, B03.08-K21, C07.10-K06).
- G4 agreement is a hint; two-step traces are not proof of planning (B02.03-K03, B05.02-K07).
- G7 equal-token rule and section 6 logging (C08.01-K03, C07.01-K21).
- G8 distrust model novelty judges (C04.05-K15, C04.03-K14).
- 4b incubation by distraction (B04.02-K18, B04.06-K06, B04.04-K14).
- Section 5 lessons after the first attempt (C08.01-K03, C08.01-K16).
- S7 discriminating tests in code (B03.08-K24 strengthens).
- No-training / frozen weights (C01.05-K16, C05.06-K15).
- O7 distant analogues only at impasse or open mode with checked mapping (C10.01-K18).

## Notes

- Claims in packet: 147. Claims cited in this file: 66.
- Subfield DEEP.md files opened: `C01_.../05_self_correction` §7 and §9; `B03_.../08_link_to_variational_methods` §7 and §9; `B04_.../02_synaptic_homeostasis_downselection` §7 and §9.
- Large stretches of B02 neuroscience, B03 FEP/PC theory, B04 neurochemistry, B05 replay physiology, C02 ACT-R, C06 prover training, C09 complexity, and C11 MML history are background only. Three refuted rows (B02.04-K03, B05.07-K02, C04.08-K18) are cite-bans or 4b entries. No new schema part warranted. SCHEMA_CANDIDATES had no row match for the top claim ids searched.

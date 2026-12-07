# Critique: F02.04 Shared cognition (cross-check of evidence a, b, c)

Note: the earlier critique.md, claims.jsonl and evidence_d.jsonl were not on disk at this run; they were rebuilt. No evidence_d.jsonl exists. Claim ids K01-K23 are used; the gap searcher continues at K24.

## Numbers re-opened this session (full text read)
1. HiddenBench (arXiv 2505.11556): 30.1% vs 80.7%, humans .125/.604/.385, GPT-4.1 .008/.733/.233, peak at T=15 then decline at T=20. CONFIRMED.
2. Cordova et al. (arXiv 2611.19652): 138 groups, N=414, 32.6% vs 56.5%, OR 2.69 [1.15, 6.28], p=.022, preregistration AsPredicted #280,167. CONFIRMED.
3. Du et al. (2305.14325): debate 81.8 / 85.0 / 122.9, biographies 73.8, MMLU 71.1, persona 71.1 to 74.2. CONFIRMED (table rows).
4. Zhang et al. (2502.08788): SoM under CoT on 9 of 9 datasets (GPT-4o-mini); ChatEval and AgentVerse beat CoT on 1 of 9; about 15% win rate; Heter-SoM +6.4%, Heter-EoT +8.2%. CONFIRMED.
5. Vaccaro et al. (2405.06087): g=-0.23 [-0.39,-0.07]; decision -0.27; creation 0.19 [-0.09,0.48], p=.18; human better +0.46; AI better -0.54. CONFIRMED. Note: 370 effect sizes from 106 experiments; the pooled test has t(92), i.e. 93 clusters.
6. Cemri et al. (2503.13657): 1642 traces, 41% to 86.7%, kappa .88, +9.4%, +15.6%. CONFIRMED. CORRECTION: c04 gives category shares 41.8/36.9/21.3 (an earlier version). The current v3 figure shows 44.2%, 32.3%, 23.5%. Use v3 and cite the version. Mode shares in c05 match the v3 figure (task spec 11.8, step repetition 15.7, history loss 2.8, termination 12.4, reasoning-action mismatch 13.2, derailment 7.4 in the v3 first panel), but v3 also prints a second, different set in a later figure (15.2, 11.5, 6.54 etc.), so treat per-mode shares as version-dependent.
7. Woolley et al. 2010: 699 people, Study 2 152 groups, first factor over 43%, eyes test r=.26 P=.002, turn-taking variance r=-0.41 P=.01, criterion r=.52. CONFIRMED. The "badge subset" qualifier on turn-taking is right (it applies to a subset).
8. DeChurch and Mesmer-Magnus 2010: 19 correlations, N=1,363, r=.29, rho .33, 90% CI .18-.48, file-drawer 106; elicitation rows (.20, .28, .32, .50) match. CONFIRMED.
9. Wang et al. 2024 (2402.18272): single Direct 67.41, Demo 75.63; Debate 71.67/73.88; CMD 70.75/74.46; MAD 63.42/70.04. CONFIRMED.
10. Schoenegger et al. 2024: LLM crowd 0.20 (SD .12) vs human 0.19 (SD .19), t(60)=0.19, p=.850; 31 questions, 925 humans. CONFIRMED. Kim et al. 2025: 260 configs, +80.8% to -70.0%, error amplification 17.2 vs 4.4. CONFIRMED.

Lu, Yuan and McLeod 2012 (a03, b07): not opened (paywalled). A search snippet this session supports: 65 studies, 101 effects, 3,189 groups, about 8x lower odds, OR 17.09 strong vs 2.62 weak. The exact 8.05 and CI in a03 stay snippet-level.

## Contradictions and weak spots
- a03 and b07 give the same meta-analysis different framings ("OR 8.05 for manifest vs hidden" vs "17.09 vs 2.6 by strength"). They are compatible: pooled vs split by strength.
- Du et al. is a baseline problem: later work (Smit, Wang, Zhang) finds gains vanish against self-consistency or a one-demo prompt. Du used ChatGPT-3.5-era models; do not cite it as current.
- Debate evidence (K08) is mostly on 2023-era models. Newer frontier models are tested in Zhang (GPT-4o-mini, Claude-3.5-haiku) only.
- HiddenBench: 57 of 65 tasks are LLM-generated; the human comparison is 3 tasks and 24 groups. The disclosure result (K04) is from 18 tasks.
- Cordova: Prolific, one hiring task, one study. Alsobay and Flint (b20) are secondhand: an LLM facilitator raised sharing without better decisions. That is a conflict with K06 not yet resolved.
- The c factor (K15) is contested and human-only; relevance to one agent is weak.
- Anthropic's multi-agent write-up (c23) is a company blog, not peer reviewed; the +90.2% is internal and token-confounded.
- b28, b29, b30, a08 and Riedl 2026 are 2026 preprints seen once; none replicated.
- Schema relevance: this field is about groups. Only one agent is built, so most findings map to "do not add debate", "force disclosure/listing of all facts", "verify before accepting consensus". a11-a15 (Barron, Roschelle, Resnick, Salomon, Clark) and a27/a28 were not opened; a14 labels Salomon as 1993 edited volume but year 1997 (the task's key work is Salomon 1997); verify.

## GAPS (most decision-relevant first)
1. Does a single agent that first lists all facts from separate sub-contexts (a simulated hidden profile) match the full-information accuracy at equal tokens? HiddenBench shows reveal-all works; no test is on one agent.
2. At equal tokens, does k-sample self-consistency or a verifier beat any role-based debate on current frontier models (2025-2026), outside the 2023 baselines?
3. What does Alsobay et al. and Flint et al. (b20) actually report: more sharing but no better decisions? This conflicts with Cordova (K06); read both.
4. Which agent roles in a single-agent schema (devil's advocate, fact-lister) improve disclosure without causing wrong-answer propagation? Dissent results in HiddenBench are model-dependent.
5. Does model or persona heterogeneity help when only one underlying model is available? Zhang's gain used two different models.
6. Do transactive-memory style indexes (who/what knows X) help a single agent's memory, beyond plain retrieval of trajectories (b29)?
7. Open Lu et al. 2012 and confirm 8.05, CI and moderator effects; also open Stasser's later work on discussion-time and information-load boundary conditions.
8. Are there failed replications of the hidden-profile effect with directive leaders or expertise labeling (Stasser and Stewart style)? Only meta-level evidence is in hand.
9. Do belief-state notes about other roles (Li et al. 2023) help when there is no real second agent, e.g. a simulated user or reader?
10. Read the 2026 HiddenBench follow-ups (a08) for tests of any fix at scale.

## Gap search results (evidence_d.jsonl, d01-d21; claims K24-K32 added)
Search budget note: WebSearch was exhausted after 2 calls; arXiv HTML pages, arXiv listing search, and PubMed E-utilities abstracts were used. OpenAlex and Semantic Scholar were rate limited.

1. Single agent lists all facts from separate sub-contexts: STAYS OPEN. No study tests it. HiddenBench has only Full Profile (.807) and a Secretary that does not decide (d04). PACE and Chu & Shen are closest (d03, d12). Chu & Shen says raw facts beat summaries; the reader still needs thinking room.
2. Self-consistency vs debate on current models: CLOSED (negative for debate). PACE audit: -0.042 vs sampled baselines over 516 configurations; SC matches or beats debate in 93% of 980 settings; Choi: vote beats debate on both models (d10, d12, d13, d15). Caveat: most models are small open ones; frontier-model tests are rare.
3. Alsobay and Flint: CLOSED for Alsobay (primary read, d07): sharing up, decision not better (23% vs 31%, ns). Cordova (+23.9 points of correct consensus) is not replicated; the studies differ in task and outcome (d08). Flint 2026: primary paper not found; stays secondhand. Note: b20's url pointed to Imel et al., a different paper.
4. Roles that help without propagating errors: PARTLY CLOSED. Structured exchange with "one reason the leader may be wrong" works (.73-.80); dissent share is model-specific (d04); dissent withheld removes the gain (d01). Human data: dissent helps even when wrong (d20).
5. Heterogeneity with one model: CLOSED (negative). Personas cost 2-5 points; mixed models lose to same-model ensembles (-1.04) (d13). K11 now contested.
6. Transactive-memory index vs retrieval: STAYS OPEN. MATM has no such ablation (d09).
7. Lu et al. 2012: PARTLY CLOSED. Abstract opened (d19): 65 studies, 101 effects, 3,189 groups, 8x; moderators named. Exact OR 8.05 and CI still unverified; Stasser discussion-time work not opened.
8. Hidden-profile failed replications / leaders: PARTLY CLOSED. Mojzisch 2010 replicated in four experiments (d21); Schulz-Hardt 2006 dissent effect (d20). Directive leader and expertise-label studies (Stasser and Stewart) not found; no failed replication found.
9. Belief notes about other roles: PARTLY CLOSED, mixed. Kostka 2026: no reliable gain; MetaMind: large gain with a validation stage (d17, d18).
10. HiddenBench follow-ups: CLOSED. Four 2026 follow-ups read (d01, d02, d03, d06). Fixes exist (structured protocol, adaptive control) but only in multi-agent settings.

Corrections: K07 now contested; K09 raised to 9 sources; K11 contested; K19 contested. Preprint ids in this note (26xx) were read as given on the arXiv pages this session.

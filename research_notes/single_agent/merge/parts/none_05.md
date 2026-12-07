# Part none_05: Untied claims (chunk 5)

Packet: `none_05.jsonl`. Claims read: 146 (142 established, 4 refuted). Fields covered: 16.
Current schema text for this part, in one or two sentences: Untied claims have no home section. This chunk is skimmed for new parts, new guardrails, or section 4b Not-to-add entries; most rows confirm G4, G9, G7/G8 measurement hygiene, or are human-only / training-only with no scaffold change.

## (a) What the evidence says

### A1. Role or expertise personas do not raise factual accuracy on average.
- Evidence: Zheng et al. 2024: 162 personas, 4 open LLM families, 2,410 MMLU questions; persona including expertise-domain roles did not improve over no persona on average; best-per-question was about as good as random (E08.02-K21). Same result: personas lower reasoning accuracy (80% of personas biased for ChatGPT-3.5) and explain under 10% of annotation variance (F03.02-K13). Multi-Persona debate was weakest by default (about 7% below Medprompt) though it could win after tuning (F03.06-K13). Game steerability by fair personas is not an accuracy gain (E18.07-K15).
- Type: FM, OL. Compute: not compute-matched (persona vs none compared; tokens not stated as matched).
- Bearing on the schema: supports G4 (no persona voters); goes beyond it toward a clear 4b ban on role personas as accuracy tools.

### A2. Multi-agent debate and orchestrated multi-agent RCA fail to beat cheaper single-agent baselines.
- Evidence: multi-agent debate often fails to beat chain of thought or self-consistency at higher cost (E13.03-K11). Westermo exploratory RCA: neither single-agent nor orchestrated multi-agent showed a consistent practitioner-rated quality advantage; the single agent was faster and cheaper (2 failure scenarios, 6 practitioners, 120 runs) (E08.02-K25).
- Type: FM, OL. Compute: not compute-matched (E08.02-K25 cost noted qualitatively; E13.03-K11 cost higher but match type not stated).
- Bearing on the schema: supports G9 and section 1 (one agent).

### A3. Classical design ideation catalogues (TRIZ, morphological box, PSN) lack controlled quality gains.
- Evidence: TRIZ founding patent counts and matrix derivation could not be verified; it is a patent-derived catalogue of reframes, not a tested theory of thought (E07.03-K01). Recent TRIZ-with-LLM chapters gave no controlled numbers; listed gaps remain unmeasured (E07.03-K29). No controlled effect size that a morphological box raises idea quality over free ideation; Daly 2016 and Field 2011 show no advantage on fluency or flexibility (E07.04-K04). Problem-Solution Network papers are illustrations or case studies with no control arm (E07.05-K20).
- Type: TH, H, OL (era of controlled studies not frontier-reasoning). Compute: not compute-matched.
- Bearing on the schema: Not-to-add as default operators; any reframe must pay at equal tokens (G7).

### A4. Premortem and scenario-planning scaffolds have no controlled outcome evidence at scale.
- Evidence: premortem never formally evaluated against overconfidence; Roose 2023 had no control arm (E12.05-K07). The repeated "30% better at correctly identifying reasons" figure is not in the 1989 abstract (E12.05-K02). No controlled study that LLM scenarios improve decision quality (E17.03-K20). Shell-style scenario evidence is anecdotal; no controlled firm-performance effect size (E17.01-K01). Critique assistance finds flaws (+50%; CriticGPT preferred 63% and 80%) but also hallucinates (E12.05-K18). NDM methods lack direct LLM tests beyond Kopka and Feufel (E13.06-K13).
- Type: H, TH, OL, FM (critique-assist). Compute: not compute-matched.
- Bearing on the schema: Not-to-add as default states or operators; hypothesis-generator only until equal-token win.

### A5. Citation disruption (D / CD) scores are unfit as agent rewards or novelty judges.
- Evidence: D needs about 10 years to settle, depends on reference-list length, and gives implausible country rankings (Iraq 57.5%, Nigeria 56% vs China 26.9%) (E15.02-K06). Validity mixed: Nobel means 0.236 vs 0.239, p=0.898; Science Breakthrough AUC below 0.5 (E14.05-K07). Zero-shot LLM rater AUC 0.42 vs alternative 0.83 (E15.02-K22). Decline may be partly artefact of citation growth and windowing (E14.05-K06); Park reply still finds CD5 -15.53 percentile points after exclusions, and decline reproduces across databases (E15.06-K01, E15.06-K02). Small-team D advantage flips at a 5-year window and when reference counts are equalised (E15.02-K08). Citations beat disruption on honored-paper AUC (0.953 vs 0.878) (E15.06-K10). Journal-pair novelty pseudo R2 0.33% (E14.01-K07).
- Type: H / bibliometrics (not LLM scaffold trials). Compute: not compute-matched.
- Bearing on the schema: strengthens G8; Not-to-add D-like scores as reward or selector.

### A6. Prompt-only intrinsic self-correction stays weak; training-only gains are not scaffold proof.
- Evidence: multi-turn RL / SCoRe gives the first significantly positive intrinsic self-correction on MATH (60.0 to 64.4, +4.4; correct-to-incorrect flips 15.8% to 1.4%); prompting and offline SFT variants give negative or small deltas (base -11.2; Self-Refine -1.0; STaR base-data -14.2; Pair-SFT +1.8); needs weights, so not a scaffold (E13.07-K12).
- Type: FM, OL. Compute: not compute-matched as equal-token scaffold arms (training vs prompt comparison).
- Bearing on the schema: supports 4b unstructured self-reflection ban; ceiling reference only.

### A7. Benchmark and measurement hygiene: leakage, weak tests, and proxy scores inflate agent numbers.
- Evidence: SWE-bench+: 32.67% of successes had solution leakage and 31.08% passed on weak tests; filtered resolution fell from 12.47% to 3.97% (E09.03-K16). Endsley SA-performance association overstated when filtering to significant effects (r 0.46 vs all-effects r 0.29) (E10.06-K17). Business-sim benches have large run-to-run and backbone variance (E17.05-K24). Human vs LLM code attention agree poorly (22% of methods correlated; rho -0.13 with summary quality) (E09.05-K06).
- Type: FM, OL, H. Compute: not compute-matched.
- Bearing on the schema: logging / eval practice; report on contamination-filtered or post-cutoff sets; score by outcomes not attention or SA proxies.

### A8. Refuted human effects that must not drive schema design.
- Evidence: backfire effect (corrections strengthening the false belief) is not supported; a large replication found none (E10.03-K07, status refuted). Google Stroop / "Google effect" priming failed to replicate (Hesselmann N=89, BF01 5.07; Camerer project; SSRP); original has sample-size and post hoc word-selection issues (E13.04-K20 refuted; F02.03-K13 refuted; F02.09-K28 established restatement). AlShebli 2020 mentor hub claim was retracted and is not usable counter-evidence (E15.05-K07, status refuted).
- Type: H. Compute: not compute-matched.
- Bearing on the schema: do not add correction-fear, web-access priming, or retracted-mentorship mechanisms.

### A9. Frame pipelines, blending, image schemas, and force-dynamics operators lack predictive LLM tests.
- Evidence: frame activities are not cleanly ordered; do not hard-code an order (E10.01-K04). Blending is hard to falsify and lacks large replications (F01.02-K04, F01.03-K13, F01.02-K07, F01.04-K12). Image "blend" peaks have no text-reasoning test (F01.04-K13). Image-schema and force-dynamics scaffolds lack measured LLM gains (F01.11-K23, F01.07-K14). Macrocognition and Woods resilience framing are untested as controlled LLM arms (E13.05-K17, E13.08-K20).
- Type: TH, H, OL. Compute: not compute-matched.
- Bearing on the schema: Not-to-add as named operators; vocabulary only until equal-token ablation.

### A10. Curriculum-style ordering and many human-facing scaffolds do not transfer as agent defaults.
- Evidence: BabyLM curriculum learning (13 of 31 teams in 2023) gave no consistent gain over random order (F01.10-K12). Embodied-metaphor priming fails to replicate (OR=3.52 vs pooled OR=0.77) (F01.01-K07). Plain think-aloud leaves accuracy unchanged (r = -.03, 94 studies) (E09.10-K09); rubber-ducking has no control group (E09.10-K19). Human sensemaking UIs help small N=12-24 studies but are not agent accuracy tests (E10.04-K13, E10.05-K09, E10.05-K12, E10.07-K05). Published nudge effects exceed at-scale trials (8.7 pp vs 1.4 pp) (E18.05-K04).
- Type: H, OL, FM (UI tools). Compute: not compute-matched.
- Bearing on the schema: Not-to-add curricula, embodied priming, or rubber-duck steps; agent already writes (token cost is the narration).

### A11. Chess and forecasting give external ceilings, not new scaffold parts.
- Evidence: thinking helps chess (ChessQA +14.7; GPT-5 79.3% vs 44.0%) but no LLM beat a weak engine (E16.01-K12). Depth alone does not mark expertise; move quality does (E16.01-K03). Search-trace training with dead ends beats clean paths (Countdown 51.27% vs 25.73%) but needs weights (E16.01-K14). LLM forecasting trails superforecasters (0.096 vs 0.122) (E17.01-K07, F03.07-K19).
- Type: FM, H. Compute: not compute-matched for scaffold arms (thinking vs none reported; tokens not stated matched).
- Bearing on the schema: supports brief-thinking baselines and calibration checks; no new state.

### A12. Thin, human-only, or background rows that force no schema change.
- Evidence: math anxiety and tutoring effect sizes are human priors only (E06.09-K03, E08.07-K06). Fixation rates depend on denominator; do not use Rudolph's unverified figure (E10.03-K22). Story-model and legal-CBR formulas are unvalidated designs (E11.02-K02, E11.03-K01, E11.03-K21, E11.05-K02). Do not hard-code one Dung semantics (E11.06-K03). Large parole order effects need non-psychological explanations (E11.08-K02, E11.08-K03). Team cognition / TMS / Hong-Page are not scaffold laws (E13.03-K19, F02.11-K03, F03.06-K02). End-to-end AI Scientist finish rates stay low (E15.10-K12, F03.03-K14). HS-tree must use the 1989 correction (E08.06-K02). Shah novelty/variety scores are metrics, not operators (E07.09-K01).
- Type: H, TH, OL, FM. Compute: not compute-matched.
- Bearing on the schema: none forced; notes only.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | Is the scientific disruption decline real or artefactual? | Decline is largely or partly artefact of citation growth, reference length, windowing (E14.05-K06, E15.02-K08) | Decline survives exclusions and other databases; size depends on metric (E15.06-K01, E15.06-K02) | A has slightly more on artefacts; B has multi-database replication | Both recent; bibliometric not LLM | open on trend size; resolved for schema: never use D as agent reward (E14.05-K07, E15.02-K06, E15.02-K22) |
| 2 | Multi-persona debate after tuning | Default Multi-Persona weakest, about 7% below Medprompt (F03.06-K13) | Same protocol became best after tuning agreement intensity (F03.06-K13) | one claim, two conditions | 2024 LLM | Prefer G9 / no debate default. Rule: newer frontier evidence still lacks equal-token win over SC; keep debate out unless it beats self-consistency at equal tokens (E13.03-K11) |
| 3 | LLM asset-market bubbles | Most Claude-3.5 / GPT-4o runs price near fundamentals (MSE 0.54-26 vs human 429.8) (E18.07-K12) | Grok-2, GPT-3.5, Mistral-Large, Llama 3.1 70B, GPT-4o Mini can still bubble (E18.07-K12) | same claim | 2025-2026 models | open by backbone; not a schema lever |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| none_05-C1 | NOT-TO-ADD | 4b | Role, expertise, or social personas as accuracy or reasoning operators. Persona lines may steer social behaviour but do not raise factual accuracy on average. | E08.02-K21, F03.02-K13, F03.06-K13, E18.07-K15 | B | FM, OL | not compute-matched | One persona line vs none vs approach-split without persona labels, equal tokens on factual and reasoning sets; stays out unless persona wins accuracy. | SC46 |
| none_05-C2 | NOT-TO-ADD | 4b | Confirm G9: multi-agent debate, orchestrated multi-agent RCA, or Multi-Persona debate as default. Prefer one agent plus independent samples and a code check. | E13.03-K11, E08.02-K25, F03.06-K13 | B | FM, OL | not compute-matched | Debate or multi-agent RCA vs single agent vs self-consistency, equal total tokens; stays out unless multi-agent wins quality and cost. | - |
| none_05-C3 | NOT-TO-ADD | 4b | TRIZ contradiction matrices, morphological boxes, and Problem-Solution Networks as default ideation operators. Treat them as unpaid heuristics until each beats free listing at equal tokens. | E07.03-K01, E07.03-K29, E07.04-K04, E07.05-K20 | B | TH, H | not compute-matched | Named catalogue arm vs free listing vs verbalized sampling, equal tokens, blind novelty/validity; stays out unless catalogue wins. | - |
| none_05-C4 | NOT-TO-ADD | 4b | Premortem, prospective-hindsight, or Shell-style scenario funnels as default states or operators. Allowed only as optional hypothesis generators after a failed check, and only if they beat plain alternatives. | E12.05-K07, E12.05-K02, E17.03-K20, E17.01-K01, E13.06-K13, E12.05-K18 | B | H, TH, OL | not compute-matched | Premortem or scenario arm vs plain sampling vs best-of-N, equal tokens; keep only if confirmed-cause yield or decision quality rises without extra hallucinated flaws. | - |
| none_05-C5 | NOT-TO-ADD | 4b and G8 | Disruption index D, CD, DI, or journal-pair novelty as reward, selector, or proof of idea quality. Judge by run outcomes and checks. | E15.02-K06, E14.05-K07, E15.02-K22, E14.05-K06, E15.02-K08, E15.06-K10, E14.01-K07 | B | H | not compute-matched | Any D-like score vs outcome-checked quality on held-out tasks; stays out unless D predicts correctness better than the outcome check itself. | - |
| none_05-C6 | NOT-TO-ADD | 4b | Conceptual blending steps, image-schema tags, force-dynamics slots, or macrocognition / resilience frames as named operators without a measured ablation. | F01.02-K04, F01.02-K07, F01.04-K12, F01.04-K13, F01.07-K14, F01.11-K23, E13.05-K17, E13.08-K20, E10.01-K04 | B | TH, H, OL | not compute-matched | Named frame/blend/schema arm vs plain decomposition vs best-of-N, equal tokens; stays out unless the named arm wins. | - |
| none_05-C7 | NOT-TO-ADD | 4b | Few-shot curricula (easy-to-hard ordering), embodied-metaphor priming, or rubber-duck narration steps as required scaffold pieces. | F01.10-K12, F01.01-K07, E09.10-K09, E09.10-K19 | B | H, OL | not compute-matched | Curriculum or narration arm vs random order or silent short answer, equal tokens; stays out unless accuracy rises. | - |
| none_05-C8 | NOT-TO-ADD | 4b | Schema mechanisms that assume a backfire effect from corrections, or a Google Stroop / Google-effect priming benefit from web access. Both failed large replications. | E10.03-K07, E13.04-K20, F02.03-K13, F02.09-K28 | B | H | not compute-matched | No agent test required to keep the ban; if re-tested, correction-fear or priming arm must beat plain at equal tokens on our tasks. | - |
| none_05-C9 | ADD | section 6 logging / eval note | Report agent scores on contamination-filtered or post-cutoff sets when the domain has known leakage. Do not treat attention-alignment, SA proxies, or single-run business-sim ranks as proof. Prefer at least 3 runs and 2 backbones where variance is known high. | E09.03-K16, E10.06-K17, E09.05-K06, E17.05-K24 | B | FM, OL, H | not compute-matched | Same scaffold on leaked vs filtered splits; keep the note if filtered scores drop materially (as in SWE-bench+ 12.47% to 3.97%). | - |
| none_05-C10 | CHANGE | 4b unstructured self-reflection | Prompt-only intrinsic self-correction remains out. Training methods (SCoRe-style) that raise MATH 60.0 to 64.4 need weights and are not scaffold proof; use only as a ceiling reference. | E13.07-K12 | C | FM, OL | not compute-matched | Prompt self-refine vs fresh sample vs tool-grounded revise, equal tokens; keep 4b unless prompt self-refine wins without training. | - |

## (d) What stays as is

- G4 no persona or strategy voters on single-answer problems (E08.02-K21, F03.02-K13, F03.06-K13).
- G9 no debate; section 1 single agent with program-owned transitions (E13.03-K11, E08.02-K25).
- G7 equal-token pay-for-itself for any borrowed design method (E07.04-K04, E07.03-K01, E17.03-K20).
- G8 novelty by running, not by a model's or citation-score opinion (E14.05-K07, E15.02-K06, E15.02-K22).
- 4b unstructured self-reflection without external feedback (E13.07-K12).
- No new schema part is warranted; untied rows feed 4b, logging, and confirmations rather than a new state or guardrail number.

## Notes

- Claims in packet: 146. Claims cited in this file: 77.
- Subfield DEEP.md files opened: none.
- Four refuted claims handled as bans or drop-citations: backfire (E10.03-K07), Google Stroop (E13.04-K20, F02.03-K13), AlShebli retracted (E15.05-K07). Many remaining rows are human-only affect, legal theory, bibliometrics, or training ceilings. Strength A was not awarded: LLM rows with matched tokens are scarce in this chunk. SC46 covers persona-voter tension; this chunk's persona ban is about accuracy prompts, not approach-split selected by code.

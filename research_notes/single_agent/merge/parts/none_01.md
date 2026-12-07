# Part none_01: untied claims (chunk 01)

Packet: `none_01.jsonl`. Claims read: 147 (145 established incl. 1 established-negative, 2 refuted). Fields covered: 13.
Current schema text for this part, in one or two sentences: There is no `none` section in SCHEMA.md; these claims were left untagged. They mostly re-confirm G1–G12, S0–S9, O1–O8, or section 4b, or else name ideas that should stay off the schema.

## (a) What the evidence says

### A1. At matched total tokens, multi-agent splitting is not a general win and can hurt.
- Evidence: across 260 configurations the range is +80.8% (decomposable finance) to -70.0% (sequential planning), mean -0.3% (CI -58.7 to +77.2); SWE-bench slightly hurt (-2.1% to -14.9%) (A06.09-K23).
- Type: FM / LLM (era not stated). Compute: matched (tokens).
- Bearing on the schema: supports current text (G9 no debate; single-agent graph).

### A2. The bottleneck in LLM rule induction is proposing the right hypothesis, not refining a bad one; breadth beats refinement.
- Evidence: refinement rescued 4.3% of semantically wrong hypotheses (GPT-4o, 5,500 trials); N=1 never above 45.5% pass@2 on ARC-AGI-1 vs N=5 explorers at 57.5% (A01.02-K21).
- Type: FM / OL. Compute: not compute-matched (claim compares explorer count and pass@2, not equal tokens).
- Bearing on the schema: supports current text (S3 independent attempts and many draws then select; S5 at most 2 revise rounds).

### A3. Chain-of-thought gain concentrates on maths and symbolic items.
- Evidence: up to 95% of MMLU gain on questions with '=' (A02.09-K18).
- Type: LLM (era not stated). Compute: not compute-matched.
- Bearing on the schema: supports current text (S0 mode choice; G11/G12 spend briefly and by difficulty).

### A4. Incentive-like and emotion/valence prompt lines are uneven on older models and null on a 2026 frontier check.
- Evidence: EmotionPrompt relative gain 9.58 (Vicuna) down to 0.85 (GPT-4); tipping helped Llama-7B, minimal for ChatGPT, and a $1000 tip lowered accuracy vs smaller tips (A03.06-K23). NegativePrompt lifted older models (+12.89% Instruction Induction, +46.25% BIG-Bench) but a 2026 poster on five frontier models found positive minus negative +0.04 pp (CI -0.34 to +0.42) and both framings slightly below neutral (-1.3 to -1.4 pp, ns after Holm) (A05.10-K11). Disagreement rule: prefer the newer frontier null over older lifts.
- Type: OL, FM. Compute: not compute-matched (agent tests ask for equal tokens or length-matched neutrals; claims do not state that match).
- Bearing on the schema: goes beyond it; candidate for section 4b (do not add incentive or emotion text).

### A5. Role personas in system prompts do not reliably help and low-knowledge personas can harm.
- Evidence: best persona per question helps only if known in advance; automatic choice near random (162 roles, 2,410 MMLU questions); Prompting Science Report 4 (6 models incl. o3-mini and o4-mini; 198 GPQA and 300 MMLU-Pro; 25 runs) finds no consistent expert-persona gain and harm from low-knowledge personas (A05.10-K14).
- Type: FM, OL. Compute: not compute-matched.
- Bearing on the schema: supports G4 (no persona voters) and extends it to ordinary system-prompt personas; candidate for 4b.

### A6. Curriculum / easy-to-hard ordering gives no consistent gain in small-data LM training or few-shot prompts.
- Evidence: BabyLM 1 and 2, CLIMB, Opper, Chobey, Salhan mixed or null; easy-to-hard vs random no gain in 3 of 4 sources (many-shot: 3 of 54 significant; CDS E2H 4.54 vs random 4.62); ICCL +9% only for instruction-tuned and -7.16% for base (A07.09-K07). Eight independent sources.
- Type: OL, FM, TH (training and prompt). Compute: not compute-matched in the claim text (agent_test asks equal tokens).
- Bearing on the schema: goes beyond it; do not add curriculum ordering.

### A7. Unconscious-thought / distraction-instead-of-deliberation does not hold; lab incubation is a small noisy break effect, untested as an LLM break.
- Evidence: UTT meta g = 0.15, trim-and-fill g = 0.018 [-0.10, 0.14]; N=399 replication no advantage, BF 7.83 for null; second meta z = 0.35, p = .73 (A09.07-K06). Same pattern refuted again: N=399 accuracy 50.8/61.7% deliberation vs 55.4/65.1% distraction, p=.30; g to 0.018 after trim-and-fill (A12.08-K10). Lab incubation: 117 studies, mean d about 0.29 to 0.41, median N 25 (A09.07-K02); weighted d = 0.29 (CI 0.21 to 0.39), Q = 173.99 (A12.08-K02). No direct LLM incubation break found; nearest matched-token restart vs continue on MATH: continue won 9/9 (A12.08-K13).
- Type: H; LLM gap note (A12.08-K13). Compute: Bulut continue-vs-restart matched (tokens); human metas not compute-matched to an agent.
- Bearing on the schema: supports current 4b row "Incubation by distraction"; do not add an unconscious-thought stage.

### A8. Germane load as a separate measurable load type is not supported; three-way load self-ratings do not separate cleanly.
- Evidence: no germane-specific instructional effect in 25 years; 2019/2022 models fold it into redistribution (A08.05-K01). Authors dropped germane as a third additive component (A08.07-K02). ICL–ECL r+=.298 (k=25); ratings relate weakly to learning (r about .1 to .26) (A08.06-K02). GCL correlates only r=.17–.22 with retention/transfer (A08.05-K02).
- Type: H, TH. Compute: not compute-matched.
- Bearing on the schema: goes beyond it; do not add a germane budget or three-score load step (S0 already uses class pass rate, not self-rated load).

### A9. A single "inhibition" ability is poorly supported; practice on one control task barely transfers.
- Evidence: inhibition tasks barely correlate; stop-type and filter-type failures look separate (A07.06-K02). Eight days of Stroop cut conflicting-word naming 33.9% but did not remove interference; dual n-back in 40 adolescents cut anxiety (p=.03) but not ACS (p=.26) or flanker/go/no-go vs 1-back (A07.06-K10).
- Type: H. Compute: not compute-matched.
- Bearing on the schema: goes beyond it; do not add an inhibition operator or warm-up conflict drill.

### A10. Generic "be creative" / celebrity-persona lines do little; short explicit divergence prompts are a contested, not established, scaffold lever.
- Evidence: "be creative" left Earth-fruit reliance 66% vs 62% (ns); "think like Steve Jobs" GPT-4 pool similarity .368 vs .377; IDEAFix short divergence prompts ("wild", "unconventional", "think outside the box") matched or beat long creativity-method prompts on novelty, homogenization stayed (A09.06-K19). SC69 already flags not to list these as proven-useless without the divergence test.
- Type: H, OL. Compute: not compute-matched.
- Bearing on the schema: supports keeping creativity-training prompts off the default path (4b creativity methods); short divergence needs TEST-FIRST, not a decided ADD.

### A11. Model creativity judges agree with humans only moderately and miss context that moves human ratings.
- Evidence: six small commercial judges aggregate Pearson r=0.50 on 1,103 ideas (per model 0.41 to 0.52); they largely ignore contextual information that changes human ratings (N=1,195); one pairwise novelty judge on 30 MacGyver solutions hit Spearman 0.80, not directly comparable (A10.09-K26).
- Type: OL / LLM (era not stated), H. Compute: not compute-matched.
- Bearing on the schema: supports current text (G8 novelty by running; G5 code selects, blind judges).

### A12. Inside open models, content/plausibility routes can override form; content-stripped input is the reachable lever.
- Evidence: validity–plausibility cosine 0.48 to 0.64 vs 0.10 to 0.17 controls; debias vector CE 0.348 to 0.072; K-CAST up to 15 points; CoT alone 0.348 to 0.096 (A01.03-K13, A01.03-K38). Weight-space steering needs weights; text agent can only strip or mark content.
- Type: OL (open models). Compute: not compute-matched.
- Bearing on the schema: supports current text (S1 input hygiene).

### A13. Hands-on or interactive material does not reliably raise insight; physical-build steps are not an agent lever.
- Evidence: 2011 interactive effect failed in three experiments; 2026 study no gain from physical interaction on a pencil match problem (A12.01-K11).
- Type: H. Compute: not compute-matched.
- Bearing on the schema: goes beyond it; do not add a build-it-physically step (SCHEMA_CANDIDATES already notes no schema action).

### A14. Structural changes beat informational nudges; "think harder" is a weak framing fix.
- Evidence: nudge meta pooled d about 0.43–0.45 over 200+ papers and 2.1M people; structure nudges beat information or assistance (A03.06-K03). Framing not mainly fixed by style, numeracy or age (A03.04-K05). Speed/load manipulations for cooperation or moral judgment are weak (non-replication N=3,596; load meta g=0.06, trim-and-fill g=-0.02) (A03.09-K10).
- Type: H. Compute: not compute-matched.
- Bearing on the schema: supports 4b (slow-down / checklists / unstructured reflection) and program-side structure over prompt pep-talks.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | Emotion or valence prompt lift | Older models show EmotionPrompt or NegativePrompt lifts (A03.06-K23, A05.10-K11) | 2026 frontier poster: valence null, both framings slightly below neutral (A05.10-K11) | Side A cites more older sources; frontier check is one poster | Newer frontier null favoured by disagreement rule | Prefer null for frontier; NOT-TO-ADD incentive or emotion text |
| 2 | Incubation or distraction break | Lab incubation small positive d about 0.29 (A09.07-K02, A12.08-K02) | Unconscious-thought / distraction advantage fails replication and trim-and-fill (A09.07-K06, A12.08-K10); LLM break untested and continue beat restart at matched tokens on MATH (A12.08-K13) | Side B has strong replications; incubation metas are large but heterogeneous | Replication and matched-token LLM nearest test favour Side B for distraction; incubation stays human-only and small | Keep 4b incubation-by-distraction; no unconscious-thought stage; no decided break step |
| 3 | Generic creativity prompts | "be creative" and celebrity persona near-null (A09.06-K19) | Short explicit divergence prompts matched long method prompts on novelty (A09.06-K19); SC69 | Same claim carries both sides | Contested within one evidence cluster | No 4b row that calls all divergence text useless; keep long creativity methods in 4b; TEST-FIRST short divergence vs plain sampling |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| none_01-C1 | NOT-TO-ADD | 4b | Incentive, tip, emotion or valence prompt lines. Effects are uneven on older models and null or slightly harmful on a 2025–2026 frontier check; incentives for LLMs are prompt text, not payoffs. | A03.06-K23, A05.10-K11 | B | OL, FM | not compute-matched | Neutral prompt vs length-matched incentive or emotion line on a held-out set at equal tokens; keep the 4b ban unless the line beats plain sampling on frontier models. | - |
| none_01-C2 | NOT-TO-ADD | 4b | Expert or role personas as system prompts for accuracy. Automatic persona choice is near random; low-knowledge personas can harm; no consistent expert-persona gain including o3-mini and o4-mini. | A05.10-K14 | B | FM, OL | not compute-matched | Fixed expert persona vs plain system prompt at equal tokens on GPQA or MMLU-Pro style items; keep out unless persona wins. | SC46 (G4 related) |
| none_01-C3 | NOT-TO-ADD | 4b | Curriculum or easy-to-hard ordering of few-shot exemplars or training-style curricula as a schema step. Ordering gave no reliable gain over random across many sources. | A07.09-K07 | B | OL, FM | not compute-matched | Simple-to-complex vs random exemplar order at equal tokens and equal exemplar count; keep out unless order wins. | - |
| none_01-C4 | NOT-TO-ADD | 4b | A germane-load budget, three-way load self-rating, or germane operator. Germane is not a separable measurable load type; ratings track learning weakly. | A08.05-K01, A08.05-K02, A08.06-K02, A08.07-K02 | C | H, TH | not compute-matched | One-number difficulty or token-count proxy vs three-way load ratings as a control signal at equal tokens; keep three-way load out unless it improves accuracy over class pass rate alone. | - |
| none_01-C5 | NOT-TO-ADD | 4b | An inhibition or attentional-control operator, or warm-up conflict drills. Inhibition is not a stable unitary trait; practice on one control task does not transfer. | A07.06-K02, A07.06-K10 | C | H | not compute-matched | Combined ignore guard vs separate stop and filter guards, and warm-up drill vs none, at equal tokens; keep out unless a guard wins on a held-out conflict task. | - |
| none_01-C6 | NOT-TO-ADD | 4b | Multi-agent splitting as a default memory or working-memory fix. At matched tokens it is not a general win and can hurt sequential tasks. | A06.09-K23 | B | FM | matched (tokens) | One agent with a state note vs a second agent on decomposable vs sequential tasks at equal total tokens; keep single-agent default unless split wins on the target class. | - |
| none_01-C7 | NOT-TO-ADD | 4b | Hands-on or physical-build steps for insight. Interactive material failed replication; not an LLM scaffold lever. | A12.01-K11 | C | H | not compute-matched | Not agent-testable as physical interaction; do not add. Optional: diagram or photo re-encode vs plain text at equal tokens if perception change is claimed. | - |
| none_01-C8 | CHANGE | 4b incubation row | Keep and slightly tighten: incubation by distraction and unconscious-thought stages stay out; lab incubation d about 0.29 is small and heterogeneous, LLM breaks untested, and continue beat restart at matched tokens on MATH. | A09.07-K06, A12.08-K10, A09.07-K02, A12.08-K02, A12.08-K13 | B | H, FM | matched (tokens) for continue-vs-restart; human metas not matched | Same prompt and tokens with vs without a reset-and-return or off-topic filler on insight items; keep 4b unless break beats continue and plain sampling. | - |
| none_01-C9 | TEST-FIRST | 4b / open mode prompts | Short explicit divergence prompts (wild, unconventional) versus plain sampling; do not treat generic be-creative or long creativity-method prompts as established wins. | A09.06-K19 | C | H, OL | not compute-matched | Short divergence line vs plain sampling vs long creativity-method prompt at equal tokens on open tasks; add only if divergence beats plain sampling without collapsing diversity. | SC69 |

## (d) What stays as is

- G9 no debate / single agent: multi-agent splitting mean near zero at matched tokens (A06.09-K23).
- G4 no persona voters; G5/G8 code selects and generator never final-selects novelty: persona prompts weak (A05.10-K14); creativity judges only moderate with humans (A10.09-K26).
- G11 think briefly and G12 spend by difficulty; S0 mode choice: CoT gain concentrated on maths/symbolic (A02.09-K18); reasoning helps insight riddles but often leaves a large human gap (A02.06-K21: non-reasoning 7.6% vs reasoning 17.6% vs human 52.9% on NazoNazo subset).
- S1 input hygiene: content routes can override form; strip or mark suggestive content (A01.03-K38, A01.03-K13).
- S3 fresh independent attempts and many draws then select; S5 at most 2 revise rounds: hypothesis generation is the bottleneck; refinement rescued 4.3%; N=5 explorers beat N=1 (A01.02-K21).
- Section 4b already: slow-down / analytic instructions (A03.04-K05, A03.09-K10); unstructured self-reflection and bias checklists (same cluster); incubation by distraction (A09.07-K06, A12.08-K10); creativity training methods as prompts (A09.06-K19 with SC69 caveat); verbal confidence to stop (A04.03-K10, A04.06-K14: prompting alone weak; finetuning out of scope).
- No new state, operator, or guardrail invented from this packet: human-only, training-only, white-box, or benchmark-design claims (Wason baselines, prospect-theory lambdas, ANT scores, deliberate-practice variance, Wallas stages, structure-mapping rivals, and similar) do not justify a new schema part without multi-claim scaffold support.

## Notes

- Claims in packet: 147. Claims cited in this file: 31.
- Subfield DEEP.md files opened: none.
- Untied chunk: much mass is human psychometrics, load, attention, deliberate practice, or training outside a no-training scaffold. Strongest schema-facing LLM results: A06.09-K23 (matched tokens), A01.02-K21 (breadth vs refine), A05.10-K14 (personas), A07.09-K07 (curriculum), A05.10-K11 (frontier valence null). One `established-negative` (A08.09-K22) counted with established. Refuted: A01.08-K26, A12.08-K10.

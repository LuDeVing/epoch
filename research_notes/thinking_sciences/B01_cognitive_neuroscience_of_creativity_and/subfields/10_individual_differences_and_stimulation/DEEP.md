# Individual differences and stimulation: deep document

*Subfield B01.10. Evidence files: evidence_a-d.jsonl (ids a01-a28, b01-b28, c01-c29, d01-d15). Claims: claims.jsonl (K01-K27). Critique: critique.md. Role for our agent: background, with a few usable design hints from the LLM sections.*

## 1. What it is

This subfield asks two linked questions about human creativity.

1. Who is more creative, and why? The main candidate traits are general intelligence (IQ) and openness to experience (with its sub-trait Intellect).
2. Can we raise creativity by acting on the brain? The main tool is transcranial direct current stimulation (tDCS), a weak current (1.5 to 2 mA, about 20 minutes) over the scalp. A few studies use random noise stimulation (tRNS).

Both questions matter to us only by analogy. Our agent has no IQ and no scalp. But the literature gives three things.

- **Priors on effect size.** Even the best-studied trait (IQ) explains only 3 to 6 percent of creativity variance in raw data. Single tDCS effects are small and often fail to repeat. We should expect the same fragility in our own agent tests.
- **A scoring warning.** How creativity is measured changes the answer a lot (fluency vs originality).
- **One design idea.** tDCS results suggest that idea generation and idea selection rely on different brain mechanisms. That supports keeping generation and selection as separate steps in the schema.

The LLM literature (section 6) is the part with direct agent relevance: LLMs match the human average on originality but are far more alike each other, and a few cheap tricks (earlier answers kept in context, asking for a set with probabilities) restore diversity.

Not covered here (other subfields): sleep and insight, curiosity in RL, theory of mind, LLMs as cognitive subjects in general, precision weighting. Earlier B01 documents cover default-mode and executive networks, remote associates and insight; we only link to them.

## 2. History and theories in depth

### 2.1 Intelligence and creativity

- **Guilford (1950s to 1970s)** separated divergent production (many answers) from convergent production (one right answer). Guilford and Christensen (1973) looked at 25 semantic tasks and found triangular scatterplots in 20 of them: low-IQ people were never highly creative, high-IQ people ranged from low to high [b10]. That is the "necessary, not sufficient" picture.
- **Threshold hypothesis (Guilford 1967; Torrance).** Creativity needs IQ up to about 120. Above that, IQ stops helping. Tested with a split at IQ 120 (z = 1.33).
- **Kim (2005) meta-analysis.** Mean r = .174. Below IQ 120 r = .235, above 120 r = .201. No threshold [a02, b04].
- **Jauk, Benedek, Dunst, Neubauer (2013).** Used segmented regression instead of a fixed split. Found breakpoints, but not at 120 and not the same for each score. Fluency 86.1, top-2 originality 104.0, average originality 119.6 (not significant, Davies p = .14). Creative achievement had no threshold [b06]. Below IQ 104 IQ was the best predictor (beta .37); above 104 openness was (beta .25, IQ .14, p = .06) [b07].
- **Weiss, Steger, Schroeders, Wilhelm (2020).** Two datasets (N = 456, r = .19; N = 438, r = .27) and three methods (Breusch-Pagan, segmented regression, local structural equation models). No threshold; the relation looked linear [b08]. They point out that published breakpoints sit anywhere from z = -1.00 to 1.33 [b28].
- **Karwowski et al. (2016).** Necessary Condition Analysis across 8 studies (total N about 12,255, snippet only) found an empty upper-left corner, i.e. creativity without intelligence is rare [b05].
- **Gerwig et al. (2021) meta-analysis.** The current best estimate. 112 studies, 849 correlations, N = 34,610, r = .25 [.21, .30] [b01]. Detailed in section 3.
- **Karwowski et al. (2021) meta-analysis.** For real-world creative achievement (not tests) the link is weaker: r = .16 [b09].
- **Chiang et al. (2026).** 9,358 Hong Kong students, 12 cohorts: linear r = .123; one data-driven breakpoint near IQ 102 with a flatter slope above it [a04].

Reading of the history: the "IQ 120" version is dead. A softer "necessary, not sufficient" or "diminishing returns above about 100 to 120" remains possible but depends on method [K04, K05].

### 2.2 Personality: openness and Intellect

- Openness/Intellect is the Big Five trait most tied to creativity. It has two aspects: Openness (aesthetic, imagination) and Intellect (ideas, abstract thought).
- **Kaufman et al. (2016):** four samples, N = 1,035. Openness predicts creative achievement in the arts; Intellect predicts it in science; part of Intellect's link to science runs through cognitive ability and divergent thinking [a07, opened:false].
- **Wan et al. (2025):** replication in 1,345 Chinese students. Arts achievement correlated .283 with Openness/Intellect and .281 with Openness; science achievement .080 with the composite and .149 with Intellect. Left inferior frontal gyrus grey matter partly mediated Intellect's link to science [a08, a09].
- **Jauk (2013):** openness beats IQ as predictor above IQ about 104 [b07]. This is the "ability sets a floor, personality drives the rest" picture.

### 2.3 Brain stimulation

- **Cerruti and Schlaug (2009)** (as described in a review): anodal left DLPFC tDCS improved Remote Associates scores; cathodal and right DLPFC did not [a24, opened:false].
- **Hypofrontality / "defocus" theory (Chrysikou, Thompson-Schill).** Lower prefrontal control may help idea generation, because the frontal lobe suppresses uncommon associations. So cathodal (inhibiting) stimulation of left PFC should help generation, and anodal (exciting) stimulation of left DLPFC should help selection. Evidence: cathodal left PFC (F7) made uncommon uses faster with fewer omissions [a10]; Chi and Snyder used cathodal left ATL with anodal right ATL to help matchstick insight and the nine-dot problem [a10].
- **Mayseless and Shamay-Tsoory (2015):** cathodal left IFG with anodal right IFG raised AUT fluency and flexibility, not originality; unilateral follow-up failed; N = 30 per experiment [a25].
- **Green et al. (2015), Zmigrod et al. (2015), Colombo et al. (2015)** reported benefits with anodal left DLPFC or frontopolar stimulation under conditions (creative cue, priming) [a11, a26, a27, b14].
- **Counter-evidence:** Chrysikou (2021b) found anodal left PFC raised appropriateness and lowered novelty (opposite sign to the hypofrontal story) [a16, opened:false]. Pena (2022) found tDCS null on AUT and RAT [b15].
- **Meta-analyses (2022 to 2026)** do not agree (section 5).

### 2.4 Individual differences in the response to stimulation

Lucchiari et al. (2018) propose a transient "creativity-on" state and say stable traits such as sensory sensitivity change the response [a17]. Khalil et al. (2023) showed mindset moderating the IFG montage effect on fluency and flexibility (N = 40) [a14].

## 3. Core findings with exact numbers

Status key: established, single-source, contested, human-only (does not apply to LLMs directly). Evidence ids in brackets.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| IQ and divergent thinking correlate modestly (corrected) | r = .25 [.21, .30]; 112 studies; 849 effect sizes of 1,293 retained after fluency-contamination filtering; N = 34,610; I2 = 92%; trim-and-fill .27 | Gerwig 2021 [b01] | established, human-only |
| Earlier estimate | r = .174 (Kim 2005); Gerwig re-run of pre-2005 data .19 uncorrected, .26 corrected | Kim 2005 via Gerwig [b04] | established |
| Scoring changes the link | fluency .20 (k = 564); originality/quality .31 (k = 190); composite .37 (k = 73, not robust) | Gerwig 2021 [b02] | single-source (one meta-analysis) |
| Instruction x scoring | be-creative + originality .34; be-fluent + originality .26; be-fluent + fluency .22 | Gerwig 2021 [b02] | single-source |
| Age and sex moderators | age beta .01 (z = 6.93); all-male .34, mixed .26, all-female .17 (gender beta -.17, z = -5.09); mean sample age 20.4 | Gerwig 2021 [b03] | single-source |
| Latent-variable IQ-creativity links are larger | r = .46 (Karwowski 2018), .45 (Nusbaum and Silvia 2011), .51 (Benedek 2012), .40 (Weiss 2020a) vs raw .17 | Weiss 2020 [b27] | established |
| IQ predicts real-world creative achievement weakly | r = .16 [.12, .19] (about .21 corrected); 30 studies; 117 effects; N = 21,748; science .19, arts .09, everyday .06; Egger p = .37 | Karwowski 2021 [b09] | single-source |
| IQ 120 threshold not supported (Kim) | r = .235 below 120, .201 above | Kim 2005 [a02] | established (not supported) |
| Threshold: breakpoints vary by score | fluency 86.1; top-2 originality 104.0 (r .38 below, .14 above); average originality 119.6 (p = .14); N = 297 | Jauk 2013 [b06] | contested |
| No threshold, linear | N = 456, r = .19; N = 438, r = .27; Breusch-Pagan p = .42 and .28; only 47 and 43 cases above z = 1.33 | Weiss 2020 [b08] | contested |
| Large sample, break near IQ 102 | N = 9,358; linear r = .123; partial R2 = .007; slope .1034 below 102, change -.0755 above; sup-Wald 11.33, bootstrap p = .010 | Chiang 2026 [a04] | contested |
| Chinese Raven study breaks | about 109 (fluency, flexibility); about 117 (originality) | cited in Chiang 2026 [a05] | contested (second-hand) |
| Triangular scatterplots | 20 of 25 Guilford tasks; 8 NCA studies, N about 12,255 | b10; b05 | contested |
| Openness above IQ about 104 | below 104: IQ beta .37, openness .12 ns, conscientiousness -.21; above 104: openness beta .25, IQ .14 (p = .06); R2adj .17 vs .07 | Jauk 2013 [b07] | single-source |
| Openness vs Intellect by domain | Openness-arts .281, Intellect-science .149, composite-science .080; N = 1,345 | Wan 2025 [a08] | established (two samples) |
| tDCS: best multi-montage test | 246 participants, 4 experiments, 12 montages, 1.5 mA, 20 min; only cathodal left ventrolateral PFC raised fluency of uncommon uses; no originality change; task x stimulation F(2,54) = 5.58, p = .006, eta2 = .17 | Chrysikou 2021 [a12] | established (single large lab study) |
| tDCS: bilateral IFG | N = 30 per experiment; fluency and flexibility up, originality not; unilateral follow-up failed | Mayseless 2015 [a25] | single-source |
| tDCS: priming interaction | N = 45, about 7 to 8 per cell; anodal + divergent prime mean 90.60 (SD 36.38) vs sham + prime 45.08 (SD 14.64); F(2,37) = 3.16, p < .05; post hoc p = .06 | Colombo 2015 [b14] | single-source, weak |
| tDCS failure | N = 66 (22 per group); tDCS not better than sham; tRNS better on picture-completion fluency (p = .012) and originality (p = .010); group F = 3.35, p = .042; no effect on AUT or RAT | Pena 2022 [a13, b15] | single-source |
| tDCS: mindset moderates | N = 40; AUT fluency and flexibility, not originality | Khalil 2023 [a14] | single-source |
| tDCS meta-analysis (large) | 145 studies, 8,399 adults aged 18 to 40; only anodal left lateral frontal tDCS promoted creativity (p < .01); same site helped semantic, episodic, working-memory, selection tasks. Preprint: 152 studies, 591 effects, 77.7% frontal | Chan 2025 [d09, d10] | contested (no pooled g or I2 seen) |
| tDCS meta-analysis (small) | preprint: 34 studies, 97 effects, N = 1,574 (84 excitatory, 13 inhibitory); small positive effect on divergent and convergent; 2026 journal version reported convergent only (snippet) | Chen 2022/2026 [d11, b11] | contested |
| Earlier NIBS meta-analysis | effect 0.34 real vs sham (snippet) | b13 | single-source, snippet |
| LLM vs human originality (individual) | AUT .711 vs .696 (effect 0.1); FF .603 vs .637 (humans higher, 0.52); DAT .801 vs .753 (0.77); 22 LLMs, 102 humans | Wenger and Kenett [b18, c20] | established |
| LLM homogeneity | population variability AUT .459 vs .738 (effect 2.2); FF .534 vs .835 (2.0); DAT .665 vs .819 (1.4) | Wenger and Kenett [b18] | established |
| "Be creative" prompt effect | AUT originality .711 to .733 (more creative) to .754 (very creative + reward); variability .459 to .503 to .576; humans .738 | Wenger and Kenett [b19] | established |
| Few LLM answers reach the human top tail | 3 of 1,061 responses (0.28%) in human top 10%; 14 LLMs; no gain over 18 to 24 months | Haase 2025 [a20] | established |
| GPT-4 on DAT | 89.1 (above 96.1% of humans); GPT-3.5 80.8; a WordNet random sampler also beat most humans | Chen and Ding 2023 [c04] | established |
| Cross-task percentile | five LLMs 46th percentile; Claude and GPT-4 52nd; GPT-3.5 37th; divergent 55th; problem solving 59th; writing 25th; 467 humans | Sun 2024 [c01] | single-source |
| Many samples = more people | ten LLM answers equal 8 to 10 humans; two extra LLM answers about one extra human | Sun 2024 [c03] | single-source |
| Effect size varies with scoring and fluency control | Hubert g = 2.61 (AUT originality), Koivisto g = 0.70 (fluency matched), Bellemare-Pepin DAT g = 0.52, Grassini figural subjective creativity g = -1.31 | Huang 2026 review [c15] | contested |
| Temperature | weak link to novelty, moderate link to incoherence; benefits small and mostly for weaker models | Peeperkorn 2024 [d12]; Chen and Ding [c04]; Sun [c02] | established |
| Big Five and LLM creativity | openness tau = .033 (p = .61); self-efficacy .44, EI .38, conscientiousness .37, agreeableness -.37 | Zhao 2024 [b20, c08] | single-source |
| Openness is hardest trait to steer | Spearman target vs observed .47 (Flan-PaLM 540B), .76 (Llama 2-Chat 70B), .84 (Mixtral), .82 (GPT-4o) | Serapio-Garcia [c09] | established |
| Human-AI writing | novelty +5.4% (1 idea), +8.1% (5 ideas); low-DAT writers +6.3% and +10.7%; stories more similar (b = .871, .718) | Doshi and Hauser 2024 [c19] | established (one large RCT, N = 293) |
| Assistance does not carry over | test-phase originality H(2) = 9.14, p = .010; strategies group worse than no-LLM (p = .009); diversity H(2) = 7.71, p = .021; 1,100 people | Kumar 2025 [b23, c18] | single-source |
| Memory of earlier answers restores diversity | in-context regeneration roughly matched 8 human authors on three frontier models; system prompt marginal | NoveltyBench [d06] | established for short answers |
| Verbalized Sampling | diversity 1.6 to 2.1x; poem 1.90 direct vs 2.39 VS; story 2.74 vs 3.06; joke 1.83 vs 3.01; recovers 66.8% of base-model diversity; larger models gain 1.5 to 2x more | Zhang 2026 [d07] | single-source |
| Over-generation ceiling | of 4000 seed ideas per topic about 5% (about 200) unique at cosine .8 | Si 2024 [d02] | single-source |
| LLM judges near chance | best LLM evaluator 53.3% vs expert inter-reviewer 56.1% (chance 50%) | Si 2024 [d03] | established |
| Idea novelty vs executed quality | AI ideas lose 1.05 to 1.98 points after execution; human about 0 to 0.63; N = 43 projects | Si 2025 [d04] | single-source |
| Multi-agent teams | LLM teams creativity 0.297 vs human teams 0.151, d = 1.50; personas not helpful (F = 2.09, p = .124) | Hu 2026 [c24] | single-source |
| Generate vs select split in agents | ReDNA 27/56 (48.2%) to 38/56 (67.9%) on MUTATE | Park 2026 [c25] | single-source |
| Direct weight steering | DAT up to +14 human percentile points; human eval N = 720 | CreativityNeuro [c22] | single-source |

## 4. Mechanisms and models

### 4.1 Why IQ links to creativity (human)

Three explanations compete. All are testable in principle; none is settled.

1. **Shared executive resources.** Working memory, fluid reasoning and cognitive control help to generate, hold and check ideas. Evidence: IQ link grows when scoring emphasises quality and originality (r .31) over raw fluency (.20) [b02]; latent-variable correlations of .40 to .51 [b27]. Implementation analogue: a generator plus a checker that must keep several candidate ideas alive.
2. **Necessary-not-sufficient floor.** Low IQ caps the high end of creativity; high IQ does not guarantee it. Evidence: triangular scatterplots [b10, b05]. Analogue: a model below some ability cannot be scaffolded into high-originality output.
3. **Measurement artefact.** Raw scores are noisy; correcting for unreliability lifts r from .17 to .25 and latent models to about .45. Whatever the link is, test reliability shapes it. Analogue: our originality scores (LLM judge, embeddings) are noisy; single-run differences are unreliable.

### 4.2 Why openness matters

Openness/Intellect is about a tendency to explore ideas and take in new information. Jauk's data say it adds beyond IQ mostly above IQ about 104 [b07]. Mechanism sketch: ability supplies the capacity, openness supplies the exploration drive. In an agent this corresponds to how widely the generator explores before it commits. The LLM data say that a "be open" persona does not reliably move that (tau = .033) [b20].

### 4.3 tDCS mechanism (what an engineer should take)

- Anodal current raises the firing probability of cortex under the electrode; cathodal lowers it. Effects are small, polarity depends on task state, and cells that are already active respond differently.
- The generation-selection account: left ventrolateral/inferior frontal cortex helps pick among competing candidates and suppress dominant ones [a10]. Lowering it (cathodal) frees weaker, remote associations, which raises the number of uncommon ideas (fluency) [a12]. Raising left DLPFC (anodal) helps select the best candidate [a10, d09].
- Modern view [d09]: creativity gains from anodal left lateral frontal tDCS come with gains in general tasks (semantic retrieval, episodic retrieval, working-memory manipulation, response selection). Creativity is assembled from general-purpose processes, not a special "creative module".
- Pseudo-implementation for an agent: two separately prompted calls. G-call: "list many candidate ideas, no filtering, no judging". S-call: "given this list, check each against constraints X by running or testing, and keep the best" (selection done in code where possible, per G5/G8). The tDCS data predict that mixing the two roles in one call hurts generation fluency.

### 4.4 LLM-side models

- **Homogeneity from alignment.** Alignment tuning lowers token entropy and builds attractor states [d14]. In co-writing, tuned InstructGPT lowered diversity but base GPT-3 did not [d13]. So low diversity is mostly a post-training effect.
- **Sampling is not a creativity dial.** Temperature changes surface variety, not structure [d12, c02]. Verbalized Sampling works because the model is asked for a distribution over answers rather than the single mode [d07].
- **Context memory as diversity engine.** Keeping prior answers in context forces the model to move away from them [d06]. This is the cheapest LLM analogue of "novelty search with an archive".
- **Weight steering as "stimulation".** Sparse weight perturbation from contrastive creative prompts (CreativityNeuro) raised DAT by up to 14 human percentile points [c22]. A scaffold-only agent cannot use this.

## 5. What holds up

### 5.1 Replications and meta-analyses

- **Held:** modest positive IQ-DT correlation (Kim .17; Gerwig .25; consistent direction across 112 studies). Weak IQ-achievement link (.16) [b09].
- **Held:** no fixed IQ 120 threshold (Kim, Weiss, Chiang all fail to find it) [a02, b08, a04].
- **Held with caveat:** Openness predicts arts and Intellect predicts science (Kaufman 2016, Wan 2025, two cultures), though effect sizes are modest (.08 to .28) [a08].
- **Held in LLMs:** the average LLM is as original as the average human; population-level diversity is much lower (Wenger, Hubert-type studies, Haase, Hivemind, NoveltyBench) [b18, a20, d06, d08].

### 5.2 Failures and fragile results

- **tDCS primary studies are small.** N per cell 7 to 22; typical total N 28 to 72 [a17]. Colombo's effect has borderline post-hoc p = .06 [b14]. Pena found no tDCS effect [b15]. The largest test (N = 246, 12 montages) found one effect (fluency, cathodal left ventrolateral PFC) and no originality effect [a12].
- **Same lab, opposite sign:** Chrysikou 2017 (cathodal helps generation) vs 2021b (anodal left PFC raised appropriateness, lowered novelty) [a10, a16].
- **Meta-analyses conflict** on divergent thinking: Chen 2026 (convergent only, snippet), Chen preprint (both), Chan 2025 (creativity gain only for anodal left lateral frontal, p < .01, abstract only) [b11, d09, d11]. We saw no pooled g or heterogeneity.
- **Threshold evidence is method-dependent:** same-field breakpoints from 86 to 119.6 depending on the score (Jauk), none in Weiss, 102 in Chiang [b06, b08, a04].
- **LLM-human comparisons are unstable:** g from -1.31 to 2.61 depending on task, fluency control and scoring [c15].

### 5.3 Moderators

- Scoring rule and instruction (Gerwig): fluency .20 vs originality .31 vs be-creative + originality .34 [b02].
- Age: rises with age (beta .01 per year). Sex ratio: .34 male vs .17 female samples [b03].
- Domain: science .19, arts .09, everyday .06 for achievement [b09].
- Stimulation: task type (generation vs selection), polarity, site, priming, mindset [a10, b14, a14].
- LLM: model generation (no trend over 18 to 24 months [a20]), model size (larger less diverse at baseline [d06], but gain more from Verbalized Sampling [d07]), alignment tuning [d13, d14], fluency control [c15].

### 5.4 Interventions that worked or did not (LLM and human-AI)

| Intervention | Result | Verdict |
|---|---|---|
| Asking LLM to be more creative | originality .711 to .754; diversity .459 to .576 vs human .738 [b19] | helps a little; does not close gap |
| System-prompt "give unique answers", paraphrase | marginal [d06] | does not work |
| Earlier answers kept in context | matched about 8 human authors [d06] | worked (short tasks) |
| Verbalized Sampling | 1.6 to 2.1x diversity [d07] | worked |
| Temperature sweep | weak novelty link; instability in weak models [d12, c04] | weak |
| Persona or Big Five prompts | openness tau .033 [b20]; persona accuracy drops [c12, c13] | does not reliably work |
| Scientist role-play | highest on four criteria on TTCT-style tasks [c06] | single-source |
| Multi-agent teams | 4-agent teams beat best single agent (7.69 vs 6.80) [b22]; d = 1.50 vs human teams [c24]; gain mostly more samples | works, but see G9 |
| Plan-retrieve-revise loop (Nova) | 3.4x unique ideas by LLM judge [d05] | single-source |
| Generate/select split (ReDNA) | 48.2% to 67.9% [c25] | single-source |
| Human use of LLM ideas | novelty +5.4% to +8.1%, similarity up [c19]; no carry-over to unassisted tests [b23] | works while assisted |
| LLM-judge ranking of ideas | 53.3% vs 56.1% expert agreement [d03] | near chance |
| Rated novelty as predictor of executed quality | ranking flips after execution [d04] | does not predict |

## 6. Language models

### 6.1 How they behave

- **Average originality is human-level on common tests.** DAT: GPT-4 89.1 (96.1% of humans), GPT-3.5 80.8 [c04]. AUT: LLMs .711 vs humans .696 [b18]. Divergent thinking 55th percentile, problem solving 59th, creative writing 25th [c01]. Older GPT-3 was more useful but less original than humans (beta .17, p = .004; N = 42 humans, 144 GPT-3 runs) [a19].
- **The tail is missing.** 0.28% of 1,061 responses fell in the human top 10% [a20]. Koivisto's matched-fluency test: best humans still beat chatbots (g = 0.70) [c16].
- **Homogeneity.** Population variability 0.459 vs 0.738 (AUT) [b18]. Hivemind: 50 responses x 100 queries at temp 1.0 gave mean pairwise similarity above 0.8; across models 71 to 82% similar [d08]. NoveltyBench: frontier models give fewer than 3 distinct answers in 10 samples [d06].
- **Fixation.** GPT-4o on the egg task was productive but equally fixated and could not tell original from conventional ideas [c27]. Agents under convergence pressure fixate on the first workable action [c25]. Self-reflection suffers "degeneration of thought" [c26].
- **Persona and personality.** LLM openness does not track creativity (tau .033) [b20]. Personas can be set at nine levels but openness is hardest [c09]. Models cannot reliably play weaker students [c12].
- **Internal search style.** LLM semantic-jump test-retest r = .22 [.12, .31] vs humans .42 [c17]. Flexible LLMs scored higher.
- **Brain alignment (2026).** LLM activations align with human default-mode and frontoparietal responses more for original ideas and larger models (DMN vs size r = .55; vs AUT score r = .52, different poolings); creativity-tuned model kept alignment, reasoning-tuned did not [a23].
- **Scientific ideation.** Over-generate-and-rank agent: LLM ideas rated more novel than expert ideas (5.64 vs 4.84), human rerank 5.81, but the LLM ranker picked poorly [d01]. After execution LLM ideas fell 1.05 to 1.98 points vs about 0 to 0.63 for human [d04]. General benchmark score poorly predicts ideation quality (LiveIdeaBench, 40+ models) [b24].

### 6.2 What changed behaviour, by how much

| Lever | Effect | Notes |
|---|---|---|
| Asking for creativity | +.02 to +.04 originality, +.04 to +.12 variability | small [b19] |
| In-context earlier answers | diversity to about 8 human authors | large, short tasks [d06] |
| Verbalized Sampling | 1.6 to 2.1x diversity | larger models gain more [d07] |
| Temperature | weak | [d12] |
| Multi-round, multi-agent prompts | more originality, less fluency at times | [c07] |
| Alignment tuning (cause) | lowers diversity | [d13, d14] |
| Weight steering | up to +14 DAT percentile points | not scaffold-available [c22] |
| Generate/select split | +19.7 points on MUTATE | one benchmark [c25] |
| Iterative plan-retrieve-revise | 3.4x unique ideas by LLM judge | no equal-token control [d05] |
| More samples | 10 LLM answers = 8 to 10 humans; diminishing | [c03] |
| Over-generation in one prompt | plateaus at about 200 unique per 4000 | [d02] |

### 6.3 Measurement caveats

All LLM creativity scores here use embedding distance (Ocsai, semantic distance), LLM judges, or small human panels. LLM judges are near chance on fine ranking [d03]; calibration drops where answers are close [d08]; rated novelty did not predict executed quality [d04]. Wenger's 22 LLMs show differences by task and measure (effect from 0.1 to 2.2). GPT-3.5's percentile is 37th in the Results and 38th in the Discussion of Sun 2024 (internal inconsistency).

## 7. What our agent should take

Schema parts: G (guardrail), S (state), O (operator), memory. Status: [E] established, [S] single-source, [C] contested.

### Add now (established)

1. **Do not add personas or "open-minded" prompts for creativity.** [E] G4, SCHEMA 4b. Openness tau .033 [b20, c08]; persona accuracy drop [c12, c13]; openness is hardest trait to steer [c09]; persona teams no gain (F = 2.09, p = .124) [c24]. Evidence: b20, c08, c09, c12, c24.
2. **Do not rely on temperature, "be creative" or "be unique" prompts as the diversity mechanism.** [E] G7. Temperature weak [d12, a21, c02, c04]; creativity prompt +.02 to +.04 [b19]; unique-answer system prompt marginal [d06].
3. **Keep the generating model out of the final idea selection; use code and checks.** [E] G5, G8. Judges near chance (53.3% vs 56.1%) [d03]; rated novelty does not predict executed quality [d04]; calibration worst on near-equal answers [d08]. This is already G8; this subfield adds two more sources (a fourth and fifth).
4. **Memory of earlier ideas as a diversity device when many ideas are needed (open mode).** [E] for writing and short answers; untested for research ideation. Memory/O: keep a short ledger of earlier idea titles in context and ask for a new set that avoids them. Evidence: d06, d07, d08. Cost caveat: it must pass the equal-token rule (G7); enter as "Test first" for our bench until it passes (see Test first, T2).
5. **Expect weak transfer from general ability to idea quality.** [E] design prior. Benchmark score poorly predicts ideation [b24]; IQ explains 3 to 6% of creativity variance [b01, a28]. Do not use "stronger model" as a substitute for a diversity step.
6. **Report scores under more than one metric.** [E] G7 hygiene. Measured IQ-creativity link moves from .20 to .31 to .37 with scoring alone [b02]; LLM-human effect from -1.31 to 2.61 [c15]. Always log fluency, originality, unique count and top-decile share.
7. **Treat small human-style effects as noise unless repeated.** [E] bench hygiene. Primary tDCS studies N 7 to 22 per cell, many failures [a17, b14, b15]; the large test found one effect in 12 montages [a12]. Use many items, preregistered metrics, and report per-model effects.

### Test first (not yet established; see UNKNOWNS.md)

1. **Split generation from selection (S/O).** [S] tDCS generation/selection account [a10, a12, d09] plus ReDNA 48.2% to 67.9% [c25]. Equal-token test needed (T1).
2. **Idea ledger vs. "be creative" vs. plain, at equal tokens.** [E] on short tasks, untested on ideation (T2).
3. **Verbalized Sampling style "list with probabilities" for the generate step.** [S] d07. Orthogonal to temperature.
4. **Anchor or retrieval-diversified generation** (Nova 3.4x; latent-space anchor conditioning [c23]). [S] LLM-judged only.
5. **Many-sample generation plus code-side dedup vs scaffolded generation.** [S] d02 plateau; c03 diminishing gains.
6. **Ceiling test: scaffold gain vs base-model ability.** [C] K24; analogy to the IQ threshold question.
7. **Executed-check reward vs judged-novelty reward.** [S] d04.
8. **Scientist role-play prefix on ideation.** [S] c06 only; contradicts G4 for single-answer problems, applies only in open mode.

## 8. Concrete tests on our bench

All arms at equal total tokens (generation, selection, setup counted, per G7). At least 3 seeds, at least 40 items per test, report per-model results and bootstrap CI.

| # | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 | AUT/DAT-style and short ideation prompts; research-idea prompts with a checkable property | (a) single-pass "list best ideas"; (b) generate-many (no filter) then code dedup and constraint checks; (c) one call that does both with a self-critique | unique ideas per 1,000 tokens at cosine .8; share above human top-decile (DAT/AUT); fraction passing constraint checks | (b) beats (a) and (c) by 20%+ on unique-passing ideas; consistent with 48.2% to 67.9% [c25] |
| T2 | Same prompts, N = 20 ideas each | (a) plain list; (b) "be creative" prompt; (c) ledger of earlier ideas in context; (d) Verbalized Sampling set | mean pairwise cosine similarity; unique count; originality (embedding score) | (c) and (d) lift diversity 1.5x or more; (b) about +0.05 variability [b19, d06, d07] |
| T3 | Same prompts | scoring rule comparison: fluency, originality, top-decile share, executed or rule check | rank correlation of scaffold variants across metrics (Kendall tau) | rankings flip for at least one pair, as Gerwig's .20 vs .31 predicts [b02] |
| T4 | Small vs large model, same scaffold | scaffold vs plain on each model | gain in unique ideas per token by model | contested: larger gain on large models [d07]; smaller baseline diversity on large ones [d06] |
| T5 | Ideation with a checkable outcome (code or math sketch that can be run) | judged-novelty selection vs executed-check selection | rate of ideas passing execution; correlation of judge score with pass | judge-pass correlation near zero [d04, d03] |
| T6 | RAT, AUT, science ideation | plain vs "open-minded persona" vs scientist persona | RAT accuracy; AUT originality; reasoning accuracy on a control set | no gain for openness persona; possible accuracy drop [b20, c13] |
| T7 | Temperature sweep (0.3, 0.7, 1.0, 1.3) crossed with arms of T1(a) and T1(b) | at equal tokens | unique passing ideas | scaffold beats temperature; interaction small [d12] (closes gap 9) |
| T8 | 100 ideas, blind human or expert rating of a 40-item subset | LLM-judge vs human on same pairs | agreement with expert (balanced accuracy) | LLM judge near 55% [d03] |

## 9. What does not transfer, and why

- **IQ as a trait.** An LLM has no stable IQ that interacts with creativity. Benchmark score is a poor proxy [b24]. Models cannot play lower-ability personas [c12].
- **The IQ threshold.** The human evidence is already mixed, and human samples span a narrow ability range compared with models. Do not build an ability-gated state on it.
- **Openness as prompt.** In humans openness is a stable trait driving exploration; in LLMs a persona prompt changes style words, not originality (tau .033) [b20, c10].
- **tDCS and brain geography.** We have no electrode, no prefrontal cortex. The valid transfer is the functional split between generate and select. Brain-region claims (left IFG, left DLPFC) do not map to model components.
- **Small-sample stimulation effects.** Most tDCS findings are weak and unreplicated; they should not be used to justify design.
- **Weight steering (CreativityNeuro, SAE steering).** Needs access to weights or activations; the scaffold-only agent cannot use it [c22, d15].
- **Human-AI carry-over.** Doshi and Hauser's "low-creativity writers gain most" and Kumar's "no carry-over" are about humans using AI, not an agent using its own memory [c19, b23]. A weaker analogue only.
- **LLM-human effect sizes.** They depend on fluency control and scoring; treat them as non-comparable across papers [c15].

## 10. Open questions

1. Does separating generation from selection beat single-pass at equal tokens? (No equal-token test exists; Park 2026 uses a non-equal setting.)
2. How much do scaffold rankings flip under different scoring rules in agents?
3. Does an idea ledger improve research-ideation outcomes (executed quality), not just diversity?
4. Does the scaffold gain rise or fall with base-model ability? (K24 contested.)
5. Do the 2025 and 2026 tDCS meta-analyses reproduce? Pooled g and I2 unseen.
6. Is there a prompt-only equivalent of internal steering? What does steering cost in rule-following? (d15 reports no creativity score or cost.)
7. Does a weak agent gain most from its own earlier ideas, and does diversity fall (the Doshi and Hauser pattern)?
8. How well do LLM-judge originality scores track blind expert ratings of agent ideas? (Partly closed: near chance on fine ranking.)
9. Does temperature interact with a select-and-critique loop?
10. Is the IQ threshold concept useful for models at all?

## 11. Sources

[V] = opened and read this session (text or abstract page recorded as opened:true). [M] = snippet or secondary citation only.

**IQ and creativity**
- [V] Gerwig et al. 2021 IQ and divergent thinking meta-analysis. https://pmc.ncbi.nlm.nih.gov/articles/PMC8167550/ (a01, a02, b01-b04)
- [V] Karwowski et al. 2021 intelligence and creative achievement meta-analysis. https://pmc.ncbi.nlm.nih.gov/articles/PMC8162535/ (a03, b09)
- [V] Chiang et al. 2026 intelligence and creative potential, threshold test. https://europepmc.org/article/PMC/PMC13301158 (a04, a05)
- [V] Jauk et al. 2013 intelligence and creativity, threshold. https://pmc.ncbi.nlm.nih.gov/articles/PMC3682183/ (b06, b07; a06 earlier marked unopened and superseded)
- [V] Weiss et al. 2020 threshold reappraisal. https://pmc.ncbi.nlm.nih.gov/articles/PMC7709632/ (b08, b10, b27, b28)
- [M] Kim 2005 meta-analysis, via Gerwig (b04, a02)
- [M] Karwowski et al. 2016 Necessary Condition Analysis. https://www.sciencedirect.com/science/article/abs/pii/S0160289616300289 (b05)
- [M] Guilford and Christensen 1973, via Weiss (b10)

**Openness and Intellect**
- [M] Kaufman et al. 2016. https://europepmc.org/article/PMC/PMC4459939 (a07)
- [V] Wan et al. 2025. https://europepmc.org/article/PMC/PMC12344889 (a08, a09)

**Stimulation**
- [V] Chrysikou 2017 review. https://europepmc.org/article/PMC/PMC5432551 (a10, a24, a25)
- [V] Chrysikou et al. 2021 multi-montage. https://europepmc.org/article/PMC/PMC8065129 (a12)
- [V] Pena et al. 2022. https://pmc.ncbi.nlm.nih.gov/articles/PMC9669420/ (a13, b15)
- [V] Khalil et al. 2023. https://europepmc.org/article/PMC/PMC10731982 (a14)
- [V] Lucchiari et al. 2018 review. https://europepmc.org/article/PMC/PMC6082949 (a17, a26, a27)
- [V] Colombo et al. 2015. https://pmc.ncbi.nlm.nih.gov/articles/PMC4505103/ (b14)
- [M] Green et al. 2015, via Chrysikou 2017 (a11); Hertenstein 2019 (a15) https://europepmc.org/article/MED/31231043; Chrysikou 2021b (a16) https://europepmc.org/article/MED/33624232; single-site right DLPFC snippet (b16)
- [V] Chan et al. 2025 meta-analysis abstract. https://pubmed.ncbi.nlm.nih.gov/40446948/ ; preprint https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:PPR992799 (d09, d10; a18 earlier [M])
- [V] Chen et al. 2022 OSF preprint. https://osf.io/preprints/psyarxiv/nza2f (d11)
- [M] Chen et al. 2026 journal version. https://psycnet.apa.org/doiLanding?doi=10.1037%2Faca0000704 (b11); earlier NIBS meta-analysis https://www.researchgate.net/publication/366088045 (b13); bioRxiv preprint listing (b12)

**LLM and human-AI studies**
- [V] Stevenson et al. 2022 GPT-3 AUT. https://arxiv.org/abs/2206.08932 (a19)
- [V] Haase, Hanel, Pokutta 2025. https://arxiv.org/abs/2504.12320 (a20)
- [V] Peeperkorn et al. 2024 temperature. https://arxiv.org/pdf/2405.00492 (a21, d12)
- [V] Nath, Dayan, Stevenson 2024. https://arxiv.org/abs/2405.00899 (a22, c17)
- [V] LLM-brain alignment during creative thinking 2026. https://arxiv.org/abs/2604.03480 (a23)
- [V] Wenger and Kenett 2025/2026. https://arxiv.org/pdf/2501.19361 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13010328/ (b18, b19, c20)
- [V] Zhao et al. 2024 creativity in LLMs. https://arxiv.org/abs/2401.12491 (b20, b21, c06-c08)
- [V] Personality and creativity in LLM agents. https://arxiv.org/html/2502.20859v1 (b22)
- [V] Kumar et al. 2025 human creativity in the age of LLMs. https://arxiv.org/abs/2410.03703 (b23, c18)
- [V] LiveIdeaBench. https://arxiv.org/abs/2412.17596 (b24)
- [V] Sun et al. 2024. https://arxiv.org/abs/2412.03151 (c01-c03)
- [V] Chen and Ding 2023. https://arxiv.org/abs/2310.11158 (c04, c05)
- [V] Serapio-Garcia et al. https://arxiv.org/abs/2307.00184 (c09); Jiang et al. PersonaLLM https://arxiv.org/abs/2305.02547 (c10); Hilliard et al. https://arxiv.org/abs/2402.08341 (c11); Kumar et al. reversed personas https://arxiv.org/abs/2504.06460 (c12)
- [M] Gupta et al. 2023 persona reasoning bias. https://arxiv.org/abs/2311.04892 (c13)
- [M] Hubert et al. 2024. https://www.nature.com/articles/s41598-024-53303-w (c14); Koivisto and Grassini 2023 (c16); Bellemare-Pepin (c28); Wang et al. 2025 Nature Human Behaviour. https://www.nature.com/articles/s41562-025-02331-1 (b17); persona preprint https://www.preprints.org/manuscript/202412.2372 (b25)
- [V] Huang et al. 2026 review. https://pmc.ncbi.nlm.nih.gov/articles/PMC13608707/ (c15, c29)
- [V] Doshi and Hauser 2024. https://pmc.ncbi.nlm.nih.gov/articles/PMC11244532/ (c19)
- [V] Azad and Baten 2026. https://arxiv.org/abs/2605.06540 (c21)
- [V] CreativityNeuro 2026. https://arxiv.org/abs/2607.01433 (c22)
- [V] Bystronski et al. 2026. https://arxiv.org/abs/2507.13874 (c23)
- [V] Hu et al. 2026 multi-agent creativity. https://arxiv.org/abs/2605.17885 (c24)
- [V] Park et al. 2026 Beyond One Path. https://arxiv.org/abs/2605.28465 (c25)
- [V] Liang et al. 2024 MAD. https://arxiv.org/abs/2305.19118 (c26)
- [V] Frontiers in Psychology 2025 egg task. https://pmc.ncbi.nlm.nih.gov/articles/PMC12369561/ (c27)
- [V] Si, Yang, Hashimoto 2024. https://arxiv.org/pdf/2409.04109 (d01-d03); Si et al. 2025. https://arxiv.org/pdf/2506.20803 (d04)
- [V] Hu et al. 2024 Nova. https://arxiv.org/pdf/2410.14255 (d05)
- [V] Zhang et al. 2025 NoveltyBench. https://arxiv.org/pdf/2504.05228 (d06)
- [V] Zhang et al. 2026 Verbalized Sampling. https://arxiv.org/pdf/2510.01171 (d07)
- [V] Jiang et al. 2025 Artificial Hivemind. https://arxiv.org/pdf/2510.22954 (d08)
- [V] Padmakumar and He 2023. https://arxiv.org/abs/2309.05196 (d13); Mohammadi 2024. https://arxiv.org/abs/2406.05587 (d14) (abstract only)
- [V] Mechanistic Knobs in LLMs (Big Five SAE steering). https://arxiv.org/pdf/2601.02978 (d15; b26 earlier [M])

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 11 established claims: 9 confirmed as written, 2 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **B01.10-K01** (now single-source: the sources are not independent). All listed evidence is one paper (Gerwig 2021, listed three times, plus an internal synthesis line); Kim 2005 appears only second-hand. Numbers (r=.25, .174, ~3% variance) are correct.
- **B01.10-K14** (now single-source: the sources are not independent). The two main sources (Sun 2024 and Hu 2026) share authors (Sun, Stillwell, Xie), i.e. one lab; also Sun reports a linear relationship (~2 extra LLM responses per extra human), not diminishing gains, and the persona null in Hu was not visible on the abstract page.
- **B01.10-K07** (now single-source: only one opened source, code check).
- **B01.10-K23** (now single-source: only one opened source, code check).

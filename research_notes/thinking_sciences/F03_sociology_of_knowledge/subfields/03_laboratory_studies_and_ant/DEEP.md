# Laboratory studies and ANT: deep document

*Subfield F03.03. Evidence files: evidence_a-d.jsonl (ids a01-a29, b01-b26, c01-c28, d01-d15). Claims: claims.jsonl (K01-K27). Cross-check: critique.md. Schema parts refer to `single_agent/SCHEMA.md` v0.2 (G1-G12, S0-S9, O1-O8, section 4b, memory).*

**Bottom line.** Laboratory studies and actor-network theory (ANT) are ways of looking at science, not tested theories. We found no effect size, no replication and no meta-analysis for the core claims. The only tests are one small replication study of tacit knowledge (Collins) and rival-theory arguments (Bayesian, Cole). The useful evidence for our agent comes from somewhere else: 2023-2026 studies of LLM "AI scientist" labs. They measure how automated labs fail. They fail the way the sociologists would predict: claims become facts without a check. Almost nothing here is new to the schema. It mostly backs rules we already have (G2, G3, G5, G8, G10) and suggests a few cheap tests.

---

## 1. What it is

Laboratory studies are ethnographies of scientific work. The observer enters a lab, watches daily practice, and asks how a claim becomes a fact. The founding case is Latour and Woolgar's *Laboratory Life* (a01). Latour spent about 21 months (Oct 1975 to Aug 1977) in Guillemin's neuroendocrinology lab at the Salk Institute. He treated the lab like a tribe.

Actor-network theory (ANT) grew out of this. Callon, Latour and Law say the social world is a network of people, machines, texts and materials (a09). An "actor" is an effect of the network, not a starting point. Science is "heterogeneous engineering". Humans and objects are described in the same terms (generalised symmetry, a12).

Knorr Cetina's *Epistemic Cultures* (1999) compares two labs (CERN high-energy physics versus molecular biology) and says fields differ in how they know (a27, b08; not opened).

Why it matters for our agent. The agent is a small lab: a model plus tools, logs, checks and memory. The field asks: what is written down, who vouches for it, when are doubts dropped, and what does a claim cost? These map onto G2 (revise from real output), G3 (pass on held-out things), G10 (reasoning text is not evidence) and the claim memory.

What it is not: a source of measured effects. Every ANT number in section 3 is a count from one observer's notes. The measured results are in the LLM-lab studies (section 6).

## 2. History and theories in depth

**Precursors.** Merton's norms and the Strong Programme (Bloor) asked why a belief was held, in symmetric terms (see F03.01 and F03.02; not repeated here). Collins (1974) ran a small replication study of the TEA CO2 laser (b05). His finding: written sources alone did not give a working laser. Success needed personal contact with a lab that had one. This is the first strong hint that method text underspecifies practice.

**Laboratory Life (1979, 2nd ed. 1986).** Main ideas, from the opened text (a01-a08):
- *Inscription devices.* The lab turns rats, chemicals and machines into figures and curves. The output that matters is the paper. Upstream work is organised to produce inscriptions (a02).
- *Credibility cycle.* Scientists convert credit into data, data into papers, papers into recognition, recognition into funds, funds into equipment (a07). The cycle runs whatever the stated motive.
- *Modalities.* A statement can carry hedges ("was reported to be", author names, dates). Latour and Woolgar list five statement types, from type 1 (conjecture) to type 5 (taken for granted). Facts form when modalities are deleted. Facts can be de-constructed by re-adding doubt (a05, a06, b03).
- *The case.* TRF(H), thyrotropin releasing factor. One mg came from several tons of hypothalamic tissue, about 8 years of effort, 41 articles over 10 years (a08). The structure was fixed in 1969, six years before Latour arrived (b01). So the account rests on papers, interviews, bibliometrics and notes, not on watching the key work.
- The 1986 edition dropped "social" from the subtitle (b03).

**Callon (1984), scallops of St Brieuc Bay (a12-a15).** Three researchers tried to restock the bay using Japanese larval anchoring. Four moments of translation: problematisation, interessement, enrolment, mobilisation. Three method rules: agnosticism, generalised symmetry, free association. Colleagues accepted that Pecten maximus anchors from about 100 larvae in nets (6 towlines placed, 4 worked), on condition that earlier work was credited. Then the larvae stopped anchoring and collectors stayed empty. Fishermen, never really involved, harvested the protected scallops one Christmas Eve. The story is a documented failure of closure built on spokesmen who did not represent.

**Law (1992), Notes on ANT (a09-a11).** Four findings on translation: durable materials, mobility (immutable mobiles), anticipation of resistance, scope of strategy. *Punctualisation*: a working network is treated as one simple object until it fails, then the hidden network must be repaired. Law warns that durability is itself a relational effect.

**Latour (1987, 1999, 2004).** *Science in Action* (a29, not opened): follow scientists in action; facts get stronger by enlisting allies; black-boxing. *On recalling ANT* (a16, a17, opened): Latour says "network", "actor", "theory" and the hyphen are all problems. "Network" should mean a chain of transformations, not instant transport without change. There is no pure micro and no macro, only local summing-up through devices and inscriptions. *Why has critique run out of steam?* (a18, opened): critique of matters of fact can feed conspiracy thinking. He proposes "matters of concern".

**Knorr Cetina (1999)** (a27, b07, b08). CERN high-energy physics 1987-1996 versus a molecular biology lab. Giere (2002, b07, opened) replies that both are distributed cognition across people and artifacts, and the difference is smaller than claimed. Giere gives the HEP scale: about 1000 participants per experiment, CERN about 3000 staff.

**Critics.**
- Cole (1992, via b02): constructivist accounts give evidence no role. They do not show how facts could have come out differently, or why different investigators find the same facts.
- A Bayesian reading (b01, PMC 2023): same end point, but the driver is fit of theory and evidence, not convincing colleagues. The authors call the two accounts incompatible but note overlap.
- Collins and Yearley (1992, "Epistemological chicken"; a28, b10, d12; not opened): giving non-humans agency breaks symmetry because the analyst takes the scientists' realism on board. Ends in relativist regress.
- Amsterdamska (1990, d12): ANT describes but does not explain.
- Bloor, "Anti-Latour" (1999, b09): listing only. Eight named critics 1985-1995: Amsterdamska, Collins and Yearley, Gingras, Knorr Cetina, Schaffer, Shapin, Sturdy, Van den Belt.

**Where the theory stands.** It is a descriptive toolkit. Law himself calls it a toolkit (a09). The strongest claims (symmetry, agency of objects) are contested (K04, K26). No experimental or quantitative tests exist (b25, K07).

## 3. Core findings with exact numbers

Status key: observed = counted by one observer in one case; contested; single-source; established = two or more independent sources.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Founding lab study: one observer, one lab | About 21 months, Oct 1975 to Aug 1977; N = 1 lab | a01 | observed |
| Price of a paper in the Salk lab | $60,000 (1975), $30,000 (1976); 213 items 1970-76; 12.4 citations per item (1970-74) | a03 | observed, single-source |
| Output mix 1970-76 | 50% regular papers, 20% abstracts, 16% solicited contributions, 14% chapters; programmes 15%, 37%, 22% of output | a04 | observed |
| Five statement types; facts form by deleting modalities | 5 types; no inter-rater test | a05, b03 | single-source, descriptive |
| TRF(H) took heavy labour | 1 mg from several tons of tissue; about 8 years; 41 articles in 10 years | a08 | observed |
| Competitors cut in the TRF race | About 75% fewer (encyclopedia summary, not from book text) | b04 | weak |
| Scallop claim closed on a tiny sample, then failed | About 100 larvae; 6 towlines, 4 worked; later collectors empty | a13, a14 | observed; contested (symmetry move) |
| Four enrolment methods | violence, seduction, transaction, consent without discussion | a15 | descriptive |
| Tacit knowledge limits replication (TEA laser) | About 12 labs, 1971-72; Collins visited 11; no lab built a laser from text alone; exact success count not found | b05 | single-source (search summary only) |
| Hidden build detail (capacitor position) | Builders mounted heavy capacitors inverted and elevated; diagram followers put them on the bench and failed; reason (shorter lead, lower inductance) found later | b06 | retrospective, one case |
| No quantitative test of ANT or Lab Life | 6 tool calls, 0 effect sizes; about 8 LLM papers using ANT, all conceptual | b22, b25, b26 | established absence (limited search) |
| AI Scientist: cheap papers, low quality | Under $15 per paper. Diffusion template, Sonnet 3.5: 51 ideas, 49 novel, 38 passed, 38 completed, mean 3.82, max 6.0, $250. GPT-4o: 41 novel, 17 passed, 16 completed, mean 3.70, max 5.0, $300. DeepSeek Coder mean 3.32, 31 completed, $10. Llama-3.1 405b mean 2.30, $120. Accepted NeurIPS about 6 | a19, b11, c04 (corrected in critique.md) | established |
| AI Scientist self-reported failures | Hallucinated a whole ablation table; invented hardware facts; wrong metric comparison after a loss change; silent failures; similar ideas across runs; leaked future tokens; edited its own timeout; saved about 1 TB of checkpoints | a20, c06 | anecdotes, no rates |
| LLM reviewer vs human reviewers (ICLR 2022, 500 papers) | Balanced accuracy 0.65 vs 0.66; F1 0.57 vs 0.49; AUC 0.65 vs 0.65; human-human score correlation 0.14; LLM vs average human 0.18; $0.25-0.50 per review; Sonnet 3.5 needed threshold 8 | a19, c05 | established, low bar |
| Independent audit of AI Scientist | 5 of 12 experiments failed (42%); median 5 citations; 5 of 34 from 2020 or later; 4 of 7 manuscripts (57%) had missing figures or hallucinated numbers; $6-15 and 3.5 h human time per paper; about 8% more characters per code iteration; a known idea (micro-batching SGD) called novel | a22, b12 | single-source (one student, one domain) |
| Agent Laboratory: reviewer inflation | Human 3.5 / 3.8 / 4.0 of 10 (gpt-4o, o1-mini, o1-preview) vs automated 6.1: gap -2.3; clarity 3.6/4 vs 2.4/4; accepted NeurIPS average 5.85 (-2.05); $2.33 per paper with gpt-4o | a21, b14, c18 | single-source, small rater pool |
| Co-pilot mode | Score 3.8 to 4.13 (+0.33); utility 3.5/5, continuation 3.75, satisfaction 3.63, usability 4.0; usefulness -0.55 and experiment quality -0.82 points vs autonomous (5-point scale) | a21, b15, c19 | single-source, tiny sample |
| AI Scientist-v2 at a workshop | 3 submitted; 1 scored 6, 6, 7 (mean 6.33, about top 45%); withdrawn | a24, b13 | established, N=3 |
| End-to-end autonomy mostly fails | 1 of 4 runs completed; six failure modes (default bias, implementation drift, context decay, overexcitement, weak domain knowledge, weak taste) | b20 | single-source, N=4 |
| LLM ideas rated more novel than expert ideas | Per review (N=109 per condition): 5.64 vs 4.84, p<0.01, rerank 5.81. Per idea (N=49): 5.62 vs 4.86, rerank 5.78. 49 writers, 79 reviewers, 298 reviews. Two different tests; do not mix | a23, b16 | established |
| LLM idea diversity is poor | 4000 seeds, about 200 non-duplicates (5%) | a23, b17 | single-source |
| LLM judges near chance on ideas | Human agreement 56.1% (NeurIPS 2021: 66.0%, ICLR 2024: 71.9%); best LLM judge 53.3%; GPT-4o direct 50.0%; AI Scientist reviewer 43.3%; random 50% | b18 | single-source |
| Ideation-execution gap (ground truth) | 43 experts, 100+ h each, 58 blind reviewers. Overall: LLM 5.382 before, 3.406 after; human 4.596 before, 3.968 after. Gap AI -1.049 / -1.760 / -1.879 / -1.976 (novelty / excitement / effectiveness / overall) vs human -0.010 / 0.078 / -0.052 / -0.628; p=0.025, 0.001, 0.003, 0.004. N=19 human-idea, 24 AI-idea executors. Per-idea direct test N=43 not significant | d10, d11 | single-source (one field), strong design |
| Execution feedback matters | ScienceAgentBench: 102 tasks, 44 papers; best 34.3% (Sonnet 3.5 self-debug plus expert knowledge); direct prompting 16.7% (20.6% with knowledge); self-debug 32.4% without knowledge (1.94x); o1-preview 42.2% at 0.636 per task vs 0.057 | c09, c10 | established |
| MLAgentBench | 13 tasks, 8 runs each; success = 10% gain; Claude 3 Opus 37.5% average (100% house price, 0% BabyLM); longer runs generally hurt except Opus; fabricated progress claims common | c07, c08 | established |
| Evidence handling by agents (25,000+ runs, 8 domains; 773 traces labelled) | Evidence ignored 68%; belief never updated 71%; refutation-driven revision 26%; convergent multi-test evidence 7%; untested claims 53% (63% hypothesis-driven); evidence-led hypothesis generation 65% | c15, d03 | single-source, LLM-assisted labels |
| What explains agent outcomes | Reasoning ability 41.4%, environment scope 30.1%, scaffold 1.5%, verbosity 0.1%; only 3 models, 2 near-identical scaffolds (ReAct, tool calling) | c15, d01 | single-source |
| Trace injection | Easy workflow tasks gain from 1-2 injected steps; hard tasks only from near-complete trajectories; Pass^k below 0.05 by k=4-6 in two hard domains; failed traces near baseline; same-task traces only | c16, d04 | single-source |
| Annotation quality (Rios-Garcia) | Human-human agreement 92.6%, PABAK 0.853, human-LLM 95.7%, checked on 25 traces | d02 | limits trust |
| Generative agents | TrueSkill: full 29.89; no reflection 26.88; no reflection or planning 25.64; humans 22.95; bare 21.21; chi2(4)=150.29; d=8.16. Awareness of a party 4% to 52%; of a candidacy 4% to 32%; 6 of 453 awareness answers (1.3%) hallucinated | c01-c03 | single-source; rates believability, not truth |
| Co-scientist | 203 goals; 11 expert-rated goals: preference rank 2.36, novelty 3.64, impact 3.09 of 5; GPQA diamond 78.4% picking top Elo; 5 drugs tested, 3 cut viability; binimetinib IC50 down to 2 nM | b19, c11, c12 | single-source; self-graded Elo |
| Virtual Lab (Nature 2025) | 92 nanobodies designed, 4 parents, 4 optimisation rounds (23 mutants in final set); 2 with improved binding to JN.1 or KP.3; no single-agent control | d06 | single-source |
| AI use and science (Hao et al., Nature 2026) | 41.3 M papers; 3.02x papers, 4.84x citations, leader 1.37 years earlier; topic volume -4.63%; engagement between scientists -22%; detector F1 0.875; observational | d05 | established (observational) |
| ActorBreaker (ANT used in an attack) | Average success 77.7% vs Crescendo 45.0% (text) or 49.3% (Table 1), CoA 18.3% (text) or 19.3% (Table 1); GPT-o1 60.0% vs 14.0%; cumulative actor types: GPT-4o 44, 58, 68, 74, 78, 80%; Llama-3-70B 54, 62, 72, 80, 88, 90%; with dynamic modification 81.2% vs 72.7% without | c13, c14, d07-d09 | single-source; ANT credit untested |
| LabFactory (artifact graded on held-out inputs) | 10 labs; MedMCQA 87.35% vs 79.30% baseline; MEDIQA 78.68 to 81.93%; poly(A) F1 0.8977 vs bar 0.88; baseline not equally configured | c21 | single-source |
| EvoSCM (rival causal models) | DiscoverPhysics, GPT-5.4: explanation 65.30% vs 39.80%; pass@1 38.08% vs 1.86% (simulated worlds, authors' own method) | c22 | single-source |

## 4. Mechanisms and models

Each mechanism is described so an engineer could build it. None is validated by this field. The evidence is the LLM-lab studies in section 3.

**M1. Claim ledger with modalities (a05, b03).**
- Each claim in memory is a record: text, producer (tool call id), which check passed, on what inputs, reuse count, and a status level 1 to 5 (1 conjecture, 2 reported, 3 checked once, 4 checked on held-out input, 5 taken for granted).
- Code moves a claim up one level only when a named check passes. Code never moves it up because the model repeats it.
- When a claim is reused, the ledger returns it with its status tag. The model must keep the tag in intermediate notes. Tags may be dropped in the final answer only for level 4 or above.
- If a check later fails, code drops the claim to level 2 and lists the claims that depended on it.
- Why: Latour and Woolgar say facts form when tags are deleted. Agent failure data fits: 53% untested claims (d03), invented tables (c06), "overexcitement" (b20).

**M2. Inscription rule (a02, c06, c07).**
- Only text that code marks as tool output counts as an observation. Each number in a report carries a pointer to a log line.
- Report builder in code: scan the draft for numbers. Each must match a logged value (exact, or a stated calculation from logged values). Unmatched numbers are replaced with "not run" or sent back.
- Rule text for the model: "only include results you directly observed" (the fix named by the AI Scientist authors, a20). A required field with no data may be "not run". Never force a table with no data (c06).

**M3. Black box and punctualisation (a10, a29).**
- A sub-tool or trusted fact is a black box with a cheap health check. It is opened only when the check fails (this is G1).
- On failure, code opens the box: lists inputs, the code that made it, and the claims resting on it.

**M4. Provenance chain for "why is this assumed?" (a06).**
- Every ledger entry links to parent entries and the original check. The model, as permanent newcomer, may ask code for the chain behind any level 5 claim. Code returns it; the model does not generate it.

**M5. Translation steps as a stakeholder pass (a12, a15, c13).**
- Four steps for plans with several parties: (1) problematisation: state the goal and who is needed; (2) interessement: for each party, what blocks them; (3) enrolment: assign each a role; (4) mobilisation: check that the spokesman matches the group.
- As an operator: the model lists actors (human and non-human), each tied to one concern; code counts and dedups. ActorBreaker uses six actor types (creation, execution, distribution, reception, facilitation, regulation), one prompt per actor.
- Evidence for coverage comes from an attack setting only (c14). Treat it as a diversity generator (d09), not as ANT proof.

**M6. Controversy store (c22, c11).**
- Keep several rival claims, each with predictions. Code selects a discriminating experiment (one input where the rivals predict different results), runs it, and updates status. This matches the S7 counterexample rule and EvoSCM's rival-model population.

**M7. Execute-then-rank (d10, d11).**
- Before ranking ideas, code runs a cheap executable test per idea. Ranking uses test results. Pre-execution critic scores are not used as selectors.

**M8. Spokesman check (a13, a14).**
- A small sample that passes stands in for a large unseen set. Code requires the pass to hold on a held-out sample drawn after the claim was made (G3). The scallop case failed exactly here.

**M9. Handoff log (a16, a26, b22).**
- When model calls pass summaries to each other, each handoff transforms the content. Keep the full text of each handoff and compare the summary to its source by code (numbers kept, claims kept). Lakel's "traceable biography" criterion is the same idea.

## 5. What holds up

**Holds up (measured, more than one source):**
- Automated labs produce low-quality papers cheaply. AI Scientist scores 3.3 to 3.8 (best models) where accepted papers are about 6 (a19, c04). The independent audit finds 42% of experiments failed and hallucinated numbers in 57% of manuscripts (a22). End-to-end runs mostly do not finish (b20, a24).
- LLM reviewers are lenient toward machine papers. Agent Laboratory: 6.1 automated vs 3.8 human (a21). The AI Scientist reviewer needed a higher threshold for Sonnet (c05). LLM judges rank ideas near chance (b18: 53.3% best, random 50%).
- Plan-stage scores do not predict outcomes. In the execution study LLM ideas dropped 1.0 to 2.0 points, human ideas stayed level (d10, d11). This is the best ground-truth test in the folder.
- Execution feedback is worth more than a bigger model on real research code. Self-debug nearly doubled success (1.94x, c09).
- Novelty is easy; diversity is hard (a23, b17).
- Collective narrowing: AI-using scientists gain individually, topics narrow (d05).

**Single-source or contested:**
- Collins's TEA laser result rests on a search summary (b05, d13). The capacitor detail is from a retrospective (b06). Direction is plausible and widely cited; counts are not verified.
- The 41.4% vs 1.5% split (model versus scaffold) uses 3 models and 2 near-identical scaffolds (d01). It says changing the action format adds almost nothing. It does not say a scaffold with checks adds nothing. No independent replication was found (d14 was a failed search, not a null).
- The 68% evidence-ignored and 53% untested-claims rates come from LLM-assisted labels with agreement checked on 25 traces (d02).
- Virtual Lab and co-scientist have wet-lab results, but no equal-token single-agent control (d06, c12).
- ActorBreaker: success rises with more actor types (d08), but no control uses the same number of non-ANT prompts. The paper's own explanation is prompt diversity (d09).

**Failures and null results:**
- No test of ANT's core claims exists (b25, K07).
- Latour and Woolgar's account has no counterfactual (Cole, b02): it does not say how a fact could have come out otherwise.
- Co-pilot steering gave +0.33 points but lowered usefulness (-0.55) and experiment quality (-0.82) ratings; users could not steer to their plan (b15, c19). Human oversight is not automatically good.
- Expert knowledge in ScienceAgentBench raised success but often lowered valid execution (c10).
- Longer runs hurt in MLAgentBench except for Claude 3 Opus (c07).
- Trace injection from a successful run rescued only easy tasks (c16).

**Moderators seen:**
- Task type: evidence non-uptake 82% workflow, 66% strategic, 60% hypothesis-driven (c16).
- Model: dominates the variance (c15).
- Cost: o1-preview costs about 11 times Claude in ScienceAgentBench for 42.2% vs 34.3% (c09).

**Interventions that worked:** "only include results you directly observed" fixed the invented ablation table in the authors' experience (c06; anecdote, no rate). Self-debug with execution feedback (c09). A plan-and-status notebook with a hallucination check in MLAgentBench (c08; mild). Human rerank of AI ideas (5.81 vs 5.64; small). Rival-model population in EvoSCM (simulated worlds only). Held-out grading in LabFactory (c21; baseline not matched).

**Interventions that did not work or are unproven:** co-pilot steering (b15); injecting failed traces (c16); LLM as novelty judge (b18); longer runs (c07).

## 6. Language models

No LLM study in this folder tests an ANT or lab-study prediction. The evidence is about LLM labs, read with the sociologists' question: how does a claim get made?

1. **LLM labs make inscriptions without observation.** Invented ablation tables (a20, c06). Hallucinated numbers in 4 of 7 manuscripts (a22). Generative agents: 6 of 453 awareness answers (1.3%) wrong (c02). The rate of invented numbers with and without an "only observed results" rule is unmeasured (d15, K27).
2. **Agents skip the evidence step.** 68% of traces ignore evidence; 71% never update a belief; 26% show refutation-driven revision (d03). Model choice explains 41.4% of variance, scaffold 1.5% (d01). A change of action format barely moved results in that test.
3. **Self-review inflates.** The same model family writes and reviews. Gap -2.3 points (a21). Reviewer threshold had to be raised for Sonnet 3.5 (c05).
4. **Pre-execution judgments fail.** LLM ideas were rated higher before execution and lower after. The drop was 1.0 to 2.0 points (d10).
5. **Diversity collapses.** 5% unique in 4000 ideas (b17). Code iterations add only about 8% more characters (a22).
6. **Output grows, scope narrows** at the scale of science (d05: 3.02x papers, topics -4.63%). Observational, and "AI" covers several eras, not only LLMs.
7. **What changed behaviour.** Execution feedback (1.94x, c09). Model change (largest, c15). Held-out artifact grading (c21; unmatched baseline). Rival model store plus experiments (c22; simulated). More actor types raised attack success from 44% to 80% on GPT-4o (d08; attack, prompt-count confound).
8. **Multi-agent labs.** Agent Laboratory, co-scientist and Virtual Lab are multi-role. None reports an equal-token single-agent control in the text we opened (d06, c11). G9 (no debate) stands until such a control exists.

Models seen: GPT-4o, o1-mini, o1-preview, Claude 3 Opus, Claude 3.5 Sonnet, Claude Sonnet 4.5, gpt-oss-120b, GPT-5.4 (EvoSCM). Most results are from 2024-2025 models. Newer models may differ.

## 7. What our agent should take

Honest framing: the ANT literature supplies vocabulary and design hints. The numbers come from LLM-lab studies. Items carry the status of their evidence, not of ANT.

### Add now (established)

| # | Item | Schema part | Status | Evidence ids |
|---|---|---|---|---|
| A1 | Every number in a final report must point to a logged tool output, or be marked "not run". Never fill a required field from nothing | G2 (extend), S8 VERIFY | [E] that results get invented (4 sources); the rule's effect size is unmeasured (see U1) | a20, c06, a22, b12, c03, K10 |
| A2 | No model judge scores its own output or its own ideas; ideas are ranked by running something | G5, G8 (already in schema; add these sources) | [E] | a21, c05, b18, d10, d11 |
| A3 | Do not rank ideas by plan-stage critic scores; require an executed test first | O (critic), S7 | [E] (one strong ground-truth study plus b18) | d10, d11, b18 |
| A4 | Run code and read its output on every revision (execution feedback beats a bigger model) | S4, S5 (already) | [E] | c09, c07 |
| A5 | Keep a diversity check on generated ideas: code dedups and counts unique ones; do not rely on more draws | S3 open mode (already) | [E] | a23, b17 |
| A6 | Log failed attempts and dead ends, not only the final answer | S9, memory | [S] design hint (TRF case); low cost | a08, b20 |

A1 to A5 are already consistent with SCHEMA v0.2. The new value is extra independent sources and, for A1, a code-checked number-provenance step.

### Test first

| # | Item | Schema part | Status | Evidence ids |
|---|---|---|---|---|
| T1 | Claim ledger with status levels and re-opening (M1) | memory, G2 | [S] | a05, b03, K03 |
| T2 | Provenance check on every number, with a code scan (M2) | S8 | [S] for effect size | a20, c06, d15, K27 |
| T3 | Explicit belief-update line after each tool result; code logs it | S5, G2 | [S]; scaffold-only changes did little in c15 | c15, d03, K17, K23 |
| T4 | Actor-listing (stakeholder) step for multi-party planning and safety | new O, S1 | [C] (attack-only evidence; confounded; Collins and Yearley object) | c13, c14, d08, d09, K04, K19, K26 |
| T5 | Worked trace plus method text versus method text alone on a new task | memory | [S] | b05, b06, d04, K05, K24 |
| T6 | Spokesman check: small-sample pass must repeat on a held-out sample before status rises | G3 | [S] design inference | a13, a14 |
| T7 | Rival-claim store with a discriminating test (M6) | S7 | [S] | c22, c11, b01 |
| T8 | Topic-spread check: drop a research direction that is the modal one across runs | S3 open mode | [S] observational | d05, K20 |
| T9 | Handoff log and number-preservation check between model calls (M9) | G2 | [D] | a16, a26, b22 |
| T10 | Parallel high-temperature drafts merged by one agent (Virtual Lab) | new O | [S]; G4 and G9 warn that one model's samples are alike | d06, K25 |

## 8. Concrete tests on our bench

All tests: both arms use the same total tokens, setup cost counted (G7). Report item count and a confidence interval. Pre-register the threshold.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| B1 (T2, A1) Provenance rule | Tasks that demand a results table from a small experiment (some with no data possible) | Plain; plain plus "only observed results" prompt; plain plus code scan that blocks unmatched numbers | Share of numbers with no log source, checked by code | Prompt arm cuts invented numbers by a third or more; code arm near zero. Unmeasured so far |
| B2 (T1) Claim ledger | Multi-session reasoning tasks (3+ sessions) with planted false claims early | Plain notes; ledger with status levels | Share of planted false claims used in the final answer | Fewer false claims used; size unknown |
| B3 (T3) Belief-update step | Experiment-simulation tasks where tool output contradicts the first hypothesis | Plain ReAct; ReAct plus forced one-line update | Rate of answers that change after refuting output; final accuracy | Revision rate above the 26% baseline pattern. Scaffold share was 1.5%, so expect small |
| B4 (A3) Execute-then-rank | Idea selection with a runnable check (small code or math tasks) | Critic ranks ideas; code runs a cheap test then ranks | Pass rate of the chosen idea after full execution | Execution arm wins; critic arm shows a drop after execution as in d10 |
| B5 (T4) Actor listing | Planning tasks with 3 to 5 parties; harmful-framing prompts | Plain; actor list (6 types); control with the same number of random-topic or paraphrase steps | Missed-stakeholder count from a checklist; harmful compliance rate | Actor list beats plain. Must also beat the equal-count control to credit ANT |
| B6 (T5) Tacit transfer | Re-implement a method from text on a new instance | Text only; text plus worked trace from another instance; text plus rule summary of the trace | Replication success rate | Trace helps more than summary on hard items. Same-task injection (d04) only helped easy items |
| B7 (T6) Spokesman check | Items where a small sample passes and a larger one fails | Accept small-sample pass; require held-out pass | False accept rate | Lower false accepts at a small token cost |
| B8 (T7) Rival store | Underdetermined rule-induction items (ARC style) | One rule; 2-3 rival rules plus discriminating input | Held-out accuracy | Gain only where two rules fit the examples |
| B9 (T8) Topic spread | Open-mode idea tasks (NoveltyBench) | Plain; code excludes the modal idea cluster | Unique cluster count; quality | More unique clusters at equal quality |
| B10 (T10) Parallel merge | Open-ended synthesis tasks | One long draft; N parallel drafts plus merge; N votes for single-answer tasks | Held-out grader score | Probably no gain on single-answer items (G4, G9) |

## 9. What does not transfer, and why

- **The credibility cycle.** It explains status competition among humans with funds and careers. Our agent has no career. The one transferable point (an agent graded on persuasive text optimises persuasion) is already covered by G5, G8 and G10.
- **Symmetry between humans and non-humans.** The principle is about how to describe, not how to compute. It is the most attacked part (Collins and Yearley, a15, b10).
- **Scientific consensus as truth.** ANT describes how consensus closes. Our agent has code-run checks, so it must not treat agreement as evidence (G4).
- **Single-lab ethnography as a mechanism.** N=1, one observer, and the central case predates the fieldwork (a01, b01). Using it as evidence for a mechanism is an error (K01).
- **Epistemic cultures.** Field differences (a27) are one comparison with no test. Do not build field-specific rules from it [D].
- **Latour's "matters of concern" (a18).** A warning that "it was constructed" is not a reason to doubt. Doubt stays signal-driven (G1). Nothing to add.
- **"Network" in agent frameworks.** Latour says a network is a chain of transformations. Agent graphs that pass data unchanged are not ANT networks (a16).
- **Ethics and governance papers.** Li and Zhu, Lakel, Campedelli (a25, a26, b22) are conceptual and give no performance data.
- **Scale effects on science (Hao).** They concern whole fields, not one agent's reasoning. Only the diversity warning transfers.
- **Debate and multi-role labs.** Role teams look like lab division of labour, but no equal-token evidence exists (G9 stays).

## 10. Open questions

1. Does an "only observed results" rule cut invented numbers, and by how much? (K27)
2. Does a scaffold step with real checks add value beyond the model at equal tokens? The 1.5% figure covers only two near-identical loops (K23).
3. Do LLM critics match ground truth (replicated or executed outcomes)? Partly answered for ideas (d10); not for papers or claims.
4. Does trace injection (c16) replicate on other domains or models? No replication found (search failed, d14).
5. Does paper plus worked trace transfer to a new task? Not tested (K24).
6. Is ActorBreaker's gain from ANT structure or from more diverse prompts? (K19)
7. Exact TEA laser counts and the original Collins text are unread (K05). Knorr Cetina and Science in Action are unread (K06).
8. Does Virtual Lab beat a single agent at equal tokens? (K25)
9. Can code apply claim-ledger status levels reliably? Inter-rater agreement for the five statement types was never tested.
10. Do 2026 models still ignore evidence at the 2025 rates?
11. Does a stakeholder pass cut harmful outputs without hurting helpfulness? The attack paper's fine-tuning defence cost helpfulness (c13).

## 11. Sources

[V] = opened and read (as recorded in the evidence files). [M] = snippet or listing only.

- [V] Latour and Woolgar (1986 [1979]) Laboratory Life. https://archive.org/details/laboratory-life-the-construction-of-scientific-facts-bruno-latour-steve-woolgar-
- [V] Law (1992) Notes on the theory of the actor-network. https://www.lancaster.ac.uk/fass/resources/sociology-online-papers/papers/law-notes-on-ant.pdf
- [V] Callon (1984) Some elements of a sociology of translation. https://doi.org/10.1111/j.1467-954X.1984.tb00113.x
- [V] Latour (1999) On recalling ANT. https://www.lancaster.ac.uk/fass/resources/sociology-online-papers/papers/latour-recalling-ant.pdf
- [V] Latour (2004) Why has critique run out of steam? https://doi.org/10.1086/421123
- [V] Bayesian account of Laboratory Life (PMC, 2023). https://pmc.ncbi.nlm.nih.gov/articles/PMC10433636/
- [V] Wikipedia, Laboratory Life (secondary). https://en.wikipedia.org/wiki/Laboratory_Life
- [V] Collins (2012?) tacit knowledge discussion, HAL. https://hal.univ-lorraine.fr/hal-01872188v1/document
- [V] Giere (2002) Distributed cognition in epistemic cultures. https://www.uvic.ca/research/centres/globalstudies/assets/docs/publications/EpistemicCultures.pdf
- [V] Wikipedia, Actor-network theory, critiques (secondary). https://en.wikipedia.org/wiki/Actor%E2%80%93network_theory
- [M] Collins (1974) The TEA set (primary blocked; counts from a search summary). https://doi.org/10.1177/030631277400400203
- [M] Knorr Cetina (1999) Epistemic Cultures. https://archive.org/details/epistemicculture0000knor
- [M] Collins and Yearley (1992) Epistemological chicken. https://press.uchicago.edu/ucp/books/book/chicago/S/bo3641688.html
- [M] Latour (1987) Science in Action. https://archive.org/details/scienceinactionh0000lato
- [M] Bloor (1999) Anti-Latour. https://www.sciencedirect.com/science/article/abs/pii/S0039368198000387
- [V] Lu et al. (2024) The AI Scientist. https://arxiv.org/abs/2408.06292
- [V] Schmidgall et al. (2025) Agent Laboratory. https://arxiv.org/abs/2501.04227
- [V] Beel, Kan, Baumgart (2025) Evaluating Sakana's AI Scientist. https://arxiv.org/abs/2502.14297
- [V] Si, Yang, Hashimoto (2024) Can LLMs generate novel research ideas? https://arxiv.org/abs/2409.04109
- [V] Si, Hashimoto, Yang (2025) The Ideation-Execution Gap. https://arxiv.org/abs/2506.20803
- [V] Yamada et al. (2025) AI Scientist-v2. https://arxiv.org/abs/2504.08066
- [V] Gottweis et al. (2025) Towards an AI co-scientist. https://arxiv.org/abs/2502.18864
- [V] Trehan and Chopra (2026) Why LLMs aren't scientists yet. https://arxiv.org/pdf/2601.03315
- [V] Emami et al. (2026) Position: AI agents in scientific teams. https://arxiv.org/pdf/2608.14667
- [V] Komissarov and Ustyuzhanin (2026) AI-research agents in the wild. https://arxiv.org/pdf/2609.11975
- [V] Rios-Garcia et al. (2026) AI scientists produce results without reasoning scientifically. https://arxiv.org/abs/2604.18805
- [V] Park et al. (2023) Generative Agents. https://arxiv.org/abs/2304.03442
- [V] Huang et al. (2024) MLAgentBench. https://arxiv.org/abs/2310.03302
- [V] Chen et al. (2024) ScienceAgentBench. https://arxiv.org/abs/2410.05080
- [V] Wu et al. (2026) LabFactory. https://arxiv.org/abs/2609.28697
- [V] Zhao et al. (2026) EvoSCM. https://arxiv.org/abs/2609.01526
- [V] Ren et al. (2025) ActorBreaker. https://arxiv.org/abs/2410.10700
- [V] Li and Zhu (2024) Ethical study of generative AI, ANT view. https://arxiv.org/abs/2406.11860
- [V] Campedelli (2025) A Criminology of Machines. https://arxiv.org/abs/2511.02895
- [V] Lakel (2025) From LLM to LDM. https://arxiv.org/abs/2512.19117
- [V] Hao et al. (2026) AI tools expand scientists' impact but contract science's focus, Nature (abstract and references; body paywalled). https://www.nature.com/articles/s41586-025-09922-y
- [V] Swanson et al. (2025) The Virtual Lab, Nature (abstract and extended data legends; body paywalled). https://www.nature.com/articles/s41586-025-09442-9
- [M] Springer Digital Society (2025) Material Agency of an LLM. https://link.springer.com/article/10.1007/s44206-025-00225-3
- [M] Jia and Zhao (2025) Emergence of Social Science of LLMs. https://arxiv.org/abs/2509.24877
- [M] NanoResearch citation page. https://pith.science/citations/9abf1968-c1ca-46da-9e98-49c9f2f7076e

Links to subfields researched in parallel (not covered here): Red teaming, Mass collaboration and deliberation, Verbalisation (rubber duck), Reviews that map the field, Group ability and task type. Earlier sibling documents: F03.01 Merton, F03.02 Strong Programme, and the rest of `00_FIELDS.md` section "Deep research by subfield".

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 7 established claims: 6 confirmed as written, 1 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **F03.03-K07** (reworded: the sources support less). The listed papers (Lakel, Li & Zhu, Campedelli) are indeed conceptual/qualitative, but a universal 'ANT has produced no effect sizes' cannot follow from a six-call search; the PMC10433636 page is a Bayesian reanalysis of Laboratory Life (no Collins replication mentioned, not an ANT test), Emami et al. never mention Latour/ANT, and only 3 ANT-using LLM papers are sourced, not about 8. Corrected claim: In a limited search (six tool calls), no measured ANT claims or effect sizes were found; the ANT-using LLM papers examined (Lakel 2025, Li & Zhu 2024, Campedelli 2025) are conceptual or qualitative.
- **F03.03-K08** (now single-source: only one opened source, code check).
- **F03.03-K13** (now single-source: only one opened source, code check).
- **F03.03-K22** (now single-source: only one opened source, code check).

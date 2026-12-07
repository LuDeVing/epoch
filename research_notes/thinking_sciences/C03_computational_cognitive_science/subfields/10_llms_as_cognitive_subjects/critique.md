# Critique: C03.10 LLMs as cognitive subjects (Testing models with experiments)

## Corrections and checks (full text re-opened this session)
Confirmed against paper text: Binz and Schulz (t(29134)=-16.85 and -11.50; regret 2.72 vs 3.24; two-step t(1982)=-6.16); Centaur (NLL 0.44 vs 0.58, t=-144.22; 160 experiments, 60,092 participants, 10,681,650 choices, 253,597,411 tokens; magical carpet 0.51/0.63/0.61; Maggie's farm 0.42/0.62/0.98; LSAT 1.65 vs 1.92); Hagendorff et al. (CRT humans 38% vs 41% original n=3,428; ChatGPT-3.5 59%, GPT-4 96%; davinci-003 5% to 28% with step-by-step, intuitive 80% to 29%); Kosinski (GPT-4 75%, CI [66%,84%]; davinci-002 5%; 20% for davinci-003 and ChatGPT-3.5); Ullman (P(chocolate) 95-98%, one variant 87%); Macmillan-Scott (GPT-4 69.2%, Claude 2 55.0%, Llama 2 7b incorrect 77.5%, GPT-4 human-like 73.3%); Webb et al. (OR 1.88 [1.21,2.91] p=.005; r(30)=0.39); Argyle (tetrachoric 0.90/0.92/0.94; judges 61.7% vs 61.2%, p=.44); Namazova (predictive vs generative dissociation in reversal learning).

Corrections and clarifications:
- a13: the letter-string overall effect OR=1.76 has p=6.3e-5; the zero-generalisation subset has the same OR=1.76 with p=.0007. Not an error, but the two should not be read as different effects.
- a02/b01: "12/12 human-like" means correct or a known human error; correct only 6/12. Keep both numbers together.
- c04: "human N: 5,550 df" is a degrees-of-freedom value, not a sample size. Do not cite it as N.
- a20 vs b15: the Llama 2 7b figures 77.5% (incorrect) and 60.8% (incorrect and non-human-like) are different cells, not conflicting.
- a19/b16: the 15% intuitive figure for ChatGPT-3.5 is for CRT-like tasks only; b26 gives 21% for curie. Different models and tasks.
- c22 says Centaur open-loop shows human-like directed exploration on the horizon task; Namazova (a10/c11) reports it misses key features on the horizon task. This is a real contradiction between sources, not resolved here.

## Contradictions between sources
- Centaur: authors claim broad generalisation (Nature version); Namazova et al. show generative failure; Orr et al. call it behaviour without cognition; Bowers-type critiques (digit span 256) were seen only through news snippets (b09, b28).
- Kosinski (75% false-belief) vs Ullman (trivial edits break GPT-3.5) vs Muchovej (GPT-4o paradigm transfer fails). Note Ullman tested GPT-3.5, so it does not directly refute GPT-4 results.
- Strong silicon-sample fidelity (Argyle) vs misportrayal and flattening (Wang et al.).

## Weak spots
- Most opened papers study GPT-3 or GPT-3.5 era models. Current frontier models (2025-2026) and reasoning models are underrepresented.
- Almost nothing tests whether a scaffold changes these effects; the agent_test lines are our proposals.
- Sample sizes for human baselines are small in the analogy work (N=40 to 57).
- Many claims are single-source because each effect has one flagship paper.

## Seen only in snippets or not opened
a24 (Dillion et al.), a25/b19/c24 (Strachan et al.; b19 content is reported secondary), b09 and b28 (news snippets on Centaur critiques), c25 (Taming the Centaur), c26 (Machine Psychology). Do not cite their numbers. c12 (Oh and Gobet 14 small models, 75.7% information lost by masking) and c14 were not re-opened by the cross-checker.

## GAPS
1. Do current reasoning models (o-series, Claude, Gemini thinking) still show the content effect, CRT and false-belief fragility, and are results stable under trivial alterations (Ullman-style) at 2025-2026 scale?
2. Does a deliberate-step scaffold at equal tokens change bias profiles, or does it just shift intuitive errors to non-human errors (Macmillan-Scott pattern)?
3. Is the prediction versus generation dissociation (Namazova) present in agent traces, and can open-loop behaviour tests be run cheaply on our agent?
4. What is the exact Strachan et al. (2024) result (1,907 humans, faux pas), and does the faux-pas failure reflect caution that a prompt can lift?
5. Replications of the Binz and Schulz bandit and two-step results on newer models: do models gain directed exploration?
6. What did Bowers and the Zhejiang group actually test on Centaur, and have the Centaur critiques been replicated with data?
7. How consistent are LLM answers across repeated runs, and does consistency (self-agreement) predict correctness enough to be a cheap guardrail?
8. Do persona or anxiety-style preprompts that leak into memory shift reasoning bias in current models (Coda-Forno replication)?
9. Does the human-likeness of an LLM matter for reasoning quality at all, or only for simulation uses (silicon samples)? Decision-relevant for dropping this subfield.

## Gap search results
Evidence in evidence_d.jsonl (d01-d18). arXiv and Semantic Scholar APIs were rate limited and the WebSearch budget ran out after 2 calls, so some gaps could not be pushed to 2025-2026 frontier models.

1. Reasoning models and fragility: PARTLY OPEN. No 2025-26 paper that re-runs Ullman-style alterations, CRT or content-effect on o-series, Claude or Gemini thinking models was found. Related: Mind Your Step (d07) shows o1-preview dropping on statistical-learning tasks; Illusion of Thinking (d08) shows reasoning models collapse at high complexity and lose at low complexity; FANToM (d09) shows consistency collapse in 2023 models. Method point: report ranges across prompt formats (Sclar, d13, up to 76 points).
2. Deliberate scaffold vs bias profile: PARTLY CLOSED. CoT is not neutral: it hurts on implicit learning, face recognition and exceptions tasks (d07); no equal-token human-error vs non-human-error comparison exists. The Macmillan-Scott pattern stays unrefuted.
3. Prediction vs generation in agent traces: CLOSED as a method. The open-loop protocol is cheap (d17: 32 seeds, own choices and feedback fed back, temperature 1). Whether our agent shows the dissociation is untested.
4. Strachan et al.: CLOSED. N=1,907 humans; GPT-4 fails faux pas through hyperconservatism and reaches 100% when asked which explanation is more likely (d03, d04). A prompt lifts it.
5. Bandit replications on newer models: PARTLY CLOSED. GPT-4 and Gemini 1.5 still do not explore without summary statistics plus CoT (d05, d06). No o-series or Claude test found.
6. Bowers and the Zhejiang group: Bowers CLOSED (d01: 3/80 perfect at 256 digits, 1 ms RT on request, 2 of 160 studies tested; data and code are the authors', no independent replication). Zhejiang (Liu and Ding, National Science Open) stays OPEN: seen only in press (d02, opened false).
7. Consistency as guardrail: CLOSED for 2022-23 models. Agreement correlates with accuracy (d14), semantic entropy beats naive entropy (d15), P(True) is calibrated in distribution (d16). Not re-tested on reasoning models; needs a check on our items.
8. Anxiety preprompts: STAYS OPEN. Ben-Zion et al. (d12) is GPT-4 self-report only (30.8 to 67.8 to 44.4). Personas do not help accuracy (d11). No independent replication of the behavioural bias effect.
9. Is human-likeness useful for reasoning: CLOSED for decision. ToM benchmarks can be solved by non-human shortcuts (d10), Centaur is steerable to super-human behaviour (d01), most LLM errors are non-human (a20). Human-likeness matters only for simulation uses. Recommendation: keep this subfield as background; keep only the stress-test probes (consistency across paraphrase, open-loop run, format range, likelihood framing).

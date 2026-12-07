# Part none_04: Untied claims (chunk 4)

Packet: `none_04.jsonl`. Claims read: 147 (146 established, 1 established-negative). Fields covered: 15.
Current schema text for this part, in one or two sentences: Untied claims. Skim for new parts, new guardrails, or section 4b Not-to-add entries. No dedicated schema section; hits touch G3–G7, G9–G12, O3/O8, S7 select, section 4b, section 6 logs, and eval hygiene.

## (a) What the evidence says

### A1. Expert-persona role labels do not raise LLM accuracy on closed benchmarks.
- Evidence: 162 personas on 2,410 MMLU questions; six models on GPQA Diamond and MMLU-Pro; role retrieval no better than no role (E04.07-K15). Same pattern: 162 personas, in-domain coefficient 0.004; expert identity wins only on judge-rated open answers (E06.05-K17; same result).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports G4 and 4b; goes against adding persona prompts.

### A2. Forecast evaluation is leaky, and public “parity” systems are not equal-token comparable.
- Evidence: date-filtered search leaks for 71% (Google) to 81% (DuckDuckGo) of questions; gpt-oss-120b Brier 0.108 on leaky documents vs 0.242 with no post-cutoff information (E03.09-K08). At least 3.8% early-resolving questions; Brier overweights high-base-rate items (E02.09-K18). ForecastBench records no token, tool or retrieval limits; Cassi, xAI and DeepMind methods unpublished beyond a short FRI note (E03.08-K26). Frontier ReAct agents use 80k-200k tokens and 0.14-0.55 USD per question; BTF-2 best scaffold 1.68 USD (E03.08-K27). Pastcasting Sonnet 3.5 0.1925 to Sonnet 4 0.1560 (p=0.0024) (E03.08-K17).
- Type: FM, OL. Compute: not compute-matched (cost reported; tokens not matched across systems).
- Bearing on the schema: goes beyond section 6; supports G7 logging of tokens and cost.

### A3. Bare LLM forecasters trail human crowds; near-parity headlines need same-question controls.
- Evidence: Halawi retrieval-augmented fine-tuned Brier 0.179 vs crowd 0.149 (N=914); best no-retrieval baseline 0.208; Autocast best 65% vs crowd 92%; Schoenegger GPT-4 0.20 vs crowd 0.07 (N=23) (E02.09-K08). Base GPT-4-class about 0.20-0.21 Brier vs crowd 0.149 (E03.08-K02). ForecastBench best LLM 0.122 vs public 0.121 vs supers 0.096; o3 0.135 on another set (E03.03-K15). Averaging system with crowd can beat either alone (Halawi .146 vs crowd .149 and system .179) but N=23 blend beat GPT-4 yet not the crowd (E03.01-K15). Ensemble prompt gains tiny: Prophet Arena GPT-5 0.165 to 0.160; superforecaster-persona −0.001 (p=0.93) (E03.06-K15).
- Type: OL, FM. Compute: not compute-matched.
- Bearing on the schema: no forced scaffold change; eval baselines and 4b against persona ensembles.

### A4. Discovery and ARC-AGI-2 remain hard; ARC-1 training gains do not transfer.
- Evidence: DiscoveryWorld best agent 38% easy / 18% challenge vs humans 66% / 55%; DiscoveryBench about 25%; ScienceAgentBench best 32.4% (34.3% with expert knowledge); FIRE-Bench best F1 46.7 (D07.02-K04; same DiscoveryWorld numbers D01.05-K13). NewtonBench GPT-5 75.9%, Gemini-2.5-pro 65.4%, non-thinking below 10%; LLM-SRBench 31.5% (D01.05-K13, D07.03-K15). Icecuber 17.0% ARC-AGI-1 to 1.6% ARC-AGI-2; o3 medium 53.0% to 3.0%; ARChitects 56.0% to 2.5% (C11.08-K14). Newer LongT5+LoRA TTT 27% ARC-AGI-2 semi-private; NVARC 24.03%; CompressARC about 4% (C11.09-K16). Pure MDL/DSL: MADIL 7% private, CompressARC 20% public, Icecuber 17-20% vs BARC+TTT 56.75-61.9% and PoE 71.6% (C11.08-K07). TTT lifts ARC 18.3% to 47.1% (8B) and needs weight updates (C11.07-K13, C11.08-K09; same result).
- Type: FM, OL, H. Compute: not compute-matched.
- Bearing on the schema: supports G3 fresh/shifted eval; training TTT stays out of a prompt-only scaffold.

### A5. No published LLM-agent loop uses description length as a stop or select rule; shortest-rule is untested.
- Evidence: no measurement uses bits or tokens of a hypothesis as stopping or selection; SOAR uses count plus 1000 × train accuracy; LLM-PV held-out validation; Rodionov a prompt schedule (C11.09-K22, established-negative). Ideal MDL equals Bayes with 2^-K and is incomputable (C11.05-K19). MML-in-LLM work unestablished; 0 hits for “message length” in checked LLM papers (C11.04-K19). Compression of external text correlates about −0.93 to −0.95 with benchmark means across 31 LLMs (C11.09-K17, C11.10-K05; same result). Charging model size removes big-model advantage on small data (ImageNet 185.3%, LibriSpeech 228.9% adjusted) (C11.04-K12).
- Type: TH, OL, FM. Compute: not compute-matched.
- Bearing on the schema: candidate S7 tie-break only; do not add MML as a method.

### A6. Held-out composition fails for trained-from-scratch nets; decompose-then-solve lifts 2022 Codex on SCAN/COGS.
- Evidence: random 99.8% vs add-jump 1.2%; CFQ 97-98% vs 15-19%; COGS 96-99% vs 16-35% (D06.02-K01). CoT exact match 100% in distribution, 0.01% new composition, 0% OOD in controlled small models; LLaMA3-8B composition 8.52% (D05.06-K11). Frozen code-davinci-002 with decompose-then-solve and 14 exemplars: SCAN length 99.7% (standard 16.7%, CoT 16.2%); dynamic least-to-most 99.2% on COGS; tested only on 2022 Codex (D06.03-K21). Length extrapolation often harder than systematicity (PCFG SET Transformer 0.50 vs 0.72) (D06.02-K03).
- Type: OL, SIM. Compute: not compute-matched (equal-token unknown for decompose).
- Bearing on the schema: supports G3 hard subsets and a TEST-FIRST O3 arm; does not prove current frontier models need the step.

### A7. Premortem is thin in humans and untested as a literal LLM prompt step.
- Evidence: no preregistered replication or field trial with real plan outcomes; about five controlled studies, mostly student or small samples (E04.04-K05). Named “prospective hindsight” and “pre-mortem” LLM papers are training methods, not prompt tests (E04.04-K16). No LLM study found that prompts a literal premortem on planning or coding vs a no-premortem control (E04.04-K22). Closest bundled Devil's Advocate +3.5 over zero-shot, +0.8 over LATS (E04.04-K22).
- Type: H, OL, FM. Compute: not compute-matched.
- Bearing on the schema: Not-to-add as a default step; any use is TEST-FIRST under G1 (signal-gated).

### A8. A k-item workspace bottleneck is untested at equal tokens on LLM reasoning.
- Evidence: no study found that tests a workspace bottleneck (k-item scratchpad, one item broadcast) on LLM reasoning accuracy at equal tokens; closest are MemAgent, WebArena curation 36.4 to 41.2% with 8.8% fewer tokens, Tree of Thoughts 74% vs CoT best-of-100 49% at about equal tokens, BIGMAS 2 to 6 points N=100 not token-matched (D06.06-K16). Butlin four indicators: plain Transformers fail; language agents closer (D06.06-K11). Human ignition analogies do not prove benefit (D06.06-K02, D06.06-K03).
- Type: FM, TH, H. Compute: matched (about equal tokens) only for the ToT comparison cited inside D06.06-K16; bottleneck itself not compute-matched.
- Bearing on the schema: supports existing G5/S7 code-select idea; new bottleneck is TEST-FIRST only.

### A9. Training-only confidence, imagery, and self-correction gains sit outside the scaffold.
- Evidence: fine-tuning on about 1,000 graded examples or verbalized-uncertainty targets gives usable confidence; prompting alone does not (D06.08-K05). RLCR HotpotQA ECE 0.37 to 0.03 in-domain (E03.10-K08, E03.01-K20; same result). Visual planning and latent visual tokens beat text only under training (VPRL 80.6 vs 53.6 SFT) (D06.04-K17). Training can create self-correction (SCoRe MATH second-try delta −11.2 base, +4.4 SCoRe); cheap “Wait” continuation: after two forced continuations AIME24 53.3 vs Hmm/Alternatively/none 50.0 (E05.02-K12). Filler tokens give no gain unless dense-supervised training (D06.10-K03).
- Type: FM, OL. Compute: not compute-matched for training arms; s1 “Wait” compares markers at fixed continuations.
- Bearing on the schema: training stays out; “Wait” is a thin TEST-FIRST wording probe for O8/S5.

### A10. Philosophical or theory-of-mind add-ons do not supply scaffold operators.
- Evidence: IIT excluded from Butlin list; feed-forward Transformers argued not conscious; no Phi computation on a real LLM at scale; do not add IIT (D06.07-K07). Lakatos verdicts are retrospective and reverse; prefer concrete code-run progress to philosophical criteria (D01.03-K04, D01.03-K22). Exact POMDP solving is intractable (PSPACE-complete finite-horizon) (C12.07-K02). Halting is undecidable, so no fixed check certifies all outputs (D03.10-K01). Gold: positive text alone cannot identify all finite-plus-one-infinite classes (D02.07-K01).
- Type: TH, H. Compute: not compute-matched.
- Bearing on the schema: supports budgets (G12), G6 keep-best, and Not-to-add for IIT.

### A11. Medical and critical-thinking human findings mostly calibrate eval, not graph structure.
- Evidence: experts differ from novices mainly in knowledge, not hypothesis-testing strategy (E01.01-K02). MedQA accuracy exceeded interactive user-with-model accuracy in 20/20 scenarios for GPT-4o (E01.09-K12). Physician-vs-LLM work can rest on 6 vignettes; Brodeur 20.2-point gap P=.055 (E01.09-K19). CT instruction g+ = 0.30 over 341 effects; dialogue+anchored+mentoring 0.57 (D05.02-K14, D05.03-K16; same Abrami numbers D04.07-K26). LLM tutors reveal answers early 66% and give wrong feedback 59% (D05.05-K20). LLMs show anchoring/framing; sizes differ from humans (GPT-3.5 anchoring gap about 85 vs 58) (D05.07-K16).
- Type: H, OL, FM. Compute: not compute-matched.
- Bearing on the schema: supports knowledge/memory priority and interactive eval; no new state.

### A12. Thin or off-part rows stay background.
- Evidence: probability words read differently (Kent board about 20:80 to 80:20 for “serious possibility”) (E02.08-K01). Real SAT use sparse (E02.03-K10). Formula advantage small in mental health (d+=.12) (E04.05-K04). RPD frequency is process, not outcome proof (E04.01-K03). SportQA hard multi-hop GPT-4 23.01 vs humans 91.84 (E04.08-K09). Calculator framing shrinks 68% vs 29% to 49% vs 32% (E04.09-K03). Scheme corpora overstate skill (EN 74.8% valid after GPT-3.5) (D04.02-K21). Extended BIC breadth penalty untested in LLMs (C11.06-K21).
- Type: H, OL, TH. Compute: not compute-matched.
- Bearing on the schema: no forced change.

## (b) Conflicts

| # | Topic | Side A (ids) | Side B (ids) | More independent sources | Newer, larger or frontier-model side | Resolved as |
|---|---|---|---|---|---|---|
| 1 | ARC training gains vs ARC-2 | TTT lifts ARC-1 18.3% to 47.1%; ensembles to 61.9–71.6% (C11.07-K13, C11.08-K09, C11.08-K07) | ARC-AGI-2 collapses o3 53.0% to 3.0%; ARChitects 56.0% to 2.5%; CompressARC about 4% (C11.08-K14, C11.09-K16) | A has more TTT sources; B has 2–3 on ARC-2 | Prefer newer ARC-2 frontier numbers | Prefer B for eval design: report ARC-1 and ARC-2; do not overfit ARC-1 |
| 2 | Systematicity failure vs decompose success | From-scratch nets fail held-out composition (add-jump 1.2%; CoT OOD 0%) (D06.02-K01, D05.06-K11) | Codex decompose-then-solve SCAN length 99.7%; COGS 99.2% (D06.03-K21) | A has more independent sources | B is pretrained LLM with structure; A is small trained-from-scratch | Prefer B for scaffold transfer; still TEST-FIRST on current models (equal tokens unknown) |
| 3 | LLM forecast vs crowd | ForecastBench best LLM 0.122 near public 0.121 (E03.03-K15); some systems statistically near supers (E03.08-K25) | Halawi 0.179 vs crowd 0.149; Autocast 65% vs 92%; GPT-4 0.20–0.21 vs 0.149 (E02.09-K08, E03.08-K02) | B has more independent sources on crowd gap | A is newer ForecastBench/FRI | open by question set and retrieval hygiene; require same-question equal-token controls |

## (c) Proposed changes

| # | Action | Target | Proposed wording | Claim ids | Strength | Evidence type | Compute | Equal-token test that must pass | SC row |
|---|---|---|---|---|---|---|---|---|---|
| none_04-C1 | NOT-TO-ADD | 4b | Expert-persona or role-label prompts as accuracy tools on single-answer tasks. | E04.07-K15, E06.05-K17 | B | OL, FM | not compute-matched | Persona vs plain vs domain-fact block at equal tokens on MMLU-style and GPQA items; stays out unless persona wins. | SC46 |
| none_04-C2 | NOT-TO-ADD | 4b | Always-on premortem or prospective-hindsight prompt steps. Named LLM premortem papers that train weights do not count as prompt evidence. | E04.04-K05, E04.04-K16, E04.04-K22 | B | H, OL, FM | not compute-matched | Literal premortem vs neutral length-matched step vs none at equal tokens; stays out unless gated premortem beats both. | - |
| none_04-C3 | NOT-TO-ADD | 4b | IIT or consciousness-phi metrics as scaffold design drivers. | D06.07-K07 | C | TH | not compute-matched | No agent test; stays out unless a measurable equal-token accuracy gain is shown (not in the research). | - |
| none_04-C4 | NOT-TO-ADD | 4b | MML or pure MDL/DSL solvers as replacements for the LLM; weight-update TTT, trained visual tokens, and confidence fine-tuning as scaffold steps. | C11.04-K19, C11.08-K07, C11.07-K13, C11.08-K09, D06.04-K17, D06.08-K05, E03.01-K20, E03.10-K08 | B | TH, OL, FM | not compute-matched | Any listed method vs plain sampling at equal tokens without weight updates; stays out if it needs training or loses. | - |
| none_04-C5 | NOT-TO-ADD | 4b | Superforecaster-persona prompt ensembles, and citing superforecaster training as evidence for O3 decomposition. | E03.06-K15, E03.05-K26 | C | FM, H | not compute-matched | Persona ensemble vs plain forecast at equal tokens; stays out unless Brier falls. | - |
| none_04-C6 | TEST-FIRST | S7 select | Among check-consistent candidates, tie-break by shortest rule (description length in tokens), not by majority alone. | C11.09-K22 | C | TH | not compute-matched | Shortest-consistent vs majority vs validation-score select at equal tokens on verifier items; keep only if accuracy rises or ties break without loss. | - |
| none_04-C7 | TEST-FIRST | memory / S7 | Carry a fixed-size k-item shared state and broadcast one selected item; compare to full-context soft mix. | D06.06-K16, D06.06-K11 | C | FM, TH | matched (about equal tokens) only for cited ToT arm; bottleneck itself not compute-matched | k=1 broadcast vs top-3 paste vs full candidates at equal total tokens; keep bottleneck only if accuracy holds within 2 points at lower tokens. | - |
| none_04-C8 | TEST-FIRST | O3 | On held-out compositions of known parts, run a decompose-then-solve step with exemplars before combining. | D06.03-K21, D06.02-K01, D05.06-K11 | B | OL, SIM | not compute-matched | Decompose-then-solve vs plain CoT vs best-of-N at equal tokens on held-out compositions; keep only if held-out accuracy rises. | - |
| none_04-C9 | ADD | section 6 | Log tokens, tool calls and dollars per item. For retrieval or forecast tasks use post-cutoff or leak-checked retrieval and freeze the corpus. | E03.08-K26, E03.08-K27, E03.09-K08, E02.09-K18, C11.10-K15 | B | FM, OL | not compute-matched | Leak-checked vs raw date-filtered retrieval at equal tokens on pastcasting; keep hygiene if Brier gap matches the 0.108 vs 0.242 pattern direction. | - |
| none_04-C10 | CHANGE | G3 / eval suites | Include ARC-AGI-2-style and shifted or synthetic discovery items so scores are not fitted to ARC-1 or memorised equations. | C11.08-K14, C11.09-K16, D07.03-K15, D01.05-K13, D07.02-K04 | B | FM, H | not compute-matched | Same scaffold on ARC-1 vs ARC-2-style and NewtonBench shifted laws at equal tokens; keep the suite split if ARC-1 overstates gains. | SC10 |
| none_04-C11 | TEST-FIRST | O8 / S5 | After a failed check, append a neutral continuation marker such as Wait before one more revise, versus no marker. | E05.02-K12 | C | FM | not compute-matched (fixed continuation count) | Wait vs Hmm vs none after one failed check at equal tokens; keep only if accuracy rises without raising right-to-wrong flips. | - |

## (d) What stays as is

- G4 no persona voters; G5 code selects (E04.07-K15, E06.05-K17, C11.09-K22 pattern that strong systems select in code).
- G3 unfitted / hard-subset checks (D06.02-K01, D05.06-K11, C11.08-K14).
- G1 signal-gated doubt; no always-on premortem (E04.04-K05, E04.04-K22).
- G6 never abstain / keep best-so-far; do not permanently kill a line on a philosophical flag (D01.03-K04).
- G7 pay-for-itself and equal-token rule (E03.08-K26, D06.06-K16).
- G9 no debate (premortem devil’s-advocate agents stay out with G9).
- G12 budgets and foothold search; undecidability and POMDP hardness justify external budgets (D03.10-K01, C12.07-K02).
- O3 decompose remains [S]; this packet only adds a TEST-FIRST arm (D06.03-K21).
- Section 4b unstructured self-reflection and bias checklists (training-side self-correction gains do not reopen them) (D06.08-K05, E05.02-K12).
- No new numbered guardrail or state is forced by this chunk.

## Notes

- Claims in packet: 147. Claims cited in this file: 68.
- Subfield DEEP.md files opened: `C11_.../09_compression_at_inference_time` §7 and §9; `D06_.../06_global_workspace_theory` §7 and §9; `E04_.../04_pre_mortem` §7 and §9; `D06_.../03_connectionism_and_distributed_representation` §7.
- Most rows are background, human-only, or training-only. Strongest products are Not-to-add lines (persona, premortem, IIT, MML/TTT) plus eval-hygiene logging. Shortest-rule and workspace bottleneck remain untested at equal tokens. C11.09-K22 is established-negative, so length-select is TEST-FIRST only.

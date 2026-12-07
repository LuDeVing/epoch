# Computability and complexity: deep document

*Subfield D03.10. Written from evidence_a-d.jsonl, claims.jsonl (K01-K20) and critique.md in this folder. Evidence ids (a01, b05, d12...) point to lines in evidence_*.jsonl. Status marks: [E] established, [S] single-source, [C] contested. Why it matters for the agent: background for budget awareness. This subfield tells us what no amount of prompting can fix, what costs more tokens, and which limits are real versus test artefacts.*

---

## 1. What it is

Computability asks what can be decided by any mechanical procedure at all. Complexity asks how many steps, how much memory, or how much parallel depth a decidable problem costs.

Four ideas matter for an agent that thinks through a scaffold.

1. **Undecidability.** Some questions have no general procedure. The classic one is halting: no program can always tell whether another program will finish. So no fixed checker can certify all outputs of all programs. Budgets and timeouts must come from outside the reasoning (a01, a02, a28). [E]
2. **Cost classes.** Decidable problems still differ in cost. P (polynomial time), NP-complete (hard to solve, easy to check), NP-hard, and PSPACE (planning in general). Problem length does not set difficulty. Structure does (a05, b09, c15). [E] for the theory, but see section 2 for the Cook-Levin source caveat.
3. **What a transformer can compute in one pass.** A fixed-depth transformer answering directly is a parallel machine. It sits in a low circuit class (AC0 or uniform TC0, depending on precision). Problems that are inherently serial (permutation composition, graph connectivity, running an automaton) are outside its reach unless it writes intermediate tokens (a08, a09, a11, a20). [E]
4. **Chain of thought as serial compute.** The number of written steps sets the power: log steps add little, linear steps reach all regular languages, polynomial steps reach P (a09, c01). [E] Every written token is also a place where an error can enter (a12, a13, d08). [E]

The practical reading for our agent: tokens are not just words. They are serial compute and also exposure to error. A good scaffold gives serial tasks enough steps, keeps each step small and checkable, and sends tasks that a program can do better to a program.

What this subfield is not: it does not say real LLMs are weak at everything. Most theory is asymptotic. Real models have finite precision, fixed size and finite context. The theory tells us direction and shape, not thresholds.

---

## 2. History and theories in depth

### 2.1 The founding results (1930s)

- **Turing (1936), "On computable numbers, with an application to the Entscheidungsproblem."** Received 28 May 1936, read 12 Nov 1936. Turing defines computable numbers as reals whose decimals a machine can write by finite means. Section 5 gives an enumeration (every machine gets a description number, D.N.). Section 6-7 build a universal machine that reads another machine's description and imitates it. Sections 8-9 use a diagonal argument to show no machine can decide whether an arbitrary machine is circle-free. This answers Hilbert's Entscheidungsproblem in the negative. Section 9 argues that the machine model captures what a human clerk could compute by rule; that argument is intuitive, not a proof (a01, a02, a28).
- **Church (1935-36).** Church announced in 1935 that effective calculability equals recursiveness. In 1936 he proposed lambda-definable (or recursive) as the definition, and his "Note on the Entscheidungsproblem" showed the Entscheidungsproblem unsolvable. A letter of 29 Nov 1935 reports that Goedel found the lambda-definability proposal "thoroughly unsatisfactory." Church and Kleene proved lambda-definable and recursive are the same class (a03). The original Church paper (c18) was not opened.
- **Equivalence.** Turing proved lambda-definability and machine computability equivalent and found the undecidability result independently. Goedel accepted the thesis only after Turing's analysis and called it correct beyond doubt (1946: "first absolute definition of an epistemological notion"). Post (1936) objected that Church was giving a working hypothesis as a definition. Kleene named it "Church's thesis" in 1952 and "Church-Turing thesis" in 1967 (a03, a04).
- **Semi-decidability.** Halting is semi-decidable: running the program and waiting confirms halting but never confirms non-halting (a02). This is the formal root of "a timeout is not a proof."
- **Versions of the thesis.** The original is about what a human can compute by rule. Later versions add a complexity-theoretic (extended) thesis and physical versions. The SEP entry warns these later versions are "very different" claims. Goedel (1972) criticised Turing for treating the mind as static (a04, a27). Only the first half of the SEP page was read for the extended versions (a27).

### 2.2 Complexity (1970s)

- **Cook (1971) and Levin (1973):** SAT is NP-complete. SAT is in NP and every NP problem reduces to it in polynomial time. Cook's formula size is O(log(p(n)) * p(n)^3) for a machine running p(n) steps. **Karp (1972)** showed 21 combinatorial problems NP-complete. P vs NP is still open (a05). Source caveat: this came from a Wikipedia page; Cook's paper PDF was not fetched. Status [S] in claims (K02).

### 2.3 Neural networks and formal power (2019-2026)

Three strands, which look like they conflict but do not (a19, a29).

**Strand A: Turing completeness (upper bounds on what is possible).**
- Perez, Marinkovic, Barcelo (2019, ICLR): the Transformer and Neural GPU are Turing complete using only internal dense representations. Needs unbounded precision and a powerful feedforward net. Later JMLR version (2021) not opened (a06, a26, c19).
- Schuurmans (2023): a frozen Flan-U-PaLM 540B plus an external associative read-write memory simulates a universal Turing machine with 15 states and 2 symbols (U15,2), by prompt only, verified over every (state, symbol) instruction. A program outside the model runs the loop; the LLM is the transition function (b23, b24, c05).
- Schuurmans, Dai, Zanini (2024): one system prompt makes gemini-1.5-pro-001, under greedy decoding, apply each of 2,027 production rules of a universal Lag system over a 262-symbol alphabet. Removes the external memory of the 2023 paper. Needs unbounded generation (a18, a29).
- Qiu, Xu, Bao, Tong (2024): one finite transformer can compute any computable function given the right prompt; TIME(t(n)) in O(t(n)) CoT steps, O(t(n) log t(n)) total (c04).

**Strand B: limits on direct answers (lower bounds).**
- Hahn (2020): hard-attention transformers cannot model PARITY or 2DYCK unless layers or heads grow with length. Soft attention cannot do them with good cross-entropy at long length. Asymptotic, constant depth (a07, c08).
- Merrill and Sabharwal (2022/23), "The parallelism tradeoff": log-precision transformers are in logspace-uniform TC0. If L is not P they cannot do linear equalities or CFG membership. Constant depth means constant parallel time, so inherently serial problems are out of one-pass reach (a08, a24, b15).
- Feng et al. (2023): bounded-depth transformers cannot directly answer arithmetic and equation-solving unless size grows super-polynomially (assuming TC0 differs from NC1); constant-size models solve them with CoT; also dynamic programming (a10, b14, c03).

**Strand C: CoT length sets power.**
- Merrill and Sabharwal (2024, ICLR): CoT(1) = TC0; CoT(log n) inside L; CoT(n) from all regular languages to context-sensitive / TIME(n^2); CoT(poly) = P. First exact characterisation of a transformer class by a standard complexity class. Without steps, NC1-complete (automaton simulation), NL-complete (directed graph connectivity), P-complete (linear equalities, Horn satisfiability) problems are out unless classes collapse (a09, a20, b10, b11, c01).
- Li, Liu, Zhou, Ma (2024): constant-precision constant-depth transformers without CoT are in AC0. With T steps they match boolean circuits of size T; poly steps give P/poly. Empirically, S5 permutation composition is about 20 percent (chance) without CoT (a11, b12, b13, c02, c24).
- Le, Pavan, Vinodchandran (2026), "A tight hierarchy for chain of thought": for r(n) at least n and any eps > 0, CoT(r(n)) is strictly inside CoT(r(n)^(1+eps)). More steps give strictly more power. Same assumptions: log precision, saturated attention (d16). [S]
- Survey: Strobl, Merrill, Weiss, Chiang, Angluin (2024) list the assumptions (attention type, precision, uniformity, position encodings) that move the answer from AC0 to TC0 to Turing complete (a19).

**How the strands fit.** Turing-complete results need unbounded precision, memory or steps. Limit results fix log precision and bounded steps. The two give a consistent picture: a transformer is universal only in the limit of unbounded writing, and one pass is cheap and shallow (K14). [E]

### 2.4 Learnability and length generalisation

- Deletang et al. (2023, ICLR): 20,910 trained models, 15 tasks. Length generalisation follows the Chomsky hierarchy. Only networks with stack or tape memory generalise on context-free and context-sensitive tasks (a17, a25, b19, b20, c07, c25).
- Dziri et al. (2023), "Faith and fate": LLMs fit compositional tasks by matching linearised subgraphs of the computation graph seen in training, not by running the algorithm (a12, a13, a21, b16-b18, c06, c26).

### 2.5 The "Illusion of Thinking" dispute (2025)

- Shojaee et al. (2025) tested reasoning models on Tower of Hanoi, Checker Jumping, River Crossing, Blocks World, with size N as the knob. Three regimes appear (a15, b01, c13). Lawsen (2025) argued artefacts (a14, b06-b09). Four follow-ups (d01-d05) test it. Details in sections 3 and 5.

### 2.6 Budget-aware reasoning (2025-2026)

Three recent lines connect complexity to spending: per-step error measurement and voting (d06-d09), sequential versus parallel scaling by task depth (d10-d12), and routing or predicting reasoning length (d13-d15). See section 6.

---

## 3. Core findings with exact numbers

Status uses the claim ids in claims.jsonl. "Theory" rows are asymptotic and conditional on the stated assumptions.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| No general procedure decides halting / Entscheidungsproblem | Turing read 12 Nov 1936; diagonal argument over description numbers | Turing 1936 (a01, a02, a28); Church 1935-36 via SEP (a03, a04) | [E] K01 (2 independent routes: Church, Turing) |
| SAT is NP-complete | Cook STOC 1971 pp.151-158; Karp 21 problems | Cook, Levin, Karp via Wikipedia (a05) | [S] K02 |
| Direct-answer transformers (log precision, constant depth) are in uniform TC0 | cannot do NC1-, NL-, P-complete problems unless classes collapse | Merrill and Sabharwal 2022/23/24 (a08, a20, a24, b10); Feng 2023 (a10); Hahn 2020 (a07) | [E] K03 |
| CoT length sets power | CoT(log n) in L; CoT(n) regular to CSL; CoT(poly) = P | Merrill and Sabharwal 2024 (a09, c01); Li 2024 (a11) | [E] K04 |
| Serial tasks fail without steps | S5 composition about 20 percent without CoT (chance for 5 classes); near-solved with CoT past a small depth | Li et al. 2024 (a11, b13, c24); trained small models | [E] K04 |
| Feng et al. synthetic CoT | without CoT, direct answers mostly below 60 percent; 3-layer with CoT near perfect; over 95 percent even with 30 percent of data missing a CoT step plus one token corruption | Feng et al. 2023 (a10) | [S] (trained from scratch) |
| One prompted model is universal | 2,027 rules, 262 symbols, one prompt, greedy decoding (Gemini 1.5 Pro); U15,2 with external memory (Flan-U-PaLM 540B) | Schuurmans 2023, 2024 (a18, b23, c05) | [E] K05 as existence; no reliability claim |
| Length generalisation follows the Chomsky hierarchy | Transformer parity 52.0 (chance 50); modular arithmetic 24.2 (chance 20); cycle navigation 61.9; even pairs 96.4; RNN, LSTM, Stack-RNN, Tape-RNN about 100 on parity; Stack-RNN and Tape-RNN 100 on stack manipulation vs RNN 56.0; scores are best of 10 seeds, averaged over test lengths | Deletang et al. 2023 (a17, b19, b20, c07, c25) | [E] K06 (small models trained from scratch) |
| Compositional accuracy decays with graph depth and width | ChatGPT 55 percent, GPT-4 59 percent on 3x3-digit multiplication; 82.3 percent of correct 4x2 answers had a wrong step in the computation graph; GPT-3 fine-tuned on 1.8M pairs still fails out of distribution | Dziri et al. 2023 (a12, b16, b17, c06) | [E] K07 (2023 models) |
| Error compounds | P(chain right) falls exponentially with steps under independent per-step error | Dziri et al. 2023 (a13, b18, c26) | [E] as stated model; stylised |
| NP class and accuracy | mean weighted accuracy over 12 models: 0.24 P, 0.25 NP-complete, 0.02 NP-hard; NP-hard vs the others p < 0.05; 900 questions, 10 difficulty levels; fine-tuning helped P, hurt harder classes | Fan et al. 2024, NPHardEval (a22, a23, b21, b22, c09, c10, c23) | [S] K11 (one benchmark) |
| Logic-grid (CSP) accuracy collapses with size | o1-full 81.0 overall; by size 97.2 small, 92.1 medium, 78.0 large, 42.5 X-large; R1 78.7; o1-preview 71.4; o1-mini 59.7; Sonnet-3.5 36.2; Llama-3.1-405B 32.6, X-large 0.0; hidden tokens about 5,000 for o1-full | Lin et al. 2025, ZebraLogic (c11, c12) | [S] K12 |
| Majority vote and reward models add little on logic grids | GPT-4o 31.7; majority vote N=32 38.0 (N=128 37.6); reward-model BoN 33.9 to 34.8; oracle BoN N=128 69.1 (N=32 60.3); o1-preview 71.4 | Lin et al. 2025 (d12) | [S] K12 |
| Three regimes by puzzle size; effort falls near collapse | 64k token budget; collapse about N=7 Hanoi, N=2 Checker Jumping, N=10 Blocks World, N=3 River Crossing (QwQ-32B vs Qwen2.5-32B check); Hanoi N=10 needs about 1,000 moves, first failure around move 100 | Shojaee et al. 2025 (a15, b01, b02, c13, c22, b25) | [C] K08 |
| Giving the algorithm does not help | failure early in move list: about 10 percent of solution length at N=10; 15-20 percent at N=8 (255 moves, near move 40-50) | Shojaee et al. appendix (a16, b03, b05) | [E] K10 (author-reported plus d08, d04) |
| Collapse is partly an artefact | at 10 tokens per move, N max about 12-13 at 64k, 13+ at 100k; River Crossing N at least 6 with boat 3 is unsolvable; p=0.9999 over T=10,000 tokens gives under 37 percent; function output solves Hanoi N=15 in under 5,000 tokens (no sample counts) | Lawsen 2025 (a14, b06-b09, c14) | [C] K09 |
| Replication with fixes: Hanoi still fails near 8 disks | Gemini 2.5 Pro, Hanoi N=3-10, 10 trials each, staged output and two-agent dialogue both fail at about N=8; River Crossing solvable-only: N=100, k=4 (about 200 moves) solved | Dellibarda Varela et al. 2025 (d01) | [S], supports both sides |
| Tools in transcripts move the cliff | o4-mini and GPT-4o with Python solve River Crossing cases (N,k)=(2,2),(3,3),(4,3),(5,3); transcripts only | Khan et al. 2025 (d02) | [S] anecdotal |
| Tool-call environment did not stop collapse | Claude 3.7 and DeepSeek V3.1, up to 8 disks; collapse at lower disk counts than one-shot; about 40 percent of runs at n=8 reuse a seen continuation | Su et al. 2025 (d05) | [S] |
| 2026 open models saturate classic Hanoi, not flat-to-flat | standard n=3-5: R1 24/25, Kimi-K2-Think 23/25, gpt-oss-120b 25/25, Qwen3.6-27B 24/25, R1-Distill-Qwen-32B 1/25; flat-to-flat optimal solves R1 24/34, 12/33, 4/33 at n=3,4,5 | Pereira and Zuidema 2026 (d03) | [S] |
| State is encoded but degrades; steering helps | Qwen3.6-27B optimal 51 percent at max budget; steering raised optimal solves on 81 configs from 33 (41 percent) to 59 (73 percent) | Pereira and Zuidema 2026 (d04) | [S] |
| Per-step error on mechanical steps | 1-p: o3-mini low .0018; gpt-4.1-mini .0022 (T=0.1) to .0040 (T=1.0); gpt-oss-20B .0358; deepseek-v3.1 .0569; gpt-4.1-nano .3571; haiku-4.5 .1839; at 1 percent per-step error a run fails after about 100 steps | Meyerson et al. 2025, MAKER (d06, d07) | [S] K15 |
| Voting plus red-flagging gives zero errors | 20-disk Hanoi, 2^20-1 steps, gpt-4.1-mini, T=0.1, max 750 output tokens, k_min=3; cost estimates at 95 percent success: gpt-4.1-mini $3.5K (k=3), o3-mini low $9.4K, gpt-4.1-nano $41.9K (k=29); cheapest is not the best model | Meyerson et al. 2025 (d06, d07) | [S] K15 |
| Self-conditioning | at turn 100, accuracy falls as injected earlier errors rise (0 to 100 percent); scale does not fix it; thinking models do not self-condition | Sinha et al. 2025 (d08) | [S] K16 |
| Single-turn horizon at 80 percent or better | 2,176 steps (top thinking model, GPT-5 codename); Claude-4 Sonnet 432; Grok 4 384; Gemini 2.5 Pro 120; non-thinking under 5 | Sinha et al. 2025 (d09) | [S] K16 |
| Serial tasks need one long chain | on graph connectivity with hard distributions, sequential scaling beats majority vote exponentially; about 1,000 tokens needed before accuracy is non-trivial on the bridge graph | Mirtaheri et al. 2025 (d10) | [E] K17 (with d11, d12) |
| Parallel beats self-revision on QA | self-revision wrong to right under 10 percent; stops helping past about 10k tokens | Zeng et al. 2025 (d11) | [E] K17 |
| Difficulty routing saves tokens | MATH500, 1.5B model: accuracy 0.782 vs 0.796, mean length 4,796 to 2,811 (41 percent less); mode shares near 20, 32, 47 percent | Kassenaar et al. 2026 (d13) | [E] K18 (with d14) |
| Predicting needed reasoning length | up to +7.9 points GSM8K at equal tokens; closes over 50 percent of gap to oracle; layers 12-17 of 28; probe correlation about 0.74 | Brown et al. 2026 (d14) | [E] K18 |
| Agents recognise blockers more than they act on them | 54/64 (84.4 percent) recognised; strict self-awareness 26/64 (40.6 percent); harness search lifted strict SA from 45.3 to 93.8 percent on reused tasks | Chen et al. 2026 (d15) | [S] K19 |
| Planning is poor for plain LLMs; search helps | GPT-4 206/600 (34.3 percent) on Blocksworld plan generation vs Instruct-GPT3 41/600 (6.8 percent); Game of 24: CoT 4 percent, ToT b=5 74 percent | Valmeekam et al. 2022 (c15); Yao et al. 2023 (c16) | [E] K13 |
| CoT is a strict resource (theory) | CoT(r) strictly inside CoT(r^(1+eps)) | Le et al. 2026 (d16) | [S] K20 |

---

## 4. Mechanisms and models

Each model below is stated so an engineer can turn it into code or a test.

### 4.1 One pass is parallel and shallow; steps are serial

- Model: a direct answer is one forward pass through a fixed number of layers. Constant depth means a bounded number of sequential operations. Problems whose best algorithm is a long chain of dependent steps (compose 5-element permutations, follow a path in a graph, run an automaton on a long string, evaluate a circuit) do not fit.
- Writing T tokens of intermediate work gives the model T more serial steps. A rule of thumb from Li et al.: T steps can emulate a boolean circuit of size T (a11).
- Implementation hint: estimate serial depth D of the task (number of dependent operations). If the plan has fewer than about D written steps, do not expect a direct or short-CoT answer to be right. If D is large, move the work to code. Our own S0 gate can hold a table: task class, estimated D, mode.

### 4.2 Error compounds per step

- Model (Dziri, a13): per-step correct probability p; chain of n steps correct with probability about p^n if errors are independent and not corrected. At 1 percent per-step error, a run fails after about 100 steps (d06). Lawsen's version: p=0.9999 over 10,000 tokens gives under 37 percent (a14).
- MAKER gives a repair (d06): split into single-step microagents with fresh context, sample each step several times, take first-to-k agreement, and discard (red-flag) outputs that are too long or malformed. With k_min=3 this gave zero errors over 2^20-1 Hanoi steps. The required k grows as the per-step error grows: k=3 at 0.2 to 0.4 percent error, k=12 at 18 percent, k=29 at 36 percent (d07).
- Implementation hint: measure per-step error 1-p on 10K sampled steps of the mechanical task (as MAKER did), then choose k so that (1 - error_after_vote)^steps is above the target. Cost depends on 1-p, and the cheapest model is not the best model (d07).
- Caveat: MAKER's tasks have a known algorithm and an easy-to-read state. It does not show the model can discover the algorithm.

### 4.3 Self-conditioning and state loss

- Model (d08): when earlier turns in the visible history contain errors, the model is more likely to err again. Scaling model size does not remove it. Thinking models do not show it. Fix: show a clean history, or recompute the state in code each step.
- Model (d04): the puzzle state is linearly decodable at the start of reasoning but degrades during generation; injecting it back raises optimal solves. Needs activation access, so for API models the practical analogue is to restate the state in code-written text at each step.

### 4.4 Execution fails, not discovery

- Model (a16, b03, d08): with the algorithm in the prompt, accuracy still collapses at about the same N, and the first error appears within the first 10 to 20 percent of moves. So the bottleneck is faithful repetition over many steps, not knowing what to do.
- Counter-view (Lawsen, b08): if the model is asked to write a program instead of listing moves, the long enumeration disappears and a short program is correct. Unresolved at scale (section 5).
- Implementation hint: separate "choose the procedure" from "run the procedure." Let code run it.

### 4.5 Sequential versus parallel by task shape

- Serial-depth tasks: one long chain beats voting, with the gap exponential in the depth (d10).
- Wide-search or QA tasks: parallel sampling gives better coverage; sequential self-revision seldom fixes errors (under 10 percent wrong-to-right) (d11).
- NP-type logic grids: majority vote adds a few points; a reward model adds none; the oracle (pass@k) is high (d12). The selector is the bottleneck, which fits G4 and G5.
- Implementation hint: classify the task as deep (dependent chain) or wide (independent guesses). Deep: one chain with a large cap. Wide: several short samples, selected by code with a check.

### 4.6 Routing and predicting effort

- Learned router (d13): the model picks NoThink, Short or Long as its first token; caps 1,024, 3,000 and uncapped; 41 percent fewer tokens at 0.782 vs 0.796 accuracy on MATH500.
- Hidden-state predictor (d14): a small MLP on mid-layer states predicts needed reasoning tokens; a greedy allocator spends a fixed budget; up to +7.9 points over uniform budgets at equal cost.
- Both need training or hidden-state access. For a scaffold-only agent, the available proxy is the class record in S0 (past pass rate and token use per problem class), which our schema already holds as [D].

### 4.7 Tools as external tape

- Chomsky-hierarchy result (a17, b20): networks with a stack or tape generalise where plain transformers fail. Prompted LLMs can use an external memory or interpreter as that tape (b23, c05).
- Evidence for deployed agents is thin and mixed (section 5): tool transcripts help (d02); a tool-call Hanoi environment did not (d05).

### 4.8 Blocker awareness

- Model (d15): recognising infeasibility is not the same as acting on it. 84.4 percent recognised a blocker; only 40.6 percent held the correct action. A harness search (no weight update) lifted strict self-awareness from 45.3 to 93.8 percent on reused tasks. Abstention-only tuning cut success on feasible tasks.
- Implication: the check "is this feasible within budget?" should be a code-gated step with a defined action (submit best so far, call a tool, decompose), not only a model remark. G6 forbids abstaining on the first pass, so the action must be "switch mode," not "refuse."

---

## 5. What holds up

### 5.1 Holds

- **Undecidability and the Church-Turing equivalence.** Two independent routes (Church, Turing), accepted by Goedel after Turing's analysis (a03, a04). [E]
- **One-pass limits and CoT-length hierarchy.** Several independent theory groups (Merrill and Sabharwal, Feng et al., Li et al., Hahn, Strobl et al.) agree once assumptions are fixed (a19, K14). Trained small models confirm the direction (S5 about 20 percent without CoT; Feng near-perfect with CoT; parity 52.0 for the transformer). [E]
- **Error compounds with chain length.** Dziri (graph depth, 82.3 percent wrong-step figure), Shojaee (first failure within 10-20 percent of moves), Sinha (self-conditioning, horizon), MAKER (measured 1-p) all point the same way (K07, K10, K15, K16). [E] for direction. The independent-error formula is stylised; models can recover (Lawsen, a13).
- **Execution, not discovery, is the bottleneck.** Giving the algorithm did not move the collapse (a16, b03, d08). [E] per K10.
- **Serial tasks need a long chain; wide tasks favour sampling.** Three papers agree (d10, d11, d12) (K17). [E]
- **Selectors are the bottleneck for best-of-N.** Oracle 69.1 vs majority 38.0 vs reward model 34.8 on ZebraLogic (d12), consistent with G4 and G5.
- **Difficulty-aware spending saves tokens at small accuracy loss.** Two independent methods (d13, d14). [E] for math/arithmetic only.

### 5.2 Contested: Illusion of Thinking

What each side says and what the follow-ups show.

| Point | Shojaee (original) | Lawsen (rebuttal) | Follow-ups |
|---|---|---|---|
| Collapse is real | yes, past a model-specific N (a15) | token cap and truncation drive Hanoi at large N (b06) | Gemini 2.5 Pro still fails at about 8 disks with staged output (d01); Hanoi failures occur within first 10-15 percent of moves (b05), well inside limits |
| River Crossing | fails at N=3, 11 moves (b04) | N at least 6 with boat 3 is unsolvable (b07) | Confirmed: failures vanish on solvable-only instances; N=100, k=4 solved (d01) |
| Code output | not tested | Lua function solves Hanoi N=15 in under 5,000 tokens, no sample counts (b08) | Tools help in transcripts (d02); tool-call environment did not (d05) |
| 2026 models | not applicable | not applicable | classic Hanoi saturated (23-25 of 25 for four open models); flat-to-flat still breaks (d03) |

Verdict: contested but narrowed. Part of the original collapse is artefact (impossible River Crossing instances, token caps at large N). A real execution limit remains (Hanoi at about 8 disks with staged output; flat-to-flat Hanoi). Newer models memorise or learn the standard Hanoi template, so a saturated benchmark is not evidence of general execution (d03). The Lawsen code-output test is unreplicated and has no sample counts. Lawsen's own listing credits Claude Opus as a co-author (critique), so treat it as a single-author comment.

### 5.3 Failures, boundary conditions, competing explanations

- **Fine-tuning does not generalise to larger sizes.** Dziri: exhaustive training on one size range did not carry over (b18). NPHardEval: fine-tuning on benchmark pairs helped P tasks and hurt NP-complete and NP-hard (c09, c10). Different tasks, same direction (critique).
- **P vs NP-complete parity (0.24 vs 0.25).** The task set, not the class, drives difficulty below NP-hard. The "0.02" mixes many models and tasks (critique). Class labels are a weak predictor for small fixed-size instances. This matters: our S0 gate should not use class names alone as a difficulty signal.
- **Turing completeness vs reliability.** Existence results need unbounded precision, memory or steps and say nothing about correct output within a token cap (a29). Schuurmans' prompt is engineered for one model and one machine (a18).
- **Max over seeds.** Deletang scores are best of 10 seeds averaged over test lengths. They overstate typical performance (a25, critique).
- **Small trained models.** Deletang, Li, Feng use small models trained from scratch. They do not test pretrained LLMs on prompts (a17, a10, a11).
- **Sampling is not the cause of collapse.** Shojaee: temperature-zero R1 on Blocks World collapses at N=4; sampling delays collapse to N=30 (b05). Self-reported.
- **Thinking effort drops near collapse.** Most pronounced in o3-mini variants, less in Claude 3.7 thinking (c22). Observational.
- **Overthinking on easy items.** On easy problems the right answer appears early and the model keeps exploring (b25). Matches G11.
- **Tool environments are not a free fix.** About 40 percent of Hanoi n=8 runs reused a seen continuation (d05). Tools help only if the model picks a good algorithm (critique gap 3).
- **Abstention-only tuning cuts success on feasible tasks** (d15).
- **Single-lab recency.** Most 2026 papers (d03, d04, d06, d13-d16) are single-lab preprints not yet replicated.

### 5.4 Interventions: worked and did not

| Intervention | Worked | Did not work |
|---|---|---|
| Write intermediate steps on serial tasks | yes, theory and small-model data (a11, a10) | only if tokens at least the serial depth; error compounds if steps are many (a13) |
| Give the solving algorithm | no change in collapse N (a16, b03) | |
| Single-step microagents, first-to-k voting, red-flagging | zero errors over 2^20-1 steps (d06) | needs known algorithm and easy state |
| Clean history / recompute state | restores per-step accuracy in Sinha's setup (d08), steering restores state (d04) | scaling model size alone |
| Code output instead of enumeration | claimed in Lawsen (b08), transcripts (d02) | tool-call Hanoi env (d05) |
| Staged output (small pieces) | | still fails at about 8 disks, Gemini 2.5 Pro (d01) |
| Majority vote on logic grids | +6.3 points GPT-4o at N=32 | no further gain N=128 (d12) |
| Reward-model best-of-N | | +2.2 to +3.1 points vs 31.7 baseline, worse than majority (d12) |
| Self-revision on math/science QA | | wrong to right under 10 percent (d11) |
| Search over thoughts + value function | Game of 24: 4 to 74 percent (c16) | many more calls; value judgements noisy (G5) |
| Routing by difficulty | 41 percent token cut at -1.4 points (d13) | math only, small model |
| Abstention-only selection | | cut success on feasible tasks (d15) |

---

## 6. Language models

### 6.1 How models behave on these tasks

- **Compositional and serial tasks (2023 models).** Zero-shot 3x3-digit multiplication: ChatGPT 55 percent, GPT-4 59 percent. Accuracy falls toward zero as computation-graph depth and width grow. Scratchpads help, but the boost shrinks to zero with size (b16). Models match linearised subgraphs; 82.3 percent of correct 4x2 multiplications had at least one wrong step (b17).
- **Planning (PSPACE-complete in general).** Blocksworld plan generation: GPT-4 206/600 (34.3 percent), Instruct-GPT3 41/600 (6.8 percent) (c15). Later reasoning models score much higher; not re-read here.
- **NP-hard tasks (2023 models).** NPHardEval: 0.24, 0.25, 0.02 over 12 models. For TSP decision only Claude 2 and GPT-4 Turbo managed it; for the MSP task only GPT-4 Turbo, with low accuracy (c23).
- **Logic grids (2024-25 reasoning models).** o1-full 81.0 overall, but 42.5 on X-large; R1 78.7; Sonnet-3.5 36.2; Llama-3.1-405B 0.0 on X-large (c11). o1-style models scale hidden tokens with complexity (about 5,000 average) and hit a ceiling (c12).
- **Puzzle families (reasoning models, 2025).** Three regimes; collapse at N about 7 for Hanoi (a15). Effort falls near collapse. Partly artefact (section 5.2).
- **Reasoning models, 2026, open weights.** Classic Hanoi n=3-5 saturated at 23-25 of 25 for four models; R1-Distill-Qwen-32B 1/25. Flat-to-flat Hanoi optimal solves: R1 24/34, 12/33, 4/33 (n=3,4,5) (d03).
- **Long mechanical runs.** Per-step error 0.18 to 0.57 percent for the best models, 3.6 to 5.7 percent for gpt-oss-20B and deepseek-v3.1, 18 to 36 percent for small models (d07). Single-turn horizon at 80 percent: under 5 (non-thinking), 120 (Gemini 2.5 Pro), 384 (Grok 4), 432 (Claude-4 Sonnet), 2,176 (top thinking model) (d09). Mid-2025 API models.

### 6.2 What changed behaviour and by how much

| Change | Effect | Source |
|---|---|---|
| Thinking vs no thinking | at turn 100, thinking models are stable against injected errors; non-thinking models degrade (d08). Horizon under 5 vs 120 to 2,176 steps (d09). Middle regime favours thinking, easy regime favours non-thinking (a15) | d08, d09, a15 |
| Giving the algorithm | none on collapse N | a16, b03 |
| Larger model | does not remove self-conditioning | d08 |
| Fine-tuning on benchmark | up on P, down on NP-complete and NP-hard; no transfer to larger sizes | c09, c10, b18 |
| Scratchpad | boost falls to zero as complexity grows (2023 models) | b16 |
| Step splitting + voting | per-step error offset; zero errors over 2^20-1 steps | d06 |
| Staged output | no fix at about 8 disks for Gemini 2.5 Pro | d01 |
| Code/tool use | helps in transcripts; not in a Hanoi tool env | d02, d05 |
| Sampling (majority vote) | +6.3 GPT-4o at N=32 on ZebraLogic; none at N=128 | d12 |
| Search over thoughts | 4 to 74 percent on Game of 24 | c16 |
| Steering state into activations | optimal solves 41 to 73 percent over 81 configs | d04 |
| Routing by difficulty | -41 percent tokens, -1.4 points on MATH500 | d13 |
| Predicted token allocation | +7.9 points GSM8K at equal tokens | d14 |
| Harness-level blocker search | strict SA 45.3 to 93.8 percent on reused tasks | d15 |

### 6.3 The honest gap

Almost all LLM numbers on complexity-class tasks come from 2022-2023 models. For 2025-2026 frontier reasoning models the evidence is Shojaee, ZebraLogic and a few preprints (critique). No source tests budget awareness directly: a model estimating its own needed tokens or serial depth before solving, then acting. d14 does this with hidden states in a 1.5B model; d15 tests blockers, not budgets.

---

## 7. What our agent should take

Format: item | schema part | status | evidence ids.

### Add now (established)

1. **Give serial-depth tasks room to write steps; never expect a direct answer.** When code can show the task is a dependent chain (composition, path-following, long arithmetic, automaton simulation), set the mode to step-by-step or tool, with a token allowance at least the estimated depth. Schema part: S0 gate (mode choice) and G12 (spend by difficulty). [E] K03, K04. Ids: a08, a09, a11, a20, b13, c24.
2. **Offload long mechanical execution to code, not to the model's text.** Anything with more than about 100 dependent mechanical steps (at 1 percent per-step error the run fails after about 100 steps) should be a program or a tool call, not a written list. Schema part: O (new use of tool as tape, under S4 test; fits G5 "code selects") and memory. [E] K06, K07, K10. Ids: a17, a12, a13, d06, d07, a16, b03.
3. **Keep the visible history clean.** Do not leave earlier wrong steps in the context for later steps; recompute state in code and restate it. Schema part: S3 (fresh context per attempt already) and S5 (show only the located failing output). [S] by K16 for the size of effect, but consistent with S3's existing design. Listed under "Test first" for the number; the design rule is already in the schema.
4. **For wide tasks use short independent samples with a code selector; for deep tasks use one long chain.** Schema part: G11/G12, S3 mode. [E] K17. Ids: d10, d11, d12.
5. **Do not trust majority vote or a reward model to rescue hard logic puzzles.** Majority vote +6.3 points, reward model +2.2 to +3.1, versus oracle 69.1 (GPT-4o on ZebraLogic). The selector must be a code check (G5). [S] K12 for numbers, [E] for the principle (G4, G5). Ids: d12, c12.
6. **Citing theory: state the regime.** Bounded vs unbounded CoT, precision, uniformity. Schema part: documentation rule, no code. [E] K14. Ids: a19, a29.
7. **Do not use "the algorithm was in the prompt" as proof of execution.** Check first-error position. Schema part: S8 VERIFY (verify the unfitted part). [E] K10. Ids: a16, b03, b05.
8. **Impossible or unsolvable inputs must be possible outcomes.** A problem may have no solution, or no solution within budget. Score truncation separately from error. Schema part: G6 stays (submit best so far), plus a logged flag "truncated" and "infeasible." [E] by d01 on River Crossing (single replication; the logic is certain, since N at least 6 with boat 3 is a known unsolvable case: K09). Ids: b07, d01, a14.

### Test first (single-source, contested or untested)

1. **Per-class token and error table in S0 (the class record).** Record per problem class: plain pass rate, tokens used, first-error step. Use it to pick mode. Schema part: S0, Memory (class record, [D] now). Status [S]. Ids: d13, d14, G12. Closest evidence: d13, d14 (model-internal routers, math only).
2. **Pre-solve feasibility and token estimate.** Ask the agent for "can I do this within budget? how many steps?" before solving; code compares with the budget and picks mode. Schema part: G (budget awareness), S0. Status [S], gap (no direct study). Ids: d14, d15, K18, K19. This is the main budget-awareness candidate for this subfield.
3. **Step-level voting on mechanical steps (MAKER style).** Schema part: O (decompose to one step, vote), G. Status [S]. Ids: d06, d07.
4. **Code output vs step listing at equal tokens.** Schema part: O/tool use. Status [C]. Ids: b08, d02, d05, a14.
5. **Restating state in code-written text each step (state restoration).** Schema part: memory/S5. Status [S] (steering analogue only). Ids: d04, d08.
6. **Routing by complexity class (easy: no thinking; medium: thinking; hard: decompose or tool) vs always-think.** Schema part: S0, G11. Status [S]. Ids: d13, a15, c13. Not tested on complexity classes.
7. **Tool loop with solver (SAT, Z3, planner) vs pure LLM at equal tokens on NPHardEval-type tasks.** Schema part: O, S4. Status: no direct evidence (critique gap 9). Ids: c16, c20 (not opened).
8. **Persistent scratch file for long procedures.** Schema part: memory. Status: no direct evidence (gap 8). Ids: a18, b23.
9. **Tree search with an external verifier at equal tokens.** Schema part: S3/S4, O. Status [E] for Game of 24 (4 to 74 percent) but cost not matched in the source. Ids: c16.

Where the research disagrees with the schema: nothing found. G11 ("think briefly by default") is consistent with b25 (overthinking on easy items) and with the middle-regime finding; but G11's "prefer several short attempts over one long one" is wrong for serial-depth tasks (d10). We propose a note: "except where the task is a dependent chain of depth D greater than the short budget." This is [E] on K17 (three sources), and should go through the section 8 change rule of SCHEMA.md.

---

## 8. Concrete tests on our bench

All arms equal in total tokens, including setup cost (G7). Items are generated by code so size N and answer are known.

| Test | Item type | Arms (equal tokens) | Metric | Expected effect |
|---|---|---|---|---|
| T1: serial depth vs mode | S5 permutation composition of length L in {5, 10, 20, 40, 80}; modular sum; graph path-following | (a) direct, (b) short CoT capped at L/2 tokens, (c) CoT with allowance at least 3L tokens, (d) code tool | accuracy by L; first-error position | direct near chance for L at least 20; (c) beats (b) when allowance at least L; (d) at about 100 percent |
| T2: length of procedure | Tower of Hanoi N=3-12, output move list; also flat-to-flat variant n=3-5 | (a) list moves, (b) write a function then run it in a tool, (c) one-step microagents with k=3 vote | accuracy; first-error position; truncation flag separate from error | (a) collapses near N=8 to 10; (b) wins if the model picks a good algorithm; (c) wins at any N; flat-to-flat is a stress test |
| T3: per-step error and voting | 1,000-step mechanical task (running sum with dictionary lookup, as Sinha) | single sample vs first-to-k=3 voting with red-flag at 750 tokens | first error step; per-step 1-p; cost per run | voting extends first error step by orders of magnitude; cost per step about 3 to 4 samples |
| T4: clean vs dirty history | same task as T3, 100 turns | (a) full history with natural errors, (b) code-restated state only, (c) history with injected 50 percent errors | turn-100 accuracy | (b) at or above (a); (c) lower for non-thinking arms; small or zero gap for thinking arms |
| T5: pre-solve feasibility | mixed set of tasks with depth from 5 to 200 plus 10 percent impossible instances (unsolvable River Crossing, unsatisfiable CSP) | (a) always attempt, (b) model predicts steps and feasibility, code routes to mode, (c) class-record router (past pass rate) | accuracy at equal total tokens; calibration of predicted vs actual tokens; false-abstain rate | (b) or (c) saves tokens at no more than 2 points loss (compare d13: 41 percent savings at -1.4); (b) must not abstain on first pass (G6) |
| T6: wide vs deep sampling | graph connectivity (deep) vs ZebraLogic puzzles of size Small, Large, X-large (wide) | one chain at 4k tokens vs 4 samples at 1k with code vote | accuracy | one chain wins on deep; samples win or tie on wide small puzzles; neither fixes X-large |
| T7: selector for best-of-N | ZebraLogic grids with Z3 check | majority vote, reward model, code check (Z3) at N=8 | accuracy | code check approaches oracle; vote about +6 |
| T8: solver in the loop | NPHardEval-style TSP decision, graph colouring, 3-SAT at 10 sizes | pure LLM, LLM + SAT/Z3 tool, LLM writes the encoding | accuracy by class; parse failure | solver arm near 100 percent if the model encodes correctly; test encode-error rate |
| T9: tree search | Game of 24, Blocksworld plan generation | CoT, best-of-N, ToT b=5 with code verifier | accuracy at equal calls | 4 vs 74 percent shape; verify cost |

Run each at 3 seeds minimum. Report confidence intervals; d03 shows how wide counts of about 33 per cell are.

---

## 9. What does not transfer, and why

- **Undecidability.** The agent faces finite tasks with timeouts. Halting matters only as a reason to never trust a "this will finish" claim. It gives no usable number.
- **Asymptotic classes at fixed size.** TC0, NC1, P-completeness are about growth with input length. A task of 8 numbers can be inside the model's reach even if the class is outside. P vs NP-complete accuracy was 0.24 vs 0.25 on small fixed instances (a22). Do not use class labels as a difficulty signal.
- **Turing completeness.** Needs unbounded precision, memory or steps (a06, a29). No claim about reliability. The 2,027-rule Lag system is an existence proof, not a performance claim.
- **Chomsky-hierarchy generalisation.** Trained from scratch on synthetic data with best-of-10-seeds scores (a17, a25). Pretrained LLMs given prompts are a different object.
- **Hanoi as a test of reasoning.** It has branching factor 1 and constant per-move work (b09). Failure measures long-run fidelity, not depth of thought. Saturated for 2026 open models on the standard task (d03).
- **Hidden-state predictors and steering (d04, d13, d14).** Need weights or activations; not available on closed APIs and trained on one distribution.
- **MAKER's zero-error result.** Needs a known algorithm and a state that a one-step agent can read. It does not show open-ended tasks can be decomposed this way.
- **Tree-search cost figures.** Game of 24 gain of 70 points (4 to 74 percent) is for a task with a cheap, exact verifier; our value judgements are noisy (G5).
- **Blocker awareness (d15).** Tests missing prerequisites in terminal tasks, not serial depth or token budget.

---

## 10. Open questions

1. Can an LLM predict, before solving, that a task exceeds its serial-depth or token budget, and act on it? No direct study; d14 uses hidden states, d15 tests blockers (K19).
2. Do frontier 2025-2026 reasoning models (o3, R1, Claude thinking) show the three regimes once output caps and impossible instances are fixed? Partly closed: mixed (d01, d03).
3. At equal tokens, does writing code beat listing steps across tasks of varying depth? Anecdotal only (d02, d05, b08).
4. Does step-level verification (not only voting) restore reliability? MAKER uses voting; independent step checkers not compared.
5. Which formal results hold for real finite-precision models at practical context lengths? Only a tighter asymptotic hierarchy found (d16).
6. Does an external persistent scratch file improve deployed agents on long procedures? No study (gap 8).
7. Solver-in-the-loop vs pure LLM at equal tokens on NPHardEval-type tasks? One SMT-supervised training paper (2609.34660) found but not opened; no direct study (gap 9).
8. Is the NP-complete/NP-hard drop (0.25 to 0.02) a class effect or a task-mix effect? NPHardEval's class labels average over different tasks (c09).
9. Does best-of-N or majority vote help more than one long chain on NP-complete instances at equal tokens? Split answer so far (d10, d11, d12), no matched replication.
10. Is Lawsen's code-output result real at scale? No sample counts reported (b08).
11. How does flat-to-flat Hanoi compare across closed frontier models? Only open weights tested (d03).
12. Do routers learned for math (d13, d14) carry to serial-depth tasks?

---

## 11. Sources

[V] = opened and read this session (PDF or full HTML text). [M] = snippet or listing only, or not opened.

| Marker | Source | URL |
|---|---|---|
| [V] | Turing (1936) On computable numbers, with an application to the Entscheidungsproblem (read from a mirrored PDF; journal version not opened) | https://www.cs.virginia.edu/~robins/Turing_Paper_1936.pdf |
| [M] | Turing (1936) journal version | https://doi.org/10.1112/plms/s2-42.1.230 |
| [M] | Church (1936) An unsolvable problem of elementary number theory | https://doi.org/10.2307/2371045 |
| [V] | Copeland, Stanford Encyclopedia of Philosophy: The Church-Turing Thesis (first 100,000 of 199,928 characters; extended-thesis sections not read) | https://plato.stanford.edu/entries/church-turing/ |
| [V] | Cook (1971), Levin (1973), Karp (1972), via Wikipedia "Cook-Levin theorem" (secondary; Cook PDF not fetched) | https://en.wikipedia.org/wiki/Cook%E2%80%93Levin_theorem |
| [V] | Perez, Marinkovic, Barcelo (2019) On the Turing completeness of modern neural network architectures | https://arxiv.org/abs/1901.03429 |
| [M] | Perez, Barcelo, Marinkovic (2021) Attention is Turing complete, JMLR 22 | https://jmlr.org/papers/v22/20-302.html |
| [V] | Hahn (2020) Theoretical limitations of self-attention in neural sequence models | https://arxiv.org/abs/1906.06755 |
| [V] | Merrill and Sabharwal (2022/2023) The parallelism tradeoff: limitations of log-precision transformers (key claims from the opened a-lines; c21 listing not opened) | https://arxiv.org/abs/2207.00729 |
| [V] | Merrill and Sabharwal (2024) The expressive power of transformers with chain of thought, ICLR | https://arxiv.org/abs/2310.07923 |
| [V] | Feng, Zhang, Gu et al. (2023) Towards revealing the mystery behind chain of thought | https://arxiv.org/abs/2305.15408 |
| [V] | Li, Liu, Zhou, Ma (2024) Chain of thought empowers transformers to solve inherently serial problems | https://arxiv.org/abs/2402.12875 |
| [V] | Strobl, Merrill, Weiss, Chiang, Angluin (2024) What formal languages can transformers express? A survey | https://arxiv.org/abs/2311.00208 |
| [V] | Deletang et al. (2023) Neural networks and the Chomsky hierarchy, ICLR | https://arxiv.org/abs/2207.02098 |
| [V] | Dziri et al. (2023) Faith and fate: limits of transformers on compositionality | https://arxiv.org/abs/2305.18654 |
| [V] | Schuurmans (2023) Memory augmented large language models are computationally universal | https://arxiv.org/abs/2301.04589 |
| [V] | Schuurmans, Dai, Zanini (2024) Autoregressive large language models are computationally universal | https://arxiv.org/abs/2410.03170 |
| [V] | Qiu, Xu, Bao, Tong (2024) Ask, and it shall be given: Turing completeness of prompting | https://arxiv.org/abs/2411.01992 |
| [V] | Fan, Hua, Li, Ling, Zhang (2024) NPHardEval (a22/a23 mislabel authors as "Hong et al."; the correct authors are Fan et al.) | https://arxiv.org/abs/2312.14890 |
| [V] | Lin et al. (2025) ZebraLogic: on the scaling limits of LLMs for logical reasoning, ICML | https://arxiv.org/abs/2502.01100 |
| [V] | Valmeekam et al. (2022) PlanBench | https://arxiv.org/abs/2206.10498 |
| [V] | Yao et al. (2023) Tree of Thoughts | https://arxiv.org/abs/2305.10601 |
| [M] | Kambhampati et al. (2024) LLMs can't plan, but can help planning in LLM-Modulo frameworks | https://arxiv.org/abs/2402.01817 |
| [V] | Shojaee et al. (2025) The illusion of thinking | https://arxiv.org/abs/2506.06941 |
| [V] | Opus and Lawsen (2025) The illusion of the illusion of thinking | https://arxiv.org/abs/2506.09250 |
| [V] | Dellibarda Varela, Romero-Sorozabal, Rocon, Cebrian (2025) Rethinking the illusion of thinking | https://arxiv.org/abs/2507.01231 |
| [V] | Khan, Madhavan, Natarajan (2025) A comment on The Illusion of Thinking | https://arxiv.org/abs/2506.18957 |
| [V] | Pereira, Zuidema (2026) Transformers struggle to use their emergent world models (Hanoi) | https://arxiv.org/abs/2608.07077 |
| [V] | Su, Li, Marques, Flint, Zhu, Dev (2025) Limits of emergent reasoning of LLMs in agentic frameworks | https://arxiv.org/abs/2510.15974 |
| [V] | Meyerson et al. (2025) Solving a million-step LLM task with zero errors (MAKER) | https://arxiv.org/abs/2511.09030 |
| [V] | Sinha, Arun, Goel, Staab, Geiping (2025) The illusion of diminishing returns: measuring long-horizon execution in LLMs | https://arxiv.org/abs/2509.09677 |
| [V] | Mirtaheri, Edelman, Jelassi, Malach, Boix-Adsera (2025) Let me think! A long chain-of-thought can be worth exponentially many short ones | https://arxiv.org/abs/2505.21825 |
| [V] | Zeng, Cheng, Yin, Zhou, Qiu (2025) Revisiting the test-time scaling of o1-like models | https://arxiv.org/abs/2502.12215 |
| [V] | Kassenaar, Yang, Francois-Lavet (2026) Learning when to think: adaptive reasoning for test-time compute | https://arxiv.org/abs/2608.20256 |
| [V] | Brown, Muppidi, Shahout (2026) Predictive scheduling for efficient inference-time reasoning | https://arxiv.org/abs/2602.01237 |
| [V] | Chen, Hayashi, Zhang, Wu (2026) Agentic self-awareness: aligning knowing, acting, and holding | https://arxiv.org/abs/2610.19226 |
| [V] | Le, Pavan, Vinodchandran (2026) A tight hierarchy for chain of thought | https://arxiv.org/abs/2611.09759 |
| [V] | Wang et al. (2026) RoSci: exploring robustness in science VLMs (peripheral; abstention scoring) | https://arxiv.org/abs/2611.27750 |
| [M] | Zheng et al. (2026) Parallel-Probe: towards efficient parallel thinking via 2D probing (listing only) | https://arxiv.org/abs/2602.03845 |
| [M] | SMT-supervised training paper, id 2609.34660 (found in gap search; not opened) | https://arxiv.org/abs/2609.34660 |

Note: some 2026 arXiv ids were recorded as found by the earlier search stage and are cited as recorded.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 10 established claims: 7 confirmed as written, 3 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **D03.10-K10** (reworded: the sources support less). Shojaee et al. say the collapse point stays 'roughly the same' with the algorithm in the prompt (Hanoi and Checker Jumping) and that failures come within about 10% of the solution at N=10 and about 15% at N=8, so '10-20 percent' is a bit wide; the 'execution, not discovery' reading is the authors' interpretation resting on this single paper (Sinha et al. support execution failure on a different task, and Pereira and Zuidema attribute Hanoi failure to losing the state representation). Corrected claim: Giving the solving algorithm in the prompt does not move the collapse point on Tower of Hanoi and Checker Jumping (Shojaee et al.), and Hanoi failures occur early in the move list (within about 10-15% of the solution at N=8-10), which the authors read as an execution failure rather than a failure to discover the algorithm; other work (Sinha et al.; Pereira and Zuidema) is consistent with execution or state-maintenance failure.
- **D03.10-K13** (reworded: the sources support less). Numbers confirmed (PlanBench Table 1: GPT-4 Blocksworld plan generation 206/600 = 34.3%, Instruct-GPT3 41/600; ToT on Game of 24 GPT-4 CoT 4% vs ToT 74%), but these are 2022-2023 models, Game of 24 is a different task from Blocksworld planning, and the PSPACE-complete remark is not on the PlanBench abstract page; the present-tense 'plain LLM planning is poor' is not dated. Corrected claim: For 2022-2023 models, plain LLM planning (PSPACE-complete in general) was poor: GPT-4 solved 34.3 percent (206 of 600) of Blocksworld plan-generation instances; separately, search over thoughts (Tree of Thoughts) raised GPT-4 on Game of 24 from 4 to 74 percent.
- **D03.10-K17** (reworded: the sources support less). Mirtaheri et al. support exponential advantage of one long chain on bridge-graph connectivity (theory in a heuristic query model, plus experiments), and Zeng et al. report wrong-to-right revisions always below 10% and parallel sampling giving larger coverage than sequential revision; but Zeng's coverage comparison was only on AIME with R1-Distill-32b and QwQ (not GPQA), and Mirtaheri's s1-32B AIME2024 result says sequential scaling cannot be efficiently replaced by parallel on math, which cuts against the claimed split by task type. Corrected claim: Sequential vs parallel scaling depends on the task: on serial-depth tasks (graph connectivity, bridge graph) one long chain beats majority voting exponentially in a heuristic query model, with experiments agreeing, and Mirtaheri et al. also report sequential scaling cannot be efficiently replaced by parallel on AIME2024 with s1-32B; in contrast, Zeng et al. find that on AIME, for R1-Distill-32b and QwQ, parallel sampling gives better coverage than sequential self-revision at equal tokens, and revision turns wrong answers right in under 10 percent of cases.
- **D03.10-K07** (now single-source: only one opened source, code check).

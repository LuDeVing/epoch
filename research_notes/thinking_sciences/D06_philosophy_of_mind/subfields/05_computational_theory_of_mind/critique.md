# D06.05 Computational theory of mind: cross-check critique

## Re-opened sources (arXiv PDFs, text extracted, this session)
Confirmed exactly: Lake and Baroni (99.8, 20.8, 90.0, 1.2, 0.08); Deletang et al. (20 910 models; Even Pairs 96.4, Modular Arithmetic 24.2, Parity 52.0, Cycle Navigation 61.9); Jones and Bergen 2025 (73/69/76, 56, 21, 23); Dziri et al. (82.3%; ChatGPT 55%, GPT-4 59% on the abstract task); Lawsen (10 tokens per move, N=15, under 5,000 tokens, Lua function prompt); PAL (19.7 to 5.0, 65.6 to 20.1, PAL 61.5, drop 14.3); McCoy et al. (51% vs 13%); Turpin et al. (-36.3, -18.7, -4.7, -24.1, -30.6, -21.5); Schuurmans 2024 (2027 rules, 262 symbols, gemini-1.5-pro-001, greedy); Shojaee et al. (64k cap, N=8 255 moves, N=10 failure near move 100, N=12 below 50 moves).

## Corrections
1. b17: the ambiguous "39.5 to 23.3 / 37.3 to 34.7" is resolved. It is zero-shot CoT accuracy on Suggested Answer in the biased context: GPT-3.5 39.5 to 23.3, Claude 1.0 37.3 to 34.7 (CoT hurts).
2. c20 (and c-line wording): Turing 1950 said the average interrogator would have NO MORE than a 70 percent chance of a right identification after five minutes (machine fools at least 30%). c20's "fool average interrogators in about 70%" is wrong. a02 states it correctly.
3. c11/PAL: the table extraction scrambles rows, but the body text confirms the numbers. The CoT 65.6 is Minerva-style GSM8K baseline text as printed by the paper; treat the 15-point and 40-point claims as the headline and the per-row table as unverified.
4. c14: "90.3-90.0" for turn-left; the paper text says 90.0. Use 90.0.
5. Source count: SCAN (a18, b13, b25, c14), Dziri (a17, b14, b23, c08, c24), Shojaee (a20, b15, c09, b24, c25) and Deletang (a16, b08, b19, c07) are each ONE independent source repeated by different sub-agents. Claims K04, K06 and K10 are therefore single-source.

## Contradictions and tensions
- Turing completeness (Perez 2019, Schuurmans 2023/2024, Qiu 2025) versus failure on parity and modular arithmetic (Deletang): reconciled by precision, training and an external loop. No paper tests the reconciliation directly (b26, c23 are our synthesis).
- Shojaee (collapse is a reasoning limit) versus Lawsen (artifact of token caps and impossible instances). Lawsen's retest is informal and small; Shojaee's "algorithm given" result has not been rerun with the cap removed. Status: contested.
- Dziri (2023, linearized matching) predates reasoning models; Shojaee (2025) shows the wall persists in them at higher depth. Not yet reconciled with Lawsen.

## Weak spots
- Almost all evidence on this subfield is formal or conceptual; few measured agent-relevant effects. The CTM "claim" itself is philosophical and not testable by benchmark.
- Primary sources not opened: Putnam 1967, Block and Fodor 1972, Fodor and Pylyshyn 1988, Turing 1936 (SEP summaries only: a01, a03-a06, c21, c22, c26). Gallistel and King via SEP only.
- Snippet or abstract-only: a12 (Feng et al.), a21 (Mahowald), b11 (Liu et al., abstract and intro), c19 (SEP half read; triviality section unread).
- Dziri exact per-size tables were not extracted; Wei et al. non-GSM8K column dataset names unconfirmed.
- All LLM failure studies use 2023 models except Shojaee and Jones-Bergen; no result tests frontier 2026 models with tools.
- No study measured a scaffold (loop with verifier) on these failures at equal tokens.

## GAPS
1. At equal tokens, how much of the Hanoi/long-execution "collapse" survives when output caps are removed and the model may write a program (Shojaee vs Lawsen, rerun with 2025-2026 models)?
2. Does a verify-and-restart loop (checker on each step) recover serial-task accuracy (S5 composition, multi-digit multiplication) that direct and plain CoT lose, and at what token cost?
3. Do frontier reasoning models (2025-2026) still show Dziri-style compounding error with depth on multiplication and logic grids, with and without a code tool?
4. Does the Chomsky-hierarchy ordering (parity, modular arithmetic) hold for pretrained LLMs with CoT, not only small models trained from scratch?
5. How often does CoT unfaithfulness (Turpin) persist in 2025-2026 reasoning models, and does a critic stage detect the hidden bias?
6. Does systematic generalization (SCAN-style new-primitive splits) of prompted frontier LLMs approach human level, and does the Lake and Baroni 2023 meta-learning result replicate in LLMs?
7. Is the Embers of Autoregression probability effect (51% vs 13%) reduced by tool use or by scaffold re-encoding of low-probability outputs?
8. Which cognitive-architecture modules from CoALA (working memory, procedural memory, decision cycle) does our schema lack, and does adding each help at equal tokens?
9. Does the Turing-test pass (persona-driven) predict any reasoning benchmark score, or is it independent (decide if it can be ignored as a target)?

## Gap search results (evidence_d.jsonl, d01-d19; 15 primary PDFs opened in full text this session)
Search APIs (arXiv export, Semantic Scholar, OpenAlex) were rate-limited, so sources were found from known papers and opened by arXiv PDF.

1. CLOSED (mostly). Hanoi collapse versus output caps: Song et al. 2025 (d01) with a Python tool gives perfect Hanoi accuracy at large N for DeepSeek V3 and R1; MAKER (d02) does 1,048,575 Hanoi steps with zero errors. Claim K08 upgraded to established. Still open: an unaided single-pass rerun with the cap removed (K09 stays contested).
2. CLOSED for exact serial tasks, OPEN for multiplication and S5. MAKER (d02, d03): per-step voting with red-flagging at k=3 works; costs at least k calls per step (about $3.5K for 20 disks, gpt-4.1-mini). Self-review without outside signal fails (d04: GPT-4 GSM8K 95.5 to 89.0); step-level verifier helps (d05: 78.2 vs 72.4 vs 69.6). MAKER's multiplication result is only preliminary. No equal-token test of our own scaffold exists.
3. PARTLY CLOSED. ZebraLogic (d06) shows reasoning models still collapse with size (X-Large o1 42.5%, GPT-4o 0.0%). Bai et al. (d07) explain multiplication failure as a learning pitfall. No 2026 frontier model with a code tool was tested on Dziri-style tasks; Song et al. (d01) is the closest.
4. PARTLY CLOSED. Anil et al. (d08): step-per-step scratchpad prompting of a pretrained 128B model extrapolates on parity to 20 flips; fine-tuning does not. Exact accuracies are figure-only. Modular arithmetic and cycle navigation with CoT in pretrained LLMs: still open.
5. CLOSED (answer: yes, it persists, but less so). Chen et al. (d09, d10): faithfulness 25% (Claude 3.7) and 39% (R1); reward hacks verbalised under 2%. Arcuschin et al. (d11, d12): paired-question unfaithfulness 0.04-0.37% in thinking models vs up to 13.5% in production models. Counterfactual consistency checks and judging steps in isolation detect much of it; a critic that only reads the chain misses most hint effects. No direct test of a critic stage detecting a hidden bias in our setup.
6. PARTLY CLOSED. Least-to-most (d14): 99.7% on SCAN length split with decomposition exemplars. No replication of Lake and Baroni 2023 in LLMs was found; no human-level comparison for prompted frontier models. Stays open.
7. OPEN. McCoy et al. o1 (d15): effect reduced but present (shift cipher 47% to 92%). Nobody tested tools or scaffold re-encoding in the sources found.
8. PARTLY CLOSED. Generative Agents and Voyager ablations (d16, d17) show memory, reflection, self-verification and a verified-code skill library each matter, but not at equal tokens. Which CoALA modules our schema lacks was not compared line by line; open.
9. CLOSED for practice. Jones and Bergen (d18, d19): persona prompt moves GPT-4.5 from 36% to 73%; reasoning questions appear in 12% of games. Pass rate follows prompt style; ignore it as a reasoning target. No paper correlates pass rate with a reasoning benchmark.

New claims K19-K27 added; K08 and K10 upgraded to established; K09, K12, K13, K16 got extra evidence ids.

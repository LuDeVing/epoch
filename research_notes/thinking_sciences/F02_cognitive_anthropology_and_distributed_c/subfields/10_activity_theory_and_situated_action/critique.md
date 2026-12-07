# Critique and cross-check: Activity theory and situated action (F02.10)

State note: the earlier run's critique.md, claims.jsonl and evidence_d.jsonl were not on disk, so they were written fresh here. evidence_a/b/c were kept unchanged (83 lines).

## Numbers re-opened this session (arXiv PDFs read via pdftotext)
Confirmed: ReAct ALFWorld 71% / 45% / 37%, worst ReAct 48%, gain 33-90% mean 62% (a19, b10, c03). PlanBench GPT-4 206/600 (34.3%), InstructGPT-3 41/600 (b15). ADaPT ALFWorld 71.6 vs Reflexion 57.5, up to 28.3 points (b18, c05). ReWOO 64% fewer tokens, +4.4 accuracy, HotpotQA ReAct 40.8 / 9795 tokens (c07). Huang et al. GSM8K GPT-3.5 75.9 vs oracle 95.5, GPT-4-Turbo 91.5 start (b14). Plan to Action: reordered plan 38.3% to 38%, reminder every five steps (c15, c16). Plans Fade Fast: 56.7% vs 22.0%, probe R2 0.847 (c18). He et al.: N=248, 1.8% at plan quality 1-2 (c20). Oota et al.: 0.48 to 0.92 ALFWorld (c17; the 22-45% figure was not re-found by grep, treat as abstract-level). Kraishan: 27.7% steps dropped, 9.4% actions referenced, 0.357 mean divergence.

## Corrections
1. c01: the 5,851 sessions are the corpus. Divergence (mean 0.357, SD 0.321) and the 27.7% dropped-step figure come only from the 2,646 sessions with both a recoverable plan and an action log. Do not cite 27.7% as over 5,851.
2. c02: the 35.3% unsupported-claim rate is adjudicator-dependent. The authors do not build on it and call it a lower bound, descriptive only. Do not treat as a firm rate.
3. c01: the authors say the 0.870 "emergent action" rate mostly reflects plan length (median 6 plan units vs 59 actions), not improvisation. Do not read it as evidence that agents act outside plans.
4. c05/b18: ADaPT 71.6 is with GPT-3.5 completion; b18 mixes it with abstract gains of 28.3 points. Quote with the model.
5. a19/b10/c03 and a24/b13/c24 are duplicates of the same papers; independent source counts in claims.jsonl count papers, not lines.

## Contradictions between sources
- ReWOO (plan-first, no observation, wins on tokens and accuracy) vs ReAct and ADaPT (interleaving wins). Reconciled only by task predictability; ReWOO itself admits ALFWorld-type tasks break it (c09).
- Plan to Action: order of early phases hardly matters, yet plan quality matters a lot (He et al., bad plan worse than none). Plausible reading: content and completeness matter, order does not; one source each.
- Vera and Simon vs Suchman, Greeno and Moore, Clancey: theory dispute, no data (K15 contested).
- Reflexion gains vs Huang et al.: gains hold only with an external success signal.

## Weak spots
- Suchman 1987, Vygotsky experiments and Leontiev are theory or small qualitative studies: no effect sizes. The LLM side supplies nearly all numbers.
- Many 2026 preprints (c01, c14, c17, c18, c19, c21, c22) are single-team, unreplicated, and use few models (4 in c14).
- Implementation-intention numbers (b06) come from a Wikipedia summary; Gollwitzer and Sheeran 2006 (d about 0.65, k=94) was recalled, not opened.
- Wood, Bruner and Ross 1976 and Suchman copier study sample were not opened.

## Seen only in snippets or not opened
a17, a26, a27, b07, b08, b09, b27, c26 (scanned PDF), c27, c28, c29. c21 (planning representation) and c19 lack full result tables in the evidence line.

## GAPS
1. At equal tokens, does replan-on-failure (ADaPT style) beat interleaved ReAct and plan-first on a strong current model, or is the 2023 gap gone with stronger executors?
2. Does a plan-adherence check (declared vs executed steps) improve success, or does enforcing adherence hurt, given that divergence predicted repair?
3. Which plan formats and contents drive success (Zambrano c21 numbers; completeness vs order), and what is the minimum plan worth writing?
4. How should the scaffold decide plan rigidity per task (predictability gate), and is there a cheap signal for it?
5. Does pinning or periodically re-injecting the plan help at equal tokens on long tasks, and at what interval?
6. How much of 2023 planning failure (PlanBench 34%) persists in reasoning models (o1 class, 2025-26) on obfuscated domains?
7. Do the 2026 plan-following results (c14, c17, c18) replicate on other models and benchmarks beyond SWE and ALFWorld?
8. Primary check of Gollwitzer and Sheeran 2006 and Suchman's copier study: what conditions make plans help or hurt humans, and do they map to agents?
9. Is there any controlled test of Engestrom-style contradiction surfacing (expansive learning) in multi-agent LLM systems?
10. Do stored skill or routine libraries (Voyager, operations in Leontiev terms) help across model strengths, and when do they rot?

## Gap search results (gap searcher, evidence_d.jsonl d01-d22)
Method note: the WebSearch budget was used up after two calls. Other sources came from direct arXiv PDFs read with pdftotext, the Semantic Scholar citation API, and the open-access copy of the 2025 implementation-intention meta-analysis. arXiv and Semantic Scholar search were often rate limited (HTTP 429).

1. Replan vs ReAct vs plan-first on strong models: PARTLY CLOSED. No direct three-arm test on a current model. Closest: Learning When to Plan (d07, d08): always-plan and never-plan lose to intermediate frequency; PlanAhead (d02): static plan is more consistent than per-step dynamic planning. Replan-on-failure vs the others at equal tokens stays open.
2. Plan-adherence check: PARTLY CLOSED, negative lean. Default Trap (d03, d04): full-task success changed -19.4 to +8.3 points and Retail/Airline intervals include zero. No study enforced adherence. Keep K08.
3. Plan formats and minimum plan: PARTLY CLOSED. PlanAhead (d01): format effects small and model-specific. Balepur (d20): preference does not track helpfulness. Minimum plan size stays open.
4. Predictability gate: OPEN, no cheap signal found. Learning When to Plan (d07) says a prompt asking the model to decide fails; only training worked (d08). Event triggers are untested.
5. Pinning or re-injecting the plan: PARTLY CLOSED and CORRECTS K10. Pinning the plan under eviction did not help (d05: 20.7% vs 22.0% naive vs 56.7% full). Reminder every 5 steps helped in coding (d06) but only that interval was tested. K10 now "contested".
6. Planning in reasoning models: CLOSED for o1 and R1 (d09, d10, d11): about half fail on obfuscated problems; 2025-26 frontier models (o3 and later) were not found. TMK prompting suggests part of the failure is representation.
7. Replication of 2026 plan-following results: PARTLY CLOSED. Default Trap (an independent team, other models, other tasks) agrees that plans change early choices but not necessarily success. Plans Fade Fast's own stress test undercuts the pinning claim. No direct replication of c14 or c17 found; c17's 22-45% remains abstract-level.
8. Primary checks: Gollwitzer and Sheeran: CLOSED via the 2025 update by the same authors (d12, d13): d=.36 overall, .15 after robust Bayesian bias adjustment, motivation moderator d=.79, weak-intention people d=0. The 2006 d about .65, k=94 figure was not opened. Suchman copier study: OPEN, not accessible.
9. Contradiction surfacing in multi-agent LLMs: OPEN. Nothing found (d22); search was incomplete.
10. Skill libraries: CLOSED enough to update K12 (d14-d18): curated +16.6 points; agent-written skills -8.1 to -11.5; irrelevant retrieved skills at or below baseline; raw trajectories often beat distilled skills; more updates cause drift. Library rot over time (age) was not measured; SkillBuffBench (d19) has no results yet.

Claims changed: K10 to contested (corrected); K18 now has primary evidence; K12 rewritten and strengthened; K03 extended; K19-K25 added.

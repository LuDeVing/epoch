# Divided and sustained attention: what we don't know and should test
*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding

| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| A07.08-U1 | Does an LLM show a real vigilance decrement (rare targets, fixed easy items), and is the cause steps or context length? | Chain-length cap and fresh-context chunks for watch tasks | G12, S0 | K28, K24; single-source, contested (d05, d08, d10, b27) | Easy items, 2-5% targets; steps 20/50/100/200 crossed with padding 10K/50K/200K; long context vs chunked with code state; hits, false alarms, d', criterion | Hit rate falls 10+ points first to last block in long arm and chunked arm holds within 3 points | High |
| A07.08-U2 | Is a 3-4-rule call better than one call with all rules (or one call per rule), at equal tokens? | Rule cap per call; code splitter | G11, S3 | K15, K19; established on decay, contested on bundling (b23, c05, a18, b21, d12) | 10-rule prompts with a GSM8K triplet; one call vs 3-4 calls vs per-rule calls; joint compliance and task accuracy | Split beats one call by 5+ points joint compliance, task accuracy not lower, at 5+ rules | High |
| A07.08-U3 | Can code apply terminal and structural rules (end checker, JSON shape, bullets) better than the model? | Code post-processing of format rules | G2, S4 | K16; single-source (a18, c21, c23) | Tasks with those rules; model-applied vs code-applied; compliance and task accuracy | Code arm at 98%+ compliance and task accuracy not lower | High |
| A07.08-U4 | Does a code-appended reminder of the active rules on every call beat one trailing reminder when rules stack? | Per-call rule reminder block | S0 | K18; single-source (c22, d06, d08) | 5 stacked rules, 3 tasks; none vs trailing vs every-call; joint compliance | Every-call beats trailing by 5+ points, no loss in task accuracy | Med |
| A07.08-U5 | Does keeping format rules out of the reasoning call restore task accuracy? | Two-pass: reason, then code or short call formats | G7, S3 | K17; contested, clean loss about 7 points (d01, d07) | Chained GSM8K triplets with a format rule; rule in reasoning call vs separate format pass; task accuracy and compliance | Task accuracy up 4+ points with compliance 95%+ | Med |
| A07.08-U6 | Does restating key rules at the end beat start-only placement, and does order matter? | Start-plus-end rule placement | memory, S1 | K22; primacy established, restatement untested (b24, c04, d14) | 20-50 rules ranked by importance; start only vs start plus end vs permuted; compliance on top-5 rules | Restated arm up 4+ points on key rules | Med |
| A07.08-U7 | Does a fresh context with a short code-written summary act as a rest break, versus one long history? | Periodic fresh-context reset with code-carried state | S0, memory | K8, K24; contested (d09, d10, a01, b10) | 50-100 step state chain; full history vs reset every 10 steps; per-step reliability, final success | Reset arm 10+ points better final success with state loss under 2% | High |
| A07.08-U8 | Do incremental checks after each step catch rare errors better than one final check? | Per-step check call for long runs | G11, S8 | K30; single-source (d06) | 30-step transcripts with one seeded bad step (obvious and subtle); per-step vs final; recall and false alarms | Recall up 10+ points, false alarms up no more than 2 points | Med |
| A07.08-U9 | What is our per-step reliability r, and at what chain length should code force a check or restart? | Per-class r in the class record; forced check interval | G12, memory | K25; law established, our r unknown (c10, d02, d10) | Top 5 problem classes; no check vs check every 4, 8, 16 steps; fit logit-by-horizon slope | Check arm lifts success at 50+ steps by 10+ points; set interval where r^n falls under 0.5 | High |
| A07.08-U10 | Do modern models still gain from bundling 2-3 sub-tasks in one call? | Bundle rule for coherent sub-tasks, per class | G11 | K19; older models only (b21, c07, d12) | MTI-style sets, dependent and independent; one call vs per-sub-task; final accuracy | Bundle wins by 5+ points on a class (add per class, not blanket) | Med |
| A07.08-U11 | Does extended thinking on check or monitor steps cut misses at equal tokens, given G11 caps thinking? | Thinking-on exception for check states | G11, S8 | K29; two sources, one on monitors, one on state (d05, d09) | Padded needle task 100K-500K; non-thinking check vs thinking check, same total tokens | Thinking arm up 15+ points recall with token share under 20% | Med |
| A07.08-U12 | Does the Emura dual-task shift replicate with current models and reasoning-step tasks? | Nothing yet; informs one-task-per-call | none | K21; single-source, no citing paper (b25, c01, d03, d15) | Arithmetic interleaved with comprehension; single, noisy single, dual; plausible-implausible gap | Dual gap exceeds noisy gap by 0.03 or more in our model | Low |
| A07.08-U13 | Does a code-written "rule changed" marker fix set-shift failures? | Marker on constraint change | G1, S1 | K27; deficit established, fix untested (c18, c19) | Mid-run rule flip; no marker vs marker; compliance after flip | Post-flip compliance up 10+ points | Low |
| A07.08-U14 | Do reasoning models handle instruction overload better than plain ones at equal tokens? | Mode choice by rule count | G1, S0 | K33; single-source, mixed (d14) | Stacked-rule prompts 50-250 rules; reasoning vs plain at equal tokens; compliance | One mode wins by 8+ points at some rule count; add a rule-count threshold | Low |
| A07.08-U15 | Does an unrelated code-run check between chunks lift later-chunk accuracy? | Interleaved check step | none | K06; human-only, single-source (a10) | Only if U1 or U9 shows large decay; add unrelated check; later-chunk accuracy | Later-chunk accuracy up 5+ points within budget | Low |

## Open questions we cannot test on our bench yet

- Original Kahneman (1973) pupil data and Mackworth (1948) raw numbers. Missing: the book and the paper. They would show whether the single-pool claim has data beyond its weak form. No schema decision depends on them.
- Whether the human sensitivity-versus-bias dispute (K02) has an LLM version. Needs hits and false alarms logged from U1 first.
- Whether Du (length alone) or Mittal (step count) is right in general. Needs a crossed design over many models; our bench can only test our own model (U1).
- Replication of Emura and Sugawara with humans. Needs participants; the only unblock is a model-only replication (U12).
- Mittal's per-type prospective-memory deltas rest on 6 items per type. Needs larger item sets; build them in U3.
- Mind wandering and practice effects have no LLM analogue; nothing to test.
- Equal-token comparisons are missing in almost every cited LLM study. Our bench has to supply them.

## Order to run

1. **A07.08-U9** (per-step reliability and check interval): cheapest, runs on existing tasks, and its result sets the thresholds for U1 and U7.
2. **A07.08-U2** (split rules versus one call): the direct test of "one task per call" at equal tokens, with a literature conflict to resolve.
3. **A07.08-U3** (code-applied terminal and structural rules): up to 50-point losses on those rule types, cheap to test, and consistent with code enforcing what it can.

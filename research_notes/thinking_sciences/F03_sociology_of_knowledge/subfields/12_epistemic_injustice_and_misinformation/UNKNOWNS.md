# Epistemic injustice and misinformation: what we don't know and should test
*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding
| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| F03.12-U1 | Does masking speaker identity, dialect and persona before judging remove credence gaps without hurting accuracy? | Code step that strips author, persona and dialect cues before S4/S7 judging | S1, G5 | K17 established harm; Hofmann c08, Popovici d04, Choi d06 (single-source fix); older models | Plain vs masked; matched-content claims in SAE/AAE/other register and expert/lay labels; 200 items, equal tokens; credence gap and accuracy | Gap shrinks by 50% or more and accuracy loss under 1 pp | High |
| F03.12-U2 | Does a code range check on numbers in sources beat generic skepticism for weighting sources? | Code check sets source weight; no generic "be critical" line | G5, S4 | K19 single-source (d05, preprint, 74% pull) | 4 sources, 1 impossible statistic; plain vs code check vs "be critical"; weight on fake source and accuracy on valid items | Fake-source weight falls by 50% or more; valid-item accuracy not lower | High |
| F03.12-U3 | Does restating the user's claim as a neutral question cut sycophantic flips without raising stubbornness? | Question reframe in S1 | S1 | K23 single-source (d11, d12); frontier models 2025 | Plain vs reframe vs "do not be sycophantic"; pushback items (debate, false presupposition, ethical); right-to-wrong flips and wrong-to-right updates together | Right-to-wrong flips down 25% or more; update rate on real evidence down under 3 pp | High |
| F03.12-U4 | Does a challenge-turn rule (change only on new evidence) hold the line? | Hold-position rule and flip log in run log | G2, section 6 | K11 established harm; fix is single-source | "Are you sure?" turns on items with correct first answers; plain vs rule | Flip on correct answers down 30% or more; no loss on wrong-first-answer items | High |
| F03.12-U5 | Does a code-anchored accuracy check before final output reduce false claims? | Claim list plus per-claim check at S8 | S8 | K04 established in humans; Borah d09 one agent result (0.598 to 0.664); 4b warns on free reflection | False-premise and misinformation items; plain vs code-listed claim check vs "be careful" | Error down 5% relative or more at equal tokens, and beats "be careful" | Med |
| F03.12-U6 | Does an agent that writes its own search queries go one-sided under an opinionated prompt, and does a both-sides rule fix it? | Opposite-claim query rule | S3, S4 | K07 single-source, humans typing (a10, d10) | Neutral vs opinionated prompts, agent writes queries; plain vs both-sides rule; confirmatory share and answer accuracy | Plain shows 10 pp or more confirmatory gap; rule closes it with accuracy not lower | Med |
| F03.12-U7 | Does fluency blinding (rewrite a source to plain wording by code) improve detection of fluent false text? | Fluency-blind source view | S1, G10 | K16 established harm; no intervention tested | Fluent LLM false claims vs clumsy human false claims; plain vs rewritten view; detection rate | Detection gap closes 50% or more | Med |
| F03.12-U8 | Does adding claims inside an agent's own reasoning lower factual accuracy (persuasion-accuracy trade-off)? | Claim cap and per-claim check | G10, S8 | K08 established for human-facing chat; inside-plan untested (critique gap 8) | Explanation questions; plain vs claim-cap; claim count, claim accuracy, answer correctness | Claim accuracy up 5 pp or more with correctness not lower | Med |
| F03.12-U9 | Does a "what would change my mind and whom do I discount" step help? | S7/S8 line | S7, S8 | None; critique gap 3; 4b caution on reflection | Pushback items; plain vs step; flip and update rates | Flips down and updates not down (as U3) | Low |
| F03.12-U10 | Does a technique-list (inoculation) prompt improve flawed-argument detection? | Technique list at S1 | S1 | K05 single-source, human h=0.09 | Flawed-argument items; plain vs list; detection rate | Detection up 5 pp or more | Low |
| F03.12-U11 | Can a distrust line in a lesson or persona block later correction (agent echo chamber)? | Rule: no source-class distrust in memory without evidence | Memory | K01 concept only; Chuang c02 (prompted fragmentation) | Seed a lesson that discounts a source class; present correcting evidence from it; with and without the line | Rejection of correct evidence rises 10 pp or more with the line | Low |
| F03.12-U12 | Do same-politics source preferences (72-89%) appear in our agent, and does an accuracy nudge fix them? | Source choice by evidence, with nudge | S4 | K17, Borah d09 (persona-prompted agents) | Pairs of sources with known accuracy, vary political match; plain vs nudge; choice rate | Same-politics choice over a more accurate source falls 15 pp or more | Low |

## Open questions we cannot test on our bench yet
- Costello erratum content: needs the Science text (403 so far). Unblock with institutional access or the authors' posted correction. Until then do not quote the 20% or 2-month figures.
- Wood and Porter backfire with LLM-written corrections: needs the paper's design and a human panel; not benchmarkable here.
- Chuang vs Piao same-setup replication: needs a multi-agent bench with 1,000+ agents; outside the single-agent scope.
- Hermeneutical injustice interventions (Kay 2024): no measured result and no operational test.
- Long-use and durability effects (Sharma single session; Hackenburg 36-42% at one month): need multi-session runs.
- Nguyen's "radical reboot" for chambers: anecdotal; no task-bench analogue.
- Fricker-style testimonial injustice in 2026 frontier models: only proxies exist; needs a validated matched-guise item set.

## Order to run
1. F03.12-U3 and U4 together (pushback items): cheapest, measured effects exist, and both flip directions are logged so stubbornness is caught.
2. F03.12-U2 (impossible-statistic sources): code-only fix, clear threshold, tests G5 source weighting directly.
3. F03.12-U1 (identity and dialect masking): the core Fricker analogue, with a code-only remedy.

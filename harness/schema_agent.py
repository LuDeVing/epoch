"""The single-agent thinking schema, runnable (research_notes/single_agent/SCHEMA.md v0.3).

The program owns every transition and every count (SCHEMA section 1); the model only fills one slot per call:
an attempt, a revision, or one operator at an impasse. States S0-S9 follow SCHEMA section 3; guardrails G1-G12
are enforced in code (doubt only on a code signal, revise only from real output, code selects, never abstain,
think briefly, spend by difficulty). Every call's tokens are charged to the state that made it.

Two routes:
  checked   ARC: an attempt is a python program; arc_exec runs it on the examples (the check), on the test input
            and on rotated/mirrored inputs (symmetry consistency, the unfitted check of G3).
  no-check  BrainTeaser: an attempt is an option letter; nothing can be run, so agreement only routes spend (G4).

`Opts` switches the elements the first equal-token tests compare (MASTER_SYNTHESIS.md tests 1-3; test 4,
debate against vote, is in schema_bench.py):
  revise  none | unaided | gated   test 1: revise without a check vs from the located failing output
  shape   short | long             test 2: k short independent attempts vs one long attempt
  stop    fixed | agree | check    test 3: fixed sample count vs adaptive stop

solve() sees only schemas.strip_key(item); the answer key is read by the bench scorer, never here.
"""
from __future__ import annotations

import json
import re
import threading
import time
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path

from . import llm
from .arms.plain import arc_data, parse_program
from .schemas import strip_key

LETTERS = "ABCD"


@dataclass
class Opts:
    k: int = 4                      # S3: most short attempts in the first wave
    stop: str = "check"             # fixed | agree | check
    shape: str = "short"            # short | long
    revise: str = "gated"           # none | unaided | gated
    rounds: int = 2                 # S5: at most 2 rounds (SCHEMA S5)
    impasse: bool = True            # S6: operators at a code-detected impasse
    n_ops: int = 3                  # S6: at most 3 children (tree rules)
    anchored: bool = True           # S7: anchored tie-break between level groups
    gate: bool = False              # S0: read the class record to route easy classes to direct mode
    effort: str | None = "medium"   # short attempts
    long_effort: str = "high"       # the one long attempt
    class_record: str | None = None  # path of the code-held class record (S0 reads, S9 writes)
    backend: str | None = None


# ------------------------------------------------------------------ trace: tokens per state, events, prompts
class Trace:
    def __init__(self, log_dir: Path, opts: Opts):
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(parents=True, exist_ok=True)
        self.opts = opts
        self.tokens: Counter = Counter()
        self.calls: Counter = Counter()
        self.events: list[dict] = []
        self.errors = 0
        self._n = 0

    def call(self, state: str, prompt: str, tag: str, effort: str | None = None) -> str:
        self._n += 1
        cid = f"{self._n:02d}_{state}_{tag}"
        (self.log_dir / f"{cid}.prompt.txt").write_text(prompt, encoding="utf-8")
        r = llm.call(prompt, role="plain", call_id=cid, backend=self.opts.backend, log_dir=self.log_dir,
                     meta={"state": state, "tag": tag}, effort=effort)
        self.tokens[state] += int(r.usage.total_tokens)
        self.calls[state] += 1
        if r.error:
            self.errors += 1
            self.ev(state, "call_error", tag=tag, error=r.error[:200])
        return r.text or ""

    def ev(self, state: str, what: str, **kw) -> None:
        self.events.append({"state": state, "what": what, **kw})

    @property
    def total(self) -> int:
        return sum(self.tokens.values())


# ------------------------------------------------------------------ S0 / S9: the code-held class record
_REC_LOCK = threading.Lock()


def read_class(path: str | None, cls: str) -> dict:
    if not path or not Path(path).exists():
        return {}
    return json.loads(Path(path).read_text(encoding="utf-8")).get(cls, {})


def update_class(path: str | None, cls: str, first_pass: bool | None, agreed: bool | None) -> None:
    """S9: plain first-attempt pass rate and agreement rate, kept in code (never asked of the model)."""
    if not path:
        return
    with _REC_LOCK:
        p = Path(path)
        rec = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
        r = rec.setdefault(cls, {"n": 0, "first_pass": 0, "n_check": 0, "agreed": 0, "n_agree": 0})
        r["n"] += 1
        if first_pass is not None:
            r["n_check"] += 1
            r["first_pass"] += int(first_pass)
        if agreed is not None:
            r["n_agree"] += 1
            r["agreed"] += int(agreed)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(rec, indent=1), encoding="utf-8")


def difficulty_bin(rec: dict) -> str | None:
    """SCHEMA v0.3 S0 [P]: code-held Pass@1 bins (easy 50-100%, medium 10-50%, hard 0-10%); None under 5 runs."""
    n = rec.get("n_check", 0)
    if n < 5:
        return None
    rate = rec["first_pass"] / n
    return "easy" if rate >= 0.5 else "medium" if rate >= 0.1 else "hard"


def gate(opts: Opts, cls: str, t: Trace) -> tuple[Opts, str]:
    """S0: choose the mode. Direct mode (no revise, no impasse, 2 attempts) only for a class the record calls easy."""
    rec = read_class(opts.class_record, cls) if opts.gate else {}
    b = difficulty_bin(rec)
    mode = "checked" if cls == "arc" else "no-check"
    o = Opts(**asdict(opts))
    if b == "easy":
        mode = "direct"
        o.k, o.revise, o.impasse = min(o.k, 2), "none", False
    t.ev("S0", "gate", cls=cls, bin=b, mode=mode, record=rec)
    return o, mode


# ------------------------------------------------------------------ ARC: prompts
HEAD = ("Task: find the rule that maps each example input grid to its output grid, then write a program that applies it "
        "to the test input.\nEach grid is shown as rows of integers 0-9 separated by spaces.\n\n")
FORMAT = ("Give your final answer as exactly one python code block that defines transform(grid) -> grid. The argument "
          "is the input grid as a list of lists of ints; the function returns the output grid in the same form, uses "
          "only the python standard library, and should reproduce every example output from its input.")
# S1 restate + S2 represent, inside the attempt (no separate call: G7, setup is counted)
UNDERSTAND = ("First, in one or two lines, say what changes from input to output and what stays the same across all "
              "the examples. Then write the rule in one sentence and check it against every example. ")
SHORT = "Keep your reasoning brief. "
LONG = ("Take as long as you need: study every example carefully, consider several candidate rules, and check the "
        "chosen one against every example before writing code. ")

OPERATORS = {   # SCHEMA section 4; order of use [D]
    "O6_represent": ("Describe the grids in a different way than before: as objects and how each moves or changes, as "
                     "lines and paths, as regions and boundaries, as counts, or as symmetry and repetition. Pick the "
                     "description under which the change is simplest, state the rule in one sentence, check it "
                     "against every example."),
    "O1_specialise": ("Solve the easiest special case first: the smallest example, or a single object, or a single row. "
                      "Build the full rule from that and check it against every example."),
    "O4_drop": ("Name one condition the earlier rule assumed. Solve the problem without that condition, then check "
                "whether the dropped condition really holds in every example before you rely on the new rule."),
    "O3_decompose": ("Split the transformation into 2 to 4 sub-steps whose results combine into the output (for "
                     "example: find the objects, then decide what moves, then draw). Check each sub-step on every "
                     "example."),
    "O5_backwards": ("Work backwards: start from each example output and ask what in the input determines each part of "
                     "it. State the rule that explains every output cell, check it against every example."),
}

# ------------------------------------------------------------------ ARC: running programs
def _rot(g):
    return [list(r) for r in zip(*g[::-1])]


SYMS = [_rot, lambda g: _rot(_rot(g)), lambda g: _rot(_rot(_rot(g))), lambda g: [r[::-1] for r in g],
        lambda g: g[::-1], lambda g: [list(r) for r in zip(*g)]]


def run_prog(prog: str, clean: dict) -> dict:
    """S4 check: per-example pass set, diffs, test prediction, symmetry consistency (0-6)."""
    from . import arc_exec as EX
    ins = [p["input"] for p in clean["train"]] + [clean["test_input"]]
    n = len(ins)
    res = EX.execute(prog, ins + [s(x) for s in SYMS for x in ins])
    o, errs = res["outputs"], res["errors"]
    demo = EX.demo_from_outputs(clean["train"], o[: n - 1], errs[: n - 1])
    passed = [i for i, p in enumerate(clean["train"]) if o[i] is not None and o[i] == p["output"]]
    base, sym = o[:n], 0
    for j, s in enumerate(SYMS):
        so = o[n * (j + 1): n * (j + 2)]
        try:
            sym += all(b is not None and x == s(b) for b, x in zip(base, so))
        except Exception:  # noqa: BLE001  (malformed output grid)
            pass
    return {"pass_set": passed, "passed": len(passed), "total": len(clean["train"]), "diffs": demo["diffs"][:2],
            "pred": base[-1], "sym": sym}


def harvest(text: str) -> list[str]:
    """S4 harvest: every distinct program in the reply, including ones raised and then dropped."""
    progs = []
    for body in re.findall(r"```[ \t]*[A-Za-z0-9_+-]*[^\n]*\n(.*?)```", text or "", re.S):
        if "def transform" in body and body.strip() + "\n" not in progs:
            progs.append(body.strip() + "\n")
    if not progs:
        p = parse_program(text or "")
        if p:
            progs.append(p)
    return progs


def full_pass(c: dict, t_in) -> bool:
    """A pass is all examples reproduced and a non-vacuous test prediction (G3; S8 checker audit)."""
    return c["passed"] == c["total"] and c["pred"] is not None and c["pred"] != t_in and len(c["pred"]) > 0


def parse_grid(text: str):
    blocks = re.findall(r"```[a-z]*\n(.*?)```", text or "", re.S)
    src = blocks[-1] if blocks else (text or "")
    rows = []
    for line in src.strip().splitlines():
        nums = re.findall(r"\d", line)
        if nums and re.fullmatch(r"[\d\s,\[\]]+", line.strip()):
            rows.append([int(x) for x in nums])
    return rows or None


def similarity(a, b) -> float:
    if not a or not b or len(a) != len(b) or any(len(x) != len(y) for x, y in zip(a, b)):
        return 0.0
    return sum(p == q for x, y in zip(a, b) for p, q in zip(x, y)) / max(1, sum(len(r) for r in a))


# ------------------------------------------------------------------ ARC: the checked route
def solve_arc(item: dict, opts: Opts, log_dir: Path) -> dict:
    clean = strip_key(item)
    t = Trace(log_dir, opts)
    o, mode = gate(opts, "arc", t)
    t_in = clean["test_input"]
    data = arc_data(clean, list(range(len(clean["train"]))))
    pool: list[dict] = []

    def add(state, origin, text, parent=None):
        out = []
        for prog in harvest(text):
            c = {"state": state, "origin": origin, "prog": prog, "len": len(prog), "parent": parent}
            c.update(run_prog(prog, clean))
            pool.append(c)
            out.append(c)
        if not out:
            t.ev(state, "no_program", origin=origin)
        return out

    def passing():
        return [c for c in pool if full_pass(c, t_in)]

    def stop_now(n_done: int) -> bool:
        if o.stop == "fixed" or n_done < 2:
            return False
        if o.stop == "agree":                    # any two attempts agree on the test answer (spend hint, G4)
            cnt = Counter(json.dumps(c["pred"]) for c in pool if c["pred"] is not None)
        else:                                    # check: two passing attempts agree (G12 adaptive stop)
            cnt = Counter(json.dumps(c["pred"]) for c in passing())
        return bool(cnt) and cnt.most_common(1)[0][1] >= 2

    # S3 generate: fresh context per attempt, no attempt sees another
    if o.shape == "long":
        add("S3", "long", t.call("S3", HEAD + data + "\n" + UNDERSTAND + LONG + FORMAT, "long", o.long_effort))
        n_att = 1
    else:
        n_att = 0
        for i in range(o.k):
            add("S3", f"a{i}", t.call("S3", HEAD + data + "\n" + UNDERSTAND + SHORT + FORMAT, f"a{i}", o.effort))
            n_att += 1
            if stop_now(n_att):
                t.ev("S3", "adaptive_stop", after=n_att)
                break
    first = [c for c in pool if c["state"] == "S3"]
    first_pass = bool(first) and full_pass(first[0], t_in)

    # S5 revise: only on a code signal (nothing passes; G1), from the located failing output (G2)
    revisions = []
    if o.revise != "none" and not passing():
        tried = set()
        for rnd in range(o.rounds):
            near = sorted([c for c in pool if c["prog"] and c["prog"] not in tried], key=lambda c: (-c["passed"], c["len"]))
            if not near or passing():
                break
            for c in near[:1]:
                tried.add(c["prog"])
                if o.revise == "gated":
                    prompt = (HEAD + data + "\n\nA program written for this task:\n```python\n" + c["prog"] + "```\n"
                              f"It reproduced {c['passed']} of {c['total']} example outputs. Where its outputs differ "
                              f"from the expected ones (first mismatching cells as [row, col, expected, got]):\n"
                              f"{json.dumps(c['diffs'])[:3000]}\n\nIn one line, name what is wrong. Then fix the rule, "
                              "check it against every example, and " + FORMAT[0].lower() + FORMAT[1:])
                else:   # unaided: the program only, no check output (the classic self-correction setting)
                    prompt = (HEAD + data + "\n\nA program written for this task:\n```python\n" + c["prog"] + "```\n"
                              "Review this program against the examples yourself. If you find a mistake, fix it. "
                              "Then " + FORMAT[0].lower() + FORMAT[1:])
                new = add("S5", f"r{rnd}_{o.revise}", t.call("S5", prompt, f"r{rnd}", o.effort), parent=c["origin"])
                for nc in new:
                    improved = nc["passed"] > c["passed"] and set(c["pass_set"]) <= set(nc["pass_set"])
                    if o.revise == "gated":
                        adopted = improved      # SCHEMA v0.3 S5 [P]: adopt only if the check improves, nothing breaks
                        if not adopted:
                            pool.remove(nc)
                    else:
                        adopted = True          # unaided: the revision replaces the original
                        if c in pool:
                            pool.remove(c)
                    revisions.append({"round": rnd, "from": c["origin"], "before_pred": c["pred"],
                                      "after_pred": nc["pred"], "before_passed": c["passed"],
                                      "after_passed": nc["passed"], "adopted": adopted})
                    t.ev("S5", "revision", round=rnd, before=c["passed"], after=nc["passed"], adopted=adopted)

    # S6 impasse: fired by code (still nothing passes), one operator per child, children ranked by the check
    ops_used = []
    if o.impasse and not passing():
        best = max(pool, key=lambda c: (c["passed"], -c["len"]), default=None)
        state_line = (f"Earlier attempts did not reproduce every example; the best reproduced {best['passed']} of "
                      f"{best['total']}." if best else "Earlier attempts produced no runnable program.")
        t.ev("S6", "impasse", line=state_line)
        for name in list(OPERATORS)[: o.n_ops]:
            ops_used.append(name)
            add("S6", name, t.call("S6", HEAD + data + "\n" + state_line + " Try a different approach. " +
                                   OPERATORS[name] + " Then " + FORMAT[0].lower() + FORMAT[1:], name, o.effort))
            if passing():
                t.ev("S6", "operator_solved", op=name)
                break

    # S7 select: group passing programs by test answer; symmetry, group size, shortest (code, G5)
    groups: dict[str, list] = {}
    for c in passing():
        groups.setdefault(json.dumps(c["pred"]), []).append(c)
    G = sorted(groups.values(), key=lambda g: (-max(c["sym"] for c in g), -len(g), min(c["len"] for c in g)))
    how = ""
    if len(G) >= 2 and o.anchored:
        s0 = (max(c["sym"] for c in G[0]), len(G[0]))
        if s0 == (max(c["sym"] for c in G[1]), len(G[1])):
            # discriminating check anchored before seeing candidates: the model predicts the test output directly
            anchor = parse_grid(t.call("S7", HEAD + data + "\nWork out the rule from the examples, check it against "
                                       "every example, then write the output grid for the test input as rows of digits "
                                       "separated by spaces inside one code block.", "anchor", o.effort))
            tied = [g for g in G if (max(c["sym"] for c in g), len(g)) == s0]
            G = sorted(tied, key=lambda g: -similarity(g[0]["pred"], anchor)) + [g for g in G if g not in tied]
            how = "anchored tie-break; "
    if G:
        answers = [g[0]["pred"] for g in G[:2]]
        how += f"top group sym {max(c['sym'] for c in G[0])}, size {len(G[0])} of {len(passing())} passing"
        verified = max(c["sym"] for c in G[0]) > 0
    else:   # G6: never abstain; best partial programs, then most common prediction
        ranked = sorted([c for c in pool if c["pred"] is not None and c["pred"] != t_in],
                        key=lambda c: (-c["passed"], c["len"]))
        answers = []
        for c in ranked:
            if c["pred"] not in answers:
                answers.append(c["pred"])
            if len(answers) == 2:
                break
        how += "nothing passed; best partial programs"
        verified = False
    t.ev("S8", "verify", unfitted_symmetry_ok=verified)

    # S9 look back: code updates the class record
    preds = [json.dumps(c["pred"]) for c in first if c["pred"] is not None]
    agreed = (Counter(preds).most_common(1)[0][1] >= 2) if len(preds) >= 2 else None
    update_class(o.class_record, "arc", first_pass, agreed)
    return {"answers": answers, "how": how, "mode": mode, "tokens": t.total, "tokens_by_state": dict(t.tokens),
            "calls": sum(t.calls.values()), "call_errors": t.errors, "n_attempts": n_att, "ops_used": ops_used,
            "revisions": revisions, "events": t.events,
            "candidates": [{k: c[k] for k in ("state", "origin", "passed", "total", "sym", "len", "pred")} for c in pool]}


# ------------------------------------------------------------------ BrainTeaser: the no-check route
def puzzle_text(clean: dict) -> str:
    opts = "\n".join(f"{LETTERS[i]}. {c}" for i, c in enumerate(clean["choices"]))
    return f"Question: {clean['question']}\n\nOptions:\n{opts}"


BT_FORMAT = "\n\nEnd your reply with one line of the form\nANSWER: <letter>\nwhere <letter> is one of A, B, C, D."


def parse_letter(text: str) -> str | None:
    m = re.findall(r"ANSWER:\s*\**\s*\(?([ABCD])\)?", text or "")
    return m[-1] if m else None


def solve_bt(item: dict, opts: Opts, log_dir: Path) -> dict:
    clean = strip_key(item)
    t = Trace(log_dir, opts)
    o, mode = gate(opts, "bt", t)
    q = puzzle_text(clean)
    # S1: restate inside the attempt; the original wording stays beside it (it is the puzzle itself)
    understand = "\n\nFirst say in one line what the question really asks and what would make an answer correct. "
    letters: list[str | None] = []
    if o.shape == "long":
        letters.append(parse_letter(t.call("S3", q + understand + LONG + BT_FORMAT, "long", o.long_effort)))
    else:
        for i in range(o.k):
            letters.append(parse_letter(t.call("S3", q + understand + SHORT + BT_FORMAT, f"a{i}", o.effort)))
            got = [x for x in letters if x]
            if o.stop in ("agree", "check") and len(got) >= 2 and Counter(got).most_common(1)[0][1] >= 2:
                t.ev("S3", "adaptive_stop", after=len(letters))
                break
    # S7: code vote; a tie keeps the first natural answer (S4, no-check route)
    got = [x for x in letters if x]
    if got:
        cnt = Counter(got)
        top = max(cnt.values())
        answer = next(x for x in got if cnt[x] == top)
    else:
        answer = None
    revisions = []
    # S5 only where a cheap check exists: none here. "unaided" is the classic self-check, run only for test 1.
    if o.revise == "unaided" and answer:
        text = t.call("S5", q + f"\n\nAn earlier answer to this question was {answer}. Re-check it carefully. If you find "
                      "a mistake, change the answer; otherwise keep it." + BT_FORMAT, "unaided", o.effort)
        new = parse_letter(text)
        revisions.append({"before_pred": answer, "after_pred": new, "adopted": bool(new)})
        t.ev("S5", "revision", before=answer, after=new)
        answer = new or answer
    agreed = (Counter(got).most_common(1)[0][1] >= 2) if len(got) >= 2 else None
    update_class(o.class_record, "bt", None, agreed)
    return {"answers": [answer] if answer else [], "how": f"vote {dict(Counter(got))}", "mode": mode,
            "tokens": t.total, "tokens_by_state": dict(t.tokens), "calls": sum(t.calls.values()),
            "call_errors": t.errors, "n_attempts": len(letters), "letters": letters, "revisions": revisions,
            "events": t.events}


def solve(item: dict, opts: Opts, log_dir: Path) -> dict:
    t0 = time.time()
    r = solve_arc(item, opts, log_dir) if item["benchmark"] == "arc" else solve_bt(item, opts, log_dir)
    r["seconds"] = round(time.time() - t0, 1)
    return r

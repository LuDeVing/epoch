"""Equal-token tests of the thinking schema (SCHEMA.md v0.3 section 8; MASTER_SYNTHESIS.md top tests 1-4).

Every arm on every item is compared with plain best-of-N at equal tokens (G7): one pool of plain samples per item
(the plain template prompt, the tuned plain arm), drawn lazily; an arm's baseline is the smallest prefix of the pool
whose tokens reach the arm's tokens (so the baseline never gets fewer tokens than the arm). Baseline selection is
plain majority (ARC: among programs that reproduce every example; BT: over letters, ties to the first).

Experiments (arms are schema_agent.Opts unless noted):
  test1  check-gated revise: none | unaided | gated            (ARC; BT has no check: none | unaided)
  test2  short parallel vs one long: short (k=4) | long
  test3  adaptive stop: fixed4 | fixed8 | agree | check (ARC)  (BT: fixed4 | fixed8 | agree)
  test4  debate vs vote (BT): vote (6 short attempts) | debate (3 agents x 2 rounds, schema_bench.debate)
  full   the whole schema with its defaults

The answer key is read only by score(); prompts and run files come from strip_key(item).

    $env:HTSA_MODEL = "haiku"; $env:HTSA_ARC_SET = "arc1fresh"
    python -m harness.schema_bench --exp test1 --bench arc --items 20 --batch t1-arc-haiku
    python -m harness.schema_bench --exp test1 --bench arc --batch t1-arc-haiku --summary-only
"""
from __future__ import annotations

import argparse
import json
import math
import os
import threading
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, replace
from pathlib import Path

from . import config, llm
from .arms.plain import build_prompt
from .schema_agent import BT_FORMAT, Opts, Trace, harvest, full_pass, parse_letter, puzzle_text, run_prog, solve
from .schemas import strip_key

BASE = Opts(revise="none", impasse=False, anchored=False)      # an element under test is switched on per arm

EXPERIMENTS = {
    "test1": {"arc": {"none": BASE, "unaided": replace(BASE, revise="unaided"), "gated": replace(BASE, revise="gated")},
              "bt": {"none": BASE, "unaided": replace(BASE, revise="unaided")}},
    "test2": {b: {"short": BASE, "long": replace(BASE, shape="long")} for b in ("arc", "bt")},
    "test3": {"arc": {"fixed4": replace(BASE, stop="fixed", k=4), "fixed8": replace(BASE, stop="fixed", k=8),
                      "agree": replace(BASE, stop="agree", k=8), "check": replace(BASE, stop="check", k=8)},
              "bt": {"fixed4": replace(BASE, stop="fixed", k=4), "fixed8": replace(BASE, stop="fixed", k=8),
                     "agree": replace(BASE, stop="agree", k=8)}},
    "test4": {"bt": {"vote": replace(BASE, stop="fixed", k=6), "debate": "debate"}},
    "full": {b: {"schema": Opts()} for b in ("arc", "bt")},
}


# ------------------------------------------------------------------ debate (test 4): 3 agents, 2 rounds, majority
def debate(item: dict, opts: Opts, log_dir: Path, agents: int = 3) -> dict:
    clean = strip_key(item)
    t = Trace(log_dir, opts)
    q = puzzle_text(clean)
    r1 = [t.call("D1", q + "\n\nKeep your reasoning brief." + BT_FORMAT, f"agent{i}", opts.effort) for i in range(agents)]
    r2 = []
    for i in range(agents):
        others = "\n\n".join(f"Agent {j + 1} said:\n{r1[j][-1200:]}" for j in range(agents) if j != i)
        r2.append(t.call("D2", q + "\n\nYour earlier answer:\n" + r1[i][-1200:] + "\n\nOther agents' answers:\n" + others +
                         "\n\nConsider their reasoning, then give your final answer. Keep it brief." + BT_FORMAT,
                         f"agent{i}", opts.effort))
    got = [x for x in (parse_letter(x) for x in r2) if x]
    cnt = Counter(got)
    answer = next((x for x in got if cnt[x] == max(cnt.values())), None) if got else None
    return {"answers": [answer] if answer else [], "how": f"debate {dict(cnt)}", "mode": "debate", "tokens": t.total,
            "tokens_by_state": dict(t.tokens), "calls": sum(t.calls.values()), "call_errors": t.errors,
            "round1": [parse_letter(x) for x in r1], "round2": [parse_letter(x) for x in r2], "events": t.events}


# ------------------------------------------------------------------ baseline pool: plain best-of-N at equal tokens
class Pool:
    def __init__(self, item: dict, log_dir: Path, opts: Opts, cap: int):
        self.item, self.clean = item, strip_key(item)
        self.t = Trace(log_dir, opts)
        self.opts, self.cap = opts, cap
        self.samples: list[dict] = []
        self.prompt = build_prompt(self.clean, list(range(len(self.clean["train"] if item["benchmark"] == "arc"
                                                                 else self.clean["choices"]))))

    def draw(self) -> None:
        before = self.t.total
        text = self.t.call("BASE", self.prompt, f"s{len(self.samples)}", self.opts.effort)
        s = {"tokens": self.t.total - before}
        if self.item["benchmark"] == "arc":
            progs = harvest(text)[-1:]                 # the plain arm reads its final program only
            c = run_prog(progs[0], self.clean) if progs else {"passed": 0, "total": len(self.clean["train"]),
                                                              "pred": None, "sym": 0}
            s.update(pred=c["pred"], ok=bool(progs) and full_pass(c, self.clean["test_input"]), len=len(progs[0]) if progs else 0)
        else:
            s.update(pred=parse_letter(text))
        self.samples.append(s)

    def fill(self, tokens: int) -> None:
        while sum(s["tokens"] for s in self.samples) < tokens and len(self.samples) < self.cap:
            self.draw()

    def answer(self, tokens: int) -> dict:
        """Smallest prefix whose tokens reach `tokens` (at least one sample); plain majority over it."""
        pre, tot = [], 0
        for s in self.samples:
            pre.append(s)
            tot += s["tokens"]
            if tot >= tokens:
                break
        if self.item["benchmark"] == "arc":
            ok = [s for s in pre if s["ok"]]
            src = ok or [s for s in pre if s["pred"] is not None]
            cnt = Counter(json.dumps(s["pred"]) for s in src)
            order = sorted(cnt, key=lambda k: (-cnt[k], [json.dumps(s["pred"]) for s in src].index(k)))
            answers = [json.loads(k) for k in order[:2]]
        else:
            got = [s["pred"] for s in pre if s["pred"]]
            cnt = Counter(got)
            answers = [next(x for x in got if cnt[x] == max(cnt.values()))] if got else []
        return {"answers": answers, "tokens": tot, "n": len(pre), "short": tot < tokens}


# ------------------------------------------------------------------ scoring (the only reader of the key)
def key_of(item: dict):
    return item["test_output"] if item["benchmark"] == "arc" else "ABCD"[item["label"]]


def score(item: dict, answers: list) -> dict:
    k = key_of(item)
    return {"top1": bool(answers) and answers[0] == k, "top2": k in answers[:2]}


def flips(item: dict, revisions: list) -> dict:
    k = key_of(item)
    rw = sum(1 for r in revisions if r["adopted"] and r["before_pred"] == k and r["after_pred"] != k)
    wr = sum(1 for r in revisions if r["adopted"] and r["before_pred"] != k and r["after_pred"] == k)
    return {"right_to_wrong": rw, "wrong_to_right": wr, "n_revisions": len(revisions)}


# ------------------------------------------------------------------ one item: every arm, then the shared pool
def run_item(item: dict, arms: dict, out_dir: Path, args) -> dict:
    row = {"id": item["id"], "bench": item["benchmark"], "arms": {}}
    for name, opts in arms.items():
        log_dir = out_dir / "calls" / item["id"] / name
        if opts == "debate":
            r = debate(item, replace(BASE, backend=args.backend, effort=args.effort), log_dir)
        else:
            r = solve(item, replace(opts, backend=args.backend, effort=args.effort,
                                    class_record=str(out_dir / f"class_record_{name}.json")), log_dir)
        r.update(score(item, r["answers"]))
        if r.get("revisions"):
            r["flips"] = flips(item, r["revisions"])
        r["answers"] = [a if isinstance(a, str) else "grid" for a in r["answers"]]   # keep rows small
        row["arms"][name] = r
    pool = Pool(item, out_dir / "calls" / item["id"] / "baseline", replace(BASE, backend=args.backend, effort=args.effort),
                args.k_base_max)
    pool.fill(max(r["tokens"] for r in row["arms"].values()))
    for name, r in row["arms"].items():
        b = pool.answer(r["tokens"])
        sc = score(item, b["answers"])
        r["base"] = {"top1": sc["top1"], "top2": sc["top2"], "tokens": b["tokens"], "n": b["n"], "short": b["short"]}
    row["pool"] = {"n": len(pool.samples), "tokens": pool.t.total,
                   "first_right": bool(pool.samples) and score(item, [pool.samples[0]["pred"]])["top1"]}
    return row


# ------------------------------------------------------------------ summary
def sign_p(w: int, l: int) -> float:
    """Two-sided exact sign test."""
    n = w + l
    if n == 0:
        return 1.0
    k = min(w, l)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)


def summary(rows: list[dict], exp: str, bench: str) -> str:
    n = len(rows)
    if not n:
        return "no rows\n"
    metric = "top2" if bench == "arc" else "top1"
    arms = list(rows[0]["arms"])
    L = [f"# {exp} on {bench}: {n} items, model {config.DEFAULT_MODEL}", "",
         f"Scored by {'two answers (official ARC)' if bench == 'arc' else 'one answer'}. Each arm's baseline is plain "
         "best-of-N with plain majority, at tokens at least equal to the arm's on the same item.", "",
         "| arm | solved | tokens/item | calls/item | baseline at equal tokens | arm wins / losses vs baseline | sign p |",
         "|---|---|---|---|---|---|---|"]
    for a in arms:
        rs = [r["arms"][a] for r in rows]
        w = sum(1 for r in rs if r[metric] and not r["base"][metric])
        l = sum(1 for r in rs if r["base"][metric] and not r[metric])
        L.append(f"| {a} | {sum(r[metric] for r in rs)}/{n} | {sum(r['tokens'] for r in rs) / n:,.0f} | "
                 f"{sum(r['calls'] for r in rs) / n:.1f} | {sum(r['base'][metric] for r in rs)}/{n} "
                 f"({sum(r['base']['tokens'] for r in rs) / n:,.0f} tok) | {w} / {l} | {sign_p(w, l):.3f} |")
    if len(arms) > 1:
        L += ["", f"Arms against `{arms[0]}` on the same items:", "", "| arm | wins / losses | sign p |", "|---|---|---|"]
        for a in arms[1:]:
            w = sum(1 for r in rows if r["arms"][a][metric] and not r["arms"][arms[0]][metric])
            l = sum(1 for r in rows if r["arms"][arms[0]][metric] and not r["arms"][a][metric])
            L.append(f"| {a} | {w} / {l} | {sign_p(w, l):.3f} |")
    fl = {a: [r["arms"][a]["flips"] for r in rows if r["arms"][a].get("flips")] for a in arms}
    if any(fl.values()):
        L += ["", "Revisions (adopted ones change the answer):", "", "| arm | revisions | right to wrong | wrong to right |",
              "|---|---|---|---|"]
        for a, f in fl.items():
            if f:
                L.append(f"| {a} | {sum(x['n_revisions'] for x in f)} | {sum(x['right_to_wrong'] for x in f)} | "
                         f"{sum(x['wrong_to_right'] for x in f)} |")
    st = Counter()
    for r in rows:
        for a in arms:
            for s, v in r["arms"][a]["tokens_by_state"].items():
                st[(a, s)] += v
    L += ["", "Tokens per item by state: " + "; ".join(
        f"{a}: " + ", ".join(f"{s} {v / n:,.0f}" for (aa, s), v in sorted(st.items()) if aa == a) for a in arms)]
    short = sum(1 for r in rows for a in arms if r["arms"][a]["base"]["short"])
    errs = sum(r["arms"][a]["call_errors"] for r in rows for a in arms)
    L += ["", f"Baseline pool capped below an arm's tokens on {short} (item, arm) pairs (the baseline then had fewer "
          f"tokens). Call errors across arms: {errs}. Plain first sample right: "
          f"{sum(r['pool']['first_right'] for r in rows)}/{n}."]
    return "\n".join(L) + "\n"


# ------------------------------------------------------------------ main
def load_items(bench: str, n: int, split: str | None) -> list[dict]:
    path = Path(config.BENCHMARKS[bench]["file"])
    items = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    if split:
        items = [it for it in items if it.get("split") == split]
    return items[:n]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp", required=True, choices=list(EXPERIMENTS))
    ap.add_argument("--bench", required=True, choices=["arc", "bt"])
    ap.add_argument("--batch", required=True)
    ap.add_argument("--items", type=int, default=20)
    ap.add_argument("--split", default=None)
    ap.add_argument("--k-base-max", type=int, default=16)
    ap.add_argument("--effort", default=os.environ.get("HTSA_PLAIN_EFFORT", "medium"))
    ap.add_argument("--backend", default=None)
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--summary-only", action="store_true")
    args = ap.parse_args()
    args.backend = args.backend or config.default_backend()
    arms = EXPERIMENTS[args.exp].get(args.bench)
    if not arms:
        raise SystemExit(f"{args.exp} has no arms for {args.bench}")
    items = load_items(args.bench, args.items, args.split)
    out_dir = Path(config.RESULTS_DIR) / args.batch
    out_dir.mkdir(parents=True, exist_ok=True)
    rows_path = out_dir / "rows.jsonl"
    done = {}
    if rows_path.exists():
        for l in rows_path.read_text(encoding="utf-8").splitlines():
            if l.strip():
                r = json.loads(l)
                done[r["id"]] = r
    (out_dir / "config.json").write_text(json.dumps({"exp": args.exp, "bench": args.bench, "model": config.DEFAULT_MODEL,
                                                     "backend": args.backend, "effort": args.effort,
                                                     "data": str(config.BENCHMARKS[args.bench]["file"]),
                                                     "arms": {a: (o if isinstance(o, str) else asdict(o))
                                                              for a, o in arms.items()}}, indent=1), encoding="utf-8")
    lock = threading.Lock()
    print(f"[schema_bench] {args.exp}/{args.bench}: {len(items)} items, arms {list(arms)}, model "
          f"{config.DEFAULT_MODEL}, backend {args.backend}", flush=True)

    def work(it):
        t0 = time.time()
        try:
            r = run_item(it, arms, out_dir, args)
        except Exception as e:  # noqa: BLE001
            print(f"[schema_bench] {it['id']} error {type(e).__name__}: {e}", flush=True)
            return
        with lock:
            with rows_path.open("a", encoding="utf-8") as f:
                f.write(json.dumps(r) + "\n")
            done[r["id"]] = r
            m = "top2" if args.bench == "arc" else "top1"
            print(f"[schema_bench] {len(done)}/{len(items)} {it['id']} ({time.time() - t0:.0f}s): " + ", ".join(
                f"{a} {int(x[m])}/{int(x['base'][m])} {x['tokens']:,}" for a, x in r["arms"].items()), flush=True)

    if not args.summary_only:
        with ThreadPoolExecutor(max_workers=args.workers) as ex:
            list(ex.map(work, [it for it in items if it["id"] not in done]))
    rows = [done[it["id"]] for it in items if it["id"] in done]
    text = summary(rows, args.exp, args.bench)
    (out_dir / "summary.md").write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

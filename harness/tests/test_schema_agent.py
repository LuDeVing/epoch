"""schema_agent and schema_bench on the mock backend: routing, guardrails in code, equal-token baseline, no key leak."""
from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path

from harness import llm
from harness import schema_agent as SA
from harness import schema_bench as SB

MIRROR = "```python\ndef transform(grid):\n    return [row[::-1] for row in grid]\n```"
IDENT = "```python\ndef transform(grid):\n    return [row[:] for row in grid]\n```"
FLIP = "```python\ndef transform(grid):\n    return grid[::-1]\n```"


def arc_item():
    tr = [[[1, 2, 3], [4, 5, 6]], [[7, 0, 0], [0, 8, 9]], [[1, 1, 2], [3, 4, 4]]]
    t_in = [[5, 6, 7], [8, 9, 1]]
    return {"id": "mir1", "benchmark": "arc", "train": [{"input": g, "output": [r[::-1] for r in g]} for g in tr],
            "test_input": t_in, "test_output": [r[::-1] for r in t_in], "split": "x"}


def bt_item():
    return {"id": "bt1", "benchmark": "bt", "question": "What has keys but cannot open locks?",
            "choices": ["A piano", "A door", "A map", "None of above"], "label": 0}


def mock(fn):
    llm.set_mock(lambda prompt, role, meta: fn(prompt, meta))


def no_key_in_prompts(root: Path, item: dict):
    key = json.dumps(item["test_output"]) if item["benchmark"] == "arc" else None
    for p in root.rglob("*.prompt.txt"):
        text = p.read_text(encoding="utf-8")
        assert "test_output" not in text and "label" not in text
        if key:
            assert key.replace(" ", "") not in text.replace(" ", "")


def test_arc_check_stop_after_two_agreeing_passes(tmp_path):
    mock(lambda p, m: MIRROR)
    r = SA.solve(arc_item(), SA.Opts(k=4, stop="check"), tmp_path)
    assert r["n_attempts"] == 2 and r["answers"][0] == arc_item()["test_output"]
    assert r["tokens"] == sum(r["tokens_by_state"].values()) > 0
    assert not r["revisions"] and not r["ops_used"]          # G1: no doubt without a failing check
    no_key_in_prompts(tmp_path, arc_item())


def test_arc_fixed_runs_all(tmp_path):
    mock(lambda p, m: MIRROR)
    assert SA.solve(arc_item(), SA.Opts(k=4, stop="fixed"), tmp_path)["n_attempts"] == 4


def test_gated_revise_adopts_only_improvement(tmp_path):
    mock(lambda p, m: MIRROR if m["state"] == "S5" else IDENT)
    r = SA.solve(arc_item(), SA.Opts(k=2, stop="fixed", revise="gated", impasse=False), tmp_path / "a")
    assert r["revisions"] and r["revisions"][0]["adopted"] and r["answers"][0] == arc_item()["test_output"]
    mock(lambda p, m: FLIP if m["state"] == "S5" else IDENT)   # revision does not improve the check
    r = SA.solve(arc_item(), SA.Opts(k=2, stop="fixed", revise="gated", impasse=False), tmp_path / "b")
    assert r["revisions"] and not any(x["adopted"] for x in r["revisions"])
    assert all(c["state"] != "S5" for c in r["candidates"])     # rejected revisions leave the pool


def test_gated_prompt_carries_located_failure_unaided_does_not(tmp_path):
    seen = {}

    def f(p, m):
        if m["state"] == "S5":
            seen[m["tag"]] = p
        return IDENT
    mock(f)
    SA.solve(arc_item(), SA.Opts(k=1, stop="fixed", revise="gated", impasse=False, rounds=1), tmp_path / "g")
    assert "first mismatching cells" in seen["r0"]
    SA.solve(arc_item(), SA.Opts(k=1, stop="fixed", revise="unaided", impasse=False, rounds=1), tmp_path / "u")
    assert "mismatching" not in seen["r0"] and "Review this program" in seen["r0"]


def test_unaided_revision_replaces_original(tmp_path):
    mock(lambda p, m: FLIP if m["state"] == "S5" else IDENT)
    r = SA.solve(arc_item(), SA.Opts(k=1, stop="fixed", revise="unaided", impasse=False, rounds=1), tmp_path)
    assert r["revisions"][0]["adopted"]
    assert [c["state"] for c in r["candidates"]] == ["S5"]


def test_impasse_operators_only_after_failure(tmp_path):
    mock(lambda p, m: MIRROR if m["state"] == "S6" else IDENT)
    r = SA.solve(arc_item(), SA.Opts(k=2, stop="fixed", revise="none", impasse=True), tmp_path)
    assert r["ops_used"] == ["O6_represent"] and r["answers"][0] == arc_item()["test_output"]


def test_never_abstain(tmp_path):
    mock(lambda p, m: IDENT)
    r = SA.solve(arc_item(), SA.Opts(k=2, stop="fixed", revise="none", impasse=False), tmp_path)
    assert r["answers"] == [] or all(a != arc_item()["test_input"] for a in r["answers"])   # identity is vacuous
    mock(lambda p, m: FLIP)
    r = SA.solve(arc_item(), SA.Opts(k=2, stop="fixed", revise="none", impasse=False), tmp_path / "b")
    assert r["answers"], "G6: submit the best attempt when nothing passes"


def test_bt_agree_stop_and_tie_keeps_first(tmp_path):
    mock(lambda p, m: "ANSWER: A")
    r = SA.solve(bt_item(), SA.Opts(k=4, stop="agree"), tmp_path / "a")
    assert r["n_attempts"] == 2 and r["answers"] == ["A"]
    seq = iter(["ANSWER: B", "ANSWER: A", "ANSWER: C", "ANSWER: D"])
    mock(lambda p, m: next(seq))
    r = SA.solve(bt_item(), SA.Opts(k=4, stop="fixed", revise="none"), tmp_path / "b")
    assert r["answers"] == ["B"]
    no_key_in_prompts(tmp_path, bt_item())


def test_gate_routes_easy_class_to_direct(tmp_path):
    rec = tmp_path / "rec.json"
    rec.write_text(json.dumps({"arc": {"n": 6, "n_check": 6, "first_pass": 5, "agreed": 0, "n_agree": 0}}))
    mock(lambda p, m: IDENT)
    r = SA.solve(arc_item(), SA.Opts(k=4, stop="fixed", gate=True, class_record=str(rec)), tmp_path / "d")
    assert r["mode"] == "direct" and r["n_attempts"] == 2 and not r["revisions"] and not r["ops_used"]
    assert json.loads(rec.read_text())["arc"]["n"] == 7       # S9 updates the record in code


def test_pool_prefix_reaches_arm_tokens(tmp_path):
    mock(lambda p, m: "ANSWER: A")
    pool = SB.Pool(bt_item(), tmp_path, SB.BASE, cap=10)
    pool.fill(1)
    one = pool.samples[0]["tokens"]
    pool.fill(3 * one + 1)
    b = pool.answer(3 * one + 1)
    assert b["tokens"] >= 3 * one + 1 and b["n"] == 4 and not b["short"]


def test_run_item_all_experiments(tmp_path):
    def f(p, m):
        if "ANSWER" in p and "Options" in p:
            return "ANSWER: A"
        return MIRROR
    mock(f)

    class A:
        backend, effort, k_base_max = "mock", None, 8
    for exp, by_bench in SB.EXPERIMENTS.items():
        for bench, arms in by_bench.items():
            item = arc_item() if bench == "arc" else bt_item()
            row = SB.run_item(item, arms, tmp_path / exp / bench, A)
            for a, r in row["arms"].items():
                assert r["base"]["tokens"] >= r["tokens"] or r["base"]["short"]
            text = SB.summary([row], exp, bench)
            assert "| arm | solved" in text
            no_key_in_prompts(tmp_path / exp / bench, item)


def test_debate_calls_and_rounds(tmp_path):
    mock(lambda p, m: "ANSWER: A")
    r = SB.debate(bt_item(), replace(SB.BASE, backend="mock"), tmp_path)
    assert r["calls"] == 6 and r["answers"] == ["A"]


def test_sign_p():
    assert SB.sign_p(0, 0) == 1.0 and SB.sign_p(10, 0) < 0.01 and abs(SB.sign_p(3, 3) - 1.0) < 1e-9

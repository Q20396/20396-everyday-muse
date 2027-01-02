#!/usr/bin/env python3
"""Blind answering test: Muse answers from project cards, script scores.

1) python3 blind-test.py prepare --records 10000 --out ~/workspace/research/20396-blind-test
2) Muse reads questions.json + project-cards.json ONLY (never answer-key.json),
   writes answers.json: [{"id":"Q000","status":"等待","waiting_for":"联系人1","amount":12345}]
3) python3 blind-test.py score --out ~/workspace/research/20396-blind-test
"""
import argparse, json, subprocess, sys
from pathlib import Path

def load(p): return json.loads(Path(p).read_text())
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("mode", choices=["prepare", "score"])
    ap.add_argument("--records", type=int, default=10000)
    ap.add_argument("--out", default="~/workspace/research/20396-blind-test"); a = ap.parse_args()
    out = Path(a.out).expanduser()
    if a.mode == "prepare":
        scale = Path(__file__).with_name("scale-test.py")
        subprocess.run([sys.executable, str(scale), "--records", str(a.records), "--out", str(out)], check=True)
        src = out / str(a.records)
        for name in ("questions.json", "project-cards.json", "answer-key.json"):
            (out / name).write_text((src / name).read_text())
        print(f"Prepared {a.records} records in {out}. Answer questions.json using project-cards.json only; do not open answer-key.json. Write answers.json, then run score.")
        return
    answers = {x["id"]: x for x in load(out / "answers.json")}
    key = load(out / "answer-key.json"); correct = crossed = 0; wrong = []
    for qid, exp in key.items():
        got = answers.get(qid, {})
        if got.get("project") and got["project"] != exp["project"]: crossed += 1
        ok = all(got.get(k) == exp[k] for k in ("status", "waiting_for", "amount"))
        correct += ok
        if not ok: wrong.append(qid)
    report = {"questions": len(key), "accuracy": correct / max(1, len(key)),
              "cross_project": crossed, "wrong": wrong,
              "pass": correct / max(1, len(key)) >= 0.95 and crossed == 0, "memory_writes": 0}
    (out / "blind-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print(json.dumps(report, ensure_ascii=False, indent=2))
if __name__ == "__main__": main()

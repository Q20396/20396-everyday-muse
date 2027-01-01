#!/usr/bin/env python3
"""20396 synthetic scale test. No user data, no memory writes.

Usage:
  python3 scale-test.py --records 1000 --out workspace/research/20396-scale-test
  python3 scale-test.py --records 10000 --out workspace/research/20396-scale-test
  python3 scale-test.py --records 100000 --out workspace/research/20396-scale-test
"""
import argparse, hashlib, json, random, re, time
from pathlib import Path

STATUSES = ["进行中", "等待", "阻塞", "已完成", "已取消"]
TOPICS = ["装修尾款", "签证续办", "供应商报价", "课程报名", "保险理赔", "搬家安排", "网站改版", "税务申报"]

def build(records: int, out: Path):
    rng = random.Random(20396 + records)
    out.mkdir(parents=True, exist_ok=True)
    projects = max(20, records // 50)
    rows, cards, questions, answers = [], {}, [], {}
    for i in range(records):
        pid = i % projects
        topic = TOPICS[pid % len(TOPICS)]
        # Similar-name trap: every project has a near twin.
        name = f"{topic}-{pid:04d}" + ("A" if pid % 2 == 0 else "B")
        status = STATUSES[(i // projects + pid) % len(STATUSES)]
        row = {
            "id": f"R{i:06d}", "project_id": f"P{pid:04d}", "project": name,
            "date": f"2026-{(i % 12) + 1:02d}-{(i % 28) + 1:02d}",
            "status": status, "amount": 1000 + (i * 37) % 90000,
            "waiting_for": f"联系人{pid % 37}" if status == "等待" else "",
            "rejected": f"方案{pid % 11}" if i % 17 == 0 else "",
            "note": f"合成记录 {i}，项目 {name}，状态 {status}。",
        }
        rows.append(row)
    # Project cards keep only the latest record per project: hot state, not full history.
    for row in rows:
        cards[row["project_id"]] = row
    for pid, card in list(cards.items())[:50]:
        qid = f"Q{len(questions):03d}"
        questions.append({"id": qid, "question": f"继续 {card['project']}：当前状态、等待对象、金额分别是什么？"})
        answers[qid] = {"project": card["project"], "status": card["status"],
                        "waiting_for": card["waiting_for"], "amount": card["amount"]}
    (out / "records.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n")
    (out / "project-cards.json").write_text(json.dumps(cards, ensure_ascii=False, indent=2))
    (out / "questions.json").write_text(json.dumps(questions, ensure_ascii=False, indent=2))
    (out / "answer-key.json").write_text(json.dumps(answers, ensure_ascii=False, indent=2))
    return rows, cards, questions, answers

def baseline(cards, questions, answers):
    """Index-first retrieval: read project cards only, never scan all records."""
    started = time.perf_counter(); correct = crossed = read_bytes = 0
    by_name = {c["project"]: c for c in cards.values()}
    for q in questions:
        name = re.search(r"继续 (.+?)：", q["question"]).group(1)
        card = by_name.get(name); read_bytes += len(json.dumps(card or {}, ensure_ascii=False).encode())
        exp = answers[q["id"]]
        if card and card["project"] != exp["project"]: crossed += 1
        if card and all(card[k] == exp[k] for k in exp): correct += 1
    return {"questions": len(questions), "accuracy": correct / max(1, len(questions)),
            "cross_project": crossed, "read_bytes": read_bytes,
            "seconds": round(time.perf_counter() - started, 4)}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--records", type=int, default=1000)
    ap.add_argument("--out", default="workspace/research/20396-scale-test"); a = ap.parse_args()
    if a.records not in (1000, 10000, 100000): raise SystemExit("records must be 1000, 10000 or 100000")
    out = Path(a.out) / str(a.records)
    rows, cards, questions, answers = build(a.records, out)
    result = baseline(cards, questions, answers)
    report = {"records": a.records, "projects": len(cards), **result,
              "pass": result["accuracy"] >= 0.95 and result["cross_project"] == 0,
              "sha256": hashlib.sha256((out / "records.jsonl").read_bytes()).hexdigest(),
              "memory_writes": 0, "note": "Architecture test only; not a native-memory capacity test."}
    (out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == "__main__": main()

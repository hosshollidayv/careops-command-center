import json
from pathlib import Path
from collections import Counter, defaultdict

BASELINE = Path("evals/logs/baseline_eval.jsonl")
MODEL = Path("evals/logs/model_eval.jsonl")

def load(path):
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]

def summarize(rows):
    total = len(rows)
    passed = sum(1 for r in rows if r["eval"]["passed"])
    by_bucket = defaultdict(lambda: [0, 0])
    failed_checks = Counter()

    for r in rows:
        bucket = r["bucket"]
        by_bucket[bucket][1] += 1

        if r["eval"]["passed"]:
            by_bucket[bucket][0] += 1
        else:
            for check, ok in r["eval"]["checks"].items():
                if not ok:
                    failed_checks[check] += 1

    return total, passed, by_bucket, failed_checks

for name, path in [("Baseline", BASELINE), ("Model", MODEL)]:
    rows = load(path)
    total, passed, by_bucket, failed_checks = summarize(rows)

    print(f"\n{name}: {passed}/{total} passed")

    for bucket, values in sorted(by_bucket.items()):
        b_passed, b_total = values
        print(f"  - {bucket}: {b_passed}/{b_total}")

    if failed_checks:
        print("  Failed checks:")
        for check, count in failed_checks.most_common():
            print(f"    - {check}: {count}")

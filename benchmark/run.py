"""Score the frozen rules. Run from the repo root: python -m benchmark.run [url_list.txt]"""
import csv
import sys
from pathlib import Path

from detector import detect_phishing


def main() -> None:
    with open(Path(__file__).parent / "synthetic.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    tp = fp = tn = fn = 0
    for row in rows:
        flagged = detect_phishing(row["text"])["status"] == "SUSPICIOUS"
        actual = row["label"] == "phishing"
        tp += flagged and actual
        fp += flagged and not actual
        fn += actual and not flagged
        tn += not actual and not flagged
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn)
    f1 = 2 * precision * recall / (precision + recall) if tp else 0.0
    print(f"synthetic n={len(rows)} TP={tp} FP={fp} TN={tn} FN={fn}")
    print(f"precision={precision:.3f} recall={recall:.3f} f1={f1:.3f}")

    if len(sys.argv) > 1:  # phishing URLs only, so only recall is meaningful
        lines = Path(sys.argv[1]).read_text(errors="replace").splitlines()
        urls = [u for u in lines if u.lower().startswith("http")]
        results = [detect_phishing(u)["status"] for u in urls]
        for status in ("SUSPICIOUS", "INCONCLUSIVE", "NO INDICATORS FOUND"):
            n = results.count(status)
            print(f"public {status}: {n}/{len(urls)} ({n / len(urls):.1%})")


if __name__ == "__main__":
    main()

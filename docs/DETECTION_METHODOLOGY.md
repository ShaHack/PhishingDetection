# Detection methodology
Each matched phrase (once) and each distinct link finding adds points; the total is capped at 100.
50+ SUSPICIOUS, 1-49 INCONCLUSIVE, 0 NO INDICATORS FOUND. Nothing is "confirmed": there is no threat intelligence.
Phrase weights are in `rules.py`, link weights in `detector.py`.

## Benchmark (30 Dec 2026)
`python -m benchmark.run`

Synthetic set: 40 short messages (20/20), written by the AI that changed the rules, after the rules were frozen. It is small, biased and not representative.

| | flagged | not flagged |
|---|---|---|
| phishing | TP 3 | FN 17 |
| legitimate | FP 1 | TN 19 |

Precision 0.750, recall 0.150, F1 0.250. No training, so no train/test split.

Public URLs: 60,661 entries from [Phishing.Database](https://github.com/mitchellkrogza/Phishing.Database) (MIT), commit a8f9fc1a7aa27513449e18f7d34419fe96054d72.
SUSPICIOUS 18.1%, INCONCLUSIVE 69.2%, no indicators 12.7%. Positives only, so no precision or F1. INCONCLUSIVE is not a detection
(much of it is probably just the http rule; not broken down). Labels are the list's own and were not verified.

Reproduce (URLs are read as text, never visited):

    curl -o /tmp/urls.txt https://raw.githubusercontent.com/mitchellkrogza/Phishing.Database/a8f9fc1a7aa27513449e18f7d34419fe96054d72/phishing-links-ACTIVE/phishing-links-ACTIVE1.txt
    python -m benchmark.run /tmp/urls.txt

SHA-256: 864b853ebe7cbd81de97235e909d39e2055247549b73ec91a1ac98a0f2ff7d94

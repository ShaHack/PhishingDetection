# Architecture
`app.py` (Flask upload, validation, headers) → `detector.py` (parsing, scoring, result) ← `rules.py` (phrases, brands, weights).
HTML lives in `templates/`. No database, network lookups or stored uploads. A package layout is not justified at this size.

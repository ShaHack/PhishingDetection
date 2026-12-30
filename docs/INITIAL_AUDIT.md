# Initial audit (commit 549b418, 30 Dec 2026)

Scope: all tracked files and the 3-commit history (all dated 20 Jul 2026, one author).

| Severity | File | Evidence | Impact | Fix |
|---|---|---|---|---|
| High | app.py | `app.run(debug=True)` | Werkzeug debugger can allow code execution if exposed | Debug off |
| High | detector.py | `https://paypa1-secure.example/signin now` scores 0, "SAFE EMAIL" | Misses lookalikes, false reassurance | URL analysis, honest verdicts |
| Medium | detector.py | `http://192.168.0.1/x` scores 30, "SAFE EMAIL" | IP links not recognised | IP-host rule |
| Medium | detector.py | Substring keyword matching; no URL parsing | False positives and negatives | Word boundaries, parse URLs |
| Medium | app.py | Non-UTF-8 upload returns 500 | Crash on bad input | Decode safely |
| Medium | app.py | No upload size limit | Memory exhaustion | 256 KB cap |
| Low | app.py | Missing file field gives a bare 400 | Poor error handling | Clear message |
| Low | repo | `.pyc` committed; it embeds a local Windows user path | Clutter, minor disclosure (stays in history) | Untrack, .gitignore |
| Low | repo | No tests, CI, dependency file, security policy | Changes unverifiable | Add them |
| Open | repo | No LICENSE | Others have no right to reuse; not open source | Owner to choose (MIT suggested) |

# Final project report (30 Dec 2026)
- **A. Initial state:** small Flask keyword checker, 3 commits, no tests or license.
- **B. Issues:** see INITIAL_AUDIT.md. Later review found a 50-link cap bypass (introduced on this branch) and undetected numeric IP hosts.
- **C. Improvements:** link analysis, three verdicts, upload validation.
- **D. Architecture:** rules moved to `rules.py`; type hints; minimal logging. No packaging or CLI.
- **E. Security fixes:** debug off, size limit, safe decoding, headers, both review findings.
- **F/G. Testing:** 18 passed; coverage 96%; pip-audit: no known vulnerabilities; bandit: one low finding (B105 on the phrase weight for "password", a false positive); actionlint passed.
- **H. Documentation:** README, community files, `docs/`.
- **I. Limitations:** recall 0.150; dependencies use ranges, not a lock file; no .eml or HTML parsing.
- **J. Delivery:** local branch and bundle only. Not pushed or merged.
- **K. Maintenance:** templates, Dependabot and CI prepared, not yet active.
- **L. Application:** not ready.
- **M. Next:** see ROADMAP.md.

## Licensing
Evidence of authorship: commits under ShaHack and a local Windows path under "Gokul" in the old bytecode. This does not prove ownership
(course, internship or tutorial code could have other terms). Much of the current branch is AI-written.
Installed dependencies are BSD, MIT or Apache-2.0 (or dual), none vendored; no conflict with MIT seen. MIT not added pending owner confirmation.

## Checklist
- [x] Repository audited
- [ ] Existing functionality preserved (upload flow kept; verdicts and scoring changed)
- [x] Detection engine measured (results are weak)
- [x] Security review completed
- [x] Tests passing locally
- [ ] CI working (not run on GitHub)
- [x] Documentation complete except LICENSE
- [ ] License reviewed and chosen
- [x] Contribution process documented
- [ ] GitHub changes reviewed
- [x] Application draft prepared
- [ ] All claims supported (the draft has placeholders)

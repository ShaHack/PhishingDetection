# Codex for Open Source readiness (checked 30 Dec 2026)

Source: https://openai.com/form/codex-for-oss/ (terms: https://learn.chatgpt.com/docs/codex-for-oss-terms)
OpenAI looks for active projects with meaningful usage, broad adoption or clear ecosystem importance.

## Verified (local branch, 30 Dec 2026)
- `main` has 3 commits by ShaHack, all 20 Jul 2026. Branch commits after that are authored by an AI assistant.
- Capabilities: upload, phrase and link rules, explained score.
- 18 tests pass, 96% coverage, pip-audit found no known vulnerabilities. CI has not run on GitHub.
- Benchmark: recall 0.150 (synthetic); 18.1% of public phishing URLs SUSPICIOUS.
- No license.

## Not verified
Stars, forks, issues, contributors, releases, users, repository permissions.

## Eligibility gaps
No license, no shown usage or ecosystem importance, no sustained maintenance by you, weak detection. Recommendation: do not apply yet.

## Your role
You own the repository account. Maintainer work to show from here: reviewing this branch, triaging issues, releases.

## Possible Codex and API use (proposed, not current)
Pull request review, test generation, triaging false-positive reports, release notes.

## Next
License; review and merge; improve recall with a separate evaluation set; release; get real users; maintain for months.

## Draft (use only once the above is true; fill the brackets)
I maintain PhishingDetection, a Python tool that flags phishing indicators in email text and explains each one.
It is used by [who, with evidence]. Over [period] I [releases, fixes, reviews].
I would use Codex for [pull request review, tests, detection-rule maintenance].

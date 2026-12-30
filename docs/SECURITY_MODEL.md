# Security model
Untrusted input: the uploaded file. Controls: 256 KB limit, UTF-8 only, never stored or executed, auto-escaped output, CSP, debug off.
No URL is fetched or resolved, so SSRF, redirect and DNS rebinding controls are not applicable. No shell, file paths from input or deserialisation.
Logs hold verdict and score only.
Residual risks: no authentication or rate limiting; development server only; detection is easy to evade (HTML, images, other languages, new brands).

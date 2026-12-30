"""Rule-based phishing indicators for plain-text email. Makes no network requests."""
import ipaddress
import re
from urllib.parse import urlsplit

PHRASES = {
    "urgent": 15, "immediately": 10, "suspended": 15, "verify": 15,
    "password": 10, "click here": 10, "login": 5, "bank": 5,
}
BRANDS = ("paypal", "google", "microsoft", "apple", "amazon", "netflix")
SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "is.gd", "goo.gl"}
SWAPS = str.maketrans("0135", "oles")
URL_RE = re.compile(r"""https?://[^\s<>"']+""", re.IGNORECASE)
MAX_URLS = 50


def check_url(url):
    """Return (points, reason) pairs for one URL."""
    try:
        parts = urlsplit(url.rstrip(".,;:!?)"))
        host = (parts.hostname or "").rstrip(".")
    except ValueError:
        return [(20, "Malformed link")]
    if not host:
        return [(20, "Link without a host name")]
    found = []
    if parts.scheme.lower() == "http":
        found.append((15, "Unencrypted http:// link"))
    if parts.username is not None:
        found.append((35, "Link hides its destination with '@'"))
    try:
        ipaddress.ip_address(host)
        found.append((35, "Link points to a raw IP address"))
        return found
    except ValueError:
        pass
    labels = host.split(".")
    if any(label.startswith("xn--") for label in labels) or not host.isascii():
        found.append((30, "Internationalised domain (possible homograph)"))
    if len(labels) > 4:
        found.append((15, "Unusually many subdomains"))
    if host in SHORTENERS:
        found.append((20, "URL shortener hides the destination"))
    words = re.split(r"[.-]", host)
    for brand in BRANDS:
        if any(w != brand and w.translate(SWAPS) == brand for w in words):
            found.append((45, f"Lookalike of '{brand}' in the domain"))
    return found


def detect_phishing(email):
    if not isinstance(email, str):
        raise TypeError("email must be a string")
    text = email.lower()
    score, reasons = 0, []
    for phrase, points in PHRASES.items():
        if re.search(rf"\b{re.escape(phrase)}\b", URL_RE.sub(" ", text)):
            score += points
            reasons.append(f"Wording: '{phrase}'")
    url_hits = {}
    for url in URL_RE.findall(email)[:MAX_URLS]:
        for points, reason in check_url(url):
            url_hits[reason] = points
    score = min(score + sum(url_hits.values()), 100)
    reasons += list(url_hits)

    if score >= 50:
        status = "SUSPICIOUS"
    elif score > 0:
        status = "INCONCLUSIVE"
    else:
        status = "NO INDICATORS FOUND"
    return {"status": status, "score": score, "reasons": reasons}

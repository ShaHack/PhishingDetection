"""Rule-based phishing indicators for plain-text email. Makes no network requests."""
import ipaddress
import logging
import re
from urllib.parse import urlsplit

from rules import BRANDS, PHRASES, SHORTENERS, SUSPICIOUS_AT

SWAPS = str.maketrans("0135", "oles")
URL_RE = re.compile(r"""https?://[^\s<>"']+""", re.IGNORECASE)
NUMERIC_HOST = re.compile(r"(0x[0-9a-f]+|\d+)(\.(0x[0-9a-f]+|\d+))*")
log = logging.getLogger(__name__)


def check_url(url: str) -> list[tuple[int, str]]:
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
        if not NUMERIC_HOST.fullmatch(host):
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


def detect_phishing(email: str) -> dict:
    if not isinstance(email, str):
        raise TypeError("email must be a string")
    text = email.lower()
    score, reasons = 0, []
    prose = URL_RE.sub(" ", text)
    for phrase, points in PHRASES.items():
        if re.search(rf"\b{re.escape(phrase)}\b", prose):
            score += points
            reasons.append(f"Wording: '{phrase}'")
    url_hits = {}
    for url in dict.fromkeys(URL_RE.findall(email)):
        for points, reason in check_url(url):
            url_hits[reason] = points
    score = min(score + sum(url_hits.values()), 100)
    reasons += list(url_hits)

    if score >= SUSPICIOUS_AT:
        status = "SUSPICIOUS"
    elif score > 0:
        status = "INCONCLUSIVE"
    else:
        status = "NO INDICATORS FOUND"
    log.info("analysed: status=%s score=%d", status, score)
    return {"status": status, "score": score, "reasons": reasons}

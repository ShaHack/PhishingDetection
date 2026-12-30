"""Detection rules. Weights are hand-picked, not fitted to data."""

PHRASES = {
    "urgent": 15, "immediately": 10, "suspended": 15, "verify": 15,
    "password": 10, "click here": 10, "login": 5, "bank": 5,
}
BRANDS = ("paypal", "google", "microsoft", "apple", "amazon", "netflix")
SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "is.gd", "goo.gl"}
SUSPICIOUS_AT = 50

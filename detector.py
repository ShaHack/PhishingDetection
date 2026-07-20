def detect_phishing(email):

    email = email.lower()

    score = 0
    reasons = []

    keywords = {
        "urgent":20,
        "verify":20,
        "password":20,
        "click here":10,
        "http://":30,
        "login":10,
        "bank":10
    }

    for word, marks in keywords.items():
        if word in email:
            score += marks
            reasons.append(word)

    if score >= 50:
        status = "PHISHING DETECTED"
    else:
        status = "SAFE EMAIL"

    return {
        "status": status,
        "score": min(score,100),
        "reasons": reasons
    }
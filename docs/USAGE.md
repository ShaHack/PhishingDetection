# Usage
Web: `python app.py`, open http://127.0.0.1:5000 and upload a UTF-8 .txt file (256 KB max).

Python:

    from detector import detect_phishing
    detect_phishing("Verify at http://10.0.0.1/")  # dict: status, score, reasons

There is no CLI or public HTTP API.

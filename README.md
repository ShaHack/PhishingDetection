# Phishing Attack Simulation and Detection

## Objective

This project demonstrates a simple phishing email detection system using Python and Flask. Users can upload a text file containing an email, and the application analyzes it using rule-based detection techniques to identify possible phishing attempts.

## Features

- Upload email (.txt) files
- Detect common phishing wording and suspicious links
- Calculate a phishing risk score
- Display detection results with reasons
- Simple web interface using Flask

## Technologies Used

- Python
- Flask
- HTML
- CSS

## Project Structure

```
PhishingDetectionProject/
│
├── app.py
├── detector.py
├── emails/
│   ├── safe_email.txt
│   └── phishing_email.txt
├── templates/
│   ├── index.html
│   └── result.html
├── static/
│   └── style.css
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/ShaHack/PhishingDetection.git
```

2. Move into the project folder:

```bash
cd PhishingDetection
```

3. Install Flask:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python app.py
```

5. Open your browser and visit:

```
http://127.0.0.1:5000
```

## Detection Rules

- Wording such as urgent, verify, suspended or password (whole words)
- Links: http, raw IP, `@` tricks, punycode, deep subdomains, shorteners, lookalikes of a few brands

Verdicts: 50+ is SUSPICIOUS, 1-49 INCONCLUSIVE, 0 NO INDICATORS FOUND.

## Limitations

Plain text only: no headers, HTML, attachments or reputation lookups. English keywords, short brand list.
Weights are hand-picked and recall is low (0.15 on a small synthetic set, see docs/DETECTION_METHODOLOGY.md). It cannot confirm that anything is malicious or safe.

## Tests

```bash
pip install -r requirements-dev.txt
python -m pytest
```

## Sample Files

- `safe_email.txt` – Example of a legitimate email.
- `phishing_email.txt` – Example of a phishing email.

## Future Improvements

- Machine learning-based phishing detection
- Email header analysis
- URL reputation checking
- Attachment scanning
- Real-time email filtering
## Project docs

See `docs/` (architecture, installation, usage, testing, security model, methodology, roadmap), `CONTRIBUTING.md` and `SECURITY.md`.

No license has been chosen yet, so reuse is not currently permitted by one.

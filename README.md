# Phishing Attack Simulation and Detection

## Objective

This project demonstrates a simple phishing email detection system using Python and Flask. Users can upload a text file containing an email, and the application analyzes it using rule-based detection techniques to identify possible phishing attempts.

## Features

- Upload email (.txt) files
- Detect common phishing keywords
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
git clone https://github.com/YOUR_USERNAME/PhishingDetectionProject.git
```

2. Move into the project folder:

```bash
cd PhishingDetectionProject
```

3. Install Flask:

```bash
pip install flask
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

The application checks for:

- urgent
- verify
- password
- click here
- http:// links
- login
- bank

Each detected keyword increases the risk score.

## Sample Files

- `safe_email.txt` – Example of a legitimate email.
- `phishing_email.txt` – Example of a phishing email.

## Future Improvements

- Machine learning-based phishing detection
- Email header analysis
- URL reputation checking
- Attachment scanning
- Real-time email filtering

## Author

Your Name

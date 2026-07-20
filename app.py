from flask import Flask, render_template, request
from detector import detect_phishing

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    file = request.files["emailfile"]

    if file:
        content = file.read().decode("utf-8")
        result = detect_phishing(content)
        return render_template("result.html", result=result)

    return "No file uploaded"

if __name__ == "__main__":
    app.run(debug=True)
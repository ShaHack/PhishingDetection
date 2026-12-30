from flask import Flask, render_template, request

from detector import detect_phishing

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 256 * 1024


@app.after_request
def security_headers(response):
    response.headers["Content-Security-Policy"] = "default-src 'self'; frame-ancestors 'none'; form-action 'self'; base-uri 'none'"
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    file = request.files.get("emailfile")
    if not file or not file.filename:
        return "No file uploaded", 400
    try:
        content = file.read().decode("utf-8-sig")
    except UnicodeDecodeError:
        return "Please upload a UTF-8 text file", 400
    return render_template("result.html", result=detect_phishing(content))


if __name__ == "__main__":
    app.run(debug=False)

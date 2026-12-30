import io
from pathlib import Path

import pytest

from app import app
from detector import detect_phishing

ROOT = Path(__file__).parent.parent


def test_samples():
    bad = (ROOT / "emails/phishing_email.txt").read_text()
    good = (ROOT / "emails/safe_email.txt").read_text()
    assert detect_phishing(bad)["status"] == "SUSPICIOUS"
    assert detect_phishing(good)["status"] == "NO INDICATORS FOUND"


@pytest.mark.parametrize("url, word", [
    ("http://192.168.0.1/x", "IP address"),
    ("https://paypa1-secure.example/", "Lookalike"),
    ("https://paypal.com@evil.example/", "'@'"),
    ("https://xn--pypal-4ve.example/", "homograph"),
    ("http://[bad", "Malformed"),
])
def test_url_rules(url, word):
    assert any(word in r for r in detect_phishing(url)["reasons"])


def test_no_substring_match():
    assert detect_phishing("Our banking team meets urgently")["score"] == 0


def test_rejects_non_string():
    with pytest.raises(TypeError):
        detect_phishing(None)


@pytest.mark.parametrize("data, code", [
    (None, 400), (b"hello", 200), (b"\xff\xfe\x00", 400), (b"a" * 300_000, 413),
])
def test_upload(data, code):
    form = {} if data is None else {"emailfile": (io.BytesIO(data), "a.txt")}
    assert app.test_client().post("/analyze", data=form).status_code == code


def test_padding_links_cannot_hide_a_bad_one():
    links = " ".join(f"https://a{i}.example" for i in range(50))
    assert detect_phishing(links + " http://10.0.0.1/")["score"] == 50


@pytest.mark.parametrize("host", ["3232235521", "0x7f.0.0.1"])
def test_numeric_ip_forms(host):
    assert detect_phishing(f"https://{host}/")["score"] == 35


def test_security_headers():
    headers = app.test_client().get("/").headers
    assert "form-action 'self'" in headers["Content-Security-Policy"]
    assert headers["X-Content-Type-Options"] == "nosniff"


def test_log_omits_email_content(caplog):
    caplog.set_level("INFO")
    detect_phishing("password hunter2")
    assert "hunter2" not in caplog.text


def test_output_is_escaped():
    data = {"emailfile": (io.BytesIO(b"<script>x</script> https://<b>"), "a.txt")}
    assert b"<script>" not in app.test_client().post("/analyze", data=data).data

# Testing

    pip install -r requirements-dev.txt
    python -m pytest --cov=app --cov=detector --cov=rules
    python -m benchmark.run

Tests use local fixtures and make no network requests.

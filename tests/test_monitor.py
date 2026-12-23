from src.monitor import CheckResult, calculate_uptime, classify_status, validate_url


def test_validate_url():
    assert validate_url("https://example.com/health") is True
    assert validate_url("ftp://example.com") is False
    assert validate_url("not-a-url") is False


def test_classify_status():
    assert classify_status(200) == "healthy"
    assert classify_status(404) == "degraded"
    assert classify_status(503) == "down"


def test_calculate_uptime():
    results = [
        CheckResult("https://a.com", 200, 45.0),
        CheckResult("https://b.com", 500, 120.0),
    ]
    assert calculate_uptime(results) == 50.0

import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def test_report_exists_and_valid_json():
    """1. The output report must be saved exactly at the absolute path `/app/report.json` and contain valid JSON."""
    assert REPORT_PATH.exists(), "no report.json found"
    try:
        with open(REPORT_PATH) as f:
            json.load(f)
    except json.JSONDecodeError:
        assert False, "report.json is not valid JSON"


def test_total_requests():
    """2. The JSON report must contain the key "total_requests" with the total number of requests in the log as an integer."""
    assert REPORT_PATH.exists(), "no report.json found"
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert "total_requests" in data, "total_requests key missing"
    assert isinstance(data["total_requests"], int), "total_requests must be an integer"
    assert data["total_requests"] == 6, f"expected total_requests to be 6, got {data['total_requests']}"


def test_unique_ips():
    """3. The JSON report must contain the key "unique_ips" with the count of unique client IP addresses as an integer."""
    assert REPORT_PATH.exists(), "no report.json found"
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert "unique_ips" in data, "unique_ips key missing"
    assert isinstance(data["unique_ips"], int), "unique_ips must be an integer"
    assert data["unique_ips"] == 3, f"expected unique_ips to be 3, got {data['unique_ips']}"


def test_top_path():
    """4. The JSON report must contain the key "top_path" with the most frequently requested URL path as a string."""
    assert REPORT_PATH.exists(), "no report.json found"
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert "top_path" in data, "top_path key missing"
    assert isinstance(data["top_path"], str), "top_path must be a string"
    assert data["top_path"] == "/index.html", f"expected top_path to be '/index.html', got {data['top_path']}"

import json
from pathlib import Path


def test_report_exists():
    """Success criterion 1: The report is written to /app/report.json."""
    assert Path("/app/report.json").exists()


def test_total_requests():
    """Success criterion 2: The report contains the correct total request count."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["total_requests"] == 6


def test_unique_ips():
    """Success criterion 3: The report contains the correct number of unique IP addresses."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["unique_ips"] == 3


def test_top_path():
    """Success criterion 4: The report identifies the most frequently requested path."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["top_path"] == "/index.html"
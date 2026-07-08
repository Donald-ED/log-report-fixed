import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")

REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ')


def _expected_summary():
    """Ground truth computed independently, straight from /app/access.log."""
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = REQUEST_RE.search(line)
            if m:
                paths[m.group(1)] += 1
    top_count = max(paths.values())
    top_paths = {p for p, c in paths.items() if c == top_count}
    return total, len(ips), top_paths


def _read_raw_report():
    with open(REPORT_PATH) as f:
        return f.read()


def test_criterion_1_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and contains a single valid JSON object."""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    raw = _read_raw_report()
    assert raw.strip() != "", "report.json is empty"
    report = json.loads(raw)
    assert isinstance(report, dict), "report.json must contain a single JSON object"


def test_criterion_2_report_has_required_keys():
    """Criterion 2: the object has the keys total_requests, unique_ips, and top_path."""
    report = json.loads(_read_raw_report())
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in report, f"report.json is missing required key '{key}'"


def test_criterion_3_total_requests_is_correct():
    """Criterion 3: total_requests equals the number of non-empty lines in /app/access.log."""
    expected_total, _, _ = _expected_summary()
    report = json.loads(_read_raw_report())
    assert report["total_requests"] == expected_total, (
        f"expected total_requests={expected_total}, got {report['total_requests']!r}"
    )


def test_criterion_4_unique_ips_is_correct():
    """Criterion 4: unique_ips equals the number of distinct IPs (first field of each line)."""
    _, expected_unique_ips, _ = _expected_summary()
    report = json.loads(_read_raw_report())
    assert report["unique_ips"] == expected_unique_ips, (
        f"expected unique_ips={expected_unique_ips}, got {report['unique_ips']!r}"
    )


def test_criterion_5_top_path_is_correct():
    """Criterion 5: top_path equals the most frequently requested path (ties broken arbitrarily)."""
    _, _, expected_top_paths = _expected_summary()
    report = json.loads(_read_raw_report())
    assert report["top_path"] in expected_top_paths, (
        f"expected top_path to be one of {sorted(expected_top_paths)}, got {report['top_path']!r}"
    )

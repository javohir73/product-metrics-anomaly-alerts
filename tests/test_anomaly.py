from src.anomaly import MetricRow, detect_anomalies, report_markdown


def test_detects_error_rate_spike():
    rows = [
        MetricRow("d1", 100, 300, 0.01, 700),
        MetricRow("d2", 102, 310, 0.01, 710),
        MetricRow("d3", 104, 320, 0.02, 720),
        MetricRow("d4", 103, 315, 0.08, 730),
    ]
    alerts = detect_anomalies(rows)
    assert any(alert.metric == "error_rate" for alert in alerts)


def test_detects_latency_spike():
    rows = [
        MetricRow("d1", 100, 300, 0.01, 700),
        MetricRow("d2", 102, 310, 0.01, 710),
        MetricRow("d3", 104, 320, 0.02, 720),
        MetricRow("d4", 105, 330, 0.02, 1500),
    ]
    alerts = detect_anomalies(rows)
    assert any(alert.metric == "p95_latency_ms" for alert in alerts)


def test_report_handles_no_alerts():
    assert "No anomalies" in report_markdown([])


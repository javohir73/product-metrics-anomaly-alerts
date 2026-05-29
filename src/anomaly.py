from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class MetricRow:
    date: str
    active_users: int
    ai_requests: int
    error_rate: float
    p95_latency_ms: int


@dataclass(frozen=True)
class Alert:
    date: str
    metric: str
    value: float
    baseline: float
    severity: str
    recommendation: str


def load_metrics(path: str | Path) -> list[MetricRow]:
    with Path(path).open(newline="", encoding="utf-8") as handle:
        rows = csv.DictReader(handle)
        return [
            MetricRow(
                date=row["date"],
                active_users=int(row["active_users"]),
                ai_requests=int(row["ai_requests"]),
                error_rate=float(row["error_rate"]),
                p95_latency_ms=int(row["p95_latency_ms"]),
            )
            for row in rows
        ]


def _moving_average(values: list[float]) -> float:
    return sum(values) / max(1, len(values))


def detect_anomalies(rows: list[MetricRow], window: int = 3) -> list[Alert]:
    alerts: list[Alert] = []
    for index, row in enumerate(rows):
        if index < window:
            continue
        previous = rows[index - window : index]
        baselines = {
            "active_users": _moving_average([item.active_users for item in previous]),
            "ai_requests": _moving_average([item.ai_requests for item in previous]),
            "error_rate": _moving_average([item.error_rate for item in previous]),
            "p95_latency_ms": _moving_average([item.p95_latency_ms for item in previous]),
        }
        current = {
            "active_users": row.active_users,
            "ai_requests": row.ai_requests,
            "error_rate": row.error_rate,
            "p95_latency_ms": row.p95_latency_ms,
        }
        for metric, value in current.items():
            baseline = baselines[metric]
            if metric in {"active_users", "ai_requests"} and value < baseline * 0.75:
                alerts.append(_alert(row.date, metric, value, baseline, "medium"))
            if metric == "error_rate" and value > baseline * 1.8 and value >= 0.04:
                alerts.append(_alert(row.date, metric, value, baseline, "high"))
            if metric == "p95_latency_ms" and value > baseline * 1.5 and value >= 1200:
                alerts.append(_alert(row.date, metric, value, baseline, "high"))
    return alerts


def _alert(date: str, metric: str, value: float, baseline: float, severity: str) -> Alert:
    recommendations = {
        "active_users": "Check onboarding changes and recent traffic sources.",
        "ai_requests": "Review feature availability, prompt failures, and user education.",
        "error_rate": "Inspect API logs and rollback recent risky changes if needed.",
        "p95_latency_ms": "Profile model calls, caching, and external API response times.",
    }
    return Alert(date, metric, round(value, 2), round(baseline, 2), severity, recommendations[metric])


def report_markdown(alerts: list[Alert]) -> str:
    if not alerts:
        return "# Product Metrics Alerts\n\nNo anomalies detected.\n"
    lines = ["# Product Metrics Alerts", ""]
    for alert in alerts:
        lines.append(f"## {alert.date}: {alert.metric}")
        lines.append(f"- Severity: {alert.severity}")
        lines.append(f"- Value: {alert.value}")
        lines.append(f"- Baseline: {alert.baseline}")
        lines.append(f"- Recommendation: {alert.recommendation}")
        lines.append("")
    return "\n".join(lines).strip() + "\n"


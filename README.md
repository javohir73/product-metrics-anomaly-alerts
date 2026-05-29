# Product Metrics Anomaly Alerts

Entry-level analytics automation project for monitoring AI product launches.

## What it does

- Reads daily product metrics from CSV.
- Calculates rolling baselines.
- Flags adoption, latency, and error-rate anomalies.
- Writes concise action notes for product and engineering teams.

## Quick start

```bash
python3 -m src.cli data/sample_metrics.csv
```

## Why it matters

AI product teams need to know when a feature launch changes user behavior or reliability. This project shows product sense, automation, and practical Python.

## Tests

```bash
PYTHONPATH=. pytest -q
```


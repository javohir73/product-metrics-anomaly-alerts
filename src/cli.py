from __future__ import annotations

import argparse

from .anomaly import detect_anomalies, load_metrics, report_markdown


def main() -> None:
    parser = argparse.ArgumentParser(description="Detect anomalies in AI product metrics.")
    parser.add_argument("csv_path")
    args = parser.parse_args()
    print(report_markdown(detect_anomalies(load_metrics(args.csv_path))))


if __name__ == "__main__":
    main()


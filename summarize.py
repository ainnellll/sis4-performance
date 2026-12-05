"""
summarize.py - reads the Locust CSV files in results/ and prints the results table.

Usage: python summarize.py
Reads results/users_<N>_stats.csv (the "Aggregated" row), writes results/summary.md.
Percentiles are taken straight from Locust. They are NOT averaged across runs.
"""
import csv
import re
from pathlib import Path

RESULTS = Path("results")


def read_level(path: Path):
    users = int(re.search(r"users_(\d+)_stats\.csv$", path.name).group(1))
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["Name"] == "Aggregated":
                requests = int(row["Request Count"])
                failures = int(row["Failure Count"])
                return {
                    "users": users,
                    "rps": float(row["Requests/s"]),
                    "p50": float(row["50%"]),
                    "p95": float(row["95%"]),
                    "p99": float(row["99%"]),
                    "errors": 100.0 * failures / requests if requests else 0.0,
                    "requests": requests,
                }
    raise SystemExit(f"No 'Aggregated' row in {path}")


def main():
    files = sorted(RESULTS.glob("users_*_stats.csv"),
                   key=lambda p: int(re.search(r"users_(\d+)_", p.name).group(1)))
    if not files:
        raise SystemExit("No results/users_*_stats.csv found. Run run_levels.ps1 first.")

    lines = [
        "| Load level (users) | Throughput (req/s) | p50 (ms) | p95 (ms) | p99 (ms) | Error rate | Requests |",
        "|---|---|---|---|---|---|---|",
    ]
    for path in files:
        r = read_level(path)
        lines.append(
            f"| {r['users']} | {r['rps']:.1f} | {r['p50']:.0f} | {r['p95']:.0f} "
            f"| {r['p99']:.0f} | {r['errors']:.2f}% | {r['requests']} |"
        )
    table = "\n".join(lines)
    print(table)
    (RESULTS / "summary.md").write_text(table + "\n", encoding="utf-8")
    print("\nSaved to results/summary.md")


if __name__ == "__main__":
    main()

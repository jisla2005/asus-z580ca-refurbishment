#!/usr/bin/env python3
"""Summarize the curated ASUS benchmark CSV; no device access or writes."""
import csv
from pathlib import Path
from statistics import mean, median


def main():
    path = Path(__file__).resolve().parents[1] / "data" / "benchmark.csv"
    with path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    baseline = [r for r in rows if r["phase"] == "baseline"]
    final = [r for r in rows if r["phase"] == "final"]
    if len(baseline) != 1 or len(final) != 3:
        raise ValueError("Expected one baseline and three final samples")
    metrics = (
        ("Free/reclaimable RAM", "free_reclaimable_kib", 1024, "MiB"),
        ("Used RAM", "used_ram_kib", 1024, "MiB"),
        ("CPU utilization", "cpu_percent", 1, "%"),
    )
    for label, field, divisor, unit in metrics:
        base = float(baseline[0][field]) / divisor
        values = [float(r[field]) / divisor for r in final]
        avg = mean(values)
        delta = avg - base
        print(label)
        print(f"  Baseline: {base:.2f} {unit}")
        print(f"  Final mean: {avg:.2f} {unit}")
        print(f"  Final median: {median(values):.2f} {unit}")
        print(f"  Final range: {max(values) - min(values):.2f} "
              f"{'percentage points' if unit == '%' else unit}")
        if unit == "%":
            print(f"  Change: {delta:+.2f} percentage points")
        else:
            print(f"  Change: {delta:+.2f} {unit} ({delta / base * 100:+.2f}%)")
    print("All final samples report zero swap used:",
          all(int(row["swap_used_kib"]) == 0 for row in final))
    print("Note: single baseline snapshot; final samples screen-on, not standby.")


if __name__ == "__main__":
    main()

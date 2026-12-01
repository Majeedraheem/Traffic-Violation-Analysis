"""Recreate descriptive checks and charts for the checked-in traffic sample."""
import csv
from collections import Counter
from datetime import datetime
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]


def bar_chart(filename, title, counts):
    """Write a labeled horizontal chart using only the standard library."""
    width = 800
    height = 75 + 40 * len(counts)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
             f'<rect width="{width}" height="{height}" fill="white"/>',
             f'<text x="20" y="33" font-family="sans-serif" font-size="21" fill="#172c3d">{escape(title)}</text>']
    for index, (label, count) in enumerate(counts.items()):
        y = 54 + index * 40
        bar = round(530 * count / max(counts.values()))
        parts.extend([
            f'<text x="20" y="{y + 18}" font-family="sans-serif" font-size="16">{escape(label)}</text>',
            f'<rect x="160" y="{y}" width="{bar}" height="25" fill="#28647e"/>',
            f'<text x="{172 + bar}" y="{y + 18}" font-family="sans-serif" font-size="16">{count:,}</text>',
        ])
    parts.append("</svg>")
    (ROOT / "Images" / filename).write_text("\n".join(parts) + "\n", encoding="utf-8")


def main():
    with (ROOT / "Cleaned_Traffic_Violations_DF_10000.csv").open(
        encoding="utf-8-sig", newline=""
    ) as source:
        records = list(csv.DictReader(source))

    # Count recorded rows. There is no stop ID to establish unique stops.
    outcomes = Counter(row["Violation Type"] for row in records)
    # Stop date describes the event; the separate Year field describes the vehicle.
    dates = [datetime.strptime(row["Date Of Stop"], "%m/%d/%Y").date() for row in records]
    years = Counter(date.year for date in dates)
    assert sum(outcomes.values()) == sum(years.values()) == len(records)
    print(f"{len(records):,} records, {min(dates)} through {max(dates)}")
    for outcome, count in outcomes.most_common():
        print(f"{outcome}: {count:,} ({count / len(records):.1%})")
    print("Records by stop year:", dict(sorted(years.items())))
    # Treat these as separate source flags and check the discrepancy before interpretation.
    for field in ("Accident", "Contributed To Accident"):
        print(field, dict(Counter(row[field] for row in records)))

    bar_chart("verified-outcomes.svg", "Recorded violation outcomes", dict(outcomes.most_common()))
    bar_chart("verified-years.svg", "Records by year of stop", {str(y): n for y, n in sorted(years.items())})


if __name__ == "__main__":
    main()

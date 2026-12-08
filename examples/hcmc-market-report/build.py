"""Build the offline demo using only Python's standard library."""
import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEST = HERE.parents[1] / "docs" / "index.html"


def read(name, dimensions, metrics):
    with (HERE / "data" / name).open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != dimensions + metrics:
            raise ValueError(f"{name}: expected {dimensions + metrics}")
        rows = list(reader)
    seen = set()
    for row in rows:
        key = tuple(row[k] for k in dimensions)
        if key in seen or any(not x for x in key):
            raise ValueError(f"{name}: duplicate or empty dimension: {key}")
        seen.add(key)
        for metric in metrics:
            row[metric] = int(row[metric])
            if row[metric] < 0:
                raise ValueError(f"{name}: negative {metric}")
    if {r[dimensions[0]] for r in rows} != {"2025", "2026"}:
        raise ValueError(f"{name}: both comparison years are required")
    return rows


def build():
    sales = read("sales.csv", ["year", "iso_week", "hotel"], ["reservations", "room_nights", "value_usd"])
    bookers = read("bookers.csv", ["booking_year", "check_in_month", "country", "region"], ["room_nights"])
    data = {"sales": sales, "bookers": bookers}
    payload = json.dumps(data, ensure_ascii=True, separators=(",", ":")).replace("<", r"\u003c")
    template = (HERE / "report.html").read_text(encoding="utf-8")
    assert template.count("__REPORT_DATA__") == 1
    DEST.parent.mkdir(exist_ok=True)
    with DEST.open("w", encoding="utf-8", newline="\n") as output:
        output.write(template.replace("__REPORT_DATA__", payload))
    for label, rows, year in [("Sales", sales, "year"), ("Forward bookings", bookers, "booking_year")]:
        totals = Counter()
        for row in rows:
            totals[row[year]] += row["room_nights"]
        print(label, "room nights:", dict(sorted(totals.items())))


if __name__ == "__main__":
    build()

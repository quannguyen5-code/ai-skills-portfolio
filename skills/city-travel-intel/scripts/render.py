"""Render an evidence ledger into a weekly Markdown brief. Standard library only."""
import argparse
import csv
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlsplit

FIELDS = "id city published event_date status headline fact watch publisher url".split()


def render(ledger, city, end):
    start = end - timedelta(days=6)
    entries = []
    seen = set()
    with ledger.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != FIELDS:
            raise ValueError("Use the column layout in assets/signals.csv")
        for row in reader:
            if None in row or any(not value or not value.strip() for value in row.values()):
                raise ValueError(f"Missing or extra field at line {reader.line_num}")
            published = date.fromisoformat(row["published"])
            date.fromisoformat(row["event_date"])
            source = urlsplit(row["url"])
            if source.scheme not in {"https", "http"} or not source.hostname:
                raise ValueError(f"Missing source URL for {row['id']}")
            if row["status"] not in {"reported", "scheduled"}:
                raise ValueError(f"Unexpected status for {row['id']}")
            key = (row["city"].strip().casefold(), row["id"])
            if key in seen:
                raise ValueError(f"Repeated entry {key}")
            seen.add(key)
            if key[0] == city.strip().casefold() and start <= published <= end:
                entries.append(row)

    lines = [f"# {city} travel brief", "", f"Publication window: {start} to {end}.", ""]
    for entry in sorted(entries, key=lambda x: (x["event_date"], x["id"])):
        lines.extend([
            f"## {entry['headline']}", "",
            f"{entry['event_date']} · {entry['status'].capitalize()}", "",
            entry["fact"], "",
            f"**What to check.** {entry['watch']}", "",
            f"[{entry['publisher']}]({entry['url']}) · published {entry['published']}", "",
        ])
    if not entries:
        lines.append("No verified updates in the supplied ledger for this city and publication window.")
    return "\n".join(lines).rstrip() + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    parser.add_argument("--city", required=True)
    parser.add_argument("--week-ending", type=date.fromisoformat, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = render(args.ledger, args.city, args.week_ending)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="\n") as output:
        output.write(result)

"""Generate deterministic fictional inputs for the public portfolio example."""
import csv
import random
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
HOTELS = ["Sample Lotus", "Sample Tamarind", "Sample Lantern", "Sample Indigo",
          "Sample Terrace", "Sample Garden", "Sample Orchid", "Sample Willow"]
MARKETS = [("Vietnam", "Asia"), ("Japan", "Asia"), ("Australia", "Oceania"),
           ("France", "Europe"), ("Canada", "North America"), ("Brazil", "South America")]


def generate():
    rng = random.Random(4917)
    DATA.mkdir(exist_ok=True)
    with (DATA / "sales.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["year", "iso_week", "hotel", "reservations", "room_nights", "value_usd"])
        for year in (2025, 2026):
            for week in range(40, 50):
                for i, hotel in enumerate(HOTELS):
                    base = 30 + 6 * i + week - 40
                    volume = base + rng.randint(-8, 8) + ((i % 3 - 1) * 12 if year == 2026 else 0)
                    nights = volume * 2 + rng.randint(0, volume)
                    writer.writerow([year, week, hotel, volume, nights, nights * (51 + 7 * i)])
    with (DATA / "bookers.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["booking_year", "check_in_month", "country", "region", "room_nights"])
        for year in (2025, 2026):
            for i, (country, region) in enumerate(MARKETS):
                for slot in range(8):
                    month = (11 + slot) % 12 + 1
                    year_month = f"{year + int(slot > 0)}-{month:02d}"
                    count = rng.randint(25, 80) + 20 * (6 - i) + (8 - slot) * 5
                    if year == 2025 and country == "Brazil":
                        count = 0
                    writer.writerow([year, year_month, country, region, count])


if __name__ == "__main__":
    generate()

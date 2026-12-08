---
name: city-travel-intel
description: Prepare a weekly city travel brief from dated public sources. Use for events, transport changes and travel advisories that could influence when or where visitors stay.
---

# City travel intel

Write for someone planning lodging availability in the requested city. Give them the dates and places worth checking, the public evidence, and a specific question to investigate.

1. Establish the city and week ending date in the city's local time. Use the seven days ending on that date for new announcements or updates. A future event can belong in this issue if a source published a relevant update during the week. If the user requests several cities, prepare one issue per city.
2. Start with the national tourism authority and the city's tourism or transport agencies. For a flight or service change, find the airline, airport or operator announcement. Search in the local language as well as English. Check regional or international news when a specific route, event or policy connects it to this city. Open the source and check dates; a search snippet alone is insufficient.
3. Record one row per distinct development in a working copy of [the blank ledger](assets/signals.csv). Use the strongest primary source. Keep a stable ID when syndicated stories repeat a claim. If a schedule changes, update the entry from the newer source. Distinguish a scheduled event from a reported occurrence. For a date range use the first affected day in the date field and give the full range in the fact.
4. In the fact field, paraphrase only what the source supports. In the watch field, explain what a lodging analyst might check, such as nearby weekend availability. Report passenger counts, fares, room nights or occupancy only with evidence for that measure. When sources disagree, describe the uncertainty or omit the claim. If a source cannot be accessed, note the coverage gap in the handoff.
5. Render with Python 3.9+ using the script inside this installed skill folder. Paths below are relative to that folder; the ledger and output may live anywhere. The renderer selects by city and publication week, checks fields and orders results by event date.

```sh
python scripts/render.py examples/da-nang.csv --city "Da Nang" --week-ending 2025-06-29 --output brief.md
```

Read the brief once against its source links. Deliver the dated brief and mention any important gaps. A week with no verified updates can have an empty issue. Rendering is offline; research for a new issue requires public web access.

## Working ledger
Use ISO dates. The publication date is when the linked source published the relevant information; the event date is the local date affected. Status is either `scheduled` or `reported`. Keep ongoing working ledgers outside this skill folder so reinstalling it preserves your research. The bundled example is a historical issue.

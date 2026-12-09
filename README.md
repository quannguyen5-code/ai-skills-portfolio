# AI skills portfolio

I build reusable AI workflows for commercial reporting. Each example includes the instructions an agent follows, the inputs it needs, and a result you can inspect.

## Reinstall on a new laptop

1. Install Codex, Git, and Python 3.9 or later. Clone the full portfolio so the HCMC skill can find its builder and sample data:

   ```sh
   git clone https://github.com/quannguyen5-code/ai-skills-portfolio.git
   ```

2. Open the cloned `ai-skills-portfolio` folder in Codex and paste this request:

   > Install both local skill folders, `skills/hcmc-market-report` and `skills/city-travel-intel`, as personal Codex skills. Include all files in each folder.

3. In a new chat opened in that same folder, try each skill:

   - **HCMC Market Report:** “Use `$hcmc-market-report` to rebuild the sample dashboard.” Open `docs/index.html`; the sample should show **10,640** sales room nights for 2026.
   - **City Travel Intel:** “Use `$city-travel-intel` to render the bundled Da Nang example for the week ending 2025-06-29 into `brief.md`.” It should contain two sourced entries.

Both sample runs work offline with Python’s standard library. Researching a fresh travel brief requires web access.

## HCMC Market Report

**[Open the interactive sample report](https://quannguyen5-code.github.io/ai-skills-portfolio/)** · [Read the agent skill](skills/hcmc-market-report/SKILL.md) · [Inspect the sample data](examples/hcmc-market-report/data)

**The problem.** A weekly hotel report needs to answer two different questions: how did the portfolio perform this quarter, and how are forward bookings changing by source market? Mixing the two populations would give a misleading year-over-year comparison.

**My approach.** I designed a four-tab reporting workflow, defined the comparison rules, and used an AI coding agent to implement and refine the dashboard. The agent skill captures those decisions for the next refresh. A deterministic Python builder performs the calculations and produces an offline report. Running the demo requires neither an AI account nor an API key.

**Try it.** Start in Sales Statistics for the weekly comparison, then open Movers and change **Rank by** to see which fictional properties contributed most to the change. Hotels gives the property-level detail. In Booker Insights, turn off **Show absolute values** to compare growth and market share. A market with bookings this year and zero last year shows **New**.

**Data and scope.** This independently implemented portfolio edition uses generated figures and fictional properties throughout. HCMC is the setting. The sample is not evidence about real hotels or citywide demand. Sales and forward bookings come from different sample datasets and should be reconciled separately.

### Reproduce the report

From the repository root, using Python 3.9 or later:

```sh
python examples/hcmc-market-report/generate.py
python examples/hcmc-market-report/build.py
```

Open [docs/index.html](docs/index.html) in a browser or download it for offline use. The generator uses a fixed seed. The builder checks the input columns, unique keys, comparison years and nonnegative metrics, then prints room-night totals. In the supplied fixture, sales room nights are **10,640 vs 11,001** and forward-booking room nights are **6,942 vs 6,143** (2026 vs 2025).

The skill is in [skills/hcmc-market-report](skills/hcmc-market-report). An example request is “Refresh the HCMC sample market report, verify both cohorts against the CSV files, and give me the offline HTML.”

## City Travel Intel

[Read the historical Da Nang brief](skills/city-travel-intel/examples/da-nang-brief.md) · [Open the portable skill](skills/city-travel-intel/SKILL.md)

A city announcement can tell you when visitors might travel. Establishing what happened to hotel demand takes different evidence. This workflow keeps each sourced fact beside a separate question for a lodging analyst to investigate. The example uses a dated public tourism bulletin and shows both a completed event and an upcoming date as they were known during that week.

To try a fresh issue, ask: “Use city-travel-intel to prepare this week’s Da Nang brief from public sources.”

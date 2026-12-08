---
name: hcmc-market-report
description: Refresh and verify the synthetic HCMC hotel market portfolio demo from its sales and forward-booking CSV inputs.
---

# HCMC market report

Work from the portfolio repository root. Read the two CSVs in `examples/hcmc-market-report/data/`. This is a public demo: retain fictional inputs and the visible synthetic-data label.

1. Use the supplied sample files unless the user requests regenerating the fixture. The fixed-seed generator is `python examples/hcmc-market-report/generate.py`.
2. Run `python examples/hcmc-market-report/build.py`. Surface schema or key errors before delivering the result. The output is `docs/index.html`.
3. Keep the four views in order: Sales Statistics, Movers, Hotels, Booker Insights. Sales rows use ISO week and hotel; compare the same weeks across years. Rank movers by the signed change in the selected metric. For Booker Insights, align the same check-in month across booking cohorts, including the January rollover.
4. Check this year's and last year's room nights separately against each input. For the heatmap, calculate change from summed nights; for market share, divide each country's nights by the corresponding year's total. A positive current value with a zero base reads “New”; zero in both years reads “—”. The three share columns remain visible when absolute values are hidden.
5. Open the result in a browser. Try changing the Movers selector and toggling absolute values off and on. Report the output path and reconciled totals. Publish only when requested.

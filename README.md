# Revenue Signals

**Hara Bhuvan Choula · Independent revenue analytics case study**

[Open the dashboard source](index.html). For a local preview, open `index.html` in a browser; no application server or credentials are required. On GitHub Pages, publish the repository's root.

The exercise mirrors an analyst's dashboard maintenance and QA work. It uses historical e-commerce data, not WatchGuard data, and does not claim marketing attribution, CRM experience, or access to employer systems.

## Reproduce

1. Set up Python 3.10+ and install pinned dependencies: `python -m pip install -r requirements.txt`.
2. Run `python analyze.py` to fetch the public workbook from UCI. Or pass your locally downloaded workbook: `python analyze.py "/path/to/Online Retail.xlsx"`.
3. Run `python -m unittest -v`. The output is `metrics.js`, with country-group/month aggregates only. The original workbook is never copied into this repository.
4. Open `index.html`. The three dropdowns change the month range and market for every KPI and the trend.

## Checks and reporting decisions

- Monthly grouping: United Kingdom, Outside UK, and Unspecified; date coverage ends on 9 December 2011.
- Positive quantity and unit price on non-cancelled invoices count as gross sales. Negative-quantity lines with positive unit price count as credits and are not double-counted. Remaining rows are excluded.
- Revenue reporting keeps legitimate lines without a customer ID; no repeat-buyer or customer-level KPI is calculated from this mixed data.
- Row counts, controls and monetary reconciliation are recorded in `quality.sql` and `test_report.py`. This is a reporting definition, not an accounting statement. The workbook includes fees and adjustments, and no deduplication is done without a reliable line identifier.

## Source and attribution

Chen, Daqing (2015). *Online Retail*. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33. Original data are licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: categorised and aggregated source transaction lines into time and market buckets, calculated sales and credit metrics, audited row counts. No raw customer IDs are redistributed.

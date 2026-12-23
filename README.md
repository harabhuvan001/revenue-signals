# Revenue Signals

**Hara Bhuvan Choula · Independent analytics portfolio**

[Open the live portfolio](https://harabhuvan001.github.io/revenue-signals/)

| Case | What it shows | Data |
| --- | --- | --- |
| [December GTM investigation](https://harabhuvan001.github.io/revenue-signals/scenario.html) | Investigate a partner-pipeline discrepancy across source and CRM, then recommend a fix. | Clearly labeled simulated B2B scenario; not WatchGuard data. |
| [Ireland Retail Pulse](https://harabhuvan001.github.io/revenue-signals/market-pulse.html) | Compare monthly and annual changes by sector, and separate nominal value from volume before changing a forecast. | Recent official CSO data; October 2026 provisional. |
| [Transaction dashboard](https://harabhuvan001.github.io/revenue-signals/) | Filter retail sales and credits, check the reconciliation and document data issues. | Historical UCI Online Retail transaction sample, 2010–11. |

## Run the case studies locally

Open `index.html` in a browser. The dashboards and scenario don't require a backend or a login. Google Material Symbols may use the Google Fonts CDN; control text remains available if icons can't load. See the [official variable font guide](https://developers.google.com/fonts/docs/material_symbols) for the Outlined, Rounded and Sharp families and FILL, wght, GRAD and opsz axes.

Run `sqlite3 :memory: < scenario-reconciliation.sql` to reproduce the synthetic GTM audit (121 input events, 15 duplicates, 6 quarantined, 44 matching CRM, 56 missing).

## Reproduce the historical transaction analysis

1. Set up Python 3.10+ and install dependencies: `python -m pip install -r requirements.txt`.
2. Run `python analyze.py` to fetch the public workbook from UCI. Or pass your locally downloaded workbook: `python analyze.py "/path/to/Online Retail.xlsx"`.
3. Run `python -m unittest -v`. The output is `metrics.js`, with country-group/month aggregates only. The original workbook is never copied into this repository.
4. Open `index.html` and change the month range or market.

### KPI and quality rules

- Group by calendar month and UK / Outside UK / Unspecified. The data stop on 9 December 2011.
- Positive quantity and unit price on non-cancelled invoices count as gross sales. Negative-quantity lines with positive unit price count as credits once. Other rows are excluded.
- Revenue reporting keeps legitimate lines without a customer ID; no repeat-buyer KPI is inferred.
- `quality.sql` and `test_report.py` cover row counts, controls and monetary reconciliation. These are reporting definitions, not an accounting statement. The workbook includes fees and adjustments; no deduplication is done without a reliable line identifier.

## Sources

- Chen, Daqing (2015). *Online Retail*. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33. Original data are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The dashboard groups the original lines and calculates sales, credits and quality metrics; no raw customer IDs are redistributed.
- Central Statistics Office, Ireland: [Retail Sales Index October 2026 (Provisional) and September 2026 (Final)](https://www.cso.ie/en/releasesandpublications/ep/p-rsi/retailsalesindexoctober2026provisionalandseptember2026final/), 27 November 2026, Tables 1–2. Selected seasonally adjusted series are transcribed in the Ireland Retail Pulse page. These are domestic retail statistics, not a SaaS pipeline benchmark.

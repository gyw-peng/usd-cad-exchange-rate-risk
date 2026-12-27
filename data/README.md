# Data

## Source
- **Provider:** Bank of Canada
- **Tool:** Daily exchange rates: Lookup tool (https://www.bankofcanada.ca/rates/exchange/daily-exchange-rates-lookup/)
- **Series:** FXUSDCAD (USD/CAD)
- **Downloaded:** November 2026
- **Terms of use:** https://www.bankofcanada.ca/terms/

## What the number means
Each value is the daily average exchange rate of the US dollar in Canadian dollars: CAD per 1 USD (for example, 1.4369 means US$1 = CA$1.4369). It is published once per business day.

## Raw file
`raw/FXUSDCAD-sd-2016-12-30-ed-2026-11-23.csv`
- Unedited, exactly as downloaded.
- Lines 1 to 8 are metadata; column headers are on line 9; data starts on line 10.
- 2,467 observations, 2017-01-03 to 2026-11-23.
- Range: 1.2040 to 1.4603.

## Known limitations
- No rates for weekends or Canadian holidays, so documents dated on those days need a convention (handled in the analysis).
- Daily averages, not end-of-day or transaction rates.

## Processed files
Cleaned and derived files are saved in `processed/` by the analysis notebook.

### usd_cad_daily_features.csv
Created by `notebooks/02_rate_behaviour.ipynb` from `usd_cad_daily_clean.csv`.
- Columns: `date`, `usd_cad` (CAD per 1 USD), `daily_change` (change from the previous day, 0.01 = 1%) and `vol_21d` (21-day rolling volatility of `daily_change`).
- 2,467 rows, from 2017-01-03 to 2026-11-23.
- Empty values: 1 in `daily_change` (the first day) and 21 in `vol_21d` (needs 21 days of changes). They were not filled.

### usd_cad_calendar.csv
Created by `notebooks/03_conversion_rule.ipynb`.
- One row for every calendar day from 2017-01-03 to 2026-11-23 (3,612 rows).
- `usd_cad` on weekends and holidays is the most recent published rate before that da.
- No rates exist before 2017-01-03 or after 2026-11-23.
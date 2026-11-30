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
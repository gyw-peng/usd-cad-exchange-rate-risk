# USD/CAD Exchange Rate Risk Analysis

## Question
When a business bills in US dollars and reports in Canadian dollars, the CAD value of an invoice depends on which day's exchange rate is used. How much does that choice matter for an invoice, a later credit note, or a payment made on different dates, and how does the effect change in calm and volatile periods?

## Approach
1. Clean and validate public Bank of Canada daily USD/CAD rates.
2. Measure daily changes and rolling volatility.
3. Generate a synthetic (invented) set of USD invoices and credit notes with realistic delays. No real client or company data is used.
4. Convert each document under different date conventions (invoice date, credit note date, payment date) and measure the CAD difference.
5. Summarize results by delay length and by market conditions, and present them in a dashboard.

## Status: work in progress
- [x] Set up repository, environment and requirements
- [x] Download raw Bank of Canada USD/CAD daily rates and document the source
- [x] Load, inspect, clean and validate the data (2,467 rows, no duplicates or missing values)
- [x] Save cleaned daily rates to `data/processed/`
- [ ] Daily percentage changes and rolling volatility
- [ ] Handle weekends and holidays (use the last published rate)
- [ ] Generate synthetic invoice and credit note dataset
- [ ] Compare CAD values under each conversion-date convention
- [ ] Charts and findings
- [ ] Dashboard (Power BI/Tableau)
- [ ] Final write-up with limitations
- [ ] Possible extension: Monte Carlo simulation of future exchange-rate paths and Value at Risk

## Data
Bank of Canada, series FXUSDCAD (CAD per 1 USD), daily, 2017-01-03 to 2026-11-23. See `data/README.md` for the source, terms and limitations.

## Tools
Python, pandas

## Repository layout
- `data/raw/`: original Bank of Canada file, unedited
- `data/processed/`: cleaned data
- `notebooks/01_analysis.ipynb`: loading, inspecting and cleaning the data
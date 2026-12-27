# USD/CAD Exchange Rate Risk Analysis

## Question
When a business bills in US dollars and reports in Canadian dollars, the CAD value of an invoice depends on which day's exchange rate is used. How much does that choice matter for an invoice, a later credit note, or a payment made on different dates, and how does the effect change in calm and volatile periods?

## Approach
1. Clean and validate public Bank of Canada daily USD/CAD rates.
2. Measure daily changes and rolling volatility.
3. Define a conversion rule for weekends and holidays, and three date conventions.
4. Generate a synthetic (invented) set of USD invoices and credit notes with realistic delays. No real client or company data is used.
5. Convert each document under the three conventions and measure the CAD difference.
6. Summarize results by delay length and by market conditions, and present them in a dashboard.

## Conversion rule
Each amount is converted at the Bank of Canada rate for a chosen date. If no rate was published that day (a weekend or holiday), the most recent earlier published rate is used. Only past rates are used, because a later rate was not yet known on that date.

Three conventions decide which date is used:
- **Convention A:** the invoice date
- **Convention B:** the credit note date
- **Convention C:** the payment date

Rates exist only from 2017-01-03 to 2026-11-23, so every invented date stays inside that range. The rule was tested on a Saturday, a Sunday, Christmas Day, Boxing Day and Canada Day, and each returned the last published rate.

## Roadmap
- [x] **Data foundation:** Bank of Canada daily USD/CAD rates (2017 to 2026) sourced, documented, cleaned and validated
- [x] **Rate behaviour:** daily changes, rolling volatility and the largest historical moves
- [x] **Conversion framework:** rule for weekends and holidays, and three date conventions defined (invoice date, credit note date, payment date)
- [ ] **Synthetic dataset:** invented USD invoices and credit notes with realistic delays
- [ ] **Core analysis:** CAD difference between conventions, by delay length and by calm vs. volatile periods
- [ ] **Findings:** charts and written conclusions in the notebook
- [ ] **Dashboard:** interactive summary of the results (Power BI or Tableau)
- [ ] **Write-up:** README with findings, method and limitations
- [ ] **Extension:** Monte Carlo simulation of future exchange-rate paths and Value at Risk

## Data
Bank of Canada, series FXUSDCAD (CAD per 1 USD), daily, 2017-01-03 to 2026-11-23. See `data/README.md` for the source, terms, limitations and a description of each file.

## Tools
Python, pandas

## Repository layout
- `data/raw/`: original Bank of Canada file, unedited
- `data/processed/`: cleaned and derived rate files (clean, features, calendar)
- `data/README.md`: source, terms, limitations and file descriptions
- `notebooks/01_analysis.ipynb`: loading, inspecting and cleaning the data
- `notebooks/02_rate_behaviour.ipynb`: daily changes, rolling volatility, largest moves, monthly checks
- `notebooks/03_conversion_rule.ipynb`: weekend and holiday rule, tested on selected dates
# USD/CAD Exchange Rate Risk Analysis

## Question
When a business bills in US dollars and reports in Canadian dollars, the CAD value of an invoice depends on which day's exchange rate is used. How much does that choice matter for an invoice, a later credit note, or a payment made on different dates, and how does the effect change in calm and volatile periods?

"Risk" here means exposure: how sensitive the recorded CAD value of a USD document is to the choice of conversion date. This is a sensitivity analysis on historical rates. It does not forecast rates or estimate losses.

## Findings
Based on 2,000 invented USD invoices and 240 invented credit notes, converted at Bank of Canada rates from 2017 to 2026. The results show how sensitive the CAD value is to the date chosen under the stated assumptions. They are not findings about any real business.

**A longer delay means a bigger gap.** Converting at the payment date's rate instead of the invoice date's changes an invoice's CAD value by 1.57% on average at 30-day terms, 1.87% at 60 days and 2.12% at 90 days.

![Average gap by payment terms](charts/gap_by_terms.png)

**Volatile markets add a little.** At every delay, the gap is slightly larger when the invoice date falls in the most volatile quarter of days than in the calmest quarter: 1.62% against 1.53% at 30 days, 1.97% against 1.79% at 60 days, 2.21% against 1.96% at 90 days. The delay matters more than the market condition.

![Average gap by payment terms and market condition](charts/gap_by_terms_and_regime.png)

**Gaps largely cancel in total, but not individually.** The average gap across all invoices is +0.09% and 52% are positive. The typical size of one gap, ignoring direction, is 1.76% of the invoice value, and individual gaps range from -7.85% to +10.83%.

![Distribution of gaps](charts/gap_distribution.png)

**Credit notes show a similar pattern.** The gap between the credit note date's rate and the invoice date's rate averages 1.04% for credit notes dated within 30 days of the invoice, 1.93% for 31 to 60 days and 2.05% for 61 to 90 days. With only 240 credit notes (49, 96 and 95 per group), these figures are less certain than the invoice results.

![Credit note gap by delay](charts/credit_gap_by_delay.png)

## Dashboard
A one-page Power BI dashboard summarises the results. The file is `dashboard/dashboard.pbix` and needs Power BI Desktop on Windows. All data in it is invented.

![Power BI dashboard](dashboard/dashboard.png)

## Method
1. Clean and validate public Bank of Canada daily USD/CAD rates.
2. Measure daily changes and 21-day rolling volatility.
3. Generate invented USD invoices and credit notes with a fixed random seed.
4. Convert each document under three date conventions and measure the CAD difference.
5. Summarize the differences by delay length and by market condition.

### Conversion rule
Each amount is converted at the Bank of Canada rate for a chosen date. If no rate was published that day (weekend or holiday), the most recent earlier published rate is used. Only past rates are used, because a later rate was not yet known.

- **Convention A:** the invoice date's rate
- **Convention B:** the credit note date's rate
- **Convention C:** the payment date's rate

For invoices, the gap compares C with A. For credit notes, it compares B with A. A positive gap means the later date's rate gives more CAD. Rates exist only from 2017-01-03 to 2026-11-23, so all invented dates stay inside that range.

### Market condition
"Volatile" means the invoice date's 21-day volatility is in the top quarter of all days, and "calm" means the bottom quarter.

### Synthetic data
All invoices and credit notes are invented by `src/make_invoices.py` with a fixed seed, so the same files are produced every run. No real client or company data is used. The assumptions are listed in `data/README.md`.

## Checks
- The weekend and holiday rule was tested on a Saturday, a Sunday, Christmas Day, Boxing Day and Canada Day.
- One invoice conversion (INV-0101) was recalculated by hand from the rate file and matched.
- Running `src/make_invoices.py` again with the same seed produces identical files.

## Limitations
- The invoices, delays, amounts and credit note rates are invented assumptions. Different assumptions would give different sizes.
- Market condition is based on volatility on the invoice date only, not on how rates moved during the delay.
- The difference between calm and volatile periods is small and has not been tested for statistical significance.
- One currency pair (USD/CAD) and one direction (USD documents converted to CAD).
- The gap is a difference in recorded CAD value between two conventions. It is not a profit or loss, and the project does not claim any savings.

## How to reproduce
    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python src/make_invoices.py

Then run notebooks 04 and 05 in order. Notebooks 01 to 03 rebuild the processed rate files from the raw file; the processed files are already included.

## Roadmap
- [x] **Data foundation:** Bank of Canada daily USD/CAD rates (2017 to 2026) sourced, documented, cleaned and validated
- [x] **Rate behaviour:** daily changes, rolling volatility and the largest historical moves
- [x] **Conversion framework:** rule for weekends and holidays, and three date conventions defined
- [x] **Synthetic dataset:** invented USD invoices and credit notes with realistic delays
- [x] **Core analysis:** CAD difference between conventions, by delay length and by calm vs. volatile periods
- [x] **Findings:** charts and written conclusions
- [x] **Dashboard:** one-page summary of the results (Power BI)
- [x] **Write-up:** README with method, findings and limitations
- [ ] **Extension:** Monte Carlo simulation of future exchange-rate paths and Value at Risk

## Tools
Python (pandas, NumPy, matplotlib), Power BI

## Repository layout
- `data/raw/`: original Bank of Canada file, unedited
- `data/processed/`: cleaned and derived rate files (clean, features, calendar)
- `data/synthetic/`: invented invoices and credit notes
- `data/results/`: document-level gaps and summary tables
- `data/README.md`: source, terms, limitations, assumptions and file descriptions
- `src/make_invoices.py`: generates the invented invoices and credit notes
- `notebooks/01_analysis.ipynb`: loading, inspecting and cleaning the rates
- `notebooks/02_rate_behaviour.ipynb`: daily changes, rolling volatility, largest moves, monthly checks
- `notebooks/03_conversion_rule.ipynb`: weekend and holiday rule, tested on selected dates
- `notebooks/04_conversion_gaps.ipynb`: converts documents under the three conventions and summarises the gaps
- `notebooks/05_findings.ipynb`: builds the charts
- `charts/`: saved chart images
- `dashboard/`: Power BI file and screenshot
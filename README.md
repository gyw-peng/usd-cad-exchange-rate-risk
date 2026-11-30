# USD/CAD Exchange Rate Risk Analysis

How much does the CAD value of a USD amount change depending on which day's exchange rate is used, and how does that behave in calm and volatile periods?

**Status:** work in progress. The data is loaded, cleaned and validated. The analysis is next.

**Data:** Bank of Canada daily USD/CAD rates (series FXUSDCAD), 2017-01-03 to 2026-11-23. See `data/README.md` for the source and limitations.

**Tools:** Python, pandas

## Repository layout
- `data/raw/`: original Bank of Canada file, unedited
- `data/processed/`: cleaned daily rates
- `notebooks/01_analysis.ipynb`: loading, inspecting and cleaning the data
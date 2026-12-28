import numpy as np
import pandas as pd

SEED = 42
N_INVOICES = 2000
CREDIT_SHARE = 0.12
FIRST_DATE = "2017-01-03"
LAST_RATE_DATE = "2026-11-23"
MAX_DELAY = 120

rng = np.random.default_rng(SEED)

last_invoice_date = pd.Timestamp(LAST_RATE_DATE) - pd.Timedelta(days=MAX_DELAY)
weekdays = pd.bdate_range(FIRST_DATE, last_invoice_date)
invoice_dates = np.sort(rng.choice(weekdays.to_numpy(), size=N_INVOICES))

invoices = pd.DataFrame({
    "invoice_id": [f"INV-{i:04d}" for i in range(1, N_INVOICES + 1)],
    "invoice_date": pd.to_datetime(invoice_dates),
})

amounts = rng.lognormal(mean=np.log(5000), sigma=0.8, size=N_INVOICES)
invoices["usd_amount"] = np.round(np.clip(amounts, 200, 100000), 2)

terms = rng.choice([30, 60, 90], size=N_INVOICES, p=[0.5, 0.3, 0.2])
slip = rng.integers(0, 16, size=N_INVOICES)
invoices["terms_days"] = terms
invoices["payment_date"] = invoices["invoice_date"] + pd.to_timedelta(terms + slip, unit="D")

n_credit = int(N_INVOICES * CREDIT_SHARE)
chosen = np.sort(rng.choice(N_INVOICES, size=n_credit, replace=False))
credits = invoices.iloc[chosen][["invoice_id", "invoice_date", "usd_amount"]].copy()
credit_delay = rng.integers(10, 91, size=n_credit)
fraction = rng.choice([0.25, 0.5, 1.0], size=n_credit, p=[0.4, 0.4, 0.2])
credits["credit_note_date"] = credits["invoice_date"] + pd.to_timedelta(credit_delay, unit="D")
credits["credit_usd_amount"] = np.round(credits["usd_amount"] * fraction, 2)
credits.insert(0, "credit_note_id", [f"CN-{i:04d}" for i in range(1, n_credit + 1)])
credits = credits[["credit_note_id", "invoice_id", "credit_note_date", "credit_usd_amount"]]

invoices.to_csv("data/synthetic/invoices.csv", index=False)
credits.to_csv("data/synthetic/credit_notes.csv", index=False)

print(invoices.shape, credits.shape)
print(invoices["invoice_date"].min(), invoices["invoice_date"].max())
print(invoices["payment_date"].max(), credits["credit_note_date"].max())
print(invoices["invoice_id"].is_unique, credits["credit_note_id"].is_unique)
print((invoices["payment_date"] - invoices["invoice_date"]).dt.days.agg(["min", "max"]))
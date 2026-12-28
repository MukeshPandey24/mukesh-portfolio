# PhonePe Pulse — Data Visualization & Exploration

An analytics project exploring digital-payment trends in India using PhonePe Pulse-style data (2018–2022). The project is structured for Power BI and Python-based reproducible analysis.

> **Project status:** Documentation, analysis notes, and Power BI measure definitions are included. The Power BI `.pbix` dashboard and raw CSV files are not included in this commit; add them after creating/exporting them locally. Do not present this repository as containing a finished interactive Power BI dashboard until that file and screenshots have been added.

## Objectives
- Explore transaction volume and transaction value over time.
- Compare state-level transaction activity.
- Understand the mix of transaction categories.
- Explore registered-user/device-brand trends.
- Present findings with clear KPIs, charts, and filters.

## Dataset
Six CSV tables supplied for this project:

| File | Grain / purpose | Key fields |
|---|---|---|
| `aggregated_transaction.csv` | State, year, quarter, transaction type | states, year, quarter, trans_type, trans_counts, amount |
| `aggregated_user.csv` | State, year, quarter, device brand | states, year, quarter, brand, user_counts, percentage |
| `map_transaction.csv` | State/district, year, quarter transactions | states, year, quarter, district, trans_counts, amount |
| `map_user.csv` | State/district, year, quarter registered users | states, year, quarter, district, registered_user_counts |
| `top_transaction.csv` | Top-district transaction records | states, year, quarter, district, trans_counts, amount |
| `top_user.csv` | Top-district registered-user records | states, year, quarter, district, registered_user_counts |

Place the six files in `data/raw/` before running the Python analysis script. These datasets cover 2018–2022 and quarterly periods.

## Repository layout
```text
phonepe-pulse/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   └── raw/                 # Add the six source CSV files here
├── analysis/
│   └── findings.md
├── powerbi/
│   └── measures.dax
├── python/
│   └── analyze_phonepe.py
└── docs/
    └── data_dictionary.md
```

## Power BI dashboard plan
Create a report with the following pages:

1. **Overview:** transaction count, transaction value, state count, year/quarter slicers.
2. **Geographical analysis:** filled map by state; bubble/shape map for transaction count or value.
3. **Transaction analysis:** transaction type mix, yearly and quarterly trends.
4. **User & device analysis:** device-brand distribution and registered-user trends.
5. **District analysis:** top districts by transaction count/value and registered-user records.

Recommended slicers: Year, Quarter, State, Transaction Type, Device Brand, and (where applicable) District. Add at least 10 selectable views using slicers, visual-level filters, and field parameters rather than adding redundant dropdowns.

## Setup
1. Copy the six CSV files into `data/raw/` (use the exact filenames listed above).
2. Install Python 3.10+.
3. Install dependencies: `pip install -r requirements.txt`.
4. Run: `python python/analyze_phonepe.py`.
5. In Power BI Desktop, import the six CSV files and create the measures in `powerbi/measures.dax`.
6. Save the report as `powerbi/PhonePe_Pulse_Dashboard.pbix` and add screenshots to `docs/screenshots/`.

## Initial findings from the supplied data
The initial exploratory aggregation indicated:
- 2022 had the largest annual transaction count among 2018–2022.
- Maharashtra had the highest summed transaction count in the supplied top-transaction table.
- Telangana had the highest summed transaction amount in that table.
- Merchant payments had the largest total transaction count by category; peer-to-peer payments had the largest total transaction amount.
- Xiaomi had the largest summed device-brand user-count records.

**Interpretation caution:** user and device counts are repeated across quarterly/yearly records. Their sums are record totals, not necessarily unique users. Transaction amount is payment value, not PhonePe revenue. Recalculate measures at the correct filter grain in the final dashboard.

## Limitations
- These are historical records through 2022, not live payment data.
- The source tables have different grains; avoid blindly joining them, as this can multiply rows.
- A registered-user record count is not the same as monthly active users.
- No app-open/engagement field is present in the six supplied tables, so app opens or active engagement cannot be calculated from them.

## Author
Add your name, course, institution, and academic year here before submission.

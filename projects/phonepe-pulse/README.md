# PhonePe Pulse — Data Visualization & Exploration

An analytics project exploring digital-payment trends in India using PhonePe Pulse-style data (2018–2022). The repository contains project documentation, starter analysis code, DAX measures, a dashboard build guide, and a static dashboard preview.

> **Project status:** A static HTML dashboard preview is available at [dashboard/preview.html](dashboard/preview.html). This is not a finished interactive Power BI report. The six raw CSV files and the Power BI `.pbix` file still need to be added before claiming the full project is complete.

## Objectives
- Explore transaction volume and transaction value over time.
- Compare state-level transaction activity.
- Understand the mix of transaction categories.
- Explore registered-user/device-brand trends.
- Present findings with clear KPIs, charts, and filters.

## Dataset
Six supplied CSV tables:
- `aggregated_transaction.csv`: state/year/quarter/transaction type
- `aggregated_user.csv`: state/year/quarter/device brand
- `map_transaction.csv`: state/district/year/quarter transaction data
- `map_user.csv`: state/district/year/quarter registered-user data
- `top_transaction.csv`: top-district transaction records
- `top_user.csv`: top-district registered-user records

Place the files in `data/raw/` using the exact filenames above. The supplied data covers 2018–2022.

## Repository layout
```text
phonepe-pulse/
├── README.md
├── analysis/findings.md
├── dashboard/preview.html
├── docs/
│   ├── data_dictionary.md
│   └── dashboard-build-guide.md
├── powerbi/measures.dax
├── python/analyze_phonepe.py
├── requirements.txt
└── data/raw/                 # Add the six source CSV files here
```

## Dashboard preview
Open [PhonePe Pulse Dashboard Preview](dashboard/preview.html). It shows selected summary figures and state comparisons from the earlier exploratory calculations. It is a static preview, not a live-connected or slicer-driven dashboard.

## Build the full Power BI report
1. Put the six CSV files in `data/raw/`.
2. Install Python 3.10+ and run `pip install -r requirements.txt`.
3. Run `python python/analyze_phonepe.py` to reproduce the Python summaries and chart.
4. Open Power BI Desktop and import the six CSV tables.
5. Follow [the dashboard build guide](docs/dashboard-build-guide.md) and use the starter measures in `powerbi/measures.dax`.
6. Save the finished report as `powerbi/PhonePe_Pulse_Dashboard.pbix` and add screenshots under `docs/screenshots/`.

## Initial findings
- Annual transaction count rose from about 1.08B in 2018 to 39.30B in 2022.
- Maharashtra had the highest summed transaction count in the supplied top-transaction table.
- Telangana had the highest summed transaction amount in that table.
- Merchant payments had the largest total transaction count by category; peer-to-peer payments had the largest total transaction amount.
- Xiaomi had the largest summed device-brand user-count records.

## Important interpretation notes
- Registered-user and device-brand counts are repeated across quarterly/yearly records. Their sums are record totals, not unique people.
- Transaction amount is payment value, not PhonePe revenue. Confirm source amount units before external publication.
- The six source tables have different grains; do not join them blindly, as this can multiply rows.
- No app-open or engagement field is present, so app opens and active engagement cannot be calculated from these files.
- The dataset is historical (2018–2022), not live.

## Author
Add your name, course, institution, and academic year before academic submission.

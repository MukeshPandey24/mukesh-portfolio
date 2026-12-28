# PhonePe Pulse — Data Visualization & Exploration

An analytics project exploring digital-payment trends in India using PhonePe Pulse-style data (2018–2022). The repository contains project documentation, starter analysis code, DAX measures, a dashboard build guide, and an interactive browser-based summary dashboard.

> **Project status:** The interactive HTML summary dashboard is available at [dashboard/index.html](dashboard/index.html). It has working year, metric, and state selectors. It uses pre-calculated summary figures and is not connected to the six raw CSVs. The Power BI `.pbix` report and raw CSVs are still outstanding; do not describe this repository as a completed Power BI deliverable until those are added.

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

## Dashboard
- **[Open the interactive dashboard](dashboard/index.html)** — browser-based summary with year, metric, and state selectors.
- [Open the Power BI build guide](docs/dashboard-build-guide.md) for the full multi-page report design.

The browser dashboard is an interactive summary, not a CSV-connected BI model. Its annual trend and state ranking are based on previously calculated aggregate figures. State ranking is cumulative and does not respond to the year selector.

## Repository layout
```text
phonepe-pulse/
├── README.md
├── analysis/findings.md
├── dashboard/
│   ├── index.html
│   └── preview.html
├── docs/
│   ├── data_dictionary.md
│   └── dashboard-build-guide.md
├── powerbi/measures.dax
├── python/analyze_phonepe.py
├── requirements.txt
└── data/raw/                 # Add the six source CSV files here
```

## Build the full Power BI report
1. Put the six CSV files in `data/raw/`.
2. Install Python 3.10+ and run `pip install -r requirements.txt`.
3. Run `python python/analyze_phonepe.py` to reproduce the Python summaries and chart.
4. Install [Power BI Desktop from Microsoft](https://www.microsoft.com/en-in/download/details.aspx?id=58494).
5. Import the six CSV tables into Power BI Desktop.
6. Follow [the dashboard build guide](docs/dashboard-build-guide.md) and use the starter measures in `powerbi/measures.dax`.
7. Save the finished report as `powerbi/PhonePe_Pulse_Dashboard.pbix` and add screenshots under `docs/screenshots/`.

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

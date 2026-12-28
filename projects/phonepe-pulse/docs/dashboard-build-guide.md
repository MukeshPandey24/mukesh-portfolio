# Power BI dashboard build guide

## Import
Import each CSV separately using **Home → Get data → Text/CSV**. In Power Query, remove `Unnamed: 0` if present. Set year and quarter to whole number; set transaction counts to whole number and amount to decimal/fixed decimal as appropriate. Apply and close.

## Suggested report pages

### Page 1 — Executive overview
- KPI cards: Total Transactions, Total Transaction Value, Average Transaction Value, States Covered.
- Line chart: transaction count by year and quarter.
- Bar chart: top 10 states by transaction count.
- Slicers: Year, Quarter, State.

### Page 2 — Geography
- Filled map: state by transaction count.
- Bar chart: top 10 states by transaction value.
- Table: state, transactions, transaction value.
- Slicers: Year, Quarter, State, metric selector.

### Page 3 — Transaction categories
- Clustered bar: transaction count by transaction type.
- Donut: transaction count share by transaction type.
- Column chart: transaction value by transaction type and year.
- Slicers: Year, Quarter, Transaction Type.

### Page 4 — Users and devices
- Bar chart: device user-count records by brand.
- Line chart: brand records over time.
- Matrix: state by brand.
- Slicers: Year, Quarter, State, Device Brand.

### Page 5 — District drill-down
- Matrix: State → District.
- Bar chart: top districts by transaction count.
- Table: district, transaction count, transaction value.
- Slicers: Year, Quarter, State, District.

## 10+ interactive selection controls
Use slicers/filters for: (1) Year, (2) Quarter, (3) State, (4) District, (5) Transaction Type, (6) Device Brand, (7) Top N state, (8) Top N district, (9) selected metric (count/value), (10) report page/category. Use field parameters for metric switching where supported. Some controls apply only to the relevant report page/table.

## Formatting
- Use a consistent PhonePe-inspired purple/white theme, readable labels, and high contrast.
- Add clear titles and units to every chart.
- Turn on cross-filtering between visuals.
- Add drill-through from state to district.
- Add a reset-filters button/bookmark.
- Add source and period note: historical data, 2018–2022.

## Before publishing
1. Check each KPI against a grouped CSV total.
2. Check that slicers filter the intended visuals.
3. Confirm state/district geocoding.
4. Avoid describing transaction value as revenue.
5. Avoid describing summed quarterly registered-user records as unique users.
6. Save as `powerbi/PhonePe_Pulse_Dashboard.pbix`.
7. Export report screenshots to `docs/screenshots/` and update the root README with them.

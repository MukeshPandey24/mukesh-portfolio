# Data dictionary and model guidance

## Tables

### aggregated_transaction
- `states`: state/territory label.
- `year`: calendar year.
- `quarter`: quarter number (1–4).
- `trans_type`: payment category.
- `trans_counts`: transaction count.
- `amount`: total transaction value.

### aggregated_user
- `states`, `year`, `quarter`: geography and reporting period.
- `brand`: device brand.
- `user_counts`: user-count field from source.
- `percentage`: percentage field from source.

### map_transaction
- `states`, `year`, `quarter`, `district`: geographic/time dimensions.
- `trans_counts`: transaction count.
- `amount`: transaction value.

### map_user
- `states`, `year`, `quarter`, `district`: geographic/time dimensions.
- `registered_user_counts`: registered-user count field.

### top_transaction
- `states`, `year`, `quarter`, `district`: top geographic records.
- `trans_counts`, `amount`: transaction count and value.

### top_user
- `states`, `year`, `quarter`, `district`: top geographic records.
- `registered_user_counts`: registered-user count field.

## Cleaning
1. Remove the exported index column `Unnamed: 0` if present.
2. Set `year` and `quarter` to whole number.
3. Set counts and amount to whole number/decimal number as appropriate.
4. Trim whitespace and standardize state/district labels.
5. Check nulls, duplicates, and invalid negative values.
6. Do not append tables with different grains.

## Recommended Power BI model
Keep the six source tables separate as fact tables. Create shared dimension tables for:
- Geography (state and district)
- Period (year, quarter, quarter key)
- Transaction type
- Device brand

Relate dimensions one-to-many to fact tables. Do not create fact-to-fact relationships. Ensure state and district keys are standardized before relating.

## Geographic visuals
Power BI map visuals may geocode ambiguous district names incorrectly. Use State as the geographic category where possible and set its data category to State or Province. For district maps, include state context or use latitude/longitude from a verified geographic reference table.

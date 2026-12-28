# Exploratory findings

**Period:** 2018–2022  
**Source:** six CSV tables supplied for the PhonePe Pulse project.

## Annual transaction trend

| Year | Transaction count |
|---:|---:|
| 2018 | 1,080,202,410 |
| 2019 | 4,079,827,215 |
| 2020 | 7,973,974,741 |
| 2021 | 19,288,429,220 |
| 2022 | 39,301,293,734 |

The annual transaction count rises throughout the observed period, with 2022 recording the largest total.

## Top states by transaction count
1. Maharashtra — 8,213,777,225
2. Karnataka — 7,969,094,941
3. Telangana — 7,860,668,891
4. Andhra Pradesh — 4,673,222,062
5. Rajasthan — 3,951,615,433

## Top states by transaction amount
1. Telangana — 13,717,950,000,000 (approximately; retain source precision in calculations)
2. Maharashtra — 11,182,570,000,000 (approximately)
3. Karnataka — 10,893,830,000,000 (approximately)
4. Andhra Pradesh — 10,088,660,000,000 (approximately)
5. Rajasthan — 6,809,460,000,000 (approximately)

## Transaction categories

| Transaction type | Transaction count | Transaction amount |
|---|---:|---:|
| Peer-to-peer payments | 29,091,363,831 | 97,260,760,000,000 |
| Merchant payments | 33,126,351,502 | 19,232,320,000,000 |
| Recharge & bill payments | 9,241,133,229 | 4,748,767,000,000 |
| Others | 193,737,980 | 114,573,200,000 |
| Financial Services | 71,140,778 | 49,510,710,000 |

Merchant payments have the largest count, while peer-to-peer payments have the largest total value.

## Device-brand records
Largest summed user-count records:
- Xiaomi: 869,562,617
- Samsung: 671,603,711
- Vivo: 625,415,019
- Oppo: 420,250,245
- Others: 282,950,234

These values aggregate records across time and geography. They must not be described as unique people or current market share.

## Important methodology notes
- State totals above are sums from the supplied top-transaction/top-user tables. These are record aggregations across quarters/years.
- For unique users, do not sum quarterly snapshots without checking the source definition.
- The transaction amount field is payment value, not company revenue.
- Use the aggregated transaction table for category-level comparisons; use map/top tables for geographic detail.
- Avoid joining tables only on state/year/quarter when both sides contain multiple district/brand/type rows. Aggregate each table to the intended grain first.
- Validate the unit/currency label from the original source before labeling values as INR or rupees.

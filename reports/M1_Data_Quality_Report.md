# M1 – Data Quality Report
## Zippto Night Owl Analytics

### 1. Objective

The objective of this data quality assessment is to identify inconsistencies in the raw Zippto order dataset, clean the data, and prepare reliable datasets for business analysis.

### 2. Raw Data Overview

| Metric | Result |
|---|---:|
| Total raw order rows | 340,249 |
| Unique cities after standardization | 4 |
| Raw UTC timestamp rows | 102,224 |
| Duplicate rows removed | 3,702 |
| Test orders removed | 917 |
| Final cleaned order rows | 335,647 |

### 3. Data Quality Issues Identified

| Issue | Affected records | Cleaning action |
|---|---:|---|
| Duplicate order IDs | 3,702 rows removed | Retained one record per order ID |
| Inconsistent city names | 13 spelling variants | Standardized city names |
| Mixed UTC and IST timestamps | 102,224 UTC rows | Converted UTC timestamps to Asia/Kolkata |
| Test orders | 917 | Removed test records |
| Refund records | 10,128 raw refund rows | Separated refunds from delivered orders |
| Missing delivery times | Present in cancelled/refunded records | Excluded these records from delivered-order delivery-time calculations |

### 4. Cleaning Methodology

**4.1 Duplicate removal**

Duplicate order IDs were identified. The preferred application-system record was retained where both application and legacy-system copies existed.

**4.2 City standardization**

City spelling variations were mapped to four canonical city names:

- Bengaluru
- Mumbai
- Gurugram
- Hyderabad

**4.3 Timestamp standardization**

Legacy POS timestamps were interpreted as UTC and converted to Indian Standard Time (IST). Application timestamps were interpreted as IST. All timestamps were standardized to the Asia/Kolkata timezone.

**4.4 Test order removal**

Records marked as test orders were removed to prevent test activity from affecting business metrics.

**4.5 Refund handling**

Refund records were separated from delivered orders. Refund order IDs were linked to their original orders by removing the refund suffix. All 10,005 refund records remaining after cleaning were successfully matched to original delivered orders.

### 5. Before-and-After Reconciliation

| Description | Rows |
|---|---:|
| Raw dataset | 340,249 |
| Duplicate rows removed | -3,702 |
| Test orders removed | -917 |
| Overlap between duplicate and test removals | +17 |
| **Final cleaned dataset** | **335,647** |

The reconciliation is:

`340,249 - 3,702 - 917 + 17 = 335,647`

### 6. Validation Results

The cleaned dataset was validated to confirm:

- No duplicate order IDs remained.
- No missing city values remained.
- City names were standardized into four canonical cities.
- Test orders were removed.
- Refund records were separated from delivered orders.
- Delivered-order records contained valid delivery-time information.
- Timestamps were standardized to IST.

### 7. Final Analysis Dataset

After cleaning, the dataset contained:

| Dataset | Records |
|---|---:|
| Cleaned orders | 335,647 |
| Delivered orders | 316,981 |
| Refund records after cleaning | 10,005 |
| Delivered orders since launch | 173,726 |

### 8. Conclusion

The data quality process addressed duplicate records, inconsistent city names, mixed timestamp formats, test orders, and refund handling.

The resulting cleaned datasets provide a consistent foundation for Zippto's night delivery performance, city-level business analysis, unit economics, and free-delivery experiment evaluation.
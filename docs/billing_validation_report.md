\# Billing Data Validation Report



\## 1. Project Overview



\- Project: FinOpsFlow

\- Task: Day 3 – Billing Data Quality and Validation

\- Contributor: Vijayasri

\- Date: 14 December 2026



\## 2. Dataset Information



\- Dataset: billing.csv

\- Total Records: 100,000

\- Total Columns: 44

\- Dataset Status: Accessible



\## 3. Validation Results



| Validation Check | Expected Result | Actual Result | Status |

|---|---|---|---|

| Dataset Existence | File available | Available | PASS |

| Dataset Accessibility | Readable | Readable | PASS |

| Record Count | 100,000 | 100,000 | PASS |

| Column Count | 44 | 44 | PASS |

| Missing Values | 0 | 908,640 | FAIL |

| Duplicate Records | 0 | 0 | PASS |



\## 4. Missing Values Analysis



\- Total Missing Values: 908,640



Major columns containing missing values:



\- ChargeClass: 100,000

\- CommitmentDiscountCategory: 99,757

\- CommitmentDiscountId: 99,757

\- ResourceName: 95,036

\- AvailabilityZone: 89,370



Further investigation is required to determine whether these missing values are expected or indicate data quality issues.



\## 5. Duplicate Record Analysis



\- Total Duplicate Records: 0

\- Status: PASS



No duplicate rows were detected.



\## 6. Overall Validation Summary



\*\*Overall Status: FAIL\*\*



Reason: Missing values were detected in the billing dataset.



Dataset existence, accessibility, record count, column count and duplicate checks passed.



\## 7. Conclusion



The billing dataset contains 100,000 records and 44 columns.



The Python validation script successfully checked dataset availability, structure, missing values and duplicate records.



Further investigation of missing values is recommended before considering the dataset fully validated.


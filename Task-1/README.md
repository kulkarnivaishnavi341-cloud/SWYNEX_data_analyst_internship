# SWYNEX TECHNOLOGIES
## Data Analyst Internship – Task 01
### Project: Clean Transaction Records

---

## 1. Project Overview

This project focuses on cleaning retail transaction records using Python and Pandas.

The main objective is to identify duplicate transactions, invalid dates, and missing unit prices to improve data quality.

This is a fictional practice project and does not represent a real client engagement.

## 2. Tools and Technologies Used

- Python
- Pandas
- Visual Studio Code
- Microsoft Excel
- CSV Files

## 3. Dataset Information

**Input File:** retail-sales-raw.csv

- Total Records: 525
- Total Columns: 8

### Dataset Columns

1. order_id
2. date
3. region
4. category
5. quantity
6. unit_price
7. unit_cost
8. returned

## 4. Data Cleaning Activities

The following activities were performed:

1. Inspected the original dataset.
2. Identified and removed exact duplicate records while keeping the first occurrence.
3. Identified invalid transaction dates.
4. Identified missing unit prices.
5. Standardized category names by removing extra spaces and correcting capitalization.
6. Separated invalid records into a quarantine file.
7. Calculated sales amount for valid, non-returned transactions.

## 5. Data Cleaning Results

| Description | Records |
|---|---:|
| Original Records | 525 |
| Exact Duplicates Removed | 25 |
| Records After Deduplication | 500 |
| Invalid Dates | 10 |
| Missing Unit Prices | 8 |
| Accepted Records | 483 |
| Quarantined Records | 17 |

**Note:** One record contains both an invalid date and a missing unit price. Therefore, the total number of unique quarantined records is 17 instead of 18.

## 6. Validation Testing

Three validation test cases were performed.

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal Input | PASS |
| T02 | Missing Input | PASS |
| T03 | Constraint Violation | PASS |

**Testing Note:**

T01 verified the accepted output record count.

T02 tested missing-file error handling.

T03 used a synthetic invalid record to verify quarantine conditions.

All three test cases passed their defined checks.

## 7. Assumptions

- Exact duplicate records were removed while keeping the first occurrence.
- Missing unit prices were not replaced with estimated values.
- Invalid dates were not automatically corrected.
- Records with invalid dates or missing unit prices were quarantined.
- Returned transactions were assigned zero sales amount.

## 8. Output Files

The project generates the following output files:

- retail-sales-clean.csv
- quarantined-records.csv
- quality-log.txt
- validation-results.csv

## 9. Limitations

- The dataset contains fictional practice transactions.
- No external retail database was used for verification.
- Quarantined records require further review before use.

## 10. Conclusion

The project successfully demonstrates data inspection, duplicate removal, date validation, missing-value handling, category standardization, and validation testing.

The final accepted dataset contains 483 records, while 17 records are quarantined for further review.

The original dataset has been preserved.



**Project:** SWYNEX Data Analyst Internship – Task 01

**Tools:** Python, Pandas, VS Code, Excel

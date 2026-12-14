
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATASET_PATH = Path(
    r"C:\Users\vijay\OneDrive\Documents\Desktop\FinOpsFlow-Team-Submission\data\billing.csv"
)

EXPECTED_ROWS = 100000
EXPECTED_COLUMNS = 44


def validate_billing():
    print("\n========== BILLING DATA VALIDATION ==========\n")

    file_status = DATASET_PATH.is_file()

    print("Dataset Exists:", "PASS" if file_status else "FAIL")

    if not file_status:
        print("ERROR: Dataset file not found!")
        print(DATASET_PATH)
        return

    try:
        df = pd.read_csv(DATASET_PATH, low_memory=False)
        print("Dataset Accessible: PASS")
    except Exception as error:
        print("Dataset Accessible: FAIL")
        print("ERROR:", error)
        return

    rows, columns = df.shape

    # Record count validation
    record_status = rows == EXPECTED_ROWS
    print("\nTotal Records:", rows)
    print("Expected Records:", EXPECTED_ROWS)
    print("Record Validation:", "PASS" if record_status else "FAIL")

    # Column count validation
    column_status = columns == EXPECTED_COLUMNS
    print("\nTotal Columns:", columns)
    print("Expected Columns:", EXPECTED_COLUMNS)
    print("Schema Validation:", "PASS" if column_status else "FAIL")

    # Missing value validation
    print("\n========== MISSING VALUES ==========")
    missing = df.isnull().sum()
    total_missing = int(missing.sum())

    print(missing[missing > 0] if total_missing else "No missing values found.")
    print("Total Missing Values:", total_missing)

    missing_status = total_missing == 0
    print("Missing Value Check:", "PASS" if missing_status else "FAIL")

    # Duplicate validation
    print("\n========== DUPLICATE CHECK ==========")
    duplicates = int(df.duplicated().sum())

    print("Duplicate Records:", duplicates)

    duplicate_status = duplicates == 0
    print("Duplicate Check:", "PASS" if duplicate_status else "FAIL")

    # Overall validation
    overall_status = (
        file_status
        and record_status
        and column_status
        and missing_status
        and duplicate_status
    )

    print("\n========== VALIDATION SUMMARY ==========")
    print("File Check: PASS")
    print("Record Count:", "PASS" if record_status else "FAIL")
    print("Column Count:", "PASS" if column_status else "FAIL")
    print("Missing Values:", "PASS" if missing_status else "FAIL")
    print("Duplicate Records:", "PASS" if duplicate_status else "FAIL")

    print("\nOverall Validation:", "PASS" if overall_status else "FAIL")
    print("\n========== VALIDATION COMPLETED ==========")


if __name__ == "__main__":
    validate_billing()

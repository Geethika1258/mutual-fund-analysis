from pathlib import Path
import pandas as pd


# ---------------------------------------------------------
# PROJECT PATHS
# ---------------------------------------------------------

ROOT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT_DIR / "data" / "raw"

FUND_MASTER_FILE = RAW_DIR / "01_fund_master.csv"


# ---------------------------------------------------------
# MAIN ANALYSIS
# ---------------------------------------------------------

def main():

    print("=" * 80)
    print("BLUESTOCK MUTUAL FUND - FUND MASTER EXPLORATION")
    print("=" * 80)

    # -----------------------------------------------------
    # Load fund master
    # -----------------------------------------------------

    fund_master = pd.read_csv(FUND_MASTER_FILE)

    print("\nShape:")
    print(fund_master.shape)

    print("\nColumns:")
    for column in fund_master.columns:
        print(f"- {column}")

    print("\nFirst 5 rows:")
    print(fund_master.head())

    # -----------------------------------------------------
    # FUND HOUSES
    # -----------------------------------------------------

    print("\n" + "=" * 80)
    print("UNIQUE FUND HOUSES")
    print("=" * 80)

    fund_houses = fund_master["fund_house"].dropna().unique()

    print(fund_houses)

    print(f"\nNumber of unique fund houses: {len(fund_houses)}")

    # -----------------------------------------------------
    # CATEGORIES
    # -----------------------------------------------------

    print("\n" + "=" * 80)
    print("UNIQUE FUND CATEGORIES")
    print("=" * 80)

    categories = fund_master["category"].dropna().unique()

    print(categories)

    print(f"\nNumber of unique categories: {len(categories)}")

    # -----------------------------------------------------
    # SUB-CATEGORIES
    # -----------------------------------------------------

    print("\n" + "=" * 80)
    print("UNIQUE FUND SUB-CATEGORIES")
    print("=" * 80)

    sub_categories = fund_master["sub_category"].dropna().unique()

    print(sub_categories)

    print(
        f"\nNumber of unique sub-categories: "
        f"{len(sub_categories)}"
    )

    # -----------------------------------------------------
    # RISK CATEGORIES
    # -----------------------------------------------------

    print("\n" + "=" * 80)
    print("UNIQUE RISK CATEGORIES")
    print("=" * 80)

    risk_categories = fund_master["risk_category"].dropna().unique()

    print(risk_categories)

    print(
        f"\nNumber of unique risk categories: "
        f"{len(risk_categories)}"
    )

    # -----------------------------------------------------
    # AMFI CODE EXPLORATION
    # -----------------------------------------------------

    print("\n" + "=" * 80)
    print("AMFI SCHEME CODE EXPLORATION")
    print("=" * 80)

    print("\nFirst 10 AMFI codes:")

    print(
        fund_master["amfi_code"]
        .head(10)
        .tolist()
    )

    print("\nAMFI code data type:")

    print(
        fund_master["amfi_code"].dtype
    )

    print("\nNumber of unique AMFI codes:")

    print(
        fund_master["amfi_code"].nunique()
    )

    print("\nNumber of duplicate AMFI codes:")

    print(
        fund_master["amfi_code"].duplicated().sum()
    )

    # -----------------------------------------------------
    # AMFI CODE FORMAT CHECK
    # -----------------------------------------------------

    print("\n" + "=" * 80)
    print("AMFI CODE FORMAT CHECK")
    print("=" * 80)

    amfi_codes = fund_master["amfi_code"].dropna()

    print("\nMinimum AMFI code:")
    print(amfi_codes.min())

    print("\nMaximum AMFI code:")
    print(amfi_codes.max())

    print("\nExample AMFI codes:")

    for code in amfi_codes.head(20):
        print(code)

    # -----------------------------------------------------
    # MISSING VALUES
    # -----------------------------------------------------

    print("\n" + "=" * 80)
    print("MISSING VALUE CHECK")
    print("=" * 80)

    missing_values = fund_master.isnull().sum()

    print(missing_values)

    # -----------------------------------------------------
    # DUPLICATE ROWS
    # -----------------------------------------------------

    print("\n" + "=" * 80)
    print("DUPLICATE ROW CHECK")
    print("=" * 80)

    duplicate_rows = fund_master.duplicated().sum()

    print(f"Duplicate rows: {duplicate_rows}")

    # -----------------------------------------------------
    # BASIC DATA QUALITY SUMMARY
    # -----------------------------------------------------

    print("\n" + "=" * 80)
    print("DATA QUALITY SUMMARY")
    print("=" * 80)

    print(f"Total records: {len(fund_master):,}")
    print(f"Total columns: {len(fund_master.columns)}")
    print(f"Unique AMFI codes: {fund_master['amfi_code'].nunique():,}")
    print(f"Duplicate rows: {duplicate_rows}")

    total_missing = missing_values.sum()

    print(f"Total missing values: {total_missing:,}")

    if duplicate_rows == 0:
        print("Duplicate check: PASS")
    else:
        print("Duplicate check: REVIEW REQUIRED")

    if total_missing == 0:
        print("Missing-value check: PASS")
    else:
        print("Missing-value check: REVIEW REQUIRED")

    # -----------------------------------------------------
    # COMPLETION
    # -----------------------------------------------------

    print("\n" + "=" * 80)
    print("FUND MASTER EXPLORATION COMPLETE")
    print("=" * 80)


# ---------------------------------------------------------
# RUN SCRIPT
# ---------------------------------------------------------

if __name__ == "__main__":
    main()
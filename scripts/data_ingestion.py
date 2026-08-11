from pathlib import Path
import pandas as pd


# Project paths
ROOT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT_DIR / "data" / "raw"


def inspect_dataset(file_path):
    """Load and inspect a single CSV dataset."""

    print("\n" + "=" * 80)
    print(f"FILE: {file_path.name}")
    print("=" * 80)

    df = pd.read_csv(file_path)

    print("\nShape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    return df


def main():

    print("MUTUAL FUND DATA INGESTION")
    print("=" * 80)

    # Find all CSV files in data/raw
    csv_files = sorted(RAW_DIR.glob("*.csv"))

    if not csv_files:
        print("\nNo CSV files found in:")
        print(RAW_DIR)
        print("\nPlease place the provided CSV datasets inside data/raw/")
        return

    print(f"\nFound {len(csv_files)} CSV file(s).")

    datasets = {}

    for file_path in csv_files:

        df = inspect_dataset(file_path)

        datasets[file_path.name] = df

    print("\n" + "=" * 80)
    print("DATA INGESTION COMPLETED")
    print("=" * 80)


if __name__ == "__main__":
    main()
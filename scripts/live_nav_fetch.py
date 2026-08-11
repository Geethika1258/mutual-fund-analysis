from pathlib import Path
import requests
import pandas as pd


# Project paths
ROOT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT_DIR / "data" / "raw"

# Required mutual fund scheme codes
SCHEMES = {
    "HDFC_Top_100_Direct": "125497",
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841",
}


def fetch_nav(scheme_name, scheme_code):
    """Fetch NAV history for one mutual fund scheme."""

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    print("\n" + "=" * 80)
    print(f"Fetching: {scheme_name}")
    print(f"Scheme Code: {scheme_code}")
    print(f"API URL: {url}")
    print("=" * 80)

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    result = response.json()

    # Extract metadata
    meta = result.get("meta", {})

    print(f"Fund House: {meta.get('fund_house')}")
    print(f"Scheme Name: {meta.get('scheme_name')}")
    print(f"Scheme Category: {meta.get('scheme_category')}")
    print(f"Scheme Type: {meta.get('scheme_type')}")

    # Extract NAV history
    nav_data = result.get("data", [])

    if not nav_data:
        print("WARNING: No NAV data returned.")
        return None

    df = pd.DataFrame(nav_data)

    # Add useful identifiers
    df["scheme_code"] = scheme_code
    df["scheme_name"] = meta.get("scheme_name")
    df["fund_house"] = meta.get("fund_house")

    # Convert date and NAV to appropriate data types
    df["date"] = pd.to_datetime(
        df["date"],
        format="%d-%m-%Y",
        errors="coerce"
    )

    df["nav"] = pd.to_numeric(
        df["nav"],
        errors="coerce"
    )

    # Reorder columns
    columns = [
        "scheme_code",
        "scheme_name",
        "fund_house",
        "date",
        "nav"
    ]

    df = df[columns]

    # Save raw API data
    output_file = RAW_DIR / f"nav_{scheme_code}.csv"
    df.to_csv(output_file, index=False)

    print(f"\nRecords fetched: {len(df):,}")
    print(f"Date range: {df['date'].min()} to {df['date'].max()}")
    print(f"Saved to: {output_file}")

    print("\nLatest 5 NAV records:")
    print(df.head())

    return df


def main():

    print("\n" + "=" * 80)
    print("BLUESTOCK MUTUAL FUND - LIVE NAV FETCH")
    print("=" * 80)

    RAW_DIR.mkdir(parents=True, exist_ok=True)

    successful = 0
    failed = []

    for scheme_name, scheme_code in SCHEMES.items():

        try:
            df = fetch_nav(scheme_name, scheme_code)

            if df is not None:
                successful += 1

        except requests.RequestException as error:
            print(f"\nAPI ERROR for {scheme_code}: {error}")
            failed.append(scheme_code)

        except Exception as error:
            print(f"\nERROR for {scheme_code}: {error}")
            failed.append(scheme_code)

    print("\n" + "=" * 80)
    print("NAV FETCH SUMMARY")
    print("=" * 80)

    print(f"Successful schemes: {successful}/{len(SCHEMES)}")

    if failed:
        print(f"Failed scheme codes: {', '.join(failed)}")
    else:
        print("All required schemes fetched successfully.")

    print("=" * 80)


if __name__ == "__main__":
    main()
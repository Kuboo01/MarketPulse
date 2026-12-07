import requests
import pandas as pd
from io import StringIO


def fetch_sp500_companies():
    # Define the source URL
    url = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"

    # Define HTTP request headers
    headers = {
        "User-Agent": "MarketPulse/1.0 (Educational project)"
    }

    # Fetch the HTML content
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()

    # Extract HTML tables
    tables = pd.read_html(StringIO(response.text))

    # Return the constituents table
    return tables[0]

def transform_sp500_companies(companies):
    # Select required columns
    companies = companies[
        ["Symbol", "Security", "GICS Sector", "GICS Sub-Industry"]
    ].copy()

    # Rename columns to match the database schema
    companies = companies.rename(columns={
        "Symbol": "symbol",
        "Security": "company_name",
        "GICS Sector": "sector",
        "GICS Sub-Industry": "industry"
    })

    # Add additional database fields
    companies["exchange"] = None
    companies["currency"] = "USD"

    return companies


if __name__ == "__main__":
    companies = fetch_sp500_companies()
    companies = transform_sp500_companies(companies)

    print(companies.head().to_string(index=False))
    print(companies.columns.tolist())
    print(f"Total records: {len(companies)}")
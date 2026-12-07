from data.sp500_adapter import (
    fetch_sp500_companies,
    transform_sp500_companies
)
from data.stock_repository import save_stocks


def main():
    # Fetch S&P 500 constituents
    companies = fetch_sp500_companies()

    # Transform company data
    companies = transform_sp500_companies(companies)

    # Save companies to the database
    save_stocks(companies)

    print(f"Successfully processed {len(companies)} stock records.")


if __name__ == "__main__":
    main()
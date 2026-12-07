import requests
from data.import_log_repository import get_daily_request_count
from data.import_log_repository import save_import_log
from data.fmp_adapter import fetch_stocks
from data.stock_validator import filter_valid_prices
from data.stock_repository import (
    get_stocks_without_prices,
    save_stock_prices
)

def import_stock_prices(stock_id, symbol):
    # Fetch historical stock prices
    prices = fetch_stocks(symbol)

    # Check the API response type
    if not isinstance(prices, list):
        raise ValueError("Unexpected API response format.")

    # Validate historical stock prices
    valid, invalid = filter_valid_prices(prices, symbol)

    # Save valid records to the database
    if valid:
        save_stock_prices(stock_id, valid)

    # Determine the import status
    if not valid:
        status = "FAILED"
    elif invalid:
        status = "PARTIAL"
    else:
        status = "SUCCESS"

    # Save the import result
    save_import_log(
        stock_id=stock_id,
        provider="FMP",
        status=status,
        http_status=200,
        valid_records=len(valid),
        invalid_records=len(invalid),
        error_message="No valid records" if not valid else None
    )

    # Display import results
    print(f"Stock: {symbol}")
    print(f"Status: {status}")
    print(f"Total records: {len(prices)}")
    print(f"Processed valid records: {len(valid)}")
    print(f"Rejected records: {len(invalid)}")
    print("-" * 40)


def main():
    # Define API configuration
    provider = "FMP"
    daily_limit = 100
    batch_size = 10

    # Retrieve today's recorded API requests
    daily_requests = get_daily_request_count(provider)

    # Calculate the remaining daily limit
    remaining_requests = max(0, daily_limit - daily_requests)

    # Display API usage
    print(f"Daily requests: {daily_requests}/{daily_limit}")
    print(f"Remaining requests: {remaining_requests}")

    # Stop execution if the daily limit is reached
    if remaining_requests == 0:
        print("Daily API limit reached.")
        return

    # Adjust the batch size to the remaining limit
    batch_size = min(batch_size, remaining_requests)
    print(f"Adjusted batch size: {batch_size}")
    #return

    # Retrieve stocks eligible for import
    stocks = get_stocks_without_prices(batch_size, provider)

    for stock in stocks:
        stock_id = stock[0]
        symbol = stock[1]

        try:
            import_stock_prices(stock_id, symbol)

        except requests.exceptions.HTTPError as error:
            status_code = error.response.status_code

            # Save the failed import
            save_import_log(
                stock_id=stock_id,
                provider="FMP",
                status="FAILED",
                http_status=status_code,
                error_message=f"HTTP error {status_code}"
            )

            print(f"{symbol}: HTTP {status_code}")

            # Stop the import if the rate limit is reached
            if status_code == 429:
                print("API rate limit reached.")
                break

        except requests.exceptions.RequestException:
            # Save the network error
            save_import_log(
                stock_id=stock_id,
                provider="FMP",
                status="FAILED",
                error_message="Network or request error"
            )

            print(f"{symbol}: Network or request error.")

        except ValueError:
            # Save the invalid response error
            save_import_log(
                stock_id=stock_id,
                provider="FMP",
                status="FAILED",
                error_message="Invalid API response"
            )

            print(f"{symbol}: Invalid API response.")


if __name__ == "__main__":
    main()
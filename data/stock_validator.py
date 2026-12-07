import math
from datetime import date


def validate_stock_price(price, expected_symbol):
    # Check the record type
    if not isinstance(price, dict):
        return False

    # Define required fields
    required_fields = [
        "symbol", "date", "open", "high",
        "low", "close", "volume", "vwap"
    ]

    # Check whether all required fields exist
    for field in required_fields:
        if field not in price:
            return False

    # Validate price values
    price_fields = ["open", "high", "low", "close", "vwap"]
    for field in price_fields:
        if type(price[field]) not in (int, float):
            return False
        if not math.isfinite(price[field]) or price[field] <= 0:
            return False

    # Validate trading volume
    if type(price["volume"]) is not int:
        return False
    if price["volume"] < 0:
        return False

    # Validate OHLC price relationships
    if price["high"] < price["low"]:
        return False
    if not price["low"] <= price["open"] <= price["high"]:
        return False
    if not price["low"] <= price["close"] <= price["high"]:
        return False

    # Validate the date type
    if not isinstance(price["date"], str):
        return False
    # Validate the date format and value
    try:
        trading_date = date.fromisoformat(price["date"])
    except ValueError:
        return False
    # Reject future dates
    if trading_date > date.today():
        return False

    # Validate the stock symbol
    if price["symbol"] != expected_symbol:
        return False

    return True


def filter_valid_prices(prices, expected_symbol):
    # Initialize lists for valid and invalid records
    valid_prices = []
    invalid_prices = []

    # Validate each stock price record
    for price in prices:
        if validate_stock_price(price, expected_symbol):
            valid_prices.append(price)
        else:
            invalid_prices.append(price)

    return valid_prices, invalid_prices
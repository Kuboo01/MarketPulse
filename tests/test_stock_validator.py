import pytest

from data.stock_validator import validate_stock_price


@pytest.fixture
def valid_price():
    # Create a valid stock price record
    return {
        "symbol": "AAPL",
        "date": "2026-12-04",
        "open": 349.76,
        "high": 350.92,
        "low": 344.27,
        "close": 345.87,
        "volume": 34402411,
        "vwap": 347.705
    }


def test_valid_stock_price(valid_price):
    assert validate_stock_price(valid_price, "AAPL") is True


def test_negative_price(valid_price):
    valid_price["open"] = -100

    assert validate_stock_price(valid_price, "AAPL") is False


def test_negative_volume(valid_price):
    valid_price["volume"] = -500

    assert validate_stock_price(valid_price, "AAPL") is False


def test_invalid_symbol(valid_price):
    valid_price["symbol"] = "NVDA"

    assert validate_stock_price(valid_price, "AAPL") is False



@pytest.mark.parametrize("field, value", [
    ("open", -100),
    ("close", 0),
    ("high", "invalid"),
    ("low", None),
    ("volume", -500),
    ("volume", 10.5),
    ("date", "2026-02-30"),
    ("date", "invalid"),
    ("date", "2999-01-01"),
    ("high", 100),
    ("low", 500),
    ("symbol", "NVDA"),
    ("close", float("nan")),
    ("open", float("inf"))
])
def test_invalid_stock_price(valid_price, field, value):
    # Replace a valid field with an invalid value
    valid_price[field] = value

    # Verify that the invalid record is rejected
    assert validate_stock_price(valid_price, "AAPL") is False



@pytest.mark.parametrize("field", [
    "symbol", "date", "open", "high",
    "low", "close", "volume", "vwap"
])
def test_missing_field(valid_price, field):
    # Remove a required field
    del valid_price[field]

    assert validate_stock_price(valid_price, "AAPL") is False
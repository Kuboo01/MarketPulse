import os
import requests
from dotenv import load_dotenv


# Load the API key from environment variables
def get_api_key():
    load_dotenv()

    api_key = os.getenv("FMP_API_KEY")

    if not api_key:
        raise ValueError("API key not found!")

    return api_key


# Fetch historical stock prices from the FMP REST API
def fetch_stocks(symbol):
    api_key = get_api_key()

    url = "https://financialmodelingprep.com/stable/historical-price-eod/full"

    # Define the request parameters
    params = {
        "symbol": symbol,
        "apikey": api_key
    }

    # Send an HTTP GET request to the API
    response = requests.get(url, params=params, timeout=15)
    # Raise an exception if the request fails
    response.raise_for_status()
    # Convert the JSON response into Python objects
    return response.json()
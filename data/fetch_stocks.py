from fmp_adapter import fetch_stocks


# Analyze the completeness and uniqueness of historical stock data
def analyze_data(stocks):

    # Extract trading dates from the API response
    dates = [stock["date"] for stock in stocks]

    print("Počet získaných záznamov:", len(stocks))
    print("Najstarší záznam:", min(dates))
    print("Najnovší záznam:", max(dates))

    # Identify unique trading dates
    unique_dates = set(dates)

    # Check for duplicate trading dates
    print("Počet unikátnych dátumov:", len(unique_dates))
    print("Počet duplicitných dátumov:", len(dates) - len(unique_dates))


# Main entry point of the script
def main():

    # Fetch historical data for Apple (AAPL)
    stocks = fetch_stocks("AAPL")

    # Stop execution if no data is returned
    if not stocks:
        print("API nevrátilo žiadne údaje.")
        return

    # Analyze the retrieved historical data
    analyze_data(stocks)


# Execute main() only when the script is run directly
if __name__ == "__main__":
    main()






# import os
# import requests
# from dotenv import load_dotenv
#
# load_dotenv()
#
# API_KEY = os.getenv("FMP_API_KEY")
#
# if not API_KEY:
#     raise ValueError("API key not found!")
#
# url = "https://financialmodelingprep.com/stable/historical-price-eod/full"
#
# params = {
#     "symbol": "AAPL",
#     "apikey": API_KEY
# }
#
# response = requests.get(url, params=params, timeout=15)
#
# response.raise_for_status()
#
# stocks = response.json()
#
# print("Počet získaných záznamov:", len(stocks))
#
# print("\nPosledných 5 obchodných dní:\n")
#
# for stock in stocks[:5]:
#     print(
#         f"Dátum: {stock['date']} | "
#         f"Akcia: {stock['symbol']} | "
#         f"Záverečná cena: {stock['close']} USD | "
#         f"Objem: {stock['volume']:,}"
#     )
#
#
# dates = [stock["date"] for stock in stocks]
#
# print("\nNajstarší záznam:", min(dates))
# print("Najnovší záznam:", max(dates))
#
# unique_dates = set(dates)
#
# print("Počet unikátnych dátumov:", len(unique_dates))
# print("Počet duplicitných dátumov:", len(dates) - len(unique_dates))
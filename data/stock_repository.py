from data.database import get_connection


def get_all_stocks():
    # Establish a database connection
    with get_connection() as connection:

        # Create a cursor for SQL operations
        with connection.cursor() as cursor:

            # Retrieve all stocks from the database
            cursor.execute("SELECT * FROM stocks;")

            return cursor.fetchall()


def get_stock_by_symbol(symbol):
    # Establish a database connection
    with get_connection() as connection:
        with connection.cursor() as cursor:

            # Retrieve a stock by its symbol
            cursor.execute(
                "SELECT * FROM stocks WHERE symbol = %s;",
                (symbol,)
            )

            return cursor.fetchone()

def get_stocks_by_symbol(symbols):
    # Establish a database connection
    with get_connection() as connection:
        with connection.cursor() as cursor:

            # Retrieve a stock by its symbol
            cursor.execute(
                "SELECT * FROM stocks WHERE symbol = ANY(%s);",
                (symbols,)
            )

            return cursor.fetchall()



def save_stock_prices(stock_id, prices):
    # Prepare records for batch execution
    records = []

    for price in prices:
        records.append(
            (
                stock_id,
                price["date"],
                price["open"],
                price["high"],
                price["low"],
                price["close"],
                price["volume"],
                price["vwap"]
            )
        )

    # Establish a database connection
    with get_connection() as connection:
        with connection.cursor() as cursor:

            # Insert or update stock prices in batches
            cursor.executemany(
                """
                INSERT INTO stock_prices
                    (stock_id, date, open, high, low,
                     close, volume, vwap)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (stock_id, date)
                DO UPDATE SET
                    open = EXCLUDED.open,
                    high = EXCLUDED.high,
                    low = EXCLUDED.low,
                    close = EXCLUDED.close,
                    volume = EXCLUDED.volume,
                    vwap = EXCLUDED.vwap;
                """,
                records
            )


def save_stocks(companies):
    # Convert DataFrame rows into tuples
    records = list(companies.itertuples(index=False, name=None))

    # Establish a database connection
    with get_connection() as connection:
        with connection.cursor() as cursor:
            # Insert or update company records
            cursor.executemany(
                """
                INSERT INTO stocks
                    (symbol, company_name, sector, industry, exchange, currency)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (symbol)
                DO UPDATE SET
                    company_name = EXCLUDED.company_name,
                    sector = EXCLUDED.sector,
                    industry = EXCLUDED.industry,
                    exchange = COALESCE(EXCLUDED.exchange, stocks.exchange),
                    currency = EXCLUDED.currency;
                """,
                records
            )

def get_stocks_without_prices(limit, provider):
    # Establish a database connection
    with get_connection() as connection:
        with connection.cursor() as cursor:
            # Retrieve stocks without prices or subscription restrictions
            cursor.execute(
                """
                SELECT s.id, s.symbol, s.company_name
                FROM stocks AS s
                LEFT JOIN stock_prices AS sp
                    ON s.id = sp.stock_id
                WHERE sp.id IS NULL
                    AND NOT EXISTS (
                        SELECT 1
                        FROM data_import_logs AS log
                        WHERE log.stock_id = s.id
                            AND log.provider = %s
                            AND log.http_status = 402
                    )
                ORDER BY s.id
                LIMIT %s;
                """,
                (provider, limit)
            )

            return cursor.fetchall()
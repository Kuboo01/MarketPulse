# MarketPulse

MarketPulse is a financial market analytics platform designed
to collect, validate, store, and analyze historical stock market
data.

The project focuses on building a modular and scalable data
pipeline using Python, REST APIs, and PostgreSQL.

## Project Status

Currently under active development.

The initial version focuses on data ingestion, validation,
database management, and API request tracking.

## Current Features

- Automated import of S&P 500 stock information
- Historical daily stock price retrieval via REST API
- OHLCV and VWAP data collection
- Data validation and invalid record filtering
- PostgreSQL relational database
- Batch database operations
- Duplicate prevention using SQL UPSERT
- Import logging and HTTP error handling
- Configurable daily API request limits
- Automatic skipping of previously restricted stocks
- Environment-based configuration
- Automated unit tests

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Application development |
| PostgreSQL | Relational database |
| SQL | Database operations |
| Psycopg | Python database connectivity |
| Requests | REST API communication |
| Pandas | Data processing |
| python-dotenv | Environment configuration |
| Pytest | Automated testing |
| Git | Version control |

## Project Structure

```text
MarketPulse/
├── data/
│   ├── database.py
│   ├── fetch_stocks.py
│   ├── fmp_adapter.py
│   ├── import_log_repository.py
│   ├── sp500_adapter.py
│   ├── stock_repository.py
│   └── stock_validator.py
├── scripts/
│   └── import_sp500.py
├── sql/
│   └── create_tables.sql
├── tests/
│   └── test_stock_validator.py
├── .env.example
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

## Database

The PostgreSQL database consists of three main tables:

- `stocks` - stock information and sector classification
- `stock_prices` - historical daily market data
- `data_import_logs` - import history and error tracking

The database uses primary keys, foreign keys, unique
constraints, and check constraints to maintain data integrity.

## Installation and Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure environment variables

Create a `.env` file based on `.env.example`.

Provide your API key and PostgreSQL database credentials.

### 3. Initialize the database

Create a PostgreSQL database named `marketpulse` and execute:

```text
sql/create_tables.sql
```

### 4. Import S&P 500 stocks

```bash
python -m scripts.import_sp500
```

### 5. Import historical stock prices

```bash
python main.py
```

### 6. Run unit tests

```bash
python -m pytest -v
```

## Data Provider

The initial version uses Financial Modeling Prep (FMP)
as its historical market data provider.

## Known Limitations

- Limited stock coverage under the free FMP subscription
- API request restrictions
- Historical data availability depends on the provider
- Financial analytics and visualization are not yet implemented

## Roadmap

- [x] PostgreSQL database integration
- [x] S&P 500 stock import
- [x] Historical stock price ingestion
- [x] Data validation
- [x] Unit testing
- [x] Import logging
- [x] Local API request limit management
- [ ] Alternative market data provider integration
- [ ] Incremental historical data updates
- [ ] Market overview and sector analysis
- [ ] Stock performance comparison
- [ ] Technical indicators
- [ ] Market screener
- [ ] FastAPI backend
- [ ] Interactive analytics dashboard
- [ ] Machine learning integration
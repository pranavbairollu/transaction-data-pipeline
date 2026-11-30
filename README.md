# Transaction Data Pipeline

A Python-based data processing and ETL pipeline that reads transaction records from CSV files, validates and cleans incoming data, detects duplicate and conflicting transactions, performs company-wise aggregation, generates structured CSV reports, and loads eligible transactions into PostgreSQL.

This project demonstrates practical Data Engineering concepts such as CSV ingestion, data validation, data quality checks, error handling, logging, aggregation, record reconciliation, database integration, and automated testing.

## Features

- **CSV Ingestion:** Reads transaction records using Python's `csv.DictReader`.
- **Schema Validation:** Validates required columns and detects missing or duplicate CSV headers.
- **Structural Validation:** Detects records with missing or extra fields.
- **Data Cleaning:** Removes unnecessary whitespace and normalizes transaction IDs and company names for comparison.
- **Transaction Validation:** Validates transaction IDs, company names, and transaction amounts.
- **Financial Accuracy:** Uses Python's `Decimal` for accurate financial calculations.
- **Duplicate Detection:** Identifies repeated transactions using normalized transaction IDs and compares company names and amounts.
- **Conflict Detection:** Identifies transaction IDs associated with different company names or amounts and excludes conflicted records from the final report.
- **Company-wise Aggregation:** Groups company names case-insensitively while preserving the first encountered display name.
- **Logging and Error Handling:** Tracks pipeline events, warnings, CSV parsing errors, and report-writing failures.
- **Record Reconciliation:** Ensures every received record is accounted for before generating the final report.
- **CSV Report Generation:** Exports company-wise summary reports in CSV format.
- **PostgreSQL Integration:** Loads eligible transaction records into a PostgreSQL table using Psycopg.
- **Duplicate-safe Database Loading:** Skips already-loaded records and logs warnings when an existing transaction ID has different data. Existing records are not overwritten.
- **Environment Configuration:** Uses `python-dotenv` to load database credentials from a local `.env` file.
- **Automated Testing:** Includes 34 unit tests covering the data pipeline and database loader logic.

## Project Structure

```text
transaction-data-pipeline/
│
├── read_csv.py
├── db_loader.py
├── transactions.csv
├── company_report.csv
├── README.md
├── .gitignore
├── .env.example
│
└── tests/
    ├── test_pipeline.py
    └── test_db_loader.py
```

**Main files:**

| File | Purpose |
|---|---|
| `read_csv.py` | Main data processing pipeline |
| `db_loader.py` | Handles PostgreSQL connections and transaction loading |
| `transactions.csv` | Input transaction data |
| `company_report.csv` | Generated company-wise report |
| `.env.example` | Example database configuration |
| `tests/` | Automated unit tests |

The actual `.env` file contains local database credentials and is excluded from version control.

## Technologies Used

- Python
- PostgreSQL
- SQL
- Psycopg 3
- python-dotenv
- Git and GitHub

### Python Standard Libraries

| Library | Purpose |
|---|---|
| `csv` | Reading and writing CSV files |
| `pathlib` | Handling file paths |
| `decimal` | Accurate financial calculations |
| `logging` | Tracking pipeline events and errors |
| `unittest` | Automated unit testing |
| `unittest.mock` | Mocking database connections during tests |

## Requirements

- Python 3.10 or later
- PostgreSQL
- Python packages: `psycopg[binary]` and `python-dotenv`

## Setup and Execution

### 1. Clone the repository

```bash
git clone https://github.com/pranavbairollu/transaction-data-pipeline.git
cd transaction-data-pipeline
```

### 2. Create and activate a virtual environment (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install "psycopg[binary]" python-dotenv
```

### 4. Configure database credentials

Create a local `.env` file from the example:

```powershell
Copy-Item .env.example .env
```

Update `.env` with your PostgreSQL connection details:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=data_engineering_lab
DB_USER=postgres
DB_PASSWORD=your_password_here
```

Replace the placeholder with your own local PostgreSQL password. Do not commit `.env` to GitHub.

### 5. Create the database table

Create the database specified by `DB_NAME` in PostgreSQL, then execute:

```sql
CREATE TABLE loaded_transactions (
    transaction_id VARCHAR(50) PRIMARY KEY,
    company VARCHAR(50) NOT NULL,
    amount NUMERIC(10,2) NOT NULL CHECK (amount >= 0)
);
```

### 6. Run the pipeline

```powershell
python read_csv.py
```

The pipeline performs the following operations:

1. Reads transactions from `transactions.csv`.
2. Validates and cleans incoming records.
3. Detects duplicate and conflicting transactions.
4. Calculates company-wise summaries.
5. Performs record reconciliation.
6. Generates `company_report.csv`.
7. Loads eligible transaction records into PostgreSQL.
8. Logs the number of newly inserted records and any database conflicts.

## ETL Workflow

```text
CSV Input
    |
    v
Data Ingestion
    |
    v
Validation and Cleaning
    |
    v
Duplicate and Conflict Detection
    |
    v
Company-wise Aggregation
    |
    v
Record Reconciliation
    |
    v
CSV Report Generation
    |
    v
PostgreSQL Loading
```

## Running Tests

Run the complete test suite:

```powershell
python -m unittest discover -s tests -v
```

**Current test status: 34 tests passing.**

The test suite includes:

- Valid and invalid transaction processing.
- Duplicate and conflicting transaction IDs.
- Case-insensitive comparisons.
- Missing and extra CSV fields.
- Duplicate and missing CSV headers.
- Malformed CSV syntax.
- Record reconciliation.
- Report generation and report-writing failures.
- New database record insertion.
- Skipping unchanged database records.
- Detecting changed records and logging warnings.

Database loader tests use mocked database connections, so the unit tests do not require actual database inserts.

## Sample Input

```csv
transaction_id,company,amount
T301,Amazon,50
T302,Flipkart,200
T303,Amazon,100
```

## Sample Company-wise Report

| Company | Total | Count | Average |
|---|---:|---:|---:|
| Amazon | 150.00 | 2 | 75.00 |
| Flipkart | 200.00 | 1 | 200.00 |

The pipeline also displays validation statistics, duplicate information, rejected records, and reconciliation results in the terminal.

## Data Quality Handling

| Issue | Handling |
|---|---|
| Missing required columns | Stops processing with an error |
| Duplicate CSV headers | Stops processing with an error |
| Missing or extra CSV fields | Rejects structurally invalid records |
| Malformed CSV syntax | Stops processing with an error |
| Empty transaction IDs | Rejects the record |
| Empty company names | Rejects the record |
| Invalid or negative amounts | Rejects the record |
| Non-finite amounts | Rejects the record |
| Zero-value amounts | Accepted as valid |
| Exact duplicate transactions | Retains one occurrence for reporting and tracks repeated records separately |
| Conflicting transaction IDs | Excludes all valid records associated with the conflicting ID |
| Reconciliation failures | Stops report generation |
| Existing identical database records | Skips insertion |
| Existing database records with changed data | Logs a warning without overwriting the existing record |

## Learning Outcomes

Through this project, I gained practical experience with:

- Reading and processing CSV files using Python.
- Working with dictionaries, lists, sets, and functions.
- Implementing data validation and cleaning.
- Handling exceptions and malformed input.
- Using `Decimal` for financial calculations.
- Detecting duplicate and conflicting records.
- Performing data aggregation.
- Implementing logging and error handling.
- Building record reconciliation checks.
- Writing automated unit tests using `unittest` and mocks.
- Connecting Python applications to PostgreSQL.
- Executing parameterized SQL queries using Psycopg.
- Managing database credentials through environment variables.
- Using Git and GitHub for version control.

## Future Improvements

- Integrate real-world API data sources.
- Implement incremental data loading.
- Add more advanced data quality checks.
- Improve database loading and transaction management.
- Introduce automated ETL scheduling.
- Implement CI/CD with automated test execution.
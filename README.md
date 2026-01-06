# Marketing Challenge: Revenue Pipeline

This repository contains a Python application for creating and populating a `revenue` table from source tables `sales` and `product` in an SQLite database. It demonstrates an ETL (Extract, Transform, Load) pipeline framework with built-in data quality checks.

The project provides both a Python application and an equivalent SQL script for comparison.

## Features

- **Modular Pipeline Framework**: Abstract base classes for building reusable data pipelines.
- **Data Quality Checks**: Automated validation of output data (e.g., null checks, row counts).
- **Configurable**: Database path and logging level via `config.json`.
- **No External Dependencies**: Uses only Python standard library for runtime.
- **Testing**: Comprehensive unit tests using pytest.
- **Linting**: Code quality enforced with ruff.

## Project Structure

```
marketing-challenge/
├── config.json                 # Configuration file
├── pyproject.toml              # Project metadata and dependencies
├── pytest.toml                 # Pytest configuration
├── revenue.sql                 # SQL script alternative
├── conftest.py                 # Pytest fixtures
├── src/
│   └── marketing_challenge/
│       ├── __init__.py
│       ├── main.py             # Entry point
│       ├── base_pipeline.py    # Abstract pipeline base class
│       ├── constants.py        # Default constants
│       ├── data_quality.py     # Data quality utility functions
│       ├── db_session.py       # SQLite database session wrapper
│       ├── utils.py            # Utility functions (e.g., config reading)
│       └── pipelines/
│           ├── __init__.py
│           └── revenue.py      # Revenue pipeline implementation
├── tests/
│   ├── __init__.py
│   ├── test_data_quality.py    # Tests for data quality functions
│   └── test_db_session.py      # Tests for database session
└── data/                       # Directory for database files (not included)
```

## Installation

This project uses [uv](https://github.com/astral-sh/uv) for dependency management.

1. Install uv if not already installed:
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. Clone the repository:
   ```bash
   git clone <repository-url>
   cd marketing-challenge
   ```

3. Install dependencies:
   - For runtime only: `uv sync --no-dev`
   - For development (includes pytest, ruff): `uv sync`

## Usage

### Prerequisites

- Python 3.12 or higher
- An SQLite database file with `sales` and `product` tables. The default path is `./data/product_sales.db`, configurable in `config.json`.

### Running the Application

Run the Python application using uv:

```bash
uv run src/marketing_challenge/main.py
```

This will:
1. Discover and run all pipelines in the `pipelines` package
2. Create the `revenue` table if it doesn't exist
3. Populate the table with calculated revenue data
4. Perform data quality checks

### Configuration

Edit `config.json` to customize:

```json
{
    "logging": "INFO",
    "db_path": "./data/product_sales.db"
}
```

- `logging`: Log level (DEBUG, INFO, WARNING, ERROR)
- `db_path`: Path to the SQLite database file

### SQL Alternative

Alternatively, run the SQL script directly in your SQLite database:

```bash
sqlite3 /path/to/your/database.db < revenue.sql
```

## Development

### Running Tests

```bash
uv run pytest
```

### Linting

```bash
uv run ruff check
uv run ruff format
```

### Adding New Pipelines

1. Create a new file in `src/marketing_challenge/pipelines/`
2. Define a class inheriting from `Pipeline`
3. Implement `run()` and `data_quality_check()` methods
4. Set class attributes: `name`, `consumes`, `produces`

Example:

```python
from marketing_challenge.base_pipeline import Pipeline

class MyPipeline(Pipeline):
    name = "my-pipeline"
    consumes = ["input_table"]
    produces = {"output_table": [("col1", "TEXT"), ("col2", "INT")]}

    def run(self):
        # Your ETL logic here
        pass

    def data_quality_check(self):
        # Your data quality checks here
        return {"check_name": {"success": True, "details": None}}
```

## Data Quality Checks

The revenue pipeline includes the following data quality checks:

- Table existence
- Non-empty table
- No null values in `sku_id` and `date_id` columns

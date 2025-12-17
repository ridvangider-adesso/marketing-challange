from pathlib import Path
import pytest
from sqlite3 import Cursor

import db



@pytest.fixture(scope="session")
def db_path() -> Path:
    return db.get_db_location()


def test_get_cursor(db_path: str | Path):
    cursor = db.get_cursor(db_path)
    
    test_val = 0
    stmt = "SELECT ? AS test"
    
    params = (test_val, )
    cursor.execute(stmt, params)
    results = cursor.fetchall()

    assert len(results) == 1
    assert results[0][0] == test_val

@pytest.fixture(scope="session")
def cursor(db_path: Path) -> Cursor:
    return db.get_cursor(db_path)

def test_check_table_exists(cursor: Cursor):
    assert db.check_table_exists(cursor, "product")
    assert db.check_table_exists(cursor, "sales")

def test_get_table_columns(cursor: Cursor):
    results = db.get_table_columns(cursor, "product")
    expected = [
        (0, 'sku_id', 'INTEGER', 0, None, 0),
        (1, 'sku_description', 'TEXT', 0, None, 0),
        (2, 'price', 'REAL', 0, None, 0),
        (3, 'insert_timestamp_utc', 'TEXT', 0, None, 0),
    ]

    assert len(results) == 4
    assert results == expected

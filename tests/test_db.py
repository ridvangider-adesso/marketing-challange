from pathlib import Path
import db

import pytest

@pytest.fixture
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
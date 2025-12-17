from pathlib import Path
import pytest

from marketing_challenge.db_session import DBSession

def test_db_ession(db_path: str | Path):
    session = DBSession(db_path)
    
    test_val = 0
    stmt = "SELECT ? AS test"
    
    params = (test_val, )
    session.cursor.execute(stmt, params)
    results = session.cursor.fetchall()

    assert len(results) == 1
    assert results[0][0] == test_val

@pytest.fixture(scope="module")
def session(db_path: Path) -> DBSession:
    return DBSession(db_path)

def test_check_table_exists(session: DBSession):
    assert session.check_table_exists("product")
    assert session.check_table_exists("sales")

def test_get_table_columns(session: DBSession):
    results = session.get_table_columns("product")
    expected = [
        (0, 'sku_id', 'INTEGER', 0, None, 0),
        (1, 'sku_description', 'TEXT', 0, None, 0),
        (2, 'price', 'REAL', 0, None, 0),
        (3, 'insert_timestamp_utc', 'TEXT', 0, None, 0),
    ]

    assert len(results) == 4
    assert results == expected

def test_create_table(session: DBSession):
    table_name = "test_create_table"
    columns = [("id", "INTEGER"), ("name", "TEXT")]

    session.create_table(table_name, columns)
    assert session.check_table_exists(table_name)

    results = session.get_table_columns(table_name)
    expected = [
        (0, 'id', 'INTEGER', 0, None, 0),
        (1, 'name', 'TEXT', 0, None, 0),
    ]

    assert len(results) == 2
    assert results == expected

    session.cursor.execute(f"DROP TABLE {table_name}")

def test_drop_table(session: DBSession):
    table_name = "test_drop_table"
    columns = [("id", "INTEGER"), ("name", "TEXT")]

    session.create_table(table_name, columns)
    assert session.check_table_exists(table_name)

    session.drop_table(table_name)

    assert not session.check_table_exists(table_name)
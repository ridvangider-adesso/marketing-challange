import pytest
from pathlib import Path
from marketing_challenge.db_session import DBSession
import marketing_challenge.data_quality as dq

@pytest.fixture(scope="module")
def session(db_path: Path) -> DBSession:
    return DBSession(db_path)

def test_null_count(session: DBSession):
    table_name = "product"
    columns = ["sku_id"]
    count = dq.null_count(session, table_name, columns)
    assert count >= 0

def test_min_val(session: DBSession):
    table_name = "product"
    column = "price"
    min_value = dq.min_val(session, table_name, column)
    assert min_value == 5.42

def test_max_val(session: DBSession):
    table_name = "product"
    column = "price"
    max_value = dq.max_val(session, table_name, column)
    assert max_value == 5445.91

def test_row_count(session: DBSession):
    table_name = "product"
    count = dq.row_count(session, table_name)
    assert count == 1000
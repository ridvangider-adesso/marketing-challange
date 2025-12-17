import pytest
from pathlib import Path
from db_session import DBSession, get_db_location

@pytest.fixture(scope="session")
def db_path() -> Path:
    return get_db_location()
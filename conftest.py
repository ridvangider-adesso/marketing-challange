import pytest
from pathlib import Path
import utils

@pytest.fixture(scope="session")
def get_config() -> dict:
    config = utils.read_config()
    return config

@pytest.fixture(scope="session")
def db_path(config: dict) -> Path:
    db_path = config.get("db_path", utils.constants.DEFAULT_DB_PATH)
    return Path(db_path)
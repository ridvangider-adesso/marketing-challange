import pytest
from pathlib import Path
import marketing_challenge.utils as utils

@pytest.fixture(scope="session")
def config() -> dict:
    _config = utils.read_config()
    return _config

@pytest.fixture(scope="session")
def db_path(config: dict) -> Path:
    db_path = config.get("db_path", utils.constants.DEFAULT_DB_PATH)
    return Path(db_path)
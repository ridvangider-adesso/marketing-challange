import os
import logging
from pathlib import Path
import sqlite3

import constants

logger = logging.getLogger(__name__)

def get_db_location() -> Path:
    """
    Get the path for database file from the environment variables. 
    If the environment variable is not set, fallback to the default path
    
    :return: Path to the database file
    :rtype: Path
    """
    var_name = constants.DB_ENV_VAR
    if var_name not in os.environ.keys():
        logger.info(f"Environment variable {var_name} was not set. Using the default path")
        path = constants.DEFAULT_DB_PATH
    else:
        path = os.environ[var_name]

    return Path(path)


def get_cursor(file_path: str | Path) -> sqlite3.Cursor:
    """
    Open a SQLite connection to a db (specified by `file_path`) and return a cursor
    
    :param file_path: Path to the SQLite DB file
    :type file_path: str | Path
    :return: Cursor object obtained from the connection to the db
    :rtype: Cursor
    """
    if isinstance(file_path, str):
        file_path = Path(file_path)

    if not file_path.exists():
        raise RuntimeError("Could not find SQLite DB file.")
    
    conn = sqlite3.connect(file_path)
    logger.debug(f"Connected to the database at {file_path}")
    cursor = conn.cursor()

    return cursor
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

class DBSession:
    def __init__(self, file_path: str | Path, auto_commit: bool = True) -> sqlite3.Cursor:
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
        
        conn = sqlite3.connect(file_path, autocommit=auto_commit)
        logger.debug(f"Connected to the database at {file_path}")
        self.cursor = conn.cursor()

    def check_table_exists(self, table_name: str) -> bool:
        """
        Check if a table exists in the SQLite db
        
        :param tatable_name: Name of the table to be checked
        :type table_name: str
        :return: True if table exists. False, otherwise
        :rtype: bool
        """
        stmt = "SELECT name FROM sqlite_schema where type = 'table'and name = ?"
        params = (table_name, )
        self.cursor.execute(stmt, params)
        results = self.cursor.fetchall()

        return len(results) == 1 and str(results[0][0]).upper() == table_name.upper()

    def get_table_columns(self, table_name: str) -> list[tuple]:
        """
        Get the schema of a table
        
        :param table_name: Name of the table to be checked
        :type table_name: str
        :return: List of tuples representing the schema of the table
        :rtype: list[tuple]
        """
        stmt = f"PRAGMA table_info('{table_name}')"
        self.cursor.execute(stmt)
        results = self.cursor.fetchall()

        return results
    
    def create_table(self, table_name: str, columns: list[tuple[str, str]]):
        """
        Create a table with the given name and columns
        
        :param table_name: Name of the table to be created
        :type table_name: str
        :param columns: List of tuples representing the columns of the table
        :type columns: list[tuple[str, str]]
        """
        cols_stmt = ",\n".join([f"{col_name} {col_type}" for col_name, col_type in columns])
        create_stmt = f"CREATE TABLE {table_name} (\n{cols_stmt}\n)"
        self.cursor.execute(create_stmt)
        logger.debug(f"Created table {table_name} with columns {columns}")

    def drop_table(self, table_name: str):
        """
        Drop a table with the given name
        
        :param table_name: Name of the table to be dropped
        :type table_name: str
        """
        drop_stmt = f"DROP TABLE IF EXISTS {table_name}"
        self.cursor.execute(drop_stmt)
        logger.debug(f"Dropped table {table_name} if it existed")
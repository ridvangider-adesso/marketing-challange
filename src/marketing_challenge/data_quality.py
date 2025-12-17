from typing import Any
from marketing_challenge.db_session import DBSession

def null_count(session: DBSession, table_name: str, columns: list[str]) -> int | float:
    """
    Check that specified columns in a table do not contain null values.

    :param session: Database session to execute the query
    :type session: DBSession
    :param table_name: Name of the table to check
    :type table_name: str
    :param columns: List of column names to check for null values
    :type columns: list[str]
    :return: Count of rows with null values in the specified columns
    :rtype: int | float
    """
    query = f"""
select
count(1) as cnt
from {table_name}
where 1=1
"""
    for col in columns:
        query += f"and {col} is null\n"

    session.cursor.execute(query)
    results = session.cursor.fetchone()

    cnt = results[0] if results and len(results) > 0 else 0
    return cnt


def min_val(session: DBSession, table_name: str, column: str) -> Any:
    """
    Return the minimum value of a given column in a table.

    :param session: Database session to execute the query
    :type session: DBSession
    :param table_name: Name of the table to query
    :type table_name: str
    :param column: Name of the column to compute MIN over
    :type column: str
    :return: Minimum value found in the column, or None if no rows
    :rtype: int | float | None
    """
    query = f"select min({column}) from {table_name}"
    session.cursor.execute(query)
    row = session.cursor.fetchone()
    return row[0] if row and len(row) > 0 else None


def max_val(session: DBSession, table_name: str, column: str) -> Any:
    """
    Return the maximum value of a given column in a table.

    :param session: Database session to execute the query
    :type session: DBSession
    :param table_name: Name of the table to query
    :type table_name: str
    :param column: Name of the column to compute MAX over
    :type column: str
    :return: Maximum value found in the column, or None if no rows
    :rtype: int | float | None
    """
    query = f"select max({column}) from {table_name}"
    session.cursor.execute(query)
    row = session.cursor.fetchone()
    return row[0] if row and len(row) > 0 else None


def row_count(session: DBSession, table_name: str) -> int:
    """
    Return the number of rows in a table.

    :param session: Database session to execute the query
    :type session: DBSession
    :param table_name: Name of the table to query
    :type table_name: str
    :return: Number of rows in the table
    :rtype: int
    """
    query = f"select count(1) from {table_name}"
    session.cursor.execute(query)
    row = session.cursor.fetchone()
    return row[0] if row and len(row) > 0 else 0
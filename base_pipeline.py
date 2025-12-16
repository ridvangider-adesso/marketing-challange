from abc import ABC
from sqlite3 import Cursor

class Pipeline(ABC):
    """
    A base class pipeline classes, which provides the abstract `run` method.
    It also contains three important fields: name, consumes, produces.
    These fields could be used later for data lineage
    """
    name: str
    consumes: list[str]
    produces: list[str]

    def __init__(self, db_cursor: Cursor):
        self.cursor = db_cursor

    def run(self):
        """
        Runs the pipeline
        """
        pass
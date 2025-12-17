from abc import ABC
import logging

from db_session import DBSession

class Pipeline(ABC):
    """
    A base class pipeline classes, which provides the abstract `run` method.
    It also contains three important fields: name, consumes, produces.
    These fields could be used later for data lineage
    """
    name: str
    consumes: list[str]
    produces: list[str]

    def __init__(self, session: DBSession):
        self.session = session

    def set_logger(self):
        self.logger = logging.getLogger(self.name)

    def run(self):
        """
        Runs the pipeline
        """
        pass

    def data_quality_check(self) -> list[tuple[bool, str | None]]:
        """
        Run data quality checks.
        First item in the tuple represent test success, 
        and the second item represent the error message if the test fails
        
        :return: Result for each data quality check. 
        :rtype: list[tuple[bool, str | None]]
        """
        pass
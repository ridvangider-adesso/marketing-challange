from abc import ABC
import logging
from typing import Any

from marketing_challenge.db_session import DBSession

class Pipeline(ABC):
    """
    A base class pipeline classes, which provides the abstract `run` method.
    It also contains three important fields: name, consumes, produces.
    These fields could be used later for data lineage
    """
    name: str
    consumes: list[str]
    produces: dict[str, list[tuple[str, str]]]

    def __init__(self, session: DBSession):
        self.session = session
        self.logger = None

    def set_logger(self):
        self.logger = logging.getLogger(self.name)

    def run(self):
        """
        Runs the pipeline
        """
        pass

    def data_quality_check(self) -> dict[str, Any]:
        """
        Run data quality checks.
        First item in the tuple represent test success, 
        and the second item represent the error message if the test fails
        
        :return: Result for each data quality check. 
        :rtype: list[tuple[bool, str | None]]
        """
        pass

    def execute_end2end(self):
        """
        Execute the pipeline end-to-end: run the pipeline and then run data quality checks
        """
        if not self.logger:
            self.set_logger()

        self.logger.info(f"Starting pipeline: {self.name}")

        self.logger.debug("Checking input tables for pipeline")
        for input in self.consumes:
            table_exists = self.session.check_table_exists(input)
            if not table_exists:
                raise RuntimeError(f"Input table {input} does not exist")

        self.logger.debug("Making sure output tables exist")
        for output, columns in self.produces.items():
            table_exists = self.session.check_table_exists(output)
            if not table_exists:
                self.logger.info(f"Output table {output} does not exist, creating it")
                self.session.create_table(output, columns)

        self.logger.debug("Running the data transformation")
        self.run()

        self.logger.debug("Running data quality checks")
        dq_results = self.data_quality_check()
        dq_fail = False
        for check, result in dq_results.items():
            if not result["success"]:
                self.logger.error(f"Data quality check '{check}' failed: {result['details']}")
                dq_fail = True
            else:
                self.logger.debug(f"Data quality check '{check}' passed")

        if dq_fail:
            self.logger.error(f"Pipeline {self.name} failed data quality checks")
        else:
            self.logger.info(f"Pipeline {self.name} passed all data quality checks")
        
        self.logger.info("Finished pipeline")
"""
Run end-to-end tests for the pipelines.
"""

import pytest
from db_session import DBSession
from pipelines.revenue import Revenue

@pytest.fixture(scope="module")
def session(db_path: str) -> DBSession:
    return DBSession(db_path, auto_commit=True)

def test_revenue(session: DBSession):
    revenue_pipeline = Revenue(session)
    revenue_pipeline.set_logger()
    revenue_pipeline.run()
    results = revenue_pipeline.data_quality_check()

    for result in results:
        assert result[0] == True
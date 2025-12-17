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
    results = revenue_pipeline.execute_end2end()

    for _, result in results.items():
        assert result["success"] == True
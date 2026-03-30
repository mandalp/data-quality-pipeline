from src.ingest import fetch_users
from src.transform import transform_users
from expectations.users_suite import run_expectations

def test_todas_expectations_passam():
    df = transform_users(fetch_users())
    results = run_expectations(df)
    assert results["success"] == True, (
        f"Expectations falharam: {results['statistics']}"
    )
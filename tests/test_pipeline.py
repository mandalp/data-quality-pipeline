from src.ingest import from_api
from src.transform import transform_generic
from expectations.users_suite import run_expectations

def test_todas_expectations_passam():
    users = from_api("https://jsonplaceholder.typicode.com/users")
    df = transform_generic(users, "users")
    results = run_expectations(df, data_type="users")
    assert results["success"] == True, (
        f"Expectations falharam: {results['statistics']}"
    )
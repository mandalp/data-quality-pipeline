from src.ingest import fetch_users
from src.transform import transform_users
from src.load import load_to_db, save_run_metrics
from expectations.users_suite import run_expectations
import time

def run_pipeline():
    start = time.time()
    status = "success"

    try:
        raw   = fetch_users()
        df    = transform_users(raw)
        load_to_db(df)
        results = run_expectations(df)

        passed = results["statistics"]["successful_expectations"]
        failed = results["statistics"]["unsuccessful_expectations"]

        if not results["success"]:
            status = "failed"

    except Exception as e:
        passed, failed = 0, 1
        status = "failed"
        print(f"Erro no pipeline: {e}")

    duration = round(time.time() - start, 2)

    save_run_metrics({
        "rows_fetched":          len(raw) if status == "success" else 0,
        "rows_loaded":           len(df)  if status == "success" else 0,
        "expectations_passed":   passed,
        "expectations_failed":   failed,
        "duration_seconds":      duration,
        "status":                status,
    })

    print(f"[{status.upper()}] {passed} passed, {failed} failed — {duration}s")

if __name__ == "__main__":
    run_pipeline()
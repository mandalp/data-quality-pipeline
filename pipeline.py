from config.sources import SOURCES
from src.ingest import from_api, from_csv
from src.transform import transform_generic
from src.load import load_to_db, save_run_metrics
from src.alerts import alert_on_failure
from expectations.users_suite import run_expectations
import time

INGESTORS = {
    "api": lambda cfg: from_api(cfg["url"]),
    "csv": lambda cfg: from_csv(cfg["filepath"]),
}

def run_source(name: str, config: dict):
    start = time.time()
    print(f"\n--- Processando fonte: {name} ---")

    raw     = INGESTORS[config["type"]](config)
    df      = transform_generic(raw, name)  # Usa transformação genérica
    load_to_db(df, table=config["table"])
    results = run_expectations(df, data_type=name)  # Passa o tipo de dado
    alert_on_failure(results, pipeline_name=name)

    save_run_metrics({
        "source":               name,
        "rows_fetched":         len(raw),
        "rows_loaded":          len(df),
        "expectations_passed":  results["statistics"]["successful_expectations"],
        "expectations_failed":  results["statistics"]["unsuccessful_expectations"],
        "duration_seconds":     round(time.time() - start, 2),
        "status":               "success" if results["success"] else "failed",
    })

def run_pipeline(sources=None):
    # sem argumento = roda todas as fontes
    targets = sources or list(SOURCES.keys())
    for name in targets:
        run_source(name, SOURCES[name])

if __name__ == "__main__":
    import sys
    # python pipeline.py users posts
    # python pipeline.py  ← roda todas
    sources = sys.argv[1:] or None
    run_pipeline(sources)
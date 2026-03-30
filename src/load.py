from sqlalchemy import create_engine
import pandas as pd
import json
from datetime import datetime


DB_PATH = "sqlite:///pipeline.db"

def load_to_db(df: pd.DataFrame, table: str = "users"):
    engine = create_engine(DB_PATH)
    
    try:
        # Converte colunas complexas para JSON strings
        df_copy = df.copy()
        if 'address' in df_copy.columns:
            df_copy['address'] = df_copy['address'].apply(json.dumps)
        if 'company' in df_copy.columns:
            df_copy['company'] = df_copy['company'].apply(json.dumps)
        
        # if_exists="replace" — apaga e recria a cada execução (idempotente)
        df_copy.to_sql(table, engine, if_exists="replace", index=False)
        print(f"Carregados {len(df_copy)} registros na tabela '{table}'")
    finally:
        engine.dispose()

def read_from_db(table: str = "users") -> pd.DataFrame:
    engine = create_engine(DB_PATH)
    
    try:
        df = pd.read_sql(f"SELECT * FROM {table}", engine)
        
        # Converte JSON strings de volta para dicionários
        if 'address' in df.columns:
            df['address'] = df['address'].apply(json.loads)
        if 'company' in df.columns:
            df['company'] = df['company'].apply(json.loads)
            
        return df
    finally:
        engine.dispose()

def save_run_metrics(metrics: dict):
    """
    Salva métricas de cada execução do pipeline.
    metrics = {
        'source': 'users',
        'rows_fetched': 10,
        'rows_loaded': 10,
        'expectations_passed': 12,
        'expectations_failed': 0,
        'duration_seconds': 2.4,
        'status': 'success'  # ou 'failed'
    }
    """
    from sqlalchemy import text
    engine = create_engine(DB_PATH)
    
    try:
        # Dropa e recria a tabela para garantir schema correto
        with engine.connect() as conn:
            conn.execute(text("DROP TABLE IF EXISTS pipeline_runs"))
            conn.execute(text("""
                CREATE TABLE pipeline_runs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    run_at TEXT NOT NULL,
                    source TEXT,
                    rows_fetched INTEGER,
                    rows_loaded INTEGER,
                    expectations_passed INTEGER,
                    expectations_failed INTEGER,
                    duration_seconds REAL,
                    status TEXT
                )
            """))
            conn.commit()
        
        df = pd.DataFrame([{
            "run_at": datetime.utcnow().isoformat(),
            **metrics
        }])
        df.to_sql("pipeline_runs", engine, if_exists="append", index=False)
        print(f"Métricas salvas: {metrics['source']} - {metrics['status']}")
    finally:
        engine.dispose()
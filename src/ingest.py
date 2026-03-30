import requests
import pandas as pd


def from_api(url: str) -> list:
    """Fonte 1 — API REST"""
    response = requests.get(url)
    response.raise_for_status()
    return response.json()


def from_csv(filepath: str) -> list:
    """Fonte 2 — arquivo CSV"""
    df = pd.read_csv(filepath)
    return df.to_dict(orient="records")
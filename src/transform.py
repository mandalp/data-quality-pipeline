import re
import pandas as pd

def _transform_users_data(data: list) -> pd.DataFrame:
    """Transforma dados de usuários"""
    df = pd.DataFrame(data)

    # 1. emailDomain — extrai domínio: "Sincere@april.biz" → "april.biz"
    if 'email' in df.columns:
        df["emailDomain"] = df["email"].str.replace(
            r"^[^@]+@", "", regex=True
        )

    # 2. phoneDigits — só dígitos: "1-770-736-8031 x56442" → "17707368031"
    if 'phone' in df.columns:
        df["phoneDigits"] = df["phone"].str.replace(
            r"\D", "", regex=True
        )

    # 3. companyKey — slug: "Romaguera-Crona" → "romaguera-crona"
    if 'company' in df.columns:
        df["companyKey"] = df["company"].apply(
            lambda c: re.sub(
                r"\s+", "-",
                re.sub(r"[^a-z0-9\s-]", "", c["name"].lower()).strip()
            )
        )

    return df

def _transform_posts_data(data: list) -> pd.DataFrame:
    """Transforma dados de posts"""
    df = pd.DataFrame(data)
    
    # Transformações específicas para posts
    if 'title' in df.columns:
        df["titleLength"] = df["title"].str.len()
        df["titleWordCount"] = df["title"].str.split().str.len()
    
    if 'body' in df.columns:
        df["bodyLength"] = df["body"].str.len()
        df["bodyWordCount"] = df["body"].str.split().str.len()
    
    if 'title' in df.columns and 'body' in df.columns:
        df["totalLength"] = df["titleLength"] + df["bodyLength"]
    
    return df

def transform_generic(data: list, data_type: str) -> pd.DataFrame:
    """Função genérica que escolhe a transformação adequada"""
    if data_type == "users":
        return _transform_users_data(data)
    elif data_type == "posts":
        return _transform_posts_data(data)
    else:
        # Para outros tipos, apenas converte para DataFrame
        return pd.DataFrame(data)

# Mantém compatibilidade com o código anterior
def transform_users(data: list) -> pd.DataFrame:
    return _transform_users_data(data)
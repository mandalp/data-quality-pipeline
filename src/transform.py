import re
import pandas as pd

def transform_users(users: list) -> pd.DataFrame:
    df = pd.DataFrame(users)

    # 1. emailDomain — extrai domínio: "Sincere@april.biz" → "april.biz"
    df["emailDomain"] = df["email"].str.replace(
        r"^[^@]+@", "", regex=True
    )

    # 2. phoneDigits — só dígitos: "1-770-736-8031 x56442" → "17707368031"
    df["phoneDigits"] = df["phone"].str.replace(
        r"\D", "", regex=True
    )

    # 3. companyKey — slug: "Romaguera-Crona" → "romaguera-crona"
    df["companyKey"] = df["company"].apply(
        lambda c: re.sub(
            r"\s+", "-",
            re.sub(r"[^a-z0-9\s-]", "", c["name"].lower()).strip()
        )
    )

    return df
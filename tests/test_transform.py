import pytest
from src.ingest import from_api
from src.transform import transform_generic

@pytest.fixture(scope="module")
def df():
    users = from_api("https://jsonplaceholder.typicode.com/users")
    return transform_generic(users, "users")

def test_colunas_transformadas_existem(df):
    for col in ["emailDomain", "phoneDigits", "companyKey"]:
        assert col in df.columns

def test_email_domain_sem_arroba(df):
    assert df["emailDomain"].str.contains("@").sum() == 0

def test_email_domain_tem_ponto(df):
    assert df["emailDomain"].str.contains(r"\.", regex=True).all()

def test_phone_digits_so_numeros(df):
    assert df["phoneDigits"].str.match(r"^\d+$").all()

def test_phone_digits_tamanho_minimo(df):
    assert (df["phoneDigits"].str.len() >= 7).all()

def test_company_key_formato_slug(df):
    assert df["companyKey"].str.match(r"^[a-z0-9-]+$").all()

def test_company_key_unico(df):
    assert df["companyKey"].is_unique

def test_sem_nulos(df):
    for col in ["emailDomain", "phoneDigits", "companyKey"]:
        assert df[col].notna().all(), f"{col} tem valores nulos"
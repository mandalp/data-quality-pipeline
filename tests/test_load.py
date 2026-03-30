import pytest
from src.ingest import from_api
from src.transform import transform_generic
from src.load import load_to_db, read_from_db


@pytest.fixture(scope="module")
def df_carregado():
    users = from_api("https://jsonplaceholder.typicode.com/users")
    df = transform_generic(users, "users")
    load_to_db(df)
    return read_from_db()


def test_banco_tem_10_registros(df_carregado):
    assert len(df_carregado) == 10


def test_colunas_transformadas_no_banco(df_carregado):
    for col in ["emailDomain", "phoneDigits", "companyKey"]:
        assert col in df_carregado.columns


def test_idempotencia():
    # rodar 2x não duplica os dados
    users = from_api("https://jsonplaceholder.typicode.com/users")
    df = transform_generic(users, "users")
    load_to_db(df)
    load_to_db(df)
    resultado = read_from_db()
    assert len(resultado) == 10
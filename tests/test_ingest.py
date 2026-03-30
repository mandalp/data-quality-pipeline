import pytest
from src.ingest import from_api

@pytest.fixture(scope="module")
def users():
    return from_api("https://jsonplaceholder.typicode.com/users")

def test_retorna_lista(users):
    assert isinstance(users, list)

def test_retorna_10_usuarios(users):
    assert len(users) == 10

def test_campos_obrigatorios_existem(users):
    campos = ["id", "name", "username", "email", "phone"]
    for user in users:
        for campo in campos:
            assert campo in user, f"campo '{campo}' ausente em {user['name']}"

def test_id_e_inteiro(users):
    for user in users:
        assert isinstance(user["id"], int)

def test_email_tem_arroba(users):
    for user in users:
        assert "@" in user["email"], f"email inválido: {user['email']}"
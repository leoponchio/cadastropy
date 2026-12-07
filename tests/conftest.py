import pytest

from app import create_app, db


@pytest.fixture
def app():
    app = create_app("testing")
    with app.app_context():
        db.drop_all()
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def dados_validos():
    return {
        "nome": "Maria da Silva",
        "cpf": "529.982.247-25",
        "email": "maria@exemplo.com",
        "telefone": "(64) 99999-0000",
        "data_nascimento": "1990-05-10",
        "cep": "75830-000",
        "logradouro": "Rua 1",
        "numero": "100",
        "bairro": "Centro",
        "cidade": "Mineiros",
        "uf": "GO",
        "observacoes": "",
    }

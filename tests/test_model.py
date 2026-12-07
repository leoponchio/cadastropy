"""Testes unitários do MODEL (regras de negócio e validação)."""
import pytest

from app import db
from app.models.cliente import (Cliente, ValidacaoError, cpf_valido, formatar_cpf,
                                formatar_telefone)


# ---------- funções auxiliares ----------
@pytest.mark.parametrize("cpf", ["529.982.247-25", "52998224725", "111.444.777-35"])
def test_cpf_valido_aceita_cpfs_corretos(cpf):
    assert cpf_valido(cpf)


@pytest.mark.parametrize("cpf", ["", "123", "111.111.111-11", "529.982.247-26", "abcdefghijk"])
def test_cpf_valido_rejeita_cpfs_incorretos(cpf):
    assert not cpf_valido(cpf)


def test_formatacoes():
    assert formatar_cpf("52998224725") == "529.982.247-25"
    assert formatar_telefone("64999990000") == "(64) 99999-0000"
    assert formatar_telefone("6436610000") == "(64) 3661-0000"


# ---------- criação ----------
def test_criar_cliente_salva_dados_normalizados(app, dados_validos):
    dados_validos["email"] = "  MARIA@Exemplo.COM "
    dados_validos["nome"] = "  Maria   da  Silva "
    c = Cliente.criar(dados_validos)
    assert c.id is not None
    assert c.cpf == "52998224725"
    assert c.telefone == "64999990000"
    assert c.cep == "75830000"
    assert c.email == "maria@exemplo.com"
    assert c.nome == "Maria da Silva"


def test_campos_opcionais_vazios_viram_nulos(app, dados_validos):
    for campo in ["data_nascimento", "cep", "logradouro", "numero", "bairro", "cidade", "uf"]:
        dados_validos[campo] = ""
    c = Cliente.criar(dados_validos)
    assert c.data_nascimento is None and c.cep is None and c.uf is None


@pytest.mark.parametrize("campo,valor", [
    ("nome", "Al"),
    ("cpf", "123.456.789-00"),
    ("email", "maria@"),
    ("telefone", "9999"),
    ("data_nascimento", "2999-01-01"),
    ("cep", "123"),
    ("uf", "XX"),
])
def test_validacao_rejeita_campo_invalido(app, dados_validos, campo, valor):
    dados_validos[campo] = valor
    with pytest.raises(ValidacaoError) as erro:
        Cliente.criar(dados_validos)
    assert campo in erro.value.erros


def test_campos_obrigatorios(app):
    with pytest.raises(ValidacaoError) as erro:
        Cliente.criar({})
    assert {"nome", "cpf", "email", "telefone"} <= set(erro.value.erros)


def test_cpf_duplicado_nao_e_aceito(app, dados_validos):
    Cliente.criar(dados_validos)
    dados_validos["email"] = "outra@exemplo.com"
    with pytest.raises(ValidacaoError) as erro:
        Cliente.criar(dados_validos)
    assert "cpf" in erro.value.erros


def test_email_duplicado_nao_e_aceito(app, dados_validos):
    Cliente.criar(dados_validos)
    dados_validos["cpf"] = "111.444.777-35"
    with pytest.raises(ValidacaoError) as erro:
        Cliente.criar(dados_validos)
    assert "email" in erro.value.erros


# ---------- atualização / exclusão ----------
def test_atualizar_mantendo_proprio_cpf(app, dados_validos):
    c = Cliente.criar(dados_validos)
    dados_validos["nome"] = "Maria Souza"
    c.atualizar(dados_validos)
    assert db.session.get(Cliente, c.id).nome == "Maria Souza"


def test_excluir_cliente(app, dados_validos):
    c = Cliente.criar(dados_validos)
    c.excluir()
    assert Cliente.query.count() == 0


# ---------- busca ----------
def test_busca_por_nome_cpf_e_cidade(app, dados_validos):
    Cliente.criar(dados_validos)
    outro = dict(dados_validos, nome="João Pereira", cpf="111.444.777-35",
                 email="joao@exemplo.com", cidade="Rio Verde")
    Cliente.criar(outro)
    assert Cliente.buscar("maria").total == 1
    assert Cliente.buscar("11144477735").total == 1
    assert Cliente.buscar("rio verde").total == 1
    assert Cliente.buscar("").total == 2
    assert Cliente.buscar("inexistente").total == 0

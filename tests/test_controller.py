"""Testes de integração do CONTROLLER + VIEW (rotas HTTP)."""
from app import db
from app.models.cliente import Cliente


def test_raiz_redireciona_para_lista(client):
    resp = client.get("/")
    assert resp.status_code == 302 and resp.headers["Location"].endswith("/clientes")


def test_lista_vazia_mostra_mensagem(client):
    resp = client.get("/clientes")
    assert resp.status_code == 200
    assert "Nenhum cliente cadastrado ainda" in resp.get_data(as_text=True)


def test_formulario_novo_abre(client):
    resp = client.get("/clientes/novo")
    assert resp.status_code == 200
    assert "Novo cliente" in resp.get_data(as_text=True)


def test_cadastro_valido_redireciona_e_mostra_sucesso(client, dados_validos):
    resp = client.post("/clientes/novo", data=dados_validos, follow_redirects=True)
    html = resp.get_data(as_text=True)
    assert resp.status_code == 200
    assert "cadastrado com sucesso" in html
    assert "529.982.247-25" in html
    assert Cliente.query.count() == 1


def test_cadastro_invalido_mostra_erros_e_mantem_dados(client, dados_validos):
    dados_validos["cpf"] = "123.456.789-00"
    resp = client.post("/clientes/novo", data=dados_validos)
    html = resp.get_data(as_text=True)
    assert resp.status_code == 422
    assert "CPF inválido" in html
    assert "Maria da Silva" in html  # o usuário não perde o que digitou
    assert Cliente.query.count() == 0


def test_editar_cliente(client, dados_validos):
    c = Cliente.criar(dados_validos)
    assert client.get(f"/clientes/{c.id}/editar").status_code == 200
    dados_validos["telefone"] = "(64) 3661-0000"
    resp = client.post(f"/clientes/{c.id}/editar", data=dados_validos, follow_redirects=True)
    assert "atualizados com sucesso" in resp.get_data(as_text=True)
    assert db.session.get(Cliente, c.id).telefone == "6436610000"


def test_excluir_cliente(client, dados_validos):
    c = Cliente.criar(dados_validos)
    resp = client.post(f"/clientes/{c.id}/excluir", follow_redirects=True)
    assert "excluído" in resp.get_data(as_text=True)
    assert Cliente.query.count() == 0


def test_excluir_exige_post(client, dados_validos):
    c = Cliente.criar(dados_validos)
    assert client.get(f"/clientes/{c.id}/excluir").status_code == 405
    assert Cliente.query.count() == 1


def test_cliente_inexistente_retorna_404(client):
    resp = client.get("/clientes/9999")
    assert resp.status_code == 404
    assert "não existe" in resp.get_data(as_text=True)


def test_busca_na_lista(client, dados_validos):
    Cliente.criar(dados_validos)
    html = client.get("/clientes?q=maria").get_data(as_text=True)
    assert "Maria da Silva" in html
    html = client.get("/clientes?q=zzz").get_data(as_text=True)
    assert "Nenhum cliente encontrado" in html


def test_paginacao(client, app, dados_validos):
    from app.models.cliente import cpf_valido
    # gera 12 CPFs válidos
    criados = 0
    base = 100000000
    while criados < 12:
        nove = str(base)
        for d1 in range(10):
            for d2 in range(10):
                cpf = f"{nove}{d1}{d2}"
                if cpf_valido(cpf):
                    Cliente.criar(dict(dados_validos, cpf=cpf, email=f"c{criados}@ex.com",
                                       nome=f"Cliente {criados:02d}"))
                    criados += 1
                    break
            else:
                continue
            break
        base += 1
    html = client.get("/clientes").get_data(as_text=True)
    assert "Página 1 de 2" in html
    html = client.get("/clientes?pagina=2").get_data(as_text=True)
    assert "Página 2 de 2" in html

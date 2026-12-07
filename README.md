# Sistema de Cadastro de Clientes

Aplicação web para cadastrar, pesquisar, editar e excluir clientes, com validação de CPF, bloqueio de duplicidade e preenchimento do endereço pelo CEP.

Projeto Integrador Transdisciplinar em Engenharia de Software II.

**Sistema no ar:** **[colar o link do Render]**
**Vídeo de apresentação:** **[colar o link do vídeo]**

![Lista de clientes](docs/telas/01-lista.png)

## Tecnologias

| Camada | Tecnologia |
|---|---|
| Front-end | HTML5, CSS3, JavaScript (sem frameworks) |
| Back-end | Python 3 + Flask, padrão MVC |
| Banco de dados | PostgreSQL (via SQLAlchemy) |
| Testes | Pytest (35 testes de unidade e integração) |
| Hospedagem | Render (web service + PostgreSQL) |
| Modo de codificação | Tradicional |

## Funcionalidades

- Cadastro com validação de CPF (dígitos verificadores), e-mail, telefone, CEP, UF e data de nascimento
- CPF e e-mail únicos, garantidos na aplicação e no banco
- Máscaras automáticas e busca de endereço pelo CEP (ViaCEP)
- Listagem em ordem alfabética com paginação
- Pesquisa por nome, CPF, e-mail, telefone ou cidade
- Edição e exclusão com confirmação
- Mensagens de erro ao lado de cada campo, sem perder o que foi digitado
- Layout responsivo (computador e celular)

## Estrutura do repositório

```
cadastro-clientes/
├── app/
│   ├── models/cliente.py              # MODEL: entidade, validações, CRUD
│   ├── controllers/cliente_controller.py  # CONTROLLER: rotas
│   ├── views/                         # VIEW: templates HTML
│   └── static/                        # CSS e JavaScript
├── database/
│   ├── schema.sql                     # projeto físico do banco
│   └── dados_exemplo.sql
├── tests/                             # testes Pytest
├── docs/
│   ├── 1-planejamento/                # Situação 1: escopo, requisitos, UML, IHC
│   ├── 2-banco-de-dados/              # Situação 1: modelos e dicionário de dados
│   ├── 3-testes/                      # Situação 3: plano de testes, formulário, laudo
│   ├── telas/                         # prints do sistema
│   ├── manual-de-uso.md
│   ├── roteiros-dos-videos.md
│   └── publicacao-github-e-render.md
├── render.yaml                        # configuração de hospedagem
├── requirements.txt
└── run.py
```

## Documentação

| Situação | Documento |
|---|---|
| 1. Planejamento revisado | [Escopo e requisitos](docs/1-planejamento/escopo-e-requisitos.md) · [Diagramas UML](docs/1-planejamento/diagramas-uml.md) · [Interface (IHC)](docs/1-planejamento/interface-ihc.md) |
| 1. Banco de dados | [Modelos conceitual, lógico, físico e dicionário de dados](docs/2-banco-de-dados/projeto-banco-de-dados.md) |
| 2. Codificação | [Manual de uso](docs/manual-de-uso.md) · [Como publicar](docs/publicacao-github-e-render.md) |
| 3. Testes | [Plano e relatório de testes](docs/3-testes/plano-e-relatorio-de-testes.md) · [Formulário dos testadores](docs/3-testes/modelo-formulario-testadores.md) · [Laudo de qualidade](docs/3-testes/laudo-de-qualidade.md) |

## Como rodar localmente

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export DATABASE_URL="postgresql://postgres:SUA_SENHA@localhost:5432/cadastro_clientes"
python run.py
```

Acesse http://127.0.0.1:5000

## Testes

```bash
pytest -v
```

Por padrão os testes usam SQLite em memória. Para rodar contra PostgreSQL, defina `TEST_DATABASE_URL`.

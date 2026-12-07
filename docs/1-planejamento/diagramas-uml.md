# Diagramas UML

Os diagramas estão em Mermaid, que o GitHub desenha automaticamente ao abrir este arquivo.

## 1. Diagrama de casos de uso

```mermaid
flowchart LR
    U((Usuário))
    subgraph Sistema de Cadastro de Clientes
        UC1([UC01 Cadastrar cliente])
        UC2([UC02 Listar clientes])
        UC3([UC03 Pesquisar cliente])
        UC4([UC04 Visualizar cliente])
        UC5([UC05 Editar cliente])
        UC6([UC06 Excluir cliente])
        UC7([UC07 Buscar endereço pelo CEP])
        UC8([Validar dados])
    end
    VIACEP[[API ViaCEP]]
    U --- UC1
    U --- UC2
    U --- UC3
    U --- UC4
    U --- UC5
    U --- UC6
    UC1 -. include .-> UC8
    UC5 -. include .-> UC8
    UC1 -. extend .-> UC7
    UC5 -. extend .-> UC7
    UC7 --- VIACEP
```

### Descrição do caso de uso principal: UC01 Cadastrar cliente

| Item | Descrição |
|---|---|
| Ator | Usuário |
| Pré-condição | Nenhuma |
| Fluxo principal | 1. Usuário clica em "Novo cliente". 2. Sistema exibe o formulário. 3. Usuário preenche os dados. 4. (Opcional) Ao sair do campo CEP, o sistema preenche o endereço. 5. Usuário clica em "Cadastrar cliente". 6. Sistema valida os dados (RN01 a RN08). 7. Sistema grava o cliente e mostra a ficha com a mensagem "Cliente cadastrado com sucesso". |
| Fluxo alternativo A (dados inválidos) | 6a. Sistema mantém o que foi digitado, destaca os campos com erro e explica cada problema. Volta ao passo 3. |
| Fluxo alternativo B (CPF ou e-mail repetido) | 6b. Sistema informa que já existe cliente com aquele CPF ou e-mail. Volta ao passo 3. |
| Fluxo alternativo C (CEP não encontrado) | 4a. Sistema avisa que o CEP não foi encontrado e o usuário preenche o endereço manualmente. |
| Pós-condição | Cliente gravado no banco de dados |

## 2. Diagrama de classes

```mermaid
classDiagram
    direction LR
    class Cliente {
        +int id
        +String nome
        +String cpf
        +String email
        +String telefone
        +Date data_nascimento
        +String cep
        +String logradouro
        +String numero
        +String bairro
        +String cidade
        +String uf
        +String observacoes
        +bool ativo
        +DateTime criado_em
        +DateTime atualizado_em
        +criar(dados) Cliente$
        +buscar(termo, pagina, por_pagina) Paginacao$
        +limpar(dados) dict$
        +validar(dados, id_atual)$
        +atualizar(dados) Cliente
        +excluir()
        +cpf_formatado() String
        +telefone_formatado() String
        +endereco_completo() String
    }
    class ValidacaoError {
        +dict erros
    }
    class ClienteController {
        +listar()
        +novo()
        +detalhar(id)
        +editar(id)
        +excluir(id)
    }
    ClienteController ..> Cliente : usa
    Cliente ..> ValidacaoError : lança
```

## 3. Diagrama de sequência: cadastrar cliente

```mermaid
sequenceDiagram
    actor U as Usuário
    participant V as View (form.html)
    participant C as ClienteController
    participant M as Cliente (Model)
    participant BD as PostgreSQL
    U->>V: Preenche o formulário e clica em "Cadastrar"
    V->>C: POST /clientes/novo
    C->>M: Cliente.criar(dados)
    M->>M: limpar(dados)
    M->>BD: SELECT (CPF ou e-mail já existem?)
    BD-->>M: resultado
    alt Dados válidos
        M->>BD: INSERT INTO clientes
        BD-->>M: id gerado
        M-->>C: cliente
        C-->>U: Redireciona para a ficha + "Cliente cadastrado com sucesso!"
    else Dados inválidos
        M-->>C: ValidacaoError(erros)
        C-->>V: Reexibe formulário (HTTP 422) com os erros
        V-->>U: Campos destacados em vermelho com a explicação
    end
```

## 4. Diagrama de atividades: excluir cliente

```mermaid
flowchart TD
    A([Início]) --> B[Usuário abre a ficha do cliente]
    B --> C[Clica em Excluir]
    C --> D{Confirma na janela de confirmação?}
    D -- Não --> E[Janela fecha, nada é alterado] --> Z([Fim])
    D -- Sim --> F[Sistema envia POST /clientes/id/excluir]
    F --> G{Cliente existe?}
    G -- Não --> H[Página 404: cliente não existe] --> Z
    G -- Sim --> I[Remove do banco]
    I --> J[Volta à lista com a mensagem Cliente excluído] --> Z
```

## 5. Arquitetura (padrão MVC)

```mermaid
flowchart LR
    U[Usuário no navegador] -- requisição HTTP --> R[Router Flask]
    R --> C[Controller<br/>cliente_controller.py]
    C <--> M[Model<br/>cliente.py]
    M <--> BD[(PostgreSQL)]
    C --> V[View<br/>templates HTML + CSS + JS]
    V -- HTML --> U
```

| Camada | Arquivos | Responsabilidade |
|---|---|---|
| Model | `app/models/cliente.py` | Entidade Cliente, validações, regras de negócio e acesso ao banco |
| View | `app/views/`, `app/static/` | Telas em HTML (Jinja2), estilos CSS, máscaras e busca de CEP em JavaScript |
| Controller | `app/controllers/cliente_controller.py` | Recebe a requisição, chama o Model e escolhe a View |

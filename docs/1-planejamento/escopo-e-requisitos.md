# Escopo e requisitos (revisão da PIT I)

## 1. Visão geral

O **Sistema de Cadastro de Clientes** é uma aplicação web para pequenas empresas e profissionais autônomos que precisam manter uma base organizada de clientes, com dados pessoais, contato e endereço, sem depender de planilhas soltas ou cadernos.

**Problema:** cadastros em planilha ou papel acumulam registros duplicados, CPFs e telefones digitados errado e dificultam encontrar um cliente rapidamente.

**Solução:** um sistema simples, acessível pelo navegador (computador ou celular), que valida os dados no momento do cadastro, impede duplicidade e permite pesquisar qualquer cliente em segundos.

## 2. Revisão em relação à PIT I (ciclo de melhoria contínua)

| Item | Situação na PIT I | Ajuste feito na PIT II |
|---|---|---|
| Escopo | **[preencher com o que estava previsto na PIT I]** | Escopo fechado no CRUD completo de clientes com pesquisa e paginação |
| Validação de dados | **[preencher]** | Validação de CPF pelos dígitos verificadores, e-mail, telefone, CEP, UF e data de nascimento |
| Duplicidade | **[preencher]** | CPF e e-mail passaram a ser únicos (regra no sistema e no banco) |
| Endereço | **[preencher]** | Preenchimento automático pelo CEP (API pública ViaCEP) |
| Exclusão | **[preencher]** | Exclusão pede confirmação, evitando apagar por engano |
| Banco de dados | **[preencher]** | PostgreSQL, com restrições de domínio (CHECK) e índice na coluna nome |
| Interface | **[preencher]** | Layout responsivo, mensagens de erro ao lado de cada campo, trilha de navegação |

## 3. Atores

| Ator | Descrição |
|---|---|
| Usuário (atendente/operador) | Pessoa da empresa que cadastra, consulta, altera e exclui clientes |

## 4. Requisitos funcionais

| Código | Requisito | Prioridade |
|---|---|---|
| RF01 | Cadastrar cliente com nome, CPF, e-mail, telefone, data de nascimento, endereço e observações | Alta |
| RF02 | Listar clientes em ordem alfabética, com paginação de 10 em 10 | Alta |
| RF03 | Pesquisar clientes por nome, CPF, e-mail, telefone ou cidade | Alta |
| RF04 | Visualizar todos os dados de um cliente | Alta |
| RF05 | Editar os dados de um cliente | Alta |
| RF06 | Excluir cliente, com confirmação prévia | Alta |
| RF07 | Preencher rua, bairro, cidade e UF automaticamente a partir do CEP | Média |
| RF08 | Exibir mensagens de sucesso e de erro após cada operação | Alta |

## 5. Requisitos não funcionais

| Código | Requisito | Categoria |
|---|---|---|
| RNF01 | Funcionar nos navegadores atuais (Chrome, Edge, Firefox, Safari), no computador e no celular | Portabilidade |
| RNF02 | Interface em português, com campos obrigatórios marcados e erros explicados em linguagem simples | Usabilidade |
| RNF03 | Dados armazenados em PostgreSQL | Tecnologia |
| RNF04 | Back-end em Python (Flask), organizado no padrão MVC | Manutenibilidade |
| RNF05 | Cobertura de testes automatizados (Pytest) para regras de negócio e rotas | Testabilidade |
| RNF06 | Telas devem carregar em menos de 2 segundos com até 1.000 clientes | Desempenho |
| RNF07 | Exclusão só por requisição POST, nunca por um simples link | Segurança |

## 6. Regras de negócio

| Código | Regra |
|---|---|
| RN01 | Nome, CPF, e-mail e telefone são obrigatórios |
| RN02 | O CPF deve ser válido pelos dígitos verificadores; CPFs com todos os dígitos iguais são recusados |
| RN03 | Não pode haver dois clientes com o mesmo CPF |
| RN04 | Não pode haver dois clientes com o mesmo e-mail |
| RN05 | Telefone deve ter DDD + número (10 ou 11 dígitos) |
| RN06 | Data de nascimento não pode estar no futuro |
| RN07 | CPF, telefone e CEP são gravados só com números; a formatação é aplicada apenas na tela |
| RN08 | E-mail é gravado em letras minúsculas, e espaços extras do nome são removidos |

## 7. Fora do escopo (versões futuras)

- Login e controle de acesso por usuário
- Exportação da lista para Excel/PDF
- Histórico de compras ou atendimentos do cliente

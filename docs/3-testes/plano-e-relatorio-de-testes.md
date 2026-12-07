# Plano e relatório de testes

## 1. Verificação e validação

- **Verificação** ("estamos construindo do jeito certo?"): conferir se o código segue a especificação. Feita com revisão do código contra os requisitos e com os testes automatizados (unitários e de integração).
- **Validação** ("construímos o produto certo?"): conferir se o sistema atende quem vai usar. Feita com os testes de sistema roteirizados (seção 4) e com o teste de aceitação por 5 colegas (formulário e laudo).

## 2. Níveis de teste (Modelo V)

| Fase do desenvolvimento | Nível de teste correspondente | Como foi feito |
|---|---|---|
| Requisitos | Teste de aceitação | 5 colegas usando o sistema publicado (ver `modelo-formulario-testadores.md`) |
| Análise | Teste de sistema | Roteiro manual da seção 4, executado no sistema publicado |
| Arquitetura | Teste de integração | `tests/test_controller.py`: requisição HTTP > Controller > Model > banco > View |
| Código | Teste unitário | `tests/test_model.py`: validações e regras de negócio do Model |

## 3. Testes automatizados (Pytest)

Como executar:

```bash
pytest -v
# Para rodar contra um PostgreSQL de testes em vez do SQLite em memória:
TEST_DATABASE_URL=postgresql://usuario:senha@localhost/cadastro_testes pytest -v
```

Resultado da última execução: **35 testes, 35 aprovados** (executado em SQLite em memória e em PostgreSQL 16).

| Arquivo | Teste | O que verifica | Regra |
|---|---|---|---|
| test_model.py | test_cpf_valido_aceita_cpfs_corretos (3 casos) | CPFs válidos, com e sem máscara | RN02 |
| test_model.py | test_cpf_valido_rejeita_cpfs_incorretos (5 casos) | Vazio, curto, dígitos iguais, dígito verificador errado, letras | RN02 |
| test_model.py | test_formatacoes | Máscara de CPF, celular e fixo | RN07 |
| test_model.py | test_criar_cliente_salva_dados_normalizados | Grava só dígitos, e-mail em minúsculas, nome sem espaços extras | RN07, RN08 |
| test_model.py | test_campos_opcionais_vazios_viram_nulos | Campos opcionais em branco ficam NULL no banco | RF01 |
| test_model.py | test_validacao_rejeita_campo_invalido (7 casos) | Nome curto, CPF, e-mail, telefone, data futura, CEP e UF inválidos | RN01 a RN06 |
| test_model.py | test_campos_obrigatorios | Formulário vazio aponta os 4 campos obrigatórios | RN01 |
| test_model.py | test_cpf_duplicado_nao_e_aceito | Segundo cadastro com o mesmo CPF é recusado | RN03 |
| test_model.py | test_email_duplicado_nao_e_aceito | Segundo cadastro com o mesmo e-mail é recusado | RN04 |
| test_model.py | test_atualizar_mantendo_proprio_cpf | Editar um cliente sem trocar o CPF não acusa duplicidade | RF05 |
| test_model.py | test_excluir_cliente | Cliente some do banco | RF06 |
| test_model.py | test_busca_por_nome_cpf_e_cidade | Pesquisa por nome, CPF, cidade, vazia e sem resultado | RF03 |
| test_controller.py | test_raiz_redireciona_para_lista | `/` leva para `/clientes` | RF02 |
| test_controller.py | test_lista_vazia_mostra_mensagem | Lista vazia mostra orientação | RF08 |
| test_controller.py | test_formulario_novo_abre | Tela de cadastro abre | RF01 |
| test_controller.py | test_cadastro_valido_redireciona_e_mostra_sucesso | Fluxo completo de cadastro | RF01, RF08 |
| test_controller.py | test_cadastro_invalido_mostra_erros_e_mantem_dados | Erro aparece e o que foi digitado não se perde (HTTP 422) | RF08 |
| test_controller.py | test_editar_cliente | Fluxo completo de edição | RF05 |
| test_controller.py | test_excluir_cliente | Fluxo completo de exclusão | RF06 |
| test_controller.py | test_excluir_exige_post | Excluir por link (GET) é bloqueado (HTTP 405) | RNF07 |
| test_controller.py | test_cliente_inexistente_retorna_404 | Página de erro amigável | RF08 |
| test_controller.py | test_busca_na_lista | Pesquisa pela tela, com e sem resultado | RF03 |
| test_controller.py | test_paginacao | 12 clientes geram 2 páginas | RF02 |

## 4. Teste de sistema (roteiro manual)

Executar no sistema publicado e marcar o resultado.

| Nº | Passos | Resultado esperado | OK? |
|---|---|---|---|
| 1 | Abrir o endereço do sistema | Lista de clientes aparece | |
| 2 | Clicar em "+ Novo cliente", preencher tudo corretamente e salvar | Ficha do cliente com mensagem verde de sucesso | |
| 3 | Cadastrar de novo com o mesmo CPF | Erro "Já existe um cliente cadastrado com este CPF" | |
| 4 | Digitar CPF 123.456.789-00 | Erro "CPF inválido" | |
| 5 | Digitar o CEP 75830-000 e sair do campo | Cidade "Mineiros" e UF "GO" preenchidas | |
| 6 | Digitar um CEP inexistente (00000-000) | Aviso "CEP não encontrado" | |
| 7 | Pesquisar parte de um nome | Só os clientes correspondentes aparecem | |
| 8 | Editar o telefone de um cliente | Mensagem de sucesso e telefone novo na ficha | |
| 9 | Clicar em Excluir e depois em Cancelar | Cliente continua cadastrado | |
| 10 | Clicar em Excluir e confirmar | Volta à lista com "Cliente excluído" | |
| 11 | Acessar /clientes/99999 | Página 404 amigável | |
| 12 | Abrir o sistema no celular | Layout se ajusta à tela, sem rolagem lateral | |

# Interface (IHC)

## Mapa de navegação

```mermaid
flowchart LR
    L[Lista de clientes] -->|+ Novo cliente| N[Formulário: novo]
    L -->|clicar no nome| D[Ficha do cliente]
    L -->|Editar| E[Formulário: editar]
    D -->|Editar| E
    D -->|Excluir| X{{Janela de confirmação}}
    X -->|Sim, excluir| L
    N -->|salvou| D
    E -->|salvou| D
    N -->|Cancelar| L
    E -->|Cancelar| D
```

## Telas

| Tela | Rota | Prints |
|---|---|---|
| Lista de clientes (com pesquisa e paginação) | `/clientes` | `docs/telas/01-lista.png` |
| Novo cliente | `/clientes/novo` | `docs/telas/02-novo.png` |
| Formulário com erros de validação | `/clientes/novo` | `docs/telas/03-erros.png` |
| Ficha do cliente | `/clientes/<id>` | `docs/telas/04-detalhe.png` |
| Confirmação de exclusão | `/clientes/<id>` | `docs/telas/05-excluir.png` |
| Resultado de pesquisa | `/clientes?q=...` | `docs/telas/06-busca.png` |
| Página de erro 404 | qualquer endereço inexistente | `docs/telas/07-404.png` |
| Versão para celular | `/clientes` e `/clientes/novo` | `docs/telas/08-celular.png`, `docs/telas/09-celular-form.png` |

## Mensagens do sistema

| Situação | Mensagem | Tipo |
|---|---|---|
| Cadastro concluído | Cliente {nome} cadastrado com sucesso! | Sucesso (verde) |
| Edição concluída | Dados do cliente atualizados com sucesso! | Sucesso |
| Exclusão concluída | Cliente {nome} excluído. | Sucesso |
| Formulário com problemas | Corrija os campos destacados e tente novamente. | Erro (vermelho) |
| Nome curto | Informe o nome completo (mínimo de 3 letras). | Erro no campo |
| CPF inválido | CPF inválido. Confira os números digitados. | Erro no campo |
| CPF repetido | Já existe um cliente cadastrado com este CPF. | Erro no campo |
| E-mail inválido | E-mail inválido. Exemplo: nome@dominio.com | Erro no campo |
| E-mail repetido | Já existe um cliente cadastrado com este e-mail. | Erro no campo |
| Telefone inválido | Telefone inválido. Use DDD + número, ex.: (64) 99999-0000 | Erro no campo |
| Data no futuro | A data de nascimento não pode estar no futuro. | Erro no campo |
| CEP incompleto | O CEP deve ter 8 números. | Erro no campo |
| CEP não encontrado | CEP não encontrado. Preencha o endereço manualmente. | Aviso |
| Sem internet para o CEP | Não foi possível consultar o CEP agora. Preencha manualmente. | Aviso |
| Pesquisa sem resultado | Nenhum cliente encontrado para "{termo}". | Informativo |
| Endereço inexistente | A página ou o cliente que você procurou não existe. | Página de erro 404 |

## Princípios de usabilidade aplicados

| Princípio (material teórico) | Como foi aplicado |
|---|---|
| Clareza | Rótulos em português simples; campos obrigatórios marcados com * |
| Consistência | Mesmo cabeçalho, botões e cores em todas as telas; botão principal sempre azul, ação perigosa sempre vermelha |
| Simplicidade | Formulário dividido em três blocos (dados pessoais, endereço, observações) |
| Controle do usuário | Botões Cancelar em todos os formulários; nada é salvo sem o usuário clicar |
| Recuperável / reversível | Exclusão exige confirmação; se houver erro, o que foi digitado não se perde |
| Resposta (feedback) | Mensagem após cada ação; erro explicado embaixo de cada campo; aviso durante a busca do CEP |
| Padrões que reduzem esforço | Máscaras automáticas em CPF, telefone e CEP; endereço preenchido pelo CEP; foco vai direto ao primeiro campo com erro |
| Estética | Layout limpo, cartões com espaço em branco, versão para celular |

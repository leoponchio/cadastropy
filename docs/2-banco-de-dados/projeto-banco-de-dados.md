# Projeto do banco de dados

SGBD escolhido: **PostgreSQL**, banco relacional livre, popular no mercado e com hospedagem gratuita em vários provedores (Render, Neon, Supabase).

## 1. Modelo conceitual

O sistema tem uma entidade principal, **Cliente**. O endereço foi mantido como conjunto de atributos do próprio cliente porque, no escopo atual, cada cliente tem um único endereço (relação 1:1), e separar em outra tabela só aumentaria a complexidade sem ganho.

```mermaid
erDiagram
    CLIENTE {
        int id PK
        string nome
        string cpf UK
        string email UK
        string telefone
        date data_nascimento
        string cep
        string logradouro
        string numero
        string bairro
        string cidade
        string uf
        text observacoes
        boolean ativo
        timestamp criado_em
        timestamp atualizado_em
    }
```

## 2. Modelo lógico (normalizado)

```
CLIENTES (id, nome, cpf, email, telefone, data_nascimento, cep, logradouro,
          numero, bairro, cidade, uf, observacoes, ativo, criado_em, atualizado_em)
  Chave primária: id
  Chaves candidatas (únicas): cpf, email
```

Verificação das formas normais:

| Forma normal | Situação |
|---|---|
| 1FN | Atende. Todos os atributos são atômicos; telefone é um único valor e não uma lista. |
| 2FN | Atende. A chave primária é simples (id), então não existe dependência parcial. |
| 3FN | Atende para o escopo do projeto. Cidade e UF dependem, na prática, do CEP; mantê-los na tabela é uma desnormalização consciente, porque o CEP é opcional e muitos clientes são cadastrados sem ele. Se o sistema crescer, CEP/cidade/UF podem virar uma tabela própria de localidades. |

## 3. Modelo físico

O script completo está em [`database/schema.sql`](../../database/schema.sql). Diferença importante vista no material: **tipo de dado não é o mesmo que domínio**. O tipo de `cpf` é `VARCHAR(11)`, mas o domínio é "11 dígitos que formam um CPF válido". Por isso o domínio é garantido em duas camadas:

- no banco, com restrições `CHECK` (tamanho do CPF, telefone, CEP e UF) e `UNIQUE` (CPF e e-mail);
- no Model da aplicação, com a validação completa (dígitos verificadores, formato do e-mail, UF existente, data não futura).

Índices: chave primária em `id`, índices únicos em `cpf` e `email` e índice `idx_clientes_nome` para a pesquisa por nome.

## 4. Dicionário de dados

**Tabela:** `clientes`. **Descrição:** armazena os clientes cadastrados.

| Campo | Tipo | Tamanho | Nulo? | Chave/Restrição | Domínio e descrição | Exemplo |
|---|---|---|---|---|---|---|
| id | SERIAL (inteiro) | | Não | PK | Identificador gerado automaticamente | 1 |
| nome | VARCHAR | 120 | Não | Índice | Nome completo, de 3 a 120 caracteres, sem espaços repetidos | Maria da Silva |
| cpf | VARCHAR | 11 | Não | UNIQUE, CHECK tamanho = 11 | Apenas dígitos; deve passar na validação dos dígitos verificadores | 52998224725 |
| email | VARCHAR | 120 | Não | UNIQUE | E-mail válido, gravado em minúsculas | maria@exemplo.com |
| telefone | VARCHAR | 11 | Não | CHECK tamanho 10 ou 11 | DDD + número, só dígitos (fixo 10, celular 11) | 64999990000 |
| data_nascimento | DATE | | Sim | | Data não pode ser futura nem anterior a 1900 | 1990-05-10 |
| cep | VARCHAR | 8 | Sim | CHECK tamanho = 8 | Apenas dígitos | 75830000 |
| logradouro | VARCHAR | 150 | Sim | | Rua, avenida etc. | Rua 1 |
| numero | VARCHAR | 10 | Sim | | Número do imóvel (texto para aceitar "S/N", "12A") | 100 |
| bairro | VARCHAR | 80 | Sim | | Bairro | Centro |
| cidade | VARCHAR | 80 | Sim | | Município | Mineiros |
| uf | VARCHAR | 2 | Sim | CHECK tamanho = 2 | Sigla de uma das 27 unidades da federação | GO |
| observacoes | TEXT | | Sim | | Anotações livres sobre o cliente | Prefere contato por WhatsApp |
| ativo | BOOLEAN | | Não | Padrão TRUE | Indica se o cliente está ativo (reservado para inativação futura) | true |
| criado_em | TIMESTAMP | | Não | Padrão: agora (UTC) | Data e hora do cadastro | 2026-12-07 01:04:00 |
| atualizado_em | TIMESTAMP | | Não | Padrão: agora (UTC) | Data e hora da última alteração; atualizada automaticamente | 2026-12-07 01:04:00 |

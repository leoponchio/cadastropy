-- =====================================================================
-- Projeto físico do banco de dados: Sistema de Cadastro de Clientes
-- SGBD: PostgreSQL 14 ou superior
-- Observação: a aplicação cria esta mesma estrutura automaticamente
-- (db.create_all). Este script serve como documentação e para criação
-- manual do banco, se preferir.
-- =====================================================================

CREATE TABLE IF NOT EXISTS clientes (
    id              SERIAL        PRIMARY KEY,
    nome            VARCHAR(120)  NOT NULL,
    cpf             VARCHAR(11)   NOT NULL UNIQUE,
    email           VARCHAR(120)  NOT NULL UNIQUE,
    telefone        VARCHAR(11)   NOT NULL,
    data_nascimento DATE,
    cep             VARCHAR(8),
    logradouro      VARCHAR(150),
    numero          VARCHAR(10),
    bairro          VARCHAR(80),
    cidade          VARCHAR(80),
    uf              VARCHAR(2),
    observacoes     TEXT,
    ativo           BOOLEAN       NOT NULL DEFAULT TRUE,
    criado_em       TIMESTAMP     NOT NULL DEFAULT (NOW() AT TIME ZONE 'UTC'),
    atualizado_em   TIMESTAMP     NOT NULL DEFAULT (NOW() AT TIME ZONE 'UTC'),

    -- Restrições de domínio (garantem que só dados válidos entrem na tabela)
    CONSTRAINT ck_clientes_cpf_tamanho      CHECK (length(cpf) = 11),
    CONSTRAINT ck_clientes_telefone_tamanho CHECK (length(telefone) IN (10, 11)),
    CONSTRAINT ck_clientes_cep_tamanho      CHECK (cep IS NULL OR length(cep) = 8),
    CONSTRAINT ck_clientes_uf_tamanho       CHECK (uf IS NULL OR length(uf) = 2)
);

-- Índice para acelerar a pesquisa por nome (usada na tela de listagem)
CREATE INDEX IF NOT EXISTS idx_clientes_nome ON clientes (nome);

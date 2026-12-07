-- Dados fictícios para demonstração (CPFs válidos gerados para teste)
INSERT INTO clientes (nome, cpf, email, telefone, data_nascimento, cep, logradouro, numero, bairro, cidade, uf)
VALUES
  ('Maria da Silva', '52998224725', 'maria@exemplo.com', '64999990000', '1990-05-10', '75830000', 'Rua 1', '100', 'Centro', 'Mineiros', 'GO'),
  ('João Pereira',   '11144477735', 'joao@exemplo.com',  '6436610000',  NULL,         NULL,       NULL,    NULL,  NULL,     'Rio Verde', 'GO'),
  ('Ana Costa',      '39053344705', 'ana@exemplo.com',   '62988881234', NULL,         NULL,       NULL,    NULL,  NULL,     'Goiânia',  'GO')
ON CONFLICT DO NOTHING;

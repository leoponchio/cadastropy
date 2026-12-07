# Como publicar no GitHub e colocar o sistema no ar

## Parte 1: subir para o GitHub

1. Entre em github.com, clique em **New repository**.
2. Nome sugerido: `cadastro-clientes`. Marque **Public**. **Não** marque "Add a README" (o projeto já tem um).
3. Clique em **Create repository**.
4. **Jeito mais fácil (sem terminal):** na página do repositório vazio, clique em **uploading an existing file**, arraste todo o conteúdo da pasta do projeto (descompactada) e clique em **Commit changes**.
5. **Jeito pelo terminal** (com o Git instalado), dentro da pasta do projeto:
   ```bash
   git remote add origin https://github.com/SEU-USUARIO/cadastro-clientes.git
   git push -u origin main
   ```
6. O link do repositório (ex.: `https://github.com/SEU-USUARIO/cadastro-clientes`) vai nos campos **"Link do repositório"** do documento de entrega.

## Parte 2: colocar no ar pelo Render (gratuito)

O projeto já tem o arquivo `render.yaml`, que cria o site e o banco PostgreSQL de uma vez.

1. Entre em **render.com** e clique em **Get Started**, escolhendo **entrar com o GitHub**.
2. No painel, clique em **New +** e depois em **Blueprint**.
3. Selecione o repositório `cadastro-clientes` e clique em **Connect**.
4. O Render lê o `render.yaml` e mostra que vai criar: o serviço web `cadastro-clientes` e o banco `cadastro-clientes-db`. Clique em **Apply** (ou **Deploy Blueprint**).
5. Aguarde de 3 a 5 minutos. Quando aparecer **Live**, clique no endereço do serviço (algo como `https://cadastro-clientes-xxxx.onrender.com`).
6. Esse endereço vai no campo **"Link da solução em funcionamento"**.
7. (Opcional) Para já ter clientes de exemplo, cadastre 2 ou 3 pela própria tela.

Observações:
- O plano gratuito não pede cartão de crédito. O banco PostgreSQL gratuito do Render **expira 30 dias após a criação**; se a correção da atividade puder demorar mais que isso, recrie o banco pelo painel ou use um banco gratuito do **Neon** (neon.tech) e coloque a URL dele na variável `DATABASE_URL` do serviço.
- Se der erro no deploy, abra a aba **Logs** do serviço no Render; a mensagem de erro aparece lá.

## Rodar no próprio computador (opcional)

Precisa de Python 3.11+ e PostgreSQL instalados.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    |   Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
# Crie um banco vazio chamado cadastro_clientes no PostgreSQL e informe o endereço:
# Windows (PowerShell): $env:DATABASE_URL="postgresql://postgres:SUA_SENHA@localhost:5432/cadastro_clientes"
# Linux/Mac:            export DATABASE_URL="postgresql://postgres:SUA_SENHA@localhost:5432/cadastro_clientes"
python run.py
```

Acesse `http://127.0.0.1:5000`. As tabelas são criadas automaticamente na primeira execução.

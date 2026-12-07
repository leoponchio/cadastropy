# Roteiros dos vídeos

A atividade pede **dois vídeos**. Dá para gravar a tela de graça com o **OBS Studio**, a **Barra de Jogos do Windows** (tecla Windows + Alt + R) ou o **Loom**, e subir no YouTube como "Não listado".

---

## Vídeo 1: apresentação da solução (mínimo 5 minutos, narrado)

| Tempo | O que mostrar | O que falar (sugestão, fale com suas palavras) |
|---|---|---|
| 0:00 a 0:40 | Seu rosto ou a tela inicial | Apresentação: nome, RGM, disciplina. "Vou apresentar o Sistema de Cadastro de Clientes, que planejei na PIT I e desenvolvi na PIT II." |
| 0:40 a 1:30 | README no GitHub | O problema que o sistema resolve e as tecnologias: Python com Flask no back-end, HTML, CSS e JavaScript no front-end, PostgreSQL como banco, hospedado no Render. |
| 1:30 a 2:30 | Pastas `app/models`, `app/views`, `app/controllers` no GitHub | Explicar o MVC: o Model cuida dos dados e das regras (mostrar a validação de CPF), a View são as telas, o Controller recebe o clique do usuário e liga os dois. |
| 2:30 a 3:00 | `docs/2-banco-de-dados` | Mostrar o diagrama do banco e o dicionário de dados. Comentar que CPF e e-mail são únicos. |
| 3:00 a 4:30 | Sistema no ar | Cadastrar um cliente usando o CEP 75830-000 (mostrar o endereço sendo preenchido). Tentar cadastrar com CPF errado e mostrar o erro. Tentar repetir o CPF. Pesquisar. Editar. Excluir mostrando a confirmação. |
| 4:30 a 5:00 | Celular (ou janela estreita do navegador) | Mostrar que o layout se adapta. |
| 5:00 a 5:40 | Terminal rodando `pytest -v` ou o arquivo de testes | "O sistema tem 35 testes automatizados com Pytest, de unidade e de integração, e todos passam." |
| 5:40 a 6:00 | Tela final | Encerramento e agradecimento. |

---

## Vídeo 2: solução atualizada após os testes (até 5 minutos)

| Tempo | O que mostrar | O que falar |
|---|---|---|
| 0:00 a 0:30 | Formulário de testes / planilha de respostas | "Cinco colegas testaram o sistema e relataram X problemas e Y sugestões." |
| 0:30 a 3:30 | Para cada problema: print do erro (antes) e o sistema corrigido (depois) | O que foi relatado, quem relatou, o que foi alterado e onde. |
| 3:30 a 4:30 | Laudo de qualidade no GitHub | Resumo do laudo: o que foi corrigido, o que ficou para versão futura e por quê. |
| 4:30 a 5:00 | Encerramento | O que aprendeu com o feedback dos colegas. |

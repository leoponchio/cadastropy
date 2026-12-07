// Comportamentos do front-end: máscaras, busca de CEP, diálogos e avisos.
(function () {
  "use strict";

  const mascaras = {
    cpf: (v) => v.slice(0, 11)
      .replace(/(\d{3})(\d)/, "$1.$2")
      .replace(/(\d{3})(\d)/, "$1.$2")
      .replace(/(\d{3})(\d{1,2})$/, "$1-$2"),
    telefone: (v) => {
      v = v.slice(0, 11);
      if (v.length <= 10) return v.replace(/(\d{2})(\d)/, "($1) $2").replace(/(\d{4})(\d)/, "$1-$2");
      return v.replace(/(\d{2})(\d)/, "($1) $2").replace(/(\d{5})(\d)/, "$1-$2");
    },
    cep: (v) => v.slice(0, 8).replace(/(\d{5})(\d)/, "$1-$2"),
  };

  document.querySelectorAll("[data-mascara]").forEach((campo) => {
    const aplicar = () => {
      const fn = mascaras[campo.dataset.mascara];
      campo.value = fn(campo.value.replace(/\D/g, ""));
    };
    campo.addEventListener("input", aplicar);
    if (campo.value) aplicar();
  });

  // Preenche o endereço a partir do CEP (API pública ViaCEP)
  const cep = document.getElementById("cep");
  const status = document.getElementById("cep-status");
  if (cep && status) {
    cep.addEventListener("blur", async () => {
      const numeros = cep.value.replace(/\D/g, "");
      if (numeros.length !== 8) return;
      status.textContent = "Buscando endereço...";
      try {
        const resp = await fetch(`https://viacep.com.br/ws/${numeros}/json/`);
        const dados = await resp.json();
        if (dados.erro) {
          status.textContent = "CEP não encontrado. Preencha o endereço manualmente.";
          return;
        }
        const preencher = (id, valor) => {
          const el = document.getElementById(id);
          if (el && valor && !el.value) el.value = valor;
        };
        preencher("logradouro", dados.logradouro);
        preencher("bairro", dados.bairro);
        preencher("cidade", dados.localidade);
        preencher("uf", dados.uf);
        status.textContent = "Endereço preenchido. Confira e informe o número.";
        document.getElementById("numero")?.focus();
      } catch (e) {
        status.textContent = "Não foi possível consultar o CEP agora. Preencha manualmente.";
      }
    });
  }

  // Diálogos de confirmação
  document.querySelectorAll("[data-abrir]").forEach((botao) => {
    botao.addEventListener("click", () => document.getElementById(botao.dataset.abrir)?.showModal());
  });
  document.querySelectorAll("dialog [data-fechar]").forEach((botao) => {
    botao.addEventListener("click", () => botao.closest("dialog").close());
  });

  // Fechar avisos
  document.querySelectorAll(".alerta-fechar").forEach((botao) => {
    botao.addEventListener("click", () => botao.parentElement.remove());
  });

  // Leva o foco ao primeiro campo com erro
  document.querySelector("[aria-invalid='true']")?.focus();
})();

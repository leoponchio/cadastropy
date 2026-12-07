"""MODEL: entidade Cliente, regras de validação e acesso aos dados."""
import re
from datetime import date, datetime, timezone

from sqlalchemy import or_

from app import db

UFS = ["AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA", "MT", "MS", "MG", "PA",
       "PB", "PR", "PE", "PI", "RJ", "RN", "RS", "RO", "RR", "SC", "SP", "SE", "TO"]

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[a-zA-Z]{2,}$")


class ValidacaoError(Exception):
    """Erro de validação com um dicionário {campo: mensagem}."""

    def __init__(self, erros):
        super().__init__("Dados inválidos")
        self.erros = erros


def somente_digitos(valor):
    return re.sub(r"\D", "", valor or "")


def cpf_valido(cpf):
    """Valida o CPF pelos dígitos verificadores."""
    cpf = somente_digitos(cpf)
    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False
    for tamanho in (9, 10):
        soma = sum(int(cpf[i]) * (tamanho + 1 - i) for i in range(tamanho))
        digito = (soma * 10) % 11 % 10
        if digito != int(cpf[tamanho]):
            return False
    return True


def formatar_cpf(cpf):
    c = somente_digitos(cpf)
    return f"{c[:3]}.{c[3:6]}.{c[6:9]}-{c[9:]}" if len(c) == 11 else cpf


def formatar_telefone(tel):
    t = somente_digitos(tel)
    if len(t) == 11:
        return f"({t[:2]}) {t[2:7]}-{t[7:]}"
    if len(t) == 10:
        return f"({t[:2]}) {t[2:6]}-{t[6:]}"
    return tel


def agora():
    return datetime.now(timezone.utc).replace(tzinfo=None)


class Cliente(db.Model):
    __tablename__ = "clientes"
    __table_args__ = (
        db.CheckConstraint("length(cpf) = 11", name="ck_clientes_cpf_tamanho"),
        db.CheckConstraint("length(telefone) IN (10, 11)", name="ck_clientes_telefone_tamanho"),
        db.CheckConstraint("cep IS NULL OR length(cep) = 8", name="ck_clientes_cep_tamanho"),
        db.CheckConstraint("uf IS NULL OR length(uf) = 2", name="ck_clientes_uf_tamanho"),
    )

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False, index=True)
    cpf = db.Column(db.String(11), nullable=False, unique=True)
    email = db.Column(db.String(120), nullable=False, unique=True)
    telefone = db.Column(db.String(11), nullable=False)
    data_nascimento = db.Column(db.Date, nullable=True)
    cep = db.Column(db.String(8), nullable=True)
    logradouro = db.Column(db.String(150), nullable=True)
    numero = db.Column(db.String(10), nullable=True)
    bairro = db.Column(db.String(80), nullable=True)
    cidade = db.Column(db.String(80), nullable=True)
    uf = db.Column(db.String(2), nullable=True)
    observacoes = db.Column(db.Text, nullable=True)
    ativo = db.Column(db.Boolean, nullable=False, default=True)
    criado_em = db.Column(db.DateTime, nullable=False, default=agora)
    atualizado_em = db.Column(db.DateTime, nullable=False, default=agora, onupdate=agora)

    CAMPOS = ["nome", "cpf", "email", "telefone", "data_nascimento", "cep", "logradouro",
              "numero", "bairro", "cidade", "uf", "observacoes"]

    # ---------- apresentação ----------
    @property
    def cpf_formatado(self):
        return formatar_cpf(self.cpf)

    @property
    def telefone_formatado(self):
        return formatar_telefone(self.telefone)

    @property
    def cep_formatado(self):
        return f"{self.cep[:5]}-{self.cep[5:]}" if self.cep and len(self.cep) == 8 else (self.cep or "")

    @property
    def endereco_completo(self):
        partes = []
        if self.logradouro:
            partes.append(self.logradouro + (f", {self.numero}" if self.numero else ""))
        if self.bairro:
            partes.append(self.bairro)
        if self.cidade:
            partes.append(self.cidade + (f"/{self.uf}" if self.uf else ""))
        return " - ".join(partes)

    # ---------- validação ----------
    @staticmethod
    def limpar(dados):
        """Normaliza os dados vindos do formulário."""
        d = {c: (dados.get(c) or "").strip() for c in Cliente.CAMPOS}
        d["nome"] = " ".join(d["nome"].split())
        d["cpf"] = somente_digitos(d["cpf"])
        d["telefone"] = somente_digitos(d["telefone"])
        d["cep"] = somente_digitos(d["cep"])
        d["email"] = d["email"].lower()
        d["uf"] = d["uf"].upper()
        return d

    @staticmethod
    def validar(d, id_atual=None):
        erros = {}

        if len(d["nome"]) < 3:
            erros["nome"] = "Informe o nome completo (mínimo de 3 letras)."
        elif len(d["nome"]) > 120:
            erros["nome"] = "O nome pode ter no máximo 120 caracteres."

        if not d["cpf"]:
            erros["cpf"] = "O CPF é obrigatório."
        elif not cpf_valido(d["cpf"]):
            erros["cpf"] = "CPF inválido. Confira os números digitados."

        if not d["email"]:
            erros["email"] = "O e-mail é obrigatório."
        elif not EMAIL_RE.match(d["email"]):
            erros["email"] = "E-mail inválido. Exemplo: nome@dominio.com"

        if len(d["telefone"]) not in (10, 11):
            erros["telefone"] = "Telefone inválido. Use DDD + número, ex.: (64) 99999-0000"

        if d["data_nascimento"]:
            try:
                nasc = date.fromisoformat(d["data_nascimento"])
                if nasc > date.today():
                    erros["data_nascimento"] = "A data de nascimento não pode estar no futuro."
                elif nasc.year < 1900:
                    erros["data_nascimento"] = "Data de nascimento inválida."
            except ValueError:
                erros["data_nascimento"] = "Data de nascimento inválida."

        if d["cep"] and len(d["cep"]) != 8:
            erros["cep"] = "O CEP deve ter 8 números."

        if d["uf"] and d["uf"] not in UFS:
            erros["uf"] = "Selecione uma UF válida."

        # Unicidade (regra de negócio): CPF e e-mail não podem se repetir
        if "cpf" not in erros:
            existe = Cliente.query.filter(Cliente.cpf == d["cpf"], Cliente.id != (id_atual or 0)).first()
            if existe:
                erros["cpf"] = "Já existe um cliente cadastrado com este CPF."
        if "email" not in erros:
            existe = Cliente.query.filter(Cliente.email == d["email"], Cliente.id != (id_atual or 0)).first()
            if existe:
                erros["email"] = "Já existe um cliente cadastrado com este e-mail."

        if erros:
            raise ValidacaoError(erros)

    def aplicar(self, d):
        for campo in Cliente.CAMPOS:
            valor = d[campo] or None
            if campo == "data_nascimento" and valor:
                valor = date.fromisoformat(valor)
            setattr(self, campo, valor)

    # ---------- operações (CRUD) ----------
    @classmethod
    def criar(cls, dados):
        d = cls.limpar(dados)
        cls.validar(d)
        cliente = cls()
        cliente.aplicar(d)
        db.session.add(cliente)
        db.session.commit()
        return cliente

    def atualizar(self, dados):
        d = self.limpar(dados)
        self.validar(d, id_atual=self.id)
        self.aplicar(d)
        db.session.commit()
        return self

    def excluir(self):
        db.session.delete(self)
        db.session.commit()

    @classmethod
    def buscar(cls, termo="", pagina=1, por_pagina=10):
        consulta = cls.query
        termo = (termo or "").strip()
        if termo:
            like = f"%{termo}%"
            digitos = somente_digitos(termo)
            filtros = [cls.nome.ilike(like), cls.email.ilike(like), cls.cidade.ilike(like)]
            if digitos:
                filtros += [cls.cpf.like(f"%{digitos}%"), cls.telefone.like(f"%{digitos}%")]
            consulta = consulta.filter(or_(*filtros))
        return consulta.order_by(cls.nome).paginate(page=pagina, per_page=por_pagina, error_out=False)

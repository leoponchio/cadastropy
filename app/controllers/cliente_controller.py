"""CONTROLLER: recebe as requisições, chama o Model e escolhe a View."""
from flask import (Blueprint, current_app, flash, redirect, render_template, request,
                   url_for)

from app import db
from app.models.cliente import UFS, Cliente, ValidacaoError

bp = Blueprint("clientes", __name__)


@bp.route("/")
def index():
    return redirect(url_for("clientes.listar"))


@bp.route("/clientes")
def listar():
    termo = request.args.get("q", "")
    pagina = request.args.get("pagina", 1, type=int)
    resultado = Cliente.buscar(termo, pagina, current_app.config["ITENS_POR_PAGINA"])
    total_geral = Cliente.query.count()
    return render_template("clientes/lista.html", resultado=resultado, termo=termo,
                           total_geral=total_geral)


@bp.route("/clientes/novo", methods=["GET", "POST"])
def novo():
    if request.method == "POST":
        try:
            cliente = Cliente.criar(request.form)
            flash(f"Cliente {cliente.nome} cadastrado com sucesso!", "sucesso")
            return redirect(url_for("clientes.detalhar", id=cliente.id))
        except ValidacaoError as e:
            db.session.rollback()
            flash("Corrija os campos destacados e tente novamente.", "erro")
            return render_template("clientes/form.html", dados=request.form, erros=e.erros,
                                   ufs=UFS, modo="novo"), 422
    return render_template("clientes/form.html", dados={}, erros={}, ufs=UFS, modo="novo")


@bp.route("/clientes/<int:id>")
def detalhar(id):
    cliente = db.get_or_404(Cliente, id)
    return render_template("clientes/detalhe.html", cliente=cliente)


@bp.route("/clientes/<int:id>/editar", methods=["GET", "POST"])
def editar(id):
    cliente = db.get_or_404(Cliente, id)
    if request.method == "POST":
        try:
            cliente.atualizar(request.form)
            flash("Dados do cliente atualizados com sucesso!", "sucesso")
            return redirect(url_for("clientes.detalhar", id=cliente.id))
        except ValidacaoError as e:
            db.session.rollback()
            flash("Corrija os campos destacados e tente novamente.", "erro")
            return render_template("clientes/form.html", dados=request.form, erros=e.erros,
                                   ufs=UFS, modo="editar", cliente=cliente), 422

    dados = {c: getattr(cliente, c) or "" for c in Cliente.CAMPOS}
    dados["data_nascimento"] = cliente.data_nascimento.isoformat() if cliente.data_nascimento else ""
    dados["cpf"] = cliente.cpf_formatado
    dados["telefone"] = cliente.telefone_formatado
    dados["cep"] = cliente.cep_formatado
    return render_template("clientes/form.html", dados=dados, erros={}, ufs=UFS,
                           modo="editar", cliente=cliente)


@bp.route("/clientes/<int:id>/excluir", methods=["POST"])
def excluir(id):
    cliente = db.get_or_404(Cliente, id)
    nome = cliente.nome
    cliente.excluir()
    flash(f"Cliente {nome} excluído.", "sucesso")
    return redirect(url_for("clientes.listar"))

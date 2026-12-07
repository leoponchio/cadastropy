"""Fábrica da aplicação Flask (padrão Application Factory)."""
import os
from datetime import timezone
from zoneinfo import ZoneInfo

from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def create_app(config_name=None):
    app = Flask(__name__, template_folder="views", static_folder="static")

    from app.config import CONFIGS
    config_name = config_name or os.getenv("APP_ENV", "production")
    app.config.from_object(CONFIGS[config_name])

    db.init_app(app)

    @app.template_filter("data_hora")
    def data_hora(valor):
        """Converte a data salva em UTC para o horário de Brasília."""
        local = valor.replace(tzinfo=timezone.utc).astimezone(ZoneInfo("America/Sao_Paulo"))
        return local.strftime("%d/%m/%Y às %H:%M")

    from app.controllers.cliente_controller import bp as clientes_bp
    app.register_blueprint(clientes_bp)

    @app.errorhandler(404)
    def nao_encontrado(_erro):
        return render_template("erro.html", codigo=404,
                               mensagem="A página ou o cliente que você procurou não existe."), 404

    @app.errorhandler(500)
    def erro_interno(_erro):
        db.session.rollback()
        return render_template("erro.html", codigo=500,
                               mensagem="Ocorreu um erro inesperado. Tente novamente em instantes."), 500

    with app.app_context():
        from app.models import cliente  # noqa: F401  (registra o modelo)
        db.create_all()

    return app

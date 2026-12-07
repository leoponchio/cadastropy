"""Configurações da aplicação por ambiente."""
import os


def _database_url():
    url = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/cadastro_clientes")
    # Alguns provedores entregam a URL com o prefixo antigo "postgres://"
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql://", 1)
    # Usa o driver psycopg (versão 3), o mesmo do requirements.txt
    if url.startswith("postgresql://"):
        url = url.replace("postgresql://", "postgresql+psycopg://", 1)
    return url


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "troque-esta-chave-em-producao")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    ITENS_POR_PAGINA = 10


class ProductionConfig(Config):
    SQLALCHEMY_DATABASE_URI = _database_url()


class DevelopmentConfig(ProductionConfig):
    DEBUG = True


class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = os.getenv("TEST_DATABASE_URL", "sqlite:///:memory:")


CONFIGS = {
    "production": ProductionConfig,
    "development": DevelopmentConfig,
    "testing": TestingConfig,
}

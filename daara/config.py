import os

basedir = os.path.abspath(os.path.dirname(__file__))


class BaseConfig:
    """Configuration commune a tous les environnements."""
    SECRET_KEY = os.getenv('SECRET_KEY', 'cle-secrete-daara-changer-en-production')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    WTF_CSRF_ENABLED = False


class DevelopmentConfig(BaseConfig):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DEV_DATABASE_URL',
        'postgresql+psycopg2://postgres:passer@localhost:5432/daara'
    )


class ProductionConfig(BaseConfig):
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DATABASE_URL',
        'postgresql+psycopg2://postgres:passer@localhost:5432/daara_prod'
    )


config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig,
}

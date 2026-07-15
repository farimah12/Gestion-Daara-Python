from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_wtf import CSRFProtect

# Instances partagées par toute l'application
db = SQLAlchemy()
migrate = Migrate()
csrf = CSRFProtect()
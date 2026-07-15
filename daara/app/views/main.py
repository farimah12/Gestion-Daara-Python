from flask import Blueprint, render_template
from app.models import Maitre, Classe, Talibe, Progression

bp_main = Blueprint('main', __name__)


@bp_main.route('/')
def accueil():
    """Page d'accueil avec un petit tableau de bord (compteurs)."""
    stats = {
        'nb_maitres': Maitre.query.count(),
        'nb_classes': Classe.query.count(),
        'nb_talibes': Talibe.query.count(),
        'nb_progressions': Progression.query.count(),
    }
    return render_template('index.html', stats=stats)

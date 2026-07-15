from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.extension import db
from app.models import Maitre
from app.forms.maitre import MaitreForm
from app.exceptions import MaitreIntrouvableException, MaitreDejaExistantException, SuppressionImpossibleException
from app.utils.csv_exporter import exporter_csv

bp_maitres = Blueprint('maitres', __name__, url_prefix='/maitres')


@bp_maitres.route('/')
def lister():
    """Liste des maîtres avec recherche par nom/prénom."""
    q = request.args.get('q', '').strip()

    query = Maitre.query
    if q:
        query = query.filter(
            Maitre.nom.ilike(f'%{q}%') | Maitre.prenom.ilike(f'%{q}%')
        )
    maitres = query.order_by(Maitre.nom).all()

    return render_template('maitres/liste.html', maitres=maitres, q=q)


@bp_maitres.route('/nouveau', methods=['GET', 'POST'])
def creer():
    """Création d'un nouveau maître."""
    form = MaitreForm()

    if form.validate_on_submit():
        try:
            if db.session.get(Maitre, form.matricule.data):
                raise MaitreDejaExistantException(form.matricule.data)

            maitre = Maitre(
                matricule=form.matricule.data,
                prenom=form.prenom.data,
                nom=form.nom.data,
                telephone=form.telephone.data
            )
            db.session.add(maitre)
            db.session.commit()
            flash('Maître ajouté avec succès.', 'success')
            return redirect(url_for('maitres.lister'))
        except MaitreDejaExistantException as e:
            flash(str(e), 'danger')

    return render_template('maitres/formulaire.html', form=form, maitre=None)


@bp_maitres.route('/<matricule>/modifier', methods=['GET', 'POST'])
def modifier(matricule):
    """Modification d'un maître existant. La clé est en lecture seule."""
    try:
        maitre = db.session.get(Maitre, matricule)
        if not maitre:
            raise MaitreIntrouvableException(matricule)

        form = MaitreForm(obj=maitre)

        if form.validate_on_submit():
            maitre.prenom = form.prenom.data
            maitre.nom = form.nom.data
            maitre.telephone = form.telephone.data
            db.session.commit()
            flash('Maître modifié avec succès.', 'success')
            return redirect(url_for('maitres.lister'))

        return render_template('maitres/formulaire.html', form=form, maitre=maitre)

    except MaitreIntrouvableException as e:
        flash(str(e), 'danger')
        return redirect(url_for('maitres.lister'))


@bp_maitres.route('/<matricule>/supprimer', methods=['POST'])
def supprimer(matricule):
    """Suppression d'un maître. Interdite s'il encadre encore des classes."""
    try:
        maitre = db.session.get(Maitre, matricule)
        if not maitre:
            raise MaitreIntrouvableException(matricule)

        if len(maitre.classes) > 0:
            raise SuppressionImpossibleException(
                f"Impossible de supprimer le maître {matricule} : il encadre encore {len(maitre.classes)} classe(s)."
            )

        db.session.delete(maitre)
        db.session.commit()
        flash('Maître supprimé avec succès.', 'success')

    except (MaitreIntrouvableException, SuppressionImpossibleException) as e:
        flash(str(e), 'danger')

    return redirect(url_for('maitres.lister'))


@bp_maitres.route('/exporter')
def exporter():
    """Export CSV de la liste des maîtres (filtrée ou complète)."""
    q = request.args.get('q', '').strip()

    query = Maitre.query
    if q:
        query = query.filter(
            Maitre.nom.ilike(f'%{q}%') | Maitre.prenom.ilike(f'%{q}%')
        )
    maitres = query.order_by(Maitre.nom).all()

    entetes = ['matricule', 'prenom', 'nom', 'telephone']
    lignes = [[m.matricule, m.prenom, m.nom, m.telephone or ''] for m in maitres]

    return exporter_csv('maitres.csv', entetes, lignes)

from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.extension import db
from app.models import Progression, Talibe
from app.forms.progression import ProgressionForm
from app.exceptions import ProgressionIntrouvableException, ProgressionInvalideException
from app.utils.csv_exporter import exporter_csv

bp_progressions = Blueprint('progressions', __name__, url_prefix='/progressions')


@bp_progressions.route('/')
def lister():
    """Liste des progressions, filtrable par talibé."""
    talibe_matricule = request.args.get('talibe', '').strip()

    query = Progression.query
    if talibe_matricule:
        query = query.filter_by(talibe_matricule=talibe_matricule)
    progressions = query.order_by(Progression.date_evaluation.desc()).all()
    talibes = Talibe.query.order_by(Talibe.nom).all()

    return render_template(
        'progressions/liste.html',
        progressions=progressions, talibes=talibes, talibe_matricule=talibe_matricule
    )


def _verifier_progression(sourate, nombre_versets, talibe_matricule):
    """Règle métier : sourate non vide, nombre_versets >= 0, talibé renseigné."""
    if not talibe_matricule:
        raise ProgressionInvalideException("Le talibé est obligatoire pour une progression.")
    if not sourate or not sourate.strip():
        raise ProgressionInvalideException("La sourate ne peut pas être vide.")
    if nombre_versets is None or nombre_versets < 0:
        raise ProgressionInvalideException("Le nombre de versets doit être positif ou nul.")


@bp_progressions.route('/nouveau', methods=['GET', 'POST'])
def creer():
    """Création d'une nouvelle progression. Le talibé est choisi dans une liste déroulante."""
    form = ProgressionForm()
    form.talibe_matricule.choices = [
        (t.matricule, f"{t.prenom} {t.nom}") for t in Talibe.query.order_by(Talibe.nom).all()
    ]

    if form.validate_on_submit():
        try:
            _verifier_progression(form.sourate.data, form.nombre_versets.data, form.talibe_matricule.data)

            progression = Progression(
                sourate=form.sourate.data,
                nombre_versets=form.nombre_versets.data,
                date_evaluation=form.date_evaluation.data,
                observations=form.observations.data,
                talibe_matricule=form.talibe_matricule.data
            )
            db.session.add(progression)
            db.session.commit()
            flash('Progression ajoutée avec succès.', 'success')
            return redirect(url_for('progressions.lister'))
        except ProgressionInvalideException as e:
            flash(str(e), 'danger')

    return render_template('progressions/formulaire.html', form=form, progression=None)


@bp_progressions.route('/<int:progression_id>/modifier', methods=['GET', 'POST'])
def modifier(progression_id):
    """Modification d'une progression existante."""
    try:
        progression = db.session.get(Progression, progression_id)
        if not progression:
            raise ProgressionIntrouvableException(progression_id)

        form = ProgressionForm(obj=progression)
        form.talibe_matricule.choices = [
            (t.matricule, f"{t.prenom} {t.nom}") for t in Talibe.query.order_by(Talibe.nom).all()
        ]

        if form.validate_on_submit():
            _verifier_progression(form.sourate.data, form.nombre_versets.data, form.talibe_matricule.data)

            progression.sourate = form.sourate.data
            progression.nombre_versets = form.nombre_versets.data
            progression.date_evaluation = form.date_evaluation.data
            progression.observations = form.observations.data
            progression.talibe_matricule = form.talibe_matricule.data
            db.session.commit()
            flash('Progression modifiée avec succès.', 'success')
            return redirect(url_for('progressions.lister'))

        return render_template('progressions/formulaire.html', form=form, progression=progression)

    except ProgressionIntrouvableException as e:
        flash(str(e), 'danger')
        return redirect(url_for('progressions.lister'))
    except ProgressionInvalideException as e:
        flash(str(e), 'danger')
        return redirect(url_for('progressions.lister'))


@bp_progressions.route('/<int:progression_id>/supprimer', methods=['POST'])
def supprimer(progression_id):
    """Suppression d'une progression."""
    try:
        progression = db.session.get(Progression, progression_id)
        if not progression:
            raise ProgressionIntrouvableException(progression_id)

        db.session.delete(progression)
        db.session.commit()
        flash('Progression supprimée avec succès.', 'success')

    except ProgressionIntrouvableException as e:
        flash(str(e), 'danger')

    return redirect(url_for('progressions.lister'))


@bp_progressions.route('/exporter')
def exporter():
    """Export CSV de la liste des progressions (filtrée ou complète)."""
    talibe_matricule = request.args.get('talibe', '').strip()

    query = Progression.query
    if talibe_matricule:
        query = query.filter_by(talibe_matricule=talibe_matricule)
    progressions = query.order_by(Progression.date_evaluation.desc()).all()

    entetes = ['id', 'sourate', 'nombreVersets', 'dateEvaluation', 'observations', 'talibe']
    lignes = [
        [
            p.id, p.sourate, p.nombre_versets,
            p.date_evaluation.isoformat() if p.date_evaluation else '',
            p.observations or '',
            f"{p.talibe.prenom} {p.talibe.nom}"
        ]
        for p in progressions
    ]

    return exporter_csv('progressions.csv', entetes, lignes)

from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, DateField, SubmitField
from wtforms.validators import DataRequired, Length, Optional


class TalibeForm(FlaskForm):
    matricule = StringField(
        'Matricule',
        validators=[DataRequired(message="Le matricule est obligatoire."), Length(max=50)]
    )
    prenom = StringField(
        'Prénom',
        validators=[DataRequired(message="Le prénom est obligatoire."), Length(max=100)]
    )
    nom = StringField(
        'Nom',
        validators=[DataRequired(message="Le nom est obligatoire."), Length(max=100)]
    )
    date_naissance = DateField(
        'Date de naissance',
        validators=[Optional()]
    )
    nom_tuteur = StringField(
        'Nom du tuteur',
        validators=[Optional(), Length(max=200)]
    )
    telephone_tuteur = StringField(
        'Téléphone tuteur',
        validators=[Optional(), Length(max=20)]
    )
    # Champ alimenté dynamiquement depuis la base de données dans la vue
    classe_code = SelectField(
        'Classe',
        validators=[DataRequired(message="Vous devez choisir une classe.")]
    )
    submit = SubmitField('Enregistrer')

from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length, Optional


class ClasseForm(FlaskForm):
    code = StringField(
        'Code',
        validators=[DataRequired(message="Le code est obligatoire."), Length(max=50)]
    )
    libelle = StringField(
        'Libellé',
        validators=[DataRequired(message="Le libellé est obligatoire."), Length(max=150)]
    )
    niveau = StringField(
        'Niveau',
        validators=[Optional(), Length(max=50)]
    )
    # Champ alimenté dynamiquement depuis la base de données dans la vue
    maitre_matricule = SelectField(
        'Maître',
        validators=[DataRequired(message="Vous devez choisir un maître.")]
    )
    submit = SubmitField('Enregistrer')

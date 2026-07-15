from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, IntegerField, DateField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length, Optional, NumberRange


class ProgressionForm(FlaskForm):
    sourate = StringField(
        'Sourate',
        validators=[DataRequired(message="La sourate est obligatoire."), Length(max=100)]
    )
    nombre_versets = IntegerField(
        'Nombre de versets',
        validators=[
            DataRequired(message="Le nombre de versets est obligatoire."),
            NumberRange(min=0, message="Le nombre de versets doit être positif ou nul.")
        ]
    )
    date_evaluation = DateField(
        'Date d\'évaluation',
        validators=[Optional()]
    )
    observations = TextAreaField(
        'Observations',
        validators=[Optional()]
    )
    # Champ alimenté dynamiquement depuis la base de données dans la vue
    talibe_matricule = SelectField(
        'Talibé',
        validators=[DataRequired(message="Vous devez choisir un talibé.")]
    )
    submit = SubmitField('Enregistrer')

from app.extension import db
from app.models.base import BaseModel


class Talibe(BaseModel):
    """Un talibé est rattaché à une classe et possède un historique de progressions."""
    __tablename__ = "talibes"

    # Clé saisie par l'utilisateur
    matricule = db.Column(db.String(50), primary_key=True)
    prenom = db.Column(db.String(100), nullable=False)
    nom = db.Column(db.String(100), nullable=False)
    date_naissance = db.Column(db.Date)
    nom_tuteur = db.Column(db.String(200))
    telephone_tuteur = db.Column(db.String(20))

    # Clé étrangère obligatoire vers Classe
    classe_code = db.Column(
        db.String(50),
        db.ForeignKey('classes.code'),
        nullable=False
    )

    # Relation 1-N : un talibé possède plusieurs progressions
    # cascade='all, delete-orphan' : supprimer un talibé supprime ses progressions
    progressions = db.relationship(
        'Progression',
        backref='talibe',
        lazy=True,
        cascade='all, delete-orphan'
    )

    def __repr__(self):
        return f"<Talibe {self.matricule} - {self.prenom} {self.nom}>"

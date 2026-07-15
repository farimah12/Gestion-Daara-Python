from app.extension import db
from app.models.base import BaseModel


class Maitre(BaseModel):
    """Un maître (serigne) encadre une ou plusieurs classes (halqas)."""
    __tablename__ = "maitres"

    # Clé saisie par l'utilisateur
    matricule = db.Column(db.String(50), primary_key=True)
    prenom = db.Column(db.String(100), nullable=False)
    nom = db.Column(db.String(100), nullable=False)
    telephone = db.Column(db.String(20))

    # Relation 1-N : un maître encadre plusieurs classes
    classes = db.relationship(
        'Classe',
        backref='maitre',
        lazy=True
    )

    def __repr__(self):
        return f"<Maitre {self.matricule} - {self.prenom} {self.nom}>"

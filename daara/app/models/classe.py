from app.extension import db
from app.models.base import BaseModel


class Classe(BaseModel):
    """Une classe (halqa) regroupe des talibés et est encadrée par un maître."""
    __tablename__ = "classes"

    # Cle saisie par l'utilisateur
    code = db.Column(db.String(50), primary_key=True)
    libelle = db.Column(db.String(150), nullable=False)
    niveau = db.Column(db.String(50))

    # Cle etrangere obligatoire vers Maitre
    maitre_matricule = db.Column(
        db.String(50),
        db.ForeignKey('maitres.matricule'),
        nullable=False
    )

    
    talibes = db.relationship(
        'Talibe',
        backref='classe',
        lazy=True
    )

    def __repr__(self):
        return f"<Classe {self.code} - {self.libelle}>"

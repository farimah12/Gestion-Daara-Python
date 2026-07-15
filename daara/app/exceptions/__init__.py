"""
Hiérarchie des exceptions métier de l'application Daara.
Toutes les exceptions héritent de DaaraException (qui étend RuntimeError).
Elles sont levées dans la couche views et capturées dans la couche views.
"""


class DaaraException(RuntimeError):
    """Exception de base pour toutes les erreurs métier de l'application."""
    pass


# ---------- Exceptions liées au Maître ----------
class MaitreIntrouvableException(DaaraException):
    def __init__(self, matricule: str):
        super().__init__(f"Aucun maître pour le matricule : {matricule}")


class MaitreDejaExistantException(DaaraException):
    def __init__(self, matricule: str):
        super().__init__(f"Un maître existe déjà avec le matricule : {matricule}")


# ---------- Exceptions liées à la Classe ----------
class ClasseIntrouvableException(DaaraException):
    def __init__(self, code: str):
        super().__init__(f"Aucune classe pour le code : {code}")


class ClasseDejaExistanteException(DaaraException):
    def __init__(self, code: str):
        super().__init__(f"Une classe existe déjà avec le code : {code}")


# ---------- Exceptions liées au Talibé ----------
class TalibeIntrouvableException(DaaraException):
    def __init__(self, matricule: str):
        super().__init__(f"Aucun talibé pour le matricule : {matricule}")


class TalibeDejaExistantException(DaaraException):
    def __init__(self, matricule: str):
        super().__init__(f"Un talibé existe déjà avec le matricule : {matricule}")


# ---------- Exceptions liées à la Progression ----------
class ProgressionIntrouvableException(DaaraException):
    def __init__(self, progression_id):
        super().__init__(f"Aucune progression pour l'identifiant : {progression_id}")


class ProgressionInvalideException(DaaraException):
    def __init__(self, message: str = "Progression invalide"):
        super().__init__(message)


# ---------- Exception transversale ----------
class SuppressionImpossibleException(DaaraException):
    def __init__(self, message: str):
        super().__init__(message)

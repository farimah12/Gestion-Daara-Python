# Daara Manager — Gestion d'une École Coranique

Application web Flask — Projet ISI Licence 2 Génie Logiciel

## Technologies utilisées
- **Python 3.11+** / **Flask** (Blueprints, App Factory)
- **Flask-SQLAlchemy** (ORM, pas de SQL brut)
- **Flask-Migrate** (Alembic)
- **Flask-WTF / WTForms** (formulaires et validation)
- **Jinja2** (templates)
- **PostgreSQL**

## Lancement du projet

### 1. Créer la base de données PostgreSQL
```sql
CREATE DATABASE daara;
```

### 2. Configurer les variables d'environnement
```bash
cp .env.example .env
# Éditez .env et mettez votre mot de passe PostgreSQL
```

### 3. Créer et activer l'environnement virtuel
```bash
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows
```

### 4. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 5. Initialiser les migrations et la base de données
```bash
flask db init
flask db migrate -m "init"
flask db upgrade
```

### 6. Lancer l'application
```bash
flask run
```

Ouvrez http://localhost:5000 dans votre navigateur.

## Architecture MVC
```
daara/
├── run.py                  # Point d'entrée
├── config.py               # DevelopmentConfig, ProductionConfig
├── requirements.txt
└── app/
    ├── __init__.py         # create_app() — app factory
    ├── extension.py        # db, migrate, csrf
    ├── models/             # Entités SQLAlchemy (Maitre, Classe, Talibe, Progression)
    ├── forms/              # Formulaires WTForms
    ├── views/              # Blueprints Flask (contrôleurs MVC)
    ├── exceptions/         # Hiérarchie d'exceptions métier
    ├── utils/              # csv_exporter.py
    └── templates/          # Jinja2 (base.html + 4 entités)
```

## Fonctionnalités
- ✅ Lister, Rechercher, Ajouter, Modifier, Supprimer pour les 4 entités
- ✅ Export CSV téléchargeable pour chaque entité
- ✅ Filtrage des Progressions par Talibé
- ✅ Filtrage des Talibés par Classe
- ✅ Suppression en cascade Talibé → Progressions
- ✅ Blocage suppression Maître s'il a des Classes
- ✅ Blocage suppression Classe si elle a des Talibés
- ✅ Clés saisies en lecture seule à la modification
- ✅ Messages flash pour tous les retours utilisateur
- ✅ Hiérarchie d'exceptions métier complète

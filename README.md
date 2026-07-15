# 🕌 Daara_SAAS

Application web (Flask) de gestion d'une Daara (école coranique) : maîtres, classes, talibés (élèves) et suivi de leur progression dans la mémorisation du Coran.

Projet réalisé par **Adji Farimata CISSE**, étudiante en Génie Logiciel à l'Institut Supérieur d'Informatique (ISI), Dakar.

> 💡 Ce projet est la version web (Flask + PostgreSQL) de la gestion d'une Daara — à ne pas confondre avec la version desktop (Java Swing + Hibernate + MySQL) du même concept.

---

## ✨ Fonctionnalités

- 🏠 Page d'accueil avec tableau de bord (nombre de maîtres, classes, talibés, progressions)
- 👳 Gestion des maîtres (matricule, nom, téléphone), chacun encadrant une ou plusieurs classes
- 🏷️ Gestion des classes (code, libellé, niveau), rattachées à un maître
- 🧒 Gestion des talibés : identité, date de naissance, tuteur et son contact, rattachés à une classe
- 📖 Suivi de la progression de mémorisation : sourate, nombre de versets, date d'évaluation, observations
- 🔒 Suppression en cascade : supprimer un talibé supprime automatiquement ses progressions

## 🛠️ Technologies utilisées

- **Python 3** / **Flask 3**
- **Flask-SQLAlchemy** (ORM)
- **Flask-Migrate** (Alembic) — gestion des migrations de base de données
- **Flask-WTF** / **WTForms** — formulaires et validation
- **PostgreSQL** (via psycopg2)
- **Jinja2** (templates)

## 🏗️ Architecture

Le projet suit le pattern **Application Factory** avec des Blueprints :

```
daara/
├── run.py                     # Point d'entrée
├── config.py                  # Configuration (dev / production)
├── requirements.txt
├── app/
│   ├── __init__.py             # Application factory + enregistrement des blueprints
│   ├── extension.py            # Instances SQLAlchemy, Migrate, CSRF
│   ├── models/                 # Maitre, Classe, Talibe, Progression
│   ├── views/                  # Blueprints : main, maitre, classe, talibe, progression
│   ├── forms/                  # Formulaires WTForms
│   ├── templates/              # Templates Jinja2
│   └── exceptions/
└── migrations/                 # Migrations Alembic (Flask-Migrate)
```

## 🚀 Installation locale

### Prérequis
- Python 3.12+
- PostgreSQL

### Étapes

1. Clone ce dépôt :
```bash
git clone https://github.com/farimah12/NOM-DU-REPO.git
cd NOM-DU-REPO/daara
```

2. Crée un environnement virtuel et installe les dépendances :
```bash
python -m venv venv
venv\Scripts\activate        # sous Windows
pip install -r requirements.txt
```

3. Crée une base de données PostgreSQL vide nommée `daara` :
```sql
CREATE DATABASE daara;
```

4. Vérifie/adapte le fichier `.env` à la racine (`daara/`) :
```
FLASK_APP=run.py
FLASK_CONFIG=development
SECRET_KEY=changez-cette-cle-en-production
DEV_DATABASE_URL=postgresql+psycopg2://postgres:VOTRE_MOT_DE_PASSE@localhost:5432/daara
```

5. Applique les migrations pour créer les tables :
```bash
flask db upgrade
```

6. Lance l'application :
```bash
python run.py
```

7. Ouvre `http://127.0.0.1:5000` dans ton navigateur.

## 👩‍💻 Auteure

**Adji Farimata CISSE**
Étudiante en Génie Logiciel — ISI, Dakar
📧 adjifarimahcisse@gmail.com

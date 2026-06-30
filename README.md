# Group Classes Manager

Application Python en terminal pour gerer des cours collectifs avec SQLite et SQLAlchemy.

## Fonctionnalites

- Creer un cours avec un nom, un coach, une capacite et un prix.
- Afficher tous les cours avec les places occupees et restantes.
- Inscrire une personne a un cours.
- Bloquer l'inscription si le cours est complet.
- Afficher uniquement les cours complets.

## Installation

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Lancement

```powershell
python main.py
```

La base SQLite `group_classes.db` est creee automatiquement au premier lancement.

## Organisation

- `database.py` configure la connexion a la base SQLite.
- `models.py` contient le modele ORM `Course`.
- `services.py` contient la logique metier.
- `main.py` contient le menu et les interactions dans le terminal.
- `requirements.txt` liste les dependances Python.

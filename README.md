# SGHotel Dashboard S1

Prototype indépendant réalisé avec Django pour présenter un tableau de bord hôtelier dans le cadre du périmètre S1.

## Objectif

Définir la structure et la navigation de l'interface, concevoir un tableau de bord démontrable et préparer son scénario de présentation.

## Technologies

- Python
- Django
- HTML
- CSS

## Structure du projet

- `config/` : configuration Django
- `dashboard/` : application du tableau de bord
- `dashboard/templates/dashboard/index.html` : interface HTML
- `dashboard/static/dashboard/css/style.css` : styles de l'interface
- `docs/DEMONSTRATION_S1.md` : scénario et checklist de démonstration
- `docs/COMPTE_RENDU_REUNION.md` : modèle de compte rendu

## Installation sous Windows

Dans PowerShell :

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py check
python manage.py runserver
```

Ouvrir ensuite : http://127.0.0.1:8000/dashboard/

## Limites connues

- Les chiffres et opérations affichés sont fictifs.
- Le prototype n'est pas connecté au site SGHotel ni à sa base de données.
- Il ne doit pas être présenté comme un outil exploité en conditions réelles.

Ne publiez aucune donnée réelle, aucun mot de passe et aucun secret de configuration.

## Auteur

Thérèse Dibor Faye

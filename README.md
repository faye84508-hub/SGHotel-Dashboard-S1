# SGHotel Dashboard S1

Projet Django indépendant correspondant au périmètre S1 : définir la structure et la navigation, concevoir l’interface, développer un tableau de bord démontrable, préparer la présentation et consigner les remarques.

## Lancer sous Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py check
python manage.py runserver
```

Ouvrir http://127.0.0.1:8000/dashboard/

## Contenu
- `config/` : configuration Django
- `dashboard/` : application du tableau de bord
- `dashboard/templates/dashboard/index.html` : interface HTML
- `dashboard/static/dashboard/css/style.css` : styles responsives
- `docs/DEMONSTRATION_S1.md` : scénario et checklist de démonstration
- `docs/COMPTE_RENDU_REUNION.md` : modèle de compte rendu à remplir après le meet

## Important
Les chiffres et les opérations affichés sont fictifs. Le prototype n’est pas connecté au site SGHotel ni à sa base de données. Ne publiez pas de secrets, mots de passe ou données réelles.

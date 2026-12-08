# SGHotel Dashboard S1

Prototype indépendant de tableau de bord hôtelier développé avec Django. Il sert de support de démonstration pour présenter une interface de suivi et une organisation d'indicateurs.

> **Attention :** ce projet est une démonstration. Il n'est pas connecté au système d'information de SGHotel et les chiffres affichés sont fictifs.

## Objectifs

- Structurer une interface de tableau de bord.
- Présenter des indicateurs de suivi sous forme synthétique.
- Illustrer l'utilisation de Django, de templates HTML et de CSS.

## Technologies

- Python · Django
- HTML · CSS

## Structure

| Chemin | Description |
|---|---|
| `config/` | Configuration du projet Django |
| `dashboard/` | Application du tableau de bord |
| `dashboard/templates/dashboard/index.html` | Interface principale |
| `dashboard/static/dashboard/css/style.css` | Styles |
| `docs/DEMONSTRATION_S1.md` | Scénario et checklist de démonstration |
| `docs/COMPTE_RENDU_REUNION.md` | Modèle de compte rendu |

## Installation sous Windows

Dans PowerShell :

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py check
python manage.py migrate
python manage.py runserver
```

Ouvrir ensuite `http://127.0.0.1:8000/dashboard/`.

## Installation sous Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py check
python manage.py migrate
python manage.py runserver
```

## Configuration et sécurité

La clé secrète, le mode DEBUG et les hôtes autorisés doivent être configurés par variables d'environnement. Ne pas publier de fichier `.env`, de base de données locale ou de données personnelles.

## Limites

- Les données et indicateurs sont fictifs.
- Le prototype n'est pas relié à une base de données réelle de SGHotel.
- Il ne doit pas être utilisé pour piloter une activité hôtelière réelle sans conception, intégration, tests et validation supplémentaires.

## Auteur

**Thérèse Dibor Faye** · [GitHub](https://github.com/faye84508-hub)

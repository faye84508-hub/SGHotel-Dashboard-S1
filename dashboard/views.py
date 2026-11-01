from django.shortcuts import render
from django.utils import timezone


def index(request):
    """Tableau de bord de démonstration : données fictives uniquement."""
    context = {
        "today": timezone.localdate(),
        "stats": [
            {"label": "Chambres totales", "value": "50", "icon": "bed", "tone": "blue"},
            {"label": "Chambres occupées", "value": "32", "icon": "occupied", "tone": "green", "extra": "64 %"},
            {"label": "Clients présents", "value": "48", "icon": "clients", "tone": "purple"},
            {"label": "Réservations du jour", "value": "12", "icon": "calendar", "tone": "orange"},
        ],
        "activities": [
            {"number": 1, "client": "Client démo A", "room": "101", "kind": "Arrivée", "date": "Aujourd’hui", "status": "Confirmée", "status_class": "confirmed"},
            {"number": 2, "client": "Client démo B", "room": "205", "kind": "Réservation", "date": "Aujourd’hui", "status": "En attente", "status_class": "pending"},
            {"number": 3, "client": "Client démo C", "room": "110", "kind": "Départ", "date": "Aujourd’hui", "status": "Terminée", "status_class": "done"},
        ],
        "alerts": [
            {"icon": "🔧", "text": "4 chambres en maintenance", "tone": "pink"},
            {"icon": "▣", "text": "2 réservations en attente", "tone": "yellow"},
            {"icon": "✦", "text": "6 chambres à nettoyer", "tone": "blue"},
        ],
        "occupancy": [38, 48, 51, 52, 58, 70, 68],
    }
    return render(request, "dashboard/index.html", context)

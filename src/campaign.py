"""Réglages de la campagne Admissions 2027 : les seuls à changer pour passer d'un mode à l'autre.

MODE = "interest"      la page recueille des coordonnées. Gratuit : ni dossier, ni pièces, ni paiement.
MODE = "application"   la page ouvre la candidature par étapes, avec les 20 $ US de frais.

Après un changement : python3 src/build.py. Les pages et server/campaign.js (lu par /api/apply) sont
régénérés ensemble : en mode « interest », le serveur refuse aussi toute candidature de la campagne.
"""
import os

MODE = os.environ.get("AB_MODE") or "application"

# Page de réservation des appels avec un conseiller (30 minutes, appel audio). Vide : aucun bouton d'appel n'apparaît.
BOOKING_URL = os.environ.get("AB_BOOKING_URL") or "https://calendly.com/contact-ameribridge-univ/30min"

# Vidéo de présentation : à réafficher quand elle décrira le parcours actuel.
SHOW_FILM = False

if MODE not in ("interest", "application"):
    raise SystemExit(f"campaign.MODE inconnu : {MODE}")
if BOOKING_URL and not BOOKING_URL.startswith("https://"):
    raise SystemExit("campaign.BOOKING_URL doit commencer par https://")

INTEREST = MODE == "interest"


def server_module():
    return ("// Généré par src/build.py d'après src/campaign.py. Ne pas modifier à la main.\n"
            f'export const MODE = "{MODE}";\n')

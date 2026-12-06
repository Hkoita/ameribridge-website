# Site AmeriBridge — mode d'emploi

## Générer
Les pages HTML sont produites par `src/` puis versionnées. Ne pas modifier les HTML à la main.

```bash
python3 src/build.py     # pages, sitemap, robots
python3 src/art.py       # images (lit ../_STUDIO en lecture seule ; Pillow requis)
```

- Textes des pages principales : `src/pages_main.py`, `src/pages_inner.py`.
- **Formations : `src/catalog.py` est la seule source** (15 cours certifiants, 3 Masters, 1 PhD, 4 catégories), tirée des documents « Final_Courses (1) » et « Masters and PhD (1) ». Les gabarits sont dans `src/pages_academic.py`. Ouvrir un programme = passer son `open` à `True`, puis ajuster son formulaire.
- Textes des admissions et de la confidentialité : `src/content/admissions.json`, `privacy-policy.json`. Les anciens JSON de programmes ne sont plus lus (conservés). Ne pas relancer `src/extract.py` : il écraserait les corrections.
- Coordonnées et adresse du formulaire : `src/kit.py`.

## Ce qui fonctionne
- Pré-inscription et contact : Formspree (intégration existante). Anti-spam par champ piège.
- « Register your interest » sur les formations non ouvertes : même adresse Formspree, champ `application_type = Register interest`, nom de la formation dans `program`. Ce n'est pas une candidature et rien n'est envoyé automatiquement à la personne.
- Liens WhatsApp, téléphone, e-mail.
- Paiement des frais de candidature (20 $ US, non remboursables) : lien de paiement Stripe fourni par AmeriBridge (`PAY_URL` dans `src/kit.py`), pour le programme d'anglais uniquement. Boutons sur la page anglais (`#fee`) et après l'envoi de la pré-inscription.
  - Le site ne sait pas si un paiement a eu lieu : rapprocher à la main, par l'adresse e-mail, le tableau de bord Stripe et les pré-inscriptions Formspree.
  - La page de confirmation et le reçu e-mail se règlent dans le tableau de bord Stripe.
- Anglais complet ; français sur l'accueil et le programme d'anglais.

## Événements prêts à mesurer (`window.dataLayer`)
`view_program`, `whatsapp_click`, `register_click`, `register_start`, `register_submit`, `contact_start`, `contact_submit`, `interest_start`, `interest_submit`, `payment_click` (clic vers Stripe, pas un paiement confirmé).
Aucun outil de mesure ni cookie n'est installé. Le paramètre `utm_source` (ou équivalent lu par `ab.js`) est transmis dans le champ `source` des formulaires.

## À intégrer avant d'être annoncé
- Candidature en ligne complète (dépôt des pièces) et confirmation automatique des paiements.
- Outil de mesure (GA4, Meta Pixel…) avec consentement.
- Espace étudiant / LMS, lettre d'information, réseaux sociaux.
- Conditions d'utilisation.

## Crédits photo
Page `photo-credits.html` (`pages_inner.credits`). Ajouter l'auteur de toute nouvelle photo.

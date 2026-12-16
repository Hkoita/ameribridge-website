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
- Contact : Formspree (intégration existante). Anti-spam par champ piège.
- « Register your interest » sur les formations non ouvertes : même adresse Formspree, champ `application_type = Register interest`, nom de la formation dans `program`. Ce n'est pas une candidature et rien n'est envoyé automatiquement à la personne.
- Liens WhatsApp, téléphone, e-mail.
- **Candidature en ligne (`/apply.html`, EN et FR) : un seul parcours.** Choix du programme (`?program=mgph` ou `?program=phd` le présélectionne), informations, diplôme le plus élevé, profession, lettre de motivation, résumé du projet de recherche (PhD seulement), CV à jour, copies des diplômes et des relevés de notes (obligatoires), tout autre document pertinent (facultatif), 4 Mo au total, puis paiement des frais (20 $ US, non remboursables) sur la page Stripe, puis e-mail automatique de confirmation qui nomme le programme. Processus d'admission affiché : les 7 étapes officielles (page Admissions, `#process`). Frais (`#tuition`) et calendrier académique (`#calendar`) tirés de `Tuition_Final.docx` et du document programmes. Le code est dans `api/` et `server/` (voir « Candidature en ligne » ci-dessous). **Il ne fonctionne qu'une fois les réglages ci-dessous faits** ; sans eux `/api/apply` répond « indisponible » et le formulaire le dit au candidat.
- Anglais complet ; français sur l'accueil, la préparation en anglais, la candidature et la page de confirmation.

## Candidature en ligne
Fonctionnement :
1. `POST /api/apply` (`server/handlers.js`) contrôle le dossier (type réel des fichiers lu dans les premiers octets, PDF uniquement, 4 Mo en tout), crée la session de paiement Stripe (20 $ US fixé côté serveur, référence `AB-XXXXXXXX`), puis envoie à l'équipe un e-mail « NOT SUBMITTED (unpaid) » qui garde les documents en pièces jointes. Le candidat ne reçoit aucun e-mail avant d'avoir payé. Si Stripe ou l'e-mail échoue, le candidat n'est pas envoyé payer.
2. Le candidat paie sur la page Stripe, puis revient sur `/application-received.html`.
3. `POST /api/stripe-webhook` reçoit l'événement `checkout.session.completed` (signature vérifiée), contrôle que le paiement est bien de 20 $ US, envoie l'e-mail automatique au candidat (en français s'il a candidaté depuis la page française) et « APPLICATION SUBMITTED (paid) » à l'équipe. Il marque ensuite le paiement chez Stripe (`metadata.notified`) pour qu'un événement renvoyé ne produise pas de doublon, et signale à l'équipe un éventuel second paiement de la même personne pour le même programme. Les autres paiements du compte Stripe sont ignorés (il faut `metadata.kind = application`).
- Aucune base de données : les informations du dossier sont dans les métadonnées de la session Stripe, les documents dans l'e-mail de l'équipe. Les documents ne sont stockés ni sur le site ni dans le dépôt.
- Les photos (une ou plusieurs pages) deviennent un PDF dans le navigateur ; si le dossier dépasse 4 Mo, les photos sont allégées ensemble (jusqu'à 1600 px). Un PDF de plus de 4 Mo est refusé avec le conseil de photographier les pages. Aller au-delà de 4 Mo demandera un stockage de fichiers (la requête est limitée à 4,5 Mo par la plateforme).

Réglages à faire dans Vercel (Project Settings, Environment Variables), jamais dans le dépôt :
- `STRIPE_SECRET_KEY` : clé secrète Stripe (clé `sk_test_` pour un essai, `sk_live_` en production).
- `STRIPE_WEBHOOK_SECRET` : secret de signature du point de terminaison Stripe `https://www.ameribridge-univ.org/api/stripe-webhook`. Événements écoutés : `checkout.session.completed`, `checkout.session.async_payment_succeeded`, `checkout.session.async_payment_failed`, `checkout.session.expired` et `payment_intent.payment_failed` (carte ou portefeuille refusé : message d'aide immédiat avec le lien pour réessayer).
- `RESEND_API_KEY` : clé Resend ; le domaine `ameribridge-univ.org` doit être vérifié chez Resend (enregistrements DNS).
- `MAIL_FROM` : expéditeur, par exemple `AmeriBridge University <adresse@ameribridge-univ.org>` (domaine vérifié).
- `ADMISSIONS_EMAIL` : adresse qui reçoit les dossiers et les documents.
- `SITE_URL` (facultatif) : adresse de retour après paiement, `https://www.ameribridge-univ.org` par défaut.

Contrôles : `npm test` (41 essais, Stripe et Resend simulés) ; `node tests/dev-server.mjs` lance le site en local avec Stripe et Resend simulés pour essayer le parcours complet sans rien envoyer ni payer.
Une fois le parcours en service, désactiver l'ancien lien de paiement Stripe (il permettrait de payer sans déposer de documents).

- Anglais complet ; français sur l'accueil, la préparation en anglais, la candidature et la page de confirmation.

## Campagne Admissions 2027 : deux modes
Réglage unique dans `src/campaign.py`, puis `python3 src/build.py`. Les pages et `server/campaign.js` changent ensemble.

- `MODE = "interest"` : le bouton principal mène au formulaire « Être informé de l'ouverture » (programme, nom, e-mail, pays, WhatsApp facultatif, accord obligatoire). Aucun paiement, aucune pièce. `/admissions-2027/apply` montre le même formulaire, et `/api/apply` refuse les candidatures de la campagne (403 `not_open`). La vidéo n'est pas affichée : elle invite à candidater et à payer.
- `MODE = "application"` : la candidature par étapes et les 20 $ US.
- `BOOKING_URL` : adresse de la page de rendez-vous. Vide, aucun bouton d'appel n'apparaît.

`POST /api/lead` avec `interest=on` prévient l'équipe, puis confirme à la personne (une fois par adresse, programme et jour). La page n'annonce cet e-mail que si le serveur l'a vraiment envoyé. Si les réglages Resend manquent ou si l'envoi échoue, les coordonnées partent par Formspree, sans confirmation à la personne. L'arrêt des e-mails se fait par message à contact@ameribridge-univ.org : retirer la personne de la liste à la main.

Le mode ne concerne que les pages `/admissions-2027`. La candidature habituelle (`/apply.html`) n'en dépend pas.
Mesure : l'événement `Lead` part quand les coordonnées sont arrivées, avec l'accord du visiteur et sans donnée personnelle. Identifiants publics à la génération : `AB_PIXEL_ID`, `AB_GA4_ID`.

## Événements prêts à mesurer (`window.dataLayer`)
`view_program`, `whatsapp_click`, `register_click`, `apply_start`, `apply_submit` (envoi du dossier, avant le paiement), `apply_received` (retour de la page de paiement), `contact_start`, `contact_submit`, `interest_start`, `interest_submit`.
Aucun outil de mesure ni cookie n'est installé. Le paramètre `utm_source` (ou équivalent lu par `ab.js`) est transmis dans le champ `source` des formulaires.

## À intégrer avant d'être annoncé
- Outil de mesure (GA4, Meta Pixel…) avec consentement.
- Espace étudiant / LMS, lettre d'information, réseaux sociaux.
- Conditions d'utilisation.

## Crédits photo
Page `photo-credits.html` (`pages_inner.credits`). Ajouter l'auteur de toute nouvelle photo.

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
- **Candidature en ligne (`/apply.html`, EN et FR) : un seul parcours.** Choix du programme (`?program=mgph` ou `?program=phd` le présélectionne), informations, diplôme le plus élevé, profession, lettre de motivation, résumé du projet de recherche (PhD seulement), CV à jour, copies des diplômes et des relevés de notes (obligatoires), tout autre document pertinent (facultatif), 10 Mo par document, rendez-vous avec un conseiller choisi **dans le formulaire** (calendrier Calendly intégré), puis envoi **sans paiement**, et enfin paiement des frais (20 $ US, non remboursables) sur la page Stripe avec le lien envoyé après l’échange (depuis le 27 déc. 2026). Processus d'admission affiché : les 7 étapes officielles (page Admissions, `#process`). Frais (`#tuition`) et calendrier académique (`#calendar`) tirés de `Tuition_Final.docx` et du document programmes. Le code est dans `api/` et `server/` (voir « Candidature en ligne » ci-dessous). **Il ne fonctionne qu'une fois les réglages ci-dessous faits** ; sans eux `/api/apply` répond « indisponible » et le formulaire le dit au candidat.
- Anglais complet ; français sur l'accueil, la préparation en anglais, la candidature et la page de confirmation.

## Candidature en ligne
Fonctionnement :
1. Au choix d'une pièce, la page demande `GET /api/upload` : le coffre est-il relié ? Si oui, chaque document peut faire 10 Mo.
2. À l'envoi, `POST /api/upload` contrôle le formulaire et renvoie une adresse de dépôt signée par document (30 minutes, ce seul fichier, PDF, 10 Mo). Le navigateur y dépose les PDF directement.
3. `POST /api/apply` (`server/handlers.js`) relit les documents (au coffre ou dans l'envoi, type réel lu dans les premiers octets). Il prépare sans la montrer une session de paiement Stripe (20 $ US fixé côté serveur, référence `AB-XXXXXXXX`, `metadata.hold`), envoie à l'équipe « APPLICATION RECEIVED (call, then payment) » **avec les documents** (au-delà de 18 Mo, un e-mail par document) et le lien de paiement à transmettre après l'échange, puis envoie au candidat un accusé de réception, avec le lien de rendez-vous seulement s'il n'est pas déjà pris. Si Stripe ne répond pas, la candidature est gardée et l'e-mail à l'équipe le signale.
4. Le candidat arrive sur `application-received.html`, réserve son appel, puis reçoit du conseiller le lien `/payer/…` ou `/pay/…`. Si la page préparée a expiré, ce lien en ouvre une nouvelle.
5. `POST /api/stripe-webhook` reçoit `checkout.session.completed` (signature vérifiée), contrôle que le paiement est bien de 20 $ US, envoie la confirmation au candidat puis « APPLICATION SUBMITTED (paid) » à l'équipe. Il marque ensuite le paiement chez Stripe (`metadata.notified`) contre les doublons et signale un éventuel second paiement. Les autres paiements du compte sont ignorés (`metadata.kind = application`).

**Le coffre** (`server/vault.js`) : magasin Vercel Blob privé `ameribridge-candidatures` (région iad1), relié au projet (`BLOB_STORE_ID`, aucune clé à copier : OIDC). Dossier `candidatures/<identifiant>/` par candidature. **Tout s'efface seul au bout de 45 jours.** Offre gratuite : 1 Go, 2 000 envois ou écritures par mois ; au-delà le coffre est bloqué 30 jours et l'envoi classique prend le relais.

**Si le coffre manque ou tombe en panne**, le site revient à l'envoi classique : 4 Mo au total, documents joints au même e-mail à l'équipe.

- Aucune base de données : les informations sont dans le coffre et dans les métadonnées de la session Stripe.
- Les photos (une ou plusieurs pages) deviennent un PDF dans le navigateur.

Réglages à faire dans Vercel (Project Settings, Environment Variables), jamais dans le dépôt :
- `STRIPE_SECRET_KEY` : clé secrète Stripe (clé `sk_test_` pour un essai, `sk_live_` en production).
- `STRIPE_WEBHOOK_SECRET` : secret de signature du point de terminaison Stripe `https://www.ameribridge-univ.org/api/stripe-webhook`. Événements écoutés : `checkout.session.completed`, `checkout.session.async_payment_succeeded`, `checkout.session.async_payment_failed`, `checkout.session.expired` et `payment_intent.payment_failed` (carte ou portefeuille refusé : message d'aide immédiat avec le lien pour réessayer).
- `RESEND_API_KEY` : clé Resend ; le domaine `ameribridge-univ.org` doit être vérifié chez Resend (enregistrements DNS).
- `MAIL_FROM` : expéditeur, par exemple `AmeriBridge University <adresse@ameribridge-univ.org>` (domaine vérifié).
- `ADMISSIONS_EMAIL` : adresse qui reçoit les dossiers et les documents.
- `SITE_URL` (facultatif) : adresse de retour après paiement, `https://www.ameribridge-univ.org` par défaut.

Contrôles : `npm test` (70 essais, Stripe et Resend simulés) ; `node tests/dev-server.mjs` lance le site en local avec Stripe et Resend simulés pour essayer le parcours complet sans rien envoyer ni payer.
Une fois le parcours en service, désactiver l'ancien lien de paiement Stripe (il permettrait de payer sans déposer de documents).

- Anglais complet ; français sur l'accueil, la préparation en anglais, la candidature et la page de confirmation.

## Lien court de paiement

`https://ameribridge-univ.org/payer/AB-XXXXXXXX` (français) ou `/pay/AB-XXXXXXXX` (anglais), avec la référence de la candidature. À envoyer par WhatsApp à la place de l'adresse Stripe. La page ne montre rien de personnel ; au clic, `api/pay.js` retrouve chez Stripe la page de paiement encore ouverte ou le lien de reprise, sinon en ouvre une nouvelle avec les mêmes informations, et ne propose jamais un second paiement. Aucun lien de paiement n'est enregistré dans le dépôt.

## Campagne Admissions 2027 : deux modes
Réglage unique dans `src/campaign.py`, puis `python3 src/build.py`. Les pages et `server/campaign.js` changent ensemble.

- `MODE = "interest"` : le bouton principal mène au formulaire « Être informé de l'ouverture » (programme, nom, e-mail, pays, WhatsApp facultatif, accord obligatoire). Aucun paiement, aucune pièce. `/admissions-2027/apply` montre le même formulaire, et `/api/apply` refuse les candidatures de la campagne (403 `not_open`). La vidéo n'est pas affichée : elle invite à candidater et à payer.
- `MODE = "application"` : la candidature par étapes et les 20 $ US.
- `BOOKING_URL` : adresse de la page de rendez-vous. Vide, aucun bouton d'appel ni étape « Rendez-vous » n'apparaît.
  Le calendrier s'ouvre dans la page (`call_box()` dans `src/pages_landing.py`, `[data-call]` dans `assets/js/ab.js`), déjà rempli : nom, e-mail, WhatsApp, programme, référence. Quand Calendly annonce la réservation, le champ `call` passe à `booked` ; `told` = le candidat dit l'avoir prise dans un autre onglet. Les deux questions de Calendly doivent rester dans cet ordre : programme (`a1`), WhatsApp (`a2`).

`POST /api/lead` avec `interest=on` prévient l'équipe, puis confirme à la personne (une fois par adresse, programme et jour). La page n'annonce cet e-mail que si le serveur l'a vraiment envoyé. Si les réglages Resend manquent ou si l'envoi échoue, les coordonnées partent par Formspree, sans confirmation à la personne. L'arrêt des e-mails se fait par message à contact@ameribridge-univ.org : retirer la personne de la liste à la main.

Le mode ne concerne que les pages `/admissions-2027`. La candidature habituelle (`/apply.html`) n'en dépend pas.
Mesure : l'événement `Lead` part quand les coordonnées sont arrivées, avec l'accord du visiteur et sans donnée personnelle. Identifiants publics à la génération : `AB_PIXEL_ID`, `AB_GA4_ID`.

## Événements prêts à mesurer (`window.dataLayer`)
`view_program`, `whatsapp_click`, `register_click`, `apply_start`, `apply_submit` (envoi du dossier, sans paiement), `apply_received` (page « candidature reçue »), `contact_start`, `contact_submit`, `interest_start`, `interest_submit`.
Aucun outil de mesure ni cookie n'est installé. Le paramètre `utm_source` (ou équivalent lu par `ab.js`) est transmis dans le champ `source` des formulaires.

## À intégrer avant d'être annoncé
- Outil de mesure (GA4, Meta Pixel…) avec consentement.
- Espace étudiant / LMS, lettre d'information, réseaux sociaux.
- Conditions d'utilisation.

## Crédits photo
Page `photo-credits.html` (`pages_inner.credits`). Ajouter l'auteur de toute nouvelle photo.

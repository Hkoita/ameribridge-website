---
name: AmeriBridge University
description: Site de recrutement bâti sur la Double Voie
colors:
  navy: "#001F3F"
  navy-2: "#06294D"
  teal: "#0089AA"
  deep: "#00566E"
  sky: "#8FD0DE"
  gold: "#F2BB26"
  mist: "#E9F4F7"
  paper: "#FBFAF7"
  white: "#FFFFFF"
  slate: "#4A5B6E"
typography:
  display:
    fontFamily: "Outfit, system-ui, sans-serif"
    fontSize: "clamp(2.7rem, 6.4vw, 6rem)"
    fontWeight: 800
    lineHeight: 1.02
    letterSpacing: "-0.025em"
  accent:
    fontFamily: "Fraunces, Georgia, serif"
    fontWeight: 500
  headline:
    fontFamily: "Outfit, system-ui, sans-serif"
    fontSize: "clamp(2.2rem, 4.8vw, 4.5rem)"
    fontWeight: 800
    lineHeight: 1.02
  body:
    fontFamily: "Outfit, system-ui, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.65
  data:
    fontFamily: "PT Mono, ui-monospace, monospace"
    fontSize: "0.86rem"
    lineHeight: 1.6
rounded:
  turn: "0 0 28px 0"
spacing:
  s1: "8px"
  s2: "16px"
  s3: "24px"
  s4: "40px"
  s5: "64px"
  s6: "96px"
  s7: "136px"
components:
  button-primary:
    backgroundColor: "{colors.gold}"
    textColor: "{colors.navy}"
    rounded: "{rounded.turn}"
    height: "54px"
    padding: "0 28px"
  button-dark:
    backgroundColor: "{colors.navy}"
    textColor: "{colors.white}"
    rounded: "{rounded.turn}"
    height: "54px"
  button-whatsapp:
    backgroundColor: "{colors.white}"
    textColor: "{colors.navy}"
    rounded: "{rounded.turn}"
    height: "54px"
  announce:
    backgroundColor: "{colors.gold}"
    textColor: "{colors.navy}"
---

# Design System: AmeriBridge University

## Overview
La Double Voie structure le site : elle passe derrière les personnes dans le héros et les portraits, se trace au défilement dans le parcours en cinq étapes, souligne la navigation et sépare les grandes sections. Le site refuse le gabarit universitaire à cartes identiques : champs marine, photographies immersives, listes à filets.

## Colors
Marine (`navy`) porte les fonds et le texte. Or (`gold`) désigne l'action. Canard (`teal`) appartient aux voies ; `deep` aux accents sur fond clair, `sky` sur fond sombre. `mist` et `paper` alternent les sections claires. Le vert WhatsApp (#25D366) est réservé au glyphe et au bouton flottant.

### Named Rules
**4:1:2.** Voie canard 4u, écart 1u, voie or 2u ; l'or reste à droite du sens de marche. Droites et quarts de cercle seulement (rayon ≥ 8u).

## Typography
Outfit pour tout. Une seule phrase en Fraunces italique par titre. PT Mono réservée aux dates et aux données.

## Layout
Largeur 1320 px, marge `clamp(20px,5vw,72px)`. Sections en deux colonnes jusqu'à 860 px. Menu plein écran sous 1060 px. Mosaïques de formations sur 12 colonnes, asymétriques (7+5 / 5+7 pour les catégories ; 8+4, 4+8 ou 8+4+4+4+4 pour les cours). Héros : composition ordinateur (2400×1350) ou portrait (1080×1350) sous 900 px ; réglages propres aux tablettes en portrait et aux petits téléphones.

## Elevation & Depth
La profondeur vient des calques (fond, voies, personne détourée), pas des ombres. Ombre réservée au formulaire.

## Shapes
Angles droits, avec un seul angle en quart de cercle (`turn`) qui reprend le virage des voies.

## Components
- **Boutons** : `.btn`, variantes `.ghost`, `.dark`, `.wa`, `.small` ; trait canard au survol et au focus ; état désactivé pendant l'envoi.
- **Héros** : `.hero` — 4 vues, défilement 7 s, pause, précédent/suivant, points, balayage ; images 2 à 4 chargées à la demande.
- **Parcours** : `.route` — liste ordonnée, voies remplies selon le défilement.
- **Listes** : `.facts`, `.rows`, `.pillars`, `.marks` (puce à deux voies).
- **Cartes de catégorie** : `.mosaic > .acard` — photo plein cadre, voile marine, titre sur l'image, voies derrière la personne détourée ou dans un coin libre, statut en haut à gauche, carte entière cliquable.
- **Cartes de formation** : `.pgrid > .pcard` (`.wide`, `.half`, `.portrait`) — recadrage paysage pour les cartes larges, portrait sinon.
- **Disponibilité** : `.avail` (« Coming Soon », contour) et `.avail.open` (or, point animé). Jamais au-dessus d'un titre : toujours dans un angle ou sur une ligne de liste.
- **Héros académique** : `.ahero.full` (photo plein cadre) ou `.split` (photo à droite fondue dans le marine, pour les sujets proches du centre ou sombres).
- **Repères** : `.keys` (bande de faits), `.composition` (barres proportionnelles aux crédits ; semestres), `.compare` (tableau défilant), parcours `.route` sur fond clair avec `.on-paper`.
- **Méga-menu** : `.has-mega` — panneau sur ordinateur (clic, survol, Échap), accordéon dans le menu mobile.
- Hors programme d'anglais, le bouton permanent dit « Apply for English ».
- **FAQ** : `details/summary` natif.
- **Formulaires** : `.form` — libellés visibles, erreurs sous le champ, message d'échec, panneau de confirmation.
- **Barre d'action** : `.dock` — Pré-inscription + WhatsApp sur mobile, bouton flottant sur ordinateur ; masquée près du formulaire et du pied de page.
- **Pages légales** : `kit.page()` + `.prose`, date de mise à jour en PT Mono, renvois `.legal-more` vers les autres politiques et bouton WhatsApp ; `.legal-choice` (politique des cookies) pour revenir sur l'accord de mesure.

## Landing pages de campagne (`assets/css/lp.css`, `assets/js/lp.js`, `src/pages_landing.py`)
Mode Persuade : une page par campagne publicitaire, sans menu, une seule action (« Start your application »). Réutilisables pour une autre rentrée en changeant `BASE` et `VARIANTS`.
- **Gabarit** : `body.lp` ; `.lp-top` (logo, langue, bouton or) devient plein au défilement ; `.lp-foot` liste toutes les politiques.
- **Héros** : `.lp-hero` — photo détourée en calques (`.lp-art`, version portrait et `.wide`), voies tracées par `kit.lanes()`, titre lisible dès la première image (aucune opacité de départ), faits en `.lp-points`, montant des frais en `.lp-fee` sous le bouton.
- **Carte de programme** : `.lp-program` — photo, intitulé officiel, phrase en Fraunces, liste `.lp-program-line` (PT Mono à gauche), détails repliables `.lp-more`, bouton qui présélectionne le programme.
- **Parcours** : `.lp-road` — étapes datées, voie qui se remplit au défilement ; toujours suivi de la mention « la préparation ne garantit pas l'admission ».
- **Conditions** : `.lp-tabs` (onglets accessibles au clavier) + `.lp-check` — auto-vérification indicative à boutons segmentés `.lp-seg`, résultat `.lp-result`, rien n'est envoyé.
- **Frais** : `.lp-now` (payé aujourd'hui, grand montant) face à `.lp-later` (tableau de ce qui vient après l'admission).
- **Candidature par étapes** : `.lp-progress` (`li.past`, `li.now` ; jamais `.done`, réservé au panneau de succès), `.lp-step`, barre `.lp-nav` collée en bas sur téléphone, compteur de poids `.lp-meter`, récapitulatif `.lp-review` avec « Modifier », panneau `.lp-pending` quand un paiement attend, `.lp-confirm` après vérification serveur.
- **Consentement** : `.lp-consent` — bandeau compact en bas, deux boutons de même poids (Refuser / Accepter), seulement si un outil de mesure est réglé.
- Règles : interlignage des titres 0,92 à 0,95 ; deux colonnes de faits sous 480 px ; montants en `nowrap` ; aucune animation qui cache un texte au chargement ; respect de `prefers-reduced-motion`.

## Do's and Don'ts
### Do:
- Garder les personnes devant les voies ; jamais de voie sur un visage.
- Annoncer « Bientôt » pour tout programme fermé.
- Préciser que les photographies sont des illustrations.
### Don't:
- Pas de texte posé sur les voies.
- Pas de surtitre au-dessus des titres, pas de grille de cartes identiques (varier les largeurs, donner à chaque carte sa propre photo).
- Pas de bouton de candidature sur un programme fermé.
- Aucune statistique, accréditation, témoignage, tarif ou partenaire non confirmé.
- Pas de personne (banque d'images ou générée par IA) présentée comme un étudiant ou un enseignant d'AmeriBridge, ni de campus présenté comme celui d'AmeriBridge.

# État du site Mon Menuisier

Dernier point : 3 décembre 2026. Première version complète, publiée en aperçu non indexable : https://geeruoss.github.io/mon-menuisier/

Contrôles du 3 décembre sur l'aperçu publié : pages et image de partage en 200, adresse inexistante en 404, HTTPS forcé, `noindex` présent. Safari réel (simulateur iPhone 17, iOS 26.3) : accueil, formulaire et ouverture de WhatsApp avec le message prérempli. Le bouton d'envoi est un vrai lien `wa.me` mis à jour en direct (pas de `window.open`, que Safari peut bloquer).

## Ce qui existe

- 17 pages et une page 404 : accueil, prestations (portes, fenêtres, parquets, cuisines, armoires), après un cambriolage, gérances, Martigny, Sion, zone d'intervention, à propos, contact, mentions légales, confidentialité, conditions.
- Formulaire en trois touches qui compose le message WhatsApp en direct (aucun envoi ni stockage par le site), bouton WhatsApp flottant, bulle après 5 secondes.
- Identité reprise du logo : orange #F1960A, indigo #382A85. Police Archivo hébergée avec le site.
- Données structurées : entreprise, prestations, questions fréquentes, fil d'Ariane.

## Socle de livraison

| Point | État au 3 décembre 2026 |
|---|---|
| 1. Confidentialité | Vérifié : page dédiée, liée dans le pied de page. |
| 2. Conditions d'utilisation | Vérifié : page proportionnée, sans engagement commercial inventé. |
| 3. Secrets | Vérifié : aucun secret dans le dépôt ni dans le build (gitleaks). |
| 4. HTTPS | Aperçu GitHub Pages en HTTPS. Domaine final : à contrôler lors de la bascule. |
| 5. Consentement | Non applicable : aucun traceur, aucune mesure d'audience, polices locales. |
| 6. Titres | Vérifié : un titre unique par page (`scripts/verifier.py`). |
| 7. Descriptions | Vérifié : une description unique par page. |
| 8. Partage social | Vérifié : carte 1200 × 630, `assets/img/partage.jpg`. |
| 9. Favicon | Vérifié : buste du menuisier du logo. |
| 10. Plan du site | Généré pour le domaine final. Sans effet sur l'aperçu. |
| 11. Robots | Aperçu en `noindex, nofollow`. Production : `index, follow` avec `SITE_MODE=production`. |
| 12. Alternatives aux images | Vérifié : textes alternatifs sur les images informatives. |
| 13. Images | Vérifié : WebP en quatre largeurs, JPEG de secours, dimensions explicites. |
| 14. Vitesse | Non mesurée : quota de l'API PageSpeed dépassé le 3 décembre. À refaire. |
| 15. Contraste | Texte indigo nuit sur papier, sur orange et blanc sur indigo : supérieurs à 7:1. |
| 16. Responsive | Vérifié sur 18 pages à 320, 390, 768, 1440 et 1920 px : aucun débordement. Émulation, pas un vrai téléphone. |
| 17. Page 404 | Vérifié : page personnalisée, statut 404 constaté sur l'aperçu publié. |
| 18. Liens | Vérifié : `scripts/verifier.py` contrôle tous les liens internes et les images. |
| 19. Formulaire | Vérifié : message composé, validation du nom, lien `wa.me` intercepté pendant les tests (aucun message envoyé). |
| 20. Mesure d'audience | À compléter : aucun outil installé. À décider avec le client. |

## Zone annoncée

Décision de Guillermo du 3 décembre 2026 : l'accueil et l'aperçu de partage annoncent « menuisier en Bas-Valais », sans citer Martigny ni Sion, tant que le client n'a pas précisé sa zone. Les pages Martigny, Sion et zone d'intervention existent encore avec leur contenu d'origine ; les ajuster quand la zone est confirmée.

## À confirmer avec le client

- Téléphone : le site actuel et le véhicule affichent 079 852 45 77. Le numéro WhatsApp transmis est le 079 280 32 86, dont le profil WhatsApp affiche un autre nom d'entreprise. Lequel afficher pour les appels ?
- Les réponses des questions fréquentes et les listes de localités autour de Martigny, Sion, Monthey et Sierre.
- Les photos sont des illustrations (Unsplash). À remplacer par de vraies photos de ses chantiers : voir `docs/medias.md`.
- Numéro IDE et horaires, pour les mentions légales et la fiche Google.
- Accès au domaine mon-menuisier.ch (aujourd'hui chez Wix) pour la bascule, et à la Search Console existante.

## Bascule vers le domaine final (pas encore faite)

1. Générer avec `SITE_MODE=production` : pages indexables, plan du site, balise de vérification Google reprise du site actuel, relais des quatre anciennes adresses Wix.
2. Brancher le domaine sur l'hébergement choisi, contrôler HTTPS et les redirections avec et sans `www`.
3. Soumettre le plan du site dans la Search Console et suivre l'indexation.

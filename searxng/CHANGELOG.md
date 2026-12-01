# Changelog

## 1.0.25

- Statistiques des moteurs activées (`enable_metrics: true`) : la page « Statistiques des moteurs »
  affiche temps de réponse et erreurs. Données locales, remises à zéro à chaque redémarrage.

## 1.0.24

- Nouvelle option `contact_url` (par défaut : l'URL de ce dépôt). Sans elle, Wikipedia,
  Wikidata et OpenStreetMap refusaient de se charger.

## 1.0.23

- Dépôt recréé sous `James08pc/searxng-home-assistant` (fork de `tmoreton/searxng-home-assistant`).
- Les options de l'add-on sont maintenant réellement appliquées : `settings.yml` est généré au démarrage.
- 35 moteurs configurables (web, actualités, savoirs, images, vidéos, cartes, développement).
- Nouvelles options `language` (défaut `fr`) et `base_url` (reverse proxy).
- Clé secrète générée aléatoirement et persistée dans `/data/secret_key`.
- Architectures limitées à celles publiées par l'image SearXNG officielle (aarch64, amd64, armv7).
- `enable_reddit` conservée mais sans effet (moteur retiré de SearXNG).

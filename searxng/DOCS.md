# SearXNG Search Engine

Métamoteur de recherche respectueux de la vie privée, exposé sur le port **8080**
(interface web et API JSON : `http://<ip-ha>:8080/search?q=...&format=json`).

## Options

| Option | Description |
| --- | --- |
| `safe_search` | Filtrage du contenu : `0` désactivé, `1` modéré, `2` strict |
| `language` | Langue de recherche et d'interface par défaut (ex. `fr`, `fr-FR`, `en`) |
| `base_url` | (facultatif) URL publique si SearXNG est derrière un reverse proxy, ex. `https://search.exemple.fr/` |
| `contact_url` | (facultatif) URL de contact exigée par Wikipedia, Wikidata et OpenStreetMap. Par défaut : l'URL de ce dépôt |
| `enable_<moteur>` | Active ou désactive chaque moteur de recherche |

La configuration `settings.yml` est régénérée à chaque démarrage à partir de ces options.
Une clé secrète unique est générée au premier démarrage et conservée dans `/data/secret_key`.

## Remarques

- `enable_reddit` n'a plus d'effet : le moteur Reddit a été retiré de SearXNG.
  L'option est conservée pour ne pas invalider les configurations existantes.
- Le limiteur de requêtes est désactivé (il nécessite Valkey/Redis) : n'exposez pas
  l'instance publiquement sans authentification devant.

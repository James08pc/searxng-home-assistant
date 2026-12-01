# SearXNG pour Home Assistant

Dépôt d'add-on Home Assistant pour [SearXNG](https://github.com/searxng/searxng),
un métamoteur de recherche respectueux de la vie privée.

Fork personnel de [tmoreton/searxng-home-assistant](https://github.com/tmoreton/searxng-home-assistant)
avec une configuration en français et 35 moteurs configurables depuis l'interface de HA.

## Installation

1. **Paramètres → Modules complémentaires → Boutique → ⋮ → Dépôts**
2. Ajouter `https://github.com/James08pc/searxng-home-assistant`
3. Installer **SearXNG Search Engine**, puis le démarrer.
4. Ouvrir `http://homeassistant.local:8080`.

## Vérifier

```bash
curl 'http://homeassistant.local:8080/search?q=test&format=json'
```

Voir [searxng/DOCS.md](searxng/DOCS.md) pour le détail des options.

#!/bin/sh
set -eu

echo "[ha-searxng] Génération de la configuration depuis /data/options.json..."
/usr/local/searxng/.venv/bin/python /usr/local/searxng/ha/ha_config.py

exec /usr/local/searxng/entrypoint.sh

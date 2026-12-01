"""Build SearXNG settings.yml from the Home Assistant add-on options."""

import json
import os
import secrets
import sys

import yaml

OPTIONS_PATH = "/data/options.json"
SECRET_PATH = "/data/secret_key"
BASE_PATH = "/usr/local/searxng/ha/settings.base.yml"
DEFAULT_CONTACT_URL = "https://github.com/James08pc/searxng-home-assistant"
TARGET_PATH =os.environ.get("SEARXNG_SETTINGS_PATH", "/etc/searxng/settings.yml")

# add-on option -> SearXNG engine name(s)
ENGINES = {
    "enable_google": ["google"],
    "enable_duckduckgo": ["duckduckgo"],
    "enable_brave": ["brave"],
    "enable_bing": ["bing"],
    "enable_qwant": ["qwant"],
    "enable_startpage": ["startpage"],
    "enable_mojeek": ["mojeek"],
    "enable_google_news": ["google news"],
    "enable_bing_news": ["bing news"],
    "enable_wikipedia": ["wikipedia"],
    "enable_wikidata": ["wikidata"],
    "enable_wiktionary": ["wiktionary"],
    "enable_google_scholar": ["google scholar"],
    "enable_arxiv": ["arxiv"],
    "enable_google_images": ["google images"],
    "enable_bing_images": ["bing images"],
    "enable_duckduckgo_images": ["duckduckgo images"],
    "enable_youtube": ["youtube"],
    "enable_vimeo": ["vimeo"],
    "enable_google_videos": ["google videos"],
    "enable_bing_videos": ["bing videos"],
    "enable_duckduckgo_videos": ["duckduckgo videos"],
    "enable_openstreetmap": ["openstreetmap"],
    "enable_apple_maps": ["apple maps"],
    "enable_photon": ["photon"],
    "enable_google_play_apps": ["google play apps"],
    "enable_github": ["github"],
    "enable_gitlab": ["gitlab"],
    "enable_stackoverflow": ["stackoverflow"],
    "enable_pypi": ["pypi"],
    "enable_npm": ["npm"],
    "enable_docker_hub": ["docker hub"],
    "enable_mdn": ["mdn"],
    "enable_archlinux": ["arch linux wiki"],
    # The reddit engine was removed from SearXNG; the option is kept so
    # existing add-on configurations stay valid.
    "enable_reddit": [],
}


def log(msg):
    print(f"[ha-searxng] {msg}", flush=True)


def load_options():
    try:
        with open(OPTIONS_PATH, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        log(f"{OPTIONS_PATH} introuvable, valeurs par défaut utilisées")
        return {}


def secret_key():
    if os.path.isfile(SECRET_PATH):
        with open(SECRET_PATH, encoding="utf-8") as f:
            key = f.read().strip()
        if key:
            return key
    key = secrets.token_hex(32)
    with open(SECRET_PATH, "w", encoding="utf-8") as f:
        f.write(key)
    os.chmod(SECRET_PATH, 0o600)
    log("Nouvelle clé secrète générée dans /data/secret_key")
    return key


def main():
    opts = load_options()
    with open(BASE_PATH, encoding="utf-8") as f:
        settings = yaml.safe_load(f)

    settings["server"]["secret_key"] = secret_key()
    settings["search"]["safe_search"] = int(opts.get("safe_search", 0))

    language = (opts.get("language") or "").strip()
    if language:
        settings["search"]["default_lang"] = language
        settings["ui"]["default_locale"] = language.split("-")[0]

    # Wikipedia, Wikidata and OpenStreetMap refuse to load without a contact URL
    contact_url = (opts.get("contact_url") or "").strip() or DEFAULT_CONTACT_URL
    settings["general"]["contact_url"] = contact_url

    base_url = (opts.get("base_url") or "").strip()
    if base_url:
        settings["server"]["base_url"] = base_url.rstrip("/") + "/"

    enabled = []
    for option, names in ENGINES.items():
        if opts.get(option, True):
            enabled.extend(names)

    if enabled:
        settings["use_default_settings"] = {"engines": {"keep_only": enabled}}
        settings["engines"] = [{"name": n, "disabled": False} for n in enabled]
    else:
        log("Aucun moteur activé : moteurs par défaut de SearXNG conservés")

    os.makedirs(os.path.dirname(TARGET_PATH), exist_ok=True)
    with open(TARGET_PATH, "w", encoding="utf-8") as f:
        yaml.safe_dump(settings, f, allow_unicode=True, sort_keys=False)

    log(f"{len(enabled)} moteur(s) activé(s) : {', '.join(enabled)}")
    log(f"safe_search={settings['search']['safe_search']}, langue={settings['search']['default_lang']}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # noqa: BLE001
        log(f"ERREUR lors de la génération de la configuration : {exc}")
        sys.exit(1)

FROM docker.io/searxng/searxng:latest

# Base settings; the engine list and options are applied at startup by ha_config.py
COPY settings.yml /usr/local/searxng/ha/settings.base.yml
COPY ha_config.py /usr/local/searxng/ha/ha_config.py
COPY run.sh /usr/local/searxng/ha/run.sh
RUN chmod +x /usr/local/searxng/ha/run.sh

ENV SEARXNG_SETTINGS_PATH=/etc/searxng/settings.yml

EXPOSE 8080

# Generate settings.yml from /data/options.json, then hand over to the upstream entrypoint
ENTRYPOINT ["/usr/local/searxng/ha/run.sh"]

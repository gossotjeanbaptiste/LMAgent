import json
import mise_a_jour


def reglages():
    """(automatique ?, dépôt) d'après config.json."""
    try:
        c = json.loads(mise_a_jour.emplacements.config_agent().read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        c = {}
    depot = str(c.get("mises_a_jour_depot") or mise_a_jour.DEPOT_DEFAUT)
    if depot.strip().lower() == mise_a_jour.ANCIEN_DEPOT:   # dépôt renommé : ne pas dépendre de la redirection de GitHub
        depot = mise_a_jour.DEPOT_DEFAUT
    return bool(c.get("mises_a_jour_auto", True)), depot

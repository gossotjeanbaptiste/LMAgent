import coffre
import reglages


def proteger(cfg):
    """Chiffre sur place les secrets encore en clair de la config de la routine. Vrai si quelque chose a changé."""
    change = False
    for r in reglages.REGLAGES:
        if r["type"] != "secret" or r["fichier"] != reglages.A:
            continue
        v = reglages.lire_chemin(cfg, r["chemin"])
        if isinstance(v, str) and v and not v.startswith(coffre.PREFIXE):
            reglages.ecrire_chemin(cfg, r["chemin"], coffre.chiffrer(v))
            change = True
    return change

import metiers


def hors_domaine():
    """« hors informatique », ou « hors de tes métiers » si d'autres domaines sont choisis."""
    return "hors informatique" if metiers.choisis() == metiers.PAR_DEFAUT else "hors de tes métiers"

import metiers


def choisis():
    """Clés des domaines de métier choisis (informatique si rien n'a été choisi : installations d'avant)."""
    return [c for c in metiers.commun.CFG.get("metiers") or [] if c in metiers.DOMAINES] or list(metiers.PAR_DEFAUT)

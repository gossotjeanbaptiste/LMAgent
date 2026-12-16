import contrats


def choisis():
    """Contrats cochés, dans l'ordre de MOTS (alternance si aucun)."""
    coches = contrats.commun.CFG.get("contrat") or []
    return [c for c in contrats.MOTS if c in coches] or [contrats.ALTERNANCE]

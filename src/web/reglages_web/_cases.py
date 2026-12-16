def _cases(r, brut):
    """Cases cochées d'un réglage « cases », dans l'ordre du réglage ; ValueError si aucune."""
    coches = [c for c in r["choix"] if c in (brut or [])]
    if not coches:
        raise ValueError("coche au moins une case")
    return coches

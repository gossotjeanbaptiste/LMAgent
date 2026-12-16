import contrats


def etudiant():
    """Alternance ou stage coché (rapport pour l'école proposé, « un étudiant » dans les consignes)."""
    return any(c in ("alternance", "stage") for c in contrats.choisis())

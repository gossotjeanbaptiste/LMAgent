import metiers


def cases():
    """[(clé, libellé, choisi)] pour les cases à cocher de l'assistant et de Paramètres."""
    return [(c, d["libelle"], c in metiers.choisis()) for c, d in metiers.DOMAINES.items()]

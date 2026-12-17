def sans_formule(valeur):
    """Valeur d'un CSV ouvert dans Excel : une apostrophe devant ce qui serait lu comme une formule."""
    return "'" + valeur if isinstance(valeur, str) and valeur.startswith(("=", "+", "-", "@", "\t", "\r")) else valeur

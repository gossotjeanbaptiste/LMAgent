import contrats


def avec_lba():
    """La Bonne Alternance ne sert que si l'alternance est cochée."""
    return contrats.ALTERNANCE in contrats.choisis()

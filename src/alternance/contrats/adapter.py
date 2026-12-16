import contrats


def adapter(texte):
    """Un texte fixe de LMAgent écrit pour l'alternance, réécrit pour les contrats cochés (alternance seule : inchangé)."""
    if contrats.choisis() == [contrats.ALTERNANCE]:
        return texte
    paires = contrats.AUTRES + [(avant, contrats.mots(cle)) for cle, avant in contrats.MOTS[contrats.ALTERNANCE].items()]
    for a, b in paires + ([] if contrats.etudiant() else contrats.EMPLOI):
        texte = texte.replace(a, b.replace("{contrat}", contrats.mots("")))
    return texte

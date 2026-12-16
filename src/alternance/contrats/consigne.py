import contrats


def consigne():
    """Ligne ajoutée aux consignes de lettre et de relance, sauf pour l'alternance seule ("")."""
    liste = contrats.choisis()
    if liste == [contrats.ALTERNANCE]:
        return ""
    texte = f"CONTRAT RECHERCHÉ : {contrats.mots('un')}."
    if len(liste) > 1:
        texte += " Si l'offre précise son contrat, ne parle que de celui-là."
    if not contrats.avec_lba():   # le profil peut encore en parler
        texte += " Même si le profil parle d'alternance, ne propose pas d'alternance ni de rythme école / entreprise."
    return texte + "\n"

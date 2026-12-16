import contrats


def mots(cle):
    """Les contrats cochés dans une phrase : « un CDD ou un CDI », « en alternance, en stage ou en CDI »…"""
    liste = contrats.choisis()
    if cle == "le" and len(liste) > 1:
        return "le poste"
    textes = [contrats.MOTS[c][cle] if cle else c for c in liste]
    phrase = " ou ".join(filter(None, [", ".join(textes[:-1]), textes[-1]]))
    return phrase.replace("CDD ou d'emploi en CDI", "CDD ou en CDI")

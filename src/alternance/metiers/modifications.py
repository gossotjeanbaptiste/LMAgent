import metiers


def modifications(cles):
    """Réglages {chemin: valeur} à écrire pour ces domaines ; {} si le choix ne change pas (codes retouchés à la main
    gardés). ValueError si aucun domaine connu n'est choisi."""
    cles = [c for c in metiers.DOMAINES if c in (cles or [])]
    if not cles:
        raise ValueError("Choisis au moins un domaine de métier.")
    if cles == metiers.choisis():
        return {}
    reunis = {k: list(dict.fromkeys(x for c in cles for x in metiers.DOMAINES[c][k]))
              for k in ("rome", "naf", "naf_annuaire", "mots")}
    return {"metiers": cles, "la_bonne_alternance.codes_rome": reunis["rome"],
            "la_bonne_alternance.naf_acceptes": reunis["naf"], "annuaire.naf": reunis["naf_annuaire"],
            "suivi_ailleurs.mots_postes": list(dict.fromkeys(reunis["mots"] + metiers.MOTS_COMMUNS))}

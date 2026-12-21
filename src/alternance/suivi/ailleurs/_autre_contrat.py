import contrats


def _autre_contrat(m, lu):
    """Contrat de la candidature quand il n'est pas parmi ceux cochés (réponse à une ancienne candidature
    d'alternance pendant une recherche de CDI, ou l'inverse), sinon "" : d'après les mots de l'objet et du poste,
    sinon d'après le modèle."""
    vus = contrats.du_texte(f"{m.get('sujet') or ''} {lu.poste}") or ({lu.contrat} & set(contrats.MOTIFS))
    return "" if not vus or vus & set(contrats.choisis()) else ", ".join(sorted(vus))

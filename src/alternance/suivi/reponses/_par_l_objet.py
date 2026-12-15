from suivi import reponses


def _par_l_objet(p, m, partages):
    """Vrai si le mail m vient d'un domaine que cette candidature partage avec d'autres lignes (partages : ses
    adresses à domaine partagé) et reprend l'objet d'un mail envoyé à l'une de ces adresses (ex. trois lignes pour
    la même entreprise : la réponse va à la bonne au lieu d'aucune)."""
    if not partages or reponses.domaine(m["de"]) not in {reponses.domaine(a) for a in partages}:
        return False
    envoyes = [e[1] for e in p.envois_vers(p.envois_complets(), partages)]
    return reponses.reprend_l_objet(m["sujet"], envoyes)

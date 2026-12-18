import sources


def _consigne_alerte(site, sujet, texte):
    """Consigne donnée au modèle pour extraire les offres d'une alerte emploi, limitées aux métiers choisis."""
    domaines = ", ".join(sources.metiers.DOMAINES[c]["libelle"] for c in sources.metiers.choisis())
    return (f"Voici un mail d'alerte emploi {site}. Extrais les offres d'emploi situées en France, une seule fois "
            "chacune. Ignore une offre dont le titre annonce un travail à l'étranger (pays ou ville, relocalisation), "
            "même si son lieu indiqué est en France. « entreprise » est le nom écrit avec l'offre, jamais deviné : "
            f"ignore une offre sans entreprise. Garde seulement les offres d'un poste dans ces métiers : {domaines} ; "
            "ignore toute autre offre, même dans une entreprise de ces métiers. Aucune offre : [].\n"
            '[{"entreprise": "", "poste": "", "lieu": ""}]\n---\n'
            f"Sujet : {sujet or ''}\n{texte}")

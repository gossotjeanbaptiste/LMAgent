import re
from suivi import ailleurs_lecture


def _lire_hellowork(m, sujet):
    """Mails de HelloWork : accusé « arrivée chez X », « déjà transmise », « Suite de votre candidature » (preuves qu'une
    candidature est partie) et « Vous avez reçu une réponse de X » (réponse classée par le modèle). None sinon."""
    texte = ailleurs_lecture._texte(m["corps"])
    if trouve := re.match(r"(?:Vous avez reçu une|Suite à la) réponse de (.+?) pour l'offre [\"“](.+?)[\"”]", sujet, re.I):
        lu = ailleurs_lecture._classee(m, ailleurs_lecture._propre(trouve.group(1)), "HelloWork")
        lu.poste = trouve.group(2).strip()
        return lu
    if trouve := re.match(r"Votre candidature est arrivée chez (.+)$", sujet, re.I):
        entreprise = trouve.group(1)
    elif re.search(r"déjà été transmise|Suite de votre candidature au poste", sujet, re.I):
        trouve = re.search(r"pour l'entreprise (.+?)\.|dans l'entreprise (.+?)\.", texte)
        if not trouve:
            return None
        entreprise = trouve.group(1) or trouve.group(2)
    else:
        return None                       # « Finalisez votre candidature… », offres, conseils
    poste = re.search(r"[\"“](.+?)[\"”] pour l'entreprise|postulé à l'offre :(.+?) dans l'entreprise", texte)
    return ailleurs_lecture.Lu(ailleurs_lecture._propre(entreprise), "automatique", "HelloWork",
                               (poste.group(1) or poste.group(2)).strip() if poste else "")

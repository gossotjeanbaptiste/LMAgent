import contrats
import reglages
import reponses
from suivi import relance


def _rediger(ent, contact, nb, t_envoi, consigne_ton, transfert, poste=""):
    return relance.llm(
        f"{relance.PROFIL}\n\n---\nÉcris un mail de RELANCE n°{nb} (court : {reglages.valeur('redaction.longueur_relance')}) pour la candidature "
        f"envoyée le {t_envoi:%d/%m/%Y} à « {ent} »"
        f"{' (contact : ' + contact + ')' if contact else ''}, restée sans réponse.\n"
        + (f"Poste de la candidature : {poste}. Ne cite aucun autre poste.\n" if poste not in ("", reponses.SPONTANEE) else "")
        + f"{consigne_ton}\n"
        "Rappelle brièvement la candidature, réaffirme l'intérêt, redis la disponibilité (celle du profil, sans la changer), "
        "propose un échange. "
        + ("Le mail précédent sera transféré en dessous. " if transfert
           else contrats.adapter("Le CV et le calendrier d'alternance sont joints à nouveau. "))
        + "Termine par « Cordialement, ». "
        "Pas de signature, pas d'objet : uniquement le corps du mail.\n" + contrats.consigne() + relance.PROJETS_SANS_NOM
        + relance.interdits())

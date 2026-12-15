import re
import rapprochement


def reprend_l_objet(sujet, envoyes):
    """Vrai si l'objet d'une réponse est celui d'un mail envoyé (sujet sans « RE: », « TR: », « Fwd: »…, sans
    accents ni majuscules). Seul, il ne prouve rien (beaucoup de candidatures ont le même objet) : sert à départager
    les lignes qui partagent le domaine de l'expéditeur."""
    def net(s):
        s = rapprochement._sans_accents(str(s or ""))
        while True:
            court = re.sub(r"^\s*(re|tr|fw|fwd|aw|wg|rep)\s*(\[\d+\])?\s*:\s*", "", s)
            if court == s:
                return " ".join(s.split())
            s = court
    objet = net(sujet)
    return len(objet) >= 10 and any(net(e) == objet for e in envoyes)

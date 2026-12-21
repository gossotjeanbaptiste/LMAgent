import re
import reglages
from suivi import ailleurs


def poste_cherche(poste):
    """Toutes les candidatures suivies (réglage), ou poste inconnu (candidature spontanée…) ou qui contient l'un des mots des postes cherchés (informatique par défaut)."""
    if reglages.valeur("suivi_ailleurs.tous_les_postes") or not poste \
            or ailleurs._sans_accents(poste).startswith("candidature spontan"):
        return True
    p = ailleurs._sans_accents(poste)
    for mot in reglages.valeur("suivi_ailleurs.mots_postes"):
        mot = ailleurs._sans_accents(mot).strip()
        # mots courts (« it », « ia », « web ») : mot entier seulement (pas le « it » de « recruteur ditto »)
        if mot and (re.search(rf"(?<![a-z0-9]){re.escape(mot)}(?![a-z0-9])", p) if len(mot) <= 3 else mot in p):
            return True
    return False

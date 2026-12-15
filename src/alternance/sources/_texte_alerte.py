import re
import sources


def _texte_alerte(corps):
    """Texte d'une alerte sans ses liens de suivi (des centaines de caractères chacun : ils cachaient les offres
    suivantes) ni ses caractères invisibles, une information par ligne."""
    t = re.sub(r"[<(\[]?[ \t]*(?:https?://|mailto:)[^\s<>()\[\]]+[ \t]*[>)\]]?", " ", corps or "")
    t = re.sub(r"[\u00ad\u034f\u200b-\u200f\u2060\ufeff]", "", t)
    lignes = (" ".join(l.split()).strip("|[] ") for l in t.splitlines())
    return "\n".join(l for l in lignes if l)[:sources.TAILLE_ALERTE]

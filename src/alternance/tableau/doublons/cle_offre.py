import re
import unicodedata
from tableau import doublons


def cle_offre(entreprise, poste):
    """(entreprise, poste) normalisés d'une offre précise ; None pour une candidature spontanée ou un poste inconnu.
    « Développeur C# (H/F) » = « developpeur c# » : la mention H/F et la ponctuation ne comptent pas."""
    p = unicodedata.normalize("NFKD", str(poste or "")).encode("ascii", "ignore").decode().lower()
    p = re.sub(r"\b[hfx]\s*[/-]\s*[hfx](\s*[/-]\s*[hfx])?\b", " ", p)
    p = " ".join(re.sub(r"[^a-z0-9#+.]+", " ", p).split())
    if not p or p.startswith("candidature spontan"):
        return None
    return doublons.norm(entreprise), p

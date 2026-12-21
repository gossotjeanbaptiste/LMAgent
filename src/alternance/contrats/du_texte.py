import re
import contrats


def du_texte(texte):
    """Contrats nommés dans un texte (objet d'un mail, intitulé d'un poste) : ensemble vide si aucun."""
    return {c for c, motif in contrats.MOTIFS.items() if re.search(motif, texte or "", re.I)}

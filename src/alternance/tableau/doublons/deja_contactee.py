from tableau import doublons


def deja_contactee(o, noms, domaines, sirets, offres=None):
    """Vrai si l'entreprise est déjà dans le tableau, même écrite un peu différemment
    (ex. « Pixelo Lyon Est » vs « PIXELO », « Brio Villeurbanne » vs « BRIO »).
    noms : {nom normalisé: villes (cle_lieu)} (un simple ensemble de noms est aussi accepté).
    Même nom mais ville différente = autre établissement, pas un doublon ; si l'une des deux villes est
    inconnue, on considère que c'est la même entreprise (prudence).
    offres (ensemble de cle_offre) donné et o est une offre précise (poste connu, pas une candidature spontanée) :
    doublon seulement si la même offre de la même entreprise est déjà là (plusieurs offres d'une entreprise permises)."""
    if not isinstance(noms, dict):
        noms = {k: {""} for k in noms}
    n = doublons.norm(o["entreprise"])
    if not n:
        return True
    cle = doublons.cle_offre(o["entreprise"], o.get("poste")) if offres is not None else None
    if cle:
        return cle in offres
    if o.get("siret") and o["siret"] in sirets:
        return True
    # même domaine, ou même adresse exacte (messagerie grand public : orange.fr, gmail.com…) ; plusieurs adresses possibles
    if any(a in domaines or doublons.domaine(a) in domaines for a in doublons.adresses(o.get("email"))):
        return True
    lieu = doublons.cle_lieu(o.get("lieu"))

    def meme_lieu(villes):
        return not lieu or "" in villes or lieu in villes
    if n in noms and meme_lieu(noms[n]):
        return True
    return any(len(k) >= 4 and (k in n or n in k) and meme_lieu(v) for k, v in noms.items() if len(n) >= 4)

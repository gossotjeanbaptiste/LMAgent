import base64
import coffre


def dechiffrer(valeur):
    """Secret en clair ; une valeur pas encore chiffrée est rendue telle quelle. ValueError s'il est illisible ici."""
    if not valeur or not valeur.startswith(coffre.PREFIXE):
        return valeur
    try:
        return coffre.win32crypt.CryptUnprotectData(
            base64.b64decode(valeur[len(coffre.PREFIXE):]), None, None, None, 1)[1].decode("utf-8")
    except Exception:
        raise ValueError("secret enregistré sur un autre PC ou dans une autre session Windows : saisis-le à nouveau "
                         "dans Paramètres") from None

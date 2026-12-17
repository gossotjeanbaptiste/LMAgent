import base64
import coffre


def chiffrer(texte):
    """Secret chiffré (« dpapi:… ») ; un secret vide ou déjà chiffré est rendu tel quel."""
    if not texte or texte.startswith(coffre.PREFIXE):
        return texte
    # 1 = CRYPTPROTECT_UI_FORBIDDEN : jamais de fenêtre de Windows pendant une routine
    return coffre.PREFIXE + base64.b64encode(
        coffre.win32crypt.CryptProtectData(texte.encode("utf-8"), None, None, None, None, 1)).decode("ascii")

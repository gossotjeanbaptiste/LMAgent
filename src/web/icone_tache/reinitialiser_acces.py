import icone_tache


def reinitialiser_acces(url):
    """« Mot de passe oublié… » du menu de l'icône : après confirmation, compte mis de côté et page de création ouverte.
    Seulement ici, jamais par la page web : il faut avoir accès à la session Windows."""
    import auth
    if not icone_tache._confirmer("Mot de passe oublié", (
            "Réinitialiser l'accès à LMAgent ?\n\nTu choisiras un nouvel identifiant et un nouveau mot de passe. "
            "Ton tableau, tes réglages et tes brouillons ne changent pas.")):
        return
    ok, message = auth.reinitialiser()
    if ok:
        icone_tache.webbrowser.open(url)
    else:
        icone_tache.notifier("LMAgent", message)

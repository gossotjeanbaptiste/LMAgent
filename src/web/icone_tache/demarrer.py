import icone_tache


def demarrer(url, image, journal=print):
    """Affiche l'icône dans un fil à part. Renvoie l'icône, ou None si pystray / Pillow manquent."""
    try:
        import pystray
        from PIL import Image
    except ImportError:
        journal("Icône de notification indisponible : pystray ou Pillow n'est pas installé "
                "(python -m pip install -r requirements.txt).")
        return None

    def a_part(action):
        # une fenêtre Windows ouverte dans le fil de l'icône, juste après son menu, ignore les clics ou disparaît
        icone_tache.threading.Thread(target=action, daemon=True).start()
    menu = pystray.Menu(
        pystray.MenuItem("Ouvrir LMAgent", lambda: icone_tache.webbrowser.open(url), default=True),
        pystray.MenuItem("Mot de passe oublié…", lambda: a_part(lambda: icone_tache.reinitialiser_acces(url))),
        pystray.MenuItem("Redémarrer LMAgent", lambda: a_part(icone_tache.redemarrer)),
        pystray.MenuItem("Quitter LMAgent", lambda: a_part(lambda: icone_tache.quitter(par_l_utilisateur=True))),
    )
    icone = pystray.Icon("LMAgent", Image.open(image), "LMAgent", menu)
    icone_tache.threading.Thread(target=icone.run, daemon=True).start()
    icone_tache.ICONE["objet"] = icone
    return icone

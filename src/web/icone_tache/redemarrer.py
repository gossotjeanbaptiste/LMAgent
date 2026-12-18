import icone_tache


def redemarrer():
    """« Redémarrer LMAgent » du menu de l'icône : même relance que le bouton 🔄 de l'interface (sans question sur
    la tour ; une routine en cours continue)."""
    import maj_code
    maj_code.lancer_relance()
    icone_tache.quitter()

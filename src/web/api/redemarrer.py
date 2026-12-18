from flask import jsonify
import icone_tache
import api


@api.api.post("/redemarrer")
def redemarrer():
    """Ferme l'interface puis la relance (même commande, sans nouvel onglet : la page ouverte se recharge).
    Une routine lancée continue (processus à part) ; la tour n'est ni mise en veille ni éteinte."""
    import maj_code
    maj_code.lancer_relance()
    api.threading.Timer(0.5, icone_tache.quitter).start()
    return jsonify(ok=True, message="LMAgent redémarre…")

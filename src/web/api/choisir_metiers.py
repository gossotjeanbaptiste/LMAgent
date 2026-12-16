from flask import jsonify
from flask import request
import api


@api.api.post("/metiers")
def choisir_metiers():
    """Domaines de métier choisis dans Paramètres : remplit les codes ROME, NAF et les mots des postes."""
    import assistant
    import metiers
    d = request.get_json(force=True, silent=True) or {}
    try:
        modifs = metiers.modifications(d.get("metiers"))
    except ValueError as e:
        return jsonify(ok=False, message=str(e)), 400
    if not modifs:
        return jsonify(ok=True, change=False, message="Aucun changement.")
    assistant._ecrire_alternance(modifs)
    return jsonify(ok=True, change=True, message="Métiers enregistrés. La prochaine recherche en tient compte.")

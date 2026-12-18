from flask import jsonify
from flask import request
import routines
import api


@api.api.post("/profil/importer")
def importer_profil():
    """« 📥 Importer un profil » (Paramètres → Mon profil) : remplace profil, contre-prompt et réglages."""
    import profils
    f = request.files.get("fichier")
    if f is None or not f.filename:
        return jsonify(ok=False, message="Choisis le fichier du profil."), 400
    if routines.en_cours():
        return jsonify(ok=False, message="Une routine est en cours : attends qu'elle se termine pour changer de profil."), 409
    donnees = f.read(profils.TAILLE_MAX + 1)
    if len(donnees) > profils.TAILLE_MAX:
        return jsonify(ok=False, message="Fichier trop gros pour un profil."), 400
    ok, message = profils.importer(donnees)
    return jsonify(ok=ok, message=message), (200 if ok else 400)

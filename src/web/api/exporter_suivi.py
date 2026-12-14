from datetime import date

from flask import Response
from flask import jsonify
import commun
import api


@api.api.get("/suivi/export")
def exporter_suivi():
    """« 📤 Exporter le tableau » (page Suivi) : le tableau de suivi tel quel (.xlsx) à télécharger. Lecture seule."""
    chemin = commun.chemin_tableau()
    if not chemin.exists():
        return jsonify(ok=False, message="Aucun tableau de suivi pour l'instant."), 404
    donnees = chemin.read_bytes()   # lu d'un coup : une routine peut le remplacer pendant l'envoi
    return Response(donnees, mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    headers={"Content-Disposition": f'attachment; filename="suivi_alternance_{date.today():%Y-%m-%d}.xlsx"',
                             "Cache-Control": "no-store"})

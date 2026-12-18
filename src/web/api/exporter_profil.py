from datetime import date
import json

from flask import Response
import api


@api.api.get("/profil/export")
def exporter_profil():
    """« 📤 Exporter ce profil » (Paramètres → Mon profil) : profil, contre-prompt et réglages, sans messagerie ni secrets."""
    import profils
    texte = json.dumps(profils.exporter(), ensure_ascii=False, indent=2)
    return Response(texte, mimetype="application/json",
                    headers={"Content-Disposition": f'attachment; filename="profil_lmagent_{date.today():%Y-%m-%d}.json"',
                             "Cache-Control": "no-store"})

from datetime import datetime
import json
import profils


def importer(donnees):
    """Remplace profil, contre-prompt et réglages par ceux du fichier (octets). Le profil actuel est d'abord sauvegardé
    dans profils/ des données ; messagerie, secrets et chemin du tableau gardés. Renvoie (ok, message)."""
    try:
        p = json.loads(donnees.decode("utf-8-sig"))
    except (UnicodeDecodeError, ValueError):
        return False, "Fichier illisible : choisis un fichier exporté par « 📤 Exporter ce profil »."
    if not isinstance(p, dict) or profils.MARQUE not in p or not isinstance(p.get("reglages"), dict) \
            or not isinstance(p.get("profil"), str) or not isinstance(p.get("interdits", ""), str):
        return False, "Ce fichier n'est pas un profil LMAgent (exporté par « 📤 Exporter ce profil »)."
    d, ecrire = profils.commun.donnees, profils.emplacements.ecrire_d_un_coup
    sauvegarde = d.chemin("profils") / f"avant_import_{datetime.now():%Y%m%d_%H%M%S}.json"
    sauvegarde.parent.mkdir(exist_ok=True)
    ecrire(sauvegarde, json.dumps(profils.exporter(), ensure_ascii=False, indent=2) + "\n")
    actuel = json.loads(d.chemin("config_alternance.json").read_text(encoding="utf-8"))
    cfg = profils._sans_gardes(p["reglages"], gardes_de=actuel)
    import coffre
    coffre.proteger(cfg)
    ecrire(d.chemin("config_alternance.json"), json.dumps(cfg, ensure_ascii=False, indent=2) + "\n")
    ecrire(d.chemin("profil.md"), p["profil"])
    ecrire(d.chemin("interdits.md"), p.get("interdits", ""))
    profils.commun.CFG.clear()
    profils.commun.CFG.update(cfg)
    return True, f"Profil importé (l'ancien est sauvegardé dans {sauvegarde.name}). Recharge la page pour le voir."

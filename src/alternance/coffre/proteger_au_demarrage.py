import copy
import json
import coffre
import emplacements


def proteger_au_demarrage(cfg, fichier):
    """Config d'une version précédente (secrets en clair) : réécrite chiffrée, d'un seul coup. Renvoie la config à
    utiliser ; si Windows refuse de chiffrer ou d'écrire, l'ancienne, inchangée (la routine marche quand même)."""
    nouvelle = copy.deepcopy(cfg)
    try:
        if coffre.proteger(nouvelle):
            emplacements.ecrire_d_un_coup(fichier, json.dumps(nouvelle, ensure_ascii=False, indent=2) + "\n")
        return nouvelle
    except Exception as e:
        print(f"⚠️ Secrets des réglages pas chiffrés : {e}")
        return cfg

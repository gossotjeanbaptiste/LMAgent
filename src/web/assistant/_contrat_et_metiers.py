import contrats
import metiers


def _contrat_et_metiers(d):
    """Réglages {chemin: valeur} des contrats et des domaines de métier envoyés par la page ; ValueError si aucun contrat ou aucun domaine."""
    modifs = {}
    if "contrats" in d:
        modifs["contrat"] = [c for c in contrats.MOTS if c in d["contrats"]]
        if not modifs["contrat"]:
            raise ValueError("Coche au moins un type de contrat.")
    if "metiers" in d:
        modifs.update(metiers.modifications(d["metiers"]))
    return modifs

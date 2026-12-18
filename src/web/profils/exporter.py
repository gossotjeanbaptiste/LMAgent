import json
import profils


def exporter():
    """Le profil actuel, prêt à télécharger (dict JSON) : profil.md, interdits.md, réglages sans messagerie ni secrets."""
    d = profils.commun.donnees
    lire = lambda nom: d.chemin(nom).read_text(encoding="utf-8") if d.chemin(nom).exists() else ""  # noqa: E731
    cfg = json.loads(lire("config_alternance.json") or "{}")
    return {profils.MARQUE: 1, "profil": lire("profil.md"), "interdits": lire("interdits.md"),
            "reglages": profils._sans_gardes(cfg)}

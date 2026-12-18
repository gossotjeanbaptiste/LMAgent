"""Export / import d'un profil de recherche (Paramètres → Mon profil)."""
import io
import json

import commun


def ecrire_config(cfg):
    commun.donnees.chemin("config_alternance.json").write_text(json.dumps(cfg), encoding="utf-8")


def test_export_sans_messagerie_ni_secrets(client):
    ecrire_config({"contrat": ["alternance"], "messagerie": {"type": "imap", "imap": {"mot_de_passe_app": "x"}},
                   "la_bonne_alternance": {"jeton_api": "secret", "rayon_km": 30}, "tableau_suivi": "C:/t.xlsx"})
    commun.donnees.chemin("profil.md").write_text("Mon profil alternance", encoding="utf-8")
    p = client.get("/api/profil/export").get_json(force=True)
    assert p["profil"] == "Mon profil alternance" and p["reglages"]["contrat"] == ["alternance"]
    assert "messagerie" not in p["reglages"] and "tableau_suivi" not in p["reglages"]
    assert p["reglages"]["la_bonne_alternance"] == {"rayon_km": 30}


def test_import_garde_messagerie_et_sauvegarde(client):
    ecrire_config({"contrat": ["alternance"], "messagerie": {"type": "imap"}, "tableau_suivi": "C:/t.xlsx",
                   "la_bonne_alternance": {"jeton_api": "secret"}})
    commun.donnees.chemin("profil.md").write_text("Ancien profil", encoding="utf-8")
    fichier = {"lmagent_profil": 1, "profil": "Profil CDI", "interdits": "- pas de « passionné »",
               "reglages": {"contrat": ["CDI"], "messagerie": {"type": "outlook"}, "la_bonne_alternance": {}}}
    r = client.post("/api/profil/importer", data={"fichier": (io.BytesIO(json.dumps(fichier).encode()), "p.json")})
    assert r.get_json()["ok"]
    cfg = json.loads(commun.donnees.chemin("config_alternance.json").read_text(encoding="utf-8"))
    assert cfg["contrat"] == ["CDI"] and cfg["messagerie"] == {"type": "imap"} and cfg["tableau_suivi"] == "C:/t.xlsx"
    assert cfg["la_bonne_alternance"]["jeton_api"].startswith("dpapi:") or cfg["la_bonne_alternance"]["jeton_api"] == "secret"
    assert commun.CFG["contrat"] == ["CDI"]
    assert commun.donnees.chemin("profil.md").read_text(encoding="utf-8") == "Profil CDI"
    sauvegardes = list(commun.donnees.chemin("profils").glob("avant_import_*.json"))
    assert len(sauvegardes) == 1 and "Ancien profil" in sauvegardes[0].read_text(encoding="utf-8")


def test_import_refuse_un_autre_fichier(client):
    r = client.post("/api/profil/importer", data={"fichier": (io.BytesIO(b'{"a": 1}'), "x.json")})
    assert r.status_code == 400 and not r.get_json()["ok"]

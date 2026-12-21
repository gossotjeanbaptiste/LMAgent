"""Domaines de métier (src/alternance/metiers/) : codes remplis, réglages existants jamais touchés sans le demander."""
import json

import pytest

import annuaire
import commun
import metiers
import metiers.activites
import reglages
from suivi import ailleurs


def config():
    return json.loads(commun.donnees.chemin("config_alternance.json").read_text(encoding="utf-8"))


def test_informatique_par_defaut_inchangee():
    info = metiers.DOMAINES["informatique"]
    assert metiers.choisis() == ["informatique"] and metiers.hors_domaine() == "hors informatique"
    for cle, chemin in (("naf", "la_bonne_alternance.naf_acceptes"), ("naf_annuaire", "annuaire.naf"),
                        ("mots", "suivi_ailleurs.mots_postes")):
        assert info[cle] == reglages.PAR_CHEMIN[("alternance", chemin)]["defaut"]
    modele = json.loads((commun.donnees.Path(__file__).parent.parent / "alternance" / "donnees" /
                         "config_alternance.example.json").read_text(encoding="utf-8"))
    assert info["rome"] == modele["la_bonne_alternance"]["codes_rome"]
    assert metiers.modifications(["informatique"]) == {}      # rien à réécrire : codes retouchés gardés


@pytest.mark.parametrize("cle", [c for c in metiers.DOMAINES if c != "informatique"])
def test_codes_coherents(cle):
    d = metiers.DOMAINES[cle]
    for code in d["naf_annuaire"]:
        assert code in metiers.activites.ACTIVITES, f"{code} sans libellé"
        assert any(code.startswith(p) for p in d["naf"]), f"{code} refusé par le filtre d'activité"
    assert d["rome"] and d["mots"]


def test_plusieurs_domaines_reunis():
    m = metiers.modifications(["sante", "informatique", "inconnu"])
    assert m["metiers"] == ["informatique", "sante"]
    assert {"M1805", "J1501"} <= set(m["la_bonne_alternance.codes_rome"])
    assert len(set(m["annuaire.naf"])) == len(m["annuaire.naf"])
    for vide in ([], None, ["inconnu"]):
        with pytest.raises(ValueError):
            metiers.modifications(vide)


def test_page_parametres_change_les_codes(client):
    assert 'value="comptabilite"' in client.get("/parametres").get_data(as_text=True)
    assert client.post("/api/metiers", json={"metiers": []}).status_code == 400
    r = client.post("/api/metiers", json={"metiers": ["comptabilite"]}).get_json()
    assert r["ok"] and r["change"]
    assert config()["annuaire"]["naf"] == metiers.DOMAINES["comptabilite"]["naf_annuaire"]
    assert metiers.hors_domaine() == "hors de tes métiers"
    __import__("commun").CFG.setdefault("suivi_ailleurs", {})["tous_les_postes"] = False   # filtre par métier
    assert ailleurs.poste_cherche("Aide-comptable H/F") and not ailleurs.poste_cherche("Serveur H/F")
    assert not client.post("/api/metiers", json={"metiers": ["comptabilite"]}).get_json()["change"]


def test_annuaire_trop_d_entreprises_les_plus_petites_ecartees(monkeypatch, capsys):
    demandes = []

    def faux(url, p):
        demandes.append(p)
        return {"total_pages": 400 if p.get("tranche_effectif_salarie", "01").startswith("01") else 2, "results": [p["page"]]}
    monkeypatch.setattr(annuaire, "lire_json", faux)
    monkeypatch.setattr(annuaire, "PAUSE_S", 0)
    assert list(annuaire.resultats(["69"], ["43.21A"], list(annuaire.TRANCHES))) == [1, 2]
    assert all(p["tranche_effectif_salarie"].startswith("02") for p in demandes[1:]) and "au moins 3" in capsys.readouterr().out


def test_activite_donnee_en_clair_au_modele():
    etab = {"siret": "1", "adresse": "1 rue X", "activite_principale": "69.20Z"}
    res = {"nom_complet": "Comptanova", "activite_principale": "69.20Z"}
    assert "Activités comptables" in json.dumps(annuaire.candidat(res, etab, 1, "Lyon"), ensure_ascii=False)

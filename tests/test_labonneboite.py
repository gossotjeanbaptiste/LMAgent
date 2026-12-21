"""Entreprises de La Bonne Boîte (src/alternance/labonneboite/). L'API France Travail est simulée ; noms inventés."""
import pytest

import labonneboite

LYON = {"nom": "Lyon", "lat": 45.764, "lon": 4.8357}


def item(siret, nom, potentiel, lat=45.77, lon=4.84):
    return {"siret": siret, "company_name": nom, "naf": "62.01Z", "naf_label": "Programmation informatique",
            "city": "Lyon", "postcode": "69003", "location": {"lat": lat, "lon": lon}, "hiring_potential": potentiel}


@pytest.fixture
def lbb(cfg, monkeypatch):
    cfg["labonneboite"] = {"actif": True, "client_id": "id-exemple", "client_secret": "cle-exemple",
                           "rayon_km": 300, "pages_max": 3}
    cfg["annuaire"] = {"points": [LYON]}
    cfg.setdefault("la_bonne_alternance", {})["codes_rome"] = ["M1805"]
    appels = []
    monkeypatch.setattr(labonneboite, "jeton", lambda: "jeton-exemple")
    return appels


def test_rien_sans_identifiants(cfg, monkeypatch):
    cfg["labonneboite"] = {"actif": True, "client_id": "", "client_secret": ""}
    monkeypatch.setattr(labonneboite, "rechercher", lambda *a: pytest.fail("ne doit pas appeler l'API"))
    assert list(labonneboite.depuis_labonneboite()) == []


def test_entreprises_les_plus_prometteuses_d_abord(lbb, monkeypatch):
    pages = {1: {"items": [item("1" * 14, "Pixelo", 40), item("2" * 14, "Comptanova", 90), item("1" * 14, "Pixelo", 40)]}}

    def rechercher(romes, point, km, page):
        lbb.append((romes, point["nom"], km, page))
        return pages.get(page, {"items": []})
    monkeypatch.setattr(labonneboite, "rechercher", rechercher)
    o = list(labonneboite.depuis_labonneboite())
    assert [e["entreprise"] for e in o] == ["Comptanova", "Pixelo"]          # une fois chacune, potentiel décroissant
    assert o[0]["siret"] == "2" * 14 and o[0]["poste"] == "Candidature spontanée" and not o[0]["email"]
    assert o[0]["infos"] == "Activité : Programmation informatique" and o[0]["lieu"] == "69003 Lyon"
    assert o[0]["source"].startswith("La Bonne Boîte (Lyon, ")
    assert lbb == [(["M1805"], "Lyon", 300, 1)]                              # page incomplète : on s'arrête


def test_erreur_garde_ce_qui_est_trouve(lbb, monkeypatch):
    def rechercher(romes, point, km, page):
        if page == 2:
            raise OSError("coupure")
        return {"items": [item(str(i).zfill(14), f"Pixelo {i}", i) for i in range(labonneboite.PAGE)]}
    monkeypatch.setattr(labonneboite, "rechercher", rechercher)
    assert len(list(labonneboite.depuis_labonneboite())) == labonneboite.PAGE


def test_requete_et_distance_plafonnee(lbb, monkeypatch):
    vu = {}

    class Reponse:
        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def read(self):
            return b'{"items": []}'

    def urlopen(req, timeout):
        vu.update(url=req.full_url, auth=req.headers.get("Authorization"))
        return Reponse()
    monkeypatch.setattr("urllib.request.urlopen", urlopen)
    labonneboite.rechercher(["M1805", "M1810"], LYON, 300, 2)
    assert vu["url"].startswith(labonneboite.URL_RECHERCHE) and "rome=M1805&rome=M1810" in vu["url"]
    assert "distance=199" in vu["url"] and "page=2" in vu["url"] and vu["auth"] == "Bearer jeton-exemple"


def test_jeton_demande_une_fois(cfg, monkeypatch):
    cfg["labonneboite"] = {"client_id": "id-exemple", "client_secret": "cle-exemple"}
    monkeypatch.setattr(labonneboite, "JETON", {"valeur": "", "fin": 0.0})
    corps = []

    class Reponse:
        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def read(self):
            return b'{"access_token": "jeton-exemple", "expires_in": 1499}'

    def urlopen(req, timeout):
        corps.append(req.data.decode())
        return Reponse()
    monkeypatch.setattr("urllib.request.urlopen", urlopen)
    assert labonneboite.jeton() == labonneboite.jeton() == "jeton-exemple"
    assert len(corps) == 1 and "grant_type=client_credentials" in corps[0] and "client_id=id-exemple" in corps[0]
    assert "scope=api_labonneboitev2" in corps[0]

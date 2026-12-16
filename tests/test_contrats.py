"""Type de contrat (src/alternance/contrats/) : textes adaptés, La Bonne Alternance seulement pour une alternance."""
import pytest

import candidatures
import contrats
import modele
import sources


def test_alternance_par_defaut_textes_inchanges(cfg):
    for valeur in (None, [], ["alternance"], ["inconnu"]):
        cfg["contrat"] = valeur
        assert contrats.avec_lba() and contrats.consigne() == ""
        assert contrats.adapter("Candidature en alternance d'un étudiant") == "Candidature en alternance d'un étudiant"


@pytest.mark.parametrize("contrat, attendu", [
    ("stage", "un étudiant dans sa recherche de stage ; un stage ; Candidature en stage"),
    ("CDD", "une personne dans sa recherche d'emploi en CDD ; un CDD ; Candidature en CDD"),
    ("CDD CDI", "une personne dans sa recherche d'emploi en CDD ou en CDI ; un CDD ou un CDI ; Candidature en CDD ou en CDI"),
    ("alternance stage CDI", "un étudiant dans sa recherche d'alternance, de stage ou d'emploi en CDI ; "
                             "une alternance, un stage ou un CDI ; Candidature en alternance, en stage ou en CDI"),
    ("CDI", "une personne dans sa recherche d'emploi en CDI ; un CDI ; Candidature en CDI")])
def test_textes_adaptes(cfg, contrat, attendu):
    cfg["contrat"] = contrat.split()
    assert contrats.adapter("un étudiant dans sa recherche d'alternance ; une alternance ; Candidature en alternance") == attendu
    assert "calendrier" not in contrats.adapter("Le CV et le calendrier d'alternance sont joints à nouveau.")


def test_lettre_et_consigne_systeme(cfg, faux_modele, monkeypatch):
    cfg["contrat"] = ["CDI"]
    faux_modele.reponses_json = [{"objet": "o", "corps": "c"}]
    candidatures.rediger_candidature({"entreprise": "Pixelo"})
    assert "CONTRAT RECHERCHÉ : un CDI" in faux_modele.consignes[0] and "ce que le poste m'apportera" in faux_modele.consignes[0]


def test_consigne_plusieurs_contrats(cfg):
    cfg["contrat"] = ["CDI", "CDD"]
    assert "un CDD ou un CDI. Si l'offre précise son contrat" in contrats.consigne() and "ne propose pas" in contrats.consigne()
    cfg["contrat"] = ["alternance", "CDI"]
    assert contrats.avec_lba() and "une alternance ou un CDI" in contrats.consigne() and "ne propose pas" not in contrats.consigne()


def test_la_bonne_alternance_pas_interrogee(cfg, monkeypatch):
    cfg["contrat"] = ["stage", "CDI"]
    cfg["la_bonne_alternance"].update(actif=True, jeton_api="x")
    monkeypatch.setattr(sources, "_interroger_lba", lambda c, v: pytest.fail("La Bonne Alternance interrogée"))
    assert list(sources.depuis_lba()) == []


def test_interface(client, cfg):
    bouton = "lancer('reponses')"
    assert bouton in client.get("/routines").get_data(as_text=True)
    assert 'id="heure-reponses"' in client.get("/routines").get_data(as_text=True)
    assert "la_bonne_alternance.codes_rome" in client.get("/parametres").get_data(as_text=True)
    r = client.post("/api/reglages", json={"valeurs": {"alternance|contrat": ["CDI", "CDD"]}}).get_json()
    assert r["ok"] and contrats.choisis() == ["CDD", "CDI"]
    assert not client.post("/api/reglages", json={"valeurs": {"alternance|contrat": []}}).get_json()["ok"]
    routines = client.get("/routines").get_data(as_text=True)
    assert bouton not in routines and "Réponses La Bonne Alternance" not in routines
    assert "data-cachee hidden" in routines and 'id="etat-reponses"' in routines and 'id="heure-reponses"' not in routines
    assert "Réponses La Bonne Alternance" not in client.get("/faq").get_data(as_text=True)
    page = client.get("/parametres").get_data(as_text=True)
    assert "la_bonne_alternance.codes_rome" not in page and "annuaire.naf" in page
    for adresse in ("/assistant", "/rapport", "/suivi", "/"):
        assert client.get(adresse).status_code == 200
    assert "Ta recherche d'emploi en pilote automatique." in client.get("/").get_data(as_text=True)

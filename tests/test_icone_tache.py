"""Icône de la zone de notification (src/web/icone_tache.py) : pystray simulé, aucune icône réelle affichée."""
import sys
import types

import pytest

import emplacements
import icone_tache


@pytest.fixture
def faux_pystray(monkeypatch):
    vu = {"stop": 0, "run": 0}

    class MenuItem:
        def __init__(self, texte, action, default=False):
            self.texte, self.action, self.default = texte, action, default

    class Icon:
        def __init__(self, nom, image, titre, menu):
            vu.update(nom=nom, image=image, titre=titre, menu=menu)
            self._visible = True

        @property
        def visible(self):
            return self._visible

        @visible.setter
        def visible(self, v):
            vu.setdefault("ordre", []).append("cachée")
            self._visible = v

        def run(self):
            vu["run"] += 1

        def stop(self):
            vu.setdefault("ordre", []).append("arrêtée")
            vu["stop"] += 1

    mod = types.ModuleType("pystray")
    mod.Menu, mod.MenuItem, mod.Icon = (lambda *items: list(items)), MenuItem, Icon
    monkeypatch.setitem(sys.modules, "pystray", mod)
    monkeypatch.setattr(icone_tache.threading, "Thread", lambda target, daemon: types.SimpleNamespace(start=target))
    yield vu
    icone_tache.ICONE["objet"] = None


LOGO = emplacements.RESSOURCES / "web" / "static" / "logo.png"


def test_menu_ouvrir_et_quitter(faux_pystray, monkeypatch):
    ouverts, fermes = [], []
    monkeypatch.setattr(icone_tache.webbrowser, "open", ouverts.append)
    monkeypatch.setattr(icone_tache.os, "_exit", fermes.append)
    import veille_tour
    veilles = []
    monkeypatch.setattr(veille_tour, "en_quittant", lambda choix: veilles.append(choix))
    monkeypatch.setattr(veille_tour, "demander", lambda: "veille")     # « Oui » dans la fenêtre Windows
    monkeypatch.setattr(veille_tour, "ARRET", {"lignes": [], "fini": False})
    monkeypatch.setattr("time.sleep", lambda s: None)
    icone = icone_tache.demarrer("http://127.0.0.1:8765", LOGO)
    assert icone is icone_tache.ICONE["objet"] and faux_pystray["run"] == 1
    assert faux_pystray["titre"] == "LMAgent"
    ouvrir, quitter = faux_pystray["menu"][0], faux_pystray["menu"][-1]
    assert ouvrir.default and "Ouvrir" in ouvrir.texte and "Quitter" in quitter.texte
    ouvrir.action()
    assert ouverts == ["http://127.0.0.1:8765"]
    quitter.action()
    assert fermes == [0] and faux_pystray["stop"] == 1 and icone_tache.ICONE["objet"] is None
    assert veilles == ["veille"]                                # « Quitter LMAgent », réponse oui : tour en veille
    assert faux_pystray["ordre"] == ["cachée", "arrêtée"]      # retirée AVANT la fermeture du processus
    assert icone.visible is False


def test_mot_de_passe_oublie(faux_pystray, monkeypatch):
    import auth
    ouverts, reponses = [], iter([False, True])
    monkeypatch.setattr(icone_tache.webbrowser, "open", ouverts.append)
    monkeypatch.setattr(icone_tache, "_confirmer", lambda titre, texte: next(reponses))
    auth.creer_compte("camille", "un-long-mot", "un-long-mot")
    icone_tache.demarrer("http://x", LOGO)
    oubli = faux_pystray["menu"][1]
    assert "Mot de passe oublié" in oubli.texte
    oubli.action()                                       # « Non » : rien ne change
    assert auth.compte_existe() and not ouverts
    oubli.action()                                       # « Oui » : compte de côté, page de création ouverte
    assert not auth.compte_existe() and ouverts == ["http://x"]


def test_fenetres_du_menu_dans_un_fil_a_part(faux_pystray, monkeypatch):
    """Ouverte dans le fil de l'icône, la fenêtre Windows s'affichait mais ignorait les clics."""
    faits, fils = [], []
    monkeypatch.setattr(icone_tache, "reinitialiser_acces", lambda url: faits.append(url))
    monkeypatch.setattr(icone_tache, "quitter", lambda **k: faits.append(k))
    monkeypatch.setattr(icone_tache, "redemarrer", lambda: faits.append("redémarrage"))
    icone_tache.demarrer("http://x", LOGO)
    monkeypatch.setattr(icone_tache.threading, "Thread", lambda target, daemon: types.SimpleNamespace(
        start=lambda: fils.append(target)))
    for option in faux_pystray["menu"][1:]:
        option.action()
    assert not faits and len(fils) == 3                  # rien dans le fil de l'icône
    for fil in fils:
        fil()
    assert faits == ["http://x", "redémarrage", {"par_l_utilisateur": True}]


def test_redemarrer_depuis_l_icone(monkeypatch):
    import maj_code
    faits = []
    monkeypatch.setattr(maj_code, "lancer_relance", lambda: faits.append("relance"))
    monkeypatch.setattr(icone_tache, "quitter", lambda **k: faits.append(k))
    icone_tache.redemarrer()
    assert faits == ["relance", {}]                      # relance préparée, puis fermeture sans question sur la tour


def test_sans_pystray(monkeypatch):
    monkeypatch.setitem(sys.modules, "pystray", None)   # import impossible
    messages = []
    assert icone_tache.demarrer("http://x", LOGO, journal=messages.append) is None
    assert "pystray" in messages[0]


def test_arreter_sans_icone_et_deux_fois(faux_pystray):
    icone_tache.arreter()                                # rien à arrêter : pas d'erreur
    icone_tache.demarrer("http://x", LOGO)
    icone_tache.arreter()
    icone_tache.arreter()
    assert faux_pystray["stop"] == 1


def test_redemarrer_relance_puis_quitte(client, faux_pystray, monkeypatch):
    import maj_code
    lances, relances = [], []
    monkeypatch.setattr(maj_code, "lancer_relance", lambda: relances.append(1))
    monkeypatch.setattr("api.threading.Timer", lambda d, f, kwargs=None: types.SimpleNamespace(
        start=lambda: lances.append((f, kwargs))))
    assert client.post("/api/redemarrer", json={}).get_json()["ok"]
    assert relances == [1] and lances == [(icone_tache.quitter, None)]    # ni veille ni extinction de la tour


def test_quitter_depuis_l_interface_retire_l_icone(client, faux_pystray, monkeypatch):
    lances = []
    monkeypatch.setattr("api.threading.Timer", lambda d, f, kwargs=None: types.SimpleNamespace(
        start=lambda: lances.append((f, kwargs))))
    assert client.post("/api/quitter", json={}).get_json()["ok"]
    assert client.post("/api/quitter", json={"choix": "veille"}).get_json()["ok"]
    assert client.post("/api/quitter", json={"choix": "eteindre"}).get_json()["ok"]
    assert client.post("/api/quitter", json={"choix": "formater"}).get_json()["ok"]        # inconnu : rien
    assert lances == [(icone_tache.quitter, {"par_l_utilisateur": True, "choix": ""}),         # laissée allumée
                      (icone_tache.quitter, {"par_l_utilisateur": True, "choix": "veille"}),
                      (icone_tache.quitter, {"par_l_utilisateur": True, "choix": "eteindre"}),
                      (icone_tache.quitter, {"par_l_utilisateur": True, "choix": ""})]

"""Secrets des réglages chiffrés par Windows (src/alternance/coffre/), avec le vrai chiffrement de la session."""
import json
import types

import pytest

import coffre
import imap


def config():
    return {"messagerie": {"type": "imap", "imap": {"mot_de_passe_app": "abcd efgh é"}},
            "la_bonne_alternance": {"jeton_api": "jeton-secret"}, "mails_par_jour": 3}


def test_aller_retour():
    c = coffre.chiffrer("abcd é")
    assert c.startswith("dpapi:") and "abcd" not in c and coffre.dechiffrer(c) == "abcd é"
    assert coffre.chiffrer(c) == c                                  # jamais chiffré deux fois
    assert coffre.chiffrer("") == "" == coffre.dechiffrer("") and coffre.dechiffrer("en clair") == "en clair"


def test_ancienne_config_convertie_au_demarrage(tmp_path):
    f = tmp_path / "config.json"
    f.write_text(json.dumps(config()), encoding="utf-8")
    c = coffre.proteger_au_demarrage(config(), f)
    ecrit = f.read_text(encoding="utf-8")
    assert "jeton-secret" not in ecrit and "abcd" not in ecrit and json.loads(ecrit) == c and c["mails_par_jour"] == 3
    assert coffre.dechiffrer(c["messagerie"]["imap"]["mot_de_passe_app"]) == "abcd efgh é"
    assert coffre.dechiffrer(c["la_bonne_alternance"]["jeton_api"]) == "jeton-secret"
    avant = f.stat().st_mtime_ns
    assert coffre.proteger_au_demarrage(c, f) == c and f.stat().st_mtime_ns == avant    # déjà fait : pas réécrit


def test_windows_refuse_rien_n_est_perdu(tmp_path, monkeypatch):
    monkeypatch.setattr(coffre, "chiffrer", lambda t: 1 / 0)
    f = tmp_path / "config.json"
    assert coffre.proteger_au_demarrage(config(), f) == config() and not f.exists()


def test_secret_d_un_autre_pc(cfg, monkeypatch):
    with pytest.raises(ValueError, match="saisis-le à nouveau"):
        coffre.dechiffrer("dpapi:AAAA")
    monkeypatch.setattr(imap.imaplib, "IMAP4_SSL", lambda *a, **k: types.SimpleNamespace(login=None))
    cfg["messagerie"] = {"type": "imap", "imap": {"serveur": "s", "adresse": "moi@gmail.com", "mot_de_passe_app": "dpapi:AAAA"}}
    with pytest.raises(SystemExit, match="Paramètres"):
        imap.Imap()


def test_imap_recoit_le_mot_de_passe_en_clair(cfg, monkeypatch):
    recu = []

    class Serveur:
        def login(self, adresse, mdp):
            recu.append(mdp)
            raise imap.imaplib.IMAP4.error("stop")
    monkeypatch.setattr(imap.imaplib, "IMAP4_SSL", lambda *a, **k: Serveur())
    cfg["messagerie"] = {"type": "imap", "imap": {"serveur": "s", "adresse": "moi@gmail.com",
                                                 "mot_de_passe_app": coffre.chiffrer("abcd")}}
    with pytest.raises(SystemExit):
        imap.Imap()
    assert recu == ["abcd"]

import json
import time
import urllib.parse
import urllib.request
import labonneboite


def jeton():
    """Jeton d'accès France Travail (identifiants de l'application, « client credentials »), gardé jusqu'à son
    expiration."""
    if labonneboite.JETON["valeur"] and time.time() < labonneboite.JETON["fin"]:
        return labonneboite.JETON["valeur"]
    r = labonneboite.reglages.valeur
    corps = urllib.parse.urlencode({"grant_type": "client_credentials", "client_id": r("labonneboite.client_id"),
                                    "client_secret": labonneboite.coffre.dechiffrer(r("labonneboite.client_secret")),
                                    "scope": labonneboite.SCOPE}).encode()
    req = urllib.request.Request(labonneboite.URL_JETON, data=corps, headers={
        "Content-Type": "application/x-www-form-urlencoded", "User-Agent": "LMAgent"})
    with urllib.request.urlopen(req, timeout=30) as rep:
        d = json.loads(rep.read())
    labonneboite.JETON.update(valeur=d["access_token"], fin=time.time() + int(d.get("expires_in", 1500)) - 60)
    return labonneboite.JETON["valeur"]

import json
import urllib.parse
import urllib.request
import labonneboite


def rechercher(romes, point, km, page):
    """Une page de résultats autour d'un point {lat, lon}, du plus fort potentiel d'embauche au plus faible."""
    p = {"rome": romes, "latitude": point["lat"], "longitude": point["lon"], "page": page,
         "distance": min(km, labonneboite.DISTANCE_MAX), "page_size": labonneboite.PAGE,
         "sort_by": "hiring_potential", "sort_direction": "desc"}
    req = urllib.request.Request(f"{labonneboite.URL_RECHERCHE}?{urllib.parse.urlencode(p, doseq=True)}", headers={
        "Authorization": f"Bearer {labonneboite.jeton()}", "Accept": "application/json", "User-Agent": "LMAgent"})
    with urllib.request.urlopen(req, timeout=30) as rep:
        return json.loads(rep.read())

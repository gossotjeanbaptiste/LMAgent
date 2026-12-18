import json
import re
import reglages_web


def _convertir(r, brut, actuel):
    """Texte du formulaire -> valeur JSON ; lève ValueError avec un message clair."""
    t = r["type"]
    if t in ("oui_non", "cases"):
        return bool(brut) if t == "oui_non" else reglages_web._cases(r, brut)
    brut = "" if brut is None else str(brut)
    try:
        if t == "entier":
            return int(brut.strip())
        if t == "decimal":
            return float(brut.strip().replace(",", "."))
        if t == "liste":
            items = [l.strip() for l in brut.splitlines() if l.strip()]
            modele = actuel if isinstance(actuel, list) and actuel else r["defaut"]
            if modele and all(isinstance(x, int) for x in modele):  # ex. ports [9, 7]
                return [int(x) for x in items]
            return items
        if t == "json":
            return json.loads(brut)
    except json.JSONDecodeError as e:
        raise ValueError(f"format JSON invalide (ligne {e.lineno}, colonne {e.colno})")
    except ValueError:
        raise ValueError({"entier": "nombre entier attendu", "decimal": "nombre attendu (ex. 0,05)",
                          "liste": "une valeur par ligne, des nombres entiers ici"}.get(t, "valeur invalide"))
    if t == "choix" and r["choix"] and brut not in r["choix"]:
        raise ValueError(f"choisir parmi {', '.join(r['choix'])}")
    if t == "texte":     # texte affiché sur plusieurs lignes : retours à la ligne en espaces (texte_long : gardés)
        brut = re.sub(r"\s*\n\s*", " ", brut)
    return brut.replace("\r\n", "\n").strip()

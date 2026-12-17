import csv
import re
import refus


def lire():
    try:
        with open(refus.FICHIER, encoding="utf-8-sig", newline="") as f:
            # apostrophe posée par refus.sans_formule retirée : le nom reste le même d'un passage à l'autre
            lignes = [{c: re.sub(r"^'(?=[=+\-@\t\r])", "", l.get(c) or "") for c in refus.COLS}
                      for l in csv.DictReader(f, delimiter=";")]
        return {refus.cle(l): l for l in lignes}
    except FileNotFoundError:
        return {}

import csv
import io
import export_a_trouver


def en_csv(fiches, erreur=None):
    """Tableau (séparateur « ; », BOM pour Excel) : une ligne par entreprise, colonnes CHAMPS + email à remplir."""
    sortie = io.StringIO()
    w = csv.DictWriter(sortie, fieldnames=export_a_trouver.CHAMPS + ["email"], delimiter=";", extrasaction="ignore",
                       restval="")
    w.writeheader()
    w.writerows({c: export_a_trouver.sans_formule(v) for c, v in f.items()} for f in fiches)
    return "﻿" + sortie.getvalue()

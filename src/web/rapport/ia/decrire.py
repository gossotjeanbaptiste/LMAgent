import rapport
from rapport import ia


def decrire(nom):
    """{nom, type ("moi" / "ecole" / "fin"), libelle} d'un rapport enregistré d'après son nom, ou None."""
    m = ia.NOM.match(nom)
    if not m:
        return None
    a, mo, j, h, mi, suffixe = m.groups()
    type_ = suffixe or "moi"
    return {"nom": nom, "type": type_, "quand": f"{a}{mo}{j}{h}{mi}",
            "libelle": f"Rapport {rapport.consignes_ia.TYPES[type_]} du {j}/{mo}/{a} à {h}h{mi}"}

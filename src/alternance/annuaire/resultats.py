import time

import annuaire


def resultats(depts, naf, codes_effectif):
    """Entreprises actives de ces activités dans ces départements, page après page (25 par page)."""
    parametres = {"departement": ",".join(depts), "activite_principale": ",".join(naf),
                  "etat_administratif": "A", "per_page": 25}
    if codes_effectif:
        parametres["tranche_effectif_salarie"] = ",".join(codes_effectif)
    page, total = 1, 1
    codes = list(codes_effectif or annuaire.TRANCHES)
    while page <= min(total, annuaire.PAGES_MAX):
        d = annuaire.lire_json(annuaire.URL_RECHERCHE, {**parametres, "page": page})
        total = d.get("total_pages") or 0
        while page == 1 and total > annuaire.PAGES_MAX and len(codes) > 1:   # trop d'entreprises : les plus petites écartées
            codes = codes[1:]
            parametres["tranche_effectif_salarie"] = ",".join(codes)
            time.sleep(annuaire.PAUSE_S)
            d = annuaire.lire_json(annuaire.URL_RECHERCHE, {**parametres, "page": 1})
            total = d.get("total_pages") or 0
            if total <= annuaire.PAGES_MAX:
                annuaire.say(f"   ℹ️ Annuaire : trop d'entreprises, seules celles d'au moins {annuaire.TRANCHES[codes[0]]} salariés sont lues")
        yield from d.get("results") or []
        page += 1
        if page <= total:
            time.sleep(annuaire.PAUSE_S)

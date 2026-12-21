import labonneboite


def depuis_labonneboite():
    """Entreprises à fort potentiel d'embauche autour des points de départ, une fois chacune, les plus
    prometteuses d'abord. Rien sans identifiants ; une erreur garde ce qui est déjà trouvé."""
    r = labonneboite.reglages.valeur
    if not (r("labonneboite.actif") and r("labonneboite.client_id") and r("labonneboite.client_secret")):
        return
    romes, pts = r("la_bonne_alternance.codes_rome") or [], labonneboite.annuaire.points()
    if not romes or not pts:
        labonneboite.say("   ⚠️ La Bonne Boîte : aucun code ROME ou aucun point de départ")
        return
    trouves = {}
    try:
        for pt in pts:
            for page in range(1, r("labonneboite.pages_max") + 1):
                items = labonneboite.rechercher(romes, pt, r("labonneboite.rayon_km"), page).get("items") or []
                for e in items:
                    trouves.setdefault(e.get("siret") or id(e), (-(e.get("hiring_potential") or 0), labonneboite.candidat(e, pt)))
                if len(items) < labonneboite.PAGE:
                    break
    except Exception as e:
        labonneboite.say(f"   ⚠️ La Bonne Boîte : {e}")
    labonneboite.say(f"   🏢 La Bonne Boîte : {len(trouves)} entreprise(s) qui recrutent souvent pour ces métiers")
    yield from (o for _, o in sorted(trouves.values(), key=lambda t: t[0]))

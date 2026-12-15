import sources


def depuis_alertes(ol):
    """Offres des alertes emploi reçues par mail (LinkedIn, HelloWork, Indeed…). Aucun site n'est consulté."""
    c = sources.CFG["alertes_linkedin"]
    if not c["actif"]:
        return []
    out, lus = [], set()
    for m in ol.recus(jours=c["jours"]):
        site = sources._site_de_l_alerte(m, c.get("expediteurs") or [])
        if not site:
            continue
        texte = sources._texte_alerte(m["corps_entier"])
        if texte in lus:   # même alerte renvoyée un autre jour
            continue
        lus.add(texte)
        try:
            offres = sources.llm_json(
                f"Voici un mail d'alerte emploi {site}. Extrais les offres d'emploi situées en France, une seule fois "
                "chacune. Ignore une offre dont le titre annonce un travail à l'étranger (pays ou ville, relocalisation), "
                "même si son lieu indiqué est en France. « entreprise » est le nom écrit avec l'offre, jamais deviné : ignore une offre sans "
                "entreprise. Aucune offre : [].\n"
                '[{"entreprise": "", "poste": "", "lieu": ""}]\n---\n'
                f"Sujet : {m.get('sujet') or ''}\n{texte}")
            for o in offres:
                if o.get("entreprise"):
                    out.append({**o, "contact": "", "email": "", "infos": "",
                                "lien": f"Alerte {site} du {m['date']:%d/%m}", "source": site})
        except Exception as e:
            sources.say(f"   ⚠️ alerte {site} illisible ({e})")
    return out

import sources


def _site_de_l_alerte(m, autres):
    """Nom du site si le mail m est une alerte emploi, sinon "" ; autres : expéditeurs ajoutés dans les réglages."""
    de, sujet = m["de"].lower(), m.get("sujet") or ""
    if sources.PAS_UNE_ALERTE.search(sujet):
        return ""
    if de in sources.ALERTES:
        return sources.ALERTES[de]
    dom = sources.domaine(de)
    site = next((nom for d, nom in sources.SITES_EMPLOI.items() if dom == d or dom.endswith("." + d)), "")
    if any(a.strip() and a.strip().lower() in de for a in autres):
        return site or dom
    return site if site in sources.ALERTES_AU_SUJET and sources.SUJET_ALERTE.search(sujet) else ""

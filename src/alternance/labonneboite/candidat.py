import labonneboite


def candidat(e, point):
    """Entreprise au format des autres sources (candidature spontanée, adresse et site à chercher ensuite)."""
    loc = e.get("location") or {}
    d = labonneboite.sources._distance_km(point, loc) if loc.get("lat") and loc.get("lon") else None
    activite = e.get("naf_label") or e.get("naf") or ""
    lieu = " ".join(str(x) for x in (e.get("postcode"), e.get("city")) if x)
    ou = f"{point['nom']}, {round(d)} km" if d is not None else point["nom"]
    return {"entreprise": str(e.get("company_name") or e.get("office_name") or "").strip(), "poste": "Candidature spontanée",
            "lieu": lieu, "contact": "", "email": "", "site": "", "telephone": "", "siret": str(e.get("siret") or ""),
            "lien": "", "lba_postulable": False, "activite": activite,
            "infos": f"Activité : {activite}" if activite else "", "source": f"La Bonne Boîte ({ou})"}

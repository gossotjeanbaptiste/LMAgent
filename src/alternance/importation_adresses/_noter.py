import importation_adresses


def _noter(s, liste):
    """Note dans le tableau s (en mémoire) chaque adresse trouvée de liste qui passe les vérifications (bonne ligne,
    toujours « adresse à trouver », adresse valide, domaine pas déjà sur une autre ligne ni plus haut dans le fichier :
    sinon même entreprise contactée deux fois, et ses réponses rattachées à une seule ligne). Renvoie (notées, dont
    envoyées, refus détaillés)."""
    from mails import verifier_adresses, adresses, domaine, DOMAINES_PERSO
    domaines = s.deja_vus()[1]
    notees = envoyees = 0
    refus = []
    for t in liste:
        row, raison = importation_adresses._retrouver(s, t)
        email, invalides = verifier_adresses(t["email"]) if row else ("", [])
        if row and (invalides or not email):
            raison = f"adresse invalide ({', '.join(invalides) or t['email']})"
        elif row and any(a in domaines or domaine(a) in domaines for a in adresses(email)):
            raison = f"{email} : ce domaine est déjà sur une autre ligne du tableau (même entreprise ?)"
        if raison:
            refus.append(f"ligne {t['ligne'] or '?'} ({t['entreprise'] or 'sans nom'}) : {raison}")
            continue
        importation_adresses._appliquer(s, row, email, t)
        domaines |= {a if domaine(a) in DOMAINES_PERSO else domaine(a) for a in adresses(email)}
        notees, envoyees = notees + 1, envoyees + t["envoye"]
    return notees, envoyees, refus

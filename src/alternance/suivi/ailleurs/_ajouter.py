import metiers
from suivi import ailleurs


def _ajouter(p, m, lu):
    if lu.type == "echec":
        return                                    # candidature pas partie : rien à suivre
    if not ailleurs.poste_cherche(lu.poste):
        ailleurs.say(f"   ⏭️  {lu.entreprise} ({lu.plateforme}) : « {lu.poste} » est un poste {metiers.hors_domaine()}, pas ajouté")
        return
    autre = ailleurs._autre_contrat(m, lu)
    if autre:
        ailleurs.say(f"   ⏭️  {lu.entreprise} ({lu.plateforme}) : candidature en {autre}, contrat que tu ne cherches pas, pas ajoutée")
        return
    jour = m["date"].date()
    statut = ailleurs.CANAL.get(lu.plateforme, ailleurs.C_AUTRE) if lu.type == "automatique" else ailleurs.STATUT_DU_TYPE.get(lu.type, "Réponse à lire")
    p.suivi.add(**{"Date ajout": jour, "Entreprise": lu.entreprise, "Poste": lu.poste, "Lieu": lu.lieu,
                   "Source": lu.plateforme, "Statut": statut, "Date envoi": jour, "Dernière action": jour,
                   "Dernière réponse": ailleurs._derniere_reponse(m, lu),
                   "Notes": f"Ajoutée d'après le mail « {m['sujet'].strip()} » du {jour:%d/%m/%Y} "
                            "(candidature faite en dehors de LM Agent)."})
    ailleurs.say(f"   ➕ {lu.entreprise}{f' — {lu.poste}' if lu.poste else ''} ({lu.plateforme}) : ajoutée au tableau, « {statut} »")
    p.bilan["candidature(s) faite(s) ailleurs ajoutée(s)"] += 1

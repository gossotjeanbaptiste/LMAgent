import contrats
import reglages
from rapport import consignes_ia


def consignes(type_):
    c = consignes_ia.ECOLE if type_ == "ecole" else consignes_ia.MOI
    cle = "ecole" if type_ == "ecole" else "moi"
    defaut = reglages.RAPPORT[cle]
    texte = (reglages.valeur(f"rapport.consignes_{cle}") or "").strip() or defaut
    if texte == defaut:          # texte d'origine : adapté au contrat ; celui de l'utilisateur, jamais
        texte = contrats.adapter(texte)
    return c["systeme"], contrats.adapter("""Rédige le rapport de recherche d'alternance de l'étudiant pour la période indiquée, en Markdown,
à partir UNIQUEMENT des données ci-dessous.""") + f"\n\n{texte}\n\n{consignes_ia._REGLES}"

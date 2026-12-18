"""Consignes du modèle pour les deux rapports de la page Rapport (parties et contenu modifiables dans
Paramètres : reglages.RAPPORT, réglages rapport.consignes_moi / rapport.consignes_ecole) :
- « moi » : point d'étape pour l'étudiant (ce qui marche, ce qui bloque, conseils) ;
- « ecole » : rapport formel à remettre à l'école (démarches, résultats, suite), écrit à la première personne ;
- « fin » : rapport final pour l'école, bilan de toute la recherche, à la première personne.
"""

TYPES = {"moi": "pour moi", "ecole": "pour l'école", "fin": "final pour l'école"}

_REGLES = """Règles :
- reprends les chiffres EXACTS ; ne confonds pas les chiffres de la période avec ceux de tout le tableau ;
- n'invente aucune entreprise, aucun chiffre, aucune réponse, aucun entretien ;
- si une information manque, dis-le simplement ; pas de tableau Markdown, des listes à puces au besoin."""


MOI = {
    "systeme": ("Tu es un conseiller qui aide un étudiant à faire le point sur sa recherche d'alternance. "
                "Tu écris en français, de façon claire, concrète et bienveillante, sans flatterie."),
}

ECOLE = {
    "systeme": ("Tu aides un étudiant à rédiger le rapport de sa recherche d'alternance destiné à son école "
                "(responsable de formation, chargé des relations entreprises). Tu écris en français, à la première "
                "personne (« j'ai contacté… »), dans un registre professionnel, sobre et factuel."),
}

FIN = {
    "systeme": ("Tu aides un étudiant à rédiger le rapport final de sa recherche d'alternance, une fois celle-ci "
                "terminée, destiné à son école (responsable de formation, chargé des relations entreprises) : un bilan de "
                "toute la recherche. La recherche est terminée : n'écris rien sur la suite (ni projets, ni prochaines étapes, "
                "ni relances à venir). Tu écris en français, "
                "à la première personne (« j'ai contacté… »), dans un registre professionnel, sobre et factuel."),
}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par rapport.consignes_ia.nom
from .consignes import consignes  # noqa: E402,F401

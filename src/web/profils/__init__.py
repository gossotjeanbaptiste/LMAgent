"""Profils de recherche (Paramètres → Mon profil) : un fichier avec le profil, le contre-prompt et les réglages de
config_alternance.json, pour passer d'une recherche à une autre (alternance, CDI…). Le tableau de suivi reste le même ;
messagerie, secrets et chemin du tableau ne sont ni exportés ni remplacés."""
import commun  # noqa: F401  (lu par les fonctions du paquet)
import emplacements  # noqa: F401  (lu par les fonctions du paquet)

GARDES = ["messagerie", "la_bonne_alternance.jeton_api", "tableau_suivi"]   # restent ceux de ce PC
MARQUE = "lmagent_profil"
TAILLE_MAX = 2_000_000

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par profils.nom
from ._sans_gardes import _sans_gardes  # noqa: E402,F401
from .exporter import exporter  # noqa: E402,F401
from .importer import importer  # noqa: E402,F401

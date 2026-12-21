"""Type de contrat recherché (réglage « contrat » : un ou plusieurs, alternance par défaut). Les textes fixes de LMAgent (consignes du
modèle, objets de mail, interface) sont écrits pour l'alternance ; adapter() les réécrit pour un autre contrat.
Ne jamais passer à adapter() un texte de l'utilisateur ou d'une entreprise (profil, offre, mail reçu)."""
import commun  # noqa: F401  (lu par les fonctions du paquet)
import reglages

ALTERNANCE = reglages.CONTRATS[0]
# de : « une recherche … », un : « cherche … », en : « candidature … », le : « ce que … m'apportera »
MOTS = {
    "alternance": {"de": "d'alternance", "un": "une alternance", "en": "en alternance", "le": "l'alternance"},
    "stage": {"de": "de stage", "un": "un stage", "en": "en stage", "le": "le stage"},
    "CDD": {"de": "d'emploi en CDD", "un": "un CDD", "en": "en CDD", "le": "le poste"},
    "CDI": {"de": "d'emploi en CDI", "un": "un CDI", "en": "en CDI", "le": "le poste"},
    "intérim": {"de": "de mission d'intérim", "un": "une mission d'intérim", "en": "en intérim", "le": "la mission"}}
# avant les mots ci-dessus, dès que l'alternance n'est pas seule cochée
AUTRES = [("spontanée – alternance", "spontanée – {contrat}"), ("Le CV et le calendrier d'alternance sont joints", "Le CV est joint")]
EMPLOI = [("Un étudiant", "Une personne"), ("un étudiant", "une personne"), ("l'étudiant", "la personne")]   # CDD, CDI

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par contrats.nom
# Mots qui désignent chaque contrat dans un objet de mail ou un intitulé de poste
MOTIFS = {"alternance": r"altern|apprenti|bonne alternance|contrat pro", "stage": r"\bstages?\b|stagiaire",
          "CDD": r"\bcdd\b", "CDI": r"\bcdi\b", "intérim": r"int[ée]rim"}

from .choisis import choisis  # noqa: E402,F401
from .du_texte import du_texte  # noqa: E402,F401
from .mots import mots  # noqa: E402,F401
from .avec_lba import avec_lba  # noqa: E402,F401
from .etudiant import etudiant  # noqa: E402,F401
from .adapter import adapter  # noqa: E402,F401
from .consigne import consigne  # noqa: E402,F401

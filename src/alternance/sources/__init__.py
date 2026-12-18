"""Où trouver de nouvelles entreprises : feuille « À contacter », alertes emploi reçues par mail, La Bonne Alternance."""
import re
import urllib.request  # noqa: F401  (lu par les fonctions du paquet)
import boucle  # noqa: F401  (lu par les fonctions du paquet)
import metiers  # noqa: F401  (lu par les fonctions du paquet)
import reglages
from commun import CFG  # noqa: F401  (lu par les fonctions du paquet)
from commun import say  # noqa: F401  (lu par les fonctions du paquet)
from mails import domaine  # noqa: F401  (lu par les fonctions du paquet)
from modele import llm_json  # noqa: F401  (lu par les fonctions du paquet)


# Activités (codes NAF) acceptées pour les candidatures spontanées : logiciel ou matériel informatique.
# Un préfixe suffit : "62" couvre 62.01Z, 62.02A… Modifiable dans config_alternance.json (« naf_acceptes »).
NAF_ACCEPTES = reglages.NAF_ACCEPTES   # modifiable dans la page Paramètres (section « La Bonne Alternance »)

# Alertes emploi : expéditeurs vérifiés sur de vrais mails (les mêmes sites envoient aussi publicités et accusés).
ALERTES = {"jobalerts-noreply@linkedin.com": "LinkedIn", "alerte@emails.hellowork.com": "HelloWork",
           "donotreply@jobalert.indeed.com": "Indeed", "ne-pas-repondre@meteojob.com": "Meteojob"}
SITES_EMPLOI = {"linkedin.com": "LinkedIn", "hellowork.com": "HelloWork", "indeed.com": "Indeed",
                "meteojob.com": "Meteojob", "welcometothejungle.com": "Welcome to the Jungle", "apec.fr": "APEC",
                "francetravail.fr": "France Travail", "cadremploi.fr": "Cadremploi", "jobteaser.com": "JobTeaser"}
# Adresse exacte des alertes pas encore vue : reconnues au domaine et au sujet
ALERTES_AU_SUJET = {"Welcome to the Jungle", "APEC", "France Travail", "Cadremploi", "JobTeaser"}
SUJET_ALERTE = re.compile(r"alerte|\boffres?\b|\bjobs?\b|recrute", re.I)
PAS_UNE_ALERTE = re.compile(r"\b(votre|ta) candidature|signalement|alerte de (connexion|s[ée]curit[ée])", re.I)
TAILLE_ALERTE = 6000   # caractères donnés au modèle, une fois les liens retirés

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par sources.nom
from .depuis_a_contacter import depuis_a_contacter  # noqa: E402,F401
from ._site_de_l_alerte import _site_de_l_alerte  # noqa: E402,F401
from ._texte_alerte import _texte_alerte  # noqa: E402,F401
from ._consigne_alerte import _consigne_alerte  # noqa: E402,F401
from .depuis_alertes import depuis_alertes  # noqa: E402,F401
from ._sans_accents import _sans_accents  # noqa: E402,F401
from ._distance_km import _distance_km  # noqa: E402,F401
from .poids_villes import poids_villes  # noqa: E402,F401
from .ordre_pondere import ordre_pondere  # noqa: E402,F401
from .activite_acceptee import activite_acceptee  # noqa: E402,F401
from ._interroger_lba import _interroger_lba  # noqa: E402,F401
from ._fiche_ecartee import _fiche_ecartee  # noqa: E402,F401
from ._fiche_retenue import _fiche_retenue  # noqa: E402,F401
from ._trier_entreprises import _trier_entreprises  # noqa: E402,F401
from .depuis_lba import depuis_lba  # noqa: E402,F401

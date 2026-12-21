"""Entreprises à fort potentiel d'embauche de La Bonne Boîte (France Travail, api.francetravail.io) : pour les
métiers cherchés (codes ROME du réglage « la_bonne_alternance.codes_rome ») autour des points de départ
(« annuaire.points »). Utile hors alternance (CDD, CDI, intérim). Accès par l'identifiant et la clé secrète d'une
application créée sur francetravail.io (réglages « labonneboite.* », clé chiffrée). L'API ne donne ni adresse mail
ni site : ils sont cherchés ensuite comme pour l'Annuaire des entreprises."""
import annuaire  # noqa: F401  (points de départ)
import coffre  # noqa: F401  (clé secrète déchiffrée au moment de s'en servir)
import reglages  # noqa: F401  (lu par les fonctions du paquet)
import sources  # noqa: F401  (distance entre deux points)
from commun import say  # noqa: F401

URL_JETON = "https://authentification-partenaire.francetravail.io/connexion/oauth2/access_token?realm=/partenaire"
URL_RECHERCHE = "https://api.francetravail.io/partenaire/labonneboite/v2/recherche"
SCOPE = "api_labonneboitev2 search office"
PAGE = 100           # résultats par page (maximum de l'API)
DISTANCE_MAX = 199   # l'API refuse 200 km et plus
JETON = {"valeur": "", "fin": 0.0}   # jeton d'accès gardé jusqu'à peu avant son expiration

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par labonneboite.nom
from .jeton import jeton  # noqa: E402,F401
from .rechercher import rechercher  # noqa: E402,F401
from .candidat import candidat  # noqa: E402,F401
from .depuis_labonneboite import depuis_labonneboite  # noqa: E402,F401

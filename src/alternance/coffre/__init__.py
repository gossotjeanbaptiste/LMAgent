"""Réglages de type « secret » (mot de passe d'application, jeton API) chiffrés par Windows (DPAPI), liés à la session :
illisibles dans une copie du fichier, sur un autre PC ou dans une autre session.
Ils restent chiffrés dans config_alternance.json **et** dans commun.CFG ; déchiffrés seulement au moment de s'en servir."""
import win32crypt  # noqa: F401  (coffre.win32crypt, remplacé dans les tests)

PREFIXE = "dpapi:"

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par coffre.nom
from .chiffrer import chiffrer  # noqa: E402,F401
from .dechiffrer import dechiffrer  # noqa: E402,F401
from .proteger import proteger  # noqa: E402,F401
from .proteger_au_demarrage import proteger_au_demarrage  # noqa: E402,F401

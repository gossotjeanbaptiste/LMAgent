"""Thème de l'interface (réglage « interface.theme ») : clair, sombre, ou celui du système (par défaut).
La page reçoit data-theme="clair" / "sombre" sur <html> ; sans attribut, style.css suit le thème de Windows.
Formes de lumière du fond coupées (réglage « interface.formes_lumiere ») : data-lumieres="non" sur <html> ;
immobiles (réglage « interface.lumieres_animees ») : data-lumieres="fixes"."""

CHOIX = {"clair": "clair", "sombre": "sombre"}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par theme.nom
from .attribut import attribut  # noqa: E402,F401
from .lumieres import lumieres  # noqa: E402,F401

import os
import auth


def reinitialiser():
    """Mot de passe oublié (menu de l'icône, donc session Windows ouverte) : le compte est mis de côté dans
    « acces_interface.ancien.json », la page de création revient. Nouvelle clé à la création : les sessions ouvertes
    ne sont plus valables. Rien d'autre n'est touché. Renvoie (ok, message)."""
    try:
        os.replace(auth.FICHIER, auth.FICHIER.with_name("acces_interface.ancien.json"))
    except FileNotFoundError:
        pass                    # déjà réinitialisé : la page de création est déjà là
    except OSError as e:
        return False, f"Réinitialisation impossible ({e})."
    auth.ECHECS.update(nb=0, jusqua=0.0)
    return True, "Choisis un nouvel identifiant et un nouveau mot de passe."

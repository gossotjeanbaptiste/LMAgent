def _confirmer(titre, texte):
    """Fenêtre Windows Oui / Non (Non par défaut, au premier plan). False si elle ne peut pas s'afficher."""
    try:
        import ctypes
        return ctypes.windll.user32.MessageBoxW(None, texte, titre, 0x4 | 0x20 | 0x100 | 0x10000 | 0x40000) == 6
    except (AttributeError, OSError):
        return False

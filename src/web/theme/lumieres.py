def lumieres():
    """Valeur de data-lumieres pour <html> : « non » (formes de lumière coupées), « fixes » (immobiles), ou "" (elles
    bougent ; aussi sans configuration, au premier lancement)."""
    try:
        import reglages
        if reglages.valeur("interface.formes_lumiere") is False:
            return "non"
        return "fixes" if reglages.valeur("interface.lumieres_animees") is False else ""
    except Exception:
        return ""

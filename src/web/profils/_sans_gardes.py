import copy
import profils


def _sans_gardes(cfg, gardes_de=None):
    """Copie de cfg sans les réglages de GARDES (« a.b » = clé b de a) ; avec gardes_de, ceux de gardes_de à la place."""
    cfg = copy.deepcopy(cfg)
    for chemin in profils.GARDES:
        *haut, cle = chemin.split(".")
        dest, src = cfg, gardes_de
        for h in haut:
            dest = dest.setdefault(h, {}) if isinstance(dest.get(h, {}), dict) else {}
            src = (src or {}).get(h) if isinstance(src, dict) else None
        dest.pop(cle, None)
        if isinstance(src, dict) and cle in src:
            dest[cle] = copy.deepcopy(src[cle])
    return cfg

from datetime import date
import re


def _planifiee_le(notes, aujourd_hui=None):
    """Date où la dernière relance préparée devait partir, d'après « à planifier le JJ/MM » dans Notes (écrit par
    _noter_relance), ou None. Année : celle qui met cette date au plus près d'aujourd'hui."""
    m = re.search(r"à planifier le (\d\d)/(\d\d)", str(notes or ""))
    if not m:
        return None
    aujourd_hui = aujourd_hui or date.today()
    jour, mois = int(m.group(1)), int(m.group(2))
    try:
        candidates = [date(aujourd_hui.year + d, mois, jour) for d in (-1, 0, 1)]
    except ValueError:
        return None
    return min(candidates, key=lambda c: abs((c - aujourd_hui).days))

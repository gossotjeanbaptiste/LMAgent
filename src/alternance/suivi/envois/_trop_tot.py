from datetime import date
from datetime import timedelta
from suivi import envois


def _trop_tot(s, l):
    """Vrai (et le dit) si la relance pas vue devait partir hier ou plus tard : planifiée dans le nouvel Outlook, elle
    peut ne plus se voir dans les Brouillons ; la recréer tout de suite ferait un doublon."""
    prevue = envois._planifiee_le(s.get(l.row, "Notes"))
    if not prevue or date.today() > prevue + timedelta(days=1):
        return False
    envois.say(f"   ⏳ {l.ent} : brouillon de relance pas vu (peut-être planifié) : rien n'est recréé "
               f"avant le {prevue + timedelta(days=2):%d/%m}")
    return True

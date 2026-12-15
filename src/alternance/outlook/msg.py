class Msg(dict):
    """Mail reçu ; le corps n'est lu dans Outlook que si on en a besoin (c'est ce qui est lent)."""
    def __init__(self, ns, **kw):
        super().__init__(**kw)
        self._ns = ns

    def __missing__(self, k):
        if k not in ("corps", "corps_entier"):   # corps : le début, assez pour une réponse
            raise KeyError(k)
        try:
            v = (self._ns.GetItemFromID(self["id"]).Body or "")
        except Exception:
            v = ""
        self["corps"], self["corps_entier"] = v[:4000], v
        return self[k]

class Recu(dict):
    """Mail reçu ; le corps n'est téléchargé que si on le demande (comme Msg dans outlook.py)."""
    def __init__(self, mail, **kw):
        super().__init__(**kw)
        self._mail = mail

    def __missing__(self, k):
        if k not in ("corps", "corps_entier"):   # corps : le début, assez pour une réponse
            raise KeyError(k)
        try:
            v = self._mail.Body or ""
        except Exception:
            v = ""
        self["corps"], self["corps_entier"] = v[:4000], v
        return self[k]

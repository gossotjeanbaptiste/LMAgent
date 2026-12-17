def en_texte(cellule):
    """Garde en texte une valeur qui commence par « = » (titre d'offre, nom venu d'ailleurs) : jamais une formule."""
    if cellule.data_type == "f":
        cellule.data_type = "s"

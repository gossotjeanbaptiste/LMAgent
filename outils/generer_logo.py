"""Génère le logo LMAgent : une enveloppe (les candidatures) marquée d'une étincelle (écrite par l'IA), sur une
tuile violette aux couleurs de l'interface (--accent). Dessin original, sans logo d'un autre projet.

    python outils\\generer_logo.py

Fichiers produits dans web/static/ : logo.png (tuile 256×256), logo-wide.png (bannière avec « LMAgent ») et
favicon.ico (aussi l'icône de l'exe et de l'installeur).
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ICI = Path(__file__).resolve().parent
SORTIE = ICI.parent / "web" / "static"

VIOLET = (83, 74, 183, 255)         # #534ab7, --accent du thème clair
NUIT = (38, 33, 92, 255)            # #26215c, fond de la bannière
LILAS = (206, 203, 246, 255)        # #cecbf6, l'étincelle
LILAS_TEXTE = (175, 169, 236, 255)  # #afa9ec, --accent du thème sombre : « Agent »
BLANC = (255, 255, 255, 255)
POLICES = ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"]


def police(taille):
    for p in POLICES:
        if Path(p).exists():
            return ImageFont.truetype(p, taille)
    return ImageFont.load_default()


def etincelle(cx, cy, r, k):
    """Étoile à quatre branches aux flancs incurvés (contour en points), centre (cx, cy), rayon r."""
    pointes = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
    pts = []
    for i in range(4):
        (x0, y0), (x1, y1) = pointes[i], pointes[(i + 1) % 4]
        for t in (j / k for j in range(k)):   # courbe de Bézier qui passe près du centre
            pts.append(((1 - t) ** 2 * x0 + t * t * x1 + 2 * t * (1 - t) * cx, (1 - t) ** 2 * y0 + t * t * y1 + 2 * t * (1 - t) * cy))
    return pts


def carre(cote=256, echelle=4):
    """Tuile violette arrondie : enveloppe blanche au trait, étincelle lilas en haut à droite (grille de 120)."""
    c = cote * echelle
    u = c / 120
    im = Image.new("RGBA", (c, c), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, c - 1, c - 1), radius=int(28 * u), fill=VIOLET)
    trait = round(6.5 * u)
    d.rounded_rectangle((22 * u, 40 * u, 94 * u, 92 * u), radius=int(9 * u), outline=BLANC, width=trait)
    d.line([(27 * u, 46 * u), (58 * u, 68 * u), (89 * u, 46 * u)], fill=BLANC, width=trait, joint="curve")
    for x, y in ((27 * u, 46 * u), (58 * u, 68 * u), (89 * u, 46 * u)):   # bouts et coude arrondis
        d.ellipse((x - trait / 2, y - trait / 2, x + trait / 2, y + trait / 2), fill=BLANC)
    d.polygon(etincelle(92 * u, 27 * u, 18 * u, 24), fill=LILAS)
    return im.resize((cote, cote), Image.LANCZOS)


def banniere(hauteur=128, echelle=4):
    """Bannière du menu : la tuile, puis « LM » en blanc et « Agent » en lilas, sur fond violet nuit."""
    h = hauteur * echelle
    tuile = carre(int(h * 0.7), 1)
    f = police(int(h * 0.44))
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    l_lm, l_txt = d0.textlength("LM", font=f), d0.textlength("LMAgent", font=f)
    boite = d0.textbbox((0, 0), "LMAgent", font=f)
    marge, ecart = int(h * 0.15), int(h * 0.12)
    largeur = marge + tuile.width + ecart + int(l_txt) + marge
    im = Image.new("RGBA", (largeur, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, largeur - 1, h - 1), radius=int(h * 0.22), fill=NUIT)
    im.alpha_composite(tuile, (marge, (h - tuile.height) // 2))
    x, y = marge + tuile.width + ecart, (h - (boite[3] - boite[1])) / 2 - boite[1]
    d.text((x, y), "LM", font=f, fill=BLANC)
    d.text((x + l_lm, y), "Agent", font=f, fill=LILAS_TEXTE)
    return im.resize((largeur // echelle, hauteur), Image.LANCZOS)


if __name__ == "__main__":
    carre().save(SORTIE / "logo.png")
    banniere().save(SORTIE / "logo-wide.png")
    carre().save(SORTIE / "favicon.ico", sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (256, 256)])
    print("Écrit : web/static/logo.png, logo-wide.png, favicon.ico")

#!/usr/bin/env python3
"""Prépare les images du site : variantes WebP et JPEG de secours, logo, véhicule, favicon.

Les originaux restent dans medias/ (hors publication). Sortie : src/assets/img/.
Usage : python3 scripts/images.py
"""
import json
from pathlib import Path
from PIL import Image, ImageOps

RACINE = Path(__file__).resolve().parent.parent
ORIG = RACINE / "medias" / "originaux-unsplash"
MARQUE = RACINE / "medias" / "marque"
SORTIE = RACINE / "src" / "assets" / "img"
LARGEURS = (480, 800, 1200, 1600)


def photos():
    manifeste = {}
    for src in sorted(ORIG.glob("*.jpg")):
        im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
        for w in LARGEURS:
            if w > im.width:
                continue
            h = round(im.height * w / im.width)
            v = im.resize((w, h), Image.LANCZOS)
            v.save(SORTIE / f"{src.stem}-{w}.webp", "WEBP", quality=74, method=6)
        v = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
        v.save(SORTIE / f"{src.stem}-1200.jpg", "JPEG", quality=78, optimize=True, progressive=True)
        manifeste[src.stem] = {"l": im.width, "h": im.height, "largeurs": [w for w in LARGEURS if w <= im.width]}
        print(src.stem, im.size)
    (SORTIE / "manifeste.json").write_text(json.dumps(manifeste, indent=1))


def rogne(im):
    """Retire les marges transparentes."""
    boite = im.getchannel("A").getbbox()
    return im.crop(boite) if boite else im


def marque():
    logo = rogne(Image.open(MARQUE / "logo-couleurs-positif.png").convert("RGBA"))
    for w in (320, 640):
        v = logo.resize((w, round(logo.height * w / logo.width)), Image.LANCZOS)
        v.save(SORTIE / f"logo-{w}.webp", "WEBP", quality=90, method=6)
        v.save(SORTIE / f"logo-{w}.png", optimize=True)
    print("logo", logo.size)

    van = rogne(Image.open(MARQUE / "vehicule-kangoo.png").convert("RGBA"))
    for w in (520, 1040):
        v = van.resize((w, round(van.height * w / van.width)), Image.LANCZOS)
        v.save(SORTIE / f"vehicule-{w}.webp", "WEBP", quality=84, method=6)
    print("vehicule", van.size)

    # Favicon : le buste du menuisier du logo, sur fond clair arrondi.
    L, H = logo.size
    cote = round(H * 0.56)
    x0 = round(L * 0.385)
    buste = logo.crop((x0, 0, x0 + cote, cote))
    for taille, nom in ((512, "icone-512.png"), (180, "apple-touch-icon.png"), (48, "favicon-48.png")):
        fond = Image.new("RGBA", (taille, taille), (251, 247, 240, 255))
        marge = round(taille * 0.06)
        b = buste.resize((taille - 2 * marge, taille - 2 * marge), Image.LANCZOS)
        fond.alpha_composite(b, (marge, marge))
        fond.convert("RGB").save(SORTIE / nom, optimize=True)
    ico = Image.open(SORTIE / "favicon-48.png")
    ico.save(SORTIE / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])


if __name__ == "__main__":
    SORTIE.mkdir(parents=True, exist_ok=True)
    photos()
    marque()

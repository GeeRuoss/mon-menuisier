#!/usr/bin/env python3
"""Contrôle le site généré : liens internes, images, titres, descriptions, données structurées.

Usage : python3 scripts/verifier.py [base]   (base = préfixe d'hébergement, par défaut celui de l'aperçu)
"""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

RACINE = Path(__file__).resolve().parent.parent
DIST = RACINE / "dist"
BASE = sys.argv[1] if len(sys.argv) > 1 else json.loads((RACINE / "data" / "site.json").read_text())["site"]["chemin_apercu"]


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.liens, self.h1, self.title, self.desc, self.robots, self.canon, self.ld = [], 0, "", "", "", "", []
        self._dans, self.sans_alt = None, 0

    def handle_starttag(self, tag, a):
        d = dict(a)
        if tag == "a" and d.get("href"):
            self.liens.append(d["href"])
        if tag in ("img", "script", "link", "source"):
            for cle in ("src", "href"):
                if d.get(cle):
                    self.liens.append(d[cle])
            for morceau in (d.get("srcset") or "").split(","):
                if morceau.strip():
                    self.liens.append(morceau.strip().split()[0])
        if tag == "img" and "alt" not in d:
            self.sans_alt += 1
        if tag == "h1":
            self.h1 += 1
        if tag == "title":
            self._dans = "title"
        if tag == "meta":
            if d.get("name") == "description":
                self.desc = d.get("content", "")
            if d.get("name") == "robots":
                self.robots = d.get("content", "")
        if tag == "link" and d.get("rel") == "canonical":
            self.canon = d.get("href", "")
        if tag == "script" and d.get("type") == "application/ld+json":
            self._dans = "ld"

    def handle_endtag(self, tag):
        self._dans = None

    def handle_data(self, data):
        if self._dans == "title":
            self.title += data
        if self._dans == "ld":
            self.ld.append(data)


def existe(lien):
    u = urlsplit(lien)
    if u.scheme or lien.startswith(("#", "mailto:", "tel:", "data:")):
        return True
    chemin = unquote(u.path)
    if not chemin.startswith(BASE):
        return False
    rel = chemin[len(BASE):]
    cible = DIST / rel
    return (cible / "index.html").exists() if (rel == "" or rel.endswith("/")) else cible.exists()


def main():
    erreurs, titres, descriptions = [], {}, {}
    pages = sorted(DIST.rglob("*.html"))
    for f in pages:
        p = Page()
        p.feed(f.read_text(encoding="utf-8"))
        nom = str(f.relative_to(DIST))
        if "http-equiv" in f.read_text(encoding="utf-8")[:600]:
            continue  # page relais d'une ancienne adresse
        for lien in p.liens:
            if not existe(lien):
                erreurs.append(f"{nom} : lien cassé {lien}")
        if p.h1 != 1:
            erreurs.append(f"{nom} : {p.h1} h1")
        if p.sans_alt:
            erreurs.append(f"{nom} : {p.sans_alt} image(s) sans alt")
        if not p.canon or not p.robots:
            erreurs.append(f"{nom} : canonique ou robots manquant")
        if not (25 <= len(p.title) <= 65):
            erreurs.append(f"{nom} : titre de {len(p.title)} caractères")
        if not (70 <= len(p.desc) <= 165) and nom != "404.html":
            erreurs.append(f"{nom} : description de {len(p.desc)} caractères")
        titres.setdefault(p.title, []).append(nom)
        descriptions.setdefault(p.desc, []).append(nom)
        for bloc in p.ld:
            try:
                json.loads(bloc)
            except ValueError as err:
                erreurs.append(f"{nom} : données structurées invalides ({err})")
        if "—" in f.read_text(encoding="utf-8"):
            erreurs.append(f"{nom} : tiret cadratin")
    for groupe, libelle in ((titres, "titre"), (descriptions, "description")):
        for valeur, noms in groupe.items():
            if len(noms) > 1:
                erreurs.append(f"{libelle} en double : {noms}")
    print(f"{len(pages)} fichiers HTML contrôlés, base {BASE}")
    for err in erreurs:
        print(" -", err)
    sys.exit(1 if erreurs else 0)


if __name__ == "__main__":
    main()

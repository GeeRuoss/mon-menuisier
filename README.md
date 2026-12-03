# Mon Menuisier

Refonte du site de Mon Menuisier SA (Charrat, Valais), commencée le 3 décembre 2026.

- Aperçu : https://geeruoss.github.io/mon-menuisier/ (non indexable)
- Site actuel du client : https://www.mon-menuisier.ch (Wix)
- État, contrôles et points à confirmer : `docs/etat-du-site.md`
- Photos et droits : `docs/medias.md`

## Travailler sur le site

Aucune dépendance à installer pour générer les pages.

```sh
SITE_BASE=/ python3 scripts/build.py      # aperçu local servi à la racine
python3 -m http.server 8830 --bind 127.0.0.1 --directory dist
python3 scripts/build.py && python3 scripts/verifier.py   # aperçu GitHub Pages + contrôle
```

- `data/site.json` : coordonnées, numéro WhatsApp, choix du formulaire. Source unique.
- `scripts/contenu.py` : textes des pages.
- `scripts/build.py` : gabarits et génération dans `dist/`.
- `scripts/images.py` : variantes d'images (demande Pillow et les originaux locaux).
- `src/` : styles, script, polices et images optimisées.

Chaque push sur `main` publie l'aperçu. Pour le domaine final : `SITE_MODE=production python3 scripts/build.py` (indexable, plan du site, relais des anciennes adresses Wix).

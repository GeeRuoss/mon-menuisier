#!/usr/bin/env python3
"""Génère le site statique de Mon Menuisier dans dist/.

Usage :
    python3 scripts/build.py              # aperçu : noindex, chemins /mon-menuisier/
    SITE_MODE=production python3 scripts/build.py   # domaine final, indexable
    SITE_BASE=/ python3 scripts/build.py  # aperçu local servi à la racine

Aucune dépendance : bibliothèque standard uniquement.
"""
import html
import json
import os
import shutil
import sys
from datetime import date
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))
import contenu as C  # noqa: E402

DONNEES = json.loads((RACINE / "data" / "site.json").read_text(encoding="utf-8"))
E = DONNEES["entreprise"]
S = DONNEES["site"]
MANIFESTE = json.loads((RACINE / "src" / "assets" / "img" / "manifeste.json").read_text())

MODE = os.environ.get("SITE_MODE", "apercu")
PRODUCTION = MODE == "production"
BASE = os.environ.get("SITE_BASE") or ("/" if PRODUCTION else S["chemin_apercu"])
ORIGINE = S["origine_production"] if PRODUCTION else os.environ.get("SITE_ORIGIN", S["origine_apercu"])
ORIGINE_MARQUE = S["origine_production"]  # identité stable pour les données structurées
DIST = RACINE / "dist"
VERSION = date.today().strftime("%Y%m%d") + os.environ.get("SITE_REV", "")

e = html.escape


def url(chemin=""):
    """Lien interne, avec le préfixe d'hébergement."""
    return BASE + chemin.lstrip("/")


def absolu(chemin=""):
    return ORIGINE + url(chemin)


def wa(message):
    from urllib.parse import quote
    return f"https://wa.me/{E['whatsapp']['numero']}?text={quote(message)}"


# === Icônes (SVG en ligne, même trait partout) ===
ICONES = {
    "porte": '<path d="M6 21V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v17"/><path d="M3 21h18"/><path d="M14.5 12.5v1"/>',
    "fenetre": '<rect x="4" y="3" width="16" height="18" rx="1.5"/><path d="M12 3v18M4 12h16"/><path d="M14.2 12v2"/>',
    "parquet": '<rect x="3" y="3" width="18" height="18" rx="1.5"/><path d="M3 9l6-6M3 15L15 3M3 21L21 3M9 21L21 9M15 21l6-6"/>',
    "cuisine": '<rect x="3" y="3" width="18" height="6" rx="1.2"/><rect x="3" y="12" width="18" height="9" rx="1.2"/><path d="M12 3v6M9.5 12v9M14.5 12v9M6 15.5h1M17 15.5h1"/>',
    "armoire": '<rect x="4" y="3" width="16" height="16" rx="1.5"/><path d="M12 3v16M10 10v2.5M14 10v2.5M6 19v2M18 19v2"/>',
    "autre": '<circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/>',
    "telephone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "lieu": '<path d="M12 21s7-6.1 7-11a7 7 0 1 0-14 0c0 4.900 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "coche": '<path d="m5 12.5 4.5 4.5L19 7.500"/>',
    "croix": '<path d="M6 6l12 12M18 6 6 18"/>',
}
WHATSAPP_TRACE = "M17.472 14.382c-.297-.149-1.758-.867-2.030-.967-.273-.099-.471-.148-.670.150-.197.297-.767.966-.940 1.164-.173.199-.347.223-.644.075-.297-.150-1.255-.463-2.390-1.475-.883-.788-1.480-1.761-1.653-2.059-.173-.297-.018-.458.130-.606.134-.133.298-.347.446-.520.149-.174.198-.298.298-.497.099-.198.050-.371-.025-.520-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.500-.669-.510-.173-.008-.371-.010-.570-.010-.198 0-.520.074-.792.372-.272.297-1.040 1.016-1.040 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.200 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.360.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.570-.347m-5.421 7.403h-.004a9.870 9.870 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.860 9.860 0 0 1-1.510-5.260c.001-5.450 4.436-9.884 9.888-9.884 2.640 0 5.122 1.030 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.450-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.050 0C5.495 0 .160 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.890-5.335 11.893-11.893a11.821 11.821 0 0 0-3.480-8.413z"


def icone(nom, taille=28, cls="icone"):
    if nom == "whatsapp":
        return f'<svg class="{cls}" width="{taille}" height="{taille}" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="{WHATSAPP_TRACE}"/></svg>'
    return (f'<svg class="{cls}" width="{taille}" height="{taille}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{ICONES[nom]}</svg>')


# === Images ===
def photo(nom, alt, tailles="(min-width: 1024px) 50vw, 100vw", cls="", prioritaire=False):
    m = MANIFESTE[nom]
    srcset = ", ".join(f"{url(f'assets/img/{nom}-{w}.webp')} {w}w" for w in m["largeurs"])
    chargement = 'fetchpriority="high" decoding="async"' if prioritaire else 'loading="lazy" decoding="async"'
    return (f'<picture><source type="image/webp" srcset="{srcset}" sizes="{tailles}">'
            f'<img class="{cls}" src="{url(f"assets/img/{nom}-1200.jpg")}" alt="{e(alt)}" width="{m["l"]}" height="{m["h"]}" {chargement}></picture>')


# === Données structurées ===
ID_ENTREPRISE = ORIGINE_MARQUE + "/#entreprise"


def ld_entreprise():
    return {
        "@context": "https://schema.org",
        "@type": "HomeAndConstructionBusiness",
        "@id": ID_ENTREPRISE,
        "name": E["raison_sociale"],
        "alternateName": E["nom"],
        "description": "Entretien et réparations de menuiserie en Valais : portes, fenêtres, parquets, cuisines et armoires, pour les privés et les gérances.",
        "url": ORIGINE_MARQUE + "/",
        "telephone": E["telephone"]["lien"],
        "email": E["email"],
        "logo": ORIGINE_MARQUE + "/assets/img/logo-640.png",
        "image": ORIGINE_MARQUE + "/assets/img/partage.jpg",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": E["adresse"]["rue"],
            "postalCode": E["adresse"]["npa"],
            "addressLocality": E["adresse"]["localite"],
            "addressRegion": E["adresse"]["canton"],
            "addressCountry": E["adresse"]["pays"],
        },
        "areaServed": [{"@type": "City", "name": v} for v in E["zone"]],
    }


def ld_faq(faq):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq],
    }


def ld_service(nom, description, chemin):
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": nom,
        "description": description,
        "url": ORIGINE_MARQUE + "/" + chemin,
        "provider": {"@id": ID_ENTREPRISE},
        "areaServed": [{"@type": "City", "name": v} for v in E["zone"]],
    }


def ld_fil(titre, chemin):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": ORIGINE_MARQUE + "/"},
            {"@type": "ListItem", "position": 2, "name": titre, "item": ORIGINE_MARQUE + "/" + chemin},
        ],
    }


# === Gabarit commun ===
MENU = [
    ("Prestations", "petits-travaux-menuiserie/"),
    ("Gérances", "gerances/"),
    ("Zone d'intervention", "zone-intervention/"),
    ("À propos", "a-propos/"),
]


def entete(actif):
    liens = "".join(
        f'<li><a class="menu__lien" href="{url(c)}"{" aria-current=\"page\"" if c == actif else ""}>{e(n)}</a></li>' for n, c in MENU)
    prestations = "".join(
        f'<li><a class="menu__sous-lien" href="{url(p["slug"] + "/")}">{e(p["nom"])}</a></li>' for p in C.PRESTATIONS)
    return f"""
<a class="evitement" href="#contenu">Aller au contenu</a>
<header class="entete" data-entete>
  <div class="conteneur entete__barre">
    <a class="entete__logo" href="{url()}" aria-label="Mon Menuisier, accueil">
      <img src="{url('assets/img/logo-320.png')}" srcset="{url('assets/img/logo-320.webp')} 1x, {url('assets/img/logo-640.webp')} 2x" alt="Mon Menuisier, entretien et réparations" width="320" height="239">
    </a>
    <button class="entete__burger" type="button" aria-expanded="false" aria-controls="menu" data-burger>
      <span class="entete__burger-traits" aria-hidden="true"></span>
      <span data-burger-texte>Menu</span>
    </button>
    <nav class="menu" id="menu" aria-label="Navigation principale" data-menu>
      <ul class="menu__liste">{liens}</ul>
      <ul class="menu__sous-liste" aria-label="Prestations">{prestations}</ul>
      <a class="bouton bouton--orange menu__action" href="{url('contact/')}">Demander un passage</a>
    </nav>
  </div>
</header>"""


def pied():
    adr = E["adresse"]
    prestations = "".join(f'<li><a href="{url(p["slug"] + "/")}">{e(p["h1"])}</a></li>' for p in C.PRESTATIONS)
    return f"""
<footer class="pied">
  <div class="conteneur pied__grille">
    <div class="pied__marque">
      <img src="{url('assets/img/logo-320.png')}" srcset="{url('assets/img/logo-320.webp')} 1x, {url('assets/img/logo-640.webp')} 2x" alt="Mon Menuisier" width="320" height="239" loading="lazy">
      <p>{e(E['raison_sociale'])}<br>{e(adr['rue'])}<br>{e(adr['npa'])} {e(adr['localite'])}</p>
    </div>
    <div>
      <h2 class="pied__titre">Nous joindre</h2>
      <ul class="pied__liste pied__liste--contact">
        <li><a href="{wa(E['whatsapp']['message_direct'])}" target="_blank" rel="noopener" data-wa-direct>WhatsApp {e(E['whatsapp']['affichage'])}</a></li>
        <li><a href="tel:{E['telephone']['lien']}">Téléphone {e(E['telephone']['affichage'])}</a></li>
        <li><a href="mailto:{E['email']}">{e(E['email'])}</a></li>
      </ul>
    </div>
    <div>
      <h2 class="pied__titre">Prestations</h2>
      <ul class="pied__liste">{prestations}
        <li><a href="{url(C.EFFRACTION['slug'] + '/')}">Après un cambriolage</a></li>
        <li><a href="{url('gerances/')}">Gérances et immeubles</a></li>
      </ul>
    </div>
    <div>
      <h2 class="pied__titre">Région</h2>
      <ul class="pied__liste">
        <li><a href="{url('menuisier-martigny/')}">Menuisier à Martigny</a></li>
        <li><a href="{url('menuisier-sion/')}">Menuisier à Sion</a></li>
        <li><a href="{url('zone-intervention/')}">Zone d'intervention</a></li>
        <li><a href="{url('a-propos/')}">À propos</a></li>
        <li><a href="{url('contact/')}">Contact</a></li>
      </ul>
    </div>
  </div>
  <div class="conteneur pied__bas">
    <p>© {date.today().year} {e(E['raison_sociale'])}</p>
    <ul>
      <li><a href="{url('mentions-legales/')}">Mentions légales</a></li>
      <li><a href="{url('confidentialite/')}">Confidentialité</a></li>
      <li><a href="{url('conditions/')}">Conditions d'utilisation</a></li>
    </ul>
  </div>
</footer>
<div class="flottant" data-flottant>
  <div class="flottant__bulle" role="status" data-bulle hidden>
    <a class="flottant__bulle-lien" href="{wa(E['whatsapp']['message_direct'])}" target="_blank" rel="noopener" data-wa-direct>Une porte qui coince ? Écrivez-nous sur WhatsApp.</a>
    <button class="flottant__fermer" type="button" aria-label="Fermer le message" data-bulle-fermer>{icone('croix', 22)}</button>
  </div>
  <a class="flottant__bouton" href="{wa(E['whatsapp']['message_direct'])}" target="_blank" rel="noopener" aria-label="Écrire sur WhatsApp" data-wa-direct>{icone('whatsapp', 32)}</a>
</div>"""


def page(chemin, title, description, corps, ld=None, actif=None, partage="partage.jpg", indexable=True, classe=""):
    robots = "index, follow" if (PRODUCTION and indexable) else "noindex, nofollow"
    blocs_ld = [ld_entreprise()] + (ld or [])
    scripts_ld = "".join(f'<script type="application/ld+json">{json.dumps(b, ensure_ascii=False)}</script>' for b in blocs_ld)
    verif = f'<meta name="google-site-verification" content="{S["verification_google"]}">' if (PRODUCTION and chemin == "") else ""
    canonique = absolu(chemin)
    doc = f"""<!doctype html>
<html lang="{S['langue']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonique}">
{verif}
<meta name="theme-color" content="#382A85">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_CH">
<meta property="og:site_name" content="Mon Menuisier">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{canonique}">
<meta property="og:image" content="{absolu('assets/img/' + partage)}?v={VERSION}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Mon Menuisier, entretien et réparations en Valais">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{url('favicon.ico')}" sizes="48x48">
<link rel="icon" type="image/png" href="{url('assets/img/icone-512.png')}" sizes="512x512">
<link rel="apple-touch-icon" href="{url('assets/img/apple-touch-icon.png')}">
<link rel="preload" href="{url('assets/fonts/archivo-latin.woff2')}" as="font" type="font/woff2" crossorigin>
<style>@font-face{{font-family:"Archivo";font-style:normal;font-weight:100 900;font-stretch:62% 125%;font-display:swap;src:url("{url('assets/fonts/archivo-latin.woff2')}") format("woff2")}}@font-face{{font-family:"Archivo";font-style:italic;font-weight:100 900;font-stretch:62% 125%;font-display:swap;src:url("{url('assets/fonts/archivo-italic-latin.woff2')}") format("woff2")}}</style>
<link rel="stylesheet" href="{url('styles.css')}?v={VERSION}">
<script src="{url('site.js')}?v={VERSION}" defer></script>
{scripts_ld}
</head>
<body class="{classe}">
{entete(actif)}
<main id="contenu">
{corps}
</main>
{pied()}
</body>
</html>
"""
    cible = DIST / chemin / "index.html" if not chemin.endswith(".html") else DIST / chemin
    cible.parent.mkdir(parents=True, exist_ok=True)
    cible.write_text(doc, encoding="utf-8")
    return chemin


# === Composants ===
def boutons_contact(sujet=None, clair=False):
    cible = url("contact/") + (f"?sujet={sujet}" if sujet else "")
    cls2 = "bouton--clair" if clair else "bouton--indigo"
    return f"""<div class="actions">
  <a class="bouton bouton--orange" href="{cible}">Décrire mon souci</a>
  <a class="bouton {cls2}" href="tel:{E['telephone']['lien']}">{icone('telephone', 24)}<span>{e(E['telephone']['affichage'])}</span></a>
</div>"""


def faq_html(faq, titre="Questions fréquentes"):
    items = "".join(f'<details class="faq__item"><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in faq)
    return f"""<section class="section section--creme">
  <div class="conteneur faq">
    <h2 class="titre-2">{e(titre)}</h2>
    <div class="faq__liste">{items}</div>
  </div>
</section>"""


def etapes_html():
    items = "".join(
        f'<li class="etapes__item"><span class="etapes__numero" aria-hidden="true">{i}</span><h3 class="titre-3">{e(t)}</h3><p>{e(d)}</p></li>'
        for i, (t, d) in enumerate(C.ETAPES, 1))
    return f"""<section class="section section--nuit">
  <div class="conteneur">
    <h2 class="titre-2">Comment ça se passe</h2>
    <ol class="etapes">{items}</ol>
  </div>
</section>"""


def cartes_prestations(exclure=None, titre_niveau="h3"):
    cartes = []
    for p in C.PRESTATIONS:
        if p["slug"] == exclure:
            continue
        cartes.append(f"""<a class="carte" href="{url(p['slug'] + '/')}">
  <div class="carte__image">{photo(p['photo'], '', '(min-width: 1024px) 33vw, (min-width: 640px) 50vw, 100vw')}</div>
  <div class="carte__texte">
    <{titre_niveau} class="carte__nom">{icone(p['icone'], 34)}<span>{e(p['nom'])}</span></{titre_niveau}>
    <p>{e(p['carte'])}</p>
  </div>
</a>""")
    return "".join(cartes)


def outil(sujet_initial=None, titre="Qu'est-ce qui coince ?", niveau="h2"):
    """Mini-formulaire qui compose le message WhatsApp en direct."""
    tuiles = []
    for s in DONNEES["outil"]["sujets"]:
        coche = " checked" if s["cle"] == sujet_initial else ""
        tuiles.append(
            f'<label class="tuile"><input class="tuile__champ" type="radio" name="sujet" value="{s["cle"]}"{coche}>'
            f'<span class="tuile__face">{icone(s["cle"], 44)}<span>{e(s["nom"])}</span></span></label>')
    donnees = json.dumps({"numero": E["whatsapp"]["numero"], "sujets": DONNEES["outil"]["sujets"]}, ensure_ascii=False)
    return f"""<div class="outil" data-outil>
  <div class="outil__route" aria-hidden="true">
    <span class="outil__trait"></span>
    <img class="outil__vehicule" src="{url('assets/img/vehicule-520.webp')}" alt="" width="520" height="245" loading="lazy" data-vehicule>
  </div>
  <form class="outil__form" novalidate data-outil-form>
    <fieldset class="outil__etape">
      <legend><{niveau} class="titre-2 outil__titre">{e(titre)}</{niveau}></legend>
      <div class="outil__tuiles">{''.join(tuiles)}</div>
    </fieldset>
    <fieldset class="outil__etape" data-etape-soucis hidden>
      <legend class="titre-3">Quel est le souci ?</legend>
      <div class="outil__puces" data-soucis></div>
    </fieldset>
    <div class="outil__etape outil__etape--champs">
      <label class="champ"><span class="champ__nom">Votre nom</span>
        <input type="text" name="nom" autocomplete="name" required maxlength="80"></label>
      <label class="champ"><span class="champ__nom">Localité</span>
        <input type="text" name="lieu" autocomplete="address-level2" maxlength="80" placeholder="Martigny, Sion, Fully…"></label>
      <label class="champ champ--large"><span class="champ__nom">Une précision ? <span class="champ__option">Facultatif</span></span>
        <textarea name="precision" rows="2" maxlength="400"></textarea></label>
    </div>
    <div class="outil__envoi">
      <div class="outil__apercu">
        <p class="outil__bulle" data-apercu aria-live="polite">Bonjour, j'ai besoin d'un menuisier.</p>
      </div>
      <a class="bouton bouton--whatsapp bouton--grand" href="{wa(E['whatsapp']['message_direct'])}" target="_blank" rel="noopener" data-envoi>{icone('whatsapp', 28)}<span>Envoyer sur WhatsApp</span></a>
    </div>
  </form>
  <noscript><p class="outil__secours">Écrivez-nous directement : <a href="{wa(E['whatsapp']['message_direct'])}">WhatsApp {e(E['whatsapp']['affichage'])}</a>, <a href="tel:{E['telephone']['lien']}">{e(E['telephone']['affichage'])}</a> ou <a href="mailto:{E['email']}">{e(E['email'])}</a>.</p></noscript>
  <script type="application/json" data-outil-donnees>{donnees}</script>
</div>"""


def bandeau_final(sujet=None, titre="Un souci de menuiserie ? Décrivez-le, on s'en occupe."):
    return f"""<section class="section section--orange final">
  <div class="conteneur final__grille">
    <h2 class="titre-2">{e(titre)}</h2>
    {boutons_contact(sujet)}
  </div>
</section>"""


def hero_interne(h1, accroche, nom_photo, alt, sujet=None):
    return f"""<section class="hero hero--interne">
  <div class="conteneur hero__grille">
    <div class="hero__texte">
      <h1 class="titre-1">{h1}</h1>
      <p class="chapo">{e(accroche)}</p>
      {boutons_contact(sujet)}
    </div>
    <div class="hero__visuel">{photo(nom_photo, alt, '(min-width: 1024px) 46vw, 100vw', prioritaire=True)}</div>
  </div>
</section>"""


# === Pages ===
def accueil():
    atouts = [
        ("30 ans", "d'expérience dans l'entretien et la réparation."),
        ("1 véhicule", "d'intervention entièrement équipé, pour réduire le délai et la durée des travaux."),
        ("1 offre", "détaillée et sans engagement pour chaque demande, dans les plus brefs délais."),
    ]
    atouts_html = "".join(f'<li class="atouts__item"><strong class="atouts__chiffre">{e(c)}</strong><p>{e(t)}</p></li>' for c, t in atouts)
    villes = "".join(f'<li><a class="pastille" href="{url(c)}">{e(n)}</a></li>' for n, c in [
        ("Martigny", "menuisier-martigny/"), ("Sion", "menuisier-sion/"), ("Monthey", "zone-intervention/"), ("Sierre", "zone-intervention/")])
    corps = f"""
<section class="hero hero--accueil">
  <div class="conteneur hero__grille">
    <div class="hero__texte">
      <h1 class="titre-1">Le menuisier des <span class="insecable"><span class="surligne">réparations</span>,</span> de Martigny à Sion.</h1>
      <p class="chapo">Portes, fenêtres, parquets, cuisines, armoires : on règle, on répare, on entretient. Pour les privés et les gérances.</p>
      <div class="actions">
        <a class="bouton bouton--orange" href="#demande">Décrire mon souci</a>
        <a class="bouton bouton--indigo" href="tel:{E['telephone']['lien']}">{icone('telephone', 24)}<span>{e(E['telephone']['affichage'])}</span></a>
      </div>
    </div>
    <div class="hero__visuel hero__visuel--accueil">
      {photo('atelier-tracage', 'Mains d’un menuisier qui trace une pièce de bois au crayon', '(min-width: 1024px) 46vw, 100vw', prioritaire=True)}
      <img class="hero__vehicule" src="{url('assets/img/vehicule-520.webp')}" srcset="{url('assets/img/vehicule-520.webp')} 520w, {url('assets/img/vehicule-1040.webp')} 1040w" sizes="(min-width: 1024px) 30vw, 62vw" alt="Le véhicule d'intervention Mon Menuisier" width="1040" height="489">
    </div>
  </div>
</section>

<section class="section section--creme" id="demande">
  <div class="conteneur">
    {outil()}
  </div>
</section>

<section class="section">
  <div class="conteneur">
    <div class="section__tete">
      <h2 class="titre-2">Les petits travaux, c'est notre métier</h2>
      <a class="lien-fort" href="{url('petits-travaux-menuiserie/')}">Toutes les prestations</a>
    </div>
    <div class="cartes">{cartes_prestations()}
      <a class="carte carte--pleine" href="{url(C.EFFRACTION['slug'] + '/')}">
        <div class="carte__texte">
          <h3 class="carte__nom"><span>Après un cambriolage</span></h3>
          <p>Porte ou fenêtre forcée : on remet en état pour que tout ferme à nouveau.</p>
        </div>
      </a>
    </div>
  </div>
</section>

<section class="section section--nuit">
  <div class="conteneur">
    <h2 class="titre-2">Une petite équipe, les moyens d'une grande</h2>
    <ul class="atouts">{atouts_html}</ul>
  </div>
</section>

<section class="section">
  <div class="conteneur duo">
    <div class="duo__visuel">{photo('martigny-batiaz', 'Le château de la Bâtiaz émergeant de la brume, au-dessus de Martigny')}</div>
    <div class="duo__texte">
      <h2 class="titre-2">Basés à Charrat, on roule de Monthey à Sierre</h2>
      <p class="chapo">Un service de proximité, avec Martigny et Sion au centre.</p>
      <ul class="pastilles">{villes}</ul>
    </div>
  </div>
</section>

<section class="section section--indigo-clair">
  <div class="conteneur duo duo--inverse">
    <div class="duo__texte">
      <h2 class="titre-2">Gérances : un seul numéro pour vos immeubles</h2>
      <p class="chapo">Entretien d'immeubles et réparations de menuiserie, avec une offre détaillée pour chaque demande.</p>
      <a class="bouton bouton--indigo" href="{url('gerances/')}">Voir le service aux gérances</a>
    </div>
    <div class="duo__visuel">{photo('cage-escalier', 'Cage d’escalier lumineuse d’un immeuble d’habitation')}</div>
  </div>
</section>

{faq_html(C.FAQ_ACCUEIL)}
{bandeau_final()}"""
    return page("", "Menuisier à Martigny et Sion : réparations | Mon Menuisier",
                "Mon Menuisier SA, à Charrat : réparation et entretien de portes, fenêtres, parquets, cuisines et armoires. Pour les privés et les gérances, de Monthey à Sierre.",
                corps, ld=[ld_faq(C.FAQ_ACCUEIL)], classe="page-accueil")


def page_prestation(p, est_effraction=False):
    chemin = p["slug"] + "/"
    inter = "".join(f'<li class="liste-forte__item"><h3 class="titre-3">{e(t)}</h3><p>{e(d)}</p></li>' for t, d in p["interventions"])
    autres = cartes_prestations(exclure=p["slug"])
    lien_effraction = "" if est_effraction or p["slug"] not in ("reparation-portes", "reparation-fenetres") else (
        f'<p class="note">Porte ou fenêtre forcée ? Voir <a href="{url(C.EFFRACTION["slug"] + "/")}">notre page après un cambriolage</a>.</p>')
    corps = f"""
{hero_interne(e(p['h1']), p['accroche'], p['photo'], p['alt'], p.get('sujet'))}
<section class="section">
  <div class="conteneur duo duo--haut">
    <div class="duo__texte">
      <h2 class="titre-2">Ce que nous faisons</h2>
      <ul class="liste-forte">{inter}</ul>
      {lien_effraction}
    </div>
    <div class="duo__visuel duo__visuel--haut">{photo(p['photo2'], p['alt2'])}</div>
  </div>
</section>
{etapes_html()}
<section class="section section--creme" id="demande">
  <div class="conteneur">{outil(p.get('sujet'), 'Décrivez votre souci en trois touches')}</div>
</section>
{faq_html(p['faq'])}
<section class="section">
  <div class="conteneur">
    <div class="section__tete"><h2 class="titre-2">Nos autres réparations</h2></div>
    <div class="cartes cartes--4">{autres}</div>
    <p class="note">Nous intervenons à <a href="{url('menuisier-martigny/')}">Martigny</a>, à <a href="{url('menuisier-sion/')}">Sion</a> et dans toute notre <a href="{url('zone-intervention/')}">zone d'intervention</a>.</p>
  </div>
</section>
{bandeau_final(p.get('sujet'))}"""
    return page(chemin, p["title"], p["description"], corps,
                ld=[ld_service(p["h1"], p["description"], chemin), ld_faq(p["faq"]), ld_fil(p["h1"], chemin)], actif="petits-travaux-menuiserie/")


def page_hub():
    chemin = "petits-travaux-menuiserie/"
    corps = f"""
{hero_interne('Petits travaux de menuiserie : on <span class="surligne">répare</span> avant de remplacer', "Entretien et réparations, c'est écrit sur notre logo. Voici ce que nous faisons tous les jours en Valais.", 'perceuse', 'Mains qui vissent un montant en bois avec une visseuse sans fil')}
<section class="section">
  <div class="conteneur">
    <div class="section__tete"><h2 class="titre-2">Nos prestations</h2></div>
    <div class="cartes">{cartes_prestations()}
      <a class="carte carte--pleine" href="{url(C.EFFRACTION['slug'] + '/')}">
        <div class="carte__texte"><h3 class="carte__nom"><span>Après un cambriolage</span></h3><p>Porte ou fenêtre forcée : on remet en état pour que tout ferme à nouveau.</p></div>
      </a>
    </div>
  </div>
</section>
{etapes_html()}
<section class="section section--creme" id="demande"><div class="conteneur">{outil(None, 'Votre souci n’est pas dans la liste ? Dites-le-nous')}</div></section>
{faq_html(C.FAQ_ACCUEIL)}
{bandeau_final()}"""
    return page(chemin, "Petits travaux de menuiserie en Valais | Mon Menuisier",
                "Entretien et petites réparations de menuiserie en Valais : portes, fenêtres, parquets, cuisines, armoires. Mon Menuisier SA, à Charrat, de Monthey à Sierre.",
                corps, ld=[ld_faq(C.FAQ_ACCUEIL), ld_fil("Petits travaux de menuiserie", chemin)], actif=chemin)


def page_gerances():
    g = C.GERANCES
    chemin = g["slug"] + "/"
    atouts = "".join(f'<li class="liste-forte__item"><h3 class="titre-3">{e(t)}</h3><p>{e(d)}</p></li>' for t, d in g["atouts"])
    cas = "".join(f'<li class="etapes__item"><h3 class="titre-3">{e(t)}</h3><p>{e(d)}</p></li>' for t, d in g["cas"])
    corps = f"""
{hero_interne(e(g['h1']), g['accroche'], g['photo'], g['alt'])}
<section class="section">
  <div class="conteneur duo duo--haut">
    <div class="duo__texte">
      <h2 class="titre-2">Pourquoi les gérances nous appellent</h2>
      <ul class="liste-forte">{atouts}</ul>
    </div>
    <div class="duo__visuel duo__visuel--haut">{photo('porte-pose', 'Mains qui ajustent une porte intérieure blanche dans son cadre')}</div>
  </div>
</section>
<section class="section section--nuit">
  <div class="conteneur">
    <h2 class="titre-2">Les demandes les plus courantes</h2>
    <ul class="etapes etapes--sans-numero">{cas}</ul>
  </div>
</section>
<section class="section">
  <div class="conteneur">
    <div class="section__tete"><h2 class="titre-2">Tout ce que nous réparons</h2></div>
    <div class="cartes">{cartes_prestations()}</div>
  </div>
</section>
{bandeau_final(None, 'Un immeuble à entretenir ? Parlons-en.')}"""
    return page(chemin, g["title"], g["description"], corps,
                ld=[ld_service("Entretien d'immeubles pour gérances", g["description"], chemin), ld_fil("Gérances", chemin)], actif=chemin)


def page_ville(v):
    chemin = v["slug"] + "/"
    texte = "".join(f"<p>{e(t)}</p>" for t in v["texte"])
    localites = "".join(f'<li class="pastille pastille--fixe">{e(l)}</li>' for l in v["localites"])
    corps = f"""
{hero_interne(e(v['h1']), v['accroche'], v['photo'], v['alt'])}
<section class="section">
  <div class="conteneur duo duo--haut">
    <div class="duo__texte">
      <h2 class="titre-2">Réparations et entretien à {e(v['nom'])}</h2>
      <div class="prose">{texte}</div>
    </div>
    <div class="duo__texte">
      <h2 class="titre-2">{e(v['nom'])} et alentours</h2>
      <ul class="pastilles">{localites}</ul>
      <p class="note">Votre localité n'est pas dans la liste ? <a href="{url('contact/')}">Demandez-nous</a>, nous nous déplaçons de Monthey à Sierre.</p>
    </div>
  </div>
</section>
<section class="section section--creme">
  <div class="conteneur">
    <div class="section__tete"><h2 class="titre-2">Ce que nous réparons à {e(v['nom'])}</h2></div>
    <div class="cartes">{cartes_prestations()}</div>
  </div>
</section>
{etapes_html()}
<section class="section section--creme" id="demande"><div class="conteneur">{outil(None, 'Décrivez votre souci en trois touches')}</div></section>
{bandeau_final()}"""
    return page(chemin, v["title"], v["description"], corps,
                ld=[ld_service(f"Menuisier à {v['nom']}", v["description"], chemin), ld_fil(f"Menuisier à {v['nom']}", chemin)], actif="zone-intervention/")


def page_zone():
    z = C.ZONE
    chemin = z["slug"] + "/"
    secteurs = []
    for nom, lien, localites in z["secteurs"]:
        titre = f'<a href="{url(lien + "/")}">{e(nom)}</a>' if lien else e(nom)
        liste = "".join(f'<li class="pastille pastille--fixe">{e(l)}</li>' for l in localites)
        secteurs.append(f'<div class="secteur"><h2 class="titre-2">{titre}</h2><ul class="pastilles">{liste}</ul></div>')
    corps = f"""
{hero_interne(e(z['h1']), z['accroche'], z['photo'], z['alt'])}
<section class="section">
  <div class="conteneur secteurs">{''.join(secteurs)}</div>
  <div class="conteneur"><p class="note">Vous habitez ailleurs en Valais ? <a href="{url('contact/')}">Écrivez-nous</a>, nous vous répondons franchement.</p></div>
</section>
{etapes_html()}
{bandeau_final()}"""
    return page(chemin, z["title"], z["description"], corps, ld=[ld_fil("Zone d'intervention", chemin)], actif=chemin)


def page_apropos():
    chemin = "a-propos/"
    corps = f"""
{hero_interne('Mon Menuisier, c’est <span class="surligne">qui</span> ?', "Une petite société valaisanne spécialisée dans l'entretien d'immeubles et les réparations de menuiserie, pour les privés comme pour les gérances.", 'etabli', 'Établi de menuisier avec ses outils, dans la lumière de l’atelier')}
<section class="section">
  <div class="conteneur duo duo--haut">
    <div class="duo__texte">
      <h2 class="titre-2">Plus de 30 ans de métier</h2>
      <div class="prose">
        <p>Mon Menuisier SA met plus de 30 ans d'expérience à votre service pour tous vos travaux d'entretien et de réparation de menuiserie.</p>
        <p>Installés à Charrat, nous profitons des ressources d'une grande entreprise de charpente-menuiserie : des machines de pointe, des délais de livraison rapides et du personnel qualifié. Nous gardons les avantages d'une petite société, flexible et proche de vous.</p>
        <p>Notre véhicule d'intervention entièrement équipé nous permet de réduire au maximum le délai et la durée des travaux.</p>
        <p>Pour chaque demande, nous établissons une offre détaillée, sans engagement, dans les plus brefs délais.</p>
      </div>
    </div>
    <div class="duo__visuel duo__visuel--vehicule">
      <img src="{url('assets/img/vehicule-1040.webp')}" alt="Le véhicule d'intervention Mon Menuisier aux couleurs de l'entreprise" width="1040" height="489" loading="lazy">
    </div>
  </div>
</section>
{etapes_html()}
<section class="section">
  <div class="conteneur">
    <div class="section__tete"><h2 class="titre-2">Ce que nous réparons</h2></div>
    <div class="cartes">{cartes_prestations()}</div>
  </div>
</section>
{bandeau_final()}"""
    return page(chemin, "À propos de Mon Menuisier SA, à Charrat | Mon Menuisier",
                "Mon Menuisier SA, à Charrat : plus de 30 ans d'expérience dans l'entretien et la réparation de menuiserie en Valais, avec un véhicule d'intervention équipé.",
                corps, ld=[ld_fil("À propos", chemin)], actif=chemin)


def page_contact():
    chemin = "contact/"
    adr = E["adresse"]
    corps = f"""
<section class="section section--creme section--premiere" id="demande">
  <div class="conteneur">
    {outil(None, 'Décrivez votre souci, on s’en occupe', 'h1')}
  </div>
</section>
<section class="section">
  <div class="conteneur coordonnees">
    <h2 class="titre-2">Ou directement</h2>
    <ul class="coordonnees__liste">
      <li><a class="coordonnee" href="{wa(E['whatsapp']['message_direct'])}" target="_blank" rel="noopener" data-wa-direct>{icone('whatsapp', 34)}<span><strong>WhatsApp</strong>{e(E['whatsapp']['affichage'])}</span></a></li>
      <li><a class="coordonnee" href="tel:{E['telephone']['lien']}">{icone('telephone', 34)}<span><strong>Téléphone</strong>{e(E['telephone']['affichage'])}</span></a></li>
      <li><a class="coordonnee" href="mailto:{E['email']}">{icone('mail', 34)}<span><strong>E-mail</strong>{e(E['email'])}</span></a></li>
      <li><div class="coordonnee">{icone('lieu', 34)}<span><strong>{e(E['raison_sociale'])}</strong>{e(adr['rue'])}, {e(adr['npa'])} {e(adr['localite'])}</span></div></li>
    </ul>
  </div>
</section>"""
    return page(chemin, "Contact et demande d'offre | Mon Menuisier, Charrat",
                "Décrivez votre souci de menuiserie en trois touches et envoyez-le par WhatsApp. Mon Menuisier SA, Route du Brésil 6, 1906 Charrat.",
                corps, ld=[ld_fil("Contact", chemin)], actif=chemin)


def page_texte(chemin, title, description, h1, blocs, indexable=True):
    contenu = ""
    for titre, paragraphes in blocs:
        contenu += (f'<h2 class="titre-3">{e(titre)}</h2>' if titre else "") + "".join(f"<p>{p}</p>" for p in paragraphes)
    corps = f"""<section class="section section--premiere"><div class="conteneur legal"><h1 class="titre-1 titre-1--petit">{e(h1)}</h1><div class="prose">{contenu}</div></div></section>"""
    return page(chemin, title, description, corps, indexable=indexable)


def pages_legales():
    adr = E["adresse"]
    ident = f"{e(E['raison_sociale'])}, {e(adr['rue'])}, {e(adr['npa'])} {e(adr['localite'])}, Suisse"
    mail = f'<a href="mailto:{E["email"]}">{E["email"]}</a>'
    faits = []
    faits.append(page_texte("mentions-legales/", "Mentions légales | Mon Menuisier", "Mentions légales du site de Mon Menuisier SA, Route du Brésil 6, 1906 Charrat : éditeur, contenu et hébergement.", "Mentions légales", [
        ("Éditeur du site", [ident, f"Téléphone : {e(E['telephone']['affichage'])}. E-mail : {mail}."]),
        ("Contenu", ["Les informations de ce site sont données à titre indicatif. Chaque intervention fait l'objet d'une offre détaillée.",
                     "Les photographies servent à illustrer les prestations. Photos : Unsplash."]),
        ("Hébergement", ["Le site est composé de pages statiques, sans base de données ni compte client."]),
    ]))
    faits.append(page_texte("confidentialite/", "Confidentialité | Mon Menuisier", "Comment le site de Mon Menuisier SA traite vos données : pas de cookies publicitaires, pas de formulaire stocké.", "Confidentialité", [
        ("En bref", ["Ce site ne dépose aucun cookie publicitaire et n'utilise aucun outil de mesure d'audience. Il ne contient pas de compte client."]),
        ("Le formulaire WhatsApp", ["Le formulaire de demande compose un message dans votre navigateur. Rien n'est envoyé ni enregistré par le site. Lorsque vous appuyez sur « Envoyer sur WhatsApp », le message s'ouvre dans WhatsApp et c'est vous qui choisissez de l'envoyer. WhatsApp est un service de Meta, soumis à ses propres conditions.",
                                    "Pour ne pas afficher deux fois la même invitation, le site retient dans votre navigateur, le temps de la visite, que vous avez fermé la bulle WhatsApp."]),
        ("Hébergement", ["Comme tout hébergeur, celui du site peut enregistrer des données techniques de connexion, par exemple l'adresse IP, pour assurer la sécurité et le bon fonctionnement du service."]),
        ("Vos demandes", [f"Les messages, appels et e-mails que vous nous adressez servent uniquement à traiter votre demande. Pour toute question ou pour faire valoir vos droits : {mail}.", f"Responsable : {ident}."]),
    ]))
    faits.append(page_texte("conditions/", "Conditions d'utilisation | Mon Menuisier", "Conditions d'utilisation du site de Mon Menuisier SA, à Charrat : objet du site, offres et prix, contenus, droit applicable.", "Conditions d'utilisation", [
        ("Objet", ["Ce site présente les prestations de Mon Menuisier SA et permet de prendre contact. Sa consultation est libre et gratuite."]),
        ("Offres et prix", ["Le site ne constitue pas une offre ferme. Les travaux sont réalisés sur la base d'une offre détaillée, établie sans engagement pour chaque demande."]),
        ("Contenus", ["Les textes, le logo et les éléments graphiques appartiennent à Mon Menuisier SA ou à leurs auteurs respectifs. Toute reprise nécessite un accord préalable."]),
        ("Droit applicable", ["Le droit suisse est applicable."]),
    ]))
    return faits


def page_404():
    corps = f"""<section class="section section--premiere"><div class="conteneur legal">
<h1 class="titre-1">Cette page a pris la porte.</h1>
<p class="chapo">Elle n'existe pas ou a changé d'adresse. Le reste du site fonctionne très bien.</p>
<div class="actions"><a class="bouton bouton--orange" href="{url()}">Retour à l'accueil</a><a class="bouton bouton--indigo" href="{url('contact/')}">Nous écrire</a></div>
</div></section>"""
    return page("404.html", "Page introuvable | Mon Menuisier", "Cette page n'existe pas.", corps, indexable=False)


def redirections_anciennes():
    """Anciennes adresses du site Wix : page relais vers la nouvelle adresse."""
    for ancienne, nouvelle in {
        "mentions-légales": "mentions-legales/",
        "politique-de-confidentialité": "confidentialite/",
        "conditions-d-utilisation": "conditions/",
        "politique-en-matière-de-cookies": "confidentialite/",
    }.items():
        cible = DIST / ancienne / "index.html"
        cible.parent.mkdir(parents=True, exist_ok=True)
        cible.write_text(f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Page déplacée</title><meta name="robots" content="noindex"><link rel="canonical" href="{absolu(nouvelle)}"><meta http-equiv="refresh" content="0; url={url(nouvelle)}"></head><body><p><a href="{url(nouvelle)}">Cette page a été déplacée.</a></p></body></html>', encoding="utf-8")


def construire():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(RACINE / "src" / "assets", DIST / "assets")
    (DIST / "assets" / "img" / "manifeste.json").unlink()
    shutil.copy(RACINE / "src" / "styles.css", DIST / "styles.css")
    shutil.copy(RACINE / "src" / "site.js", DIST / "site.js")
    shutil.copy(RACINE / "src" / "assets" / "img" / "favicon.ico", DIST / "favicon.ico")

    indexables = [accueil(), page_hub()]
    indexables += [page_prestation(p) for p in C.PRESTATIONS]
    indexables.append(page_prestation(C.EFFRACTION, est_effraction=True))
    indexables.append(page_gerances())
    indexables += [page_ville(v) for v in C.VILLES]
    indexables += [page_zone(), page_apropos(), page_contact()]
    indexables += pages_legales()
    page_404()
    redirections_anciennes()

    # Plan du site et robots : uniquement utiles sur le domaine final.
    jour = date.today().isoformat()
    urls = "".join(f"<url><loc>{S['origine_production']}/{c}</loc><lastmod>{jour}</lastmod></url>" for c in indexables)
    (DIST / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>', encoding="utf-8")
    if PRODUCTION:
        (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {S['origine_production']}/sitemap.xml\n", encoding="utf-8")
        (DIST / "CNAME").write_text("www.mon-menuisier.ch\n", encoding="utf-8")
    else:
        (DIST / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
    (DIST / ".nojekyll").write_text("")
    print(f"{len(indexables)} pages + 404, mode {MODE}, base {BASE}, origine {ORIGINE}")


if __name__ == "__main__":
    construire()

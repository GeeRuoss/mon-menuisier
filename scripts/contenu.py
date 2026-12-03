"""Textes des pages. Les faits viennent du site actuel de Mon Menuisier SA (relevé du 3 décembre 2026).

Les réponses des FAQ et les listes de localités sont à faire valider par le client : voir docs/etat-du-site.md.
"""

# === Prestations ===
PRESTATIONS = [
    {
        "slug": "reparation-portes",
        "sujet": "porte",
        "icone": "porte",
        "nom": "Portes",
        "carte": "Réglage, serrures, verrous, joints, clés.",
        "title": "Réparation de porte à Martigny et Sion | Mon Menuisier",
        "description": "Porte qui frotte, serrure à changer, verrou, judas, joint ou clé manquante : Mon Menuisier règle et répare vos portes de Monthey à Sierre. Offre sans engagement.",
        "h1": "Réparation et réglage de portes",
        "accroche": "Une porte qui frotte, une serrure fatiguée, une clé perdue : on vient, on règle, on répare.",
        "photo": "porte-poignee",
        "alt": "Poignée et cylindre de serrure sur une porte d'entrée",
        "photo2": "porte-pose",
        "alt2": "Mains qui ajustent une porte intérieure blanche dans son cadre",
        "interventions": [
            ("Réglage, graissage et rabotage", "Votre porte frotte, grince ou ne ferme plus correctement. Nous la réglons, la graissons et la rabotons si c'est nécessaire."),
            ("Serrure, verrou et judas", "Changement de serrure, pose d'un verrou ou d'un judas sur votre porte."),
            ("Joints", "Remplacement des joints usés pour retrouver une porte qui ferme bien."),
            ("Clé manquante", "Fourniture de la clé qui manque sur vos portes intérieures."),
            ("Après un cambriolage", "Remise en état de la porte forcée ou endommagée."),
        ],
        "faq": [
            ("Ma porte frotte au sol. Faut-il la remplacer ?", "Le plus souvent, non. Un réglage ou un rabotage suffit dans bien des cas. Nous regardons sur place et nous vous disons ce qui est vraiment nécessaire."),
            ("Peut-on changer une serrure sans changer la porte ?", "Oui. Le changement de serrure, la pose d'un verrou ou d'un judas font partie de nos interventions courantes."),
            ("Il me manque la clé d'une porte intérieure. Que faire ?", "Écrivez-nous avec une photo de la serrure. Nous fournissons les clés manquantes des portes intérieures."),
        ],
    },
    {
        "slug": "reparation-fenetres",
        "sujet": "fenetre",
        "icone": "fenetre",
        "nom": "Fenêtres",
        "carte": "Réglage, graissage, joints, gâches.",
        "title": "Réglage et réparation de fenêtre en Valais | Mon Menuisier",
        "description": "Fenêtre qui ferme mal, courant d'air, gâche cassée : Mon Menuisier règle, graisse et répare vos fenêtres à Martigny, Sion, Monthey et Sierre.",
        "h1": "Réglage et réparation de fenêtres",
        "accroche": "Une fenêtre qui ferme mal ou qui laisse passer l'air, cela se règle et cela se répare.",
        "photo": "fenetre-reparation",
        "alt": "Outils posés sur le cadre d'une fenêtre en bois en cours de réparation",
        "photo2": "fenetre-bois",
        "alt2": "Fenêtre en bois à deux vantaux dans une pièce chaleureuse",
        "interventions": [
            ("Réglage et graissage", "Fenêtre dure à manœuvrer, qui frotte ou qui ferme mal : nous la réglons et nous la graissons."),
            ("Changement de joints", "Des joints usés laissent passer l'air. Nous les remplaçons."),
            ("Gâches usées ou cassées", "Remplacement des gâches fatiguées par le temps ou cassées lors d'une effraction."),
        ],
        "faq": [
            ("Ma fenêtre laisse passer l'air. Faut-il la changer ?", "Pas forcément. Un joint usé ou un mauvais réglage en est souvent la cause, et ce sont deux interventions que nous faisons régulièrement."),
            ("Intervenez-vous après une effraction ?", "Oui. Nous remplaçons les gâches cassées et nous remettons la fenêtre en état de fermer."),
            ("Faut-il envoyer une photo ?", "C'est une bonne idée. Une photo de la fenêtre et de sa poignée nous aide à préparer la bonne pièce avant de venir."),
        ],
    },
    {
        "slug": "parquets",
        "sujet": "parquet",
        "icone": "parquet",
        "nom": "Parquets",
        "carte": "Réparation, parquet flottant, plinthes.",
        "title": "Réparation et pose de parquet à Martigny | Mon Menuisier",
        "description": "Réparation de vieux parquets, pose de parquet flottant et de plinthes en Valais. Mon Menuisier se déplace de Monthey à Sierre. Offre détaillée sans engagement.",
        "h1": "Réparation et pose de parquet",
        "accroche": "Un vieux parquet se répare. Un nouveau se pose proprement, plinthes comprises.",
        "photo": "parquet-chevrons",
        "alt": "Parquet en bois posé en chevrons",
        "photo2": "parquet-pose",
        "alt2": "Artisan à genoux qui pose un revêtement de sol dans une pièce",
        "interventions": [
            ("Réparation de vieux parquets", "Lames abîmées ou parquet fatigué : nous réparons ce qui peut l'être."),
            ("Pose de parquet flottant", "Fourniture et pose d'un nouveau parquet flottant."),
            ("Pose de plinthes", "Des plinthes posées avec soin, pour une finition nette."),
        ],
        "faq": [
            ("Peut-on réparer seulement une partie du parquet ?", "Oui, la réparation de vieux parquets fait partie de nos travaux. Envoyez-nous une photo de la zone abîmée, nous vous disons ce qui est possible."),
            ("Posez-vous aussi les plinthes ?", "Oui, avec un nouveau parquet ou séparément."),
        ],
    },
    {
        "slug": "cuisines",
        "sujet": "cuisine",
        "icone": "cuisine",
        "nom": "Cuisines",
        "carte": "Portes, tiroirs, caissons, socles, appareils.",
        "title": "Réparation de cuisine en Valais | Mon Menuisier",
        "description": "Porte de placard déréglée, tiroir qui coince, caisson gonflé après un dégât d'eau, socle à remplacer : Mon Menuisier répare votre cuisine en Valais.",
        "h1": "Réparation de cuisines",
        "accroche": "Une cuisine s'use là où on s'en sert. On répare ce qui coince, sans tout refaire.",
        "photo": "cuisine-tiroir",
        "alt": "Main qui ouvre un tiroir en bois dans une cuisine moderne",
        "photo2": "cuisine-sombre",
        "alt2": "Cuisine sombre avec un placard et un tiroir ouverts",
        "interventions": [
            ("Portes et tiroirs", "Réglage et graissage des portes de placards et des tiroirs."),
            ("Charnières et coulisses", "Changement des charnières et des coulisses de tiroirs usées par le temps."),
            ("Caissons après un dégât d'eau", "Fabrication sur mesure des caissons de cuisine qui ont pris l'eau."),
            ("Socles", "Pose d'un nouveau socle après une inondation."),
            ("Électroménager", "Réparation de vos appareils électroménagers."),
        ],
        "faq": [
            ("Un caisson a gonflé après une fuite. Faut-il refaire toute la cuisine ?", "Non. Nous refaisons sur mesure le caisson qui a pris l'eau et nous posons un nouveau socle si c'est nécessaire."),
            ("Mes tiroirs ne coulissent plus bien. Est-ce réparable ?", "Oui. Un réglage suffit parfois. Sinon, nous changeons les coulisses ou les charnières usées."),
        ],
    },
    {
        "slug": "armoires-placards",
        "sujet": "armoire",
        "icone": "armoire",
        "nom": "Armoires",
        "carte": "Charnières, serrures, clés, portes à refaire.",
        "title": "Réparation d'armoires et de placards en Valais | Mon Menuisier",
        "description": "Porte d'armoire déréglée, charnière ou serrure à changer, clé manquante, porte abîmée à refaire : Mon Menuisier répare vos armoires et placards en Valais.",
        "h1": "Armoires et placards",
        "accroche": "Une porte qui pend, une serrure sans clé : vos armoires retrouvent leur aplomb.",
        "photo": "placard-reglage",
        "alt": "Main qui règle une ferrure de placard avec un tournevis",
        "photo2": "armoire-integree",
        "alt2": "Armoire intégrée aux portes claires dans une entrée",
        "interventions": [
            ("Charnières et serrures", "Réglage et graissage des charnières et des serrures."),
            ("Clé manquante", "Fourniture de la clé qui manque."),
            ("Portes abîmées", "Fabrication d'une nouvelle porte pour remplacer celle qui est abîmée."),
        ],
        "faq": [
            ("La porte de mon armoire ne ferme plus droit. Est-ce réparable ?", "Oui. Dans la plupart des cas, un réglage des charnières remet la porte d'aplomb."),
            ("Une porte est trop abîmée pour être réparée. Que proposez-vous ?", "Nous fabriquons une nouvelle porte pour la remplacer."),
        ],
    },
]

EFFRACTION = {
    "slug": "depannage-apres-effraction",
    "sujet": "porte",
    "title": "Porte ou fenêtre forcée : réparation en Valais | Mon Menuisier",
    "description": "Après un cambriolage, Mon Menuisier répare les portes et les fenêtres forcées : serrure, verrou, gâches. Martigny, Sion, Monthey, Sierre.",
    "h1": "Après un cambriolage, on remet en état",
    "accroche": "Porte forcée, gâche arrachée, serrure hors d'usage : nous réparons pour que tout ferme à nouveau.",
    "photo": "serrure-cle",
    "alt": "Clé engagée dans le cylindre d'une serrure",
    "photo2": "porte-lumiere",
    "alt2": "Porte entrouverte avec ses clés dans un rayon de lumière",
    "interventions": [
        ("Portes forcées", "Réparation de la porte endommagée lors du cambriolage."),
        ("Serrures et verrous", "Changement de serrure et pose d'un verrou."),
        ("Fenêtres", "Remplacement des gâches cassées et des joints abîmés."),
    ],
    "faq": [
        ("Que faire en premier ?", "Prévenez la police au 117 et votre assurance, prenez des photos, puis contactez-nous pour la remise en état."),
        ("Pouvez-vous passer rapidement ?", "Appelez-nous ou écrivez-nous sur WhatsApp. Nous vous disons tout de suite quand nous pouvons venir."),
        ("Établissez-vous une offre pour l'assurance ?", "Oui. Vous recevez une offre détaillée, sans engagement, que vous pouvez transmettre à votre assurance."),
    ],
}

GERANCES = {
    "slug": "gerances",
    "title": "Menuisier pour gérances et immeubles en Valais | Mon Menuisier",
    "description": "Entretien d'immeubles et réparations de menuiserie pour les gérances du Valais : portes, fenêtres, cuisines, parquets. Offre détaillée, véhicule équipé.",
    "h1": "Le menuisier de vos immeubles",
    "accroche": "Entretien d'immeubles et réparations de menuiserie, pour les gérances comme pour les privés.",
    "photo": "cage-escalier",
    "alt": "Cage d'escalier lumineuse d'un immeuble d'habitation",
    "atouts": [
        ("Une offre détaillée, vite", "Chaque demande reçoit une offre détaillée, sans engagement, dans les plus brefs délais."),
        ("Un véhicule entièrement équipé", "Notre véhicule d'intervention permet de réduire au maximum le délai et la durée des travaux."),
        ("Les moyens d'une grande entreprise", "Nous profitons des ressources d'une grande entreprise de charpente-menuiserie : machines de pointe, livraisons rapides, personnel qualifié."),
        ("La souplesse d'une petite équipe", "Une société flexible et proche de vous, avec plus de 30 ans d'expérience."),
    ],
    "cas": [
        ("Entre deux locataires", "Portes à régler, serrures à changer, clés manquantes, placards et tiroirs à remettre d'aplomb."),
        ("Après un dégât d'eau", "Caissons de cuisine refaits sur mesure, socles remplacés, parquet réparé."),
        ("Après une effraction", "Porte ou fenêtre forcée remise en état, serrure changée."),
    ],
}

# === Régions ===
VILLES = [
    {
        "slug": "menuisier-martigny",
        "nom": "Martigny",
        "title": "Menuisier à Martigny : réparations et entretien | Mon Menuisier",
        "description": "Mon Menuisier SA est installé à Charrat, sur la commune de Martigny. Réparation de portes, fenêtres, parquets, cuisines et armoires, pour privés et gérances.",
        "h1": "Votre menuisier à Martigny",
        "accroche": "Nous sommes installés à Charrat, sur la commune de Martigny. Autant dire que nous sommes chez vous en un rien de temps.",
        "photo": "martigny-pont",
        "alt": "Le pont couvert en bois de la Bâtiaz sur la Dranse, à Martigny",
        "texte": [
            "Depuis 2021, Charrat fait partie de la commune de Martigny. Notre véhicule d'intervention part de la route du Brésil et rejoint le centre de Martigny en une dizaine de minutes.",
            "Nous intervenons chez les privés comme pour les gérances : une porte qui frotte, une fenêtre qui ferme mal, un parquet abîmé, un caisson de cuisine qui a pris l'eau.",
        ],
        "localites": ["Martigny", "Charrat", "Martigny-Combe", "Fully", "Saxon", "Saillon", "Leytron", "Riddes", "Vernayaz", "Bovernier"],
    },
    {
        "slug": "menuisier-sion",
        "nom": "Sion",
        "title": "Menuisier à Sion : réparations et entretien | Mon Menuisier",
        "description": "Mon Menuisier se déplace à Sion et dans le Valais central pour régler et réparer portes, fenêtres, parquets, cuisines et armoires. Offre sans engagement.",
        "h1": "Votre menuisier à Sion",
        "accroche": "De Charrat, nous rejoignons Sion par l'autoroute en une vingtaine de minutes, avec tout le matériel à bord.",
        "photo": "sion-rue",
        "alt": "Rue de la vieille ville de Sion par beau temps",
        "texte": [
            "Sion fait partie de notre zone d'intervention habituelle, comme Martigny, Monthey et Sierre. Notre véhicule est entièrement équipé pour limiter les allers-retours et la durée des travaux.",
            "Privés, propriétaires ou gérances : décrivez-nous le souci, nous vous envoyons une offre détaillée, sans engagement.",
        ],
        "localites": ["Sion", "Conthey", "Vétroz", "Ardon", "Chamoson", "Savièse", "Saint-Léonard", "Bramois", "Uvrier"],
    },
]

ZONE = {
    "slug": "zone-intervention",
    "title": "Zone d'intervention : de Monthey à Sierre | Mon Menuisier",
    "description": "Mon Menuisier SA, basé à Charrat, se déplace à Martigny, Sion, Monthey, Sierre et dans les localités voisines pour vos réparations de menuiserie.",
    "h1": "De Monthey à Sierre, on se déplace",
    "accroche": "Notre atelier est à Charrat, au cœur de la plaine du Rhône. Un service de proximité sur Martigny, Monthey, Sion et Sierre.",
    "photo": "valais-vignes",
    "alt": "Vignes en terrasses et sommet enneigé en Valais",
    "secteurs": [
        ("Martigny", "menuisier-martigny", ["Charrat", "Fully", "Saxon", "Saillon", "Leytron", "Riddes", "Martigny-Combe", "Vernayaz", "Bovernier"]),
        ("Sion", "menuisier-sion", ["Conthey", "Vétroz", "Ardon", "Chamoson", "Savièse", "Saint-Léonard"]),
        ("Monthey", None, ["Collombey-Muraz", "Massongex", "Saint-Maurice", "Evionnaz"]),
        ("Sierre", None, ["Chippis", "Chalais", "Grône", "Granges"]),
    ],
}

FAQ_ACCUEIL = [
    ("Vous déplacez-vous pour un petit travail ?", "Oui, c'est même notre métier : l'entretien et les réparations. Une porte qui frotte, une fenêtre qui ferme mal, un tiroir qui ne coulisse plus."),
    ("Où intervenez-vous ?", "Dans tout le Bas-Valais. Nous sommes basés à Charrat. Vous habitez un peu plus loin ? Demandez-nous."),
    ("Combien coûte une intervention ?", "Chaque demande reçoit une offre détaillée, sans engagement, établie dans les plus brefs délais."),
    ("Travaillez-vous pour les gérances ?", "Oui. Nous assurons l'entretien d'immeubles et les réparations de menuiserie pour les gérances comme pour les privés."),
    ("Comment vous joindre le plus vite ?", "Par WhatsApp avec une photo du problème, par téléphone ou par e-mail."),
]

ETAPES = [
    ("Vous décrivez le souci", "Par WhatsApp, par téléphone ou par e-mail. Une photo nous aide beaucoup."),
    ("Vous recevez une offre", "Détaillée, sans engagement, dans les plus brefs délais."),
    ("Nous venons réparer", "Avec notre véhicule d'intervention entièrement équipé."),
]

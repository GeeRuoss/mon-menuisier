// === Mon Menuisier : interactions du site ===
(function () {
  "use strict";
  document.documentElement.classList.add("js");

  // === Menu mobile ===
  var burger = document.querySelector("[data-burger]");
  var menu = document.querySelector("[data-menu]");
  var entete = document.querySelector("[data-entete]");
  var flottant = document.querySelector("[data-flottant]");
  var champActif = false;

  function menuOuvert() { return !!(menu && menu.classList.contains("est-ouvert")); }

  function basculerMenu(ouvrir) {
    if (!menu || !burger) return;
    menu.classList.toggle("est-ouvert", ouvrir);
    document.body.classList.toggle("menu-ouvert", ouvrir);
    burger.setAttribute("aria-expanded", ouvrir ? "true" : "false");
    var texte = burger.querySelector("[data-burger-texte]");
    if (texte) texte.textContent = ouvrir ? "Fermer" : "Menu";
    majFlottant();
  }

  if (burger && menu) {
    burger.addEventListener("click", function () { basculerMenu(!menuOuvert()); });
    menu.addEventListener("click", function (ev) { if (ev.target.closest("a")) basculerMenu(false); });
    window.matchMedia("(min-width: 1100px)").addEventListener("change", function () { basculerMenu(false); });
  }

  document.addEventListener("keydown", function (ev) {
    if (ev.key !== "Escape") return;
    if (menuOuvert()) { basculerMenu(false); burger.focus(); return; }
    fermerBulle();
  });

  // === Ombre de l'en-tête au défilement ===
  if (entete) {
    var majEntete = function () { entete.classList.toggle("est-defile", window.scrollY > 8); };
    window.addEventListener("scroll", majEntete, { passive: true });
    majEntete();
  }

  // === Apparition douce des blocs ===
  var blocs = document.querySelectorAll(".section .titre-2, .cartes > *, .atouts__item, .etapes__item, .duo__visuel, .liste-forte__item");
  if ("IntersectionObserver" in window && blocs.length) {
    var observateur = new IntersectionObserver(function (entrees) {
      entrees.forEach(function (entree) {
        if (entree.isIntersecting) { entree.target.classList.add("est-visible"); observateur.unobserve(entree.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    blocs.forEach(function (bloc) { bloc.classList.add("revele"); observateur.observe(bloc); });
  }

  // === Formulaire WhatsApp : le message s'écrit en direct ===
  document.querySelectorAll("[data-outil]").forEach(function (outil) {
    var form = outil.querySelector("[data-outil-form]");
    var donneesBrutes = outil.querySelector("[data-outil-donnees]");
    if (!form || !donneesBrutes) return;
    var donnees = JSON.parse(donneesBrutes.textContent);
    var zoneSoucis = outil.querySelector("[data-soucis]");
    var etapeSoucis = outil.querySelector("[data-etape-soucis]");
    var apercu = outil.querySelector("[data-apercu]");
    var envoi = outil.querySelector("[data-envoi]");
    var vehicule = outil.querySelector("[data-vehicule]");
    var route = outil.querySelector(".outil__route");

    function sujetChoisi() {
      var coche = form.querySelector('input[name="sujet"]:checked');
      if (!coche) return null;
      return donnees.sujets.filter(function (s) { return s.cle === coche.value; })[0] || null;
    }

    function afficherSoucis() {
      var sujet = sujetChoisi();
      zoneSoucis.textContent = "";
      if (!sujet || !sujet.soucis.length) { etapeSoucis.hidden = true; return; }
      sujet.soucis.forEach(function (libelle) {
        var etiquette = document.createElement("label");
        etiquette.className = "puce";
        var case_ = document.createElement("input");
        case_.type = "checkbox"; case_.name = "souci"; case_.value = libelle;
        var texte = document.createElement("span");
        texte.textContent = libelle.charAt(0).toUpperCase() + libelle.slice(1);
        etiquette.appendChild(case_); etiquette.appendChild(texte);
        zoneSoucis.appendChild(etiquette);
      });
      etapeSoucis.hidden = false;
    }

    function composer() {
      var sujet = sujetChoisi();
      var soucis = Array.prototype.map.call(form.querySelectorAll('input[name="souci"]:checked'), function (c) { return c.value; });
      var nom = form.elements.nom.value.trim();
      var lieu = form.elements.lieu.value.trim();
      var precision = form.elements.precision.value.trim();
      var lignes = [];
      var debut = "Bonjour, j'ai besoin d'un menuisier";
      if (sujet) debut += " pour " + sujet.article;
      debut += soucis.length ? " : " + soucis.join(", ") + "." : ".";
      lignes.push(debut);
      if (precision) lignes.push(precision);
      if (lieu) lignes.push("Lieu : " + lieu);
      if (nom) lignes.push(nom);
      return { texte: lignes.join("\n"), progres: (sujet ? 1 : 0) + (soucis.length || (sujet && !sujet.soucis.length && precision) ? 1 : 0) + (nom ? 1 : 0) };
    }

    function avancerVehicule(progres) {
      if (!vehicule || !route) return;
      var course = Math.max(0, route.clientWidth - vehicule.clientWidth);
      vehicule.style.setProperty("--decalage", Math.round(course * progres / 3) + "px");
    }

    // Le bouton est un vrai lien : aucun navigateur ne le bloque comme une fenêtre surgissante.
    function maj() {
      var resultat = composer();
      apercu.textContent = resultat.texte;
      if (envoi) envoi.href = "https://wa.me/" + donnees.numero + "?text=" + encodeURIComponent(resultat.texte);
      avancerVehicule(resultat.progres);
    }

    function valider() {
      var champNom = form.elements.nom;
      var vide = !champNom.value.trim();
      champNom.setCustomValidity(vide ? "Indiquez votre nom pour que nous sachions qui rappeler." : "");
      champNom.closest(".champ").classList.toggle("est-invalide", vide);
      return form.reportValidity();
    }

    form.addEventListener("change", function (ev) {
      if (ev.target.name === "sujet") afficherSoucis();
      maj();
    });
    form.addEventListener("input", maj);
    window.addEventListener("resize", maj);

    form.elements.nom.addEventListener("input", function () {
      form.elements.nom.setCustomValidity("");
      form.elements.nom.closest(".champ").classList.remove("est-invalide");
    });

    if (envoi) envoi.addEventListener("click", function (ev) {
      maj();
      if (!valider()) ev.preventDefault();
    });

    // Touche Entrée dans un champ : même contrôle, puis ouverture dans l'onglet courant.
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      maj();
      if (valider() && envoi) window.location.href = envoi.href;
    });

    // Sujet présélectionné depuis une page de prestation (?sujet=porte).
    var demande = new URLSearchParams(window.location.search).get("sujet");
    if (demande) {
      var cible = form.querySelector('input[name="sujet"][value="' + demande.replace(/[^a-z]/g, "") + '"]');
      if (cible) cible.checked = true;
    }
    afficherSoucis();
    maj();
    if (vehicule && !vehicule.complete) vehicule.addEventListener("load", maj);
  });

  // === Bouton flottant et bulle d'invitation ===
  var bulle = document.querySelector("[data-bulle]");
  var CLE = "mm-bulle-vue";

  function dejaVue() { try { return window.sessionStorage.getItem(CLE) === "1"; } catch (err) { return window.__mmBulleVue === true; } }
  function noterVue() { try { window.sessionStorage.setItem(CLE, "1"); } catch (err) { /* stockage indisponible */ } window.__mmBulleVue = true; }

  // Le bouton flottant s'efface quand le bouton d'envoi du formulaire est à l'écran : une seule action à la fois.
  var envoiVisible = false;
  function majFlottant() {
    if (!flottant) return;
    flottant.classList.toggle("est-masque", menuOuvert() || champActif || envoiVisible);
  }
  if ("IntersectionObserver" in window) {
    var zonesEnvoi = document.querySelectorAll(".outil__envoi");
    var visibles = new Set();
    var guetteur = new IntersectionObserver(function (entrees) {
      entrees.forEach(function (entree) { if (entree.isIntersecting) visibles.add(entree.target); else visibles.delete(entree.target); });
      envoiVisible = visibles.size > 0;
      majFlottant();
    });
    zonesEnvoi.forEach(function (zone) { guetteur.observe(zone); });
  }

  function fermerBulle() {
    if (bulle && !bulle.hidden) { bulle.hidden = true; noterVue(); }
  }

  // La bulle ne doit pas recouvrir l'action principale du premier écran (petits téléphones).
  function recouvreAction() {
    var largeur = Math.min(300, window.innerWidth - 32);
    var zone = { gauche: window.innerWidth - 16 - largeur, haut: window.innerHeight - 16 - 66 - 12 - 130, bas: window.innerHeight - 16 - 66 };
    return Array.prototype.some.call(document.querySelectorAll(".hero .actions .bouton"), function (b) {
      var r = b.getBoundingClientRect();
      return r.right > zone.gauche && r.bottom > zone.haut && r.top < zone.bas;
    });
  }

  function tenterBulle() {
    if (!bulle || dejaVue()) return;
    if (menuOuvert() || champActif || envoiVisible || document.hidden) { window.setTimeout(tenterBulle, 2000); return; }
    if (recouvreAction()) { window.addEventListener("scroll", function () { window.setTimeout(tenterBulle, 400); }, { passive: true, once: true }); return; }
    bulle.hidden = false;
    noterVue();
  }

  document.addEventListener("focusin", function (ev) {
    champActif = !!(ev.target.closest && ev.target.closest("input[type=text], textarea"));
    majFlottant();
  });
  document.addEventListener("focusout", function () { champActif = false; window.setTimeout(majFlottant, 150); });

  if (bulle) {
    var fermer = bulle.querySelector("[data-bulle-fermer]");
    if (fermer) fermer.addEventListener("click", fermerBulle);
    bulle.addEventListener("click", function (ev) { if (ev.target.closest("a")) fermerBulle(); });
    window.setTimeout(tenterBulle, 5000);
  }
})();

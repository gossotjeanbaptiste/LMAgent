"""Tous les réglages modifiables, décrits en un seul endroit.

Chaque réglage : fichier (« alternance » = alternance/donnees/config_alternance.json, « agent » = config.json),
chemin dans le JSON (« sites.pages_max »), libellé, type, valeur par défaut et aide.
- le code lit ses valeurs avec valeur("chemin") : la config si elle la contient, sinon la valeur par défaut ;
- la page Paramètres de l'interface affiche et enregistre ces réglages.

Types : entier, decimal, texte, texte_long (plusieurs lignes, retours à la ligne gardés), oui_non, liste (une valeur par ligne), choix, cases (plusieurs choix possibles), secret (mot de passe / jeton),
json (structure plus complexe, ex. les villes).
"""

# Valeurs par défaut des listes (reprises du code d'origine)
DOMAINES_PERSO = ["gmail.com", "outlook.fr", "outlook.com", "hotmail.fr", "hotmail.com", "yahoo.fr", "yahoo.com",
                  "orange.fr", "free.fr", "laposte.net", "wanadoo.fr", "icloud.com", "live.fr", "sfr.fr"]
GENERIQUES = ["contact", "rh", "recrutement", "recrutements", "jobs", "job", "carriere", "carrieres", "emploi",
              "info", "infos", "hello", "bonjour", "accueil", "secretariat", "candidature", "candidatures", "drh",
              "admin", "direction", "talent", "talents"]
ANNUAIRES = ["societe.com", "pappers", "pagesjaunes", "kompass", "dnb.com", "linkedin", "facebook", "instagram",
             "twitter", "x.com", "youtube", "wikipedia", "mappy", "infogreffe", "verif.com", "manageo", "annuaire",
             "indeed", "welcometothejungle", "glassdoor", "labonnealternance", "france-travail", "pole-emploi",
             "hellowork", "findglocal", "corporama", "lefigaro", "google", "bing.com", "apple.com", "yelp",
             "tripadvisor", "infonet", "entreprises.lefigaro", "societeinfo", "score3", "ellisphere", "bfmtv",
             "francebleu", "elioplus", "superordi", "118000", "118712", "justacote", "cylex", "hoodspot", "doctrine"]
MOTS_CONTACT = ["contact", "nous-contacter", "contactez", "recrutement", "carriere", "carrieres", "emploi", "jobs",
                "join", "rejoindre", "candidature", "postuler", "mentions-legales", "a-propos", "about"]
PAGES_CLASSIQUES = ["/contact", "/nous-contacter", "/contact/", "/contact.html", "/recrutement", "/mentions-legales"]
# poste d'une candidature faite ailleurs (Indeed, HelloWork…) : ajoutée au tableau s'il contient l'un de ces mots
MOTS_POSTES = ["develop", "informati", "logiciel", "software", "web", "data", "cloud", "devops", "reseau", "systeme",
               "full stack", "fullstack", "full-stack", "front", "back", "java", "python", ".net", "c#", "php",
               "react", "ingenieur", "engineer", "technicien", "cyber", "securite", "digital", "numerique",
               "application", "programm", "it", "ia", "alternance", "apprenti"]
# activités cherchées dans l'Annuaire des entreprises (codes exacts, l'API ne prend pas de préfixe)
NAF_ANNUAIRE = ["62.01Z", "62.02A", "62.02B", "62.03Z", "62.09Z", "58.21Z", "58.29A", "58.29B", "58.29C",
                "63.11Z", "63.12Z"]
NAF_ACCEPTES = ["62","63.11", "63.12", "58.2", "26.1", "26.2", "26.3", "26.4", "26.5", "46.51", "61"]
CONTRATS = ["alternance", "stage", "CDD", "CDI", "intérim"]
OUTLOOK_EXE = [r"C:\Program Files\Microsoft Office\root\Office16\OUTLOOK.EXE",
               r"C:\Program Files (x86)\Microsoft Office\root\Office16\OUTLOOK.EXE"]
QUESTIONS = {
    "motivations": ("Vos motivations : pourquoi souhaitez-vous rejoindre l'entreprise ?",
                    "pourquoi je souhaite rejoindre cette entreprise (son activité seulement si elle est donnée, "
                    "sinon ce qui m'attire dans le poste et dans l'alternance chez elle, sans rien inventer)"),
    "missions": ("Quelles missions souhaiteriez-vous accomplir au sein de l'entreprise ?",
                 "le poste visé, les missions que je souhaite accomplir et ma contribution concrète, rattachées au métier "
                 "visé (développement, informatique…) plutôt qu'à des produits de l'entreprise que je ne connais pas"),
    "experiences": ("Vos expériences passées (stage, job, bénévolat) en lien avec le poste visé",
                    "mes expériences passées (stages, jobs, bénévolat, projets) en lien avec le poste visé, et ce qu'elles m'ont apporté"),
}

# consignes des deux rapports rédigés par le modèle (page Rapport) : structure et contenu, modifiables
_TITRE = ("Structure : un titre « # Rapport de recherche d'alternance » suivi des dates, puis exactement ces parties, "
          "avec ces titres mot pour mot et rien d'autre sur la ligne du titre :\n")
RAPPORT = {
    "moi": _TITRE + """## Synthèse
## Activité
## Réponses et retours
## Ce qui fonctionne, ce qui bloque
## Prochaines étapes
## Conseils

Contenu attendu (consignes pour toi, à ne JAMAIS recopier dans le rapport) :
- Synthèse : un court paragraphe sur où en est la recherche.
- Activité : candidatures envoyées pendant la période, canaux, sources, travail des routines automatiques.
- Réponses et retours : réponses reçues et ce qu'elles disent (refus, demandes de disponibilités, entretiens…), taux.
- Ce qui fonctionne, ce qui bloque : d'après les chiffres et les réponses.
- Prochaines étapes : relances prévues, candidatures à finaliser, réponses à donner, avec les noms d'entreprises.
- Conseils : quelques conseils concrets adaptés à ces données et au profil.""",
    "ecole": _TITRE + """## Synthèse
## Démarches réalisées
## Résultats obtenus
## Analyse
## Suite de ma recherche

Contenu attendu (consignes pour toi, à ne JAMAIS recopier dans le rapport) :
- Synthèse : en quelques phrases, le poste recherché, la période et l'état de la recherche.
- Démarches réalisées : nombre de candidatures, canaux utilisés (mail, La Bonne Alternance, formulaires, LinkedIn…),
  sources des entreprises, relances effectuées. Ne parle pas des outils ni de l'automatisation.
- Résultats obtenus : réponses reçues, entretiens, refus, taux de réponse, candidatures encore en attente.
- Analyse : ce que montrent ces résultats, sans te dévaloriser ni exagérer.
- Suite de ma recherche : ce que je vais faire dans les prochaines semaines (relances, nouvelles candidatures…).
Pas de conseils. Pas de liste de toutes les entreprises contactées : cite seulement celles qui comptent
(entretiens, réponses positives).""",
    "fin": _TITRE.replace("« # Rapport de", "« # Rapport final de") + """## Synthèse
## Démarches réalisées
## Résultats obtenus
## Issue de la recherche
## Ce que j'en retiens

Contenu attendu (consignes pour toi, à ne JAMAIS recopier dans le rapport) :
- Synthèse : en quelques phrases, le poste recherché, la durée de la recherche (de la première à la dernière
  candidature) et son issue.
- Démarches réalisées : nombre total de candidatures, canaux utilisés, sources des entreprises, relances effectuées.
  Ne parle pas des outils ni de l'automatisation.
- Résultats obtenus : réponses reçues, entretiens, refus, taux de réponse, candidatures restées sans réponse.
- Issue de la recherche : d'après les statuts du tableau seulement (réponse positive, entretien…) ; si rien ne
  l'indique, écris que l'issue n'est pas renseignée dans le tableau, sans la deviner.
- Ce que j'en retiens : ce qui a le mieux marché, ce que je ferais autrement, sans te dévaloriser ni exagérer.
Ce rapport est destiné à l'école et la recherche est terminée : aucune partie ni phrase sur la suite (projets,
prochaines étapes, relances à venir). Pas de liste de toutes les entreprises contactées : cite seulement celles qui
comptent (entretiens, réponses positives).""",
}


A, G = "alternance", "agent"
F = "Formulaire La Bonne Alternance prérempli"
P = "Entreprises proches (annuaire)"

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par reglages.nom
from ._r import _r  # noqa: E402,F401
from .lire_chemin import lire_chemin  # noqa: E402,F401
from .ecrire_chemin import ecrire_chemin  # noqa: E402,F401
from .valeur import valeur  # noqa: E402,F401

REGLAGES = [
    # --- candidatures et relances
    _r("Candidatures et relances", A, "contrat", "Contrat(s) recherché(s)", "cases", [CONTRATS[0]],
       "Adapte les lettres, les relances et les textes. La Bonne Alternance ne sert que si « alternance » est coché. "
       "Pense à mettre aussi à jour ton profil et le titre de ta signature.", choix=CONTRATS),
    _r("Candidatures et relances", A, "mails_par_jour", "Nouvelles candidatures par lancement", "entier", 5),
    _r("Candidatures et relances", A, "relance_apres_jours", "Délai avant une relance (jours)", "entier", 8),
    _r("Candidatures et relances", A, "relances_max", "Relances max par entreprise", "entier", 2),
    _r("Candidatures et relances", A, "relances_max_par_jour", "Relances max par lancement", "entier", 5),
    _r("Candidatures et relances", A, "heure_envoi_relance", "Heure conseillée pour envoyer une relance", "texte", "09:30",
       "Format HH:MM. Affichée dans le journal et le tableau : c'est toi qui planifies l'envoi."),
    _r("Candidatures et relances", A, "fenetre_aleatoire_minutes", "Fenêtre aléatoire après cette heure (minutes)", "entier", 15),
    _r("Candidatures et relances", A, "jours_feries_alsace", "Jours fériés d'Alsace-Moselle", "oui_non", False,
       "Ajoute le Vendredi saint et le 26 décembre."),
    _r("Candidatures et relances", A, "domaines_ignores", "Domaines de ton école / employeur", "liste", [],
       "Leurs mails ne sont jamais comptés comme des réponses d'entreprise."),
    # --- candidatures faites ailleurs
    _r("Candidatures faites ailleurs", A, "suivi_ailleurs.actif", "Suivre les candidatures faites ailleurs", "oui_non",
       True, "Accusés de réception et réponses reçus par mail (Indeed, HelloWork, LinkedIn, La Bonne Alternance, "
             "site d'une entreprise) : la candidature est ajoutée au tableau, ou mise à jour si elle y est déjà."),
    _r("Candidatures faites ailleurs", A, "suivi_ailleurs.tous_les_postes", "Suivre toutes mes candidatures, quel que "
       "soit le poste", "oui_non", True, "Coché : toute candidature reçue par mail est suivie, même hors de tes métiers "
       "(ceux-ci ne limitent que la recherche d'entreprises). Décoché : seulement les postes qui contiennent un des "
       "« Mots des postes cherchés »."),
    _r("Candidatures faites ailleurs", A, "suivi_ailleurs.mots_postes", "Mots des postes cherchés", "liste",
       MOTS_POSTES, "Si « Suivre toutes mes candidatures » est décoché, une candidature faite ailleurs n'est ajoutée que si son poste contient l'un de ces mots "
                    "(ou si le poste est inconnu) : écarte « Serveur H/F » et autres candidatures à côté."),
    # --- rédaction par le modèle
    _r("Rédaction par le modèle", A, "reflexion", "Réflexion du modèle", "oui_non", False,
       "Le modèle « réfléchit » avant d'écrire : environ 10 fois plus lent."),
    _r("Rédaction par le modèle", A, "redaction.longueur_relance", "Longueur d'une relance", "texte", "60 à 110 mots"),
    _r("Rédaction par le modèle", A, "redaction.longueur_reponses", "Longueur des réponses aux questions",
       "texte", "4 à 6 phrases (environ 600 à 900 caractères)"),
    *[r for cle, (titre, consigne) in QUESTIONS.items() for r in (
        _r("Questions du formulaire La Bonne Alternance", A, f"redaction.questions.{cle}.titre",
           f"Question « {cle} » : intitulé affiché", "texte", titre),
        _r("Questions du formulaire La Bonne Alternance", A, f"redaction.questions.{cle}.consigne",
           f"Question « {cle} » : consigne pour le modèle", "texte", consigne))],
    _r("Rapport rédigé par le modèle", A, "rapport.consignes_moi", "Consignes du rapport « pour moi »", "texte_long",
       RAPPORT["moi"], "Parties et contenu attendus. Vide : consignes d'origine. Les règles « rien d'inventé » "
       "restent ajoutées par LMAgent."),
    _r("Rapport rédigé par le modèle", A, "rapport.consignes_ecole", "Consignes du rapport « pour l'école »", "texte_long",
       RAPPORT["ecole"], "Parties et contenu attendus. Vide : consignes d'origine."),
    _r("Rapport rédigé par le modèle", A, "rapport.consignes_fin", "Consignes du rapport final pour l'école",
       "texte_long", RAPPORT["fin"], "Parties et contenu attendus. Vide : consignes d'origine. Ce rapport couvre "
       "toute la recherche."),
    # --- fichiers
    _r("Fichiers", A, "tableau_suivi", "Tableau de suivi (chemin)", "texte", "",
       "Vide = suivi_alternance.xlsx dans le dossier de données (créé automatiquement)."),
    _r("Fichiers", A, "pieces_jointes", "Pièces jointes des candidatures (chemins)", "liste", [],
       "CV, calendrier d'alternance… un chemin par ligne."),
    # --- messagerie
    _r("Messagerie", A, "messagerie.type", "Messagerie utilisée", "choix", "outlook",
       "Outlook classique ou Gmail / IMAP.", choix=["outlook", "imap"]),
    _r("Messagerie", A, "messagerie.imap.serveur", "Serveur IMAP", "texte", "imap.gmail.com"),
    _r("Messagerie", A, "messagerie.imap.port", "Port IMAP", "entier", 993),
    _r("Messagerie", A, "messagerie.imap.adresse", "Adresse de la boîte IMAP", "texte", ""),
    _r("Messagerie", A, "messagerie.imap.mot_de_passe_app", "Mot de passe d'application IMAP", "secret", "",
       "Pour Gmail : mot de passe d'application (myaccount.google.com/apppasswords), jamais ton mot de passe normal."),
    _r("Messagerie", A, "messagerie.imap.signature_html", "Signature HTML pour Gmail (chemin)", "texte", "",
       "Vide = signature construite depuis la page Paramètres (si « ajouter la signature » est coché)."),
    _r("Messagerie", A, "signature_html", "Signature HTML pour Outlook (chemin)", "texte", ""),
    _r("Messagerie", A, "messagerie.etiquette_a_trouver", "Étiquette des brouillons dont l'adresse reste à trouver",
       "texte", "Adresse à trouver",
       "Libellé Gmail ou catégorie Outlook posé sur ces brouillons, et retiré dès que tu y mets la vraie adresse "
       "(à la routine suivante) : les autres brouillons sont prêts à partir. Vide = pas d'étiquette."),
    _r("Messagerie", A, "outlook.chemins_exe", "Emplacements possibles d'OUTLOOK.EXE", "liste", OUTLOOK_EXE),
    _r("Messagerie", A, "outlook.attente_ouverture_s", "Attente après l'ouverture d'Outlook (secondes)", "entier", 20),
    _r("Messagerie", A, "outlook.garde_minutes", "Arrêt si la messagerie ne répond plus après (minutes)", "entier", 10),
    # --- La Bonne Alternance
    _r("La Bonne Alternance", A, "la_bonne_alternance.actif", "Utiliser La Bonne Alternance", "oui_non", True),
    _r("La Bonne Alternance", A, "la_bonne_alternance.jeton_api", "Jeton API", "secret", "",
       "Gratuit : compte sur api.apprentissage.beta.gouv.fr."),
    _r("La Bonne Alternance", A, "la_bonne_alternance.codes_rome", "Métiers recherchés (codes ROME)", "liste", []),
    _r("La Bonne Alternance", A, "la_bonne_alternance.rayon_km", "Rayon autour de chaque ville (km)", "entier", 25),
    _r("La Bonne Alternance", A, "la_bonne_alternance.naf_acceptes", "Activités acceptées (codes NAF)", "liste", NAF_ACCEPTES,
       "Candidatures spontanées seulement pour ces activités (un préfixe suffit : 62 couvre 62.01Z…). "
       "Les entreprises écartées sont listées dans entreprises_refusees.csv."),
    _r("La Bonne Alternance", A, "la_bonne_alternance.centre", "Ville de référence pour les poids", "json",
       {"nom": "", "lat": 0, "lon": 0}),
    _r("La Bonne Alternance", A, "la_bonne_alternance.villes_prioritaires", "Villes prioritaires", "liste", []),
    _r("La Bonne Alternance", A, "la_bonne_alternance.demi_distance_km", "Le poids est divisé par 2 tous les (km)", "entier", 30),
    _r("La Bonne Alternance", A, "la_bonne_alternance.poids_min", "Poids minimal d'une ville", "decimal", 0.05),
    _r("La Bonne Alternance", A, "la_bonne_alternance.villes", "Villes de recherche", "json", [],
       "Liste de {\"nom\", \"lat\", \"lon\"} (un \"poids\" écrit à la main passe avant le calcul, "
       "un \"rayon_km\" remplace le rayon commun pour cette ville)."),
    _r("La Bonne Alternance", A, "la_bonne_alternance.recherches_site_max", "Sites d'entreprise fouillés par passage", "entier", 30),
    _r("La Bonne Alternance", A, "la_bonne_alternance.jours_recherche_site", "Jours avant de refouiller le site d'une entreprise",
       "entier", 7, "Une entreprise dont le site a été fouillé (adresse trouvée ou non) n'est pas refouillée pendant "
       "ce nombre de jours : le résultat gardé est repris. 0 : refouiller à chaque passage."),
    # --- La Bonne Boîte (France Travail) : entreprises qui recrutent souvent pour tes métiers
    _r("La Bonne Boîte", A, "labonneboite.actif", "Chercher les entreprises de La Bonne Boîte", "oui_non", False,
       "Entreprises qui embauchent souvent pour tes métiers (codes ROME), autour des points de départ, même sans "
       "offre publiée. Il faut une application sur francetravail.io avec l'API « La Bonne Boite »."),
    _r("La Bonne Boîte", A, "labonneboite.client_id", "Identifiant client (francetravail.io)", "texte", ""),
    _r("La Bonne Boîte", A, "labonneboite.client_secret", "Clé secrète (francetravail.io)", "secret", ""),
    _r("La Bonne Boîte", A, "labonneboite.rayon_km", "Distance maximale (km)", "entier", 60,
       "Autour de chaque point de départ (Entreprises proches), 199 km au plus."),
    _r("La Bonne Boîte", A, "labonneboite.pages_max", "Pages lues par point de départ", "entier", 3,
       "100 entreprises par page, les plus prometteuses d'abord."),
    # --- entreprises proches, qu'elles recrutent ou non (Annuaire des entreprises de l'État, sans clé)
    _r(P, A, "annuaire.actif", "Chercher aussi les entreprises qui ne publient pas d'offre", "oui_non", True,
       "Après La Bonne Alternance : toutes les entreprises actives de ces activités autour des points de départ."),
    _r(P, A, "annuaire.points", "Points de départ (là où tu prends la voiture)", "json", [],
       "Liste de {\"nom\", \"lat\", \"lon\"}. Vide : la ville de référence de La Bonne Alternance."),
    _r(P, A, "annuaire.rayon_km", "Distance maximale (km à vol d'oiseau)", "entier", 60,
       "Environ 60 km pour 1 h de route, autour de chaque point de départ. Ignorée si des départements sont choisis."),
    _r(P, A, "annuaire.departements", "Départements cherchés (sans limite de distance)", "liste", [],
       "Codes des départements (54, 57, 67…). Rempli : toutes les entreprises de ces départements, quelle que soit "
       "la distance, les plus proches des points de départ d'abord. Grand Est : 08, 10, 51, 52, 54, 55, 57, 67, 68, 88. "
       "Vide : autour des points de départ, dans la limite de la distance maximale."),
    _r(P, A, "annuaire.effectif_min", "Salariés au minimum", "entier", 1,
       "0 : aussi les indépendants sans salarié (qui prennent rarement un alternant)."),
    _r(P, A, "annuaire.naf", "Activités cherchées (codes NAF complets)", "liste", NAF_ANNUAIRE,
       "Codes exacts (62.01Z…) : programmation, conseil, édition de logiciels, hébergement, portails web."),
    # --- formulaire La Bonne Alternance prérempli (bouton de la page À postuler)
    _r(F, A, "la_bonne_alternance.ouverture", "Ouvrir le formulaire dans", "choix", "mon Chrome (extension LMAgent)",
       "« Mon Chrome » : nouvel onglet dans ton Chrome habituel, rempli par l'extension LMAgent (à installer une fois, "
       "voir l'aide de la page À postuler). « Chrome à part » : fenêtre Chrome pilotée par LMAgent, avec son propre profil.",
       choix=["mon Chrome (extension LMAgent)", "Chrome à part (piloté par LMAgent)"]),
    _r(F, A, "la_bonne_alternance.situation", "Ma situation", "choix", "ne pas cocher",
       "Nom, prénom, mail et téléphone viennent de la signature des formulaires ; la lettre, les réponses et le CV "
       "de la candidature. Les champs « école » et « rythme » n'existent que si tu es déjà inscrit(e).",
       choix=["ne pas cocher", "déjà inscrit(e) en formation", "pas encore inscrit(e) en formation"]),
    _r(F, A, "la_bonne_alternance.debut_contrat", "Début de contrat souhaité", "liste", [],
       "Un choix par ligne, écrit comme sur le site : « Dès que possible », « Janvier 2027 »…"),
    _r(F, A, "la_bonne_alternance.duree_contrat", "Durée du contrat souhaitée", "choix", "",
       choix=["", "6 mois", "12 mois", "18 mois", "24 mois", "36 mois"]),
    _r(F, A, "la_bonne_alternance.formation", "École et formation", "texte", "",
       "Ex. : nom de l'école / intitulé de la formation / ville (200 caractères au plus)."),
    _r(F, A, "la_bonne_alternance.rythme", "Rythme de l'alternance", "texte", "",
       "Ex. : 1 semaine à l'école / 2 semaines en entreprise (200 caractères au plus)."),
    _r(F, A, "la_bonne_alternance.remplir_hors_lmagent", "Préremplir aussi les formulaires ouverts hors de LMAgent",
       "oui_non", True,
       "Extension LMAgent : quand tu ouvres toi-même « Candidature simplifiée » sur La Bonne Alternance, les champs "
       "vides sont remplis (identité, recherche, CV ; lettre et réponses si LMAgent connaît l'entreprise). "
       "LMAgent doit être ouvert. Rien n'est jamais envoyé."),
    _r(F, A, "la_bonne_alternance.cv", "CV à joindre (fichier)", "texte", "",
       "Chemin, ou simple nom d'un fichier du dossier pieces_jointes (ex. CV+Calendrier.pdf). PDF ou Word, 3 Mo au plus. "
       "Vide = le CV des pièces jointes des candidatures."),
    # --- sites des entreprises
    _r("Sites des entreprises", A, "sites.pages_max", "Pages lues par site", "entier", 6),
    _r("Sites des entreprises", A, "sites.verifier_france", "N'utiliser que des sites d'entreprises en France", "oui_non",
       True, "Écarte les sites d'un autre pays (.lu, .be, .ch, .us…) ; un site en .com / .net… doit montrer une preuve "
             "française : code postal ou ville de l'entreprise, téléphone français, SIRET / RCS."),
    _r("Sites des entreprises", A, "sites.attente_recherche_s", "Pause entre deux recherches web (secondes)", "decimal", 4),
    _r("Sites des entreprises", A, "sites.annuaires", "Sites ignorés (annuaires, réseaux sociaux…)", "liste", ANNUAIRES),
    _r("Sites des entreprises", A, "sites.mots_contact", "Mots repérant une page contact / recrutement", "liste", MOTS_CONTACT),
    _r("Sites des entreprises", A, "sites.pages_classiques", "Pages essayées sur chaque site", "liste", PAGES_CLASSIQUES),
    # --- adresses
    _r("Adresses mail", A, "adresses.domaines_perso", "Messageries grand public", "liste", DOMAINES_PERSO,
       "Jamais prises pour le domaine d'une entreprise."),
    _r("Adresses mail", A, "adresses.prefixes_generiques", "Débuts d'adresse génériques (contact@, rh@…)", "liste", GENERIQUES,
       "Une adresse générique donne un mail plus formel (« Madame, Monsieur »)."),
    # --- alertes emploi (clé « alertes_linkedin » gardée : configurations existantes)
    _r("Alertes emploi", A, "alertes_linkedin.actif", "Lire les alertes emploi reçues par mail", "oui_non", True,
       "LinkedIn, HelloWork, Indeed, Meteojob, Welcome to the Jungle, APEC, France Travail… Crée tes alertes sur ces sites, "
       "envoyées à la messagerie que LMAgent lit : il ne se connecte jamais à ces sites."),
    _r("Alertes emploi", A, "alertes_linkedin.expediteurs", "Autres expéditeurs d'alertes", "liste", [],
       "Adresses en plus des sites déjà reconnus."),
    _r("Alertes emploi", A, "alertes_linkedin.jours", "Alertes des N derniers jours", "entier", 3),
    # --- interface
    _r("Interface", A, "interface.theme", "Thème de l'interface", "choix", "système",
       "Système : suit le thème clair ou sombre de Windows.", choix=["système", "clair", "sombre"]),
    _r("Interface", A, "interface.formes_lumiere", "Formes de lumière en arrière-plan", "oui_non", True,
       "Halos de couleur derrière les pages. Désactive-les pour un fond uni, ou si l'interface rame."),
    _r("Interface", A, "interface.lumieres_animees", "Faire bouger les formes de lumière", "oui_non", True,
       "Décoché : les couleurs restent affichées, mais immobiles."),
    _r("Interface", A, "interface.cache_lettres_minutes", "Relecture des lettres de la page À postuler (minutes)", "entier", 5),
    _r("Interface", A, "interface.passages_max", "Passages max d'une routine", "entier", 50),
    _r("Interface", A, "interface.empecher_veille", "Empêcher la mise en veille du PC pendant une routine", "oui_non",
       True, "Windows ne met pas le PC en veille pour inactivité tant qu'une routine tourne (sur batterie, il peut "
       "s'endormir dès qu'on débranche le chargeur). Fermer le capot l'endort quand même."),
    _r("Interface", A, "interface.notifier_fin_routine", "Notification Windows à la fin d'une routine", "oui_non",
       True, "Envoyée par l'icône de LMAgent près de l'horloge, gardée dans le centre de notifications ; aucun "
       "onglet ni autorisation du navigateur nécessaire. En mode « Ne pas déranger », seule la bannière est cachée."),
    # --- agent et modèle (config.json)
    _r("Agent et modèle", G, "utiliser_tour", "Utiliser un deuxième PC (la tour) pour faire tourner l'IA", "oui_non", False,
       "Décoché : l'IA tourne sur ce PC uniquement, la page et les réglages de la tour sont cachés."),
    _r("Agent et modèle", G, "modele", "Modèle LM Studio", "texte", "qwen/qwen3.5-9b"),
    _r("Agent et modèle", G, "modele_ce_pc", "Modèle sur ce PC (quand la tour n'est pas là)", "texte", "",
       "Vide : le même que « Modèle LM Studio ». Utile si la tour fait tourner un modèle trop lourd pour ce PC "
       "(ex. qwen/qwen3.5-9b ici, un modèle plus gros sur la tour)."),
    _r("Agent et modèle", G, "contexte", "Taille du contexte", "entier", 16384),
    _r("Agent et modèle", G, "ordre_ce_pc", "Sur ce PC, essayer dans l'ordre", "liste",
       ["carte_dediee", "npu", "carte_integree", "processeur"],
       "Quand la tour n'est pas disponible (ou pas utilisée). carte_dediee : carte graphique NVIDIA / AMD / Intel Arc ; "
       "npu : NPU Intel des Core Ultra (OpenVINO), le PC reste utilisable pendant la routine ; carte_integree : carte "
       "graphique du processeur ; processeur : le plus lent. Ce qui manque sur ce PC est sauté ; retirer une ligne "
       "pour ne jamais l'utiliser."),
    _r("Agent et modèle", G, "modele_npu", "Modèle pour le NPU (OpenVINO)", "texte", "OpenVINO/Qwen3-8B-int4-cw-ov",
       "Modèle Hugging Face au format NPU d'OpenVINO (« int4-cw »)."),
    _r("Agent et modèle", G, "npu_installation_auto", "Installer OpenVINO la première fois que le NPU sert", "oui_non",
       True, "Téléchargement unique d'environ 5 Go dans %LOCALAPPDATA%\\LMAgent\\openvino. Décoché : le NPU est sauté."),
    _r("Agent et modèle", G, "gpu", "Moteur des cartes graphiques (LM Studio)", "choix", "auto",
       "auto : CUDA pour NVIDIA, Vulkan pour AMD et Intel.", choix=["auto", "cuda", "vulkan", "cpu"]),
    _r("Agent et modèle", G, "reflexion", "Réflexion du modèle (agent)", "oui_non", False),
    _r("Agent et modèle", G, "afficher_reflexion", "Afficher la réflexion", "oui_non", False),
    _r("Agent et modèle", G, "decharger_a_la_fin", "Décharger le modèle à la fin", "oui_non", True),
    _r("Agent et modèle", G, "fermer_lmstudio_apres", "Refermer LM Studio s'il a été ouvert par le script", "oui_non", True),
    _r("Agent et modèle", G, "lms_local", "Chemin de lms.exe sur ce PC", "texte", "~/.lmstudio/bin/lms.exe"),
    _r("Agent et modèle", G, "serveurs", "Serveurs LM Studio (dans l'ordre)", "json", [{"nom": "ce PC", "url": "local"}],
       "Clé « modele » facultative par serveur, ex. {\"nom\": \"ce PC\", \"url\": \"local\", \"modele\": \"qwen/qwen3.5-9b\"} : "
       "ce modèle-là sur ce serveur (sinon « Modèle LM Studio »)."),
    _r("Agent et modèle", G, "dossiers_autorises", "Dossiers accessibles à l'agent", "liste", []),
    _r("Agent et modèle", G, "powershell_en_auto", "PowerShell dans les tâches automatiques", "oui_non", False, "Risqué."),
    _r("Agent et modèle", G, "etapes_max", "Actions max par demande", "entier", 20),
    # --- mises à jour (version installée)
    _r("Mises à jour", G, "mises_a_jour_auto", "Installer automatiquement les mises à jour", "oui_non", True,
       "Version installée : au lancement (puis toutes les 6 h), la dernière version publiée est installée sans rien demander."),
    _r("Mises à jour", G, "mises_a_jour_depot", "Dépôt GitHub des versions publiées", "texte",
       "gossotjeanbaptiste/LMAgent"),
    # --- tour (branche main seulement)
    *[_r("Tour", G, f"tour.{c}", l, t, d, a, tour=True) for c, l, t, d, a in (
        ("mac", "Adresse MAC (Ethernet) de la tour", "texte", "", "Pour le Wake-on-LAN."),
        ("broadcast", "Adresse de diffusion du réseau local", "texte", "192.168.1.255", ""),
        ("ssh", "Accès SSH (utilisateur@nom-de-la-tour)", "texte", "", ""),
        ("url_lmstudio", "Adresse du serveur LM Studio de la tour", "texte", "", ""),
        ("ssh_lan", "Accès SSH par le réseau local (secours)", "texte", "", ""),
        ("attente_reveil_s", "Attente max du réveil (secondes)", "entier", 150, ""),
        ("veille_apres", "Remettre la tour en veille à la fin", "oui_non", False, "Seulement si c'est le script qui l'a réveillée."),
        ("veille_en_quittant", "Proposer de mettre la tour en veille ou de l'éteindre en quittant LMAgent", "oui_non",
         True,
         "Question posée en quittant, seulement si la tour est allumée (bouton ⏻ : dans la page ; icône près de "
         "l'horloge ou Ctrl+C : petite fenêtre) : veille, extinction ou la laisser allumée ; décoché : jamais de "
         "question, la tour reste allumée. Jamais lors d'une mise à jour automatique, ni pendant une routine, ni si la "
         "carte graphique de la tour est occupée."),
        ("port_serveur", "Port du serveur LM Studio sur la tour", "entier", 1235, ""),
        ("lms_tour", "Chemin de lms.exe sur la tour", "texte", "", ""),
        ("tailscale_tour", "Chemin de tailscale.exe sur la tour", "texte", r"C:\Program Files\Tailscale\tailscale.exe", ""),
        ("tailscale_local", "Chemin de tailscale.exe sur ce PC", "texte", r"C:\Program Files\Tailscale\tailscale.exe", ""),
        ("fermer_lmstudio_apres", "Refermer LM Studio sur la tour s'il a été ouvert par le script", "oui_non", True, ""),
        ("verifier_gpu", "Laisser la tour tranquille si sa carte graphique est occupée", "oui_non", True, ""),
        ("vram_libre_min_mo", "Mémoire graphique libre nécessaire (Mo)", "entier", 7000, ""),
        ("gpu_utilisation_max", "Utilisation max de la carte (%)", "entier", 40, ""),
        ("wol_internet.hote", "Adresse publique de ta box (réveil depuis l'extérieur)", "texte", "", ""),
        ("wol_internet.ports", "Ports UDP du Wake-on-LAN", "liste", [9, 7], ""))],
]
PAR_CHEMIN = {(r["fichier"], r["chemin"]): r for r in REGLAGES}

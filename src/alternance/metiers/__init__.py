"""Domaines de métier proposés dans l'assistant et dans Paramètres : en choisir un remplit les codes ROME (métiers
cherchés sur La Bonne Alternance), les codes NAF (activités des entreprises) et les mots des postes. Les codes restent
modifiables un par un ensuite ; ils ne sont réécrits que si le choix des domaines change.
Codes vérifiés le 15/12/2026 : NAF rév. 2 de l'Insee, ROME de France Travail."""
import commun  # noqa: F401  (lu par les fonctions du paquet)
import reglages

PAR_DEFAUT = ["informatique"]
MOTS_COMMUNS = ["alternance", "apprenti"]   # gardés pour tous les domaines

# naf : préfixes acceptés pour les candidatures spontanées ; naf_annuaire : codes exacts (l'API n'accepte pas de préfixe)
DOMAINES = {
    "informatique": {
        "libelle": "Informatique",
        "rome": ["M1805", "M1810", "I1401", "M1801"],
        "naf": reglages.NAF_ACCEPTES,
        "naf_annuaire": reglages.NAF_ANNUAIRE,
        "mots": reglages.MOTS_POSTES},
    "commerce": {
        "libelle": "Commerce et vente",
        "rome": ["D1106", "D1211", "D1212", "D1214", "D1401", "D1402", "D1403", "D1407", "D1502", "D1503"],
        "naf": ["45.1", "45.3", "46", "47"],
        "naf_annuaire": ["47.11B", "47.11C", "47.11D", "47.11F", "47.19A", "47.19B", "47.52A", "47.52B", "47.54Z",
                         "47.59A", "47.59B", "47.64Z", "47.71Z", "47.72A", "47.75Z", "47.76Z", "47.78A"],
        "mots": ["vente", "vendeu", "commerc", "conseiller", "client", "magasin", "rayon", "caisse", "negociat"]},
    "communication": {
        "libelle": "Marketing et communication",
        "rome": ["E1101", "E1103", "E1104", "E1107", "E1205", "M1703", "M1705"],
        "naf": ["58", "59", "60", "63.1", "70.21", "73", "74.1", "74.2", "82.3"],
        "naf_annuaire": ["58.11Z", "58.13Z", "58.14Z", "59.11B", "70.21Z", "73.11Z", "73.12Z", "73.20Z", "74.10Z",
                         "74.20Z", "82.30Z"],
        "mots": ["market", "communicat", "community", "graphi", "design", "contenu", "evenement", "media",
                 "publicit", "redact", "digital"]},
    "comptabilite": {
        "libelle": "Comptabilité et gestion",
        "rome": ["M1202", "M1203", "M1204", "M1206", "M1608"],
        "naf": ["64", "65", "66", "69.2", "70.1", "70.22"],
        "naf_annuaire": ["69.20Z", "70.10Z", "70.22Z"],
        "mots": ["comptab", "audit", "gestion", "financ", "tresor", "paie", "fiscal"]},
    "administratif": {
        "libelle": "Ressources humaines et administratif",
        "rome": ["M1501", "M1502", "M1503", "M1602", "M1604", "M1605", "M1607"],
        "naf": ["69", "70", "78", "82.1", "84"],
        "naf_annuaire": ["70.10Z", "70.22Z", "78.10Z", "78.20Z", "78.30Z", "82.11Z"],
        "mots": ["ressources humaines", "rh", "recrut", "paie", "assistan", "administrat", "secretar", "gestionnaire"]},
    "banque": {
        "libelle": "Banque, assurance et immobilier",
        "rome": ["C1102", "C1201", "C1206", "C1501", "C1502", "C1504"],
        "naf": ["64", "65", "66", "68"],
        "naf_annuaire": ["64.19Z", "65.11Z", "65.12Z", "66.19B", "66.21Z", "66.22Z", "68.31Z", "68.32A"],
        "mots": ["banqu", "assur", "immobili", "locati", "conseiller", "client", "patrimoine", "syndic"]},
    "batiment": {
        "libelle": "Bâtiment et travaux publics",
        "rome": ["F1104", "F1106", "F1201", "F1602", "F1603", "F1604", "F1606", "F1607", "F1610", "F1703"],
        "naf": ["41", "42", "43", "71.1"],
        "naf_annuaire": ["41.20A", "41.20B", "42.11Z", "42.21Z", "42.22Z", "43.21A", "43.22A", "43.22B", "43.29A",
                         "43.31Z", "43.32A", "43.32B", "43.33Z", "43.34Z", "43.91A", "43.91B", "43.99C", "71.12B"],
        "mots": ["batiment", "btp", "chantier", "travaux", "macon", "electric", "plomb", "chauffag", "peintre",
                 "menuisi", "couvreu", "charpent"]},
    "industrie": {
        "libelle": "Industrie et maintenance",
        "rome": ["H1404", "H2102", "H2902", "H2903", "H2909", "H2913", "I1304", "I1309", "I1310"],
        "naf": ["10", "11", "13", "14", "15", "16", "17", "18", "20", "21", "22", "23", "24", "25", "26", "27", "28",
                "29", "30", "31", "32", "33"],
        "naf_annuaire": ["10.71A", "22.29A", "25.11Z", "25.50A", "25.61Z", "25.62A", "25.62B", "28.22Z", "28.29B",
                         "33.12Z", "33.14Z", "33.20A", "33.20B", "33.20D"],
        "mots": ["maintenance", "industri", "usin", "soud", "chaudronn", "mecanic", "product", "technicien",
                 "operat", "qualite", "methodes"]},
    "automobile": {
        "libelle": "Automobile",
        "rome": ["I1604", "I1606", "I1607", "D1404"],
        "naf": ["45"],
        "naf_annuaire": ["45.11Z", "45.19Z", "45.20A", "45.20B", "45.31Z", "45.32Z", "45.40Z"],
        "mots": ["auto", "mecanic", "carross", "vehicul", "moto"]},
    "logistique": {
        "libelle": "Transport et logistique",
        "rome": ["N1103", "N1105", "N1201", "N1202", "N1301", "N1303", "N4101", "N4105"],
        "naf": ["49", "50", "51", "52", "53"],
        "naf_annuaire": ["49.31Z", "49.39A", "49.41A", "49.41B", "49.42Z", "52.10A", "52.10B", "52.29A", "52.29B",
                         "53.20Z"],
        "mots": ["logisti", "transport", "magasin", "chauffeu", "conducteu", "livr", "prepar", "supply", "affret",
                 "approvision"]},
    "restauration": {
        "libelle": "Hôtellerie, restauration et métiers de bouche",
        "rome": ["D1101", "D1102", "D1103", "D1104", "G1501", "G1602", "G1603", "G1703", "G1803"],
        "naf": ["10.13B", "10.71", "47.2", "55", "56"],
        "naf_annuaire": ["10.13B", "10.71C", "10.71D", "47.22Z", "47.24Z", "55.10Z", "56.10A", "56.10C", "56.21Z",
                         "56.29A", "56.30Z"],
        "mots": ["cuisin", "serveu", "restaurat", "hotel", "recept", "boulang", "patiss", "bouch", "charcut",
                 "barman", "commis"]},
    "sante": {
        "libelle": "Santé et social",
        "rome": ["J1303", "J1304", "J1307", "J1501", "J1506", "K1202", "K1207", "K1302", "K1303"],
        "naf": ["47.73", "75", "85.1", "86", "87", "88"],
        "naf_annuaire": ["47.73Z", "75.00Z", "86.10Z", "86.21Z", "86.23Z", "86.90B", "87.10A", "87.10B", "87.10C",
                         "87.30A", "87.30B", "87.90A", "88.10A", "88.10B", "88.91A", "88.91B", "88.99B"],
        "mots": ["soign", "infirm", "sante", "medic", "social", "educat", "enfan", "pharmac", "accompagn"]},
    "beaute": {
        "libelle": "Coiffure et esthétique",
        "rome": ["D1202", "D1208"],
        "naf": ["47.75", "96.02", "96.04"],
        "naf_annuaire": ["47.75Z", "96.02A", "96.02B", "96.04Z"],
        "mots": ["coiff", "esthet", "beaute", "barbier", "spa"]},
    "espaces_verts": {
        "libelle": "Espaces verts et agriculture",
        "rome": ["A1202", "A1203", "A1416", "D1209"],
        "naf": ["01", "02", "46.2", "47.76", "81.3"],
        "naf_annuaire": ["01.13Z", "01.21Z", "01.30Z", "01.50Z", "46.22Z", "47.76Z", "81.30Z"],
        "mots": ["espaces verts", "paysag", "jardin", "agric", "horticol", "viti", "elevage", "vegeta"]},
}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par metiers.nom
from .cases import cases  # noqa: E402,F401
from .choisis import choisis  # noqa: E402,F401
from .hors_domaine import hors_domaine  # noqa: E402,F401
from .modifications import modifications  # noqa: E402,F401

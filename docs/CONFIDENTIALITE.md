# Politique de confidentialité de LMAgent

En vigueur au 19 décembre 2026.

## L'essentiel

LMAgent fonctionne sur votre ordinateur. **Les éditeurs ne reçoivent aucune de vos données** : ils n'ont pas de serveur, et
l'application ne contient ni publicité, ni mesure d'audience, ni envoi de statistiques.

## Les données gardées sur votre ordinateur

- votre profil, vos coordonnées, votre signature, votre CV et vos pièces jointes ;
- le tableau de suivi : entreprises, contacts, dates, réponses reçues, notes ;
- les lettres, les réponses aux formulaires et les rapports ;
- vos relations LinkedIn, si vous importez vous-même votre export ;
- vos réglages, dont les accès à votre messagerie et à La Bonne Alternance, et les journaux de fonctionnement.

La version installée les range dans `%APPDATA%\LMAgent`, et les gros fichiers d'IA dans `%LOCALAPPDATA%\LMAgent`.

**Sécurité :** l'interface n'est accessible que depuis votre ordinateur et demande un mot de passe, enregistré sous forme
hachée. Le mot de passe d'application de la messagerie et le jeton La Bonne Alternance sont chiffrés par Windows
(DPAPI) et liés à votre session : une copie des réglages ne permet pas de les lire ailleurs. Un programme lancé dans votre
session pourrait le faire : protégez-la, et ne partagez pas ce dossier (vos autres données n'y sont pas chiffrées).

## L'intelligence artificielle

Les textes sont écrits par un modèle exécuté sur votre ordinateur, ou sur un autre ordinateur que vous avez vous-même
configuré. Votre profil et le contenu utile de vos mails lui sont donnés pour écrire les lettres et classer les réponses.
LMAgent ne les envoie à aucun service d'IA en ligne et ne s'en sert pas pour entraîner un modèle.

## Ce qui sort de votre ordinateur

LMAgent contacte les services ci-dessous seulement quand la fonction correspondante sert. Comme pour toute connexion à
Internet, chacun voit votre adresse IP.

| Service | Ce qui est transmis | Pourquoi |
|---|---|---|
| Votre messagerie (Outlook, Gmail ou autre) | vos identifiants de messagerie, les brouillons | lire les réponses et déposer les brouillons |
| La Bonne Alternance | votre jeton, les métiers et les lieux recherchés | trouver des offres et des entreprises |
| La Bonne Boîte (France Travail), si vous l'activez | l'identifiant et la clé de votre application francetravail.io, les métiers (codes ROME) et les points de départ recherchés | trouver des entreprises qui recrutent souvent pour vos métiers |
| Annuaire des entreprises, geo.api.gouv.fr, Base Adresse Nationale (services publics) | activités, lieux, adresses d'entreprises | trouver et situer des entreprises |
| DuckDuckGo | nom et ville d'une entreprise | trouver son site |
| Sites des entreprises | aucune donnée sur vous en dehors de la connexion | y chercher une adresse de contact |
| GitHub | numéro de version de LMAgent | chercher les mises à jour (au démarrage puis toutes les 6 h), les télécharger et, sur certains PC, un composant d'IA |
| Hugging Face | nom du modèle demandé | télécharger le modèle d'IA de certains PC |

D'autres pages (Google, LinkedIn, formulaires de candidature) s'ouvrent dans votre navigateur quand vous cliquez dessus.
Si vous utilisez l'agent en chat, il peut aussi ouvrir les pages web utiles à votre demande. LM Studio, installé à part, a sa
propre politique de confidentialité. Les candidatures ne partent que lorsque **vous** les envoyez.

## L'extension de navigateur

Elle est facultative. Elle remplit des formulaires avec les données de LMAgent, sur la page de La Bonne Alternance, sur une
page ouverte depuis LMAgent ou quand vous cliquez sur son icône. Elle ne lit aucun cookie et n'envoie jamais le formulaire.

## Les données des recruteurs

LMAgent peut noter les coordonnées professionnelles trouvées sur les sites des entreprises ou dans vos échanges. Elles
restent sur votre ordinateur et ne doivent servir qu'à votre recherche. Si un recruteur vous demande de ne plus être
contacté ou d'être effacé, supprimez-le de votre suivi.

## Durée et suppression

Vos données restent sur votre ordinateur tant que vous ne les supprimez pas. La désinstallation ne les efface pas : pour tout
supprimer, effacez ensuite les dossiers `%APPDATA%\LMAgent` et `%LOCALAPPDATA%\LMAgent`, ainsi que les brouillons restés
dans votre messagerie.

## Si vous nous écrivez

Les éditeurs reçoivent alors votre adresse et votre message. Ils servent seulement à vous répondre et ne sont pas transmis à
d'autres. Un message publié sur la page GitHub du projet est public : n'y mettez pas de données personnelles.

Vous pouvez demander à voir, corriger ou effacer ces échanges : gossotjeanbaptiste@gmail.com. Vous pouvez aussi adresser une
réclamation à la [CNIL](https://www.cnil.fr). Pour les données gardées sur votre ordinateur, vous avez déjà la main : les
éditeurs n'y ont pas accès.

## Évolution

Cette page est mise à jour quand LMAgent contacte un nouveau service ou traite de nouvelles données. Les versions
précédentes restent visibles dans l'historique du [dépôt](https://github.com/gossotjeanbaptiste/LMAgent).

Voir aussi : [conditions générales d'utilisation](CGU.md) · [mentions légales](MENTIONS_LEGALES.md)

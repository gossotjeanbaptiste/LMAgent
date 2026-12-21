<p align="center"><img src="web/static/logo-wide.png" alt="LMAgent" width="320"></p>

<h3 align="center">Ta recherche d'alternance, de stage ou d'emploi en pilote automatique.<br>Sans qu'aucun mail ne parte sans toi.</h3>

<p align="center">
  <a href="https://github.com/gossotjeanbaptiste/LMAgent/releases/latest"><img src="https://img.shields.io/github/v/release/gossotjeanbaptiste/LMAgent?label=version&color=534ab7" alt="Dernière version"></a>
  <img src="https://img.shields.io/badge/Windows-10%20%7C%2011-534ab7" alt="Windows 10 et 11">
  <img src="https://img.shields.io/badge/IA-100%20%25%20locale-534ab7" alt="IA 100 % locale">
  <a href="LICENSE.md"><img src="https://img.shields.io/badge/licence-PolyForm%20Noncommercial-534ab7" alt="Licence"></a>
</p>

<p align="center">
  <a href="https://github.com/gossotjeanbaptiste/LMAgent/releases/latest"><b>⬇️ Télécharger LMAgent</b></a> ·
  <a href="docs/GUIDE.md">Guide de démarrage</a> ·
  <a href="docs/MANUEL.md">Mode d'emploi complet</a>
</p>

<p align="center"><img src="docs/visuel.png" alt="Aperçu de LMAgent" width="800"></p>

---

Chercher une alternance, un stage ou un emploi, c'est des dizaines d'entreprises à trouver, autant de lettres à écrire, des réponses à
surveiller et des relances qu'on oublie. **LMAgent fait tout ce travail à ta place**, chaque jour, avec une IA qui
tourne **sur ton propre PC**. Toi, tu relis et tu cliques sur « Envoyer ».

## ✨ Pourquoi LMAgent

- **🧰 Pour ton métier et ton contrat.** Informatique, commerce, comptabilité, bâtiment, restauration, santé… : coche un
  ou plusieurs des 14 domaines, puis alternance, stage, CDD ou CDI (plusieurs à la fois si tu veux). La recherche, les
  lettres et les relances s'adaptent.
- **🔒 Ton IA, chez toi.** Le modèle tourne dans LM Studio, sur ton ordinateur : ton profil, tes lettres et tes mails
  ne passent par aucun service d'IA en ligne. Pas d'abonnement, pas de quota.
- **✋ Toujours toi qui envoies.** LMAgent dépose ses lettres en **brouillon** dans ta messagerie. Rien ne part sans
  que tu l'aies relu.
- **✍️ Des lettres qui te ressemblent.** Chaque lettre part de ton profil, de l'activité réelle de l'entreprise et de
  tes consignes (« ce que tu ne veux pas dans tes mails »). Pas de secteur inventé, pas de formule creuse.
- **📈 Rien ne se perd.** Chaque candidature, réponse et relance est notée dans ton tableau de suivi, que tu peux
  ouvrir dans Excel et exporter d'un clic.

## 🚀 Ce qu'il fait pour toi

| | Étape | Ce que LMAgent fait |
|---|---|---|
| 🔎 | **Trouver** | Cherche les entreprises de ton domaine autour de tes villes (Annuaire des entreprises, tes alertes emploi reçues par mail, ta propre liste, et La Bonne Alternance si tu cherches une alternance), écarte celles hors de ton domaine et trouve leur adresse de contact sur leur site. |
| ✍️ | **Écrire** | Rédige une lettre personnalisée pour chacune, ainsi que les réponses aux questions des formulaires La Bonne Alternance. |
| 📥 | **Préparer** | Dépose le mail en brouillon dans **Outlook** ou **Gmail**, ou prépare le formulaire en ligne : l'extension LMAgent le préremplit dans ton navigateur. |
| 👀 | **Suivre** | Lit les réponses dans ta messagerie et les classe toute seule : entretien, refus, demande de disponibilités, réponse positive… |
| 🔁 | **Relancer** | Prépare la relance au bon moment pour les entreprises qui n'ont pas répondu. |
| 📊 | **Faire le point** | Tableau de bord, statistiques et **rapport rédigé par l'IA**, pour toi ou prêt à rendre à ton école. |

Tout se pilote depuis une **interface web locale** (ton navigateur, rien en ligne). Lance une **routine** quand tu
veux, ou programme-la chaque matin : tu retrouves tes brouillons prêts à relire et une notification quand c'est fini.

## 🧭 Une interface pensée pour le quotidien

- **Tableau de bord** : envois de la semaine, taux de réponse, entretiens, relances à faire.
- **À postuler** : toutes les candidatures prêtes, regroupées par type, avec la lettre à copier et le formulaire
  prérempli en un clic.
- **Suivi** : ton tableau complet, modifiable, importable depuis un tableau tenu ailleurs et exportable en `.xlsx`.
- **Sans adresse ?** Exporte les entreprises pour une IA en ligne, réimporte les adresses qu'elle a trouvées :
  les brouillons se réadressent tout seuls.
- **Routines** : avancement en direct, file d'attente, programmation à plusieurs heures.
- Thème clair ou sombre, **FAQ** intégrée, assistant de premier lancement.

## ⚡ Installation en 3 étapes

1. **Télécharge** `LMAgent-X.Y.Z.msi` dans les [versions publiées](https://github.com/gossotjeanbaptiste/LMAgent/releases/latest)
   et lance-le. Pas besoin de droits administrateur.
2. **Installe [LM Studio](https://lmstudio.ai)** et télécharges-y un modèle : `qwen/qwen3.5-9b` est proposé par
   défaut, mais tu choisis celui qui convient à ton PC.
3. **Ouvre LMAgent** : un assistant te guide (messagerie, contrat, métiers, villes, profil, CV) en quelques minutes.

Ensuite, LMAgent **se met à jour tout seul**. Tes données restent dans ton dossier `%APPDATA%\LMAgent`, jamais
touchées par une mise à jour.

👉 Pas à pas détaillé : [guide de démarrage](docs/GUIDE.md).

## 💻 Ce qu'il te faut

- **Windows 10 ou 11.**
- **Outlook classique** ou un compte **Gmail** (avec un mot de passe d'application).
- **Un PC capable de faire tourner un modèle local.** LMAgent utilise au mieux ce que tu as : carte graphique
  (NVIDIA, AMD, Intel Arc), **NPU** des processeurs Intel Core Ultra, ou à défaut le processeur.
- **Optionnel : un deuxième PC plus puissant** (« la tour ») qui fait le travail de l'IA à distance, par Tailscale.
  LMAgent le réveille, l'utilise et le remet en veille. Voir le [guide de la tour](docs/GUIDE_TOUR.md).

## ❓ Questions fréquentes

<details><summary><b>Est-ce que LMAgent envoie des mails à ma place ?</b></summary>

Non, jamais. Il ne fait que des **brouillons** : tu relis, tu modifies si besoin, et tu envoies toi-même.
</details>

<details><summary><b>Mes données partent-elles sur Internet ?</b></summary>

L'IA tourne sur ton PC (ou sur ta tour) : tes lettres et ton profil ne sont envoyés à aucun service d'IA. LMAgent
consulte seulement des sources publiques pour trouver les entreprises (La Bonne Alternance, Annuaire des entreprises,
sites des entreprises) et ta propre messagerie. L'interface n'est accessible que depuis ton ordinateur, protégée par
un mot de passe.
</details>

<details><summary><b>Ça marche hors de l'informatique et de l'alternance ?</b></summary>

Oui : choisis tes métiers et tes contrats dans l'assistant ou dans Paramètres. Deux limites à connaître : La Bonne
Alternance ne propose que des alternances (pour un stage, un CDD ou un CDI, LMAgent s'appuie sur l'Annuaire des
entreprises, tes alertes emploi et ta liste), et certains secteurs recrutent surtout par des plateformes : tu y
trouveras moins d'adresses mail.
</details>

<details><summary><b>Quel modèle choisir ?</b></summary>

Un modèle de 7 à 9 milliards de paramètres (« 7B », « 9B ») tient dans 8 Go de mémoire vidéo ; sur un PC plus modeste,
un modèle 3B ou 4B. Prends un modèle qui écrit bien en français : `qwen/qwen3.5-9b`, celui testé avec LMAgent, est
proposé par défaut. L'assistant explique comment choisir et ajouter le tien dans LM Studio.
</details>

<details><summary><b>Je suis déjà en pleine recherche, je dois tout recommencer ?</b></summary>

Non : importe ton tableau de suivi actuel (Excel, LibreOffice, CSV…). Les colonnes sont reconnues d'après leur nom
et les entreprises déjà contactées ne seront pas recontactées.
</details>

<details><summary><b>C'est gratuit ?</b></summary>

Oui, pour un usage **non commercial** : ta recherche d'emploi, de stage ou d'alternance, ton école, une association…
</details>

## 📚 Documentation

- [Guide de démarrage](docs/GUIDE.md) : installation et configuration pas à pas.
- [Mode d'emploi complet](docs/MANUEL.md) : chaque page, chaque réglage, le fonctionnement en détail, le code source.
- [Guide de la tour](docs/GUIDE_TOUR.md) : utiliser un deuxième PC pour l'IA.
- [Historique des versions](docs/CHANGELOG.md).
- [Conditions d'utilisation](docs/CGU.md) · [Mentions légales](docs/MENTIONS_LEGALES.md) · [Politique de confidentialité](docs/CONFIDENTIALITE.md).

## 📄 Licence

LMAgent est distribué sous la **PolyForm Noncommercial License 1.0.0** ([`LICENSE.md`](LICENSE.md)) : tu peux
l'utiliser, le modifier et le partager gratuitement pour un usage non commercial, en transmettant la licence et la
ligne « Required Notice » avec chaque copie. Tout usage commercial est interdit sans accord des auteurs.

Auteurs : **Jean-Baptiste GOSSOT**, qui a eu l'idée du projet et l'a lancé, et **Ethan WISS**.

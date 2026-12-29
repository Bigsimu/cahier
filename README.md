# Cahier au stylet

Application de notes manuscrites pour tablette, installable depuis Chrome et utilisable sans réseau.

- Notes rangées par dossiers, pages blanches ou PDF à annoter.
- Gestes : gribouiller pour effacer, double tap pour changer d'outil, tenir la pointe pour une forme nette.
- Entourer une zone l'envoie à Claude, ou pose un repère sans réseau.

- Scanner : photo redressée, blanchie et assemblée en PDF.
- Copie automatique, si elle est activée, vers un dépôt GitHub privé séparé, où Claude lit `a-ranger.json` et écrit `rangement.json`.
- Jetable : exos, boosts, feuilles de rappel et brouillons, avec énoncé, correction et indices de Claude à côté de la page. Les pages s'effacent 7 jours après la fin, le bilan reste.

### Jetable

Dans le dépôt privé : `jetable/seances/<id>.json`, `jetable/bilans/<id>.json`, `jetable/profil.json`. Une séance porte l'identifiant de sa note.

Claude répond par l'appli Claude (partage, puis réponse collée), par une clé API, ou par le relais. Avec le relais, chaque demande est une étiquette `q-<id>` avec une version publiée (`demande.md` et images) dans le dépôt privé ; la réponse est attendue dans `reponse.md` sur la branche `claude/r-<id>`, puis tout est effacé.

Ce dépôt ne contient que le code, jamais les notes.

## Modifier

Le code se trouve dans `source/index.html`. Après une modification :

    pip install cairosvg
    python3 source/build.py

Cette commande régénère `index.html`, le manifeste, les icônes et `sw.js`, qui déclenche la mise à jour sur la tablette.

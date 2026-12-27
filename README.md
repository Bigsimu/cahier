# Cahier au stylet

Application de notes manuscrites pour tablette, installable depuis Chrome et utilisable sans réseau.

- Notes rangées par dossiers, pages blanches ou PDF à annoter.
- Gestes : gribouiller pour effacer, double tap pour changer d'outil, tenir la pointe pour une forme nette.
- Entourer une zone l'envoie à Claude, ou pose un repère sans réseau.

- Scanner : photo redressée, blanchie et assemblée en PDF.
- Copie automatique, si elle est activée, vers un dépôt GitHub privé séparé, où Claude lit `a-ranger.json` et écrit `rangement.json`.

Ce dépôt ne contient que le code, jamais les notes.

## Modifier

Le code se trouve dans `source/index.html`. Après une modification :

    pip install cairosvg
    python3 source/build.py

Cette commande régénère `index.html`, le manifeste, les icônes et `sw.js`, qui déclenche la mise à jour sur la tablette.

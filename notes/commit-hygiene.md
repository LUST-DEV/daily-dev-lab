# Garder un historique Git propre

Un historique lisible aide à comprendre l'évolution d'un projet et à retrouver rapidement l'origine d'un changement.

## Quelques habitudes

- utiliser un message court qui décrit l'action : `add`, `fix`, `docs` ou `refactor` ;
- faire un commit par changement cohérent ;
- vérifier les fichiers avec `git diff --staged` avant de valider ;
- éviter d'ajouter des secrets, fichiers temporaires ou dossiers d'environnement virtuel ;
- préférer des commits petits et faciles à relire.

Un commit n'a pas besoin d'être volumineux pour être utile : une correction documentée ou un test supplémentaire peut déjà améliorer le projet.

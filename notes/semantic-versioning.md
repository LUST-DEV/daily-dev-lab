# Versionnage sémantique en pratique

Le versionnage sémantique suit généralement le format `MAJEUR.MINEUR.CORRECTIF`.

- **Majeur** : changement incompatible avec l'ancienne utilisation.
- **Mineur** : nouvelle fonctionnalité compatible avec l'existant.
- **Correctif** : correction de bug sans changement d'API prévu.

## Exemple

Si un outil passe de `1.4.2` à `1.4.3`, il s'agit normalement d'une correction. Le passage à `1.5.0` indique une fonctionnalité compatible, tandis que `2.0.0` signale qu'une adaptation peut être nécessaire.

## Bon réflexe

Avant de publier une version, noter les changements importants dans un fichier `CHANGELOG.md` et vérifier que le README décrit toujours l'installation et l'utilisation actuelles.

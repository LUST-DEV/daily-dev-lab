# Petites habitudes utiles en ligne de commande

Quelques réflexes simples rendent les scripts et les diagnostics plus fiables.

## Vérifier avant d'agir

Avant de supprimer ou de remplacer un fichier, afficher d'abord le chemin ciblé et vérifier le contenu attendu. Pour une commande risquée, tester d'abord avec une option de simulation quand elle existe.

## Préférer des commandes reproductibles

Documenter les commandes importantes dans un README ou une note permet de refaire l'opération plus tard, sur une autre machine, sans dépendre de l'historique du terminal.

## Capturer le résultat

Pour comprendre un script, conserver un exemple d'entrée et de sortie. Une sortie courte et lisible facilite aussi les tests manuels et le dépannage.

## Garder les scripts autonomes

Un petit script est plus facile à partager lorsqu'il indique ses prérequis, utilise des arguments explicites et retourne un code d'erreur cohérent en cas de problème.

# Quelques codes HTTP utiles

Les codes HTTP indiquent le résultat général d'une requête entre un client et un serveur.

- **200 OK** : la requête a réussi.
- **201 Created** : une ressource a été créée.
- **204 No Content** : la requête a réussi sans contenu à retourner.
- **400 Bad Request** : les données envoyées sont invalides.
- **401 Unauthorized** : une authentification est nécessaire ou invalide.
- **403 Forbidden** : l'accès est refusé malgré une identité connue.
- **404 Not Found** : la ressource demandée n'existe pas.
- **429 Too Many Requests** : le client doit ralentir ses requêtes.
- **500 Internal Server Error** : erreur inattendue côté serveur.

Lors d'un diagnostic, vérifier le code, le corps de la réponse et les journaux serveur plutôt que de se fier uniquement au message affiché dans le navigateur.

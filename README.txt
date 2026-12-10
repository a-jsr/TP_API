TP JSONPlaceholder - fichiers fournis

Installation :
    python -m pip install requests

Lancer les exercices :
    python ex1.py
    python ex2.py
    python ex3.py
    python ex4.py
    python ex5.py

Client blog :
    python blog.py lire 5
    python blog.py creer "Titre" "Contenu"
    python blog.py modifier 5 "Nouveau titre"
    python blog.py supprimer 5

Mini-projet :
    python rapport.py                 # crée CSV et JSON
    python rapport.py --user 3       # rapport utilisateur 3
    python rapport.py --format csv   # uniquement CSV
    python rapport.py --format json  # uniquement JSON

Exercice 2 : la méthode A effectue 10 appels et subit donc plus de latence réseau.
La méthode B ne fait qu'un appel, puis le filtrage est réalisé localement, ce qui est généralement plus rapide.

Exercice 3 : 3 requêtes HTTP (/users, /posts, /comments).
Exercice 6 : 5 requêtes HTTP (/users, /posts, /comments, /todos, /albums), donc moins que la limite de 6.

Exercice 4 : POST renvoie normalement 201 Created, car une ressource vient d'être créée.
PUT remplace la ressource et les champs omis ne sont pas conservés dans la représentation renvoyée.
PATCH ne modifie que les champs transmis. DELETE renvoie normalement 200 ou 204 selon l'API ; JSONPlaceholder renvoie 200 avec un objet vide.
Les écritures JSONPlaceholder sont simulées et ne sont pas persistées.

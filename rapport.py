import argparse
import csv
import json
import sys
import requests
import api

def construire_rapport():
    # 5 requêtes HTTP au total : une par route utilisée.
    users = api.get_json("users")
    posts = api.get_json("posts")
    comments = api.get_json("comments")
    todos = api.get_json("todos")
    albums = api.get_json("albums")

    posts_par_user = {}
    commentaires_par_post = {}
    todos_par_user = {}
    albums_par_user = {}

    for post in posts:
        posts_par_user[post["userId"]] = posts_par_user.get(post["userId"], 0) + 1
    for comment in comments:
        commentaires_par_post[comment["postId"]] = commentaires_par_post.get(comment["postId"], 0) + 1
    for todo in todos:
        stats = todos_par_user.setdefault(todo["userId"], [0, 0])
        stats[0] += 1
        stats[1] += int(todo["completed"])
    for album in albums:
        albums_par_user[album["userId"]] = albums_par_user.get(album["userId"], 0) + 1

    rapport = []
    for user in users:
        uid = user["id"]
        nb_taches, nb_terminees = todos_par_user.get(uid, [0, 0])
        nb_commentaires = sum(
            commentaires_par_post.get(post["id"], 0)
            for post in posts if post["userId"] == uid
        )
        taux = round(nb_terminees / nb_taches * 100, 1) if nb_taches else 0.0
        rapport.append({
            "id": uid,
            "nom": user["name"],
            "ville": user["address"]["city"],
            "articles": posts_par_user.get(uid, 0),
            "commentaires_recus": nb_commentaires,
            "taches": nb_taches,
            "taux_termine": taux,
            "albums": albums_par_user.get(uid, 0),
        })
    return rapport

def exporter_csv(donnees, chemin="rapport.csv"):
    champs = ["id", "nom", "ville", "articles", "commentaires_recus",
              "taches", "taux_termine", "albums"]
    with open(chemin, "w", newline="", encoding="utf-8") as fichier:
        writer = csv.DictWriter(fichier, fieldnames=champs)
        writer.writeheader()
        writer.writerows(donnees)

def exporter_json(donnees, chemin="rapport.json"):
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, ensure_ascii=False, indent=4)

def main():
    parser = argparse.ArgumentParser(description="Rapport d'activité JSONPlaceholder")
    parser.add_argument("--user", type=int, help="Ne garder que cet utilisateur")
    parser.add_argument("--format", choices=["csv", "json"], help="Format à générer (par défaut : les deux)")
    args = parser.parse_args()

    try:
        donnees = construire_rapport()
    except (requests.exceptions.RequestException, ValueError) as erreur:
        print(f"API inaccessible ou réponse invalide : {erreur}")
        sys.exit(1)

    donnees.sort(key=lambda ligne: ligne["commentaires_recus"], reverse=True)
    if args.user is not None:
        donnees = [ligne for ligne in donnees if ligne["id"] == args.user]
        if not donnees:
            print(f"Utilisateur {args.user} introuvable.")
            sys.exit(1)

    if args.format in (None, "csv"):
        exporter_csv(donnees)
        print("Fichier rapport.csv créé.")
    if args.format in (None, "json"):
        exporter_json(donnees)
        print("Fichier rapport.json créé.")

    if donnees:
        plus_actif = max(donnees, key=lambda ligne: ligne["articles"] + ligne["commentaires_recus"] + ligne["taches"] + ligne["albums"])
        moyenne = sum(ligne["taux_termine"] for ligne in donnees) / len(donnees)
        print("Utilisateur le plus actif :", plus_actif["nom"])
        print(f"Moyenne du taux de tâches terminées : {moyenne:.1f}%")
    print("Nombre total de requêtes HTTP envoyées :", api.nombre_requetes())

if __name__ == "__main__":
    main()

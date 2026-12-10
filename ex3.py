import requests
from collections import Counter, defaultdict

BASE_URL = "https://jsonplaceholder.typicode.com"

def charger(route):
    response = requests.get(f"{BASE_URL}/{route}", timeout=2)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    # Version optimisée : 3 requêtes HTTP au total (/users, /posts, /comments).
    users = charger("users")
    posts = charger("posts")
    comments = charger("comments")

    users_by_id = {u["id"]: u for u in users}
    posts_by_id = {p["id"]: p for p in posts}
    posts_by_user = defaultdict(list)
    comments_by_post = defaultdict(list)

    for post in posts:
        posts_by_user[post["userId"]].append(post)
    for comment in comments:
        comments_by_post[comment["postId"]].append(comment)

    def afficher_article(post_id):
        post = posts_by_id.get(post_id)
        if post is None:
            print(f"Article {post_id} introuvable.")
            return
        auteur = users_by_id[post["userId"]]["name"]
        print("Titre   :", post["title"])
        print("Auteur  :", auteur)
        print("Comment.:", len(comments_by_post[post_id]))

    print("Article 1 :")
    afficher_article(1)

    # Total des commentaires reçus par les articles de chaque auteur
    totaux = {}
    for user_id, user_posts in posts_by_user.items():
        totaux[user_id] = sum(len(comments_by_post[p["id"]]) for p in user_posts)
    meilleur_id = max(totaux, key=totaux.get)
    print(f"\\nAuteur le plus commenté : {users_by_id[meilleur_id]['name']} ({totaux[meilleur_id]} commentaires)")

    # Domaines des commentateurs des articles de l'utilisateur 1
    domaines = set()
    ids_posts_user1 = {p["id"] for p in posts_by_user[1]}
    for comment in comments:
        if comment["postId"] in ids_posts_user1:
            email = comment["email"]
            if "@" in email:
                domaines.add(email.rsplit("@", 1)[1].lower())
    print("\\nDomaines des commentateurs des articles de l'utilisateur 1 :")
    for domaine in sorted(domaines):
        print(domaine)

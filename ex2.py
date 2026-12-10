import requests
import time

BASE_URL = "https://jsonplaceholder.typicode.com"

def pourcentage(todos):
    total = len(todos)
    return (sum(t["completed"] for t in todos) / total * 100) if total else 0

if __name__ == "__main__":
    # Toutes les tâches de l'utilisateur 5
    reponse = requests.get(f"{BASE_URL}/todos",
                           params={"userId": 5}, timeout=2)
    reponse.raise_for_status()
    print("URL appelée :", reponse.url)
    taches = reponse.json()
    terminees = sum(t["completed"] for t in taches)
    print(f"Utilisateur 5 : {terminees} terminées, {len(taches)-terminees} non terminées")

    # Méthode A : 10 requêtes filtrées
    debut = time.perf_counter()
    resultats_a = {}
    for user_id in range(1, 11):
        r = requests.get(f"{BASE_URL}/todos",
                         params={"userId": user_id}, timeout=2)
        r.raise_for_status()
        resultats_a[user_id] = pourcentage(r.json())
    temps_a = time.perf_counter() - debut

    # Méthode B : une requête, puis regroupement en Python
    debut = time.perf_counter()
    r = requests.get(f"{BASE_URL}/todos", timeout=2)
    r.raise_for_status()
    toutes = r.json()
    groupes = {user_id: [] for user_id in range(1, 11)}
    for todo in toutes:
        groupes.setdefault(todo["userId"], []).append(todo)
    resultats_b = {uid: pourcentage(liste) for uid, liste in groupes.items()}
    temps_b = time.perf_counter() - debut

    print("\\nTaux de tâches terminées :")
    for uid in sorted(resultats_b):
        print(f"Utilisateur {uid}: méthode A={resultats_a.get(uid, 0):.1f}% | méthode B={resultats_b[uid]:.1f}%")
    print(f"Temps méthode A (10 appels) : {temps_a:.4f} s")
    print(f"Temps méthode B (1 appel)  : {temps_b:.4f} s")
    print("La méthode A effectue davantage d'allers-retours réseau, donc elle est généralement plus lente.")
    print("La méthode B transfère toutes les tâches en une fois puis fait le regroupement localement.")

    # Articles 11 à 20 : page 2 avec 10 éléments par page
    r = requests.get(f"{BASE_URL}/posts",
                     params={"_limit": 10, "_page": 2}, timeout=2)
    r.raise_for_status()
    print("\\nArticles 11 à 20 :")
    for post in r.json():
        print(f'[{post["id"]}] {post["title"]}')

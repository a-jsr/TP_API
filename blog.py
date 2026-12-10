import sys
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
HEADERS = {"Content-Type": "application/json; charset=UTF-8"}

def main():
    if len(sys.argv) < 2:
        print('Commandes : lire ID | creer "Titre" "Contenu" | modifier ID "Titre" | supprimer ID')
        return

    commande = sys.argv[1]
    try:
        if commande == "lire" and len(sys.argv) == 3:
            r = requests.get(f"{BASE_URL}/posts/{sys.argv[2]}", headers=HEADERS, timeout=2)
        elif commande == "creer" and len(sys.argv) == 4:
            r = requests.post(f"{BASE_URL}/posts",
                              json={"title": sys.argv[2], "body": sys.argv[3], "userId": 1},
                              headers=HEADERS, timeout=2)
        elif commande == "modifier" and len(sys.argv) == 4:
            r = requests.patch(f"{BASE_URL}/posts/{sys.argv[2]}",
                               json={"title": sys.argv[3]}, headers=HEADERS, timeout=2)
        elif commande == "supprimer" and len(sys.argv) == 3:
            r = requests.delete(f"{BASE_URL}/posts/{sys.argv[2]}", headers=HEADERS, timeout=2)
        else:
            print("Arguments incorrects.")
            return
        print("Statut :", r.status_code)
        print("Réponse :", r.text)
        print("Content-Type envoyé :", r.request.headers.get("Content-Type"))
    except requests.exceptions.RequestException as erreur:
        print("Erreur API :", erreur)

if __name__ == "__main__":
    main()

import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def get_user(user_id):
    try:
        r = requests.get(f"{BASE_URL}/users/{user_id}", timeout=2)
        r.raise_for_status()
        return r.json()
    except requests.exceptions.HTTPError:
        if r.status_code == 404:
            print(f"Utilisateur {user_id} introuvable (404).")
            return None
        print("Erreur HTTP :", r.status_code)
        return None
    except requests.exceptions.Timeout:
        print("La requête a dépassé le délai maximal.")
        return None
    except requests.exceptions.ConnectionError:
        print("Impossible de joindre le serveur.")
        return None

def appel_api(url, tentatives=3):
    """Effectue 1 appel initial puis jusqu'à 'tentatives' nouvelles tentatives."""
    for essai in range(tentatives + 1):
        try:
            r = requests.get(url, timeout=2)
            if 500 <= r.status_code <= 599:
                if essai == tentatives:
                    r.raise_for_status()
                attente = 2 ** essai  # 1 s, 2 s, 4 s...
                print(f"Erreur serveur {r.status_code}, nouvel essai dans {attente} s.")
                time.sleep(attente)
                continue
            r.raise_for_status()  # Un 404 est levé et n'est pas retenté.
            return r
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout) as erreur:
            if essai == tentatives:
                print("Échec après plusieurs tentatives :", erreur)
                return None
            attente = 2 ** essai
            print(f"Erreur réseau, nouvel essai dans {attente} s.")
            time.sleep(attente)
        except requests.exceptions.HTTPError as erreur:
            print("Erreur HTTP (pas de nouvelle tentative) :", erreur)
            return None
    return None

if __name__ == "__main__":
    r = requests.get(f"{BASE_URL}/users/999", timeout=2)
    print("GET /users/999 :", r.status_code, r.json())
    print("get_user(999) :", get_user(999))

    try:
        requests.get("https://jsonplaceholder.invalid", timeout=2)
    except requests.exceptions.ConnectionError:
        print("Connexion impossible : domaine inexistant.")

    try:
        requests.get(f"{BASE_URL}/users/1", timeout=0.000001)
    except requests.exceptions.Timeout:
        print("Délai dépassé (timeout).")

    print("\\nTest appel_api :")
    resultat = appel_api(f"{BASE_URL}/users/1")
    if resultat:
        print(resultat.json())

    print("\\nTableau récapitulatif :")
    print("Ressource introuvable | HTTP 404 | Afficher un message, retourner None, ne pas réessayer.")
    print("Serveur injoignable    | ConnectionError | Réessayer puis signaler l'échec.")
    print("Réponse trop lente     | Timeout | Réessayer puis signaler le délai dépassé.")
    print("Erreur serveur         | HTTP 5xx | Réessayer avec attente croissante.")

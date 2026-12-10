"""Couche d'accès à JSONPlaceholder : timeout, erreurs et compteur HTTP."""
import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
NB_REQUETES = 0

def get_json(route, params=None, tentatives=3):
    """Retourne le JSON. tentatives = nombre de nouvelles tentatives après l'appel initial."""
    global NB_REQUETES
    url = f"{BASE_URL}/{route.lstrip('/')}"
    for essai in range(tentatives + 1):
        try:
            NB_REQUETES += 1
            response = requests.get(url, params=params, timeout=2)
            if 500 <= response.status_code <= 599:
                if essai == tentatives:
                    response.raise_for_status()
                time.sleep(2 ** essai)
                continue
            response.raise_for_status()
            return response.json()
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
            if essai == tentatives:
                raise
            time.sleep(2 ** essai)
        except requests.exceptions.HTTPError:
            # En particulier, un 404 ne déclenche aucune nouvelle tentative.
            raise
    raise RuntimeError("Échec de l'appel API.")

def nombre_requetes():
    return NB_REQUETES

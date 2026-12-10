import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
HEADERS = {"Content-Type": "application/json; charset=UTF-8"}

if __name__ == "__main__":
    nouvel_article = {"title": "Mon titre", "body": "Mon contenu", "userId": 1}
    r = requests.post(f"{BASE_URL}/posts", json=nouvel_article,
                      headers=HEADERS, timeout=2)
    print("POST :", r.status_code, r.json())
    print("ID attribué :", r.json().get("id"))
    print("En-têtes envoyés :", r.request.headers)

    # PUT remplace la ressource : les champs non envoyés peuvent disparaître.
    r_put = requests.put(f"{BASE_URL}/posts/1",
                         json={"title": "Titre remplacé"},
                         headers=HEADERS, timeout=2)
    print("\\nPUT :", r_put.status_code, r_put.json())

    # PATCH ne modifie que le champ transmis.
    r_patch = requests.patch(f"{BASE_URL}/posts/1",
                             json={"title": "Titre modifié seulement"},
                             headers=HEADERS, timeout=2)
    print("\\nPATCH :", r_patch.status_code, r_patch.json())

    r_delete = requests.delete(f"{BASE_URL}/posts/1",
                               headers=HEADERS, timeout=2)
    print("\\nDELETE :", r_delete.status_code)
    print("Corps :", repr(r_delete.text))

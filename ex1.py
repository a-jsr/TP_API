import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def get_user(user_id):
    response = requests.get(f"{BASE_URL}/users/{user_id}", timeout=2)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    reponse = requests.get(f"{BASE_URL}/users/1", timeout=2)
    reponse.raise_for_status()
    utilisateur = reponse.json()
    print("Type Python :", type(utilisateur).__name__)  # dict
    print("Nom :", utilisateur["name"])
    print("E-mail :", utilisateur["email"])
    print("Ville :", utilisateur["address"]["city"])

    print("\\nUtilisateur via get_user :")
    print(get_user(1))

    print("\\nTous les utilisateurs :")
    utilisateurs = requests.get(f"{BASE_URL}/users", timeout=2).json()
    for user in utilisateurs:
        print(f'[{user["id"]}] {user["name"]} - {user["company"]["name"]}')

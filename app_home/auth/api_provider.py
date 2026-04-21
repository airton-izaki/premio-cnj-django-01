import requests

def autenticar(username, password):
    response = requests.post("URL_API", json={
        "username": username,
        "password": password
    })

    if response.status_code == 200:
        data = response.json()

        return {
            "username": data["username"],
            "unidade": data["unidade"]
        }

    return None
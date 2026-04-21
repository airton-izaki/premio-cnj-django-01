
def Autenticar(username, password):
    usuarios = {
        "admin":    { "senha": "admin123", "unidade": "AGE" },
        "Stark":    { "senha": "admin123", "unidade": "OUV" },
        "Kent":    { "senha": "admin123", "unidade": "SGP" },
    }

    user = usuarios.get(username)

    if user and user["senha"] == password:
        return {
            "username": username,
            "unidade": user["unidade"]
        }

    return None
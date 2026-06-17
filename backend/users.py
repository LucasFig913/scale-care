USERS = {
    "admin": {"password": "scalecare2026", "role": "admin", "name": "Administrador"},
    "gestor": {"password": "hospital123", "role": "gestor", "name": "Gestor RHP"},
}

def authenticate_user(username: str, password: str):
    user = USERS.get(username)
    if not user:
        return None
    # Como é MVP, as senhas estão hardcoded em texto plano
    if user["password"] != password:
        return None
    return {"username": username, **user}

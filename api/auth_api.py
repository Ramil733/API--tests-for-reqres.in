from api.client import APIClient


class AuthAPI:
    """Класс для работы с эндпоинтами /login и /register"""

    def __init__(self, client: APIClient = None):
        self.client = client or APIClient()

    def register(self, email: str, password: str) -> dict:
        """POST /register"""
        payload = {"email": email, "password": password}
        return self.client.post("/register", json=payload)

    def login(self, email: str, password: str) -> dict:
        """POST /login"""
        payload = {"email": email, "password": password}
        return self.client.post("/login", json=payload)
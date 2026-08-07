from api.client import APIClient


class UsersAPI:
    """Класс для работы с эндпоинтами /users"""

    def __init__(self, client: APIClient = None):
        self.client = client or APIClient()

    def get_users(self, page: int = 1) -> dict:
        """GET /users?page={page}"""
        response = self.client.get("/users", params={"page": page})
        return response

    def get_user(self, user_id: int) -> dict:
        """GET /users/{id}"""
        return self.client.get(f"/users/{user_id}")

    def create_user(self, name: str, job: str) -> dict:
        """POST /users"""
        payload = {"name": name, "job": job}
        return self.client.post("/users", json=payload)

    def update_user(self, user_id: int, name: str, job: str) -> dict:
        """PUT /users/{id}"""
        payload = {"name": name, "job": job}
        return self.client.put(f"/users/{user_id}", json=payload)

    def patch_user(self, user_id: int, **fields) -> dict:
        """PATCH /users/{id}"""
        return self.client.patch(f"/users/{user_id}", json=fields)

    def delete_user(self, user_id: int) -> dict:
        """DELETE /users/{id}"""
        return self.client.delete(f"/users/{user_id}")
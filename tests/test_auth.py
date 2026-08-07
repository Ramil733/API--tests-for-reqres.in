import pytest


class TestAuthAPI:
    """Тесты для /login и /register"""

    @pytest.mark.parametrize("email,password,expected_status", [
        ("eve.holt@reqres.in", "pistol", 200),
        ("eve.holt@reqres.in", "", 400),
        ("invalid@reqres.in", "any", 400),
    ])
    def test_login(self, auth_api, email, password, expected_status):
        """Параметризованный тест логина"""
        response = auth_api.login(email, password)
        assert response.status_code == expected_status

        if expected_status == 200:
            assert "token" in response.json()
        else:
            assert "error" in response.json()

    def test_register_success(self, auth_api):
        """Успешная регистрация"""
        response = auth_api.register(
            email="eve.holt@reqres.in",
            password="pistol"
        )
        assert response.status_code == 200
        data = response.json()
        assert "id" in data
        assert "token" in data

    def test_register_unsuccessful(self, auth_api):
        """Негативный тест регистрации (без пароля)"""
        response = auth_api.register(
            email="eve.holt@reqres.in",
            password=""
        )
        assert response.status_code == 400
        assert "Missing password" in response.json()["error"]
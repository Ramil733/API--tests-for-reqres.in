import pytest
from api.client import APIClient
from api.users_api import UsersAPI
from api.auth_api import AuthAPI

@pytest.fixture(scope="session")
def api_client():
    return APIClient()

@pytest.fixture(scope="session")
def users_api(api_client):
    return UsersAPI(api_client)

@pytest.fixture(scope="session")
def auth_api(api_client):
    return AuthAPI(api_client)

@pytest.fixture
def test_user_data():
    return{
        "name": "Вася Пупкин",
        "job": "Хорошая работа"
    }

@pytest.fixture
def created_user(users_api, test_user_data):
    response = users_api.create_user(**test_user_data)
    user_id = response.json().get("id")
    yield user_id
    if user_id:
        try:
            users_api.delete_user(int(user_id))
        except:
            pass
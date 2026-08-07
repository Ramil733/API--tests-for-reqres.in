import pytest
from models.user import User, SingleUserResponse, UsersListResponse, CreateUserResponse

class TestUserApi:

    def test_get_user_list(self,users_api):
        response = users_api.get_users(page=2)
        assert response.status_code == 200

        data = response.json()
        # Валидация через Pydantic
        parsed = UsersListResponse(**data)
        
        assert parsed.page == 2
        assert parsed.per_page == 6
        assert len(parsed.data) > 0
        assert all(isinstance(user.id, int) for user in parsed.data)

    @pytest.mark.parametrize("user_id", [1,2,3,5,10])
    def test_get_single_user(self, users_api, user_id):
        response = users_api.get_user(user_id)
        assert response.status_code == 200

        data = response.json()
        parsed = SingleUserResponse(**data)

        assert parsed.data.id == user_id
        assert parsed.data.email is not None
        assert parsed.data.first_name is not None
        assert parsed.data.last_name is not None
    
    def test_get_user_not_found(self, users_api):
        """Негативный тест: запрос несуществующего пользователя"""
        response = users_api.get_user(999)
        assert response.status_code == 404
        assert response.json() == {}
    
    def test_create_user(self, users_api, test_user_data):
        response = users_api.create_user(**test_user_data)
        assert response.status_code == 201

        data = response.json()
        parsed = CreateUserResponse(**data)

        assert parsed.name == test_user_data["name"]
        assert parsed.job == test_user_data["job"]
        assert parsed.id is not None
        assert parsed.createdAt is not None

    def test_update_user(self, users_api, created_user):
        """Проверяем полное обновление пользователя"""
        new_data = {"name": "Updated Name", "job": "Senior Developer"}
        response = users_api.update_user(created_user, **new_data)
        assert response.status_code == 200

        data = response.json()
        assert data["name"] == new_data["name"]
        assert data["job"] == new_data["job"]
        assert "updatedAt" in data

    def test_patch_user(self, users_api, created_user):
        """Проверяем частичное обновление пользователя"""
        response = users_api.patch_user(created_user, job="Lead Engineer")
        assert response.status_code == 200

        data = response.json()
        assert data["job"] == "Lead Engineer"
        assert "updatedAt" in data

    def test_delete_user(self, users_api):
        """Проверяем удаление пользователя"""
        create_response = users_api.create_user(name="Temp", job="Temporary")
        user_id = create_response.json()["id"]

        delete_response = users_api.delete_user(int(user_id))
        assert delete_response.status_code == 204  
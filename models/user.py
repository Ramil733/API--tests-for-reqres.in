from pydantic import BaseModel
from typing import Optional, List


class User(BaseModel):
    """Модель пользователя для валидации"""
    id: int
    email: str
    first_name: str
    last_name: str
    avatar: Optional[str] = None

    @classmethod
    def from_dict(cls, data: dict) -> "User":
        return cls(**data)


class SingleUserResponse(BaseModel):
    """Ответ GET /users/{id}"""
    data: User
    support: dict


class UsersListResponse(BaseModel):
    """Ответ GET /users"""  
    page: int
    per_page: int
    total: int
    total_pages: int
    data: List[User]
    support: dict


class CreateUserResponse(BaseModel):
    """Ответ POST /users"""
    name: str
    job: str
    id: str
    createdAt: str


class UpdateUserResponse(BaseModel):
    """Ответ PUT/PATCH /users/{id}"""
    name: str
    job: str
    updatedAt: str
import random
import string
from datetime import datetime


def generate_random_string(length: int = 8) -> str:
    """Генерирует случайную строку"""
    letters = string.ascii_letters
    return ''.join(random.choice(letters) for _ in range(length))


def get_timestamp() -> str:
    """Возвращает текущий timestamp для уникальных данных"""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def generate_user_data(prefix: str = "Test") -> dict:
    """Генерирует тестовые данные для пользователя"""
    rand_suffix = generate_random_string(4)
    return {
        "name": f"{prefix} {rand_suffix}",
        "job": f"Engineer_{rand_suffix}"
    }
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    BASE_URL = os.getenv('BASE_URL', 'https://reqres.in')
    API_PREFIX = '/api'
    API_KEY = os.getenv('REQRES_API_KEY', '')
    TIMEOUT = 30
    RETRY_COUNT = 3

    @classmethod
    def get_full_url(cls, endpoint: str) -> str:
        return f"{cls.BASE_URL}{cls.API_PREFIX}{endpoint}"
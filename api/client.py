import requests
from loguru import logger
from config.settings import Settings

class APIClient:
     """Базовый HTTP-клиент с логированием и обработкой ошибок"""
     def __init__(self):
          self.session = requests.Session()
          self.session.headers.update({
               "Content-Type": "application/json",
            "Accept": "application/json"
          })
          if Settings.API_KEY:
               self.session.headers["x-api-key"] = Settings.API_KEY
          self.base_url = Settings.BASE_URL

     def _log_request(self, method: str, url: str, **kwargs):
          logger.info(f"{method.upper()} {url}")
          if "json" in kwargs:
            logger.debug(f"Request body: {kwargs['json']}")
          if "params" in kwargs:
            logger.debug(f"Query params: {kwargs['params']}")

     def _log_reponse(self, response: requests.Response):
          logger.info(f"Response: {response.status_code}")
          if response.text:
               logger.debug(f"Response body: {response.text[:500]}")

     def request(self, method: str, endpoint: str, **kwargs):
          url = f"{self.base_url}{Settings.API_PREFIX}{endpoint}"
          self._log_request(method, url, **kwargs)
          try:
               response = self.session.request(method, url, timeout=Settings.TIMEOUT, **kwargs)
               self._log_reponse(response)
               return response
          except requests.exceptions.Timeout:
               logger.error(f"Timeout on {method} {url}")
               raise
          except requests.exceptions.ConnectionError:
               logger.error(f"Connection error on {method} {url}")
               raise
     
     def get(self, endpoint: str, **kwargs) -> requests.Response:
          return self.request("GET", endpoint, **kwargs)

     def post(self, endpoint: str, **kwargs) -> requests.Response:
          return self.request("POST", endpoint, **kwargs)

     def put(self, endpoint: str, **kwargs) -> requests.Response:
        return self.request("PUT", endpoint, **kwargs)

     def patch(self, endpoint: str, **kwargs) -> requests.Response:
        return self.request("PATCH", endpoint, **kwargs)

     def delete(self, endpoint: str, **kwargs) -> requests.Response:
        return self.request("DELETE", endpoint, **kwargs)
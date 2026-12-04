import logging
import requests
from config import BASE_URL

logger = logging.getLogger(__name__)
logger.setLevel(logging.WARNING)

if not BASE_URL:
    logger.critical("Base URL not set")
    raise ValueError("Base URL not set")

register = f"{BASE_URL}/auth/register"
login = f"{BASE_URL}/auth/login"


class UserService:
    def create_user(self, data):
        response = requests.post(register, json=data)
        if response.status_code >= 500:
            logger.error(f"Status code: {response.status_code}")
        elif response.status_code >= 400:
            logger.warning(f"Status code: {response.status_code}")

        return response

    def login_user(self, data):
        response = requests.post(login, json=data)
        if response.status_code >= 500:
            logger.error(f"Status code: {response.status_code}")
        elif response.status_code >= 400:
            logger.warning(f"Status code: {response.status_code}")
        return response

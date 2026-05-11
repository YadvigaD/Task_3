import requests


class UserCredentials:
    def __init__(self, email, password, name):
        self.email = email
        self.password = password
        self.name = name


class UserApiClient:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()

    def _url(self, path):
        return f"{self.base_url}{path}"

    def create_user(self, credentials):
        payload = {
            "email": credentials.email,
            "password": credentials.password,
            "name": credentials.name,
        }
        response = self.session.post(
            self._url("/api/auth/register"), json=payload, timeout=15
        )
        response.raise_for_status()
        return response.json()

    def login_user(self, credentials):
        payload = {"email": credentials.email, "password": credentials.password}
        response = self.session.post(self._url("/api/auth/login"), json=payload, timeout=15)
        response.raise_for_status()
        return response.json()

    def delete_user(self, access_token):
        response = self.session.delete(
            self._url("/api/auth/user"),
            headers={"Authorization": access_token},
            timeout=15,
        )
        response.raise_for_status()
        return response.json()

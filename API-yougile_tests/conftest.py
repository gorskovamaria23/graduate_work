
import pytest
import requests

BASE_URL = "https://yougile.com/api-v2"


@pytest.fixture(scope="session")
def base_url() -> str:
    return os.getenv("YOUGILE_BASE_URL", BASE_URL)


@pytest.fixture(scope="session")
def credentials() -> dict:
    login = os.getenv("YOUGILE_LOGIN")
    password = os.getenv("YOUGILE_PASSWORD")
    assert login and password, (
        "Задайте переменные окружения YOUGILE_LOGIN и YOUGILE_PASSWORD"
    )
    return {"login": login, "password": password}


@pytest.fixture(scope="session")
def company_id(base_url, credentials) -> str:
    """Кейс 1: получаем список компаний и берём id первой."""
    response = requests.post(f"{base_url}/auth/companies", json=credentials)
    assert response.status_code == 200, (
        f"Ожидался 200, получен {response.status_code}: {response.text}"
    )
    companies = response.json()
    assert isinstance(companies, list) and companies, "Список компаний пуст"
    return companies[0]["id"]


@pytest.fixture(scope="session")
def token(base_url, credentials, company_id) -> str:
    """Получаем API-ключ для последующих кейсов."""
    payload = {**credentials, "companyId": company_id}
    response = requests.post(f"{base_url}/auth/keys", json=payload)
    assert response.status_code in (200, 201), (
        f"Ключ не выдан: {response.status_code}: {response.text}"
    )
    key = response.json().get("key")
    assert key, "В ответе отсутствует поле key"
    return key


@pytest.fixture(scope="session")
def auth_headers(token) -> dict:
    return {"Authorization": f"Bearer {token}"}

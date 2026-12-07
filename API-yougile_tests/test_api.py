import allure
import pytest
import requests
from config import TOKEN, LOGIN, PASSWORD

BASE_URL = "https://ru.yougile.com/api-v2"

MYHEADER = {
    "Authorization": f"Bearer {TOKEN}"
}


@pytest.fixture()
def board_for_deletion():
    """Создается доска для теста и после удаляется"""
    with allure.step("Подготовка: получаем id проекта"):
        resp = requests.get(BASE_URL + '/projects', headers=MYHEADER)
        assert resp.status_code == 200, f"Статус {resp.status_code}: {resp.text}"
        project_id = resp.json()["content"][0]["id"]

    with allure.step("Создать доску"):
        resp = requests.post(
            BASE_URL + '/boards',
            headers=MYHEADER,
            json={"title": "Тестовая доска", "projectId": project_id}
        )
        assert resp.status_code in (200, 201), f"Статус {resp.status_code}: {resp.text}"
        board_id = resp.json()["id"]

    yield board_id

    with allure.step("Очистка: удаляем доску"):
        requests.put(
            BASE_URL + '/boards/' + board_id,
            headers=MYHEADER,
            json={"deleted": True}
        )


@allure.story("Компании")
@allure.title("Получение списка компаний")
@pytest.mark.api
def test_post_companies():
    with allure.step("Отправляем POST /auth/companies с логином и паролем"):
        payload = {
            "login": LOGIN,
            "password": PASSWORD
        }
        resp = requests.post(BASE_URL + '/auth/companies', json=payload)

    with allure.step("Проверяем код ответа и непустой список компаний"):
        assert resp.status_code in (200, 201), f"Статус {resp.status_code}: {resp.text}"
        body = resp.json()
        assert len(body) > 0


@allure.story("Доски")
@allure.title("Получение списка досок")
@pytest.mark.api
def test_get_boards():
    with allure.step("Отправляем GET /boards с токеном авторизации"):
        resp = requests.get(BASE_URL + '/boards', headers=MYHEADER)

    with allure.step("Проверяем код ответа "):
        assert resp.status_code == 200, f"Статус {resp.status_code}: {resp.text}"
        body = resp.json()
        assert 'content' in body
        assert isinstance(body['content'], list)


@allure.story("Доски")
@allure.title("Создание доски")
@pytest.mark.api
def test_create_board():
    with allure.step("Получаем id существующего проекта"):
        resp = requests.get(BASE_URL + '/projects', headers=MYHEADER)
        assert resp.status_code == 200, f"Статус {resp.status_code}: {resp.text}"
        projects = resp.json()["content"]
        assert len(projects) > 0, "Нет ни одного проекта — создать доску нельзя"
        project_id = projects[0]["id"]

    with allure.step("Создаём доску POST /boards"):
        resp = requests.post(
            BASE_URL + '/boards',
            headers=MYHEADER,
            json={"title": "Тестовая доска", "projectId": project_id}
        )

    with allure.step("Проверяем код ответа и id в теле"):
        assert resp.status_code in (200, 201), f"Статус {resp.status_code}: {resp.text}"
        body = resp.json()
        assert "id" in body, f"В ответе нет id доски: {body}"
        board_id = body["id"]

    with allure.step("Удаляем созданную доску"):
        requests.put(
            BASE_URL + '/boards/' + board_id,
            headers=MYHEADER,
            json={"deleted": True}
        )


@allure.story("Доски")
@allure.title("Удаление доски")
@pytest.mark.api
def test_delete_board(board_for_deletion):
    board_id = board_for_deletion

    with allure.step(f"Удаляем доску {board_id} через PUT с deleted=true"):
        resp = requests.put(
            BASE_URL + '/boards/' + board_id,
            headers=MYHEADER,
            json={"deleted": True}
        )

    with allure.step("Проверяем код ответа"):
        assert resp.status_code in (200, 201), f"Статус {resp.status_code}: {resp.text}"


@allure.story("Сотрудники")
@allure.title("Получение списка сотрудников")
@pytest.mark.api
def test_get_users():
    with allure.step("Отправляем GET /users с токеном авторизации"):
        resp = requests.get(BASE_URL + '/users', headers=MYHEADER)

    with allure.step("Проверяем код ответа и поля id, email у сотрудников"):
        assert resp.status_code == 200, f"Статус {resp.status_code}: {resp.text}"
        body = resp.json()
        assert 'content' in body, f"В ответе нет массива content: {body}"
        assert isinstance(body['content'], list)
        for user in body['content']:
            assert 'id' in user, f"У сотрудника нет поля id: {user}"
            assert 'email' in user, f"У сотрудника нет поля email: {user}"


@allure.story("Сотрудники")
@allure.title("Запрос списка сотрудников без токена (негативный кейс)")
@pytest.mark.api
def test_get_users_without_token():
    with allure.step("Отправляем GET /users без заголовка Authorization"):
        resp = requests.get(BASE_URL + '/users')

    with allure.step("Проверяем код 401 и отсутствие списка в ответе"):
        assert resp.status_code == 401, f"Статус {resp.status_code}: {resp.text}"
        body = resp.json()
        assert 'content' not in body, "Без токена список сотрудников не должен возвращаться"


import requests
from config import TOKEN, LOGIN, PASSWORD

BASE_URL = "https://ru.yougile.com/api-v2"

MYHEADER = {
    "Authorization": f"Bearer {TOKEN}"
}

PROJECT_ID = None   
BOARD_ID = None     


def test_post_companies():
    """Получение списка компаний"""
    payload = {
        "login": LOGIN,
        "password": PASSWORD
    }
    resp = requests.post(BASE_URL + '/auth/companies', json=payload)

    assert resp.status_code in (200, 201), f"Статус {resp.status_code}: {resp.text}"
    body = resp.json()
    assert len(body) > 0


def test_get_boards():
    """Получение списка досок"""
    resp = requests.get(BASE_URL + '/boards', headers=MYHEADER)

    assert resp.status_code == 200, f"Статус {resp.status_code}: {resp.text}"
    body = resp.json()
    assert 'content' in body
    assert isinstance(body['content'], list)


def test_create_board():
    """Создание доски """
    global PROJECT_ID, BOARD_ID

    resp = requests.get(BASE_URL + '/projects', headers=MYHEADER)
    assert resp.status_code == 200, f"Статус {resp.status_code}: {resp.text}"
    projects = resp.json()["content"]
    assert len(projects) > 0, "Нет ни одного проекта — создать доску нельзя"
    PROJECT_ID = projects[0]["id"]

    payload = {
        "title": "Тестовая доска",
        "projectId": PROJECT_ID
    }
    resp = requests.post(BASE_URL + '/boards', json=payload, headers=MYHEADER)

    assert resp.status_code in (200, 201), f"Статус {resp.status_code}: {resp.text}"
    body = resp.json()
    assert "id" in body, f"В ответе нет id доски: {body}"
    BOARD_ID = body["id"]


def test_delete_board():
    """Удаление созданной доски """
    resp = requests.put(
        BASE_URL + '/boards/' + BOARD_ID,
        headers=MYHEADER,
        json={"deleted": True}
    )

def test_get_users():
    """Получение списка сотрудников """
    resp = requests.get(BASE_URL + '/users', headers=MYHEADER)

    assert resp.status_code == 200, f"Статус {resp.status_code}: {resp.text}"
    body = resp.json()

def test_get_users_without_token():
    """Запрос списка сотрудников без токена авторизации"""
    resp = requests.get(BASE_URL + '/users')

    assert resp.status_code == 401, f"Статус {resp.status_code}: {resp.text}"
    body = resp.json()
    assert 'content' not in body, "Без токена список сотрудников не должен возвращаться"







"""def create_project(title):
    Создание проекта.
    resp = requests.post(
        BASE_URL + "api-v2/projects",
        headers=MYHEADER,
        json={"title": title}
    )
    return resp.json()["id"]


def delete_project(project_id):
    requests.put(
        BASE_URL + "api-v2/projects/" + project_id,
        headers=MYHEADER,
        json={"deleted": True}
    )


def test_create_board():
    project_id = create_project("Проект для создания доски")

    resp = requests.post(
        BASE_URL + "api-v2/boards",
        headers=MYHEADER,
        json={"title": "Доска для создания", "projectId": project_id}
    )
    body = resp.json()
    board_id = body["id"]

    assert resp.status_code == 201
    assert len(body) > 0

    requests.put(
        BASE_URL + "api-v2/boards/" + board_id,
        headers=MYHEADER,
        json={"deleted": True}
    )
    delete_project(project_id)


def test_get_board_by_id():
    project_id = create_project("Проект для получения доски")

    resp = requests.post(
        BASE_URL + "api-v2/boards",
        headers=MYHEADER,
        json={"title": "Доска для получения", "projectId": project_id}
    )
    body = resp.json()
    board_id = body["id"]

    resp_get = requests.get(
        BASE_URL + "api-v2/boards/" + board_id,
        headers=MYHEADER
    )

    assert resp_get.status_code == 200
    assert resp_get.json()["title"] == "Доска для получения"

    requests.put(
        BASE_URL + "api-v2/boards/" + board_id,
        headers=MYHEADER,
        json={"deleted": True}
    )
    delete_project(project_id)


def test_update_board_by_id():
    project_id = create_project("Проект для обновления доски")

    resp = requests.post(
        BASE_URL + "api-v2/boards",
        headers=MYHEADER,
        json={"title": "Доска для обновления", "projectId": project_id}
    )
    body = resp.json()
    board_id = body["id"]

    resp_put = requests.put(
        BASE_URL + "api-v2/boards/" + board_id,
        headers=MYHEADER,
        json={"title": "Обновлённое название доски"}
    )

    assert resp_put.status_code == 200

    requests.put(
        BASE_URL + "api-v2/boards/" + board_id,
        headers=MYHEADER,
        json={"deleted": True}
    )
    delete_project(project_id)


def test_get_boards_list():
    resp = requests.get(
        BASE_URL + "api-v2/boards",
        headers=MYHEADER
    )

    assert resp.status_code == 200
    body = resp.json()
    assert isinstance(body["content"], list)


def test_create_board_without_title():
    Создание доски без обязательного поля title.
    project_id = create_project("Проект для негативного кейса")

    resp = requests.post(
        BASE_URL + "api-v2/boards",
        headers=MYHEADER,
        json={"projectId": project_id}
    )
    
    assert resp.status_code == 400

    delete_project(project_id)"""

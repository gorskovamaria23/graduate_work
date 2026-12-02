import requests


BASE_URL = "https://ru.yougile.com/"
from config import TOKEN
MYHEADER = {
    "Authorization": f"Bearer {TOKEN}"
}


def create_project(title):
    """Создание проекта."""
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
    """Создание доски без обязательного поля title."""
    project_id = create_project("Проект для негативного кейса")

    resp = requests.post(
        BASE_URL + "api-v2/boards",
        headers=MYHEADER,
        json={"projectId": project_id}
    )
    
    assert resp.status_code == 400

    delete_project(project_id)

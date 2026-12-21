import uuid
from yougile_api import YougileProjectsApi


# ======================== POST /api-v2/projects ========================


def test_create_project_positive(api_client: YougileProjectsApi):
    payload = {"title": "New SkyPro Autotest Project"}
    response = api_client.create_project(payload)

    assert response.status_code == 201
    body = response.json()
    assert "id" in body
    assert isinstance(body["id"], str)

    # Очистка созданного проекта
    api_client.update_project(body["id"], {"deleted": True})


def test_create_project_empty_title_negative(api_client: YougileProjectsApi):
    payload = {"title": ""}
    response = api_client.create_project(payload)

    assert response.status_code == 400
    body = response.json()
    assert "message" in body or "error" in body


def test_create_project_without_title_negative(api_client: YougileProjectsApi):
    payload = {}
    response = api_client.create_project(payload)

    assert response.status_code == 400
    body = response.json()
    assert "message" in body or "error" in body


# ======================== GET /api-v2/projects/{id} ====================


def test_get_project_positive(
    api_client: YougileProjectsApi, created_project: str
):
    response = api_client.get_project(created_project)

    assert response.status_code == 200
    body = response.json()
    assert body["id"] == created_project
    assert body["title"] == "Autotest Temporary Project"


def test_get_project_nonexistent_id_negative(api_client: YougileProjectsApi):
    fake_id = str(uuid.uuid4())
    response = api_client.get_project(fake_id)

    assert response.status_code == 404
    body = response.json()
    assert "message" in body or "error" in body


# ======================== PUT /api-v2/projects/{id} ====================


def test_update_project_positive(
    api_client: YougileProjectsApi, created_project: str
):
    new_title = "Updated Project Title"
    response = api_client.update_project(
        created_project, {"title": new_title}
    )

    assert response.status_code == 200
    assert response.json()["id"] == created_project

    # Проверяем через GET, что название действительно обновилось
    get_response = api_client.get_project(created_project)
    assert get_response.status_code == 200
    assert get_response.json()["title"] == new_title


def test_update_project_empty_title_negative(
    api_client: YougileProjectsApi, created_project: str
):
    response = api_client.update_project(created_project, {"title": ""})

    assert response.status_code == 400
    body = response.json()
    assert "message" in body or "error" in body


def test_update_project_nonexistent_id_negative(
    api_client: YougileProjectsApi,
):
    fake_id = str(uuid.uuid4())
    response = api_client.update_project(fake_id, {"title": "Ghost Project"})

    assert response.status_code == 404
    body = response.json()
    assert "message" in body or "error" in body

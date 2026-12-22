import os
import pytest
from dotenv import load_dotenv
from yougile_api import YougileProjectsApi

load_dotenv()


@pytest.fixture(scope="session")
def api_client() -> YougileProjectsApi:
    base_url = os.getenv("YOUGILE_BASE_URL", "https://yougile.com")
    token = os.getenv("YOUGILE_TOKEN")
    if not token:
        pytest.fail("Переменная окружения YOUGILE_TOKEN не задана")
    return YougileProjectsApi(base_url=base_url, token=token)


@pytest.fixture
def created_project(api_client: YougileProjectsApi):
    """Создает проект перед тестом и гарантированно удаляет его после."""
    payload = {"title": "Autotest Temporary Project"}
    response = api_client.create_project(payload)
    assert response.status_code == 201
    project_id = response.json()["id"]

    try:
        yield project_id
    finally:
        del_response = api_client.update_project(
            project_id, {"deleted": True}
        )
        assert del_response.status_code == 200
        check_response = api_client.get_project(project_id)
        assert check_response.status_code == 200
        assert check_response.json().get("deleted") is True

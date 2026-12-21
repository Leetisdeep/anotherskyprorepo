import os
import pytest
from dotenv import load_dotenv
from yougile_api import YougileProjectsApi

load_dotenv()


@pytest.fixture(scope="session")
def api_client() -> YougileProjectsApi:
    base_url = os.getenv("YOUGILE_BASE_URL", "https://ru.yougile.com/api-v2")
    token = os.getenv("YOUGILE_TOKEN")
    if not token:
        pytest.fail("Переменная окружения YOUGILE_TOKEN не задана")
    return YougileProjectsApi(base_url=base_url, token=token)


@pytest.fixture
def created_project(api_client: YougileProjectsApi):
    """Создает проект перед тестом и помечает его удаленным после теста."""
    payload = {"title": "Autotest Temporary Project"}
    response = api_client.create_project(payload)
    assert response.status_code == 201
    project_id = response.json()["id"]

    yield project_id

    api_client.update_project(project_id, {"deleted": True})

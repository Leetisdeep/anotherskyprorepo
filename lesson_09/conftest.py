import os
import pytest
from dotenv import load_dotenv
from db_helper import SubjectTable

load_dotenv()


@pytest.fixture(scope="session")
def db_table() -> SubjectTable:
    conn_str = os.getenv("DB_CONNECTION_STRING")
    if not conn_str:
        pytest.fail("Переменная DB_CONNECTION_STRING не задана в .env")
    return SubjectTable(conn_str)


@pytest.fixture
def created_subject(db_table: SubjectTable):
    """Создает тестовый предмет перед тестом и удаляет его после."""
    test_id = 99999
    test_title = "Autotest SQLAlchemy Subject"

    db_table.delete_subject(test_id)
    db_table.create_subject(test_id, test_title)

    yield {"id": test_id, "title": test_title}

    db_table.delete_subject(test_id)

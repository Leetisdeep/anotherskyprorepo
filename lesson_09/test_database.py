from db_helper import SubjectTable


def test_add_subject(db_table: SubjectTable):
    subject_id = 99991
    title = "Automation Testing DB"

    # На случай остатков от прерванного запуска
    db_table.delete_subject(subject_id)

    try:
        db_table.create_subject(subject_id, title)
        row = db_table.get_subject_by_id(subject_id)

        assert row is not None
        assert row["subject_id"] == subject_id
        assert row["subject_title"] == title
    finally:
        # Обязательная очистка созданных данных
        db_table.delete_subject(subject_id)


def test_update_subject(db_table: SubjectTable, created_subject: dict):
    subject_id = created_subject["id"]
    updated_title = "Updated Subject Title"

    db_table.update_subject_title(subject_id, updated_title)
    row = db_table.get_subject_by_id(subject_id)

    assert row is not None
    assert row["subject_title"] == updated_title


def test_delete_subject(db_table: SubjectTable, created_subject: dict):
    subject_id = created_subject["id"]

    db_table.delete_subject(subject_id)
    row = db_table.get_subject_by_id(subject_id)

    assert row is None

from sqlalchemy import create_engine, text


class SubjectTable:
    """Класс для работы с таблицей предметов через SQLAlchemy."""

    def __init__(self, connection_string: str):
        self.db = create_engine(connection_string)

    def create_subject(self, subject_id: int, title: str) -> None:
        sql = text(
            "INSERT INTO subject (subject_id, subject_title) "
            "VALUES (:id, :title)"
        )
        with self.db.begin() as conn:
            conn.execute(sql, {"id": subject_id, "title": title})

    def get_subject_by_id(self, subject_id: int):
        sql = text(
            "SELECT subject_id, subject_title FROM subject "
            "WHERE subject_id = :id"
        )
        with self.db.connect() as conn:
            result = conn.execute(sql, {"id": subject_id}).mappings().first()
            return result

    def update_subject_title(self, subject_id: int, new_title: str) -> None:
        sql = text(
            "UPDATE subject SET subject_title = :title "
            "WHERE subject_id = :id"
        )
        with self.db.begin() as conn:
            conn.execute(sql, {"id": subject_id, "title": new_title})

    def delete_subject(self, subject_id: int) -> None:
        sql = text("DELETE FROM subject WHERE subject_id = :id")
        with self.db.begin() as conn:
            conn.execute(sql, {"id": subject_id})

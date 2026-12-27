from src.database.connection import get_connection
from src.models.submission import Submission


def create_submission(submission: Submission) -> int:
    """Save a new submission and return its generated ID."""

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO submissions (
                technician_name,
                raw_text,
                image_path,
                status,
                error_message
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                submission.technician_name,
                submission.raw_text,
                submission.image_path,
                submission.status,
                submission.error_message,
            ),
        )

        return cursor.lastrowid


def get_submission_by_id(submission_id: int) -> Submission | None:
    """Retrieve a submission by its ID."""

    with get_connection() as connection:
        row = connection.execute(
            """
            SELECT *
            FROM submissions
            WHERE id = ?
            """,
            (submission_id,),
        ).fetchone()

        if row is None:
            return None

        return Submission(**dict(row))
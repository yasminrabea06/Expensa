from src.database.connection import get_connection
from src.models.submission import Submission, SubmissionStatus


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
                submission.status.value,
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


def update_submission_status(
    submission_id: int,
    status: SubmissionStatus,
    error_message: str | None = None,
) -> bool:
    """Update a submission's status and error message."""

    with get_connection() as connection:
        cursor = connection.execute(
            """
            UPDATE submissions
            SET status = ?, error_message = ?
            WHERE id = ?
            """,
            (status.value, error_message, submission_id),
        )

        return cursor.rowcount > 0

import pytest

from src.core.config import settings
from src.database.schema import initialize_database
from src.models.submission import Submission, SubmissionStatus
from src.repositories.submission_repository import (
    create_submission,
    get_submission_by_id,
    update_submission_status,
)


@pytest.fixture
def test_database(tmp_path, monkeypatch):
    """Create an isolated temporary database for each test."""
    database_path = tmp_path / "test_expensa.db"

    monkeypatch.setattr(settings, "DATABASE_PATH", database_path)

    initialize_database()

    return database_path


def test_create_submission(test_database):
    submission = Submission(
        technician_name="Ahmed",
        raw_text="Fuel 200 EGP",
    )

    submission_id = create_submission(submission)

    assert isinstance(submission_id, int)
    assert submission_id > 0


def test_get_submission_by_id(test_database):
    submission = Submission(
        technician_name="Ahmed",
        raw_text="Fuel 200 EGP",
    )

    submission_id = create_submission(submission)

    result = get_submission_by_id(submission_id)

    assert result is not None
    assert result.id == submission_id
    assert result.technician_name == "Ahmed"
    assert result.raw_text == "Fuel 200 EGP"
    assert result.status == SubmissionStatus.PENDING


def test_get_nonexistent_submission(test_database):
    result = get_submission_by_id(99999)

    assert result is None


def test_update_submission_status(test_database):
    submission = Submission(
        technician_name="Ahmed",
        raw_text="Fuel 200 EGP",
    )

    submission_id = create_submission(submission)

    result = update_submission_status(
        submission_id,
        SubmissionStatus.PROCESSING,
    )

    assert result is True

    updated_submission = get_submission_by_id(submission_id)

    assert updated_submission.status == SubmissionStatus.PROCESSING


def test_update_submission_status_with_error(test_database):
    submission = Submission(
        technician_name="Ahmed",
        raw_text="Fuel 200 EGP",
    )

    submission_id = create_submission(submission)

    error_message = "Gemini API request failed."

    result = update_submission_status(
        submission_id,
        SubmissionStatus.FAILED,
        error_message,
    )

    assert result is True

    updated_submission = get_submission_by_id(submission_id)

    assert updated_submission.status == SubmissionStatus.FAILED
    assert updated_submission.error_message == error_message


def test_update_nonexistent_submission(test_database):
    result = update_submission_status(
        99999,
        SubmissionStatus.PROCESSING,
    )

    assert result is False
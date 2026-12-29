
import pytest

from src.core.config import settings
from src.database.schema import initialize_database
from src.models.submission import SubmissionStatus
from src.repositories.submission_repository import get_submission_by_id
from src.services.submission_service import receive_submission


@pytest.fixture
def test_database(tmp_path, monkeypatch):
    """Create an isolated temporary database for each test."""
    database_path = tmp_path / "test_expensa.db"
    monkeypatch.setattr(settings, "DATABASE_PATH", database_path)
    initialize_database()
    return database_path


def test_receive_submission_with_text(test_database):
    submission_id = receive_submission(
        technician_name="Ahmed",
        raw_text="Fuel 200 EGP",
    )

    result = get_submission_by_id(submission_id)

    assert result is not None
    assert result.technician_name == "Ahmed"
    assert result.raw_text == "Fuel 200 EGP"
    assert result.status == SubmissionStatus.PENDING


def test_receive_submission_with_image(test_database):
    submission_id = receive_submission(
        technician_name="Ahmed",
        image_path="receipt.jpg",
    )

    result = get_submission_by_id(submission_id)

    assert result is not None
    assert result.technician_name == "Ahmed"
    assert result.image_path == "receipt.jpg"


def test_receive_submission_with_text_and_image(test_database):
    submission_id = receive_submission(
        technician_name="Ahmed",
        raw_text="Fuel expense",
        image_path="receipt.jpg",
    )

    result = get_submission_by_id(submission_id)

    assert result.raw_text == "Fuel expense"
    assert result.image_path == "receipt.jpg"


def test_receive_submission_strips_whitespace(test_database):
    submission_id = receive_submission(
        technician_name="  Ahmed  ",
        raw_text="  Fuel 200 EGP  ",
    )

    result = get_submission_by_id(submission_id)

    assert result.technician_name == "Ahmed"
    assert result.raw_text == "Fuel 200 EGP"


def test_receive_submission_with_empty_technician_name(test_database):
    with pytest.raises(ValueError, match="Technician name is required"):
        receive_submission(
            technician_name="   ",
            raw_text="Fuel 200 EGP",
        )


def test_receive_submission_without_text_or_image(test_database):
    with pytest.raises(
        ValueError,
        match="A text message or receipt image is required",
    ):
        receive_submission(technician_name="Ahmed")

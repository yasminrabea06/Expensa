
from PIL import Image
import pytest

from src.core.config import settings
from src.database.schema import initialize_database
from src.models.extraction import ExpenseExtractionResult
from src.models.submission import Submission, SubmissionStatus
from src.repositories.submission_repository import (
    create_submission,
    get_submission_by_id,
)
from src.services.extraction_service import process_submission


@pytest.fixture
def test_database(tmp_path, monkeypatch):
    """Create an isolated temporary database for each test."""
    database_path = tmp_path / "test_expensa.db"
    monkeypatch.setattr(settings, "DATABASE_PATH", database_path)
    initialize_database()
    return database_path


def create_test_submission(raw_text=None, image_path=None):
    submission = Submission(
        technician_name="Ahmed",
        raw_text=raw_text,
        image_path=image_path,
    )
    return create_submission(submission)


def successful_extraction_result():
    return ExpenseExtractionResult(
        expenses=[
            {
                "description": "Fuel",
                "amount": "200.00",
                "currency": "EGP",
            }
        ],
        needs_clarification=False,
    )


def test_process_submission_with_text(test_database, monkeypatch):
    submission_id = create_test_submission(
        raw_text="Fuel 200 EGP",
    )

    def mock_extract_expenses(text=None, image=None):
        assert text == "Fuel 200 EGP"
        assert image is None
        return successful_extraction_result()

    monkeypatch.setattr(
        "src.services.extraction_service.extract_expenses",
        mock_extract_expenses,
    )

    result = process_submission(submission_id)

    submission = get_submission_by_id(submission_id)

    assert len(result.expenses) == 1
    assert result.expenses[0].description == "Fuel"
    assert submission.status == SubmissionStatus.READY_FOR_CONFIRMATION


def test_process_submission_with_image(test_database, tmp_path, monkeypatch):
    image_path = tmp_path / "receipt.png"
    Image.new("RGB", (100, 100), color="white").save(image_path)

    submission_id = create_test_submission(
        image_path=str(image_path),
    )

    def mock_extract_expenses(text=None, image=None):
        assert image is not None
        assert image.mode == "RGB"
        return successful_extraction_result()

    monkeypatch.setattr(
        "src.services.extraction_service.extract_expenses",
        mock_extract_expenses,
    )

    result = process_submission(submission_id)

    submission = get_submission_by_id(submission_id)

    assert len(result.expenses) == 1
    assert submission.status == SubmissionStatus.READY_FOR_CONFIRMATION


def test_process_submission_needs_clarification(
    test_database,
    monkeypatch,
):
    submission_id = create_test_submission(
        raw_text="Fuel amount unclear",
    )

    mock_result = ExpenseExtractionResult(
        expenses=[],
        needs_clarification=True,
        clarification_question="What is the expense amount?",
    )

    monkeypatch.setattr(
        "src.services.extraction_service.extract_expenses",
        lambda **kwargs: mock_result,
    )

    result = process_submission(submission_id)

    submission = get_submission_by_id(submission_id)

    assert result.needs_clarification is True
    assert submission.status == SubmissionStatus.NEEDS_CLARIFICATION


def test_process_submission_with_no_extracted_expenses(
    test_database,
    monkeypatch,
):
    submission_id = create_test_submission(
        raw_text="Some unclear expense message",
    )

    mock_result = ExpenseExtractionResult(
        expenses=[],
        needs_clarification=False,
    )

    monkeypatch.setattr(
        "src.services.extraction_service.extract_expenses",
        lambda **kwargs: mock_result,
    )

    process_submission(submission_id)

    submission = get_submission_by_id(submission_id)

    assert submission.status == SubmissionStatus.NEEDS_CLARIFICATION


def test_process_submission_when_extraction_fails(
    test_database,
    monkeypatch,
):
    submission_id = create_test_submission(
        raw_text="Fuel 200 EGP",
    )

    def mock_extract_expenses(**kwargs):
        raise RuntimeError("Gemini API request failed.")

    monkeypatch.setattr(
        "src.services.extraction_service.extract_expenses",
        mock_extract_expenses,
    )

    with pytest.raises(RuntimeError, match="Gemini API request failed"):
        process_submission(submission_id)

    submission = get_submission_by_id(submission_id)

    assert submission.status == SubmissionStatus.FAILED
    assert submission.error_message == "Gemini API request failed."


def test_process_submission_with_nonexistent_id(test_database):
    with pytest.raises(ValueError, match="Submission not found"):
        process_submission(99999)


def test_process_submission_without_text_or_image(test_database):
    submission_id = create_test_submission()

    with pytest.raises(
        ValueError,
        match="Submission contains no text or image",
    ):
        process_submission(submission_id)

    submission = get_submission_by_id(submission_id)

    assert submission.status == SubmissionStatus.PENDING


def test_process_submission_with_invalid_image(
    test_database,
    tmp_path,
):
    image_path = tmp_path / "invalid.jpg"
    image_path.write_text("This is not a valid image.")

    submission_id = create_test_submission(
        image_path=str(image_path),
    )

    with pytest.raises(Exception):
        process_submission(submission_id)

    submission = get_submission_by_id(submission_id)

    assert submission.status == SubmissionStatus.FAILED

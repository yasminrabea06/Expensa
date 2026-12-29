import pytest
from pydantic import ValidationError

from src.models.submission import Submission, SubmissionStatus


def test_creates_submission_with_defaults():
    submission = Submission(technician_name="Ahmed")

    assert submission.id is None
    assert submission.raw_text is None
    assert submission.image_path is None
    assert submission.status == SubmissionStatus.PENDING
    assert submission.error_message is None
    assert submission.created_at is None


def test_creates_submission_with_text():
    submission = Submission(
        technician_name="Ahmed",
        raw_text="Fuel expense 250 EGP",
    )

    assert submission.technician_name == "Ahmed"
    assert submission.raw_text == "Fuel expense 250 EGP"


def test_creates_submission_with_image():
    submission = Submission(
        technician_name="Ahmed",
        image_path="receipts/receipt.jpg",
    )

    assert submission.image_path == "receipts/receipt.jpg"


def test_accepts_all_submission_statuses():
    for status in SubmissionStatus:
        submission = Submission(
            technician_name="Ahmed",
            status=status,
        )

        assert submission.status == status


def test_accepts_status_as_string():
    submission = Submission(
        technician_name="Ahmed",
        status="processing",
    )

    assert submission.status == SubmissionStatus.PROCESSING


def test_rejects_empty_technician_name():
    with pytest.raises(ValidationError):
        Submission(technician_name="")


def test_rejects_missing_technician_name():
    with pytest.raises(ValidationError):
        Submission()


def test_rejects_invalid_status():
    with pytest.raises(ValidationError):
        Submission(
            technician_name="Ahmed",
            status="invalid_status",
        )
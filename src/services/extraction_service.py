from PIL import Image

from src.integrations.llm.gemini_client import extract_expenses
from src.models.extraction import ExpenseExtractionResult
from src.models.submission import SubmissionStatus
from src.repositories.submission_repository import (
    get_submission_by_id,
    update_submission_status,
)


def process_submission(
    submission_id: int,
) -> ExpenseExtractionResult:
    """Process a stored submission and manage its status."""

    submission = get_submission_by_id(submission_id)

    if submission is None:
        raise ValueError("Submission not found.")

    if not submission.raw_text and not submission.image_path:
        raise ValueError("Submission contains no text or image.")

    update_submission_status(
        submission_id,
        SubmissionStatus.PROCESSING,
    )

    try:
        if submission.image_path:
            with Image.open(submission.image_path) as image:
                result = extract_expenses(
                    text=submission.raw_text,
                    image=image.convert("RGB"),
                )
        else:
            result = extract_expenses(text=submission.raw_text)

        if result.needs_clarification or not result.expenses:
            status = SubmissionStatus.NEEDS_CLARIFICATION
        else:
            status = SubmissionStatus.READY_FOR_CONFIRMATION

        update_submission_status(submission_id, status)

        return result

    except Exception as error:
        update_submission_status(
            submission_id,
            SubmissionStatus.FAILED,
            error_message=str(error),
        )
        raise
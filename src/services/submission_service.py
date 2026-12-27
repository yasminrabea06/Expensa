from src.models.submission import Submission
from src.repositories.submission_repository import create_submission


def receive_submission(
    technician_name: str,
    raw_text: str | None = None,
    image_path: str | None = None,
) -> int:
    '''Recevie and store a technician's submission.'''

    technician_name = technician_name.strip()

    if not technician_name:
        raise ValueError("Technician name is required.")

    if not raw_text and not image_path:
        raise ValueError("A text message or receipt image is required.")

    submission = Submission(
        technician_name=technician_name,
        raw_text=raw_text.strip() if raw_text else None,
        image_path=image_path
    )

    return create_submission(submission)
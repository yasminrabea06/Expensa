from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field


class SubmissionStatus(str, Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    NEEDS_CLARIFICATION = "needs_clarification"
    READY_FOR_CONFIRMATION = "ready_for_confirmation"
    CONFIRMED = "confirmed"
    FAILED = "failed"


class Submission(BaseModel):
    """A technician's original expense submission."""

    id: int | None = None
    technician_name: str = Field(min_length=1)
    raw_text: str | None = None
    image_path: str | None = None
    status: SubmissionStatus = SubmissionStatus.PENDING
    error_message: str | None = None
    created_at: datetime | None = None
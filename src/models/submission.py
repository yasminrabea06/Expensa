from datetime import datetime
from pydantic import BaseModel, Field



class Submission(BaseModel):
    ''''A technical's original submission.'''

    id: int | None = None
    technician_name: str = Field(min_length=1)
    raw_text: str | None = None
    image_path: str | None = None
    status: str = "pending"
    error_message: str | None = None
    created_at: datetime | None = None
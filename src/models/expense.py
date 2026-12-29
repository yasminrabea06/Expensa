from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, Field\


class ExtractedExpense(BaseModel):
    """Raw expense data extracted by the LLM."""

    description: str | None = None
    amount: Decimal | None = None
    currency: str = "EGP"
    expense_date: date | None = None
    confidence: float | None = Field(default=None, ge=0, le=1)


class Expense(BaseModel):
    """Validated expense ready to be saved."""

    description: str = Field(min_length=1)
    amount: Decimal = Field(gt=0)
    currency: str = Field(default="EGP", min_length=3, max_length=3)
    expense_date: date | None = None


class ExpenseHistoryItem(BaseModel):
    """Expense record enriched with submission information."""

    id: int
    submission_id: int
    technician_name: str
    description: str
    amount: Decimal
    currency: str
    expense_date: date | None = None
    submitted_at: datetime
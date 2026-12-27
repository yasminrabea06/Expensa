
from datetime import date
from decimal import Decimal
from pydantic import BaseModel, Field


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

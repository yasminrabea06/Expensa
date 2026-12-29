from pydantic import BaseModel, Field
from src.models.expense import ExtractedExpense


class ExpenseExtractionResult(BaseModel):
    '''Structured result returned by the LLM.'''

    expenses: list[ExtractedExpense] = Field(default_factory=list)
    needs_clarification: bool = False
    clarification_question: str | None = None

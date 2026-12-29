
import pytest
from pydantic import ValidationError

from src.models.extraction import ExpenseExtractionResult
from src.models.expense import ExtractedExpense


def test_creates_empty_extraction_result():
    result = ExpenseExtractionResult()

    assert result.expenses == []
    assert result.needs_clarification is False
    assert result.clarification_question is None


def test_accepts_multiple_expenses():
    result = ExpenseExtractionResult(
        expenses=[
            ExtractedExpense(description="Fuel", amount=250),
            ExtractedExpense(description="Parking", amount=30),
        ]
    )

    assert len(result.expenses) == 2
    assert result.expenses[0].description == "Fuel"
    assert result.expenses[1].description == "Parking"


def test_accepts_clarification_request():
    result = ExpenseExtractionResult(
        expenses=[],
        needs_clarification=True,
        clarification_question="What was the expense amount?",
    )

    assert result.needs_clarification is True
    assert result.clarification_question == "What was the expense amount?"


def test_accepts_expenses_without_clarification():
    result = ExpenseExtractionResult(
        expenses=[
            {"description": "Fuel", "amount": 250}
        ],
        needs_clarification=False,
    )

    assert len(result.expenses) == 1
    assert result.needs_clarification is False


def test_rejects_invalid_expenses_type():
    with pytest.raises(ValidationError):
        ExpenseExtractionResult(expenses="Fuel")


def test_rejects_invalid_clarification_flag():
    with pytest.raises(ValidationError):
        ExpenseExtractionResult(needs_clarification="not-a-boolean")


def test_rejects_invalid_expense_item():
    with pytest.raises(ValidationError):
        ExpenseExtractionResult(
            expenses=[{"confidence": 1.5}]
        )
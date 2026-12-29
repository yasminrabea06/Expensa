
from datetime import date, datetime
from decimal import Decimal

import pytest
from pydantic import ValidationError

from src.models.expense import (
    ExtractedExpense,
    Expense,
    ExpenseHistoryItem,
)


class TestExtractedExpense:
    def test_accepts_complete_expense(self):
        expense = ExtractedExpense(
            description="Fuel",
            amount="250.50",
            currency="EGP",
            expense_date="2026-12-25",
            confidence=0.95,
        )

        assert expense.description == "Fuel"
        assert expense.amount == Decimal("250.50")
        assert expense.expense_date == date(2026, 12, 25)
        assert expense.confidence == 0.95

    def test_accepts_missing_fields(self):
        expense = ExtractedExpense()

        assert expense.description is None
        assert expense.amount is None
        assert expense.currency == "EGP"
        assert expense.expense_date is None

    @pytest.mark.parametrize("confidence", [-0.1, 1.1])
    def test_rejects_invalid_confidence(self, confidence):
        with pytest.raises(ValidationError):
            ExtractedExpense(confidence=confidence)


class TestExpense:
    def test_accepts_valid_expense(self):
        expense = Expense(
            description="Fuel",
            amount="250.50",
            currency="EGP",
            expense_date="2026-12-25",
        )

        assert expense.amount == Decimal("250.50")
        assert expense.expense_date == date(2026, 12, 25)

    def test_uses_default_currency(self):
        expense = Expense(
            description="Fuel",
            amount=250,
        )

        assert expense.currency == "EGP"

    def test_rejects_empty_description(self):
        with pytest.raises(ValidationError):
            Expense(description="", amount=250)

    @pytest.mark.parametrize("amount", [0, -10])
    def test_rejects_non_positive_amount(self, amount):
        with pytest.raises(ValidationError):
            Expense(description="Fuel", amount=amount)

    @pytest.mark.parametrize("currency", ["", "EG", "EGPP", "US"])
    def test_rejects_invalid_currency_length(self, currency):
        with pytest.raises(ValidationError):
            Expense(
                description="Fuel",
                amount=250,
                currency=currency,
            )


class TestExpenseHistoryItem:
    def test_accepts_valid_history_item(self):
        item = ExpenseHistoryItem(
            id=1,
            submission_id=10,
            technician_name="Ahmed",
            description="Fuel",
            amount="250.50",
            currency="EGP",
            expense_date="2026-12-25",
            submitted_at="2026-12-25T10:30:00",
        )

        assert item.id == 1
        assert item.amount == Decimal("250.50")
        assert item.expense_date == date(2026, 12, 25)
        assert item.submitted_at == datetime(2026, 12, 25, 10, 30)

    def test_accepts_missing_expense_date(self):
        item = ExpenseHistoryItem(
            id=1,
            submission_id=10,
            technician_name="Ahmed",
            description="Fuel",
            amount=250,
            currency="EGP",
            submitted_at="2026-12-25T10:30:00",
        )

        assert item.expense_date is None
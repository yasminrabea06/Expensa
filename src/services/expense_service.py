from src.models.expense import Expense
from src.repositories.expense_repository import confirm_expenses


def confirm_submission_expenses(
    submission_id: int,
    expenses: list[Expense],
) -> list[int]:
    """Confirm and save all expenses for a submission."""

    return confirm_expenses(expenses, submission_id)


def save_confirmed_expense(
    submission_id: int,
    expense: Expense,
) -> int:
    """Confirm and save a single expense."""

    expense_ids = confirm_submission_expenses(
        submission_id,
        [expense],
    )

    return expense_ids[0]
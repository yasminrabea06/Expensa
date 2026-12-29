from src.models.expense import Expense, ExpenseHistoryItem

from src.repositories.expense_repository import (
    confirm_expenses,
    get_all_confirmed_expenses,
    update_confirmed_expense as update_confirmed_expense_record,
)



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

def get_expense_history() -> list[ExpenseHistoryItem]:
    """Retrieve all confirmed expenses for the history page."""

    return get_all_confirmed_expenses()


def edit_confirmed_expense(
    expense_id: int,
    expense: Expense,
) -> bool:
    """Validate and update an existing confirmed expense."""

    return update_confirmed_expense_record(expense_id, expense)

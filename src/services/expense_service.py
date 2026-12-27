from src.models.expense import Expense
from src.repositories.expense_repository import create_expense
from src.repositories.submission_repository import get_submission_by_id


def save_confirmed_expense(submission_id: int, expense: Expense) -> int:
    '''Save a confirmed expense linked to an existing submission.'''

    submission = get_submission_by_id(submission_id)

    if submission is None:
        raise ValueError("Submission not found.")

    return create_expense(expense, submission_id)

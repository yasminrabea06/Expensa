
from decimal import Decimal

import pytest

from src.core.config import settings
from src.database.schema import initialize_database
from src.models.expense import Expense
from src.models.submission import Submission, SubmissionStatus
from src.repositories.submission_repository import (
    create_submission,
    update_submission_status,
)
from src.services.expense_service import (
    confirm_submission_expenses,
    save_confirmed_expense,
    get_expense_history,
    edit_confirmed_expense,
)


@pytest.fixture
def test_database(tmp_path, monkeypatch):
    """Create an isolated temporary database for each test."""
    database_path = tmp_path / "test_expensa.db"
    monkeypatch.setattr(settings, "DATABASE_PATH", database_path)
    initialize_database()
    return database_path


def create_ready_submission():
    """Create a submission ready for expense confirmation."""
    submission = Submission(
        technician_name="Ahmed",
        raw_text="Fuel 200 EGP",
    )
    submission_id = create_submission(submission)

    update_submission_status(
        submission_id,
        SubmissionStatus.READY_FOR_CONFIRMATION,
    )

    return submission_id


def sample_expense(description="Fuel", amount="200.00"):
    return Expense(
        description=description,
        amount=Decimal(amount),
        currency="EGP",
    )


def test_confirm_submission_expenses(test_database):
    submission_id = create_ready_submission()

    expenses = [
        sample_expense("Fuel", "200.00"),
        sample_expense("Parking", "50.00"),
    ]

    expense_ids = confirm_submission_expenses(submission_id, expenses)

    assert len(expense_ids) == 2
    assert all(isinstance(expense_id, int) for expense_id in expense_ids)


def test_confirm_submission_expenses_with_empty_list(test_database):
    submission_id = create_ready_submission()

    with pytest.raises(ValueError, match="At least one expense is required"):
        confirm_submission_expenses(submission_id, [])


def test_save_confirmed_expense(test_database):
    submission_id = create_ready_submission()

    expense_id = save_confirmed_expense(
        submission_id,
        sample_expense(),
    )

    assert isinstance(expense_id, int)
    assert expense_id > 0


def test_get_expense_history(test_database):
    submission_id = create_ready_submission()

    confirm_submission_expenses(
        submission_id,
        [
            sample_expense("Fuel", "200.00"),
            sample_expense("Meals", "100.00"),
        ],
    )

    history = get_expense_history()

    assert len(history) == 2
    assert all(item.submission_id == submission_id for item in history)
    assert all(item.technician_name == "Ahmed" for item in history)


def test_get_empty_expense_history(test_database):
    history = get_expense_history()

    assert history == []


def test_edit_confirmed_expense(test_database):
    submission_id = create_ready_submission()

    expense_id = save_confirmed_expense(
        submission_id,
        sample_expense("Fuel", "200.00"),
    )

    result = edit_confirmed_expense(
        expense_id,
        sample_expense("Diesel", "350.00"),
    )

    assert result is True

    history = get_expense_history()

    assert len(history) == 1
    assert history[0].description == "Diesel"
    assert history[0].amount == Decimal("350.00")


def test_edit_unconfirmed_expense(test_database):
    submission = Submission(
        technician_name="Ahmed",
        raw_text="Fuel 200 EGP",
    )
    submission_id = create_submission(submission)

    # Create an expense without confirming its submission.
    from src.repositories.expense_repository import create_expense

    expense_id = create_expense(
        sample_expense(),
        submission_id,
    )

    result = edit_confirmed_expense(
        expense_id,
        sample_expense("Diesel", "350.00"),
    )

    assert result is False

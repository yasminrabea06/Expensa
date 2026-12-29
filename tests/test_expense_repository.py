
from datetime import date
from decimal import Decimal

import pytest

from src.core.config import settings
from src.database.schema import initialize_database
from src.models.expense import Expense
from src.models.submission import Submission, SubmissionStatus
from src.repositories.expense_repository import (
    create_expense,
    create_expenses,
    confirm_expenses,
    get_expenses_by_submission,
    get_all_confirmed_expenses,
    update_confirmed_expense,
)
from src.repositories.submission_repository import (
    create_submission,
    get_submission_by_id,
    update_submission_status,
)


@pytest.fixture
def test_database(tmp_path, monkeypatch):
    """Create an isolated temporary database for each test."""
    database_path = tmp_path / "test_expensa.db"
    monkeypatch.setattr(settings, "DATABASE_PATH", database_path)
    initialize_database()
    return database_path


def create_test_submission(status=SubmissionStatus.PENDING):
    """Create a submission with the requested status."""
    submission = Submission(
        technician_name="Ahmed",
        raw_text="Fuel 200 EGP",
    )
    submission_id = create_submission(submission)

    if status != SubmissionStatus.PENDING:
        update_submission_status(submission_id, status)

    return submission_id


def sample_expense(
    description="Fuel",
    amount="200.00",
    currency="EGP",
    expense_date=None,
):
    return Expense(
        description=description,
        amount=Decimal(amount),
        currency=currency,
        expense_date=expense_date,
    )


def test_create_expenses(test_database):
    submission_id = create_test_submission()

    expenses = [
        sample_expense("Fuel", "200.00"),
        sample_expense("Parking", "50.00"),
    ]

    expense_ids = create_expenses(expenses, submission_id)

    assert len(expense_ids) == 2
    assert all(isinstance(expense_id, int) for expense_id in expense_ids)


def test_create_expenses_with_empty_list(test_database):
    submission_id = create_test_submission()

    with pytest.raises(ValueError, match="At least one expense is required"):
        create_expenses([], submission_id)


def test_create_single_expense(test_database):
    submission_id = create_test_submission()
    expense = sample_expense("Fuel", "200.00")

    expense_id = create_expense(expense, submission_id)

    assert isinstance(expense_id, int)
    assert expense_id > 0


def test_get_expenses_by_submission(test_database):
    submission_id = create_test_submission()

    expenses = [
        sample_expense("Fuel", "200.00"),
        sample_expense("Parking", "50.00"),
    ]

    create_expenses(expenses, submission_id)

    result = get_expenses_by_submission(submission_id)

    assert len(result) == 2
    assert result[0].description == "Fuel"
    assert result[0].amount == Decimal("200.00")
    assert result[1].description == "Parking"
    assert result[1].amount == Decimal("50.00")


def test_get_expenses_for_empty_submission(test_database):
    submission_id = create_test_submission()

    result = get_expenses_by_submission(submission_id)

    assert result == []


def test_confirm_expenses(test_database):
    submission_id = create_test_submission(
        SubmissionStatus.READY_FOR_CONFIRMATION
    )

    expenses = [
        sample_expense("Fuel", "200.00"),
        sample_expense("Meals", "100.00"),
    ]

    expense_ids = confirm_expenses(expenses, submission_id)

    assert len(expense_ids) == 2

    submission = get_submission_by_id(submission_id)
    assert submission.status == SubmissionStatus.CONFIRMED

    saved_expenses = get_expenses_by_submission(submission_id)
    assert len(saved_expenses) == 2


def test_confirm_expenses_with_empty_list(test_database):
    submission_id = create_test_submission(
        SubmissionStatus.READY_FOR_CONFIRMATION
    )

    with pytest.raises(ValueError, match="At least one expense is required"):
        confirm_expenses([], submission_id)


def test_confirm_expenses_with_nonexistent_submission(test_database):
    expense = sample_expense()

    with pytest.raises(ValueError, match="Submission not found"):
        confirm_expenses([expense], 99999)


def test_confirm_expenses_when_submission_is_not_ready(test_database):
    submission_id = create_test_submission(SubmissionStatus.PENDING)
    expense = sample_expense()

    with pytest.raises(
        ValueError,
        match="Submission is not ready for confirmation",
    ):
        confirm_expenses([expense], submission_id)

    assert get_expenses_by_submission(submission_id) == []


def test_get_all_confirmed_expenses(test_database):
    confirmed_id = create_test_submission(
        SubmissionStatus.READY_FOR_CONFIRMATION
    )
    pending_id = create_test_submission()

    confirm_expenses(
        [sample_expense("Fuel", "200.00")],
        confirmed_id,
    )
    create_expense(sample_expense("Parking", "50.00"), pending_id)

    result = get_all_confirmed_expenses()

    assert len(result) == 1
    assert result[0].submission_id == confirmed_id
    assert result[0].technician_name == "Ahmed"
    assert result[0].description == "Fuel"


def test_update_confirmed_expense(test_database):
    submission_id = create_test_submission(
        SubmissionStatus.READY_FOR_CONFIRMATION
    )

    expense_ids = confirm_expenses(
        [sample_expense("Fuel", "200.00")],
        submission_id,
    )

    updated_expense = sample_expense(
        description="Diesel",
        amount="350.00",
        currency="EGP",
        expense_date=date(2026, 12, 29),
    )

    result = update_confirmed_expense(expense_ids[0], updated_expense)

    assert result is True

    saved_expenses = get_expenses_by_submission(submission_id)

    assert saved_expenses[0].description == "Diesel"
    assert saved_expenses[0].amount == Decimal("350.00")
    assert saved_expenses[0].expense_date == date(2026, 12, 29)


def test_update_unconfirmed_expense(test_database):
    submission_id = create_test_submission()

    expense_id = create_expense(
        sample_expense("Fuel", "200.00"),
        submission_id,
    )

    result = update_confirmed_expense(
        expense_id,
        sample_expense("Diesel", "350.00"),
    )

    assert result is False


def test_update_nonexistent_expense(test_database):
    result = update_confirmed_expense(
        99999,
        sample_expense("Fuel", "200.00"),
    )

    assert result is False

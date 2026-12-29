from src.database.connection import get_connection
from src.models.expense import Expense
from src.models.submission import SubmissionStatus
from src.models.expense import Expense, ExpenseHistoryItem


def create_expenses(
    expenses: list[Expense],
    submission_id: int,
) -> list[int]:
    """Save multiple expenses in a single transaction."""

    if not expenses:
        raise ValueError("At least one expense is required.")

    expense_ids = []

    with get_connection() as connection:
        for expense in expenses:
            cursor = connection.execute(
                """
                INSERT INTO expenses (
                    submission_id,
                    description,
                    amount,
                    currency,
                    expense_date
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    submission_id,
                    expense.description,
                    str(expense.amount),
                    expense.currency,
                    expense.expense_date.isoformat()
                    if expense.expense_date
                    else None,
                ),
            )

            expense_ids.append(cursor.lastrowid)

    return expense_ids


def confirm_expenses(
    expenses: list[Expense],
    submission_id: int,
) -> list[int]:
    """Save confirmed expenses and update submission status atomically."""

    if not expenses:
        raise ValueError("At least one expense is required.")

    with get_connection() as connection:
        submission = connection.execute(
            """
            SELECT status
            FROM submissions
            WHERE id = ?
            """,
            (submission_id,),
        ).fetchone()

        if submission is None:
            raise ValueError("Submission not found.")

        if submission["status"] != SubmissionStatus.READY_FOR_CONFIRMATION.value:
            raise ValueError("Submission is not ready for confirmation.")

        expense_ids = []

        for expense in expenses:
            cursor = connection.execute(
                """
                INSERT INTO expenses (
                    submission_id,
                    description,
                    amount,
                    currency,
                    expense_date
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    submission_id,
                    expense.description,
                    str(expense.amount),
                    expense.currency,
                    expense.expense_date.isoformat()
                    if expense.expense_date
                    else None,
                ),
            )

            expense_ids.append(cursor.lastrowid)

        connection.execute(
            """
            UPDATE submissions
            SET status = ?, error_message = NULL
            WHERE id = ?
            """,
            (SubmissionStatus.CONFIRMED.value, submission_id),
        )

    return expense_ids


def create_expense(expense: Expense, submission_id: int) -> int:
    """Save a single expense and return its generated ID."""

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO expenses (
                submission_id,
                description,
                amount,
                currency,
                expense_date
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                submission_id,
                expense.description,
                str(expense.amount),
                expense.currency,
                expense.expense_date.isoformat()
                if expense.expense_date
                else None,
            ),
        )

        return cursor.lastrowid


def get_expenses_by_submission(submission_id: int) -> list[Expense]:
    """Retrieve all expenses belonging to a submission."""

    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT description, amount, currency, expense_date
            FROM expenses
            WHERE submission_id = ?
            ORDER BY id
            """,
            (submission_id,),
        ).fetchall()

        return [
            Expense(
                description=row["description"],
                amount=row["amount"],
                currency=row["currency"],
                expense_date=row["expense_date"],
            )
            for row in rows
        ]

def get_all_confirmed_expenses() -> list[ExpenseHistoryItem]:
    """Retrieve all confirmed expenses with submission information."""

    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT
                e.id,
                e.submission_id,
                s.technician_name,
                e.description,
                e.amount,
                e.currency,
                e.expense_date,
                s.created_at AS submitted_at
            FROM expenses AS e
            INNER JOIN submissions AS s
                ON e.submission_id = s.id
            WHERE s.status = ?
            ORDER BY s.created_at DESC, e.id DESC
            """,
            (SubmissionStatus.CONFIRMED.value,),
        ).fetchall()

        return [
            ExpenseHistoryItem(**dict(row))
            for row in rows
        ]


def update_confirmed_expense(
    expense_id: int,
    expense: Expense,
) -> bool:
    """Update an existing confirmed expense."""

    with get_connection() as connection:
        cursor = connection.execute(
            """
            UPDATE expenses
            SET
                description = ?,
                amount = ?,
                currency = ?,
                expense_date = ?
            WHERE id = ?
              AND submission_id IN (
                  SELECT id
                  FROM submissions
                  WHERE status = ?
              )
            """,
            (
                expense.description,
                str(expense.amount),
                expense.currency,
                (
                    expense.expense_date.isoformat()
                    if expense.expense_date
                    else None
                ),
                expense_id,
                SubmissionStatus.CONFIRMED.value,
            ),
        )

        return cursor.rowcount > 0

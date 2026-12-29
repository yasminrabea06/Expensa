
from datetime import date, datetime
from decimal import Decimal
from io import BytesIO

from openpyxl import load_workbook

from src.models.expense import ExpenseHistoryItem
from src.ui.expense_filters import (
    build_excel,
    derive_category,
    excel_filename,
    filter_expenses,
    validate_date_range,
)


def make_expense(
    id=1,
    technician="Ahmed",
    description="Fuel",
    amount="200",
    currency="EGP",
    expense_date=date(2026, 12, 20),
):
    return ExpenseHistoryItem(
        id=id,
        submission_id=1,
        technician_name=technician,
        description=description,
        amount=Decimal(amount),
        currency=currency,
        expense_date=expense_date,
        submitted_at=datetime(2026, 12, 20, 10, 30),
    )


# Category tests

def test_derive_fuel_category():
    assert derive_category("Bought petrol") == "Fuel"


def test_derive_parking_category():
    assert derive_category("Parking fee") == "Parking"


def test_derive_meals_category():
    assert derive_category("Lunch at restaurant") == "Meals"


def test_derive_spare_parts_category():
    assert derive_category("Replaced battery") == "Spare Parts"


def test_spare_parts_has_priority_over_fuel():
    assert derive_category("Fuel filter replacement") == "Spare Parts"


def test_derive_arabic_fuel_category():
    assert derive_category("شراء بنزين") == "Fuel"


def test_derive_arabic_parking_category():
    assert derive_category("رسوم جراج") == "Parking"


def test_derive_arabic_meals_category():
    assert derive_category("وجبة غداء") == "Meals"


def test_derive_arabic_spare_parts_category():
    assert derive_category("شراء قطع غيار") == "Spare Parts"


def test_unknown_category_returns_other():
    assert derive_category("Office supplies") == "Other"


# Date validation tests

def test_valid_date_range():
    assert validate_date_range(
        date(2026, 12, 1),
        date(2026, 12, 30),
    ) is None


def test_invalid_date_range():
    result = validate_date_range(
        date(2026, 12, 30),
        date(2026, 12, 1),
    )
    assert result is not None


def test_incomplete_date_range():
    result = validate_date_range(date(2026, 12, 1), None)
    assert result is not None


def test_empty_date_range():
    assert validate_date_range(None, None) is None


# Filtering tests

def test_filter_by_technician():
    expenses = [
        make_expense(id=1, technician="Ahmed"),
        make_expense(id=2, technician="Mohamed"),
    ]

    result = filter_expenses(
        expenses,
        technician="Ahmed",
    )

    assert len(result) == 1
    assert result[0].technician_name == "Ahmed"


def test_filter_by_category():
    expenses = [
        make_expense(id=1, description="Petrol"),
        make_expense(id=2, description="Lunch"),
    ]

    result = filter_expenses(
        expenses,
        category="Fuel",
    )

    assert len(result) == 1
    assert result[0].description == "Petrol"


def test_filter_by_search():
    expenses = [
        make_expense(id=1, description="Petrol"),
        make_expense(id=2, description="Lunch"),
    ]

    result = filter_expenses(expenses, query="petrol")

    assert len(result) == 1
    assert result[0].description == "Petrol"


def test_search_is_case_insensitive():
    expenses = [make_expense(description="Petrol")]

    result = filter_expenses(expenses, query="PETROL")

    assert len(result) == 1


def test_search_by_currency():
    expenses = [
        make_expense(id=1, currency="EGP"),
        make_expense(id=2, currency="SAR"),
    ]

    result = filter_expenses(expenses, query="SAR")

    assert len(result) == 1
    assert result[0].currency == "SAR"


def test_filter_by_date_range():
    expenses = [
        make_expense(id=1, expense_date=date(2026, 12, 5)),
        make_expense(id=2, expense_date=date(2026, 12, 20)),
    ]

    result = filter_expenses(
        expenses,
        date_from=date(2026, 12, 10),
        date_to=date(2026, 12, 25),
    )

    assert len(result) == 1
    assert result[0].id == 2


def test_undated_expenses_excluded_from_date_filter():
    expenses = [
        make_expense(id=1, expense_date=date(2026, 12, 20)),
        make_expense(id=2, expense_date=None),
    ]

    result = filter_expenses(
        expenses,
        date_from=date(2026, 12, 1),
        date_to=date(2026, 12, 30),
    )

    assert len(result) == 1
    assert result[0].id == 1


def test_incomplete_date_filter_does_not_filter_expenses():
    expenses = [
        make_expense(id=1, expense_date=date(2026, 12, 5)),
        make_expense(id=2, expense_date=None),
    ]

    result = filter_expenses(
        expenses,
        date_from=date(2026, 12, 1),
    )

    assert len(result) == 2


def test_combined_filters():
    expenses = [
        make_expense(
            id=1,
            technician="Ahmed",
            description="Petrol",
        ),
        make_expense(
            id=2,
            technician="Mohamed",
            description="Petrol",
        ),
        make_expense(
            id=3,
            technician="Ahmed",
            description="Lunch",
        ),
    ]

    result = filter_expenses(
        expenses,
        technician="Ahmed",
        category="Fuel",
        query="petrol",
    )

    assert len(result) == 1
    assert result[0].id == 1


def test_default_filters_return_all_expenses():
    expenses = [
        make_expense(id=1),
        make_expense(id=2, description="Lunch"),
    ]

    result = filter_expenses(expenses)

    assert len(result) == 2


# Excel export tests

def test_build_excel_returns_bytes():
    result = build_excel([make_expense()])

    assert isinstance(result, bytes)
    assert len(result) > 0


def test_excel_contains_expected_headers():
    workbook = load_workbook(BytesIO(build_excel([make_expense()])))
    sheet = workbook.active

    headers = [cell.value for cell in sheet[1]]

    assert headers == [
        "ID",
        "Technician",
        "Description",
        "Category (estimated)",
        "Amount",
        "Currency",
        "Expense Date",
        "Submitted At",
    ]


def test_excel_contains_expense_data():
    expense = make_expense(
        technician="Ahmed",
        description="Petrol",
        amount="250",
    )

    workbook = load_workbook(BytesIO(build_excel([expense])))
    sheet = workbook.active

    assert sheet["B2"].value == "Ahmed"
    assert sheet["C2"].value == "Petrol"
    assert sheet["E2"].value == 250


def test_excel_handles_missing_expense_date():
    expense = make_expense(expense_date=None)

    workbook = load_workbook(BytesIO(build_excel([expense])))
    sheet = workbook.active

    assert sheet["G2"].value == "Not specified"


def test_excel_formula_like_text_is_stored_as_string():
    expense = make_expense(description="=1+1")

    workbook = load_workbook(BytesIO(build_excel([expense])))
    sheet = workbook.active

    assert sheet["C2"].value == "=1+1"
    assert sheet["C2"].data_type == "s"


def test_excel_filename():
    assert excel_filename(date(2026, 12, 30)) == "Expensa_Expenses_2026-12-30.xlsx"
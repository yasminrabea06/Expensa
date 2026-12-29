"""Display-side search, filtering and Excel export for Expense History.

Nothing here reads or writes the database.
"""

import re
from datetime import date
from io import BytesIO

from openpyxl import Workbook
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
from openpyxl.styles import Alignment, Font, PatternFill

ALL_TECHNICIANS = "All technicians"
ALL_CATEGORIES = "All categories"

# Checked in this order, so "fuel filter" counts as a spare part.
CATEGORY_KEYWORDS = {
    "Spare Parts": "spare spares part parts filter battery tyre tire cable bulb "
                   "فلتر بطارية كاوتش كابل لمبة",
    "Parking": "parking garage جراج ركن ركنة موقف باركينج",
    "Fuel": "fuel petrol gasoline diesel gas بنزين وقود سولار",
    "Meals": "meal meals lunch dinner breakfast food coffee restaurant "
             "غدا غداء عشا عشاء فطار فطور اكل طعام مطعم وجبة قهوة",
}
CATEGORIES = ["Fuel", "Parking", "Meals", "Spare Parts", "Other"]


def normalize(text):
    """Lower-case and unify common Arabic spelling variants."""
    text = re.sub(r"[\u064B-\u0652\u0640]", "", str(text).casefold())
    return text.translate(str.maketrans("أإآةى", "اااهي"))


def derive_category(description):
    text = normalize(description)
    if re.search(r"(قطع|قطعه) (ال)?غيار", text):
        return "Spare Parts"
    words = set()
    for word in re.findall(r"\w+", text):
        words.add(word)
        # Also try the word without attached Arabic prefixes.
        words.add(re.sub(r"^(وال|بال|لل|ال|و|ب|ل)", "", word))
    for category, keywords in CATEGORY_KEYWORDS.items():
        if words & set(normalize(keywords).split()):
            return category
    return "Other"


def validate_date_range(date_from, date_to):
    """Return an error message, or None when the range is unused or valid."""
    if date_from is None and date_to is None:
        return None
    if date_from is None or date_to is None:
        return "Select both a From and a To date to filter by date."
    if date_from > date_to:
        return "The From date cannot be later than the To date."
    return None


def filter_expenses(expenses, query="", technician=ALL_TECHNICIANS,
                    category=ALL_CATEGORIES, date_from=None, date_to=None):
    """Return matching expenses in their original order.

    The date range applies only when it is complete and valid.
    """
    needle = normalize(query).strip()
    use_dates = date_from is not None and date_to is not None and date_from <= date_to
    matches = []
    for expense in expenses:
        expense_category = derive_category(expense.description)
        if technician != ALL_TECHNICIANS and expense.technician_name != technician:
            continue
        if category != ALL_CATEGORIES and expense_category != category:
            continue
        if use_dates and not (
            expense.expense_date and date_from <= expense.expense_date <= date_to
        ):
            continue
        fields = (expense.technician_name, expense.description,
                  expense.currency, expense_category)
        if needle and not any(needle in normalize(field) for field in fields):
            continue
        matches.append(expense)
    return matches


def excel_filename(today=None):
    return f"Expensa_Expenses_{(today or date.today()).isoformat()}.xlsx"


def build_excel(expenses):
    """Return the given expenses as the bytes of an .xlsx file."""
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Expenses"
    sheet.append(["ID", "Technician", "Description", "Category (estimated)",
                  "Amount", "Currency", "Expense Date", "Submitted At"])

    for row_number, expense in enumerate(expenses, start=2):
        values = [
            expense.id, expense.technician_name, expense.description,
            derive_category(expense.description), expense.amount,
            expense.currency, expense.expense_date or "Not specified",
            expense.submitted_at,
        ]
        for column, value in enumerate(values, start=1):
            if isinstance(value, str):
                value = ILLEGAL_CHARACTERS_RE.sub("", value)
            cell = sheet.cell(row=row_number, column=column, value=value)
            if isinstance(value, str):
                cell.data_type = "s"  # text such as "=1+1" must not become a formula
        sheet.cell(row_number, 3).alignment = Alignment(wrap_text=True, vertical="top")
        sheet.cell(row_number, 5).number_format = "#,##0.00"
        sheet.cell(row_number, 7).number_format = "yyyy-mm-dd"
        sheet.cell(row_number, 8).number_format = "yyyy-mm-dd hh:mm"

    for cell in sheet[1]:
        cell.font = Font(bold=True, color="35313F")
        cell.fill = PatternFill("solid", fgColor="E4DCFC")
    for letter, width in zip("ABCDEFGH", (8, 22, 45, 22, 14, 11, 16, 19)):
        sheet.column_dimensions[letter].width = width
    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions

    buffer = BytesIO()
    workbook.save(buffer)
    return buffer.getvalue()
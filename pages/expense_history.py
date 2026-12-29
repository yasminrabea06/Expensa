from collections import defaultdict
from decimal import Decimal
from html import escape

import streamlit as st

from src.services.expense_service import (
    get_expense_history,
)
from src.ui.expense_filters import (
    ALL_CATEGORIES,
    ALL_TECHNICIANS,
    CATEGORIES,
    build_excel,
    derive_category,
    excel_filename,
    filter_expenses,
    validate_date_range,
)
from src.ui.theme import (
    apply_theme,
    render_sidebar,
    render_topbar,
    render_footer,
)

# ---------------------------------------------------------------------------
# Page configuration
# ---------------------------------------------------------------------------

st.set_page_config(
    page_title="Expensa | Expense History",
    page_icon="🧾",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Shared UI
# ---------------------------------------------------------------------------

apply_theme()
render_sidebar()
render_topbar()

st.markdown(
    """
    <div class="exp-hero exp-page-history">
        <div class="exp-eyebrow">✦ &nbsp; EXPENSE ARCHIVE</div>
        <h1 class="exp-hero-title">
            Expense <span class="exp-gradient-text">history.</span>
        </h1>
        <p class="exp-hero-description">
            View totals by currency and review confirmed expenses.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Load expense history
# ---------------------------------------------------------------------------

try:
    expenses = get_expense_history()
except Exception:
    st.error("Unable to load expense history. Please try again later.")
    render_footer()
    st.stop()

if not expenses:
    st.info("No confirmed expenses found yet.")
    render_footer()
    st.stop()

# ---------------------------------------------------------------------------
# Summary calculations
# ---------------------------------------------------------------------------

currency_totals = defaultdict(Decimal)
for expense in expenses:
    currency_totals[expense.currency] += expense.amount

st.subheader("Overview")
summary_columns = st.container(key="summary").columns(2)
with summary_columns[0]:
    st.metric("Total Expenses", len(expenses))
with summary_columns[1]:
    st.metric("Currencies", len(currency_totals))

st.subheader("Total Amount")
currency_columns = st.columns(max(1, len(currency_totals)))
for index, (currency, total) in enumerate(sorted(currency_totals.items())):
    with currency_columns[index]:
        st.metric(f"Total ({currency})", f"{total:,.2f} {currency}")

# ---------------------------------------------------------------------------
# Expense table
# ---------------------------------------------------------------------------

st.subheader("All Expenses")


def reset_filters():
    st.session_state.filter_query = ""
    st.session_state.filter_technician = ALL_TECHNICIANS
    st.session_state.filter_category = ALL_CATEGORIES
    st.session_state.filter_from = None
    st.session_state.filter_to = None


with st.container(key="filters"):
    st.markdown('<p class="exp-card-heading">Find expenses</p>', unsafe_allow_html=True)
    query = st.text_input(
        "Search",
        placeholder="Technician, description, category or currency (press Enter)",
        key="filter_query",
    )
    filter_columns = st.columns(4)
    technician = filter_columns[0].selectbox(
        "Technician",
        [ALL_TECHNICIANS] + sorted({expense.technician_name for expense in expenses}),
        key="filter_technician",
    )
    category = filter_columns[1].selectbox(
        "Category", [ALL_CATEGORIES] + CATEGORIES, key="filter_category"
    )
    date_from = filter_columns[2].date_input("From", value=None, key="filter_from")
    date_to = filter_columns[3].date_input("To", value=None, key="filter_to")

    date_error = validate_date_range(date_from, date_to)
    if date_error:
        st.warning(f"{date_error} The date filter is not applied yet.")

    filtered_expenses = filter_expenses(
        expenses, query, technician, category, date_from, date_to
    )

    action_columns = st.columns([2, 1, 1], vertical_alignment="center")
    action_columns[0].markdown(
        f'<span class="exp-chip">{len(filtered_expenses)} of {len(expenses)}</span> '
        '<span class="exp-match">expenses match</span>',
        unsafe_allow_html=True,
    )
    action_columns[1].button(
        "Reset filters", on_click=reset_filters, use_container_width=True
    )
    can_export = bool(filtered_expenses) and not date_error
    action_columns[2].download_button(
        "Download Excel",
        data=build_excel(filtered_expenses) if can_export else b"",
        file_name=excel_filename(),
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        icon=":material/download:",
        disabled=not can_export,
        on_click="ignore",
        use_container_width=True,
    )
    st.caption(
        "Categories are estimated from each description. "
        "Date filtering uses the expense date, so undated expenses are left out."
    )

if not filtered_expenses:
    st.info("No expenses match these filters, so there is nothing to export.")
    render_footer()
    st.stop()

history_data = [
    {
        "ID": expense.id,
        "Technician": expense.technician_name,
        "Description": expense.description,
        "Category": derive_category(expense.description),
        "Amount": f"{expense.amount:,.2f}",
        "Currency": expense.currency,
        "Expense Date": (
            expense.expense_date.isoformat()
            if expense.expense_date
            else "Not specified"
        ),
        "Submitted At": expense.submitted_at.strftime("%Y-%m-%d %H:%M"),
    }
    for expense in filtered_expenses
]

# ---------------------------------------------------------------------------
# Table rows
# ---------------------------------------------------------------------------

column_names = list(history_data[0].keys())
column_widths = [0.5, 1.3, 2, 1.1, 1, 0.9, 1.2, 1.4]
cell_styles = {"Description": "exp-strong", "Amount": "exp-strong"}

with st.container(key="history_table"):
    with st.container(key="history_head"):
        for column, name in zip(st.columns(column_widths), column_names):
            column.markdown(f'<div class="exp-th">{name}</div>', unsafe_allow_html=True)

    for expense, row in zip(filtered_expenses, history_data):
        with st.container(key=f"row_{expense.id}"):
            columns = st.columns(column_widths, vertical_alignment="center")

            for column, name in zip(columns, column_names):
                value = escape(" ".join(str(row[name]).split()))
                if name == "Currency":
                    value = f'<span class="exp-chip">{value}</span>'
                column.markdown(
                    f'<div class="exp-td {cell_styles.get(name, "")}" dir="auto">'
                    f'<span class="exp-label">{name}</span>{value}</div>',
                    unsafe_allow_html=True,
                )

render_footer()
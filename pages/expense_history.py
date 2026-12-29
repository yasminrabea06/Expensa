from collections import defaultdict
from decimal import Decimal
from html import escape

import streamlit as st

from src.services.expense_service import (
    get_expense_history,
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

history_data = [
    {
        "ID": expense.id,
        "Technician": expense.technician_name,
        "Description": expense.description,
        "Amount": f"{expense.amount:,.2f}",
        "Currency": expense.currency,
        "Expense Date": (
            expense.expense_date.isoformat()
            if expense.expense_date
            else "Not specified"
        ),
        "Submitted At": expense.submitted_at.strftime("%Y-%m-%d %H:%M"),
    }
    for expense in expenses
]

# ---------------------------------------------------------------------------
# Table rows
# ---------------------------------------------------------------------------

column_names = list(history_data[0].keys())
column_widths = [0.5, 1.3, 2, 1, 0.8, 1.2, 1.4]
cell_styles = {"Description": "exp-strong", "Amount": "exp-strong"}

with st.container(key="history_table"):
    with st.container(key="history_head"):
        for column, name in zip(st.columns(column_widths), column_names):
            column.markdown(f'<div class="exp-th">{name}</div>', unsafe_allow_html=True)

    for expense, row in zip(expenses, history_data):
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
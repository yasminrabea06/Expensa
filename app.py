from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path
from uuid import uuid4

import streamlit as st

from src.core.config import settings
from src.models.expense import Expense
from src.services.submission_service import receive_submission
from src.services.extraction_service import process_submission
from src.services.expense_service import confirm_submission_expenses
from src.ui.theme import (
    apply_theme,
    render_sidebar,
    render_topbar,
    render_footer,
)


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="Expensa | Expense Management",
    page_icon="🧾",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# SHARED UI
# ============================================================

apply_theme()
render_sidebar()
render_topbar()


# ============================================================
# SESSION STATE
# ============================================================

DEFAULT_STATE = {
    "submission_stage": "input",
    "submission_id": None,
    "review_expenses": [],
    "clarification_question": None,
    "processing_error": None,
}

for key, value in DEFAULT_STATE.items():
    if key not in st.session_state:
        st.session_state[key] = value


def reset_submission():
    """Reset the current submission workflow."""

    for key, value in DEFAULT_STATE.items():
        st.session_state[key] = value

    for key in list(st.session_state.keys()):
        if (
            key in {"technician_name", "expense_text", "receipt_image"}
            or key.startswith("include_")
            or key.startswith("description_")
            or key.startswith("amount_")
            or key.startswith("currency_")
            or key.startswith("has_date_")
            or key.startswith("date_")
        ):
            del st.session_state[key]


# ============================================================
# RECEIPT STORAGE
# ============================================================

def save_receipt(uploaded_file):
    """Save an uploaded receipt using a generated safe filename."""

    receipt_directory = settings.DATABASE_PATH.parent / "receipts"
    receipt_directory.mkdir(parents=True, exist_ok=True)

    extension = Path(uploaded_file.name).suffix.lower()

    if extension not in {".png", ".jpg", ".jpeg"}:
        raise ValueError("Unsupported receipt image format.")

    filename = f"{uuid4().hex}{extension}"
    receipt_path = receipt_directory / filename

    receipt_path.write_bytes(uploaded_file.getvalue())

    return str(receipt_path)


# ============================================================
# PAGE COMPONENTS
# ============================================================

def render_hero(eyebrow, title, highlighted, description):
    """Render a consistent page heading."""

    st.markdown(
        f"""
        <div class="exp-hero">
            <div class="exp-eyebrow">✦ &nbsp; {eyebrow}</div>
            <h1 class="exp-hero-title">
                {title} <span class="exp-gradient-text">{highlighted}</span>
            </h1>
            <p class="exp-hero-description">{description}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def process_existing_submission(submission_id):
    """Retry extraction for an already recorded submission."""

    result = process_submission(submission_id)

    st.session_state.review_expenses = result.expenses
    st.session_state.clarification_question = (
        result.clarification_question
    )
    st.session_state.processing_error = None

    if result.needs_clarification or not result.expenses:
        st.session_state.submission_stage = "clarification"
    else:
        st.session_state.submission_stage = "review"


# ============================================================
# INPUT PAGE
# ============================================================

def render_input_page():

    render_hero(
        eyebrow="EXPENSE SUBMISSION PORTAL",
        title="Expenses,",
        highlighted="made simple.",
        description=(
            "Submit your expenses in Arabic or English. "
            "Upload a receipt, describe your spending, "
            "and let Expensa organize the details."
        ),
    )

    with st.container(border=True):

        st.markdown(
            """
            <p class="exp-card-heading">New expense submission</p>
            <p class="exp-card-subheading">
                Enter your details below to get started.
            </p>
            """,
            unsafe_allow_html=True,
        )

        with st.form("expense_submission_form", clear_on_submit=False):

            technician_name = st.text_input(
                "Technician name",
                placeholder="Enter your full name",
                key="technician_name",
            )

            expense_text = st.text_area(
                "Expense details",
                placeholder=(
                    "Describe your expenses in Arabic or English...\n\n"
                    "Example: I spent 200 EGP on fuel "
                    "and 150 EGP on lunch."
                ),
                height=150,
                key="expense_text",
            )

            receipt_image = st.file_uploader(
                "Receipt image (optional)",
                type=["png", "jpg", "jpeg"],
                help="Upload a clear photo of your receipt.",
                key="receipt_image",
            )

            st.caption(
                "You can submit text, a receipt image, or both."
            )

            submitted = st.form_submit_button(
                "Analyze my expenses  →",
                use_container_width=True,
            )

    if submitted:

        if not technician_name.strip():
            st.error("Please enter the technician name.")

        elif not expense_text.strip() and receipt_image is None:
            st.error(
                "Please enter expense details or upload a receipt."
            )

        else:
            try:
                with st.spinner("Preparing your submission..."):

                    image_path = (
                        save_receipt(receipt_image)
                        if receipt_image is not None
                        else None
                    )

                    submission_id = receive_submission(
                        technician_name=technician_name,
                        raw_text=expense_text or None,
                        image_path=image_path,
                    )

                    st.session_state.submission_id = submission_id

                with st.spinner(
                    "AI is analyzing your submission. "
                    "This may take a moment..."
                ):
                    process_existing_submission(submission_id)

                st.rerun()

            except Exception as error:
                st.session_state.processing_error = str(error)
                st.session_state.submission_stage = "failed"
                st.rerun()


# ============================================================
# REVIEW PAGE
# ============================================================

def render_review_page():

    render_hero(
        eyebrow="REVIEW YOUR EXPENSES",
        title="Almost",
        highlighted="there.",
        description=(
            "Review the information extracted by AI. "
            "Edit any incorrect details before confirming."
        ),
    )

    st.info(
        "Nothing is saved as an expense until you confirm. "
        "Please verify every amount and description."
    )

    if not st.session_state.review_expenses:
        st.warning("There are no expenses available for review.")

        if st.button("Start a new submission"):
            reset_submission()
            st.rerun()

        return

    edited_expenses = []

    with st.form("expense_review_form"):

        for index, expense in enumerate(
            st.session_state.review_expenses
        ):

            st.markdown(f"**Expense {index + 1}**")

            include_expense = st.checkbox(
                "Include this expense",
                value=True,
                key=f"include_{index}",
            )

            description = st.text_input(
                "Description",
                value=expense.description or "",
                key=f"description_{index}",
            )

            col1, col2 = st.columns(2)

            with col1:
                amount = st.text_input(
                    "Amount",
                    value=(
                        str(expense.amount)
                        if expense.amount is not None
                        else ""
                    ),
                    key=f"amount_{index}",
                    placeholder="e.g. 250.00",
                )

            with col2:
                currency = st.text_input(
                    "Currency",
                    value=expense.currency or "EGP",
                    max_chars=3,
                    key=f"currency_{index}",
                )

            has_date = st.checkbox(
                "Specify expense date",
                value=expense.expense_date is not None,
                key=f"has_date_{index}",
            )

            expense_date = None

            if has_date:
                expense_date = st.date_input(
                    "Expense date",
                    value=expense.expense_date or date.today(),
                    key=f"date_{index}",
                )

            edited_expenses.append(
                {
                    "include": include_expense,
                    "description": description,
                    "amount": amount,
                    "currency": currency,
                    "expense_date": expense_date,
                }
            )

            if index < len(st.session_state.review_expenses) - 1:
                st.divider()

        st.divider()

        confirm_clicked = st.form_submit_button(
            "Confirm and save expenses  ✓",
            use_container_width=True,
        )

    if confirm_clicked:

        expenses_to_save = []

        try:
            for item in edited_expenses:

                if not item["include"]:
                    continue

                description = item["description"].strip()

                if not description:
                    raise ValueError(
                        "Every included expense needs a description."
                    )

                try:
                    amount_value = Decimal(item["amount"].strip())

                except (InvalidOperation, AttributeError):
                    raise ValueError(
                        "Please enter a valid amount for every included expense."
                    )

                currency_value = item["currency"].strip().upper()

                if len(currency_value) != 3:
                    raise ValueError(
                        "Currency must contain exactly 3 letters, "
                        "for example EGP or USD."
                    )

                expense = Expense(
                    description=description,
                    amount=amount_value,
                    currency=currency_value,
                    expense_date=item["expense_date"],
                )

                expenses_to_save.append(expense)

            if not expenses_to_save:
                raise ValueError(
                    "Select at least one expense to confirm."
                )

            with st.spinner("Saving confirmed expenses..."):

                confirm_submission_expenses(
                    submission_id=st.session_state.submission_id,
                    expenses=expenses_to_save,
                )

            st.session_state.submission_stage = "success"
            st.rerun()

        except Exception as error:
            st.error(str(error))

    if st.button("Discard and start a new submission"):
        reset_submission()
        st.rerun()


# ============================================================
# CLARIFICATION PAGE
# ============================================================

def render_clarification_page():

    render_hero(
        eyebrow="MORE INFORMATION NEEDED",
        title="Let's",
        highlighted="clarify.",
        description=(
            "Some information could not be identified confidently. "
            "Please review the clarification request."
        ),
    )

    st.warning(
        st.session_state.clarification_question
        or (
            "The AI could not identify enough information. "
            "Please check the receipt and your original description."
        )
    )

    st.info(
        "Your original submission has been recorded, "
        "but no expenses have been saved. "
        "The current version does not yet support adding "
        "clarification to the same submission."
    )

    if st.button("Start a new submission"):
        reset_submission()
        st.rerun()


# ============================================================
# FAILED PAGE
# ============================================================

def render_failed_page():

    render_hero(
        eyebrow="PROCESSING ISSUE",
        title="Let's try",
        highlighted="again.",
        description=(
            "Your original submission was recorded, "
            "but processing could not be completed."
        ),
    )

    st.error(
        "We couldn't process this submission. "
        "No expenses have been saved."
    )

    with st.expander("Technical details"):
        st.code(
            st.session_state.processing_error or "Unknown error"
        )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Retry processing", use_container_width=True):

            try:
                with st.spinner("Retrying AI extraction..."):
                    process_existing_submission(
                        st.session_state.submission_id
                    )

                st.rerun()

            except Exception as error:
                st.session_state.processing_error = str(error)
                st.rerun()

    with col2:
        if st.button("Start over", use_container_width=True):
            reset_submission()
            st.rerun()


# ============================================================
# SUCCESS PAGE
# ============================================================

def render_success_page():

    render_hero(
        eyebrow="COMPLETED SUCCESSFULLY",
        title="All",
        highlighted="done.",
        description=(
            "Your expenses have been reviewed "
            "and saved successfully."
        ),
    )

    st.success(
        "Your confirmed expenses are now saved in Expensa."
    )

    st.page_link(
        "pages/expense_history.py",
        label="View expense history",
        icon=":material/receipt_long:",
    )

    if st.button("Submit another expense"):
        reset_submission()
        st.rerun()


# ============================================================
# PAGE ROUTER
# ============================================================

stage = st.session_state.submission_stage

if stage == "input":
    render_input_page()

elif stage == "review":
    render_review_page()

elif stage == "clarification":
    render_clarification_page()

elif stage == "failed":
    render_failed_page()

elif stage == "success":
    render_success_page()

else:
    reset_submission()
    st.rerun()


# ============================================================
# FOOTER
# ============================================================

render_footer()
# Expensa

**Smart Expense Management**

Expensa is an AI-powered expense management application built for the
Sprint 1 individual project. It helps field technicians submit expenses
using natural-language messages or receipt images, extracts structured
expense details, and allows users to review saved expenses.

## Project Overview

Field technicians may incur expenses such as:

-   Fuel
-   Parking
-   Spare parts
-   Meals

Instead of filling out a traditional expense form, a technician can
describe one or more expenses in a chat message or attach a receipt
image. Expensa processes the submission and extracts the available
expense information into a structured format.

**Important:** Expense amounts must never be guessed. If the amount is
missing, unclear, or uncertain, the application should ask the user to
clarify it before the expense is saved.

## Main Features

-   **Chat-based expense submission:** Submit expenses using
    natural-language messages.
-   **Receipt image submission:** Attach receipt images for expense
    information extraction.
-   **Structured extraction:** Convert submitted messages and receipt
    details into structured expense records.
-   **Multiple expenses per message:** Support messages containing more
    than one expense.
-   **Review and correction:** Allow the technician to review and
    correct extracted details before confirming and saving.
-   **Expense history:** View previously saved expenses.
-   **Error handling:** Communicate processing failures clearly and
    allow the user to retry without crashing the application.

## Technology Stack

Update this section to match the libraries and services used in the
final implementation.

-   **Language:** Python
-   **Application interface:** Streamlit
-   **AI / LLM:** \[Add the model provider and model used\]
-   **Image processing / OCR:** \[Add the library or service used, if
    applicable\]
-   **Storage:** \[Add the database or storage method used\]
-   **Other dependencies:** See `requirements.txt`

## Getting Started

### 1. Clone the repository

``` bash
git clone <REPOSITORY_URL>
cd <PROJECT_DIRECTORY>
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

``` powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root, or use the configuration
method supported by the application.

Add the required API credentials and configuration values. For example:

``` env
OPENAI_API_KEY=your_api_key_here
```

Replace this example with the exact variable names required by your
implementation.

**Security:** Never commit API keys, passwords, or other secrets to
GitHub. Keep `.env` out of version control and provide a `.env.example`
file containing placeholder values only.

### 5. Run the application

Use the Streamlit entry-point file from your project. For example:

``` bash
streamlit run <STREAMLIT_ENTRY_FILE>.py
```

Replace `<STREAMLIT_ENTRY_FILE>.py` with the actual entry-point
filename.

## How to Use

1.  Launch the application.
2.  Open the expense submission page.
3.  Enter an expense description in the chat or attach a receipt image.
4.  Review the extracted expense information.
5.  Correct any inaccurate details or clarify missing information when
    requested.
6.  Confirm the details to save the expense.
7.  Open the expense history page to view saved records.

If extraction fails or the submitted information is unclear, follow the
application's message and retry or provide clarification. Do not confirm
an expense with an uncertain amount.

## Project Structure

The exact structure may vary. Update this example to reflect the final
repository:

``` text
Expensa/
├── <application_entry_point>.py
├── <ui_or_pages>/
├── <source_code>/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Data and Privacy

-   Keep API credentials and other secrets outside the source code.
-   Do not upload real receipts or personal expense information to a
    public repository.
-   Use sample or anonymized data when demonstrating the application.
-   Document the storage location and any data-retention considerations
    based on the final implementation.

## Error Handling and Accuracy

Expensa should clearly communicate errors during message processing,
image processing, AI extraction, or saving.

The application should:

-   Avoid crashing when an operation fails.
-   Explain the problem in a user-friendly way.
-   Allow retrying when appropriate.
-   Ask for clarification when important information is missing or
    uncertain.
-   Never invent or guess an expense amount.

## Scope

This project was developed as an individual Sprint 1 assignment for an
Applied AI & GenAI Development track.

The focus is on AI-assisted expense submission, extraction, user review,
and expense history. Features not implemented in the final application
should not be presented as available.

## Author

**Designed & Developed by Yasmine**

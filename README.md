# Expensa

**Smart Expense Management**

Expensa is an AI-powered expense management application developed as an individual Sprint 1 project for the Applied AI & GenAI Development track.

It helps field technicians submit business expenses through natural-language messages or receipt images. Using Google Gemini, the application extracts structured expense information, validates the results, and allows technicians to review and correct the extracted details before confirming them.

## Project Overview

Field technicians may incur business expenses such as:

- Fuel
- Parking
- Spare parts
- Meals

Instead of filling out traditional expense forms, technicians can describe one or more expenses in a chat message or attach a receipt image.

Expensa processes the submission and extracts available expense information into structured records.

**Important:** Expense amounts must never be guessed. When essential information is missing or unclear, the application requests clarification or allows the technician to correct the extracted information before confirmation.

## Main Features

### Expense Submission
- Submit expenses using natural-language messages.
- Upload receipt images.
- Combine text descriptions and receipt images in one submission.
- Support multiple expenses in a single submission.

### AI-Powered Extraction
- Use Google Gemini for text and receipt image understanding.
- Extract expense descriptions, amounts, currencies, and dates when available.
- Convert extraction results into structured data.
- Validate extracted information using Pydantic models.
- Request clarification when essential information is incomplete or unclear.

### Review and Confirmation
- Review extracted expenses before saving.
- Edit descriptions, amounts, currencies, and dates.
- Include or exclude individual expenses.
- Confirm expenses before storing them.

### Expense History
- View confirmed expense records.
- Search expenses.
- Filter by technician and expense category.
- Filter records by date range.
- View summary metrics for filtered results.
- Export filtered expense records to Excel.

### Error Handling
- Handle AI extraction and API errors.
- Display understandable error messages.
- Support retrying failed processing operations.
- Avoid application crashes when processing fails.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| User Interface | Streamlit |
| AI / LLM | Google Gemini API (Gemini 2.5 Flash) |
| AI Integration | Google Gen AI SDK |
| Data Validation | Pydantic |
| Database | SQLite |
| Data Processing | Pandas |
| Image Handling | Pillow |
| Excel Export | OpenPyXL |
| Configuration | Python-dotenv |
| Testing | Pytest |

## Getting Started

### Prerequisites

- Python installed on your system.
- A Google Gemini API key.

### 1. Clone the Repository

```bash
git clone <REPOSITORY_URL>
cd expensa
```

Replace `<REPOSITORY_URL>` with your repository URL.

### 2. Create and Activate a Virtual Environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory and add:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
DATABASE_PATH=data/expensa.db
```

Replace `your_gemini_api_key` with your actual Google Gemini API key.

**Security:** Never commit your `.env` file, API keys, or other secrets to version control. The repository includes an `.env.example` file for configuration reference.

### 5. Run the Application

Start the Streamlit application using:

```bash
streamlit run app.py
```

Streamlit will provide a local URL to access the application in your browser.

## How to Use

1. Launch the application.
2. Enter the technician's name.
3. Submit an expense description, upload a receipt image, or provide both.
4. Wait for the AI extraction process.
5. Review the extracted expense information.
6. Correct inaccurate details or follow clarification instructions when needed.
7. Include or exclude expenses as appropriate.
8. Confirm the expenses to save them.
9. Open the Expense History page to search, filter, and export confirmed records.

If processing fails, follow the displayed instructions to retry or start a new submission.

## Project Structure

```text
expensa/
│
├── data/
│   └── expensa.db
│
├── database/
│   └── receipts/
│
├── pages/
│   └── expense_history.py
│
├── src/
│   ├── core/
│   ├── database/
│   ├── integrations/
│   │   └── llm/
│   ├── models/
│   ├── repositories/
│   ├── services/
│   └── ui/
│
├── tests/
├── test_images/
│
├── .env.example
├── .gitignore
├── app.py
├── requirements.txt
└── README.md
```

## Running Tests

Expensa includes automated unit tests covering the main application components:

- Expense and submission models.
- Expense and submission repositories.
- Submission and expense services.
- AI extraction service.
- Gemini API integration.
- Expense filtering and Excel export.

Run the complete test suite:

```bash
python -m pytest -v
```

## Data and Privacy

- API credentials are stored in environment variables rather than source code.
- SQLite is used for persistent expense and submission storage.
- Receipt images are stored separately from database records.
- Database files, environment secrets, and uploaded receipt images should not be committed to a public repository.
- Sample images should be used when demonstrating the application.

## Project Scope

This project focuses on AI-assisted expense submission, structured information extraction, technician review and confirmation, and expense history management.

Administrative approval workflows, advanced analytics, and other features outside the implemented scope are not included.

## Author

**Designed & Developed by Yasmine**

# SmartDocs – AI Invoice Processing System

## Project Overview

SmartDocs is an AI-powered invoice processing application that extracts invoice information from PDF files, validates financial details, and detects duplicate invoices.

The application uses Google Gemini AI for information extraction and Python-based validation logic to identify possible invoice issues.

It does not automatically approve or pay invoices. Human approval is always required.

## Features

- Upload PDF invoices.
- Extract vendor name, invoice number, dates, currency, line items, subtotal, tax, and total.
- Validate required invoice fields.
- Detect subtotal and tax calculation mismatches.
- Identify duplicate invoices.
- Flag invoices requiring human review.
- Display extracted information through a Streamlit interface.

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- PyMuPDF
- Pandas
- python-dotenv

## Project Structure

```text
invoice-processing-ai/
│
├── src/
│   ├── __init__.py
│   ├── invoice_extractor.py
│   ├── invoice_validator.py
│   └── duplicate_checker.py
│
├── tests/
│   └── test_invoice.py
│
├── sample_invoices/
│
├── docs/
│   ├── QUESTIONS_AND_ASSUMPTIONS.md
│   └── VERIFICATION_LOG.md
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd invoice-processing-ai
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API Key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never upload your API key to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

## Run Tests

```bash
python tests/test_invoice.py
```

## Verification

The application was tested with five invoice scenarios:

1. Valid invoice.
2. Missing invoice number.
3. Incorrect invoice total.
4. Duplicate invoice.
5. Missing vendor name.

All five scenarios produced the expected results during manual testing.

## Limitations

- Supports text-based PDF invoices only.
- OCR for scanned PDFs is not implemented.
- Duplicate history is maintained only during the current application session.
- Complex tax and discount calculations may require additional validation.

## Human Approval

The application is designed to assist invoice reviewers, not replace them.

Every invoice requires final review and approval by an authorized human.
# The Invoice That Almost Got Paid: Yash Ankush Chavan

## The problem, in my words

Invoice processing requires careful verification before an invoice is approved for payment. Missing information, incorrect totals, and duplicate invoices can lead to payment errors.

The goal of this project is to build an AI-powered invoice processing system that extracts invoice information, validates important fields, and identifies potential issues.

The system assists human reviewers but never automatically approves or pays an invoice.

## Questions I asked (and the answers), and questions I'd still ask

### Questions I considered

1. What should happen if the invoice number is missing?
   - The system flags the missing invoice number and requires human review.

2. What if the invoice total does not match the subtotal plus tax?
   - The system identifies the mismatch and flags the invoice.

3. How should duplicate invoices be detected?
   - The system compares normalized vendor names and invoice numbers.

4. What if the PDF contains unreadable or incomplete information?
   - The system should flag missing or incomplete information for human review.

5. Should an invoice be automatically approved if all checks pass?
   - No. Human approval is always required.

### Questions I'd still ask

- Should scanned invoices be supported through OCR?
- Should duplicate history be stored permanently in a database?
- Are there specific invoice formats or tax rules that must be supported?
- Should the system integrate with an existing accounting or ERP platform?

## Assumptions I made

- The application currently supports text-based PDF invoices.
- Scanned PDFs requiring OCR are outside the current implementation.
- Missing information is represented as null.
- Invoice dates are extracted in a standardized format.
- The currency is extracted from the invoice.
- Subtotal plus tax is compared with the invoice total.
- Duplicate detection uses vendor name and invoice number.
- Duplicate history is maintained in the current Streamlit session.
- AI-extracted information may contain errors and must be reviewed.
- No invoice is automatically approved or paid.

## What I built and how to run it

### Project Overview

SmartDocs AI Invoice Processing System uses Gemini AI to extract important information from invoice PDFs and validate the extracted details.

### Features

- PDF invoice upload.
- AI-powered invoice data extraction using Gemini.
- Vendor name and invoice number extraction.
- Invoice date and due date extraction.
- Line-item extraction.
- Subtotal, tax, and total extraction.
- Required-field validation.
- Invoice total mismatch detection.
- Duplicate invoice detection.
- Human review status.
- Streamlit dashboard.

### Technology Stack

- Python
- Streamlit
- Google Gemini API
- Pandas
- PyMuPDF
- Python-dotenv

### Project Structure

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

### How to Run Locally

1. Clone the repository:

```bash
git clone https://github.com/yash2119-Max/invoice-processing-ai.git
```

2. Navigate to the project folder:

```bash
cd invoice-processing-ai
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Configure the Gemini API key in a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

Keep the API key private. Never commit the `.env` file to GitHub.

7. Run the application:

```bash
streamlit run app.py
```

### Live Application

[SmartDocs AI Invoice Processing Dashboard](https://invoice-processing-ai-smartdocs-invoice-checker.streamlit.app/)

## How I checked it works

I performed three automated test checks and five manual invoice verification scenarios.

### Automated Tests

1. Valid invoice test.
2. Invalid invoice and total mismatch test.
3. Duplicate invoice test.

All three automated test checks passed.

### Manual Verification Scenarios

| Test Case | Expected Result | Actual Result |
|---|---|---|
| Valid Invoice | No obvious issue detected | Passed |
| Missing Invoice Number | Human review required | Passed |
| Incorrect Invoice Total | Mismatch detected | Passed |
| Duplicate Invoice | Duplicate detected | Passed |
| Missing Vendor Name | Human review required | Passed |

### Important Safety Decision

Even when an invoice passes all validation checks, the application displays:

**NO OBVIOUS ISSUE DETECTED - HUMAN APPROVAL REQUIRED**

The application does not automatically approve or process payments.

## How I used AI tools

I used AI tools as development assistance for understanding requirements, exploring implementation approaches, debugging errors, and improving the application.

Gemini API is integrated into the application to extract structured invoice information from PDF text.

I also tested the extracted information against validation rules instead of blindly trusting AI-generated results.

The final validation and review decisions are handled through application logic.

## What I'd do next with more time

- Add OCR support for scanned invoices.
- Improve extraction accuracy for different invoice layouts.
- Store invoice history in a persistent database.
- Add authentication and user roles.
- Improve duplicate detection with additional invoice attributes.
- Add more automated and edge-case tests.
- Integrate with accounting and ERP systems.
- Improve error handling and logging.

## Demo: minute video

**Demo Video:** . https://youtu.be/tIfh7KUPHJ8

**Live Application:** https://invoice-processing-ai-smartdocs-invoice-checker.streamlit.app/

**GitHub Repository:** https://github.com/yash2119-Max/invoice-processing-ai
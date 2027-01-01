import sys
import os

# Add project root to Python path
PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)
sys.path.insert(0, PROJECT_ROOT)

from src.invoice_validator import validate_invoice
from src.duplicate_checker import check_duplicate


def test_valid_invoice():
    invoice = {
        "vendor_name": "ABC Technologies",
        "invoice_number": "INV-101",
        "invoice_date": "2026-12-20",
        "subtotal": 1000,
        "tax": 180,
        "total": 1180
    }

    result = validate_invoice(invoice)

    assert result["issues"] == []
    assert result["status"] == (
        "NO OBVIOUS ISSUE DETECTED - HUMAN APPROVAL REQUIRED"
    )

    print("Test 1 Passed: Valid invoice")


def test_invalid_invoice():
    invoice = {
        "vendor_name": "ABC Technologies",
        "invoice_number": "INV-102",
        "invoice_date": "2026-12-20",
        "subtotal": 1000,
        "tax": 180,
        "total": 1500
    }

    result = validate_invoice(invoice)

    assert len(result["issues"]) > 0

    print("Test 2 Passed: Total mismatch detected")


def test_duplicate_invoice():
    invoice = {
        "vendor_name": "ABC Technologies",
        "invoice_number": "INV-101"
    }

    existing_invoices = [
        {
            "vendor_name": "ABC Technologies",
            "invoice_number": "INV-101"
        }
    ]

    result = check_duplicate(invoice, existing_invoices)

    assert result["is_duplicate"] is True

    print("Test 3 Passed: Duplicate invoice detected")


if __name__ == "__main__":
    test_valid_invoice()
    test_invalid_invoice()
    test_duplicate_invoice()

    print("\nAll tests completed successfully!")
from datetime import datetime


def validate_invoice(invoice):

    issues = []
    warnings = []

    required_fields = [
        "vendor_name",
        "invoice_number",
        "invoice_date",
        "total"
    ]

    # 1. Required field validation
    for field in required_fields:
        if invoice.get(field) is None or invoice.get(field) == "":
            issues.append(f"Missing required field: {field}")

    # 2. Numeric validation
    subtotal = invoice.get("subtotal")
    tax = invoice.get("tax")
    total = invoice.get("total")

    for field, value in [
        ("subtotal", subtotal),
        ("tax", tax),
        ("total", total)
    ]:
        if value is not None:
            try:
                number = float(value)

                if number < 0:
                    issues.append(f"{field} cannot be negative.")

            except (ValueError, TypeError):
                issues.append(f"Invalid numeric value: {field}")

    # 3. Total calculation validation
    if subtotal is not None and tax is not None and total is not None:
        try:
            calculated_total = round(
                float(subtotal) + float(tax), 2
            )

            if abs(calculated_total - float(total)) > 0.02:
                issues.append(
                    f"Total mismatch: Expected {calculated_total}, "
                    f"but invoice shows {total}"
                )

        except (ValueError, TypeError):
            pass

    # 4. Invoice date validation
    invoice_date = invoice.get("invoice_date")

    if invoice_date:
        try:
            parsed_date = datetime.strptime(
                invoice_date, "%Y-%m-%d"
            )

            if parsed_date.date() > datetime.today().date():
                warnings.append("Invoice date is in the future.")

        except ValueError:
            warnings.append("Invoice date format is invalid.")

    # 5. Final decision
    if issues or warnings:
        status = "HUMAN REVIEW REQUIRED"
    else:
        status = "NO OBVIOUS ISSUE DETECTED - HUMAN APPROVAL REQUIRED"

    return {
        "status": status,
        "issues": issues,
        "warnings": warnings
    }
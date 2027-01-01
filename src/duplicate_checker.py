def check_duplicate(invoice, existing_invoices):
    
    vendor = invoice.get("vendor_name")
    invoice_number = invoice.get("invoice_number")

    if not vendor or not invoice_number:
        return {
            "is_duplicate": False,
            "message": "Cannot check duplicate: vendor or invoice number missing."
        }

    for existing in existing_invoices:

        if (
            existing.get("vendor_name", "").strip().lower()
            == vendor.strip().lower()
            and
            existing.get("invoice_number", "").strip().lower()
            == invoice_number.strip().lower()
        ):
            return {
                "is_duplicate": True,
                "message": "Duplicate invoice detected. Human review required."
            }

    return {
        "is_duplicate": False,
        "message": "No matching duplicate found."
    }
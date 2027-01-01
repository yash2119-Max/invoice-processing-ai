# Questions and Assumptions

## 1. Questions Considered

1. What if the invoice number is missing?
2. What if the vendor name is missing?
3. What if the invoice total does not match the subtotal and tax?
4. What if the same invoice is uploaded more than once?
5. What if the uploaded PDF contains no readable text?
6. What if the AI extraction returns incomplete or incorrect information?

## 2. Assumptions

- The application accepts PDF invoices only.
- The application currently supports text-based PDFs.
- Scanned PDFs requiring OCR are not supported.
- Missing information is represented as null instead of being guessed.
- Invoice dates are converted to YYYY-MM-DD format when unambiguous.
- Currency is preserved as extracted from the invoice.
- The expected total is calculated using subtotal + tax.
- Duplicate detection checks vendor name and invoice number.
- Duplicate history is maintained only during the current application session.
- All extracted information must be reviewed by a human.

## 3. Human Review and Safety

The application does not automatically approve or pay invoices.

Invoices with missing required fields, total mismatches, warnings, or duplicate records are marked as HUMAN REVIEW REQUIRED.

Even when no obvious issue is detected, final approval must be completed by an authorized human reviewer.

## 4. Known Limitations

- OCR for scanned PDF invoices is not implemented.
- Duplicate history is not permanently stored.
- Complex invoice calculations involving discounts, shipping charges, or multiple tax types may require additional validation.
- AI extraction may occasionally return incomplete or inaccurate information.

## 5. Future Improvements

- Add OCR support for scanned invoices.
- Store invoice history in a database.
- Improve validation for discounts and multiple tax types.
- Add support for additional invoice formats.
- Add authentication and user access controls.
import streamlit as st
import pandas as pd

from src.invoice_extractor import (
    extract_text_from_pdf,
    extract_invoice
)

from src.invoice_validator import validate_invoice
from src.duplicate_checker import check_duplicate


# Page configuration
st.set_page_config(
    page_title="SmartDocs Invoice Checker",
    page_icon="📄",
    layout="wide"
)


# Session state
if "existing_invoices" not in st.session_state:
    st.session_state.existing_invoices = []


# Application heading
st.title("📄 SmartDocs - AI Invoice Processing")
st.write(
    "Upload an invoice PDF to extract details, "
    "validate information, and detect duplicates."
)

st.warning(
    "This application does not approve or pay invoices. "
    "Every invoice requires human approval."
)


# Invoice upload
st.subheader("1. Upload Invoice")

uploaded_file = st.file_uploader(
    "Choose an invoice PDF",
    type=["pdf"]
)


if uploaded_file is not None:

    st.success(f"Uploaded: {uploaded_file.name}")

    if st.button("Process Invoice", type="primary"):

        try:
            with st.spinner("Extracting invoice information..."):

                # Extract PDF text
                invoice_text = extract_text_from_pdf(uploaded_file)

                # Extract invoice details using Gemini
                invoice_data = extract_invoice(invoice_text)

            st.success("Invoice information extracted!")

            # Validate invoice
            validation_result = validate_invoice(invoice_data)

            # Check duplicate
            duplicate_result = check_duplicate(
                invoice_data,
                st.session_state.existing_invoices
            )

            # Display extracted details
            st.subheader("2. Extracted Invoice Details")

            st.json(invoice_data)

            # Display line items
            line_items = invoice_data.get("line_items")

            if isinstance(line_items, list) and line_items:
                st.subheader("3. Invoice Line Items")
                st.dataframe(
                    pd.DataFrame(line_items),
                    use_container_width=True
                )

            # Validation results
            st.subheader("4. Validation Results")

            if validation_result["issues"]:
                st.error("Issues Found")

                for issue in validation_result["issues"]:
                    st.write(f"❌ {issue}")

            if validation_result["warnings"]:
                st.warning("Warnings")

                for warning in validation_result["warnings"]:
                    st.write(f"⚠️ {warning}")

            if not validation_result["issues"] and not validation_result["warnings"]:
                st.success("No validation issues detected.")

            # Duplicate results
            st.subheader("5. Duplicate Detection")

            if duplicate_result["is_duplicate"]:
                st.error(duplicate_result["message"])

            else:
                st.info(duplicate_result["message"])

            # Final status
            st.subheader("6. Final Review Status")

            if (
                validation_result["issues"]
                or validation_result["warnings"]
                or duplicate_result["is_duplicate"]
            ):
                st.error("HUMAN REVIEW REQUIRED")

            else:
                st.success(
                    "NO OBVIOUS ISSUE DETECTED - "
                    "HUMAN APPROVAL REQUIRED"
                )

            # Save invoice for future duplicate checks
            if not duplicate_result["is_duplicate"]:
                st.session_state.existing_invoices.append(
                    invoice_data
                )

            st.info(
                "Final payment or approval must always be "
                "completed by an authorized human reviewer."
            )

        except Exception as e:
            st.error(f"Error processing invoice: {str(e)}")


# Sidebar
st.sidebar.title("About")
st.sidebar.write(
    "SmartDocs uses Gemini AI to extract invoice information "
    "and Python validation logic to identify possible issues."
)

st.sidebar.write(
    f"Invoices processed: {len(st.session_state.existing_invoices)}"
)

if st.sidebar.button("Clear Invoice History"):
    st.session_state.existing_invoices = []
    st.rerun()
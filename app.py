import streamlit as st
import pandas as pd

from src.invoice_extractor import (
    extract_text_from_pdf,
    extract_invoice
)
from src.invoice_validator import validate_invoice
from src.duplicate_checker import check_duplicate


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="SmartDocs | Invoice Intelligence",
    page_icon="📄",
    layout="wide"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background-color: #F5F7FB;
}

.main-title {
    font-size: 32px;
    font-weight: 700;
    color: #142D4E;
}

.subtitle {
    color: #64748B;
    font-size: 15px;
    margin-bottom: 25px;
}

.metric-card {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}

.metric-label {
    color: #64748B;
    font-size: 14px;
}

.metric-value {
    color: #142D4E;
    font-size: 27px;
    font-weight: 700;
}

.section-title {
    color: #142D4E;
    font-size: 21px;
    font-weight: 650;
    margin-top: 25px;
}

div.stButton > button[kind="primary"] {
    background-color: #17365D;
    border: none;
    color: white;
    border-radius: 8px;
    font-weight: 600;
}

div.stButton > button[kind="primary"]:hover {
    background-color: #244B78;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "existing_invoices" not in st.session_state:
    st.session_state.existing_invoices = []

if "processed_count" not in st.session_state:
    st.session_state.processed_count = 0

if "valid_count" not in st.session_state:
    st.session_state.valid_count = 0

if "duplicate_count" not in st.session_state:
    st.session_state.duplicate_count = 0

if "review_count" not in st.session_state:
    st.session_state.review_count = 0


# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">📄 SmartDocs Invoice Intelligence</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-powered invoice extraction, validation and duplicate detection.'
    '</div>',
    unsafe_allow_html=True
)

st.info(
    "🔒 This application assists invoice review only. "
    "It does not automatically approve or pay invoices. "
    "Final approval always requires an authorized human reviewer."
)


# ---------------- SUMMARY CARDS ----------------

st.markdown(
    '<div class="section-title">Dashboard Overview</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

metrics = [
    ("Total Processed", st.session_state.processed_count),
    ("No Issues Found", st.session_state.valid_count),
    ("Duplicates", st.session_state.duplicate_count),
    ("Review Required", st.session_state.review_count)
]

for col, (label, value) in zip(
    [col1, col2, col3, col4], metrics
):
    with col:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


# ---------------- UPLOAD SECTION ----------------

st.markdown(
    '<div class="section-title">Upload Invoice</div>',
    unsafe_allow_html=True
)

uploaded_file = st.file_uploader(
    "Choose an invoice PDF",
    type=["pdf"],
    help="Upload a text-based PDF invoice for processing."
)


# ---------------- PROCESS INVOICE ----------------

if uploaded_file is not None:

    st.success(f"Selected file: {uploaded_file.name}")

    if st.button("⚡ Process Invoice", type="primary"):

        try:

            with st.spinner("AI is extracting invoice information..."):

                invoice_text = extract_text_from_pdf(uploaded_file)

                invoice_data = extract_invoice(invoice_text)

            validation_result = validate_invoice(invoice_data)

            duplicate_result = check_duplicate(
                invoice_data,
                st.session_state.existing_invoices
            )

            st.session_state.processed_count += 1

            is_review_required = (
                validation_result["issues"]
                or validation_result["warnings"]
                or duplicate_result["is_duplicate"]
            )

            if duplicate_result["is_duplicate"]:
                st.session_state.duplicate_count += 1

            if is_review_required:
                st.session_state.review_count += 1
            else:
                st.session_state.valid_count += 1

            if not duplicate_result["is_duplicate"]:
                st.session_state.existing_invoices.append(
                    invoice_data
                )

            st.success("Invoice extracted successfully!")

            # ---------------- EXTRACTED DETAILS ----------------

            st.markdown(
                '<div class="section-title">Extracted Invoice Details</div>',
                unsafe_allow_html=True
            )

            c1, c2, c3 = st.columns(3)

            with c1:
                st.metric(
                    "Vendor",
                    invoice_data.get("vendor_name") or "Not available"
                )

            with c2:
                st.metric(
                    "Invoice Number",
                    invoice_data.get("invoice_number") or "Not available"
                )

            with c3:
                st.metric(
                    "Invoice Date",
                    invoice_data.get("invoice_date") or "Not available"
                )

            c4, c5, c6 = st.columns(3)

            with c4:
                st.metric(
                    "Subtotal",
                    str(invoice_data.get("subtotal") or "N/A")
                )

            with c5:
                st.metric(
                    "Tax",
                    str(invoice_data.get("tax") or "N/A")
                )

            with c6:
                st.metric(
                    "Total",
                    f"{invoice_data.get('currency') or ''} "
                    f"{invoice_data.get('total') or 'N/A'}"
                )

            with st.expander("View Complete Extracted JSON"):
                st.json(invoice_data)

            # ---------------- LINE ITEMS ----------------

            line_items = invoice_data.get("line_items")

            if isinstance(line_items, list) and line_items:

                st.markdown(
                    '<div class="section-title">Invoice Line Items</div>',
                    unsafe_allow_html=True
                )

                st.dataframe(
                    pd.DataFrame(line_items),
                    use_container_width=True,
                    hide_index=True
                )

            # ---------------- VALIDATION ----------------

            st.markdown(
                '<div class="section-title">Validation Results</div>',
                unsafe_allow_html=True
            )

            if validation_result["issues"]:

                st.error("Issues Found")

                for issue in validation_result["issues"]:
                    st.write(f"❌ {issue}")

            if validation_result["warnings"]:

                st.warning("Warnings")

                for warning in validation_result["warnings"]:
                    st.write(f"⚠️ {warning}")

            if (
                not validation_result["issues"]
                and not validation_result["warnings"]
            ):
                st.success("✅ No validation issues detected.")

            # ---------------- DUPLICATE CHECK ----------------

            st.markdown(
                '<div class="section-title">Duplicate Detection</div>',
                unsafe_allow_html=True
            )

            if duplicate_result["is_duplicate"]:
                st.error(duplicate_result["message"])
            else:
                st.success(duplicate_result["message"])

            # ---------------- FINAL STATUS ----------------

            st.markdown(
                '<div class="section-title">Final Review Status</div>',
                unsafe_allow_html=True
            )

            if is_review_required:

                st.error("⚠️ HUMAN REVIEW REQUIRED")

            else:

                st.success(
                    "✅ NO OBVIOUS ISSUE DETECTED - "
                    "HUMAN APPROVAL REQUIRED"
                )

            st.info(
                "Final payment or approval must always be "
                "completed by an authorized human reviewer."
            )

        except Exception as e:

            st.error(f"Error processing invoice: {str(e)}")


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("📄 SmartDocs")

    st.caption("Invoice Intelligence System")

    st.divider()

    st.subheader("About")

    st.write(
        "SmartDocs uses Gemini AI for invoice extraction "
        "and Python-based validation logic to identify "
        "possible invoice issues."
    )

    st.divider()

    st.write(
        f"📊 Invoices processed: "
        f"{st.session_state.processed_count}"
    )

    if st.button("Clear Invoice History"):

        st.session_state.existing_invoices = []

        st.session_state.processed_count = 0
        st.session_state.valid_count = 0
        st.session_state.duplicate_count = 0
        st.session_state.review_count = 0

        st.rerun()

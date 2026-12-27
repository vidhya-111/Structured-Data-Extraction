
import re
import fitz

from dateutil import parser
from decimal import Decimal


def read_invoice(file_path):

    document = fitz.open(file_path)

    invoice_text = ""

    for page in document:
        invoice_text += page.get_text()

    document.close()

    return invoice_text


def extract_invoice_details(invoice_text):

    invoice_number_match = re.search(
        r"Invoice\s*(?:Number|No\.?)\s*[:#-]?\s*([A-Z0-9-]+)",
        invoice_text,
        re.IGNORECASE
    )

    invoice_date_match = re.search(
        r"Invoice\s*Date\s*[:#-]?\s*([0-9]{1,2}[-/][0-9]{1,2}[-/][0-9]{4}|[0-9]{4}-[0-9]{2}-[0-9]{2})",
        invoice_text,
        re.IGNORECASE
    )

    total_match = re.search(
        r"(?:Grand\s+Total|Total\s+Amount|Invoice\s+Total|Total)\s*[:\-]?\s*(?:INR|Rs\.?|₹|\$)?\s*([\d,]+(?:\.\d{1,2})?)",
        invoice_text,
        re.IGNORECASE
    )

    if not invoice_number_match:
        raise ValueError("Invoice number not found")

    if not invoice_date_match:
        raise ValueError("Invoice date not found")

    if not total_match:
        raise ValueError("Total amount not found")

    invoice_number = invoice_number_match.group(1)

    invoice_date = parser.parse(
        invoice_date_match.group(1),
        dayfirst=True
    ).date()

    total_amount = Decimal(
        total_match.group(1).replace(",", "")
    )

    return {
        "invoice_number": invoice_number,
        "invoice_date": invoice_date,
        "total_amount": total_amount
    }

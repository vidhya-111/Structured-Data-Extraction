
from pathlib import Path

from src.invoice_model import Invoice
from src.invoice_extractor import (
    read_invoice,
    extract_invoice_details
)


INVOICE_FOLDER = Path("invoices")


def main():

    invoice_files = sorted(INVOICE_FOLDER.glob("*.pdf"))

    if not invoice_files:
        print("No PDF invoices found.")
        return

    for invoice_file in invoice_files:

        print("\nProcessing:", invoice_file.name)

        try:

            invoice_text = read_invoice(invoice_file)

            extracted_data = extract_invoice_details(
                invoice_text
            )

            invoice = Invoice(**extracted_data)

            print("Validation: PASSED")

            print(invoice.model_dump(mode="json"))

        except Exception as error:

            print("Processing FAILED")
            print("Reason:", error)


if __name__ == "__main__":
    main()

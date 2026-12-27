
import pytest

from datetime import date
from decimal import Decimal
from pydantic import ValidationError

from src.invoice_model import Invoice


def test_valid_invoice():

    invoice = Invoice(
        invoice_number="INV-1001",
        invoice_date="2026-12-15",
        total_amount="53100.00"
    )

    assert invoice.invoice_number == "INV-1001"

    assert invoice.invoice_date == date(2026, 12, 15)

    assert invoice.total_amount == Decimal("53100.00")


def test_missing_invoice_number():

    with pytest.raises(ValidationError):

        Invoice(
            invoice_number="",
            invoice_date="2026-12-15",
            total_amount="53100.00"
        )


def test_invalid_invoice_date():

    with pytest.raises(ValidationError):

        Invoice(
            invoice_number="INV-1001",
            invoice_date="invalid-date",
            total_amount="53100.00"
        )


def test_negative_total_amount():

    with pytest.raises(ValidationError):

        Invoice(
            invoice_number="INV-1001",
            invoice_date="2026-12-15",
            total_amount="-100"
        )

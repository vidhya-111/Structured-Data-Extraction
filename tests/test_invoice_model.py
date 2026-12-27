
from datetime import date
from decimal import Decimal
from pydantic import ValidationError

from src.invoice_model import Invoice


def test_valid_invoice():
    invoice = Invoice(
        invoice_number="INV-1001",
        invoice_date="2026-12-15",
        total_amount="25000.50"
    )

    assert invoice.invoice_number == "INV-1001"
    assert invoice.invoice_date == date(2026, 12, 15)
    assert invoice.total_amount == Decimal("25000.50")


def test_invalid_invoice_number():
    try:
        Invoice(
            invoice_number="",
            invoice_date="2026-12-15",
            total_amount="25000.50"
        )
        assert False, "Expected validation error"
    except ValidationError:
        pass


def test_negative_amount():
    try:
        Invoice(
            invoice_number="INV-1001",
            invoice_date="2026-12-15",
            total_amount="-100"
        )
        assert False, "Expected validation error"
    except ValidationError:
        pass

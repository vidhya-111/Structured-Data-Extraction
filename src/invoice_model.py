
from pydantic import BaseModel, Field
from datetime import date
from decimal import Decimal


class Invoice(BaseModel):

    invoice_number: str = Field(
        min_length=1,
        description="Unique invoice number"
    )

    invoice_date: date = Field(
        description="Invoice date"
    )

    total_amount: Decimal = Field(
        gt=0,
        description="Total invoice amount"
    )

from pydantic import BaseModel, Field, ConfigDict
from pydantic import field_validator
from datetime import date
import re


class Invoice(BaseModel):
    model_config = ConfigDict(extra="forbid")

    customer_name: str | None = Field(
        description="Customer's full name or null"
    )

    product: str | None = Field(
        description="Purchased product or null"
    )

    store: str | None = Field(
        description="Store name or null"
    )

    price: int | None = Field(
        strict=True,
        ge=0,
        description="Price in INR as an integer or null"
    )

    purchase_date: str | None = Field(
        description="Date in YYYY-MM-DD format or null"
    )

    email: str | None = Field(
        description="Customer email or null"
    )

    invoice_number: str | None = Field(
        description="Invoice number or null"
    )

    @field_validator("purchase_date")
    @classmethod
    def check_date(cls, value):
        if value is not None:
            date.fromisoformat(value)
        return value

    @field_validator("email")
    @classmethod
    def check_email(cls, value):
        if value is not None:
            pattern = r"[^@\s]+@[^@\s]+\.[^@\s]+"
            if not re.fullmatch(pattern, value):
                raise ValueError("Invalid email format")
        return value
    
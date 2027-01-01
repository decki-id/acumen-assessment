from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ClientSupportSummary(BaseModel):
    model_config = ConfigDict(frozen=True)

    client_reference: str = Field(description="Opaque client reference")
    current_balance: Decimal = Field(description="Current account balance")

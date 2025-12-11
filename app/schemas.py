from pydantic import BaseModel, conint
from uuid import UUID
from typing import Literal

# Allowed operation types
OperationType = Literal["DEPOSIT", "WITHDRAW"]


class OperationRequest(BaseModel):
    operation_type: OperationType
    amount: conint(ge=0)


class WalletResponse(BaseModel):
    id: UUID
    balance: int

    # Pydantic v2 replacement for orm_mode = True
    model_config = {
        "from_attributes": True
    }

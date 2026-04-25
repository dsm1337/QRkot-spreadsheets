from datetime import datetime
from typing import Optional

from pydantic import (
    BaseModel, Field, PositiveInt, NonNegativeInt
)


class AmountMixin(BaseModel):
    __abstract__ = True
    full_amount: PositiveInt = Field(examples=[1])


class TransactionsBase(BaseModel):
    __abstract__ = True
    invested_amount: NonNegativeInt = 0
    fully_invested: bool = False
    create_date: datetime = Field(default_factory=datetime.now)
    close_date: Optional[datetime] = None

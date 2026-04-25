from datetime import datetime
from typing import Optional

from pydantic import ConfigDict, Field

from app.schemas.base import TransactionsBase, AmountMixin


NAME_MIN_LENTGH = 5
NAME_MAX_LENTGH = 100
DESCRIPTION_MIN_LENTGH = 5


class DonationBase(AmountMixin):
    comment: Optional[str] = None
    model_config = ConfigDict(extra='forbid')


class DonationCreate(DonationBase):
    pass


class DonationDB(DonationBase):
    id: int
    create_date: datetime = Field(default_factory=datetime.now)


class DonationFullInfoDB(DonationBase, TransactionsBase):
    id: int
    user_id: int
    model_config = ConfigDict(from_attributes=True)

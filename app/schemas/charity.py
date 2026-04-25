from typing import Optional

from pydantic import Field, ConfigDict, PositiveInt

from app.schemas.base import TransactionsBase, AmountMixin


NAME_MIN_LENTGH = 5
NAME_MAX_LENTGH = 100
DESCRIPTION_MIN_LENTGH = 5
TOO_SMALL_FULL_AMOUNT = (
    'Нелья установить значение full_amount меньше уже вложенной суммы.'
)
CLOSED_PROJECT = 'Закрытый проект нельзя редактировать!'


class CharityBase(AmountMixin):
    name: str = Field(
        min_length=NAME_MIN_LENTGH, max_length=NAME_MAX_LENTGH
    )
    description: str = Field(min_length=DESCRIPTION_MIN_LENTGH)
    model_config = ConfigDict(extra='forbid')


class CharityCreate(CharityBase):
    pass


class CharityUpdate(CharityBase):
    name: Optional[str] = Field(
        None, min_length=NAME_MIN_LENTGH, max_length=NAME_MAX_LENTGH
    )
    description: Optional[str] = Field(None, min_length=DESCRIPTION_MIN_LENTGH)
    full_amount: Optional[PositiveInt] = None


class CharityDB(CharityBase, TransactionsBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

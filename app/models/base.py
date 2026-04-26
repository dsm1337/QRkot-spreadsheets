from datetime import datetime

from sqlalchemy import Boolean, Integer, DateTime, CheckConstraint
from sqlalchemy.orm import (
    Mapped, mapped_column, validates
)

from app.core.db import Common


INVESTED_AMOUNT_MESSAGE = (
    'Сумма инвестирования должна быть от {min_value} до {max_value}. '
    'Получено значение: {invested_amount}'
)


class InvestmentInfo(Common):
    __abstract__ = True
    full_amount: Mapped[int] = mapped_column(Integer)
    invested_amount: Mapped[int] = mapped_column(Integer, default=0)
    fully_invested: Mapped[bool] = mapped_column(Boolean, default=False)
    create_date: Mapped[datetime] = mapped_column(
        DateTime(), default=datetime.now
    )
    close_date: Mapped[datetime] = mapped_column(DateTime(), nullable=True)
    __table_args__ = (
        CheckConstraint('full_amount > 0', name='positive_full_amount'),
    )

    @validates('invested_amount')
    def validate_investe_amount(self, key, value):
        if not (0 <= value <= self.full_amount):
            raise ValueError(
                INVESTED_AMOUNT_MESSAGE.format(
                    min_value=0,
                    max_value=self.full_amount,
                    invested_amount=value
                )
            )
        return value

    def __repr__(self):
        super_repr = super.__repr__()
        return (
            f'{super_repr}'
            f'Ивестировано {self.invested_amount}/{self.full_amount}, '
            f'Дата создания: {self.create_date}, '
            f'Закрыт: {self.fully_invested}, '
            f'Дата закрытия: {self.close_date}'
        )

    def close(self):
        if self.invested_amount >= self.full_amount:
            self.fully_invested = True
            self.close_date = datetime.now()

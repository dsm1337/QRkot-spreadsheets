from datetime import datetime

from sqlalchemy import Boolean, Integer, DateTime
from sqlalchemy.orm import (
    Mapped, mapped_column
)

from app.core.db import Common


class InvestmentInfo(Common):
    __abstract__ = True
    full_amount: Mapped[int] = mapped_column(Integer)
    invested_amount: Mapped[int] = mapped_column(Integer, default=0)
    fully_invested: Mapped[bool] = mapped_column(Boolean, default=False)
    create_date: Mapped[datetime] = mapped_column(
        DateTime(), default=datetime.now
    )
    close_date: Mapped[datetime] = mapped_column(DateTime(), nullable=True)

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
        if (
            self.invested_amount >= self.full_amount
        ):
            self.fully_invested = True
            self.close_date = datetime.now()

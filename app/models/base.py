from datetime import datetime

from sqlalchemy import Boolean, Integer, DateTime, CheckConstraint
from sqlalchemy.orm import (
    Mapped, mapped_column, declared_attr
)

from app.core.db import Base


class Common(Base):
    __abstract__ = True

    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    def __repr__(self):
        return f'ID: {self.id}, Таблица: {self.__tablename__}'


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
        CheckConstraint(
            'invested_amount >= 0 AND invested_amount <= full_amount',
            name='valid_invested_amount'
        ),
        CheckConstraint(
            'NOT fully_invested OR close_date IS NOT NULL',
            name='not_fully_invested_or_closed'
        ),
    )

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

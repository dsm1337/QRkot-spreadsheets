from sqlalchemy import Text, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import InvestmentInfo


class Donation(InvestmentInfo):
    comment: Mapped[str] = mapped_column(
        Text, unique=False, nullable=True, default=None
    )
    user_id: Mapped[int] = mapped_column(
        Integer, ForeignKey('user.id')
    )

    def __repr__(self):
        super_repr = super().__repr__()
        return (
            f'Пожертвование {self.comment}, '
            f'Сделано пользователем с id: {self.user_id}, '
            f'{super_repr}'
        )

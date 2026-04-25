from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import InvestmentInfo


NAME_MAX_LENGTH = 100


class CharityProject(InvestmentInfo):
    name: Mapped[str] = mapped_column(
        String(NAME_MAX_LENGTH), unique=True, nullable=False
    )
    description: Mapped[str] = mapped_column(Text, nullable=False)

    def __repr__(self):
        super_repr = super().__repr__()
        return (
            f'Проект {self.name}.'
            f'{super_repr}'
        )

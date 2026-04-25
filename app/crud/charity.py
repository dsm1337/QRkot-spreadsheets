from typing import Optional


from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.base import CRUDBase
from app.models.charity_project import CharityProject


CONVERATION_FROM_JULIAN_TO_MILLESECONDS = 86_400_000


class CharityCRUD(CRUDBase):
    async def get_charity_id_by_name(
        self,
        charity_project_name: str,
        session: AsyncSession,
    ) -> Optional[int]:
        return (await session.execute(
            select(CharityProject.id).where(
                CharityProject.name == charity_project_name
            )
        )).scalars().first()

    async def get_projects_by_completion_rate(
        self,
        session: AsyncSession,
    ) -> list[CharityProject]:
        project_duration_expression = (
            (func.julianday(CharityProject.close_date) -
             func.julianday(CharityProject.create_date)) *
            CONVERATION_FROM_JULIAN_TO_MILLESECONDS
        ).label('timedelta')
        return (await session.execute(
            select(
                CharityProject.name,
                CharityProject.description,
                project_duration_expression
            ).where(
                CharityProject.fully_invested
            ).order_by(project_duration_expression)
        )).mappings().all()


charity_crud = CharityCRUD(CharityProject)

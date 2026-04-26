from typing import Optional


from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.base import CRUDBase
from app.models.charity_project import CharityProject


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
        return (await session.execute(
            select(
                CharityProject.name,
                CharityProject.description,
                CharityProject.create_date,
                CharityProject.close_date
            ).where(
                CharityProject.fully_invested
            )
        )).mappings().all()


charity_crud = CharityCRUD(CharityProject)

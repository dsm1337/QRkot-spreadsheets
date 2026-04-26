from typing import Self, Optional

from fastapi.encoders import jsonable_encoder
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User


class CRUDBase:
    def __init__(self, model):
        self.model = model

    async def get_all_not_fully_invested(
        self,
        session: AsyncSession
    ) -> list:
        return (await session.execute(
            select(self.model).where(~self.model.fully_invested)
            .order_by(self.model.create_date)
        )).scalars().all()

    async def get(
        self,
        obj_id: int,
        session: AsyncSession,
    ):
        db_obj = await session.execute(
            select(self.model).where(
                self.model.id == obj_id
            )
        )
        return db_obj.scalars().first()

    async def get_multi(
        self,
        session: AsyncSession
    ):
        return (await session.execute(select(self.model))).scalars().all()

    async def create(
        self,
        obj_in,
        session: AsyncSession,
        user: Optional[User] = None
    ):
        obj_in_data = obj_in.model_dump()
        if user is not None:
            obj_in_data['user_id'] = user.id
        db_obj = self.model(**obj_in_data)
        session.add(db_obj)
        await session.flush()
        return db_obj

    async def update(
        self,
        db_obj,
        obj_in,
        session: AsyncSession,
        commit_on_db=False
    ):
        update_data = obj_in.dict(exclude_unset=True)

        for field in jsonable_encoder(db_obj):
            if field in update_data:
                setattr(db_obj, field, update_data[field])
        session.add(db_obj)
        if commit_on_db:
            await session.commit()
        return db_obj

    async def remove(
        self,
        db_obj,
        session: AsyncSession,
    ):
        await session.delete(db_obj)
        await session.commit()
        return db_obj

    async def close_object(
        self,
        db_obj,
        session: AsyncSession
    ) -> Self:
        db_obj.fully_invested = True

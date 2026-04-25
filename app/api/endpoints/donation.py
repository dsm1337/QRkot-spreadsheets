from typing import Annotated

from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Depends

from app.core.db import get_async_session
from app.core.user import current_user, current_superuser
from app.crud.charity import charity_crud
from app.crud.donation import donation_crud
from app.models.user import User
from app.schemas.donation import DonationDB, DonationCreate, DonationFullInfoDB
from app.services.investment import invest


router = APIRouter()
SessionDep = Annotated[AsyncSession, Depends(get_async_session)]

GET_ALL_DONATIONS_DESCRIPTION = 'Получение всех пожертвований'
GET_MY_DONATIONS_DESCRIPTION = 'Получение пожертвований пользователя'
CREATE_DONATION_DESCRIPTION = 'Создание пожертвования'


@router.get(
    '/',
    response_model=list[DonationFullInfoDB],
    description=GET_ALL_DONATIONS_DESCRIPTION,
    dependencies=[Depends(current_superuser)],
)
async def get_all_charity_projects(session: SessionDep):
    return await donation_crud.get_multi(session)


@router.get(
    '/my',
    response_model=list[DonationDB],
    description=GET_MY_DONATIONS_DESCRIPTION,
    response_model_exclude={'user_id'},
)
async def get_my_charity_projects(
    session: SessionDep,
    user: Annotated[User, Depends(current_user)]
):
    return await donation_crud.get_by_user(user_id=user.id, session=session)


@router.post(
    '/',
    response_model=DonationDB,
    description=CREATE_DONATION_DESCRIPTION,
    dependencies=[Depends(current_user)],
    response_model_exclude={'user_id'},
    response_model_exclude_none=True
)
async def create_new_donation(
    donation: DonationCreate,
    user: Annotated[User, Depends(current_user)],
    session: SessionDep
):
    opened_projects = await charity_crud.get_all_not_fully_invested(
        session
    )
    donation = await donation_crud.create(donation, session, user)
    session.add_all(invest(donation, opened_projects))
    await session.commit()
    return donation

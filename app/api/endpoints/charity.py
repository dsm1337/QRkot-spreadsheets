from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.validators import (
    check_name_duplicate, check_charity_project_exists, check_full_amount,
    check_project_already_closed, check_can_delete
)
from app.core.db import get_async_session
from app.core.user import current_superuser
from app.crud.charity import charity_crud
from app.crud.donation import donation_crud
from app.schemas.charity import (
    CharityDB, CharityCreate, CharityUpdate
)
from app.services.investment import invest


router = APIRouter()
SessionDep = Annotated[AsyncSession, Depends(get_async_session)]


GET_ALL_PROJECTS_DESCRIPTION = 'Получение всех благотворительных проектов'
CREATE_PROJECT_DESCRIPTION = 'Создание благотворительного проекта'
UPDATE_PROJECT_DESCRIPTION = 'Изменение благотворительного проекта'
DELETE_PROJECT_DESCRIPTION = 'Удаление благотворительного проекта'


@router.get(
    '/',
    response_model=list[CharityDB],
    description=GET_ALL_PROJECTS_DESCRIPTION,
)
async def get_all_charity_projects(session: SessionDep):
    return await charity_crud.get_multi(session)


@router.post(
    '/',
    response_model=CharityDB,
    description=CREATE_PROJECT_DESCRIPTION,
    dependencies=[Depends(current_superuser)]
)
async def create_new_charity_project(
    charity_project: CharityCreate,
    session: SessionDep
) -> CharityDB:
    await check_name_duplicate(charity_project.name, session)
    availible_dontaions = await donation_crud.get_all_not_fully_invested(
        session
    )
    project = await charity_crud.create(charity_project, session)
    session.add_all(invest(project, availible_dontaions))
    project.close()
    await session.commit()
    return project


@router.patch(
    '/{charity_project_id}',
    response_model=CharityDB,
    response_model_exclude_none=True,
    description=UPDATE_PROJECT_DESCRIPTION,
    dependencies=[Depends(current_superuser)]
)
async def partially_update_charity_project(
    charity_project_id: int,
    obj_in: CharityUpdate,
    session: SessionDep,
) -> CharityDB:
    charity_project = await check_charity_project_exists(
        charity_project_id, session
    )
    check_project_already_closed(charity_project, session)
    await check_name_duplicate(obj_in.name, session)
    charity_project = await charity_crud.update(
        charity_project, obj_in, session
    )
    if obj_in.full_amount is not None:
        check_full_amount(
            charity_project, obj_in.full_amount, session
        )
        availible_dontaions = await donation_crud.get_all_not_fully_invested(
            session
        )
        invest(charity_project, availible_dontaions)
        charity_project.close()
    await session.commit()
    await session.refresh(charity_project)
    return charity_project


@router.delete(
    '/{charity_project_id}',
    response_model=CharityDB,
    response_model_exclude_none=True,
    description=DELETE_PROJECT_DESCRIPTION,
    dependencies=[Depends(current_superuser)]
)
async def remove_charity_project(
        charity_project_id: int,
        session: SessionDep,
) -> CharityDB:
    charity_project = await check_charity_project_exists(
        charity_project_id, session
    )
    check_project_already_closed(charity_project, session)
    check_can_delete(charity_project, session)
    return await charity_crud.remove(
        charity_project, session
    )

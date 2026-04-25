from http import HTTPStatus

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.charity import charity_crud
from app.models.charity_project import CharityProject


PROJECT_ALREADY_EXISTS = 'Проект с таким именем уже существует!'
PROJECT_NOT_FOUND = 'Проект не найден!'
USER_NOT_FOUND = 'Пользователь не найден!'
FULL_AMOUNT_CHECK = (
    'Нелья установить значение full_amount меньше уже вложенной суммы.'
)
CLOSED_PROJECT = 'Закрытый проект нельзя редактировать!'
INVESTED_PROJECT_CANT_BE_DELETED = (
    'В проект были внесены средства, не подлежит удалению!'
)


async def check_name_duplicate(
    charity_project_name: str,
    session: AsyncSession,
) -> None:
    if charity_project_name is None:
        return
    charity_id = await charity_crud.get_charity_id_by_name(
        charity_project_name, session
    )
    if charity_id is not None:
        raise HTTPException(
            status_code=HTTPStatus.BAD_REQUEST,
            detail=PROJECT_ALREADY_EXISTS,
        )


async def check_charity_project_exists(
    charity_project_id: int,
    session: AsyncSession,
) -> CharityProject:
    charity_project = await charity_crud.get(charity_project_id, session)
    if charity_project is None:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail=PROJECT_NOT_FOUND
        )
    return charity_project


def check_project_already_closed(
    charity_project: CharityProject,
    session: AsyncSession,
) -> CharityProject:
    if charity_project.fully_invested:
        raise HTTPException(
            status_code=HTTPStatus.BAD_REQUEST,
            detail=CLOSED_PROJECT
        )
    return charity_project


def check_can_delete(
    charity_project: CharityProject,
    session: AsyncSession,
) -> CharityProject:
    if charity_project.invested_amount > 0:
        raise HTTPException(
            status_code=HTTPStatus.BAD_REQUEST,
            detail=INVESTED_PROJECT_CANT_BE_DELETED
        )
    return charity_project


def check_full_amount(
    charity_project: CharityProject,
    full_amount: int,
    session: AsyncSession,
) -> CharityProject:
    if charity_project.invested_amount > full_amount:
        raise HTTPException(
            status_code=HTTPStatus.BAD_REQUEST,
            detail=FULL_AMOUNT_CHECK
        )
    return charity_project

from typing import Annotated

from aiogoogle import Aiogoogle
from aiogoogle.excs import HTTPError
from aiohttp import ClientError
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_async_session
from app.core.google_client import get_service
from app.crud.charity import charity_crud
from app.services.google_api import (
    create_spreadsheets, update_spreadsheets_value, set_user_permissions
)

router = APIRouter()
SessionDep = Annotated[AsyncSession, Depends(get_async_session)]
REPORT_DESCRIPTION = 'Формирование отчета по проектам в Google Sheets'
GOOGLE_EXCEPTION_MESSAGE = (
    'Не удалось установить связь с Google Sheets: {error}'
)


@router.get(
    '/google',
    response_model=list[list[str]],
    response_model_exclude_none=True,
    description=REPORT_DESCRIPTION,
)
async def get_report_charity_projects(
        session: SessionDep,
        wrapper_services: Aiogoogle = Depends(get_service)
) -> list[list[str]]:
    try:
        spreadsheet_id = await create_spreadsheets(wrapper_services)
        await set_user_permissions(spreadsheet_id, wrapper_services)
        charity_projects = await update_spreadsheets_value(
            spreadsheet_id,
            await charity_crud.get_projects_by_completion_rate(
                session=session
            ),
            wrapper_services
        )
    except (HTTPError, ClientError) as error:
        raise HTTPException(
            status_code=503,
            detail=GOOGLE_EXCEPTION_MESSAGE.format(error=error)
        )
    return charity_projects

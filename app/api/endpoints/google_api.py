from http import HTTPStatus
from typing import Annotated

from aiogoogle import Aiogoogle
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_async_session
from app.core.google_client import get_service
from app.crud.charity import charity_crud
from app.services.google_api import (
    create_spreadsheets, update_spreadsheets_value, set_user_permissions,
    SheetException
)

router = APIRouter()
SessionDep = Annotated[AsyncSession, Depends(get_async_session)]
REPORT_DESCRIPTION = 'Формирование отчета по проектам в Google Sheets'
GOOGLE_EXCEPTION_MESSAGE = (
    'Не удалось установить связь с Google Sheets: {error}'
)


@router.get(
    '/google',
    response_model=str,
    response_model_exclude_none=True,
    description=REPORT_DESCRIPTION,
)
async def get_report_charity_projects(
        session: SessionDep,
        wrapper_services: Aiogoogle = Depends(get_service)
) -> str:
    spreadsheet_id, spreadsheet_url = await create_spreadsheets(
        wrapper_services
    )
    await set_user_permissions(spreadsheet_id, wrapper_services)
    try:
        await update_spreadsheets_value(
            spreadsheet_id,
            await charity_crud.get_projects_by_completion_rate(
                session=session
            ),
            wrapper_services
        )
    except SheetException as error:
        raise HTTPException(
            status_code=HTTPStatus.SERVICE_UNAVAILABLE,
            detail=GOOGLE_EXCEPTION_MESSAGE.format(error=error)
        )
    return spreadsheet_url

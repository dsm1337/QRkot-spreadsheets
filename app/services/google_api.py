from datetime import timedelta
from copy import deepcopy
from datetime import datetime

from aiogoogle import Aiogoogle

from app.core.config import settings

FORMAT = "%Y/%m/%d %H:%M:%S"
DRIVE_NAME = 'drive'
DRIVE_VERSION = 'v3'
SHEETS_NAME = 'sheets'
SHEETS_VERSION = 'v4'
TABLE_HEAD = [
    ['Отчeт от', '{current_datetime}'],
    ['Топ проектов по скорости закрытия'],
    ['Названия проекта', 'Время сбора', 'Описание']
]
SHEET_RANGE = 'A1:C{length}'
DATETIME_ROW_IN_HEAD = 0
DATETIME_COLUMN_IN_HEAD = 1


async def create_spreadsheets(wrapper_services: Aiogoogle) -> str:
    '''Заглушка в виду 403 ошибки при попытке создания'''
    return settings.spreadsheet_id


async def set_user_permissions(
        spreadsheetid: str,
        wrapper_services: Aiogoogle
) -> None:
    await wrapper_services.as_service_account(
        (await wrapper_services.discover(
            DRIVE_NAME, DRIVE_VERSION
        )).permissions.create(
            fileId=spreadsheetid,
            json={
                'type': 'user',
                'role': 'writer',
                'emailAddress': settings.email
            },
            fields="id"
        ))


async def update_spreadsheets_value(
        spreadsheetid: str,
        charity_projects: list,
        wrapper_services: Aiogoogle
) -> None:
    service = await wrapper_services.discover(SHEETS_NAME, SHEETS_VERSION)
    table_values = deepcopy(TABLE_HEAD)
    table_values[DATETIME_ROW_IN_HEAD][DATETIME_COLUMN_IN_HEAD] = (
        table_values[DATETIME_ROW_IN_HEAD][DATETIME_COLUMN_IN_HEAD].format(
            current_datetime=datetime.now().strftime(FORMAT)
        )
    )
    for charity_project in charity_projects:
        table_values.append([
            str(charity_project.name),
            str(timedelta(milliseconds=charity_project.timedelta)),
            str(charity_project.description)
        ])
    update_body = {
        'majorDimension': 'ROWS',
        'values': table_values
    }
    await wrapper_services.as_service_account(
        service.spreadsheets.values.update(
            spreadsheetId=spreadsheetid,
            range=SHEET_RANGE.format(length=len(table_values)),
            valueInputOption='USER_ENTERED',
            json=update_body
        )
    )
    return table_values

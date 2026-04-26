from copy import deepcopy
from datetime import datetime

from aiogoogle import Aiogoogle

from app.core.config import settings

FORMAT = '%Y/%m/%d %H:%M:%S'
TABLE_HEAD = [
    ['Отчeт от', '{current_datetime}'],
    ['Топ проектов по скорости закрытия'],
    ['Названия проекта', 'Время сбора', 'Описание']
]
DATETIME_ROW_IN_HEAD = 0
DATETIME_COLUMN_IN_HEAD = 1
TOO_MANY_COLUMNS_MESSAGE = (
    'Слишком много коллонок в таблице: '
    '{current_count} > {max_count}'
)
TOO_MANY_ROWS_MESSAGE = (
    'Слишком много строк в таблице: '
    '{current_count} > {max_count}'
)


class SheetException(Exception):
    '''Вызывается при ошибках доступа к Google Sheets'''


async def create_spreadsheets(wrapper_services: Aiogoogle) -> str:
    '''Заглушка в виду 403 ошибки при попытке создания'''
    return (
        settings.spreadsheet_id,
        f'https://docs.google.com/spreadsheets/d/{settings.spreadsheet_id}'
    )


async def set_user_permissions(
    spreadsheet_id: str,
    wrapper_services: Aiogoogle
) -> None:
    await wrapper_services.as_service_account(
        (await wrapper_services.discover(
            'drive', 'v3'
        )).permissions.create(
            fileId=spreadsheet_id,
            json={
                'type': 'user',
                'role': 'writer',
                'emailAddress': settings.email
            },
            fields="id"
        )
    )


async def update_spreadsheets_value(
        spreadsheet_id: str,
        charity_projects: list,
        wrapper_services: Aiogoogle
) -> None:
    service = await wrapper_services.discover('sheets', 'v4')
    table_values = deepcopy(TABLE_HEAD)
    table_values[DATETIME_ROW_IN_HEAD][DATETIME_COLUMN_IN_HEAD] = (
        table_values[DATETIME_ROW_IN_HEAD][DATETIME_COLUMN_IN_HEAD].format(
            current_datetime=datetime.now().strftime(FORMAT)
        )
    )
    table_values.extend(
        [
            str(charity_project.name),
            str(charity_project.close_date - charity_project.create_date),
            str(charity_project.description)
        ] for charity_project in sorted(
            charity_projects, key=lambda row: row.close_date - row.create_date
        )
    )
    grid_properties = (await wrapper_services.as_service_account(
        service.spreadsheets.get(
            spreadsheetId=spreadsheet_id,
            fields="sheets(properties(gridProperties))"
        )
    ))['sheets'][0]['properties']['gridProperties']
    row_count = len(table_values)
    column_count = max(len(row) for row in table_values)
    if column_count > grid_properties['columnCount']:
        raise SheetException(
            TOO_MANY_COLUMNS_MESSAGE.format(
                current_count=column_count,
                max_count=grid_properties['columnCount']
            )
        )
    if row_count > grid_properties['rowCount']:
        raise SheetException(
            TOO_MANY_ROWS_MESSAGE.format(
                current_count=column_count,
                max_count=grid_properties['columnCount']
            )
        )
    update_body = {
        'majorDimension': 'ROWS',
        'values': table_values
    }
    await wrapper_services.as_service_account(
        service.spreadsheets.values.update(
            spreadsheetId=spreadsheet_id,
            range=f'R1C1:R{row_count}C{column_count}',
            valueInputOption='USER_ENTERED',
            json=update_body
        )
    )
    return table_values

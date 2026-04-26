from fastapi_users_db_sqlalchemy import SQLAlchemyBaseUserTable

from app.models.base import Common


class User(SQLAlchemyBaseUserTable[int], Common):
    pass

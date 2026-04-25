from fastapi_users_db_sqlalchemy import SQLAlchemyBaseUserTable

from app.core.db import Common


class User(SQLAlchemyBaseUserTable[int], Common):
    pass

from fastapi import APIRouter


from app.api.endpoints import (
    charity_router, donation_router, user_router, google_router
)


CHARITY_TAG = 'charity_project'
CHARITY_PREFIX = f'/{CHARITY_TAG}'
DONATION_TAG = 'donation'
DONATION_PREFIX = f'/{DONATION_TAG}'
GOOGLE_TAG = 'google'
GOOGLE_PREFIX = f'/{GOOGLE_TAG}'

main_router = APIRouter()
main_router.include_router(
    charity_router, prefix=CHARITY_PREFIX, tags=[CHARITY_TAG]
)
main_router.include_router(
    donation_router, prefix=DONATION_PREFIX, tags=[DONATION_TAG]
)
main_router.include_router(
    google_router, prefix=GOOGLE_PREFIX, tags=[GOOGLE_TAG]
)
main_router.include_router(user_router)

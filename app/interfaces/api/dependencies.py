from fastapi import Depends, Security
from fastapi.security import APIKeyHeader
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure import get_db
from app.services import BuildingService, ActivityService, OrganizationService

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


def get_api_key(api_key: str = Security(api_key_header)) -> str:
    return api_key


def get_building_service(
    db: AsyncSession = Depends(get_db),
    _: str = Depends(get_api_key),
) -> BuildingService:
    return BuildingService(db)


def get_activity_service(
    db: AsyncSession = Depends(get_db),
    _: str = Depends(get_api_key),
) -> ActivityService:
    return ActivityService(db)


def get_organization_service(
    db: AsyncSession = Depends(get_db),
    _: str = Depends(get_api_key),
) -> OrganizationService:
    return OrganizationService(db)

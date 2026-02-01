from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure import get_db
from app.services import BuildingService, ActivityService, OrganizationService


def get_building_service(db: AsyncSession = Depends(get_db)) -> BuildingService:
    return BuildingService(db)


def get_activity_service(db: AsyncSession = Depends(get_db)) -> ActivityService:
    return ActivityService(db)


def get_organization_service(db: AsyncSession = Depends(get_db)) -> OrganizationService:
    return OrganizationService(db)

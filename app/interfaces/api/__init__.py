from app.interfaces.api.buildings import router as buildings_router
from app.interfaces.api.organizations import router as organizations_router
from app.interfaces.api.activities import router as activities_router
from app.interfaces.api.dependencies import (
    get_building_service,
    get_activity_service,
    get_organization_service,
)

__all__ = [
    "buildings_router",
    "organizations_router",
    "activities_router",
    "get_building_service",
    "get_activity_service",
    "get_organization_service",
]

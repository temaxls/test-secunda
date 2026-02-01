from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.interfaces.api.dependencies import get_organization_service
from app.services import OrganizationService
from app.interfaces.schemas import OrganizationResponse, OrganizationCreate

router = APIRouter(prefix="/organizations", tags=["Организации"])


@router.get("/", response_model=list[OrganizationResponse])
async def get_organizations(
    building_id: int | None = Query(None),
    activity_id: int | None = Query(None),
    name: str | None = Query(None),
    service: OrganizationService = Depends(get_organization_service),
):
    orgs = await service.get_all(building_id, activity_id, name)
    return [service.to_response(org) for org in orgs]


@router.get("/search/nearby", response_model=list[OrganizationResponse])
async def search_nearby(
    latitude: float = Query(..., ge=-90, le=90),
    longitude: float = Query(..., ge=-180, le=180),
    radius: float = Query(..., gt=0),
    service: OrganizationService = Depends(get_organization_service),
):
    orgs = await service.search_nearby(latitude, longitude, radius)
    return [service.to_response(org) for org in orgs]


@router.get("/search/area", response_model=list[OrganizationResponse])
async def search_in_area(
    min_lat: float = Query(..., ge=-90, le=90),
    max_lat: float = Query(..., ge=-90, le=90),
    min_lon: float = Query(..., ge=-180, le=180),
    max_lon: float = Query(..., ge=-180, le=180),
    service: OrganizationService = Depends(get_organization_service),
):
    orgs = await service.search_in_area(min_lat, max_lat, min_lon, max_lon)
    return [service.to_response(org) for org in orgs]


@router.get("/{org_id}", response_model=OrganizationResponse)
async def get_organization(
    org_id: int,
    service: OrganizationService = Depends(get_organization_service),
):
    org = await service.get_by_id(org_id)
    if not org:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Организация не найдена")
    return service.to_response(org)


@router.post("/", response_model=OrganizationResponse, status_code=status.HTTP_201_CREATED)
async def create_organization(
    data: OrganizationCreate,
    service: OrganizationService = Depends(get_organization_service),
):
    try:
        org = await service.create(data)
        return service.to_response(org)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

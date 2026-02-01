from fastapi import APIRouter, Depends, HTTPException, status

from app.interfaces.api.dependencies import get_building_service
from app.services import BuildingService
from app.interfaces.schemas import BuildingResponse, BuildingCreate

router = APIRouter(prefix="/buildings", tags=["Здания"])


@router.get("/", response_model=list[BuildingResponse])
async def get_buildings(
    service: BuildingService = Depends(get_building_service),
):
    return await service.get_all()


@router.get("/{building_id}", response_model=BuildingResponse)
async def get_building(
    building_id: int,
    service: BuildingService = Depends(get_building_service),
):
    building = await service.get_by_id(building_id)
    if not building:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Здание не найдено")
    return building


@router.post("/", response_model=BuildingResponse, status_code=status.HTTP_201_CREATED)
async def create_building(
    data: BuildingCreate,
    service: BuildingService = Depends(get_building_service),
):
    return await service.create(data)

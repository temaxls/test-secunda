from fastapi import APIRouter, Depends, HTTPException, status

from app.interfaces.api.dependencies import get_activity_service
from app.services import ActivityService
from app.interfaces.schemas import ActivityResponse, ActivityCreate, ActivityTree

router = APIRouter(prefix="/activities", tags=["Виды деятельности"])


@router.get("/", response_model=list[ActivityResponse])
async def get_activities(
    service: ActivityService = Depends(get_activity_service),
):
    return await service.get_all()


@router.get("/tree", response_model=list[ActivityTree])
async def get_activities_tree(
    service: ActivityService = Depends(get_activity_service),
):
    return await service.get_tree()


@router.get("/{activity_id}", response_model=ActivityResponse)
async def get_activity(
    activity_id: int,
    service: ActivityService = Depends(get_activity_service),
):
    activity = await service.get_by_id(activity_id)
    if not activity:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Вид деятельности не найден")
    return activity


@router.post("/", response_model=ActivityResponse, status_code=status.HTTP_201_CREATED)
async def create_activity(
    data: ActivityCreate,
    service: ActivityService = Depends(get_activity_service),
):
    try:
        return await service.create(data)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

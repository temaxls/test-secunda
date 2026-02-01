from pydantic import BaseModel, Field, ConfigDict

from app.interfaces.schemas.building import BuildingResponse
from app.interfaces.schemas.activity import ActivityResponse


class OrganizationBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=500)
    building_id: int


class OrganizationCreate(OrganizationBase):
    phone_numbers: list[str] = Field(default_factory=list)
    activity_ids: list[int] = Field(default_factory=list)


class OrganizationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    building: BuildingResponse
    phone_numbers: list[str] = Field(default_factory=list)
    activities: list[ActivityResponse] = Field(default_factory=list)


class OrganizationListResponse(BaseModel):
    items: list[OrganizationResponse]
    total: int

from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class ActivityBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    parent_id: Optional[int] = None


class ActivityCreate(ActivityBase):
    pass


class ActivityResponse(ActivityBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    level: int


class ActivityTree(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    level: int
    children: list["ActivityTree"] = Field(default_factory=list)

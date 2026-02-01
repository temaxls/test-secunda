from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure import Building
from app.interfaces.schemas import BuildingCreate
from app.infrastructure import BuildingRepository


class BuildingService:
    def __init__(self, db: AsyncSession):
        self.repository = BuildingRepository(db)

    async def get_all(self) -> list[Building]:
        return await self.repository.get_all()

    async def get_by_id(self, building_id: int) -> Building | None:
        return await self.repository.get_by_id(building_id)

    async def create(self, data: BuildingCreate) -> Building:
        return await self.repository.create(
            address=data.address,
            latitude=data.latitude,
            longitude=data.longitude,
        )

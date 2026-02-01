from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.models import Building


class BuildingRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> list[Building]:
        result = await self.db.execute(select(Building))
        return list(result.scalars().all())

    async def get_by_id(self, building_id: int) -> Building | None:
        result = await self.db.execute(
            select(Building).where(Building.id == building_id)
        )
        return result.scalar_one_or_none()

    async def create(
        self,
        address: str,
        latitude: float,
        longitude: float,
    ) -> Building:
        building = Building(
            address=address,
            latitude=latitude,
            longitude=longitude,
        )
        self.db.add(building)
        await self.db.flush()
        await self.db.refresh(building)
        return building

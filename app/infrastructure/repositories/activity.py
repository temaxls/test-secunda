from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.models import Activity


class ActivityRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> list[Activity]:
        result = await self.db.execute(select(Activity))
        return list(result.scalars().all())

    async def get_by_id(self, activity_id: int) -> Activity | None:
        result = await self.db.execute(
            select(Activity).where(Activity.id == activity_id)
        )
        return result.scalar_one_or_none()

    async def get_by_parent_id(self, parent_id: int) -> list[Activity]:
        result = await self.db.execute(
            select(Activity).where(Activity.parent_id == parent_id)
        )
        return list(result.scalars().all())

    async def create(self, name: str, parent_id: int | None, level: int) -> Activity:
        activity = Activity(
            name=name,
            parent_id=parent_id,
            level=level,
        )
        self.db.add(activity)
        await self.db.flush()
        await self.db.refresh(activity)
        return activity

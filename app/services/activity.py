from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure import Activity
from app.core import MAX_NESTING_LEVEL
from app.interfaces.schemas import ActivityCreate, ActivityTree
from app.infrastructure import ActivityRepository


class ActivityService:
    def __init__(self, db: AsyncSession):
        self.repository = ActivityRepository(db)

    async def get_all(self) -> list[Activity]:
        return await self.repository.get_all()

    async def get_by_id(self, activity_id: int) -> Activity | None:
        return await self.repository.get_by_id(activity_id)

    async def get_tree(self) -> list[ActivityTree]:
        activities = await self.repository.get_all()
        return self._build_tree(activities)

    async def get_children_ids(self, activity_id: int) -> list[int]:
        """Рекурсивно собирает ID всех дочерних видов деятельности."""
        ids = [activity_id]
        children = await self.repository.get_by_parent_id(activity_id)

        for child in children:
            ids.extend(await self.get_children_ids(child.id))

        return ids

    async def create(self, data: ActivityCreate) -> Activity:
        level = 1

        if data.parent_id:
            parent = await self.repository.get_by_id(data.parent_id)
            if not parent:
                raise ValueError("Родительская деятельность не найдена")
            if parent.level >= MAX_NESTING_LEVEL:
                raise ValueError(f"Превышен максимальный уровень вложенности ({MAX_NESTING_LEVEL})")
            level = parent.level + 1

        return await self.repository.create(
            name=data.name,
            parent_id=data.parent_id,
            level=level,
        )

    @staticmethod
    def _build_tree(activities: list[Activity], parent_id: int | None = None) -> list[ActivityTree]:
        result = []
        for activity in activities:
            if activity.parent_id == parent_id:
                children = ActivityService._build_tree(activities, activity.id)
                result.append(ActivityTree(
                    id=activity.id,
                    name=activity.name,
                    level=activity.level,
                    children=children,
                ))
        return result

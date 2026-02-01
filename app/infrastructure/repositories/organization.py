from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.infrastructure.models import Organization, Building, Activity, OrganizationPhone


class OrganizationRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    def _base_query(self):
        return select(Organization).options(
            selectinload(Organization.building),
            selectinload(Organization.activities),
            selectinload(Organization.phones),
        )

    async def get_all(self) -> list[Organization]:
        result = await self.db.execute(self._base_query())
        return list(result.scalars().all())

    async def get_by_id(self, org_id: int) -> Organization | None:
        query = self._base_query().where(Organization.id == org_id)
        result = await self.db.execute(query)
        return result.scalar_one_or_none()

    async def get_by_building_id(self, building_id: int) -> list[Organization]:
        query = self._base_query().where(Organization.building_id == building_id)
        result = await self.db.execute(query.distinct())
        return list(result.scalars().all())

    async def get_by_activity_ids(self, activity_ids: list[int]) -> list[Organization]:
        query = (
            self._base_query()
            .join(Organization.activities)
            .where(Activity.id.in_(activity_ids))
        )
        result = await self.db.execute(query.distinct())
        return list(result.scalars().all())

    async def get_by_name_pattern(self, name: str) -> list[Organization]:
        query = self._base_query().where(Organization.name.ilike(f"%{name}%"))
        result = await self.db.execute(query.distinct())
        return list(result.scalars().all())

    async def get_in_area(
        self,
        min_lat: float,
        max_lat: float,
        min_lon: float,
        max_lon: float,
    ) -> list[Organization]:
        query = (
            self._base_query()
            .join(Building)
            .where(
                Building.latitude.between(min_lat, max_lat),
                Building.longitude.between(min_lon, max_lon),
            )
        )
        result = await self.db.execute(query)
        return list(result.scalars().all())

    async def get_filtered(
        self,
        building_id: int | None = None,
        activity_ids: list[int] | None = None,
        name: str | None = None,
    ) -> list[Organization]:
        query = self._base_query()

        if building_id:
            query = query.where(Organization.building_id == building_id)

        if activity_ids:
            query = query.join(Organization.activities).where(
                Activity.id.in_(activity_ids)
            )

        if name:
            query = query.where(Organization.name.ilike(f"%{name}%"))

        result = await self.db.execute(query.distinct())
        return list(result.scalars().all())

    async def get_activities_by_ids(self, activity_ids: list[int]) -> list[Activity]:
        result = await self.db.execute(
            select(Activity).where(Activity.id.in_(activity_ids))
        )
        return list(result.scalars().all())

    async def create(
        self,
        name: str,
        building_id: int,
        activities: list[Activity],
        phone_numbers: list[str],
    ) -> Organization:
        org = Organization(
            name=name,
            building_id=building_id,
            activities=activities,
        )
        self.db.add(org)
        await self.db.flush()

        for phone in phone_numbers:
            phone_obj = OrganizationPhone(organization_id=org.id, phone=phone)
            self.db.add(phone_obj)

        await self.db.flush()
        await self.db.refresh(org)
        return org

from math import radians, sin, cos, sqrt, atan2

from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure import Organization
from app.interfaces.schemas import OrganizationCreate, OrganizationResponse
from app.infrastructure import OrganizationRepository, BuildingRepository
from app.services.activity import ActivityService


class OrganizationService:
    def __init__(self, db: AsyncSession):
        self.repository = OrganizationRepository(db)
        self.building_repository = BuildingRepository(db)
        self.activity_service = ActivityService(db)

    async def get_all(
        self,
        building_id: int | None = None,
        activity_id: int | None = None,
        name: str | None = None,
    ) -> list[Organization]:
        activity_ids = None
        if activity_id:
            activity_ids = await self.activity_service.get_children_ids(activity_id)

        return await self.repository.get_filtered(
            building_id=building_id,
            activity_ids=activity_ids,
            name=name,
        )

    async def get_by_id(self, org_id: int) -> Organization | None:
        return await self.repository.get_by_id(org_id)

    async def search_nearby(
        self,
        latitude: float,
        longitude: float,
        radius: float,
    ) -> list[Organization]:
        orgs = await self.repository.get_all()
        result = []

        for org in orgs:
            distance = self._calculate_distance(
                latitude, longitude,
                org.building.latitude, org.building.longitude,
            )
            if distance <= radius:
                result.append(org)

        return result

    async def search_in_area(
        self,
        min_lat: float,
        max_lat: float,
        min_lon: float,
        max_lon: float,
    ) -> list[Organization]:
        return await self.repository.get_in_area(min_lat, max_lat, min_lon, max_lon)

    async def create(self, data: OrganizationCreate) -> Organization:
        building = await self.building_repository.get_by_id(data.building_id)
        if not building:
            raise ValueError("Здание не найдено")

        activities = []
        if data.activity_ids:
            activities = await self.repository.get_activities_by_ids(data.activity_ids)
            if len(activities) != len(data.activity_ids):
                raise ValueError("Некоторые виды деятельности не найдены")

        return await self.repository.create(
            name=data.name,
            building_id=data.building_id,
            activities=activities,
            phone_numbers=data.phone_numbers,
        )

    @staticmethod
    def to_response(org: Organization) -> OrganizationResponse:
        return OrganizationResponse(
            id=org.id,
            name=org.name,
            building=org.building,
            phone_numbers=[p.phone for p in org.phones],
            activities=org.activities,
        )

    @staticmethod
    def _calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        r = 6371000

        phi1 = radians(lat1)
        phi2 = radians(lat2)
        delta_phi = radians(lat2 - lat1)
        delta_lambda = radians(lon2 - lon1)

        a = sin(delta_phi / 2) ** 2 + cos(phi1) * cos(phi2) * sin(delta_lambda / 2) ** 2
        c = 2 * atan2(sqrt(a), sqrt(1 - a))

        return r * c

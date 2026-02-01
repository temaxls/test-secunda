"""Заполнение БД начальными данными."""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core import get_settings
from app.infrastructure.models import Building, Activity, Organization, OrganizationPhone, organization_activities


def seed():
    settings = get_settings()
    engine = create_engine(settings.sync_database_url)
    session = sessionmaker(bind=engine)()

    try:
        if session.query(Building).first():
            print("Данные уже существуют")
            return

        buildings = [
            Building(address="г. Москва, ул. Ленина 1, офис 3", latitude=55.7558, longitude=37.6173),
            Building(address="г. Москва, ул. Блюхера 32/1", latitude=55.7601, longitude=37.6186),
            Building(address="г. Москва, пр. Мира 15", latitude=55.7712, longitude=37.6314),
            Building(address="г. Москва, ул. Тверская 22", latitude=55.7652, longitude=37.6053),
            Building(address="г. Москва, ул. Арбат 10", latitude=55.7496, longitude=37.5927),
        ]
        session.add_all(buildings)
        session.flush()

        food = Activity(name="Еда", level=1)
        auto = Activity(name="Автомобили", level=1)
        services = Activity(name="Услуги", level=1)
        session.add_all([food, auto, services])
        session.flush()

        meat = Activity(name="Мясная продукция", parent_id=food.id, level=2)
        dairy = Activity(name="Молочная продукция", parent_id=food.id, level=2)
        bakery = Activity(name="Выпечка", parent_id=food.id, level=2)
        trucks = Activity(name="Грузовые", parent_id=auto.id, level=2)
        cars = Activity(name="Легковые", parent_id=auto.id, level=2)
        repair = Activity(name="Ремонт", parent_id=services.id, level=2)
        consulting = Activity(name="Консалтинг", parent_id=services.id, level=2)
        session.add_all([meat, dairy, bakery, trucks, cars, repair, consulting])
        session.flush()

        spare_parts = Activity(name="Запчасти", parent_id=cars.id, level=3)
        accessories = Activity(name="Аксессуары", parent_id=cars.id, level=3)
        tires = Activity(name="Шины", parent_id=cars.id, level=3)
        sausages = Activity(name="Колбасные изделия", parent_id=meat.id, level=3)
        cheese = Activity(name="Сыры", parent_id=dairy.id, level=3)
        session.add_all([spare_parts, accessories, tires, sausages, cheese])
        session.flush()

        orgs_data = [
            ('ООО "Рога и Копыта"', buildings[0].id, ["2-222-222", "3-333-333"], [food.id, meat.id]),
            ('ЗАО "Молочный Дворик"', buildings[1].id, ["8-495-111-11-11", "8-495-111-11-12"], [dairy.id, cheese.id]),
            ("ИП Иванов - Автозапчасти", buildings[2].id, ["8-923-666-13-13"], [cars.id, spare_parts.id]),
            ('ООО "Мясной Мир"', buildings[0].id, ["8-495-222-33-44"], [meat.id, sausages.id]),
            ('АО "АвтоГрузСервис"', buildings[3].id, ["8-495-555-66-77", "8-800-100-20-30"], [trucks.id, auto.id]),
            ('ООО "Колбаскин"', buildings[1].id, ["8-495-777-88-99"], [meat.id, sausages.id]),
            ("ИП Сидоров - Шиномонтаж", buildings[4].id, ["8-916-123-45-67"], [cars.id, tires.id, repair.id]),
            ('ООО "Консалт Плюс"', buildings[3].id, ["8-495-000-11-22"], [consulting.id]),
        ]

        for name, building_id, phones, activity_ids in orgs_data:
            org = Organization(name=name, building_id=building_id)
            session.add(org)
            session.flush()

            for phone in phones:
                session.add(OrganizationPhone(organization_id=org.id, phone=phone))

            for activity_id in activity_ids:
                session.execute(
                    organization_activities.insert().values(
                        organization_id=org.id,
                        activity_id=activity_id,
                    )
                )

        session.commit()
        print("Данные успешно добавлены")

    except Exception as e:
        session.rollback()
        print(f"Ошибка: {e}")
        raise
    finally:
        session.close()


if __name__ == "__main__":
    seed()

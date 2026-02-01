# Тестовое Secunda - REST API


## Стек технологий

- Python 3.11
- FastAPI
- SQLAlchemy + Alembic
- PostgreSQL
- Docker

## Архитектура

Проект построен на принципах Clean Architecture:

```
app/
├── core/                      # Ядро приложения
│   ├── config.py              # Конфигурация (Settings)
│   ├── constants.py           # Бизнес-константы
│   └── middleware/            # Middleware (auth)
│
├── infrastructure/            # Инфраструктурный слой
│   ├── database.py            # Подключение к БД
│   ├── seed.py                # Заполнение тестовыми данными
│   ├── alembic/               # Миграции БД
│   ├── models/                # ORM модели
│   └── repositories/          # Репозитории (доступ к данным)
│
├── services/                  # Бизнес-логика (Use Cases)
│
├── interfaces/                # Presentation слой
│   ├── api/                   # REST API эндпоинты
│   └── schemas/               # DTO (Pydantic схемы)
│
└── main.py                    # Точка входа

docker/                        # Docker конфигурация
├── Dockerfile
├── docker-compose.yml
└── .dockerignore
```

## Запуск через Docker

```bash
cd docker
docker-compose up --build
```

После запуска:
- API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs

## Запуск локально

1. Создать виртуальное окружение:
```bash
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows
pip install -r requirements.txt
```

2. Создать `.env` на основе `env.example`

3. Запустить PostgreSQL и применить миграции:
```bash
alembic -c app/infrastructure/alembic/alembic.ini upgrade head
```

4. Заполнить тестовыми данными:
```bash
python -m app.infrastructure.seed
```

5. Запустить сервер:
```bash
uvicorn app.main:app --reload 
или 
python app/main.py
```

## Авторизация

Все запросы (кроме `/health`, `/docs`,) требуют заголовок `X-API-Key`.

```bash
curl -H "X-API-Key: secret-api-key" http://localhost:8000/organizations/
```



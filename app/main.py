from fastapi import FastAPI, Security
from fastapi.security import APIKeyHeader

from app.interfaces.api import buildings_router, organizations_router, activities_router
from app.core import APIKeyMiddleware

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

app = FastAPI(
    title="Тестовое Secunda",
    version="1.0.0",
    swagger_ui_parameters={"persistAuthorization": True},
    dependencies=[Security(api_key_header)],
)

app.add_middleware(APIKeyMiddleware)

app.include_router(buildings_router)
app.include_router(organizations_router)
app.include_router(activities_router)


@app.get("/health", include_in_schema=False)
async def health_check():
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

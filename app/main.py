from fastapi import FastAPI
from fastapi.responses import JSONResponse
from app.api.v1.router import api_router
from app.services.database import engine
from app.models import Base
from app.utils.exceptions import AppException


app = FastAPI(title="FastAPI SOLID Project")
app.include_router(api_router)


@app.exception_handler(AppException)
async def app_exception_handler(request, exc: AppException):
    """Handle custom app exceptions."""
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.message},
    )


@app.on_event("startup")
async def startup():
    """Initialize database tables at startup."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.on_event("shutdown")
async def shutdown():
    """Cleanup at shutdown."""
    await engine.dispose()


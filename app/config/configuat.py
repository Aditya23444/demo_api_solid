from app.config.config import Settings

class UATSettings(Settings):
    database_url: str = "postgresql+asyncpg://user:password@uat-host:5432/fastapi_uat"
    debug: bool = False
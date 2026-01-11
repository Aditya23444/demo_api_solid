from app.config.config import Settings

class DevSettings(Settings):
    database_url: str = "postgresql+asyncpg://localhost:5432/demo_api"
    debug: bool = True
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from app.config.configdev import DevSettings


settings = DevSettings()
engine = create_async_engine(settings.database_url, echo=True, future=True)
async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def get_db() -> AsyncSession:
    """Get async database session for dependency injection."""
    async with async_session() as session:
        yield session

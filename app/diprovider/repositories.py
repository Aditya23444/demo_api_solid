from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.user_repository import UserRepository


async def get_user_repository(session: AsyncSession) -> UserRepository:
    """Factory function to get User repository with DB session."""
    return UserRepository(session)


__all__ = ["get_user_repository"]

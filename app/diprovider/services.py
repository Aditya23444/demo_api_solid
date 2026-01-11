from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService
from app.diprovider.repositories import get_user_repository
from app.utils.logger import LoggerService
from app.services.database import get_db


async def get_user_service(
    session: AsyncSession = Depends(get_db),
) -> UserService:
    """Factory function to get User service with injected dependencies."""
    repo = await get_user_repository(session)
    logger = LoggerService("UserService")
    return UserService(repo, logger)


__all__ = ["get_user_service"]

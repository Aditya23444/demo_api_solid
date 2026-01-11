from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from app.interfaces import IUserRepository
from app.models import User
from app.schemas.user import UserCreate, UserResponse
from app.utils.exceptions import UserNotFound, UserAlreadyExists, DatabaseError


class UserRepository(IUserRepository):
    """User repository using async SQLAlchemy."""

    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, user: UserCreate) -> UserResponse:
        """Create a new user.
        
        Args:
            user: UserCreate schema with name and email
            
        Returns:
            UserResponse with created user details
            
        Raises:
            UserAlreadyExists: If email already exists
            DatabaseError: If database operation fails
        """
        try:
            db_user = User(name=user.name, email=user.email)
            self.session.add(db_user)
            await self.session.commit()
            await self.session.refresh(db_user)
            return UserResponse(id=db_user.id, name=db_user.name, email=db_user.email)
        except IntegrityError as e:
            await self.session.rollback()
            if "email" in str(e).lower():
                raise UserAlreadyExists(user.email)
            raise DatabaseError(f"Integrity error: {str(e)}")
        except Exception as e:
            await self.session.rollback()
            raise DatabaseError(f"Failed to create user: {str(e)}")

    async def get_by_id(self, user_id: int) -> Optional[UserResponse]:
        """Get user by ID.
        
        Args:
            user_id: User ID to fetch
            
        Returns:
            UserResponse if found, None otherwise
            
        Raises:
            DatabaseError: If database operation fails
        """
        try:
            stmt = select(User).where(User.id == user_id)
            result = await self.session.execute(stmt)
            db_user = result.scalar_one_or_none()
            
            if db_user is None:
                raise UserNotFound(user_id)
                
            return UserResponse(id=db_user.id, name=db_user.name, email=db_user.email)
        except UserNotFound:
            raise
        except Exception as e:
            raise DatabaseError(f"Failed to get user: {str(e)}")

    async def get_all(self) -> List[UserResponse]:
        """Get all users.
        
        Returns:
            List of UserResponse objects
            
        Raises:
            DatabaseError: If database operation fails
        """
        try:
            stmt = select(User)
            result = await self.session.execute(stmt)
            users = result.scalars().all()
            return [
                UserResponse(id=u.id, name=u.name, email=u.email)
                for u in users
            ]
        except Exception as e:
            raise DatabaseError(f"Failed to fetch users: {str(e)}")



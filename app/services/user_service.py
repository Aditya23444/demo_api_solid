from typing import List, Optional

from app.schemas.user import UserCreate, UserResponse
from app.interfaces import IUserRepository
from app.utils.logger import ILogger
from app.utils.exceptions import AppException


class UserService:
    """User service with business logic and error handling."""

    def __init__(self, repo: IUserRepository, logger: Optional[ILogger] = None):
        self.repo = repo
        self.logger = logger

    async def create_user(self, user: UserCreate) -> UserResponse:
        """Create a new user with logging.
        
        Args:
            user: UserCreate schema
            
        Returns:
            UserResponse with created user
            
        Raises:
            UserAlreadyExists: If email exists
            DatabaseError: If DB operation fails
        """
        self.logger and self.logger.info(f"Creating user with email: {user.email}")
        try:
            response = await self.repo.create(user)
            self.logger and self.logger.info(f"User created successfully: {response.id}")
            return response
        except AppException:
            raise
        except Exception as e:
            self.logger and self.logger.error(f"Error creating user: {str(e)}")
            raise

    async def get_user(self, user_id: int) -> Optional[UserResponse]:
        """Get user by ID with logging.
        
        Args:
            user_id: User ID
            
        Returns:
            UserResponse if found
            
        Raises:
            UserNotFound: If user doesn't exist
            DatabaseError: If DB operation fails
        """
        self.logger and self.logger.info(f"Fetching user: {user_id}")
        try:
            response = await self.repo.get_by_id(user_id)
            self.logger and self.logger.info(f"User found: {user_id}")
            return response
        except AppException:
            raise
        except Exception as e:
            self.logger and self.logger.error(f"Error fetching user {user_id}: {str(e)}")
            raise

    async def get_all_users(self) -> List[UserResponse]:
        """Get all users with logging.
        
        Returns:
            List of UserResponse
            
        Raises:
            DatabaseError: If DB operation fails
        """
        self.logger and self.logger.info("Fetching all users")
        try:
            response = await self.repo.get_all()
            self.logger and self.logger.info(f"Fetched {len(response)} users")
            return response
        except AppException:
            raise
        except Exception as e:
            self.logger and self.logger.error(f"Error fetching users: {str(e)}")
            raise


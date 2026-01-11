from abc import ABC, abstractmethod
from typing import List, Optional
from app.schemas.user import UserCreate, UserResponse


class IUserRepository(ABC):
    @abstractmethod
    def create(self, user: UserCreate) -> UserResponse:
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, user_id: int) -> UserResponse:  # Updated return type
        raise NotImplementedError

    @abstractmethod
    def get_all(self) -> List[UserResponse]:
        raise NotImplementedError


__all__ = ["IUserRepository"]

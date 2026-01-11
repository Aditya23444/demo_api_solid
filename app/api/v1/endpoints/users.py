from fastapi import APIRouter, Depends
from app.schemas.user import UserCreate, UserResponse
from app.services.user_service import UserService
from app.diprovider import get_user_service

router = APIRouter()


@router.post("/", response_model=UserResponse, status_code=201)
async def create_user(
    user: UserCreate, service: UserService = Depends(get_user_service)
):
    """Create a new user."""
    return await service.create_user(user)


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: int, service: UserService = Depends(get_user_service)):
    """Get user by ID."""
    return await service.get_user(user_id)


@router.get("/", response_model=list[UserResponse])
async def get_all_users(service: UserService = Depends(get_user_service)):
    """Get all users."""
    return await service.get_all_users()


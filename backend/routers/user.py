from fastapi import APIRouter, Depends, status

from models.schemas import UserResponse
from models.user import User
from routers.deps import get_db_user

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_model=UserResponse, status_code=status.HTTP_200_OK)
def read_user(user: User = Depends(get_db_user)):
    return user

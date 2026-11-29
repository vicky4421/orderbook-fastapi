from fastapi import APIRouter, status

from app.schemas.user import APIResponse, UserOut, UserRegisterRequest
from app.services.user_service import user_service

router = APIRouter(prefix="/users", tags=["users"])


@router.post(
    "/register", response_model=APIResponse, status_code=status.HTTP_201_CREATED
)
async def register_user(payload: UserRegisterRequest):
    """
    Endpoint to register a new user.
    """
    created_user = await user_service.register_user(payload)

    # Convert created user dict to UserOut schema
    user_out = UserOut.model_validate(created_user)

    return APIResponse(
        success=True, message="User registered successfully", data=user_out
    )

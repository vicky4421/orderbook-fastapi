from datetime import datetime
from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, StringConstraints

# Field Normalization using Annotated and StringConstraints
NormalizedUsername = Annotated[
    str, StringConstraints(strip_whitespace=True, to_lower=True)
]
TrimmedString = Annotated[str, StringConstraints(strip_whitespace=True)]


class UserRegisterRequest(BaseModel):
    username: NormalizedUsername
    name: TrimmedString
    shop_name: TrimmedString
    password: str = Field(..., min_length=8)
    email: EmailStr | None = None
    contact_number: str | None = None
    role: Literal["owner", "staff"] = "owner"


class UserOut(BaseModel):
    id: str
    username: str
    name: str
    shop_name: str
    email: EmailStr | None = None
    contact_number: str | None = None
    role: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class APIResponse(BaseModel):
    success: bool = True
    message: str
    data: Any = None


class APIError(BaseModel):
    success: bool = False
    message: str
    errors: list[Any] = []

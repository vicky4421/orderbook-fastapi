from pwdlib import PasswordHash

from app.exceptions import AppError
from app.repositories.user_repository import user_repository
from app.schemas.user import UserRegisterRequest

# Initialize Argon2 password hashing as recommended by pwdlib
password_hash_handler = PasswordHash.recommended()


class UserService:
    def __init__(self, repository=user_repository):
        self.repository = repository

    async def register_user(self, request: UserRegisterRequest):
        """
        Register a new user by hashing their password and storing them in the repository.
        Checks for duplicate usernames before creation.
        """
        # 1. Check for existing user (case-insensitive)
        existing = await self.repository.get_by_username(request.username)
        if existing:
            raise AppError("Username already registered", 409)

        # 2. Hash the password using Argon2
        pwd_hash = password_hash_handler.hash(request.password)

        # 3. Prepare user data (excluding password)
        user_dict = {
            "username": request.username,
            "name": request.name,
            "shop_name": request.shop_name,
            "email": request.email,
            "contact_number": request.contact_number,
            "role": request.role,
        }

        # 4. Persist user with hash
        created_user = await self.repository.create(user_dict, pwd_hash)

        return created_user


# Global service instance
user_service = UserService()

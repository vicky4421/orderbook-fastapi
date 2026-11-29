import threading
import uuid
from datetime import UTC, datetime


class InMemoryUserRepository:
    """
    Thread-safe in-memory repository for storing user data.
    """

    def __init__(self):
        # Internal storage mapping lowercased username to user record
        self._users: dict[str, dict] = {}
        self._lock = threading.Lock()

    async def get_by_username(self, username: str) -> dict | None:
        """
        Retrieve a user by username (case-insensitive lookup).
        """
        # Lock is synchronous, but we wrap it in an async method for API consistency
        with self._lock:
            return self._users.get(username.lower())

    async def create(self, user_data: dict, password_hash: str) -> dict:
        """
        Persist a new user record with generated ID and timestamps.

        Args:
            user_data: Dict containing user fields.
            password_hash: The hashed password.

        Returns:
            The created user record including 'id', 'created_at', and 'updated_at'.
        """
        with self._lock:
            now = datetime.now(UTC)
            user_id = str(uuid.uuid4())

            # Ensure storage consistency by lowercasing the key
            username = user_data["username"].lower()

            user_record = {
                **user_data,
                "id": user_id,
                "username": username,
                "password_hash": password_hash,
                "created_at": now,
                "updated_at": now,
            }

            self._users[username] = user_record
            return user_record


# Global instance to be used as a dependency
user_repository = InMemoryUserRepository()

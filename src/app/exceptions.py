class AppError(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class UserAlreadyExistsException(AppError):
    def __init__(self, message: str = "User already exists"):
        super().__init__(message=message, status_code=409)

"""Custom exceptions for the application.

These exceptions are designed to be reusable across all modules
and follow HTTP status code conventions.
"""


class AppException(Exception):
    """Base exception for the application."""

    def __init__(self, message: str, status_code: int = 500):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


# 400 - Bad Request
class BadRequest(AppException):
    """Raised for invalid request data."""

    def __init__(self, message: str):
        super().__init__(f"Bad request: {message}", status_code=400)


class ValidationError(AppException):
    """Raised when validation fails."""

    def __init__(self, message: str):
        super().__init__(f"Validation error: {message}", status_code=400)


# 401 - Unauthorized
class Unauthorized(AppException):
    """Raised when authentication is required but not provided."""

    def __init__(self, message: str = "Unauthorized"):
        super().__init__(message, status_code=401)


# 403 - Forbidden
class Forbidden(AppException):
    """Raised when user doesn't have permission."""

    def __init__(self, message: str = "Access forbidden"):
        super().__init__(message, status_code=403)


# 404 - Not Found
class ResourceNotFound(AppException):
    """Raised when a resource is not found (generic)."""

    def __init__(self, resource: str, identifier: str = None):
        if identifier:
            msg = f"{resource} with {identifier} not found"
        else:
            msg = f"{resource} not found"
        super().__init__(msg, status_code=404)


class UserNotFound(ResourceNotFound):
    """Raised when a user is not found."""

    def __init__(self, user_id: int):
        super().__init__("User", f"id {user_id}")


# 409 - Conflict
class ResourceAlreadyExists(AppException):
    """Raised when trying to create a resource that already exists (generic)."""

    def __init__(self, resource: str, field: str = None, value: str = None):
        if field and value:
            msg = f"{resource} with {field} '{value}' already exists"
        else:
            msg = f"{resource} already exists"
        super().__init__(msg, status_code=409)


class UserAlreadyExists(ResourceAlreadyExists):
    """Raised when trying to create a user with an existing email."""

    def __init__(self, email: str):
        super().__init__("User", "email", email)


# 500 - Internal Server Error
class DatabaseError(AppException):
    """Raised when database operation fails."""

    def __init__(self, message: str):
        super().__init__(f"Database error: {message}", status_code=500)


class InternalServerError(AppException):
    """Raised for unexpected internal errors."""

    def __init__(self, message: str = "Internal server error"):
        super().__init__(message, status_code=500)


__all__ = [
    "AppException",
    "BadRequest",
    "ValidationError",
    "Unauthorized",
    "Forbidden",
    "ResourceNotFound",
    "UserNotFound",
    "ResourceAlreadyExists",
    "UserAlreadyExists",
    "DatabaseError",
    "InternalServerError",
]


"""Base application exception types."""


class AppError(Exception):
    """Base exception for expected PDV backend errors."""


class ConfigurationError(AppError):
    """Raised when required runtime configuration is invalid."""


class ExternalServiceError(AppError):
    """Raised when an external local service cannot complete an operation."""


class AuthorizationError(AppError):
    """Raised when a backend authorization check denies an operation."""


class AuthenticationError(AppError):
    """Raised when authentication or session validation fails."""

from __future__ import annotations


class ValidationError(ValueError):
    """Raised when a domain invariant or input validation fails."""


class NotFoundError(LookupError):
    """Raised when an entity/aggregate is not found."""


class RepositoryError(RuntimeError):
    """Raised for unexpected persistence failures."""

"""BrickTrack SDK error categories."""

from __future__ import annotations

from typing import Any

from .models import RawResponse


class BrickTrackError(Exception):
    """Base class for all SDK-defined errors."""


class BrickTrackConfigurationError(BrickTrackError):
    """The client configuration is missing or unusable."""


class BrickTrackSerializationError(BrickTrackError):
    """A request value cannot be represented safely on the wire."""

    param: str | None

    def __init__(self, message: str, param: str | None = None) -> None:
        super().__init__(message)
        self.param = param


class BrickTrackTransportError(BrickTrackError):
    """The request failed before a complete HTTP response was received."""

    cause: Exception

    def __init__(self, message: str, cause: Exception) -> None:
        super().__init__(message)
        self.cause = cause


class BrickTrackAPIError(BrickTrackError):
    """BrickTrack returned a non-success HTTP status."""

    status: int
    error_message: str | None
    error_code: str | None
    response_body: Any | None
    raw_response: RawResponse

    def __init__(
        self,
        *,
        raw_response: RawResponse,
        response_body: Any | None = None,
        error_message: str | None = None,
        error_code: str | None = None,
    ) -> None:
        super().__init__(
            error_message or f"BrickTrack API request failed with status {raw_response.status}."
        )
        self.status = raw_response.status
        self.error_message = error_message
        self.error_code = error_code
        self.response_body = response_body
        self.raw_response = raw_response


class BrickTrackResponseDecodingError(BrickTrackError):
    """A successful response could not be decoded as the documented representation."""

    raw_response: RawResponse
    cause: Exception | None

    def __init__(
        self, message: str, raw_response: RawResponse, cause: Exception | None = None
    ) -> None:
        super().__init__(message)
        self.raw_response = raw_response
        self.cause = cause

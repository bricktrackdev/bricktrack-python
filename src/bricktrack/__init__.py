"""Official Python SDK for the BrickTrack API."""

from ._endpoints import ENDPOINTS
from ._version import __version__
from .client import (
    DEFAULT_BASE_URL,
    DEFAULT_CONCURRENCY,
    DEFAULT_RETRY_DELAY,
    DEFAULT_TIMEOUT,
    MAX_RETRIES,
    RETRY_BACKOFF_FACTOR,
    AsyncBrickTrackClient,
    BrickTrackClient,
)
from .errors import (
    BrickTrackAPIError,
    BrickTrackConfigurationError,
    BrickTrackError,
    BrickTrackResponseDecodingError,
    BrickTrackSerializationError,
    BrickTrackTransportError,
)
from .models import (
    APIResponse,
    BatchResult,
    BinaryResponse,
    EndpointDefinition,
    HTTPMethod,
    JsonResponse,
    RawResponse,
    RequestOptions,
)

__all__ = [
    "APIResponse",
    "AsyncBrickTrackClient",
    "BatchResult",
    "BinaryResponse",
    "DEFAULT_BASE_URL",
    "DEFAULT_CONCURRENCY",
    "DEFAULT_RETRY_DELAY",
    "DEFAULT_TIMEOUT",
    "MAX_RETRIES",
    "RETRY_BACKOFF_FACTOR",
    "ENDPOINTS",
    "EndpointDefinition",
    "HTTPMethod",
    "JsonResponse",
    "RawResponse",
    "RequestOptions",
    "BrickTrackAPIError",
    "BrickTrackClient",
    "BrickTrackConfigurationError",
    "BrickTrackError",
    "BrickTrackResponseDecodingError",
    "BrickTrackSerializationError",
    "BrickTrackTransportError",
    "__version__",
]

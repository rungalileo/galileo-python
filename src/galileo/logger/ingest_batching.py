"""Size-bounded ingest requests, and the record of the ones that failed."""

from __future__ import annotations

import logging
from collections.abc import Iterator
from dataclasses import dataclass
from http import HTTPStatus
from uuid import UUID

import httpx

from galileo.schema.logged import LoggedTrace
from galileo.schema.trace import TracesIngestRequest
from galileo_core.exceptions.http import GalileoHTTPException

# The ingest service refuses a body above this many bytes. A self-hosted deployment can have another limit.
INGEST_SERVICE_BODY_LIMIT_BYTES = 50_000_000

# Target size of one trace upload. It is far below the service limit because a proxy in front of the API can
# allow less than the service does, and the server holds several copies of a body while it parses it.
TARGET_INGEST_REQUEST_BYTES = 8 * 1024 * 1024

_logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class IngestFailure:
    """One upload request that was not accepted, and the traces it carried."""

    error: Exception
    trace_ids: frozenset[UUID]

    @property
    def is_too_large(self) -> bool:
        """Whether the request was refused for its size, so that sending it again cannot succeed."""
        if isinstance(self.error, httpx.HTTPStatusError):
            return self.error.response.status_code == HTTPStatus.REQUEST_ENTITY_TOO_LARGE
        if isinstance(self.error, GalileoHTTPException):
            return self.error.status_code == HTTPStatus.REQUEST_ENTITY_TOO_LARGE
        return False


class FlushError(Exception):
    """A flush in which at least one request was not accepted."""

    def __init__(self, error: Exception, uploaded: list[LoggedTrace]) -> None:
        super().__init__(str(error))
        self.error = error
        self.uploaded = uploaded


def split_ingest_request(request: TracesIngestRequest) -> Iterator[TracesIngestRequest]:
    """
    Split a request into requests of about `TARGET_INGEST_REQUEST_BYTES` each, keeping the order of the traces.

    A request that already fits is yielded unchanged. A trace larger than the target is sent in a request of
    its own.

    Parameters
    ----------
    request : TracesIngestRequest
        The request that carries every trace to upload.

    Yields
    ------
    TracesIngestRequest
        Requests that together hold each trace of `request` once.
    """
    # pydantic writes compact JSON with non-ASCII characters unescaped, which is what httpx puts on the wire.
    envelope_bytes = len(request.model_dump_json(exclude={"traces"}).encode()) + len(',"traces":[]')
    start = 0
    size_bytes = envelope_bytes
    for index, trace in enumerate(request.traces):
        trace_bytes = len(trace.model_dump_json().encode()) + len(",")
        if envelope_bytes + trace_bytes > INGEST_SERVICE_BODY_LIMIT_BYTES:
            _logger.error(
                f"Trace {trace.id} is {trace_bytes} bytes, above the ingest limit of "
                f"{INGEST_SERVICE_BODY_LIMIT_BYTES} bytes. Sending it anyway: your deployment may allow more."
            )
        if index > start and size_bytes + trace_bytes > TARGET_INGEST_REQUEST_BYTES:
            yield request.model_copy(update={"traces": request.traces[start:index]})
            start = index
            size_bytes = envelope_bytes
        size_bytes += trace_bytes
    yield request if start == 0 else request.model_copy(update={"traces": request.traces[start:]})

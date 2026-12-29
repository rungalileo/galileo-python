"""Size-bounded ingest requests, and the record of the ones that failed."""

from __future__ import annotations

import logging
from collections.abc import Awaitable, Callable, Iterable, Iterator
from dataclasses import dataclass, field
from http import HTTPStatus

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
    """One upload that was not accepted, and the traces it carried."""

    error: Exception
    traces: tuple[LoggedTrace, ...]

    @property
    def is_too_large(self) -> bool:
        """Whether the upload was refused for its size."""
        if isinstance(self.error, httpx.HTTPStatusError):
            return self.error.response.status_code == HTTPStatus.REQUEST_ENTITY_TOO_LARGE
        if isinstance(self.error, GalileoHTTPException):
            return self.error.status_code == HTTPStatus.REQUEST_ENTITY_TOO_LARGE
        return False

    @property
    def is_permanent(self) -> bool:
        """Whether sending these traces again cannot succeed: one trace alone is too large."""
        return self.is_too_large and len(self.traces) == 1


@dataclass
class HookUploads:
    """The uploads that an ingestion hook forwards, and their failures in terms of the traces the hook received."""

    originals: tuple[LoggedTrace, ...]
    failures: list[IngestFailure] = field(default_factory=list)

    def add(self, failure: IngestFailure, forwarded: list[LoggedTrace]) -> None:
        """
        Record the failure of a forwarded upload.

        A hook may rebuild traces without their ids. Then a forwarded request of the same length is matched by
        position, and any other one fails every original.

        Parameters
        ----------
        failure : IngestFailure
            The failure, which names traces of `forwarded`.
        forwarded : list[LoggedTrace]
            Every trace the hook passed on in this call.
        """
        failed_ids = {trace.id for trace in failure.traces}
        matched = tuple(trace for trace in self.originals if trace.id is not None and trace.id in failed_ids)
        if len(matched) != len(failure.traces):
            if len(forwarded) == len(self.originals):
                failed = {id(trace) for trace in failure.traces}
                matched = tuple(
                    original for original, copy in zip(self.originals, forwarded, strict=True) if id(copy) in failed
                )
            else:
                matched = self.originals
        self.failures.append(IngestFailure(failure.error, matched))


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
    # pydantic writes compact JSON with non-ASCII characters unescaped, which is what httpx 0.28 puts on the wire.
    # httpx 0.27 escapes them, so a body can then be up to 3 times this estimate, still below the service limit.
    envelope_bytes = len(request.model_dump_json(exclude={"traces"}).encode()) + len(',"traces":[]')
    start = 0
    size_bytes = envelope_bytes
    for index, trace in enumerate(request.traces):
        try:
            trace_bytes = len(trace.model_dump_json().encode()) + len(",")
        except ValueError:
            # A trace that cannot be encoded travels alone, so that only its own request fails.
            trace_bytes = TARGET_INGEST_REQUEST_BYTES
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


async def send_batches(
    batches: Iterable[TracesIngestRequest],
    send: Callable[[TracesIngestRequest], Awaitable[list[IngestFailure]]],
    *,
    resplit: bool,
    failures: list[IngestFailure],
    accepted: set[int],
) -> None:
    """
    Send each batch in turn, so that one failure does not stop the others.

    Parameters
    ----------
    batches : Iterable[TracesIngestRequest]
        The requests to send, in order.
    send : Callable[[TracesIngestRequest], Awaitable[list[IngestFailure]]]
        Sends one request. It raises, or returns the failures it could not raise.
    resplit : bool
        Whether a request refused as too large is halved and sent again.
    failures : list[IngestFailure]
        Receives each failure.
    accepted : set[int]
        Receives `id()` of each accepted trace. It is filled as requests succeed, so that a cancelled
        caller still knows what was sent.
    """
    for planned in batches:
        pending = [planned]
        while pending:
            batch = pending.pop(0)
            # Read before the send: a hook may replace `batch.traces`.
            traces = tuple(batch.traces)
            try:
                batch_failures = await send(batch)
            except Exception as e:
                failure = IngestFailure(e, traces)
                if resplit and failure.is_too_large and len(traces) > 1:
                    half = len(traces) // 2
                    pending[:0] = [
                        batch.model_copy(update={"traces": list(part)}) for part in (traces[:half], traces[half:])
                    ]
                    continue
                batch_failures = [failure]
            failures.extend(batch_failures)
            failed = {id(trace) for failure in batch_failures for trace in failure.traces}
            accepted.update(id(trace) for trace in traces if id(trace) not in failed)

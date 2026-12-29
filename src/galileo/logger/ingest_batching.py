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

# A 4xx answer means that the same body cannot succeed later, except for these. `RETRYABLE_STATUS_CODES` also
# holds 404 and 422 for updates of records that may not exist yet. An ingest of whole traces creates its records.
TRANSIENT_CLIENT_STATUSES: frozenset[int] = frozenset(
    {HTTPStatus.REQUEST_TIMEOUT, HTTPStatus.TOO_EARLY, HTTPStatus.TOO_MANY_REQUESTS}
)
# Refusals that one trace can cause, so a part of the same request can be accepted.
BODY_REFUSAL_STATUSES: frozenset[int] = frozenset(
    {HTTPStatus.BAD_REQUEST, HTTPStatus.REQUEST_ENTITY_TOO_LARGE, HTTPStatus.UNPROCESSABLE_ENTITY}
)

# One request can time out because of its own content, so the next one is still tried.
MAX_UNANSWERED_REQUESTS_IN_A_ROW = 2

_logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class IngestFailure:
    """One upload that was not accepted, and the traces it carried."""

    error: Exception
    traces: tuple[LoggedTrace, ...]
    # False when `error` is not known to be the answer to an upload of these traces.
    may_drop: bool = True

    @property
    def status_code(self) -> int | None:
        """The HTTP status of the answer, or None when there was no answer."""
        if isinstance(self.error, httpx.HTTPStatusError):
            return self.error.response.status_code
        if isinstance(self.error, GalileoHTTPException):
            return self.error.status_code
        return None

    @property
    def can_halve(self) -> bool:
        """Whether a part of these traces may be accepted on its own."""
        return self.status_code in BODY_REFUSAL_STATUSES and len(self.traces) > 1

    @property
    def is_permanent(self) -> bool:
        """Whether sending these traces again cannot succeed, so that they are dropped."""
        status = self.status_code
        if not self.may_drop or status is None or self.can_halve:
            return False
        return 400 <= status < 500 and status not in TRANSIENT_CLIENT_STATUSES


@dataclass
class HookUploads:
    """The uploads that an ingestion hook forwards, and their failures in terms of the traces the hook received."""

    originals: tuple[LoggedTrace, ...]
    failures: list[IngestFailure] = field(default_factory=list)

    def add(self, failure: IngestFailure) -> None:
        """
        Record the failure of a forwarded upload.

        A hook may rebuild or reorder traces. A copy is matched to its original by id, then by `created_at`
        when that is unique among the originals. A copy that matches neither fails every original, and then
        none of them is dropped.

        Parameters
        ----------
        failure : IngestFailure
            The failure, which names the forwarded traces.
        """
        by_id = {trace.id: trace for trace in self.originals if trace.id is not None}
        by_time = {trace.created_at: trace for trace in self.originals}
        if len(by_time) < len(self.originals):
            by_time = {}
        matched: list[LoggedTrace] = []
        for copy in failure.traces:
            original = by_id.get(copy.id) or by_time.get(copy.created_at)
            if original is None:
                self.failures.append(IngestFailure(failure.error, self.originals, may_drop=False))
                return
            matched.append(original)
        self.failures.append(IngestFailure(failure.error, tuple(matched), may_drop=failure.may_drop))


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

    A server that cannot be reached does stop them. After a refused connection, or after
    `MAX_UNANSWERED_REQUESTS_IN_A_ROW` requests without an answer, the rest are recorded as failed without
    being sent.

    Parameters
    ----------
    batches : Iterable[TracesIngestRequest]
        The requests to send, in order.
    send : Callable[[TracesIngestRequest], Awaitable[list[IngestFailure]]]
        Sends one request. It raises, or returns the failures it could not raise.
    resplit : bool
        Whether `send` is an upload. Then a request refused for its content is halved and sent again, and
        refused traces can be dropped. It is False for an ingestion hook, whose own errors drop nothing.
    failures : list[IngestFailure]
        Receives each failure.
    accepted : set[int]
        Receives `id()` of each accepted trace. It is filled as requests succeed, so that a cancelled
        caller still knows what was sent.
    """
    unanswered = 0
    unreachable: Exception | None = None
    unsent: list[LoggedTrace] = []
    for planned in batches:
        pending = [planned]
        while pending:
            batch = pending.pop(0)
            # Read before the send: a hook may replace `batch.traces`.
            traces = tuple(batch.traces)
            if unreachable is not None:
                unsent.extend(traces)
                continue
            try:
                batch_failures = await send(batch)
            except Exception as e:
                failure = IngestFailure(e, traces, may_drop=resplit)
                if isinstance(e, (httpx.TransportError, ConnectionError, TimeoutError)):
                    unanswered += 1
                    refused = isinstance(e, (httpx.ConnectError, ConnectionRefusedError))
                    if refused or unanswered >= MAX_UNANSWERED_REQUESTS_IN_A_ROW:
                        unreachable = e
                else:
                    unanswered = 0
                    if resplit and failure.can_halve:
                        half = len(traces) // 2
                        pending[:0] = [
                            batch.model_copy(update={"traces": list(part)}) for part in (traces[:half], traces[half:])
                        ]
                        continue
                batch_failures = [failure]
            else:
                unanswered = 0
            failures.extend(batch_failures)
            failed = {id(trace) for failure in batch_failures for trace in failure.traces}
            accepted.update(id(trace) for trace in traces if id(trace) not in failed)
    if unreachable is not None and unsent:
        failures.append(IngestFailure(unreachable, tuple(unsent), may_drop=False))

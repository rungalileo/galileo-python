"""A flush is split by serialized size, and a refused request reaches the caller."""

import asyncio
import json
import logging
from collections.abc import Callable, Iterator
from datetime import datetime, timezone
from unittest.mock import AsyncMock, Mock, PropertyMock, patch
from uuid import UUID

import httpx
import pytest
from pydantic import SecretStr

from galileo.logger import GalileoLogger
from galileo.logger.ingest_batching import INGEST_SERVICE_BODY_LIMIT_BYTES, TARGET_INGEST_REQUEST_BYTES
from galileo.schema.trace import TracesIngestRequest
from galileo.traces import IngestTraces, Traces
from galileo_core.exceptions.http import GalileoHTTPException
from tests.testutils.setup import setup_mock_logstreams_client, setup_mock_projects_client, setup_mock_traces_client

LOG_STREAM_ID = "6c4e3f7e-4a9a-4e7e-8c1f-3a9a3a9a3a9b"
# Shared by every large trace, so that the test payloads cost little memory.
MEGABYTE = "x" * 1_000_000


class FakeIngestService:
    """Answers the HTTP requests of a real `IngestTraces` client and records what it received."""

    def __init__(self) -> None:
        self.status_for: Callable[[list[str]], int] = lambda names: 200
        self.accepted: list[list[str]] = []
        self.bodies: list[bytes] = []

    @property
    def body_sizes(self) -> list[int]:
        return [len(body) for body in self.bodies]

    def handle(self, request: httpx.Request) -> httpx.Response:
        self.bodies.append(request.content)
        names = [trace["name"] for trace in json.loads(request.content)["traces"]]
        status = self.status_for(names)
        if status == 200:
            self.accepted.append(names)
        return httpx.Response(status, json={})


@pytest.fixture
def service() -> Iterator[FakeIngestService]:
    fake = FakeIngestService()
    client = httpx.AsyncClient(transport=httpx.MockTransport(fake.handle))
    with patch.object(IngestTraces, "_client", new_callable=PropertyMock, return_value=client):
        yield fake


@pytest.fixture
def new_logger() -> Iterator[Callable[..., GalileoLogger]]:
    with (
        patch("galileo.logger.logger.Traces") as traces,
        patch("galileo.logger.logger.Projects") as projects,
        patch("galileo.logger.logger.LogStreams") as log_streams,
    ):
        setup_mock_traces_client(traces)
        setup_mock_projects_client(projects)
        setup_mock_logstreams_client(log_streams)

        def _new_logger(**kwargs: object) -> GalileoLogger:
            logger = GalileoLogger(project="my_project", log_stream="my_log_stream", **kwargs)
            logger._traces_client = IngestTraces(
                project_id=logger.project_id,
                base_url="http://localtest:8088",
                api_key="key",
                log_stream_id=LOG_STREAM_ID,
            )
            return logger

        yield _new_logger


def add_traces(logger: GalileoLogger, count: int, content: str = MEGABYTE) -> list[str]:
    names = [f"trace-{index}" for index in range(count)]
    for name in names:
        logger.start_trace(input=content, name=name)
        logger.conclude(output="done")
    return names


def flatten(requests: list[list[str]]) -> list[str]:
    return [name for names in requests for name in names]


def test_flush_above_the_service_limit_is_split_in_order(service: FakeIngestService, new_logger: Callable) -> None:
    # Given: more bytes of traces than the ingest service accepts in one request
    logger = new_logger()
    names = add_traces(logger, 52)

    # When: flushing
    uploaded = logger.flush()

    # Then: several requests, each below the target, hold each trace once and in order
    assert sum(service.body_sizes) > INGEST_SERVICE_BODY_LIMIT_BYTES
    assert len(service.body_sizes) > 1
    assert max(service.body_sizes) <= TARGET_INGEST_REQUEST_BYTES
    assert flatten(service.accepted) == names
    assert [trace.name for trace in uploaded] == names


def test_non_ascii_text_is_counted_in_bytes(service: FakeIngestService, new_logger: Callable) -> None:
    # Given: text that takes two bytes per character on the wire
    logger = new_logger()
    names = add_traces(logger, 16, content="é" * 500_000)

    # When: flushing
    logger.flush()

    # Then: each body is below the target in bytes
    assert len(service.body_sizes) > 1
    assert max(service.body_sizes) <= TARGET_INGEST_REQUEST_BYTES
    assert flatten(service.accepted) == names


def test_small_flush_is_one_request_with_the_whole_batch(service: FakeIngestService, new_logger: Callable) -> None:
    # Given: two small traces
    logger = new_logger()
    add_traces(logger, 2, content="small")
    expected = TracesIngestRequest(traces=logger.traces, log_stream_id=UUID(LOG_STREAM_ID))
    expected_body = httpx.Request("POST", "http://test", json=expected.model_dump(mode="json", exclude_none=True))

    # When: flushing
    logger.flush()

    # Then: one request, with the body of an unsplit send
    assert service.bodies == [expected_body.content]


def test_refused_request_reaches_on_error_and_the_others_are_sent(
    service: FakeIngestService, new_logger: Callable, caplog: pytest.LogCaptureFixture, enable_galileo_logging: None
) -> None:
    # Given: the service refuses the request that holds trace 9
    logger = new_logger()
    names = add_traces(logger, 20)
    service.status_for = lambda sent: 413 if "trace-9" in sent else 200
    on_error = Mock()

    # When: flushing
    with caplog.at_level(logging.INFO):
        uploaded = logger.flush(on_error=on_error)

    # Then: the caller gets the 413 once, and the other requests are sent
    on_error.assert_called_once()
    assert on_error.call_args.args[0].response.status_code == 413
    accepted = flatten(service.accepted)
    assert accepted == [name for name in names if name != "trace-9"]
    assert [trace.name for trace in uploaded] == accepted
    # And: success is logged for the accepted traces only, and the refused one is dropped
    assert f"Successfully flushed {len(accepted)} traces." in caplog.text
    assert f"Successfully flushed {len(names)} traces." not in caplog.text
    assert "Dropping 1 trace refused with HTTP 413" in caplog.text
    assert logger.traces == []


def test_failed_request_without_callback_logs_an_error_and_keeps_its_traces(
    service: FakeIngestService, new_logger: Callable, caplog: pytest.LogCaptureFixture, enable_galileo_logging: None
) -> None:
    # Given: the service fails every request
    logger = new_logger()
    names = add_traces(logger, 2, content="small")
    service.status_for = lambda sent: 500

    # When: flushing without a callback
    with caplog.at_level(logging.INFO):
        uploaded = logger.flush()

    # Then: an error is logged, no success is logged, and the traces stay for the next flush
    assert uploaded == []
    assert any(r.levelno == logging.ERROR and "Ingestion error in flush" in r.message for r in caplog.records)
    assert "Successfully flushed" not in caplog.text
    assert [trace.name for trace in logger.traces] == names

    # When: the service recovers
    service.status_for = lambda sent: 200
    logger.flush()

    # Then: the kept traces are sent
    assert flatten(service.accepted) == names


@pytest.mark.asyncio
async def test_async_flush_returns_the_accepted_traces(service: FakeIngestService, new_logger: Callable) -> None:
    # Given: the service fails the request that holds the first trace
    logger = new_logger()
    names = add_traces(logger, 10)
    service.status_for = lambda sent: 500 if "trace-0" in sent else 200

    # When: flushing asynchronously
    uploaded = await logger.async_flush()

    # Then: the accepted traces are returned and the others are kept
    assert [trace.name for trace in uploaded] == flatten(service.accepted)
    assert [trace.name for trace in logger.traces] == [name for name in names if name not in flatten(service.accepted)]


@pytest.mark.asyncio
async def test_cancelled_flush_keeps_only_the_unsent_traces(new_logger: Callable) -> None:
    # Given: a flush that is cancelled during its second request
    logger = new_logger()
    names = add_traces(logger, 10)
    sent: list[str] = []

    async def cancel_second_request(request: TracesIngestRequest) -> None:
        if sent:
            raise asyncio.CancelledError
        sent.extend(trace.name for trace in request.traces)

    logger._traces_client.ingest_traces = cancel_second_request

    # When/Then: the cancellation reaches the caller
    with pytest.raises(asyncio.CancelledError):
        await logger.async_flush()

    # Then: the accepted traces are not sent again
    assert [trace.name for trace in logger.traces] == names[len(sent) :]


def test_single_trace_above_the_limit_is_logged_and_reported(
    service: FakeIngestService, new_logger: Callable, caplog: pytest.LogCaptureFixture, enable_galileo_logging: None
) -> None:
    # Given: a trace above the service limit, between two small ones
    logger = new_logger()
    for name, content in (("small-0", "a"), ("big", "a" * 5_000), ("small-1", "a")):
        logger.start_trace(input=content, name=name)
        logger.conclude(output="done")
    service.status_for = lambda sent: 413 if "big" in sent else 200
    on_error = Mock()

    # When: flushing
    with (
        patch("galileo.logger.ingest_batching.INGEST_SERVICE_BODY_LIMIT_BYTES", 4_000),
        patch("galileo.logger.ingest_batching.TARGET_INGEST_REQUEST_BYTES", 2_000),
        caplog.at_level(logging.INFO),
    ):
        logger.flush(on_error=on_error)

    # Then: the size and the limit are logged, it travels alone, and the refusal is reported
    assert "above the ingest limit of 4000 bytes" in caplog.text
    on_error.assert_called_once()
    assert service.accepted == [["small-0"], ["small-1"]]
    assert len(service.body_sizes) == 3


@pytest.mark.parametrize("status", [413, 500])
def test_refusal_of_a_request_forwarded_by_a_hook_reaches_on_error(
    status: int, service: FakeIngestService, new_logger: Callable
) -> None:
    # Given: a hook that forwards the whole batch through a second logger, which splits it
    forwarder = new_logger()
    received: list[int] = []

    def forward(request: TracesIngestRequest) -> None:
        received.append(len(request.traces))
        forwarder.ingest_traces(request)

    logger = new_logger(ingestion_hook=forward)
    names = add_traces(logger, 10)
    service.status_for = lambda sent: status if "trace-0" in sent else 200
    on_error = Mock()

    # When: flushing
    uploaded = logger.flush(on_error=on_error)

    # Then: one hook call, the failure is reported, and only the accepted traces are returned
    assert received == [10]
    on_error.assert_called_once()
    assert [trace.name for trace in uploaded] == flatten(service.accepted)
    assert 0 < len(uploaded) < len(names)
    assert len(logger.traces) == (0 if status == 413 else len(names) - len(uploaded))


def test_hook_that_rebuilds_traces_without_ids_keeps_the_whole_batch(new_logger: Callable) -> None:
    # Given: a hook that forwards copies without ids, and a service that refuses them
    forwarder = new_logger()
    forwarder._traces_client.ingest_traces = AsyncMock(side_effect=ConnectionError("down"))

    def forward(request: TracesIngestRequest) -> None:
        traces = [trace.model_copy(update={"id": None}) for trace in request.traces]
        forwarder.ingest_traces(request.model_copy(update={"traces": traces}))

    logger = new_logger(ingestion_hook=forward)
    names = add_traces(logger, 2, content="small")
    on_error = Mock()

    # When: flushing
    uploaded = logger.flush(on_error=on_error)

    # Then: nothing counts as uploaded and the originals are kept
    on_error.assert_called_once()
    assert uploaded == []
    assert [trace.name for trace in logger.traces] == names


def test_traces_without_ids_are_not_counted_as_accepted(service: FakeIngestService, new_logger: Callable) -> None:
    # Given: traces without ids, and the service fails the request that holds the first one
    logger = new_logger()
    names = add_traces(logger, 10)
    for trace in logger.traces:
        trace.id = None
    service.status_for = lambda sent: 500 if "trace-0" in sent else 200

    # When: flushing
    logger.flush(on_error=Mock())

    # Then: the traces of the failed request are kept
    accepted = flatten(service.accepted)
    assert accepted
    assert [trace.name for trace in logger.traces] == [name for name in names if name not in accepted]


def test_proxy_limit_below_the_target_is_met_by_halving(service: FakeIngestService, new_logger: Callable) -> None:
    # Given: something on the way refuses any request of more than three traces
    logger = new_logger()
    names = add_traces(logger, 10, content="small")
    service.status_for = lambda sent: 413 if len(sent) > 3 else 200

    # When: flushing
    uploaded = logger.flush()

    # Then: every trace is sent, in order, and none is dropped
    assert flatten(service.accepted) == names
    assert [trace.name for trace in uploaded] == names


def test_refusal_from_the_api_client_is_reported_and_dropped(new_logger: Callable) -> None:
    # Given: the standard API client, which raises its own exception type for a 413
    logger = new_logger()
    logger._traces_client = Traces(project_id=logger.project_id, log_stream_id=LOG_STREAM_ID)
    refusal = GalileoHTTPException(message="too large", status_code=413, response_text="")
    add_traces(logger, 1, content="small")
    on_error = Mock()

    # When: flushing
    with patch.object(Traces, "_make_async_request", AsyncMock(side_effect=refusal)):
        logger.flush(on_error=on_error)

    # Then: the caller gets it and the trace is not queued again
    on_error.assert_called_once_with(refusal)
    assert logger.traces == []


def test_hook_that_replaces_the_request_traces_does_not_requeue_them(new_logger: Callable) -> None:
    # Given: a hook that redacts by assigning copies to the request
    def redact(request: TracesIngestRequest) -> None:
        request.traces = [trace.model_copy() for trace in request.traces]

    logger = new_logger(ingestion_hook=redact)
    names = add_traces(logger, 2, content="small")

    # When: flushing
    uploaded = logger.flush()

    # Then: the originals count as uploaded and nothing stays queued
    assert [trace.name for trace in uploaded] == names
    assert logger.traces == []


@pytest.mark.asyncio
async def test_async_flush_returns_an_empty_list_when_every_upload_fails(
    service: FakeIngestService, new_logger: Callable
) -> None:
    # Given: the service fails every request
    logger = new_logger()
    add_traces(logger, 2, content="small")
    service.status_for = lambda sent: 500

    # When: flushing asynchronously
    uploaded = await logger.async_flush()

    # Then: nothing was uploaded and the traces are kept
    assert uploaded == []
    assert len(logger.traces) == 2


def test_refused_copy_without_an_id_drops_only_its_original(service: FakeIngestService, new_logger: Callable) -> None:
    # Given: a hook that forwards copies without ids, and a service that refuses one of them as too large
    forwarder = new_logger()

    def forward(request: TracesIngestRequest) -> None:
        traces = [trace.model_copy(update={"id": None}) for trace in reversed(request.traces)]
        forwarder.ingest_traces(request.model_copy(update={"traces": traces}))

    logger = new_logger(ingestion_hook=forward)
    names = add_traces(logger, 4, content="small")
    # Distinct times on every platform: they are what identifies a copy without an id.
    for second, trace in enumerate(logger.traces):
        trace.created_at = datetime(2026, 1, 1, second=second, tzinfo=timezone.utc)
    service.status_for = lambda sent: 413 if "trace-1" in sent else 200

    # When: flushing
    uploaded = logger.flush(on_error=Mock())

    # Then: the others are uploaded once, and nothing stays queued
    assert [trace.name for trace in uploaded] == [name for name in names if name != "trace-1"]
    assert logger.traces == []


def fail_with(error: type[httpx.TransportError]) -> None:
    raise error("no answer")


def errors_of(caplog: pytest.LogCaptureFixture) -> list[str]:
    return [record.message for record in caplog.records if record.levelno == logging.ERROR]


@pytest.mark.parametrize("status", [400, 422])
def test_one_refused_trace_does_not_hold_back_its_neighbours(
    status: int,
    service: FakeIngestService,
    new_logger: Callable,
    caplog: pytest.LogCaptureFixture,
    enable_galileo_logging: None,
) -> None:
    # Given: the service refuses any request that holds trace 9
    logger = new_logger()
    names = add_traces(logger, 20)
    service.status_for = lambda sent: status if "trace-9" in sent else 200
    on_error = Mock()

    # When: flushing once
    with caplog.at_level(logging.INFO):
        uploaded = logger.flush(on_error=on_error)

    # Then: every other trace is uploaded and nothing stays queued
    assert [trace.name for trace in uploaded] == [name for name in names if name != "trace-9"]
    assert flatten(service.accepted) == [trace.name for trace in uploaded]
    assert logger.traces == []
    on_error.assert_called_once()
    assert any(f"Dropping 1 trace refused with HTTP {status}" in message for message in errors_of(caplog))


@pytest.mark.parametrize("status", [401, 403, 404])
def test_refusal_that_no_part_can_pass_drops_the_requests_without_halving(
    status: int,
    service: FakeIngestService,
    new_logger: Callable,
    caplog: pytest.LogCaptureFixture,
    enable_galileo_logging: None,
) -> None:
    # Given: the service refuses everything
    logger = new_logger()
    add_traces(logger, 10)
    service.status_for = lambda sent: status
    on_error = Mock()

    # When: flushing
    with caplog.at_level(logging.INFO):
        uploaded = logger.flush(on_error=on_error)

    # Then: one attempt per planned request, nothing queued, and the caller is told once
    assert uploaded == []
    assert len(service.body_sizes) == 2
    assert logger.traces == []
    on_error.assert_called_once()
    assert any(f"refused with HTTP {status}" in message for message in errors_of(caplog))


@pytest.mark.parametrize("status", [408, 425, 429, 503])
def test_answer_that_a_retry_can_change_keeps_the_traces(
    status: int, service: FakeIngestService, new_logger: Callable
) -> None:
    # Given: the service is busy
    logger = new_logger()
    names = add_traces(logger, 10)
    service.status_for = lambda sent: status

    # When: flushing
    logger.flush(on_error=Mock())

    # Then: no request is halved and every trace stays queued
    assert len(service.body_sizes) == 2
    assert [trace.name for trace in logger.traces] == names


def test_refused_connection_is_tried_once_per_flush(service: FakeIngestService, new_logger: Callable) -> None:
    # Given: a host that refuses connections, and enough traces for several requests
    logger = new_logger()
    names = add_traces(logger, 30)
    service.status_for = lambda sent: fail_with(httpx.ConnectError)
    on_error = Mock()

    # When: flushing
    logger.flush(on_error=on_error)

    # Then: one attempt, and the unsent traces are kept in order
    assert len(service.body_sizes) == 1
    assert [trace.name for trace in logger.traces] == names
    on_error.assert_called_once()


@pytest.mark.parametrize("error", [httpx.ReadTimeout, httpx.WriteTimeout, httpx.ConnectTimeout])
def test_silent_host_is_tried_twice_per_flush(
    error: type[httpx.TransportError], service: FakeIngestService, new_logger: Callable
) -> None:
    # Given: a host that never answers, and enough traces for several requests
    logger = new_logger()
    names = add_traces(logger, 30)
    service.status_for = lambda sent: fail_with(error)

    # When: flushing
    logger.flush(on_error=Mock())

    # Then: two attempts, and every trace is kept in order
    assert len(service.body_sizes) == 2
    assert [trace.name for trace in logger.traces] == names


def test_timeouts_between_good_requests_do_not_stop_the_flush(service: FakeIngestService, new_logger: Callable) -> None:
    # Given: the first and the third request time out
    logger = new_logger()
    names = add_traces(logger, 30)
    service.status_for = lambda sent: (fail_with(httpx.ReadTimeout) if {"trace-0", "trace-16"} & set(sent) else 200)

    # When: flushing
    logger.flush(on_error=Mock())

    # Then: every request is tried and only the timed-out traces are kept
    assert len(service.body_sizes) == 4
    assert sorted(flatten(service.accepted) + [trace.name for trace in logger.traces]) == sorted(names)
    assert {"trace-0", "trace-16"} <= {trace.name for trace in logger.traces}


def test_refusal_of_a_forwarded_request_drops_its_traces(
    service: FakeIngestService, new_logger: Callable, caplog: pytest.LogCaptureFixture, enable_galileo_logging: None
) -> None:
    # Given: a hook that forwards through a second logger, which the service forbids
    forwarder = new_logger()
    logger = new_logger(ingestion_hook=forwarder.ingest_traces)
    add_traces(logger, 10)
    service.status_for = lambda sent: 403
    on_error = Mock()

    # When: flushing
    with caplog.at_level(logging.INFO):
        uploaded = logger.flush(on_error=on_error)

    # Then: nothing stays queued, and the caller is told once
    assert uploaded == []
    assert logger.traces == []
    on_error.assert_called_once()
    assert any("refused with HTTP 403" in message for message in errors_of(caplog))


def test_forwarded_copy_that_matches_no_original_drops_nothing(
    service: FakeIngestService, new_logger: Callable
) -> None:
    # Given: a hook that forwards one unrecognisable trace of its own, which the service forbids
    forwarder = new_logger()

    def forward(request: TracesIngestRequest) -> None:
        stranger = request.traces[0].model_copy(
            update={"id": None, "created_at": datetime(2000, 1, 1, tzinfo=timezone.utc)}
        )
        forwarder.ingest_traces(request.model_copy(update={"traces": [stranger]}))

    logger = new_logger(ingestion_hook=forward)
    names = add_traces(logger, 2, content="small")
    service.status_for = lambda sent: 403

    # When: flushing
    logger.flush(on_error=Mock())

    # Then: the originals are kept
    assert [trace.name for trace in logger.traces] == names


def test_error_raised_by_the_hook_itself_drops_nothing(new_logger: Callable) -> None:
    # Given: a hook that fails with a 403 of its own, before any upload
    refusal = GalileoHTTPException(message="forbidden", status_code=403, response_text="")
    logger = new_logger(ingestion_hook=Mock(side_effect=refusal))
    names = add_traces(logger, 2, content="small")
    on_error = Mock()

    # When: flushing
    logger.flush(on_error=on_error)

    # Then: the traces are kept
    on_error.assert_called_once_with(refusal)
    assert [trace.name for trace in logger.traces] == names


@pytest.mark.parametrize("token, kept", [("", 1), ("a.signed.token", 0)])
def test_401_after_a_failed_sign_in_keeps_the_traces(token: str, kept: int, new_logger: Callable) -> None:
    # Given: the standard API client, whose sign-in left this token, and an upload answered with 401
    logger = new_logger()
    client = Traces(project_id=logger.project_id, log_stream_id=LOG_STREAM_ID)
    client.config = Mock(jwt_token=SecretStr(token))
    logger._traces_client = client
    refusal = GalileoHTTPException(message="unauthorized", status_code=401, response_text="")
    add_traces(logger, 1, content="small")

    # When: flushing
    with patch.object(Traces, "_make_async_request", AsyncMock(side_effect=refusal)):
        logger.flush(on_error=Mock())

    # Then: without a token the trace stays for the next flush, and with one it is dropped
    assert len(logger.traces) == kept


def test_refused_client_setup_in_a_hook_drops_nothing(new_logger: Callable) -> None:
    # Given: a forwarding logger whose sign-in is refused before any upload
    refusal = GalileoHTTPException(message="forbidden", status_code=403, response_text="")
    forwarder = new_logger()
    forwarder._traces_client = None
    logger = new_logger(ingestion_hook=forwarder.ingest_traces)
    names = add_traces(logger, 2, content="small")

    # When: flushing
    with patch.object(forwarder, "_create_traces_client", side_effect=refusal):
        logger.flush(on_error=Mock())

    # Then: the traces are kept
    assert [trace.name for trace in logger.traces] == names


def test_upload_that_can_still_succeed_keeps_a_trace_refused_elsewhere(
    service: FakeIngestService, new_logger: Callable
) -> None:
    # Given: a hook that uploads to two places, where one is busy and the other forbids
    first, second = new_logger(), new_logger()

    def forward(request: TracesIngestRequest) -> None:
        first.ingest_traces(request)
        second.ingest_traces(request)

    logger = new_logger(ingestion_hook=forward)
    names = add_traces(logger, 2, content="small")
    statuses = iter([429, 403])
    service.status_for = lambda sent: next(statuses)

    # When: flushing
    logger.flush(on_error=Mock())

    # Then: the traces are kept for the busy one
    assert [trace.name for trace in logger.traces] == names


def test_direct_ingest_logs_the_traces_it_loses_as_an_error(
    service: FakeIngestService, new_logger: Callable, caplog: pytest.LogCaptureFixture, enable_galileo_logging: None
) -> None:
    # Given: a direct call, which has no queue, and a service that fails it
    logger = new_logger()
    add_traces(logger, 2, content="small")
    service.status_for = lambda sent: 503

    # When: ingesting directly
    with caplog.at_level(logging.INFO):
        logger.ingest_traces(TracesIngestRequest(traces=logger.traces))

    # Then: the count and the status are logged as an error
    assert any("for 2 trace(s), HTTP 503" in message for message in errors_of(caplog))

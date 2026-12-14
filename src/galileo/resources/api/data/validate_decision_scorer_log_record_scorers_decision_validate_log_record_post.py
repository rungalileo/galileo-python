from http import HTTPStatus
from typing import Any

import httpx

from galileo.exceptions import (
    AuthenticationError,
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    RateLimitError,
    ServerError,
)
from galileo.utils.headers_data import get_scorer_capabilities_header, get_sdk_header
from galileo_core.constants.request_method import RequestMethod
from galileo_core.helpers.api_client import ApiClient

from ... import errors
from ...models.http_validation_error import HTTPValidationError
from ...models.validate_decision_scorer_log_record_request import ValidateDecisionScorerLogRecordRequest
from ...models.validate_scorer_log_record_response import ValidateScorerLogRecordResponse
from ...types import Response


def _get_kwargs(*, body: ValidateDecisionScorerLogRecordRequest) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.POST,
        "return_raw_response": True,
        "path": "/scorers/decision/validate/log_record",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    headers["X-Galileo-SDK"] = get_sdk_header()
    headers["X-Galileo-Scorer-Capabilities"] = get_scorer_capabilities_header()

    _kwargs["content_headers"] = headers
    return _kwargs


def _parse_response(
    *, client: ApiClient, response: httpx.Response
) -> HTTPValidationError | ValidateScorerLogRecordResponse:
    if response.status_code == 200:
        return ValidateScorerLogRecordResponse.from_dict(response.json())

    if response.status_code == 422:
        return HTTPValidationError.from_dict(response.json())

    # Handle common HTTP errors with actionable messages
    if response.status_code == 400:
        raise BadRequestError(response.status_code, response.content)
    if response.status_code == 401:
        raise AuthenticationError(response.status_code, response.content)
    if response.status_code == 403:
        raise ForbiddenError(response.status_code, response.content)
    if response.status_code == 404:
        raise NotFoundError(response.status_code, response.content)
    if response.status_code == 409:
        raise ConflictError(response.status_code, response.content)
    if response.status_code == 429:
        raise RateLimitError(response.status_code, response.content)
    if response.status_code >= 500:
        raise ServerError(response.status_code, response.content)
    raise errors.UnexpectedStatus(response.status_code, response.content)


def _build_response(
    *, client: ApiClient, response: httpx.Response
) -> Response[HTTPValidationError | ValidateScorerLogRecordResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *, client: ApiClient, body: ValidateDecisionScorerLogRecordRequest
) -> Response[HTTPValidationError | ValidateScorerLogRecordResponse]:
    """Validate Decision Scorer Log Record.

     Test a decision evaluator on log records. The results go to a new metrics_testing run.

    The body has the LLM request's shape (ERD S6). model_name, question and answer_options are at the
    top level, in place of the prompt fields. output_type, scoreable_node_types, input_type,
    ground_truth and metadata_selection are in scorer_configuration. scoreable_node_types holds
    exactly one node type. The record source and filters are at the top level.

    Args:
        body (ValidateDecisionScorerLogRecordRequest): Test a decision evaluator on log records.
            The query selects the records.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, ValidateScorerLogRecordResponse]]
    """
    kwargs = _get_kwargs(body=body)

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(
    *, client: ApiClient, body: ValidateDecisionScorerLogRecordRequest
) -> HTTPValidationError | ValidateScorerLogRecordResponse | None:
    """Validate Decision Scorer Log Record.

     Test a decision evaluator on log records. The results go to a new metrics_testing run.

    The body has the LLM request's shape (ERD S6). model_name, question and answer_options are at the
    top level, in place of the prompt fields. output_type, scoreable_node_types, input_type,
    ground_truth and metadata_selection are in scorer_configuration. scoreable_node_types holds
    exactly one node type. The record source and filters are at the top level.

    Args:
        body (ValidateDecisionScorerLogRecordRequest): Test a decision evaluator on log records.
            The query selects the records.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, ValidateScorerLogRecordResponse]
    """
    return sync_detailed(client=client, body=body).parsed


async def asyncio_detailed(
    *, client: ApiClient, body: ValidateDecisionScorerLogRecordRequest
) -> Response[HTTPValidationError | ValidateScorerLogRecordResponse]:
    """Validate Decision Scorer Log Record.

     Test a decision evaluator on log records. The results go to a new metrics_testing run.

    The body has the LLM request's shape (ERD S6). model_name, question and answer_options are at the
    top level, in place of the prompt fields. output_type, scoreable_node_types, input_type,
    ground_truth and metadata_selection are in scorer_configuration. scoreable_node_types holds
    exactly one node type. The record source and filters are at the top level.

    Args:
        body (ValidateDecisionScorerLogRecordRequest): Test a decision evaluator on log records.
            The query selects the records.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, ValidateScorerLogRecordResponse]]
    """
    kwargs = _get_kwargs(body=body)

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *, client: ApiClient, body: ValidateDecisionScorerLogRecordRequest
) -> HTTPValidationError | ValidateScorerLogRecordResponse | None:
    """Validate Decision Scorer Log Record.

     Test a decision evaluator on log records. The results go to a new metrics_testing run.

    The body has the LLM request's shape (ERD S6). model_name, question and answer_options are at the
    top level, in place of the prompt fields. output_type, scoreable_node_types, input_type,
    ground_truth and metadata_selection are in scorer_configuration. scoreable_node_types holds
    exactly one node type. The record source and filters are at the top level.

    Args:
        body (ValidateDecisionScorerLogRecordRequest): Test a decision evaluator on log records.
            The query selects the records.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, ValidateScorerLogRecordResponse]
    """
    return (await asyncio_detailed(client=client, body=body)).parsed

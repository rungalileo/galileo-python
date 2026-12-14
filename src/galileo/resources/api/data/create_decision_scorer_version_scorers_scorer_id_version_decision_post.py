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
from ...models.base_scorer_version_response import BaseScorerVersionResponse
from ...models.create_decision_scorer_version_request import CreateDecisionScorerVersionRequest
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(scorer_id: str, *, body: CreateDecisionScorerVersionRequest) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.POST,
        "return_raw_response": True,
        "path": f"/scorers/{scorer_id}/version/decision",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    headers["X-Galileo-SDK"] = get_sdk_header()
    headers["X-Galileo-Scorer-Capabilities"] = get_scorer_capabilities_header()

    _kwargs["content_headers"] = headers
    return _kwargs


def _parse_response(*, client: ApiClient, response: httpx.Response) -> BaseScorerVersionResponse | HTTPValidationError:
    if response.status_code == 200:
        return BaseScorerVersionResponse.from_dict(response.json())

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
) -> Response[BaseScorerVersionResponse | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    scorer_id: str, *, client: ApiClient, body: CreateDecisionScorerVersionRequest
) -> Response[BaseScorerVersionResponse | HTTPValidationError]:
    """Create Decision Scorer Version.

     Create a decision evaluator version that holds its question, answer options and model.

    Args:
        scorer_id (str):
        body (CreateDecisionScorerVersionRequest): The question and model for a new decision
            scorer version.

            The inherited scoreable_node_types, output_type and input_type are optional, but each must
            match the scorer when sent. The service checks these fields, and it checks answer_options
            against the stored output_type. The service also runs check_decision_model on model_name.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[BaseScorerVersionResponse, HTTPValidationError]]
    """
    kwargs = _get_kwargs(scorer_id=scorer_id, body=body)

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(
    scorer_id: str, *, client: ApiClient, body: CreateDecisionScorerVersionRequest
) -> BaseScorerVersionResponse | HTTPValidationError | None:
    """Create Decision Scorer Version.

     Create a decision evaluator version that holds its question, answer options and model.

    Args:
        scorer_id (str):
        body (CreateDecisionScorerVersionRequest): The question and model for a new decision
            scorer version.

            The inherited scoreable_node_types, output_type and input_type are optional, but each must
            match the scorer when sent. The service checks these fields, and it checks answer_options
            against the stored output_type. The service also runs check_decision_model on model_name.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[BaseScorerVersionResponse, HTTPValidationError]
    """
    return sync_detailed(scorer_id=scorer_id, client=client, body=body).parsed


async def asyncio_detailed(
    scorer_id: str, *, client: ApiClient, body: CreateDecisionScorerVersionRequest
) -> Response[BaseScorerVersionResponse | HTTPValidationError]:
    """Create Decision Scorer Version.

     Create a decision evaluator version that holds its question, answer options and model.

    Args:
        scorer_id (str):
        body (CreateDecisionScorerVersionRequest): The question and model for a new decision
            scorer version.

            The inherited scoreable_node_types, output_type and input_type are optional, but each must
            match the scorer when sent. The service checks these fields, and it checks answer_options
            against the stored output_type. The service also runs check_decision_model on model_name.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[BaseScorerVersionResponse, HTTPValidationError]]
    """
    kwargs = _get_kwargs(scorer_id=scorer_id, body=body)

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    scorer_id: str, *, client: ApiClient, body: CreateDecisionScorerVersionRequest
) -> BaseScorerVersionResponse | HTTPValidationError | None:
    """Create Decision Scorer Version.

     Create a decision evaluator version that holds its question, answer options and model.

    Args:
        scorer_id (str):
        body (CreateDecisionScorerVersionRequest): The question and model for a new decision
            scorer version.

            The inherited scoreable_node_types, output_type and input_type are optional, but each must
            match the scorer when sent. The service checks these fields, and it checks answer_options
            against the stored output_type. The service also runs check_decision_model on model_name.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[BaseScorerVersionResponse, HTTPValidationError]
    """
    return (await asyncio_detailed(scorer_id=scorer_id, client=client, body=body)).parsed

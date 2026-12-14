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
from ...models.run_scorer_settings_response import RunScorerSettingsResponse
from ...types import Response


def _get_kwargs(project_id: str, run_id: str) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.GET,
        "return_raw_response": True,
        "path": f"/projects/{project_id}/runs/{run_id}/scorer-settings",
    }

    headers["X-Galileo-SDK"] = get_sdk_header()
    headers["X-Galileo-Scorer-Capabilities"] = get_scorer_capabilities_header()

    _kwargs["content_headers"] = headers
    return _kwargs


def _parse_response(*, client: ApiClient, response: httpx.Response) -> HTTPValidationError | RunScorerSettingsResponse:
    if response.status_code == 200:
        return RunScorerSettingsResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | RunScorerSettingsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: str, run_id: str, *, client: ApiClient
) -> Response[HTTPValidationError | RunScorerSettingsResponse]:
    """Get Settings.

     Return a run's scorer settings.

    Args:
        run_id: Run whose settings are requested, used for the not-found message.
        run_scorer_settings: Hydrated settings resolved by the route dependency.
        capabilities: Scorer types the client can decode; decision scorers are left out of the response
    otherwise.

    Returns
    -------
        The run's scorer settings.

    Raises
    ------
        HTTPException: 404 when the run has no scorer settings recorded.

    Args:
        project_id (str):
        run_id (str):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, RunScorerSettingsResponse]]
    """
    kwargs = _get_kwargs(project_id=project_id, run_id=run_id)

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(project_id: str, run_id: str, *, client: ApiClient) -> HTTPValidationError | RunScorerSettingsResponse | None:
    """Get Settings.

     Return a run's scorer settings.

    Args:
        run_id: Run whose settings are requested, used for the not-found message.
        run_scorer_settings: Hydrated settings resolved by the route dependency.
        capabilities: Scorer types the client can decode; decision scorers are left out of the response
    otherwise.

    Returns
    -------
        The run's scorer settings.

    Raises
    ------
        HTTPException: 404 when the run has no scorer settings recorded.

    Args:
        project_id (str):
        run_id (str):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, RunScorerSettingsResponse]
    """
    return sync_detailed(project_id=project_id, run_id=run_id, client=client).parsed


async def asyncio_detailed(
    project_id: str, run_id: str, *, client: ApiClient
) -> Response[HTTPValidationError | RunScorerSettingsResponse]:
    """Get Settings.

     Return a run's scorer settings.

    Args:
        run_id: Run whose settings are requested, used for the not-found message.
        run_scorer_settings: Hydrated settings resolved by the route dependency.
        capabilities: Scorer types the client can decode; decision scorers are left out of the response
    otherwise.

    Returns
    -------
        The run's scorer settings.

    Raises
    ------
        HTTPException: 404 when the run has no scorer settings recorded.

    Args:
        project_id (str):
        run_id (str):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, RunScorerSettingsResponse]]
    """
    kwargs = _get_kwargs(project_id=project_id, run_id=run_id)

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str, run_id: str, *, client: ApiClient
) -> HTTPValidationError | RunScorerSettingsResponse | None:
    """Get Settings.

     Return a run's scorer settings.

    Args:
        run_id: Run whose settings are requested, used for the not-found message.
        run_scorer_settings: Hydrated settings resolved by the route dependency.
        capabilities: Scorer types the client can decode; decision scorers are left out of the response
    otherwise.

    Returns
    -------
        The run's scorer settings.

    Raises
    ------
        HTTPException: 404 when the run has no scorer settings recorded.

    Args:
        project_id (str):
        run_id (str):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, RunScorerSettingsResponse]
    """
    return (await asyncio_detailed(project_id=project_id, run_id=run_id, client=client)).parsed

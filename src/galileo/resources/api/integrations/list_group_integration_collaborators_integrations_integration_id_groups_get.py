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
from galileo.utils.headers_data import get_sdk_header
from galileo_core.constants.request_method import RequestMethod
from galileo_core.helpers.api_client import ApiClient

from ... import errors
from ...models.http_validation_error import HTTPValidationError
from ...models.list_group_collaborators_response import ListGroupCollaboratorsResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(integration_id: str, *, starting_token: Unset | int = 0, limit: Unset | int = 100) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["starting_token"] = starting_token

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.GET,
        "return_raw_response": True,
        "path": f"/integrations/{integration_id}/groups",
        "params": params,
    }

    headers["X-Galileo-SDK"] = get_sdk_header()

    _kwargs["content_headers"] = headers
    return _kwargs


def _parse_response(
    *, client: ApiClient, response: httpx.Response
) -> HTTPValidationError | ListGroupCollaboratorsResponse:
    if response.status_code == 200:
        return ListGroupCollaboratorsResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | ListGroupCollaboratorsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    integration_id: str, *, client: ApiClient, starting_token: Unset | int = 0, limit: Unset | int = 100
) -> Response[HTTPValidationError | ListGroupCollaboratorsResponse]:
    """List Group Integration Collaborators.

     List the groups the integration has been shared with.

    Args:
        integration: Integration resolved from the URL.
        pagination: Page window to return.
        principal: Caller the collaborator permissions are evaluated for.
        ctx: Async request context supplying the read session and current user.

    Returns
    -------
        The requested page of group collaborators.

    Args:
        integration_id (str):
        starting_token (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 100.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, ListGroupCollaboratorsResponse]]
    """
    kwargs = _get_kwargs(integration_id=integration_id, starting_token=starting_token, limit=limit)

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(
    integration_id: str, *, client: ApiClient, starting_token: Unset | int = 0, limit: Unset | int = 100
) -> HTTPValidationError | ListGroupCollaboratorsResponse | None:
    """List Group Integration Collaborators.

     List the groups the integration has been shared with.

    Args:
        integration: Integration resolved from the URL.
        pagination: Page window to return.
        principal: Caller the collaborator permissions are evaluated for.
        ctx: Async request context supplying the read session and current user.

    Returns
    -------
        The requested page of group collaborators.

    Args:
        integration_id (str):
        starting_token (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 100.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, ListGroupCollaboratorsResponse]
    """
    return sync_detailed(
        integration_id=integration_id, client=client, starting_token=starting_token, limit=limit
    ).parsed


async def asyncio_detailed(
    integration_id: str, *, client: ApiClient, starting_token: Unset | int = 0, limit: Unset | int = 100
) -> Response[HTTPValidationError | ListGroupCollaboratorsResponse]:
    """List Group Integration Collaborators.

     List the groups the integration has been shared with.

    Args:
        integration: Integration resolved from the URL.
        pagination: Page window to return.
        principal: Caller the collaborator permissions are evaluated for.
        ctx: Async request context supplying the read session and current user.

    Returns
    -------
        The requested page of group collaborators.

    Args:
        integration_id (str):
        starting_token (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 100.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, ListGroupCollaboratorsResponse]]
    """
    kwargs = _get_kwargs(integration_id=integration_id, starting_token=starting_token, limit=limit)

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    integration_id: str, *, client: ApiClient, starting_token: Unset | int = 0, limit: Unset | int = 100
) -> HTTPValidationError | ListGroupCollaboratorsResponse | None:
    """List Group Integration Collaborators.

     List the groups the integration has been shared with.

    Args:
        integration: Integration resolved from the URL.
        pagination: Page window to return.
        principal: Caller the collaborator permissions are evaluated for.
        ctx: Async request context supplying the read session and current user.

    Returns
    -------
        The requested page of group collaborators.

    Args:
        integration_id (str):
        starting_token (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 100.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, ListGroupCollaboratorsResponse]
    """
    return (
        await asyncio_detailed(integration_id=integration_id, client=client, starting_token=starting_token, limit=limit)
    ).parsed

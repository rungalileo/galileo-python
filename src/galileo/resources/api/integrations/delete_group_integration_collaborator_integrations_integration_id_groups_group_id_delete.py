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
from ...types import Response


def _get_kwargs(integration_id: str, group_id: str) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.DELETE,
        "return_raw_response": True,
        "path": f"/integrations/{integration_id}/groups/{group_id}",
    }

    headers["X-Galileo-SDK"] = get_sdk_header()

    _kwargs["content_headers"] = headers
    return _kwargs


def _parse_response(*, client: ApiClient, response: httpx.Response) -> Any | HTTPValidationError:
    if response.status_code == 200:
        return response.json()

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


def _build_response(*, client: ApiClient, response: httpx.Response) -> Response[Any | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(integration_id: str, group_id: str, *, client: ApiClient) -> Response[Any | HTTPValidationError]:
    """Delete Group Integration Collaborator.

     Remove a group's access to an integration.

    Args:
        integration: Integration resolved from the URL, which names it for the audit log.
        group_integration: Existing share resolved from the URL.
        ctx: Async request context supplying the current user.

    Returns
    -------
        A confirmation message naming the group and integration.

    Args:
        integration_id (str):
        group_id (str):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[Any, HTTPValidationError]]
    """
    kwargs = _get_kwargs(integration_id=integration_id, group_id=group_id)

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(integration_id: str, group_id: str, *, client: ApiClient) -> Any | HTTPValidationError | None:
    """Delete Group Integration Collaborator.

     Remove a group's access to an integration.

    Args:
        integration: Integration resolved from the URL, which names it for the audit log.
        group_integration: Existing share resolved from the URL.
        ctx: Async request context supplying the current user.

    Returns
    -------
        A confirmation message naming the group and integration.

    Args:
        integration_id (str):
        group_id (str):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[Any, HTTPValidationError]
    """
    return sync_detailed(integration_id=integration_id, group_id=group_id, client=client).parsed


async def asyncio_detailed(
    integration_id: str, group_id: str, *, client: ApiClient
) -> Response[Any | HTTPValidationError]:
    """Delete Group Integration Collaborator.

     Remove a group's access to an integration.

    Args:
        integration: Integration resolved from the URL, which names it for the audit log.
        group_integration: Existing share resolved from the URL.
        ctx: Async request context supplying the current user.

    Returns
    -------
        A confirmation message naming the group and integration.

    Args:
        integration_id (str):
        group_id (str):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[Any, HTTPValidationError]]
    """
    kwargs = _get_kwargs(integration_id=integration_id, group_id=group_id)

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(integration_id: str, group_id: str, *, client: ApiClient) -> Any | HTTPValidationError | None:
    """Delete Group Integration Collaborator.

     Remove a group's access to an integration.

    Args:
        integration: Integration resolved from the URL, which names it for the audit log.
        group_integration: Existing share resolved from the URL.
        ctx: Async request context supplying the current user.

    Returns
    -------
        A confirmation message naming the group and integration.

    Args:
        integration_id (str):
        group_id (str):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[Any, HTTPValidationError]
    """
    return (await asyncio_detailed(integration_id=integration_id, group_id=group_id, client=client)).parsed

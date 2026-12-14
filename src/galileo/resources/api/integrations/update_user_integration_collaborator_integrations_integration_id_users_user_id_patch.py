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
from ...models.collaborator_update import CollaboratorUpdate
from ...models.http_validation_error import HTTPValidationError
from ...models.user_collaborator import UserCollaborator
from ...types import Response


def _get_kwargs(integration_id: str, user_id: str, *, body: CollaboratorUpdate) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.PATCH,
        "return_raw_response": True,
        "path": f"/integrations/{integration_id}/users/{user_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    headers["X-Galileo-SDK"] = get_sdk_header()

    _kwargs["content_headers"] = headers
    return _kwargs


def _parse_response(*, client: ApiClient, response: httpx.Response) -> HTTPValidationError | UserCollaborator:
    if response.status_code == 200:
        return UserCollaborator.from_dict(response.json())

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


def _build_response(*, client: ApiClient, response: httpx.Response) -> Response[HTTPValidationError | UserCollaborator]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    integration_id: str, user_id: str, *, client: ApiClient, body: CollaboratorUpdate
) -> Response[HTTPValidationError | UserCollaborator]:
    """Update User Integration Collaborator.

     Change a user's role on a shared integration.

    Args:
        collaborator_update: New role, which must be viewer.
        integration: Integration resolved from the URL.
        user_integration: Existing share resolved from the URL.
        principal: Caller the collaborator permissions are evaluated for.
        ctx: Async request context supplying the read session and current user.

    Returns
    -------
        The updated collaborator.

    Raises
    ------
        HTTPException: 422 when the requested role is not viewer.

    Args:
        integration_id (str):
        user_id (str):
        body (CollaboratorUpdate):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, UserCollaborator]]
    """
    kwargs = _get_kwargs(integration_id=integration_id, user_id=user_id, body=body)

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(
    integration_id: str, user_id: str, *, client: ApiClient, body: CollaboratorUpdate
) -> HTTPValidationError | UserCollaborator | None:
    """Update User Integration Collaborator.

     Change a user's role on a shared integration.

    Args:
        collaborator_update: New role, which must be viewer.
        integration: Integration resolved from the URL.
        user_integration: Existing share resolved from the URL.
        principal: Caller the collaborator permissions are evaluated for.
        ctx: Async request context supplying the read session and current user.

    Returns
    -------
        The updated collaborator.

    Raises
    ------
        HTTPException: 422 when the requested role is not viewer.

    Args:
        integration_id (str):
        user_id (str):
        body (CollaboratorUpdate):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, UserCollaborator]
    """
    return sync_detailed(integration_id=integration_id, user_id=user_id, client=client, body=body).parsed


async def asyncio_detailed(
    integration_id: str, user_id: str, *, client: ApiClient, body: CollaboratorUpdate
) -> Response[HTTPValidationError | UserCollaborator]:
    """Update User Integration Collaborator.

     Change a user's role on a shared integration.

    Args:
        collaborator_update: New role, which must be viewer.
        integration: Integration resolved from the URL.
        user_integration: Existing share resolved from the URL.
        principal: Caller the collaborator permissions are evaluated for.
        ctx: Async request context supplying the read session and current user.

    Returns
    -------
        The updated collaborator.

    Raises
    ------
        HTTPException: 422 when the requested role is not viewer.

    Args:
        integration_id (str):
        user_id (str):
        body (CollaboratorUpdate):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, UserCollaborator]]
    """
    kwargs = _get_kwargs(integration_id=integration_id, user_id=user_id, body=body)

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    integration_id: str, user_id: str, *, client: ApiClient, body: CollaboratorUpdate
) -> HTTPValidationError | UserCollaborator | None:
    """Update User Integration Collaborator.

     Change a user's role on a shared integration.

    Args:
        collaborator_update: New role, which must be viewer.
        integration: Integration resolved from the URL.
        user_integration: Existing share resolved from the URL.
        principal: Caller the collaborator permissions are evaluated for.
        ctx: Async request context supplying the read session and current user.

    Returns
    -------
        The updated collaborator.

    Raises
    ------
        HTTPException: 422 when the requested role is not viewer.

    Args:
        integration_id (str):
        user_id (str):
        body (CollaboratorUpdate):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, UserCollaborator]
    """
    return (await asyncio_detailed(integration_id=integration_id, user_id=user_id, client=client, body=body)).parsed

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
from galileo.utils.headers_data import get_integration_capabilities_header, get_sdk_header
from galileo_core.constants.request_method import RequestMethod
from galileo_core.helpers.api_client import ApiClient

from ... import errors
from ...models.available_integrations import AvailableIntegrations
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs() -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.GET,
        "return_raw_response": True,
        "path": "/integrations/available",
    }

    headers["X-Galileo-SDK"] = get_sdk_header()
    headers["X-Galileo-Integration-Capabilities"] = get_integration_capabilities_header()

    _kwargs["content_headers"] = headers
    return _kwargs


def _parse_response(*, client: ApiClient, response: httpx.Response) -> AvailableIntegrations | HTTPValidationError:
    if response.status_code == 200:
        return AvailableIntegrations.from_dict(response.json())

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
) -> Response[AvailableIntegrations | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(*, client: ApiClient) -> Response[AvailableIntegrations | HTTPValidationError]:
    """List Available Integrations.

     List the integration providers that can be created in Galileo.

    Returns
    -------
        Every supported LLM provider name, plus the decision-only providers the client can decode.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[AvailableIntegrations, HTTPValidationError]]
    """
    kwargs = _get_kwargs()

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(*, client: ApiClient) -> AvailableIntegrations | HTTPValidationError | None:
    """List Available Integrations.

     List the integration providers that can be created in Galileo.

    Returns
    -------
        Every supported LLM provider name, plus the decision-only providers the client can decode.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[AvailableIntegrations, HTTPValidationError]
    """
    return sync_detailed(client=client).parsed


async def asyncio_detailed(*, client: ApiClient) -> Response[AvailableIntegrations | HTTPValidationError]:
    """List Available Integrations.

     List the integration providers that can be created in Galileo.

    Returns
    -------
        Every supported LLM provider name, plus the decision-only providers the client can decode.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[AvailableIntegrations, HTTPValidationError]]
    """
    kwargs = _get_kwargs()

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(*, client: ApiClient) -> AvailableIntegrations | HTTPValidationError | None:
    """List Available Integrations.

     List the integration providers that can be created in Galileo.

    Returns
    -------
        Every supported LLM provider name, plus the decision-only providers the client can decode.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[AvailableIntegrations, HTTPValidationError]
    """
    return (await asyncio_detailed(client=client)).parsed

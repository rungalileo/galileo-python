from http import HTTPStatus
from typing import Any, cast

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
from ...types import UNSET, Response, Unset


def _get_kwargs(*, catalog: None | Unset | str = UNSET) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_catalog: None | Unset | str
    json_catalog = UNSET if isinstance(catalog, Unset) else catalog
    params["catalog"] = json_catalog

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.GET,
        "return_raw_response": True,
        "path": "/integrations/databricks/databases",
        "params": params,
    }

    headers["X-Galileo-SDK"] = get_sdk_header()

    _kwargs["content_headers"] = headers
    return _kwargs


def _parse_response(*, client: ApiClient, response: httpx.Response) -> HTTPValidationError | list[str]:
    if response.status_code == 200:
        return cast(list[str], response.json())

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


def _build_response(*, client: ApiClient, response: httpx.Response) -> Response[HTTPValidationError | list[str]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *, client: ApiClient, catalog: None | Unset | str = UNSET
) -> Response[HTTPValidationError | list[str]]:
    """Get Databases For Cluster.

     List the databases in a catalog of the caller's Databricks integration.

    Args:
        catalog: Catalog to list, defaulting to the integration's configured catalog.
        databricks: Databricks service resolved from the URL, credentials already validated.

    Returns
    -------
        The database names.

    Args:
        catalog (Union[None, Unset, str]):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, list[str]]]
    """
    kwargs = _get_kwargs(catalog=catalog)

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(*, client: ApiClient, catalog: None | Unset | str = UNSET) -> HTTPValidationError | list[str] | None:
    """Get Databases For Cluster.

     List the databases in a catalog of the caller's Databricks integration.

    Args:
        catalog: Catalog to list, defaulting to the integration's configured catalog.
        databricks: Databricks service resolved from the URL, credentials already validated.

    Returns
    -------
        The database names.

    Args:
        catalog (Union[None, Unset, str]):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, list[str]]
    """
    return sync_detailed(client=client, catalog=catalog).parsed


async def asyncio_detailed(
    *, client: ApiClient, catalog: None | Unset | str = UNSET
) -> Response[HTTPValidationError | list[str]]:
    """Get Databases For Cluster.

     List the databases in a catalog of the caller's Databricks integration.

    Args:
        catalog: Catalog to list, defaulting to the integration's configured catalog.
        databricks: Databricks service resolved from the URL, credentials already validated.

    Returns
    -------
        The database names.

    Args:
        catalog (Union[None, Unset, str]):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, list[str]]]
    """
    kwargs = _get_kwargs(catalog=catalog)

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(*, client: ApiClient, catalog: None | Unset | str = UNSET) -> HTTPValidationError | list[str] | None:
    """Get Databases For Cluster.

     List the databases in a catalog of the caller's Databricks integration.

    Args:
        catalog: Catalog to list, defaulting to the integration's configured catalog.
        databricks: Databricks service resolved from the URL, credentials already validated.

    Returns
    -------
        The database names.

    Args:
        catalog (Union[None, Unset, str]):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, list[str]]
    """
    return (await asyncio_detailed(client=client, catalog=catalog)).parsed

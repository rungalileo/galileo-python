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
from ...types import UNSET, Response, Unset


def _get_kwargs(
    project_id: str,
    session_id: str,
    *,
    include_presigned_urls: Unset | bool = False,
    access_view_id: None | Unset | str = UNSET,
    include_redacted_io: Unset | bool = True,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["include_presigned_urls"] = include_presigned_urls

    json_access_view_id: None | Unset | str
    json_access_view_id = UNSET if isinstance(access_view_id, Unset) else access_view_id
    params["access_view_id"] = json_access_view_id

    params["include_redacted_io"] = include_redacted_io

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.GET,
        "return_raw_response": True,
        "path": f"/projects/{project_id}/sessions/{session_id}",
        "params": params,
    }

    headers["X-Galileo-SDK"] = get_sdk_header()

    _kwargs["content_headers"] = headers
    return _kwargs


def _parse_response(*, client: ApiClient, response: httpx.Response) -> HTTPValidationError:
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


def _build_response(*, client: ApiClient, response: httpx.Response) -> Response[HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: str,
    session_id: str,
    *,
    client: ApiClient,
    include_presigned_urls: Unset | bool = False,
    access_view_id: None | Unset | str = UNSET,
    include_redacted_io: Unset | bool = True,
) -> Response[HTTPValidationError]:
    """Get Session.

    Args:
        project_id (str):
        session_id (str):
        include_presigned_urls (Union[Unset, bool]):  Default: False.
        access_view_id (Union[None, Unset, str]):
        include_redacted_io (Union[Unset, bool]): If False, omit the `redacted_input` and
            `redacted_output` fields from the response. When redaction is active these hold the same
            text already returned in `input`/`output`, so clients that do not read them can halve the
            payload. This does not change whether redaction is applied. Default: True.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[HTTPValidationError]
    """
    kwargs = _get_kwargs(
        project_id=project_id,
        session_id=session_id,
        include_presigned_urls=include_presigned_urls,
        access_view_id=access_view_id,
        include_redacted_io=include_redacted_io,
    )

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(
    project_id: str,
    session_id: str,
    *,
    client: ApiClient,
    include_presigned_urls: Unset | bool = False,
    access_view_id: None | Unset | str = UNSET,
    include_redacted_io: Unset | bool = True,
) -> HTTPValidationError | None:
    """Get Session.

    Args:
        project_id (str):
        session_id (str):
        include_presigned_urls (Union[Unset, bool]):  Default: False.
        access_view_id (Union[None, Unset, str]):
        include_redacted_io (Union[Unset, bool]): If False, omit the `redacted_input` and
            `redacted_output` fields from the response. When redaction is active these hold the same
            text already returned in `input`/`output`, so clients that do not read them can halve the
            payload. This does not change whether redaction is applied. Default: True.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        HTTPValidationError
    """
    return sync_detailed(
        project_id=project_id,
        session_id=session_id,
        client=client,
        include_presigned_urls=include_presigned_urls,
        access_view_id=access_view_id,
        include_redacted_io=include_redacted_io,
    ).parsed


async def asyncio_detailed(
    project_id: str,
    session_id: str,
    *,
    client: ApiClient,
    include_presigned_urls: Unset | bool = False,
    access_view_id: None | Unset | str = UNSET,
    include_redacted_io: Unset | bool = True,
) -> Response[HTTPValidationError]:
    """Get Session.

    Args:
        project_id (str):
        session_id (str):
        include_presigned_urls (Union[Unset, bool]):  Default: False.
        access_view_id (Union[None, Unset, str]):
        include_redacted_io (Union[Unset, bool]): If False, omit the `redacted_input` and
            `redacted_output` fields from the response. When redaction is active these hold the same
            text already returned in `input`/`output`, so clients that do not read them can halve the
            payload. This does not change whether redaction is applied. Default: True.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[HTTPValidationError]
    """
    kwargs = _get_kwargs(
        project_id=project_id,
        session_id=session_id,
        include_presigned_urls=include_presigned_urls,
        access_view_id=access_view_id,
        include_redacted_io=include_redacted_io,
    )

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str,
    session_id: str,
    *,
    client: ApiClient,
    include_presigned_urls: Unset | bool = False,
    access_view_id: None | Unset | str = UNSET,
    include_redacted_io: Unset | bool = True,
) -> HTTPValidationError | None:
    """Get Session.

    Args:
        project_id (str):
        session_id (str):
        include_presigned_urls (Union[Unset, bool]):  Default: False.
        access_view_id (Union[None, Unset, str]):
        include_redacted_io (Union[Unset, bool]): If False, omit the `redacted_input` and
            `redacted_output` fields from the response. When redaction is active these hold the same
            text already returned in `input`/`output`, so clients that do not read them can halve the
            payload. This does not change whether redaction is applied. Default: True.

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        HTTPValidationError
    """
    return (
        await asyncio_detailed(
            project_id=project_id,
            session_id=session_id,
            client=client,
            include_presigned_urls=include_presigned_urls,
            access_view_id=access_view_id,
            include_redacted_io=include_redacted_io,
        )
    ).parsed

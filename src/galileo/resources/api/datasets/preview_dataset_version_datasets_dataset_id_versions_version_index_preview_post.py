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
from ...models.luna_dataset_preview import LunaDatasetPreview
from ...models.luna_dataset_preview_error_response import LunaDatasetPreviewErrorResponse
from ...models.luna_dataset_preview_request import LunaDatasetPreviewRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dataset_id: str,
    version_index: int,
    *,
    body: LunaDatasetPreviewRequest,
    limit: Unset | int = 10,
    cursor: None | Unset | str = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["limit"] = limit

    json_cursor: None | Unset | str
    json_cursor = UNSET if isinstance(cursor, Unset) else cursor
    params["cursor"] = json_cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.POST,
        "return_raw_response": True,
        "path": f"/datasets/{dataset_id}/versions/{version_index}/preview",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    headers["X-Galileo-SDK"] = get_sdk_header()

    _kwargs["content_headers"] = headers
    return _kwargs


def _parse_response(
    *, client: ApiClient, response: httpx.Response
) -> LunaDatasetPreview | LunaDatasetPreviewErrorResponse:
    if response.status_code == 200:
        return LunaDatasetPreview.from_dict(response.json())

    if response.status_code == 404:
        return LunaDatasetPreviewErrorResponse.from_dict(response.json())

    if response.status_code == 412:
        return LunaDatasetPreviewErrorResponse.from_dict(response.json())

    if response.status_code == 422:
        return LunaDatasetPreviewErrorResponse.from_dict(response.json())

    if response.status_code == 428:
        return LunaDatasetPreviewErrorResponse.from_dict(response.json())

    if response.status_code == 503:
        return LunaDatasetPreviewErrorResponse.from_dict(response.json())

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
) -> Response[LunaDatasetPreview | LunaDatasetPreviewErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dataset_id: str,
    version_index: int,
    *,
    client: ApiClient,
    body: LunaDatasetPreviewRequest,
    limit: Unset | int = 10,
    cursor: None | Unset | str = UNSET,
) -> Response[LunaDatasetPreview | LunaDatasetPreviewErrorResponse]:
    """Preview Dataset Version.

    Args:
        dataset_id (str):
        version_index (int):
        limit (Union[Unset, int]):  Default: 10.
        cursor (Union[None, Unset, str]):
        body (LunaDatasetPreviewRequest):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[LunaDatasetPreview, LunaDatasetPreviewErrorResponse]]
    """
    kwargs = _get_kwargs(dataset_id=dataset_id, version_index=version_index, body=body, limit=limit, cursor=cursor)

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(
    dataset_id: str,
    version_index: int,
    *,
    client: ApiClient,
    body: LunaDatasetPreviewRequest,
    limit: Unset | int = 10,
    cursor: None | Unset | str = UNSET,
) -> LunaDatasetPreview | LunaDatasetPreviewErrorResponse | None:
    """Preview Dataset Version.

    Args:
        dataset_id (str):
        version_index (int):
        limit (Union[Unset, int]):  Default: 10.
        cursor (Union[None, Unset, str]):
        body (LunaDatasetPreviewRequest):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[LunaDatasetPreview, LunaDatasetPreviewErrorResponse]
    """
    return sync_detailed(
        dataset_id=dataset_id, version_index=version_index, client=client, body=body, limit=limit, cursor=cursor
    ).parsed


async def asyncio_detailed(
    dataset_id: str,
    version_index: int,
    *,
    client: ApiClient,
    body: LunaDatasetPreviewRequest,
    limit: Unset | int = 10,
    cursor: None | Unset | str = UNSET,
) -> Response[LunaDatasetPreview | LunaDatasetPreviewErrorResponse]:
    """Preview Dataset Version.

    Args:
        dataset_id (str):
        version_index (int):
        limit (Union[Unset, int]):  Default: 10.
        cursor (Union[None, Unset, str]):
        body (LunaDatasetPreviewRequest):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[LunaDatasetPreview, LunaDatasetPreviewErrorResponse]]
    """
    kwargs = _get_kwargs(dataset_id=dataset_id, version_index=version_index, body=body, limit=limit, cursor=cursor)

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dataset_id: str,
    version_index: int,
    *,
    client: ApiClient,
    body: LunaDatasetPreviewRequest,
    limit: Unset | int = 10,
    cursor: None | Unset | str = UNSET,
) -> LunaDatasetPreview | LunaDatasetPreviewErrorResponse | None:
    """Preview Dataset Version.

    Args:
        dataset_id (str):
        version_index (int):
        limit (Union[Unset, int]):  Default: 10.
        cursor (Union[None, Unset, str]):
        body (LunaDatasetPreviewRequest):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[LunaDatasetPreview, LunaDatasetPreviewErrorResponse]
    """
    return (
        await asyncio_detailed(
            dataset_id=dataset_id, version_index=version_index, client=client, body=body, limit=limit, cursor=cursor
        )
    ).parsed

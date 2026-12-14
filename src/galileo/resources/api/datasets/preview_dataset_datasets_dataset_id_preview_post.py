from http import HTTPStatus
from typing import Any, Union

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
from ...models.dataset_content import DatasetContent
from ...models.luna_dataset_preview import LunaDatasetPreview
from ...models.luna_dataset_preview_error_response import LunaDatasetPreviewErrorResponse
from ...models.luna_dataset_preview_request import LunaDatasetPreviewRequest
from ...models.preview_dataset_request import PreviewDatasetRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dataset_id: str,
    *,
    body: Union["LunaDatasetPreviewRequest", "PreviewDatasetRequest"],
    cursor: None | Unset | str = UNSET,
    limit: None | Unset | int = UNSET,
    starting_token: Unset | int = 0,
    if_match: None | Unset | str = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    params: dict[str, Any] = {}

    json_cursor: None | Unset | str
    json_cursor = UNSET if isinstance(cursor, Unset) else cursor
    params["cursor"] = json_cursor

    json_limit: None | Unset | int
    json_limit = UNSET if isinstance(limit, Unset) else limit
    params["limit"] = json_limit

    params["starting_token"] = starting_token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.POST,
        "return_raw_response": True,
        "path": f"/datasets/{dataset_id}/preview",
        "params": params,
    }

    _kwargs["json"]: dict[str, Any]
    if isinstance(body, PreviewDatasetRequest):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    headers["X-Galileo-SDK"] = get_sdk_header()

    _kwargs["content_headers"] = headers
    return _kwargs


def _parse_response(
    *, client: ApiClient, response: httpx.Response
) -> LunaDatasetPreviewErrorResponse | Union["DatasetContent", "LunaDatasetPreview"]:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> Union["DatasetContent", "LunaDatasetPreview"]:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return DatasetContent.from_dict(data)

            except:  # noqa: E722
                pass
            if not isinstance(data, dict):
                raise TypeError()
            return LunaDatasetPreview.from_dict(data)

        return _parse_response_200(response.json())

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
) -> Response[LunaDatasetPreviewErrorResponse | Union["DatasetContent", "LunaDatasetPreview"]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dataset_id: str,
    *,
    client: ApiClient,
    body: Union["LunaDatasetPreviewRequest", "PreviewDatasetRequest"],
    cursor: None | Unset | str = UNSET,
    limit: None | Unset | int = UNSET,
    starting_token: Unset | int = 0,
    if_match: None | Unset | str = UNSET,
) -> Response[LunaDatasetPreviewErrorResponse | Union["DatasetContent", "LunaDatasetPreview"]]:
    """Preview Dataset.

    Args:
        dataset_id (str):
        cursor (Union[None, Unset, str]):
        limit (Union[None, Unset, int]): Defaults to 10 for semantic mappings and 100 for legacy
            column_mapping.
        starting_token (Union[Unset, int]):  Default: 0.
        if_match (Union[None, Unset, str]):
        body (Union['LunaDatasetPreviewRequest', 'PreviewDatasetRequest']):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[LunaDatasetPreviewErrorResponse, Union['DatasetContent', 'LunaDatasetPreview']]]
    """
    kwargs = _get_kwargs(
        dataset_id=dataset_id, body=body, cursor=cursor, limit=limit, starting_token=starting_token, if_match=if_match
    )

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(
    dataset_id: str,
    *,
    client: ApiClient,
    body: Union["LunaDatasetPreviewRequest", "PreviewDatasetRequest"],
    cursor: None | Unset | str = UNSET,
    limit: None | Unset | int = UNSET,
    starting_token: Unset | int = 0,
    if_match: None | Unset | str = UNSET,
) -> LunaDatasetPreviewErrorResponse | Union["DatasetContent", "LunaDatasetPreview"] | None:
    """Preview Dataset.

    Args:
        dataset_id (str):
        cursor (Union[None, Unset, str]):
        limit (Union[None, Unset, int]): Defaults to 10 for semantic mappings and 100 for legacy
            column_mapping.
        starting_token (Union[Unset, int]):  Default: 0.
        if_match (Union[None, Unset, str]):
        body (Union['LunaDatasetPreviewRequest', 'PreviewDatasetRequest']):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[LunaDatasetPreviewErrorResponse, Union['DatasetContent', 'LunaDatasetPreview']]
    """
    return sync_detailed(
        dataset_id=dataset_id,
        client=client,
        body=body,
        cursor=cursor,
        limit=limit,
        starting_token=starting_token,
        if_match=if_match,
    ).parsed


async def asyncio_detailed(
    dataset_id: str,
    *,
    client: ApiClient,
    body: Union["LunaDatasetPreviewRequest", "PreviewDatasetRequest"],
    cursor: None | Unset | str = UNSET,
    limit: None | Unset | int = UNSET,
    starting_token: Unset | int = 0,
    if_match: None | Unset | str = UNSET,
) -> Response[LunaDatasetPreviewErrorResponse | Union["DatasetContent", "LunaDatasetPreview"]]:
    """Preview Dataset.

    Args:
        dataset_id (str):
        cursor (Union[None, Unset, str]):
        limit (Union[None, Unset, int]): Defaults to 10 for semantic mappings and 100 for legacy
            column_mapping.
        starting_token (Union[Unset, int]):  Default: 0.
        if_match (Union[None, Unset, str]):
        body (Union['LunaDatasetPreviewRequest', 'PreviewDatasetRequest']):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[LunaDatasetPreviewErrorResponse, Union['DatasetContent', 'LunaDatasetPreview']]]
    """
    kwargs = _get_kwargs(
        dataset_id=dataset_id, body=body, cursor=cursor, limit=limit, starting_token=starting_token, if_match=if_match
    )

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dataset_id: str,
    *,
    client: ApiClient,
    body: Union["LunaDatasetPreviewRequest", "PreviewDatasetRequest"],
    cursor: None | Unset | str = UNSET,
    limit: None | Unset | int = UNSET,
    starting_token: Unset | int = 0,
    if_match: None | Unset | str = UNSET,
) -> LunaDatasetPreviewErrorResponse | Union["DatasetContent", "LunaDatasetPreview"] | None:
    """Preview Dataset.

    Args:
        dataset_id (str):
        cursor (Union[None, Unset, str]):
        limit (Union[None, Unset, int]): Defaults to 10 for semantic mappings and 100 for legacy
            column_mapping.
        starting_token (Union[Unset, int]):  Default: 0.
        if_match (Union[None, Unset, str]):
        body (Union['LunaDatasetPreviewRequest', 'PreviewDatasetRequest']):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[LunaDatasetPreviewErrorResponse, Union['DatasetContent', 'LunaDatasetPreview']]
    """
    return (
        await asyncio_detailed(
            dataset_id=dataset_id,
            client=client,
            body=body,
            cursor=cursor,
            limit=limit,
            starting_token=starting_token,
            if_match=if_match,
        )
    ).parsed

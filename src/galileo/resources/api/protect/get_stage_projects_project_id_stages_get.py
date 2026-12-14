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
from ...models.stage_db import StageDB
from ...types import UNSET, Response, Unset


def _get_kwargs(
    project_id: str, *, stage_name: None | Unset | str = UNSET, stage_id: None | Unset | str = UNSET
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_stage_name: None | Unset | str
    json_stage_name = UNSET if isinstance(stage_name, Unset) else stage_name
    params["stage_name"] = json_stage_name

    json_stage_id: None | Unset | str
    json_stage_id = UNSET if isinstance(stage_id, Unset) else stage_id
    params["stage_id"] = json_stage_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.GET,
        "return_raw_response": True,
        "path": f"/projects/{project_id}/stages",
        "params": params,
    }

    headers["X-Galileo-SDK"] = get_sdk_header()

    _kwargs["content_headers"] = headers
    return _kwargs


def _parse_response(*, client: ApiClient, response: httpx.Response) -> HTTPValidationError | StageDB:
    if response.status_code == 200:
        return StageDB.from_dict(response.json())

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


def _build_response(*, client: ApiClient, response: httpx.Response) -> Response[HTTPValidationError | StageDB]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: str, *, client: ApiClient, stage_name: None | Unset | str = UNSET, stage_id: None | Unset | str = UNSET
) -> Response[HTTPValidationError | StageDB]:
    """Get Stage.

     Get a stage by ID or by (project ID and name).

    Args:
        project_id: Project the stage belongs to, resolved from the URL.
        stage_name: Stage name to look up (used with project_id when stage_id is omitted).
        stage_id: Stage ID to look up directly.
        ctx: Async request context.

    Returns
    -------
        The matching stage.

    Raises
    ------
        HTTPException: 422 if neither stage_id nor stage_name is provided.
        GalileoServerException: 404 if the stage exists but belongs to a different project.

    Args:
        project_id (str):
        stage_name (Union[None, Unset, str]):
        stage_id (Union[None, Unset, str]):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, StageDB]]
    """
    kwargs = _get_kwargs(project_id=project_id, stage_name=stage_name, stage_id=stage_id)

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(
    project_id: str, *, client: ApiClient, stage_name: None | Unset | str = UNSET, stage_id: None | Unset | str = UNSET
) -> HTTPValidationError | StageDB | None:
    """Get Stage.

     Get a stage by ID or by (project ID and name).

    Args:
        project_id: Project the stage belongs to, resolved from the URL.
        stage_name: Stage name to look up (used with project_id when stage_id is omitted).
        stage_id: Stage ID to look up directly.
        ctx: Async request context.

    Returns
    -------
        The matching stage.

    Raises
    ------
        HTTPException: 422 if neither stage_id nor stage_name is provided.
        GalileoServerException: 404 if the stage exists but belongs to a different project.

    Args:
        project_id (str):
        stage_name (Union[None, Unset, str]):
        stage_id (Union[None, Unset, str]):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, StageDB]
    """
    return sync_detailed(project_id=project_id, client=client, stage_name=stage_name, stage_id=stage_id).parsed


async def asyncio_detailed(
    project_id: str, *, client: ApiClient, stage_name: None | Unset | str = UNSET, stage_id: None | Unset | str = UNSET
) -> Response[HTTPValidationError | StageDB]:
    """Get Stage.

     Get a stage by ID or by (project ID and name).

    Args:
        project_id: Project the stage belongs to, resolved from the URL.
        stage_name: Stage name to look up (used with project_id when stage_id is omitted).
        stage_id: Stage ID to look up directly.
        ctx: Async request context.

    Returns
    -------
        The matching stage.

    Raises
    ------
        HTTPException: 422 if neither stage_id nor stage_name is provided.
        GalileoServerException: 404 if the stage exists but belongs to a different project.

    Args:
        project_id (str):
        stage_name (Union[None, Unset, str]):
        stage_id (Union[None, Unset, str]):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, StageDB]]
    """
    kwargs = _get_kwargs(project_id=project_id, stage_name=stage_name, stage_id=stage_id)

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str, *, client: ApiClient, stage_name: None | Unset | str = UNSET, stage_id: None | Unset | str = UNSET
) -> HTTPValidationError | StageDB | None:
    """Get Stage.

     Get a stage by ID or by (project ID and name).

    Args:
        project_id: Project the stage belongs to, resolved from the URL.
        stage_name: Stage name to look up (used with project_id when stage_id is omitted).
        stage_id: Stage ID to look up directly.
        ctx: Async request context.

    Returns
    -------
        The matching stage.

    Raises
    ------
        HTTPException: 422 if neither stage_id nor stage_name is provided.
        GalileoServerException: 404 if the stage exists but belongs to a different project.

    Args:
        project_id (str):
        stage_name (Union[None, Unset, str]):
        stage_id (Union[None, Unset, str]):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, StageDB]
    """
    return (
        await asyncio_detailed(project_id=project_id, client=client, stage_name=stage_name, stage_id=stage_id)
    ).parsed

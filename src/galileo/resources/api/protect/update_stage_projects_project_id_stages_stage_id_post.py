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
from ...models.rulesets_mixin import RulesetsMixin
from ...models.stage_db import StageDB
from ...types import Response


def _get_kwargs(project_id: str, stage_id: str, *, body: RulesetsMixin) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.POST,
        "return_raw_response": True,
        "path": f"/projects/{project_id}/stages/{stage_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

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
    project_id: str, stage_id: str, *, client: ApiClient, body: RulesetsMixin
) -> Response[HTTPValidationError | StageDB]:
    """Update Stage.

     Create a new centralized-ruleset version for a central stage and set it as current.

    Args:
        project_id: Project the stage belongs to, resolved from the URL.
        stage_id: Stage to update.
        stage_version_rulesets: The new rulesets for the version.
        ctx: Async request context.

    Returns
    -------
        The updated stage, defaulted to the new version.

    Raises
    ------
        GalileoServerException: 404 if the stage belongs to a different project.
        HTTPException: 422 if the stage isn't a central stage.

    Args:
        project_id (str):
        stage_id (str):
        body (RulesetsMixin):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, StageDB]]
    """
    kwargs = _get_kwargs(project_id=project_id, stage_id=stage_id, body=body)

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(
    project_id: str, stage_id: str, *, client: ApiClient, body: RulesetsMixin
) -> HTTPValidationError | StageDB | None:
    """Update Stage.

     Create a new centralized-ruleset version for a central stage and set it as current.

    Args:
        project_id: Project the stage belongs to, resolved from the URL.
        stage_id: Stage to update.
        stage_version_rulesets: The new rulesets for the version.
        ctx: Async request context.

    Returns
    -------
        The updated stage, defaulted to the new version.

    Raises
    ------
        GalileoServerException: 404 if the stage belongs to a different project.
        HTTPException: 422 if the stage isn't a central stage.

    Args:
        project_id (str):
        stage_id (str):
        body (RulesetsMixin):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, StageDB]
    """
    return sync_detailed(project_id=project_id, stage_id=stage_id, client=client, body=body).parsed


async def asyncio_detailed(
    project_id: str, stage_id: str, *, client: ApiClient, body: RulesetsMixin
) -> Response[HTTPValidationError | StageDB]:
    """Update Stage.

     Create a new centralized-ruleset version for a central stage and set it as current.

    Args:
        project_id: Project the stage belongs to, resolved from the URL.
        stage_id: Stage to update.
        stage_version_rulesets: The new rulesets for the version.
        ctx: Async request context.

    Returns
    -------
        The updated stage, defaulted to the new version.

    Raises
    ------
        GalileoServerException: 404 if the stage belongs to a different project.
        HTTPException: 422 if the stage isn't a central stage.

    Args:
        project_id (str):
        stage_id (str):
        body (RulesetsMixin):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, StageDB]]
    """
    kwargs = _get_kwargs(project_id=project_id, stage_id=stage_id, body=body)

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str, stage_id: str, *, client: ApiClient, body: RulesetsMixin
) -> HTTPValidationError | StageDB | None:
    """Update Stage.

     Create a new centralized-ruleset version for a central stage and set it as current.

    Args:
        project_id: Project the stage belongs to, resolved from the URL.
        stage_id: Stage to update.
        stage_version_rulesets: The new rulesets for the version.
        ctx: Async request context.

    Returns
    -------
        The updated stage, defaulted to the new version.

    Raises
    ------
        GalileoServerException: 404 if the stage belongs to a different project.
        HTTPException: 422 if the stage isn't a central stage.

    Args:
        project_id (str):
        stage_id (str):
        body (RulesetsMixin):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, StageDB]
    """
    return (await asyncio_detailed(project_id=project_id, stage_id=stage_id, client=client, body=body)).parsed

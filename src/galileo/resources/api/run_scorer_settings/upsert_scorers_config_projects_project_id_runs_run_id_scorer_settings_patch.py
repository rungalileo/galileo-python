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
from galileo.utils.headers_data import get_scorer_capabilities_header, get_sdk_header
from galileo_core.constants.request_method import RequestMethod
from galileo_core.helpers.api_client import ApiClient

from ... import errors
from ...models.http_validation_error import HTTPValidationError
from ...models.metric_settings_conflict_response import MetricSettingsConflictResponse
from ...models.run_scorer_settings_patch_request import RunScorerSettingsPatchRequest
from ...models.run_scorer_settings_response import RunScorerSettingsResponse
from ...types import Response


def _get_kwargs(project_id: str, run_id: str, *, body: RunScorerSettingsPatchRequest) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.PATCH,
        "return_raw_response": True,
        "path": f"/projects/{project_id}/runs/{run_id}/scorer-settings",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    headers["X-Galileo-SDK"] = get_sdk_header()
    headers["X-Galileo-Scorer-Capabilities"] = get_scorer_capabilities_header()

    _kwargs["content_headers"] = headers
    return _kwargs


def _parse_response(
    *, client: ApiClient, response: httpx.Response
) -> HTTPValidationError | MetricSettingsConflictResponse | RunScorerSettingsResponse:
    if response.status_code == 200:
        return RunScorerSettingsResponse.from_dict(response.json())

    if response.status_code == 409:
        return MetricSettingsConflictResponse.from_dict(response.json())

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
) -> Response[HTTPValidationError | MetricSettingsConflictResponse | RunScorerSettingsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: str, run_id: str, *, client: ApiClient, body: RunScorerSettingsPatchRequest
) -> Response[HTTPValidationError | MetricSettingsConflictResponse | RunScorerSettingsResponse]:
    """Upsert Scorers Config.

     Enable or disable a run's scorers, recomputing metrics for any newly enabled ones.

    Args:
        run_scorer_settings: Scorer settings to apply to the run.
        run: Run resolved from the URL, verified to belong to the URL project.
        a_ctx: Async request context supplying the read session and current user.
        capabilities: Scorer types the client can decode; decision scorers are left out of the response
    otherwise.

    Returns
    -------
        The run's settings after the update.

    Args:
        project_id (str):
        run_id (str):
        body (RunScorerSettingsPatchRequest):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, MetricSettingsConflictResponse, RunScorerSettingsResponse]]
    """
    kwargs = _get_kwargs(project_id=project_id, run_id=run_id, body=body)

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(
    project_id: str, run_id: str, *, client: ApiClient, body: RunScorerSettingsPatchRequest
) -> HTTPValidationError | MetricSettingsConflictResponse | RunScorerSettingsResponse | None:
    """Upsert Scorers Config.

     Enable or disable a run's scorers, recomputing metrics for any newly enabled ones.

    Args:
        run_scorer_settings: Scorer settings to apply to the run.
        run: Run resolved from the URL, verified to belong to the URL project.
        a_ctx: Async request context supplying the read session and current user.
        capabilities: Scorer types the client can decode; decision scorers are left out of the response
    otherwise.

    Returns
    -------
        The run's settings after the update.

    Args:
        project_id (str):
        run_id (str):
        body (RunScorerSettingsPatchRequest):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, MetricSettingsConflictResponse, RunScorerSettingsResponse]
    """
    return sync_detailed(project_id=project_id, run_id=run_id, client=client, body=body).parsed


async def asyncio_detailed(
    project_id: str, run_id: str, *, client: ApiClient, body: RunScorerSettingsPatchRequest
) -> Response[HTTPValidationError | MetricSettingsConflictResponse | RunScorerSettingsResponse]:
    """Upsert Scorers Config.

     Enable or disable a run's scorers, recomputing metrics for any newly enabled ones.

    Args:
        run_scorer_settings: Scorer settings to apply to the run.
        run: Run resolved from the URL, verified to belong to the URL project.
        a_ctx: Async request context supplying the read session and current user.
        capabilities: Scorer types the client can decode; decision scorers are left out of the response
    otherwise.

    Returns
    -------
        The run's settings after the update.

    Args:
        project_id (str):
        run_id (str):
        body (RunScorerSettingsPatchRequest):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, MetricSettingsConflictResponse, RunScorerSettingsResponse]]
    """
    kwargs = _get_kwargs(project_id=project_id, run_id=run_id, body=body)

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str, run_id: str, *, client: ApiClient, body: RunScorerSettingsPatchRequest
) -> HTTPValidationError | MetricSettingsConflictResponse | RunScorerSettingsResponse | None:
    """Upsert Scorers Config.

     Enable or disable a run's scorers, recomputing metrics for any newly enabled ones.

    Args:
        run_scorer_settings: Scorer settings to apply to the run.
        run: Run resolved from the URL, verified to belong to the URL project.
        a_ctx: Async request context supplying the read session and current user.
        capabilities: Scorer types the client can decode; decision scorers are left out of the response
    otherwise.

    Returns
    -------
        The run's settings after the update.

    Args:
        project_id (str):
        run_id (str):
        body (RunScorerSettingsPatchRequest):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, MetricSettingsConflictResponse, RunScorerSettingsResponse]
    """
    return (await asyncio_detailed(project_id=project_id, run_id=run_id, client=client, body=body)).parsed

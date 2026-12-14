import datetime
from http import HTTPStatus
from typing import Any, cast
from uuid import UUID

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
    *,
    start_time: datetime.datetime,
    end_time: datetime.datetime,
    project_id: None | UUID | Unset = UNSET,
    timezone: None | Unset | str = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_start_time = start_time.isoformat()
    params["start_time"] = json_start_time

    json_end_time = end_time.isoformat()
    params["end_time"] = json_end_time

    json_project_id: None | Unset | str
    if isinstance(project_id, Unset):
        json_project_id = UNSET
    elif isinstance(project_id, UUID):
        json_project_id = str(project_id)
    else:
        json_project_id = project_id
    params["project_id"] = json_project_id

    json_timezone: None | Unset | str
    json_timezone = UNSET if isinstance(timezone, Unset) else timezone
    params["timezone"] = json_timezone

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.GET,
        "return_raw_response": True,
        "path": "/billing/usage/export",
        "params": params,
    }

    headers["X-Galileo-SDK"] = get_sdk_header()

    _kwargs["content_headers"] = headers
    return _kwargs


def _parse_response(*, client: ApiClient, response: httpx.Response) -> Any | HTTPValidationError:
    if response.status_code == 200:
        return cast(Any, None)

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


def sync_detailed(
    *,
    client: ApiClient,
    start_time: datetime.datetime,
    end_time: datetime.datetime,
    project_id: None | UUID | Unset = UNSET,
    timezone: None | Unset | str = UNSET,
) -> Response[Any | HTTPValidationError]:
    """Export Billing Usage.

     Export the project usage table as CSV using the same data source as /billing/usage/{metric}.

    Args:
        start_time (datetime.datetime): Start of time range (UTC)
        end_time (datetime.datetime): End of time range (UTC)
        project_id (Union[None, UUID, Unset]): Optional project filter; omit to export all
            projects
        timezone (Union[None, Unset, str]): IANA timezone used for display-only export metadata

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[Any, HTTPValidationError]]
    """
    kwargs = _get_kwargs(start_time=start_time, end_time=end_time, project_id=project_id, timezone=timezone)

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(
    *,
    client: ApiClient,
    start_time: datetime.datetime,
    end_time: datetime.datetime,
    project_id: None | UUID | Unset = UNSET,
    timezone: None | Unset | str = UNSET,
) -> Any | HTTPValidationError | None:
    """Export Billing Usage.

     Export the project usage table as CSV using the same data source as /billing/usage/{metric}.

    Args:
        start_time (datetime.datetime): Start of time range (UTC)
        end_time (datetime.datetime): End of time range (UTC)
        project_id (Union[None, UUID, Unset]): Optional project filter; omit to export all
            projects
        timezone (Union[None, Unset, str]): IANA timezone used for display-only export metadata

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[Any, HTTPValidationError]
    """
    return sync_detailed(
        client=client, start_time=start_time, end_time=end_time, project_id=project_id, timezone=timezone
    ).parsed


async def asyncio_detailed(
    *,
    client: ApiClient,
    start_time: datetime.datetime,
    end_time: datetime.datetime,
    project_id: None | UUID | Unset = UNSET,
    timezone: None | Unset | str = UNSET,
) -> Response[Any | HTTPValidationError]:
    """Export Billing Usage.

     Export the project usage table as CSV using the same data source as /billing/usage/{metric}.

    Args:
        start_time (datetime.datetime): Start of time range (UTC)
        end_time (datetime.datetime): End of time range (UTC)
        project_id (Union[None, UUID, Unset]): Optional project filter; omit to export all
            projects
        timezone (Union[None, Unset, str]): IANA timezone used for display-only export metadata

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[Any, HTTPValidationError]]
    """
    kwargs = _get_kwargs(start_time=start_time, end_time=end_time, project_id=project_id, timezone=timezone)

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: ApiClient,
    start_time: datetime.datetime,
    end_time: datetime.datetime,
    project_id: None | UUID | Unset = UNSET,
    timezone: None | Unset | str = UNSET,
) -> Any | HTTPValidationError | None:
    """Export Billing Usage.

     Export the project usage table as CSV using the same data source as /billing/usage/{metric}.

    Args:
        start_time (datetime.datetime): Start of time range (UTC)
        end_time (datetime.datetime): End of time range (UTC)
        project_id (Union[None, UUID, Unset]): Optional project filter; omit to export all
            projects
        timezone (Union[None, Unset, str]): IANA timezone used for display-only export metadata

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[Any, HTTPValidationError]
    """
    return (
        await asyncio_detailed(
            client=client, start_time=start_time, end_time=end_time, project_id=project_id, timezone=timezone
        )
    ).parsed

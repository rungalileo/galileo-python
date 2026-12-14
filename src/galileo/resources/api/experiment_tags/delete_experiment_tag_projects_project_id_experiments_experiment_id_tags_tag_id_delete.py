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
from ...models.delete_run_response import DeleteRunResponse
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(project_id: str, experiment_id: str, tag_id: str) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.DELETE,
        "return_raw_response": True,
        "path": f"/projects/{project_id}/experiments/{experiment_id}/tags/{tag_id}",
    }

    headers["X-Galileo-SDK"] = get_sdk_header()

    _kwargs["content_headers"] = headers
    return _kwargs


def _parse_response(*, client: ApiClient, response: httpx.Response) -> DeleteRunResponse | HTTPValidationError:
    if response.status_code == 200:
        return DeleteRunResponse.from_dict(response.json())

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
) -> Response[DeleteRunResponse | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: str, experiment_id: str, tag_id: str, *, client: ApiClient
) -> Response[DeleteRunResponse | HTTPValidationError]:
    """Delete Experiment Tag.

     Delete a tag from an experiment.

    Args:
        tag: The tag to delete, resolved from the URL.
        run: The experiment the tag belongs to, resolved from the URL.

    Returns
    -------
        A confirmation message.

    Args:
        project_id (str):
        experiment_id (str):
        tag_id (str):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[DeleteRunResponse, HTTPValidationError]]
    """
    kwargs = _get_kwargs(project_id=project_id, experiment_id=experiment_id, tag_id=tag_id)

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(
    project_id: str, experiment_id: str, tag_id: str, *, client: ApiClient
) -> DeleteRunResponse | HTTPValidationError | None:
    """Delete Experiment Tag.

     Delete a tag from an experiment.

    Args:
        tag: The tag to delete, resolved from the URL.
        run: The experiment the tag belongs to, resolved from the URL.

    Returns
    -------
        A confirmation message.

    Args:
        project_id (str):
        experiment_id (str):
        tag_id (str):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[DeleteRunResponse, HTTPValidationError]
    """
    return sync_detailed(project_id=project_id, experiment_id=experiment_id, tag_id=tag_id, client=client).parsed


async def asyncio_detailed(
    project_id: str, experiment_id: str, tag_id: str, *, client: ApiClient
) -> Response[DeleteRunResponse | HTTPValidationError]:
    """Delete Experiment Tag.

     Delete a tag from an experiment.

    Args:
        tag: The tag to delete, resolved from the URL.
        run: The experiment the tag belongs to, resolved from the URL.

    Returns
    -------
        A confirmation message.

    Args:
        project_id (str):
        experiment_id (str):
        tag_id (str):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[DeleteRunResponse, HTTPValidationError]]
    """
    kwargs = _get_kwargs(project_id=project_id, experiment_id=experiment_id, tag_id=tag_id)

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str, experiment_id: str, tag_id: str, *, client: ApiClient
) -> DeleteRunResponse | HTTPValidationError | None:
    """Delete Experiment Tag.

     Delete a tag from an experiment.

    Args:
        tag: The tag to delete, resolved from the URL.
        run: The experiment the tag belongs to, resolved from the URL.

    Returns
    -------
        A confirmation message.

    Args:
        project_id (str):
        experiment_id (str):
        tag_id (str):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[DeleteRunResponse, HTTPValidationError]
    """
    return (
        await asyncio_detailed(project_id=project_id, experiment_id=experiment_id, tag_id=tag_id, client=client)
    ).parsed

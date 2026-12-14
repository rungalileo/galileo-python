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
from ...models.annotation_template_db import AnnotationTemplateDB
from ...models.annotation_template_update import AnnotationTemplateUpdate
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(queue_id: str, template_id: str, *, body: AnnotationTemplateUpdate) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.PATCH,
        "return_raw_response": True,
        "path": f"/annotation_queues/{queue_id}/templates/{template_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    headers["X-Galileo-SDK"] = get_sdk_header()

    _kwargs["content_headers"] = headers
    return _kwargs


def _parse_response(*, client: ApiClient, response: httpx.Response) -> AnnotationTemplateDB | HTTPValidationError:
    if response.status_code == 200:
        return AnnotationTemplateDB.from_dict(response.json())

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
) -> Response[AnnotationTemplateDB | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    queue_id: str, template_id: str, *, client: ApiClient, body: AnnotationTemplateUpdate
) -> Response[AnnotationTemplateDB | HTTPValidationError]:
    """Update Queue Template.

     Update an existing template in an annotation queue.

    Can update:
    - Template name (must be unique within the queue)
    - Template criteria
    - Whether the template is required

    Note: Constraints and other fields cannot be updated.

    Args:
        queue_id (str):
        template_id (str):
        body (AnnotationTemplateUpdate):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[AnnotationTemplateDB, HTTPValidationError]]
    """
    kwargs = _get_kwargs(queue_id=queue_id, template_id=template_id, body=body)

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(
    queue_id: str, template_id: str, *, client: ApiClient, body: AnnotationTemplateUpdate
) -> AnnotationTemplateDB | HTTPValidationError | None:
    """Update Queue Template.

     Update an existing template in an annotation queue.

    Can update:
    - Template name (must be unique within the queue)
    - Template criteria
    - Whether the template is required

    Note: Constraints and other fields cannot be updated.

    Args:
        queue_id (str):
        template_id (str):
        body (AnnotationTemplateUpdate):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[AnnotationTemplateDB, HTTPValidationError]
    """
    return sync_detailed(queue_id=queue_id, template_id=template_id, client=client, body=body).parsed


async def asyncio_detailed(
    queue_id: str, template_id: str, *, client: ApiClient, body: AnnotationTemplateUpdate
) -> Response[AnnotationTemplateDB | HTTPValidationError]:
    """Update Queue Template.

     Update an existing template in an annotation queue.

    Can update:
    - Template name (must be unique within the queue)
    - Template criteria
    - Whether the template is required

    Note: Constraints and other fields cannot be updated.

    Args:
        queue_id (str):
        template_id (str):
        body (AnnotationTemplateUpdate):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[AnnotationTemplateDB, HTTPValidationError]]
    """
    kwargs = _get_kwargs(queue_id=queue_id, template_id=template_id, body=body)

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    queue_id: str, template_id: str, *, client: ApiClient, body: AnnotationTemplateUpdate
) -> AnnotationTemplateDB | HTTPValidationError | None:
    """Update Queue Template.

     Update an existing template in an annotation queue.

    Can update:
    - Template name (must be unique within the queue)
    - Template criteria
    - Whether the template is required

    Note: Constraints and other fields cannot be updated.

    Args:
        queue_id (str):
        template_id (str):
        body (AnnotationTemplateUpdate):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[AnnotationTemplateDB, HTTPValidationError]
    """
    return (await asyncio_detailed(queue_id=queue_id, template_id=template_id, client=client, body=body)).parsed
